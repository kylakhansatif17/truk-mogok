"""Aplikasi inferensi KB truk mogok Jl. Radar Auri.
Jalankan dari folder ini:  streamlit run app_inferensi_streamlit.py
"""
import itertools
import re
import threading
from pathlib import Path

import streamlit as st
from pyswip import Prolog

KB_FILE = Path(__file__).with_name("prolog_kb.pl")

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
}

PILIHAN = [
    ("Q01", "1 langkah", "berisiko_mogok(truk_a, ruas_n10_n16)"),
    ("Q02", "Rantai 2 langkah", "mogok_di(truk_a, ruas_n10_n16)"),
    ("Q03", "Rantai 3 langkah", "menutup_lajur(truk_a, ruas_n10_n16)"),
    ("Q04", "Gabungan kondisi", "kemacetan_di(ruas_n10_n16)"),
    ("Q05", "Syarat tidak terpenuhi", "mogok_di(truk_a, ruas_n11_n12)"),
]

POLA_GOAL = re.compile(r"^\s*([a-z]\w*)\s*\(([\w\s,]+)\)\s*\.?\s*$")
nomor_var = itertools.count()


# ---------- Membaca KB ----------
def pecah_goal(teks):
    nama, isi = re.match(r"\s*(\w+)\((.*)\)\s*$", teks).groups()
    return (nama, tuple(a.strip() for a in isi.split(",")))


def tulis(goal):
    return f"{goal[0]}({', '.join(goal[1])})"


def baca_kb():
    facts, rules = [], []
    for baris in KB_FILE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*([a-z].*?)\.\s*%\s*([FR]\d+)", baris)
        if not m:
            continue
        klausa, kode = m.groups()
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
    return threading.Lock()


def jalankan(query):
    with kunci():
        prolog = Prolog()
        prolog.consult(KB_FILE.as_posix())
        return list(prolog.query(query))


# ---------- Jejak pembuktian ----------
def is_var(t):
    return t[0].isupper() or t[0] == "_"


def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t


def terapkan(goal, s):
    return (goal[0], tuple(walk(a, s) for a in goal[1]))


def unify(a, b, s):
    if a[0] != b[0] or len(a[1]) != len(b[1]):
        return None
    s = dict(s)
    for x, y in zip(a[1], b[1]):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if is_var(x):
            s[x] = y
        elif is_var(y):
            s[y] = x
        else:
            return None
    return s


def ganti_nama(head, body):
    n = next(nomor_var)
    peta = {}

    def baru(t):
        if t == "_":
            return f"_{next(nomor_var)}"
        return peta.setdefault(t, f"{t}_{n}") if is_var(t) else t

    ubah = lambda g: (g[0], tuple(baru(a) for a in g[1]))
    return ubah(head), [ubah(g) for g in body], peta


def buktikan(goal, s, facts, rules):
    """Semua cara membuktikan goal: menghasilkan (substitusi, simpul)."""
    for kode, fakta, _ in facts:
        s2 = unify(goal, fakta, s)
        if s2 is not None:
            yield s2, {"jenis": "fakta", "kode": kode, "goal": fakta, "ok": True}
    for kode, head, body, sintaks in rules:
        h, b, peta = ganti_nama(head, body)
        s2 = unify(goal, h, s)
        if s2 is None:
            continue
        for s3, anak in buktikan_semua(b, s2, facts, rules):
            yield s3, {"jenis": "aturan", "kode": kode, "goal": terapkan(h, s3),
                       "ok": True, "anak": anak, "sintaks": sintaks,
                       "nilai": {v: walk(x, s3) for v, x in peta.items()}}


def buktikan_semua(goals, s, facts, rules):
    if not goals:
        yield s, []
        return
    for s1, node in buktikan(goals[0], s, facts, rules):
        for s2, sisa in buktikan_semua(goals[1:], s1, facts, rules):
            yield s2, [node] + sisa


def jejak(goal, facts, rules):
    """Pohon bukti. Jika gagal, tandai syarat pertama yang tidak terbukti."""
    for _, node in buktikan(goal, {}, facts, rules):
        return node
    for kode, head, body, sintaks in rules:
        h, b, peta = ganti_nama(head, body)
        s = unify(goal, h, {})
        if s is None:
            continue
        anak, gagal = [], False
        for sub in b:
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


def bungkus(teks, lebar=26):
    baris = [""]
    for kata in teks.split():
        if baris[-1] and len(baris[-1]) + len(kata) + 1 > lebar:
            baris.append("")
        baris[-1] = (baris[-1] + " " + kata).strip()
    return "\\n".join(baris)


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


def rincian(node):
    for a in node.get("anak", []):
        yield from rincian(a)
    if node["jenis"] == "aturan":
        yield node


def tampilkan_bukti(goal, facts, rules):
    pohon = jejak(goal, facts, rules)
    st.graphviz_chart(gambar(pohon))
    with st.expander("Detail: sintaks Prolog dan nilai variabel"):
        for n in rincian(pohon):
            st.markdown(f"**{n['kode']}** ({'terbukti' if n['ok'] else 'belum terbukti'})")
            st.code(n["sintaks"].strip() + ".", language="prolog")
            st.write(", ".join(f"{k} = {v}" for k, v in n["nilai"].items() if not k == "_"))


def status(terbukti):
    if terbukti:
        st.success("✅ Terbukti")
    else:
        st.warning("⚠️ Belum terbukti")


# ---------- Halaman ----------
st.set_page_config(page_title="Inferensi Truk Mogok", layout="wide")
facts, rules = baca_kb()
predikat = {g[0]: len(g[1]) for g in
            [f[1] for f in facts] + [r[1] for r in rules] + [b for r in rules for b in r[2]]}

st.title("Kemacetan Akibat Truk Kontainer Mogok di Jl. Radar Auri, Depok")
k1, k2 = st.columns(2)
k1.metric("Jumlah Facts", len(facts))
k2.metric("Jumlah Rules", len(rules))

tab_kb, tab_uji, tab_kustom = st.tabs(["Basis Pengetahuan", "Uji Inferensi", "Query Kustom"])

with tab_kb:
    cari = st.text_input("Cari ID atau predikat (contoh: F04, R02, mogok_di)").strip().lower()
    for judul, data in [("Facts", [(f[0], f[2]) for f in facts]),
                        ("Rules", [(r[0], r[3]) for r in rules])]:
        st.subheader(judul)
        cocok = [(k, t.strip() + ".") for k, t in data if cari in f"{k} {t}".lower()]
        if cocok:
            for k, t in cocok:
                st.markdown(f"**{k}**")
                st.code(t, language="prolog")
        else:
            st.caption("Tidak ada yang cocok.")

with tab_uji:
    pilih = st.selectbox("Pilih inferensi", PILIHAN, format_func=lambda p: f"{p[0]} · {p[1]} · {p[2]}")
    if st.button("Jalankan", type="primary"):
        st.session_state.dipilih = pilih[0]
    if st.session_state.get("dipilih") == pilih[0]:
        st.code(f"?- {pilih[2]}.", language="prolog")
        status(bool(jalankan(pilih[2])))
        tampilkan_bukti(pecah_goal(pilih[2]), facts, rules)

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
            solusi = jalankan(tulis(goal))
            status(bool(solusi))
            unik = list(dict.fromkeys(
                ", ".join(f"{k} = {v}" for k, v in s.items()) for s in solusi if s))
            for u in unik:
                st.code(u, language="prolog")
            tampilkan_bukti(goal, facts, rules)