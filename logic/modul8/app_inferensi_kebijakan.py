"""Aplikasi inferensi KB truk mogok Jl. Radar Auri.
Jalankan dari folder ini:  streamlit run app_inferensi_kebijakan.py
"""
import itertools
import json
import re
import threading
from pathlib import Path

import streamlit as st
from pyswip import Prolog

# Cari KB relatif terhadap lokasi aplikasi agar perintah dari akar proyek juga berfungsi.
KB_FILE = Path(__file__).with_name("prolog_kb.pl")
# Referensi dan glossary disimpan terpisah dari kode
REF = json.loads(Path(__file__).with_name("referensi.json").read_text(encoding="utf-8"))

# Label bahasa Indonesia untuk tiap predikat
LABEL = {
    "truk_kontainer": "{0} adalah truk kontainer",
    "melintas": "{0} melintas di {1}",
    "ruas_menanjak": "{0} menanjak",
    "ruas_sempit": "{0} sempit",
    "hambatan_samping_tinggi": "Hambatan samping {0} tinggi",
    "tidak_kuat_menanjak": "{0} tidak kuat menanjak",
    "berisiko_mogok": "{0} berisiko mogok di {1}",
    "mogok_di": "{0} mogok di {1}",
    "menutup_lajur": "{0} menutup lajur {1}",
    "kemacetan_di": "Kemacetan di {0}",
    "perlu_pembatasan": "{0} perlu pembatasan truk",
    "evakuasi_lambat": "Evakuasi di {0} lambat",
    "lalu_lintas_padat": "Lalu lintas di {0} padat",
    "ujung_ruas": "{0} adalah ujung {1}",
    "tersambung": "{0} tersambung ke {1}",
    "jalur_alternatif": "Alternatif untuk {0} adalah {1}",
    "antrean_panjang": "Antrean panjang di {1} pada {0}",
    "ikut_terdampak": "{0} terdampak antrean dari {1}",
    "perlu_dialihkan": "Alihkan arus dari {0} ke {1}",
}

# Urutan entri kesimpulan menentukan urutan tombol dan daftar pilihan resolusi.
# Skrip uji_kb.py membaca daftar yang sama untuk pengujian terminal.
PILIHAN = [(kode, data["judul"], data["query"]) for kode, data in REF["kesimpulan"].items()]

# Formulir kustom menerima satu predikat dengan argumen sederhana dan titik akhir opsional.
POLA_GOAL = re.compile(r"^\s*([a-z]\w*)\s*\(([\w\s,]+)\)\s*\.?\s*$")
nomor_var = itertools.count()


# ---------- Membaca KB ----------
def pecah_goal(teks):
    # Setiap goal disimpan sebagai pasangan nama predikat dan tuple argumen.
    # Pemisahan berdasarkan koma berlaku untuk atom dan variabel tanpa funktor bertingkat.
    nama, isi = re.match(r"\s*(\w+)\((.*)\)\s*$", teks).groups()
    return (nama, tuple(a.strip() for a in isi.split(",")))


def tulis(goal):
    return f"{goal[0]}({', '.join(goal[1])})"


def baca_kb():
    facts, rules = [], []
    # Pembaca visualisasi memerlukan satu klausa lengkap per baris.
    # Kode F atau R di akhir baris menghubungkan klausa dengan sumber di referensi.json.
    for baris in KB_FILE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*([a-z].*?)\.\s*%\s*([FR]\d+)", baris)
        if not m:
            continue
        klausa, kode = m.groups()
        # Pada Rule, simpan urutan premis agar diagram mengikuti penelusuran dari kiri ke kanan.
        if ":-" in klausa:
            head, body = klausa.split(":-")
            goals = [pecah_goal(g) for g in re.findall(r"\w+\([^)]*\)", body)]
            rules.append((kode, pecah_goal(head), goals, klausa))
        else:
            facts.append((kode, pecah_goal(klausa), klausa))
    return facts, rules


# ---------- Prolog ----------
@st.cache_resource
def kunci():
    # Cache Streamlit membagikan kunci ini kepada sesi yang mengakses mesin Prolog.
    return threading.Lock()


def jalankan(query):
    # Pemuatan KB dan pengambilan semua solusi harus selesai dalam satu giliran.
    with kunci():
        prolog = Prolog()
        prolog.consult(KB_FILE.as_posix())
        # Goal konkret yang berhasil menghasilkan satu kamus kosong dalam daftar.
        # Daftar kosong berarti Prolog tidak menemukan pembuktian.
        return list(prolog.query(query))


# ---------- Jejak pembuktian ----------
def is_var(t):
    return t[0].isupper() or t[0] == "_"


def walk(t, s):
    # Ikuti rantai substitusi, misalnya X terikat ke Y lalu Y terikat ke truk_a.
    while is_var(t) and t in s:
        t = s[t]
    return t


def terapkan(goal, s):
    return (goal[0], tuple(walk(a, s) for a in goal[1]))


def unify(a, b, s):
    # Dua predikat hanya dapat disatukan jika nama dan jumlah argumennya cocok.
    if a[0] != b[0] or len(a[1]) != len(b[1]):
        return None
    # Salin substitusi agar kegagalan satu cabang tidak mengubah cabang lainnya.
    s = dict(s)
    for x, y in zip(a[1], b[1]):
        x, y = walk(x, s), walk(y, s)
        # Lewati nilai yang sama untuk mencegah variabel menunjuk ke dirinya sendiri.
        if x == y:
            continue
        if is_var(x):
            s[x] = y
        elif is_var(y):
            s[y] = x
        else:
            # Dua konstanta berbeda tidak dapat disatukan melalui substitusi.
            return None
    return s


def ganti_nama(head, body):
    n = next(nomor_var)
    peta = {}

    def baru(t):
        # Setiap kemunculan garis bawah tunggal mewakili variabel bebas yang berbeda.
        if t == "_":
            return f"_{next(nomor_var)}"
        # Variabel bernama harus konsisten dalam satu aturan dan unik pada pemanggilan berikutnya.
        return peta.setdefault(t, f"{t}_{n}") if is_var(t) else t

    ubah = lambda g: (g[0], tuple(baru(a) for a in g[1]))
    return ubah(head), [ubah(g) for g in body], peta


def buktikan(goal, s, facts, rules):
    """Semua cara membuktikan goal: menghasilkan (substitusi, simpul)."""
    # Fakta yang cocok menjadi daun pohon pembuktian.
    for kode, fakta, _ in facts:
        s2 = unify(goal, fakta, s)
        if s2 is not None:
            yield s2, {"jenis": "fakta", "kode": kode, "goal": fakta, "ok": True}
    for kode, head, body, sintaks in rules:
        # Beri nama lokal sebelum menyatukan kepala aturan dengan tujuan saat ini.
        h, b, peta = ganti_nama(head, body)
        s2 = unify(goal, h, s)
        if s2 is None:
            continue
        # Satu aturan dapat menghasilkan beberapa pohon jika premis memiliki beberapa solusi.
        for s3, anak in buktikan_semua(b, s2, facts, rules):
            yield s3, {"jenis": "aturan", "kode": kode, "goal": terapkan(h, s3),
                       "ok": True, "anak": anak, "sintaks": sintaks,
                       "nilai": {v: walk(x, s3) for v, x in peta.items()}}


def buktikan_semua(goals, s, facts, rules):
    # Daftar subtujuan kosong menandakan semua kondisi pada cabang ini terpenuhi.
    if not goals:
        yield s, []
        return
    # Gunakan ikatan dari premis pertama saat membuktikan premis berikutnya.
    # Jika premis berikutnya gagal, generator mencoba solusi lain untuk premis pertama.
    for s1, node in buktikan(goals[0], s, facts, rules):
        for s2, sisa in buktikan_semua(goals[1:], s1, facts, rules):
            yield s2, [node] + sisa


def jejak(goal, facts, rules):
    """Pohon bukti. Jika gagal, tandai syarat pertama yang tidak terbukti."""
    # Pilih satu pembuktian lengkap untuk diagram, meski tabel hasil berisi beberapa solusi.
    for _, node in buktikan(goal, {}, facts, rules):
        return node
    # Jika tidak ada bukti lengkap, telusuri kembali syarat untuk menjelaskan kegagalan.
    for kode, head, body, sintaks in rules:
        h, b, peta = ganti_nama(head, body)
        s = unify(goal, h, {})
        if s is None:
            continue
        anak, gagal = [], False
        for sub in b:
            # Setelah syarat gagal, bedakan syarat yang dilewati dari syarat yang sudah diuji.
            if gagal:
                anak.append({"jenis": "lewat", "goal": terapkan(sub, s), "ok": False})
                continue
            hasil = next(buktikan(sub, s, facts, rules), None)
            if hasil:
                s, node = hasil
                anak.append(node)
            else:
                anak.append(jejak(terapkan(sub, s), facts, rules))
                gagal = True
        return {"jenis": "aturan", "kode": kode, "goal": terapkan(h, s), "ok": False,
                "anak": anak, "sintaks": sintaks,
                "nilai": {v: walk(x, s) for v, x in peta.items() if not is_var(walk(x, s))}}
    return {"jenis": "tidak_ada", "goal": goal, "ok": False}


# ---------- Visual ----------
def kalimat(goal):
    nama, args = goal
    args = ["(apa saja)" if is_var(a) else a for a in args]
    teks = LABEL[nama].format(*args)
    # nama objek (truk_a, ruas_...) tidak dikapitalkan agar tidak dikira variabel
    return teks


# Bagi label panjang pada batas kata agar nama ruas tetap terbaca di dalam simpul.
def bungkus(teks, lebar=26):
    baris = [""]
    for kata in teks.split():
        if baris[-1] and len(baris[-1]) + len(kata) + 1 > lebar:
            baris.append("")
        baris[-1] = (baris[-1] + " " + kata).strip()
    return "\\n".join(baris)


# Anak mewakili premis dan panah mengarah dari premis ke kesimpulan.
def gambar(akar):
    garis = ['digraph {', 'rankdir=TB; bgcolor="white"; nodesep=0.25; ranksep=0.35;',
             'node [shape=box, style="rounded,filled", fontname="Arial", fontsize=13];',
             'edge [penwidth=1.6];']
    urut, id_node = itertools.count(1), itertools.count()

    def simpul(n):
        anak = [simpul(a) for a in n.get("anak", [])]
        nama = f"n{next(id_node)}"
        if n["jenis"] == "lewat":
            label, warna, tepi = f"Belum diperiksa\\n{bungkus(kalimat(n['goal']))}", "#F5F5F5", "#9E9E9E"
        else:
            status = "✔" if n["ok"] else "✖ Belum terbukti:"
            if n["jenis"] == "fakta":
                judul = f"Fakta {n['kode']}"
            elif n["jenis"] == "aturan":
                judul = f"Aturan {n['kode']}"
            else:
                judul = "Tidak ada fakta/aturan"
            label = f"{next(urut)}. {judul}\\n{status} {bungkus(kalimat(n['goal']))}"
            warna = ("#E8F5E9" if n["ok"] else "#FFF3E0")
            tepi = ("#2E7D32" if n["ok"] else "#EF6C00")
        garis.append(f'{nama} [label="{label}", fillcolor="{warna}", color="{tepi}"];')
        for (a, ok) in anak:
            if ok == "lewat":
                gaya = 'color="#9E9E9E", style=dotted'
            elif ok:
                gaya = 'color="#2E7D32"'
            else:
                gaya = 'color="#EF6C00", style=dashed'
            garis.append(f"{a} -> {nama} [{gaya}];")
        return nama, "lewat" if n["jenis"] == "lewat" else n["ok"]

    simpul(akar)
    garis.append("}")
    return "\n".join(garis)


# Kunjungi premis sebelum induknya agar tabel unifikasi mengikuti urutan bukti.
def rincian(node):
    for a in node.get("anak", []):
        yield from rincian(a)
    if node["jenis"] == "aturan":
        yield node


def tampilkan_bukti(goal, facts, rules):
    pohon = jejak(goal, facts, rules)
    st.graphviz_chart(gambar(pohon))
    nilai = [{"Rule": n["kode"], "Variabel": k, "Nilai": v}
             for n in rincian(pohon) for k, v in n["nilai"].items()]
    if nilai:
        st.markdown("**Tabel unifikasi**")
        tabel(nilai, kode=("Variabel", "Nilai"))
    with st.expander("Detail: sintaks Prolog dan nilai variabel"):
        for n in rincian(pohon):
            st.markdown(f"**{n['kode']}** ({'terbukti' if n['ok'] else 'belum terbukti'})")
            st.code(n["sintaks"].strip() + ".", language="prolog")
            st.write(", ".join(f"{k} = {v}" for k, v in n["nilai"].items() if not k == "_"))


# ---------- FOL, CNF, resolusi ----------
def bersih(goal):
    """Buang akhiran nomor pada variabel hasil ganti nama (X_3 -> X)."""
    return tulis((goal[0], tuple(re.sub(r"_\d+$", "", a) or "_" for a in goal[1])))


# Setiap aturan dalam KB ini memiliki paling banyak satu argumen anonim.
def beri_nama(head, body):
    """Variabel anonim diberi nama Y agar bisa ditulis dalam FOL dan CNF."""
    ubah = lambda g: (g[0], tuple("Y" if a == "_" else a for a in g[1]))
    return ubah(head), [ubah(g) for g in body]


# Kuantifikasi setiap variabel sekali, termasuk yang hanya muncul pada premis.
def fol(head, body):
    head, body = beri_nama(head, body)
    var = list(dict.fromkeys(a for g in body + [head] for a in g[1] if is_var(a)))
    kuantor = " ".join(f"∀{v}" for v in var)
    return f"{kuantor} ( {' ∧ '.join(map(tulis, body))} → {tulis(head)} )"


# Implikasi dengan premis gabungan menjadi disjungsi premis negatif dan kepala positif.
def cnf(head, body):
    head, body = beri_nama(head, body)
    return " ∨ ".join([f"¬{tulis(g)}" for g in body] + [tulis(head)])


def resolusi(pohon):
    """Resolusi dari negasi goal, mengikuti urutan pembuktian Prolog."""
    # Daftar sisa mewakili literal negatif yang masih perlu dieliminasi.
    sisa, langkah = [pohon["goal"]], []

    def klausa():
        return " ∨ ".join(f"¬{bersih(g)}" for g in sisa) if sisa else "□ (klausa kosong)"

    def proses(n):
        if n["jenis"] == "tidak_ada":
            return False
        sebelum, lawan = klausa(), bersih(sisa[0])
        if n["jenis"] == "fakta":
            nilai = ""
            sisa.pop(0)
        else:
            nilai = ", ".join(f"{k} = {v}" for k, v in n["nilai"].items())
            sisa[0:1] = [a["goal"] for a in n["anak"]]
        langkah.append({"Langkah": len(langkah) + 1, "Klausa awal": sebelum,
                        "Dipakai": n["kode"], "Literal yang dihapus": lawan,
                        "Unifikasi": "{" + nilai + "}", "Hasil": klausa()})
        for a in n.get("anak", []):
            if a["jenis"] == "lewat" or not proses(a):
                return False
        return True

    selesai = proses(pohon)
    return langkah, selesai, (bersih(sisa[0]) if sisa else "")


# Sumber internal ditampilkan sebagai teks jika referensi tidak memiliki URL.
def tautan(daftar):
    hasil = []
    for k in daftar:
        x = REF["sumber"][k]
        hasil.append(f"[{x['nama']}]({x['url']})" if x["url"] else x["nama"])
    return "; ".join(hasil)


def tabel(baris, kode=()):
    """Tabel markdown. Kolom pada `kode` ditulis sebagai kode agar _ tidak hilang."""
    kolom = list(baris[0])
    garis = ["| " + " | ".join(kolom) + " |", "|" + "---|" * len(kolom)]
    for b in baris:
        garis.append("| " + " | ".join(f"`{b[k]}`" if k in kode else str(b[k]) for k in kolom) + " |")
    st.markdown("\n".join(garis))


# Gunakan hasil PySwip untuk status validitas dan jejak lokal untuk penjelasannya.
def tampilkan_hasil(goal, facts, rules):
    solusi = jalankan(tulis(goal))
    if solusi:
        st.success("VALID · Terbukti")
        bindings = [dict(row) for row in solusi if row]
        if bindings:
            tabel(bindings, kode=tuple(bindings[0]))
            if len(bindings) > 1:
                st.caption("Pohon pembuktian menampilkan solusi pertama.")
    else:
        st.warning("TIDAK VALID · Belum terbukti dalam KB")
    tampilkan_bukti(goal, facts, rules)


# ---------- Halaman ----------
st.set_page_config(page_title="Inferensi Truk Mogok", layout="wide")
facts, rules = baca_kb()
# Catat aritas dari fakta, kepala aturan, dan premis untuk validasi query kustom.
predikat = {g[0]: len(g[1]) for g in
            [f[1] for f in facts] + [r[1] for r in rules] + [b for r in rules for b in r[2]]}

st.title("Analisis Inferensi Kebijakan Kemacetan di Jalan Radar Auri, Depok")
# Predikat terakhir pada rantai pengalihan membedakan KB EAS dari versi awal Modul 8.
try:
    if not jalankan("current_predicate(perlu_dialihkan/2)"):
        st.error("Aturan pengalihan arus belum dimuat.")
        st.stop()
except Exception as error:
    st.error(f"Gagal memuat prolog_kb.pl: {error}")
    st.stop()
st.caption("prolog_kb.pl berhasil dimuat · Truk B dan jalur alternatif merupakan skenario simulasi.")
k1, k2 = st.columns(2)
k1.metric("Jumlah Facts", len(facts))
k2.metric("Jumlah Rules", len(rules))

tab_kb, tab_uji, tab_res, tab_kustom, tab_glos = st.tabs(
    ["Basis Pengetahuan", "Uji Inferensi", "Resolusi", "Query Kustom", "Glossary"])

with tab_kb:
    cari = st.text_input("Cari ID atau predikat (contoh: F04, R02, mogok_di)").strip().lower()
    notasi = {r[0]: fol(r[1], r[2]) for r in rules}
    for judul, data in [("Facts", [(f[0], f[2]) for f in facts]),
                        ("Rules", [(r[0], r[3]) for r in rules])]:
        st.subheader(judul)
        cocok = [(k, t.strip() + ".") for k, t in data if cari in f"{k} {t}".lower()]
        if cocok:
            for k, t in cocok:
                ref = REF["klausa"].get(k)
                st.markdown(f"**{k}**")
                st.code(t, language="prolog")
                if k in notasi:
                    st.markdown(f"FOL: `{notasi[k]}`")
                if ref:
                    if k in notasi:
                        st.caption(f"**Alasan:** {ref['dasar']}")
                    else:
                        st.caption(f"{ref['dasar']} **Sumber:** {tautan(ref['sumber'])}")
        else:
            st.caption("Tidak ada yang cocok.")

# Simpan ID pilihan agar hasil tetap terlihat setelah Streamlit menjalankan ulang halaman.
with tab_uji:
    kolom = st.columns(4)
    for i, (kode, judul, query) in enumerate(PILIHAN):
        with kolom[i % 4]:
            if st.button(f"{kode} · {judul}", key=kode, width="stretch", help=query):
                st.session_state.dipilih = kode
    for kode, judul, query in PILIHAN:
        if st.session_state.get("dipilih") != kode:
            continue
        st.subheader(f"{kode} · {judul}")
        st.code(f"?- {query}.", language="prolog")
        tampilkan_hasil(pecah_goal(query), facts, rules)
        ref = REF["kesimpulan"][kode]
        st.info(f"**Asal kesimpulan.** {ref['catatan']}\n\n**Sumber data:** {tautan(ref['sumber'])}")

# Untuk query bervariabel, negasikan tujuan konkret dari solusi yang diperlihatkan.
with tab_res:
    st.markdown("Resolusi membuktikan goal dengan **menambahkan negasinya**, "
                "lalu mencari kontradiksi (klausa kosong □).")
    st.subheader("1. Bentuk klausa (CNF)")
    st.caption("P → Q ditulis ¬P ∨ Q. Fact sudah berbentuk klausa.")
    tabel([{"ID": r[0], "Klausa": cnf(r[1], r[2])} for r in rules]
          + [{"ID": f[0], "Klausa": tulis(f[1])} for f in facts], kode=("Klausa",))
    daftar_goal = {f"{kode} · {query}": query for kode, _, query in PILIHAN}
    pilihan_goal = st.selectbox("Pilih goal", list(daftar_goal), key="res")
    st.subheader("2. Negasi goal")
    pohon = jejak(pecah_goal(daftar_goal[pilihan_goal]), facts, rules)
    st.code(f"¬{tulis(pohon['goal'])}", language=None)
    st.subheader("3. Langkah resolusi")
    langkah, selesai, mentok = resolusi(pohon)
    for x in langkah:
        with st.container(border=True):
            st.markdown(f"**Langkah {x['Langkah']}** · dengan **{x['Dipakai']}** · "
                        f"hapus `{x['Literal yang dihapus']}` · unifikasi `{x['Unifikasi']}`")
            st.code(x["Hasil"], language=None, wrap_lines=True)
    if selesai:
        st.success(f"✅ Klausa kosong □ diperoleh, jadi {tulis(pohon['goal'])} terbukti.")
    else:
        st.warning(f"⚠️ Berhenti di `{mentok}` karena tidak ada Fact atau Rule yang cocok. "
                   "Klausa kosong tidak diperoleh, jadi goal belum terbukti.")

# Periksa nama, jumlah argumen, dan bentuk setiap token sebelum memanggil Prolog.
with tab_kustom:
    teks = st.text_input("Masukkan query (contoh: perlu_pembatasan(R))")
    if st.button("Jalankan query kustom"):
        m = POLA_GOAL.match(teks)
        args = [a.strip() for a in m.group(2).split(",")] if m else []
        sah = (m and predikat.get(m.group(1)) == len(args)
               and all(re.fullmatch(r"\w+", a) for a in args))
        if not sah:
            st.error("❌ Query tidak valid. Gunakan satu predikat dari KB dengan jumlah argumen yang benar.")
        else:
            goal = (m.group(1), tuple(args))
            tampilkan_hasil(goal, facts, rules)

# Glosarium berasal dari sumber yang sama dengan penjelasan fakta dan aturan.
with tab_glos:
    for judul, kunci_ref, kolom in [("Predikat", "predikat", "Predikat"), ("Atom", "atom", "Atom"),
                                    ("Variabel", "variabel", "Variabel"), ("Istilah", "istilah", "Istilah")]:
        st.subheader(judul)
        tabel([{kolom: k, "Arti": v} for k, v in REF[kunci_ref].items()], kode=(kolom,) if kunci_ref != "istilah" else ())
