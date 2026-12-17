"""Visualisasi kasus truk mogok di Jl. Radar Auri."""

import streamlit as st

from visualizer.radar_auri import (
    INCIDENT, PHASES, diagram, load_phases, number, route,
)


st.set_page_config(page_title="Radar Auri · Aliran lalu lintas", layout="wide")
st.html("""
<style>
    .stMainBlockContainer {padding-top: 3.5rem; max-width: 1500px}
    [data-testid="stMetricValue"] {font-size:clamp(1.25rem,2vw,2rem);font-weight:650}
    .legend {display:flex;gap:8px 22px;flex-wrap:wrap;font-size:14px}
    .legend b {font-size:18px}
</style>
""")
st.caption("CIMANGGIS, DEPOK   /   17 MARET 2025   /   SIMULASI GRAF")
st.title("Truk mogok di Jl. Radar Auri")
st.write("Bagaimana penutupan jalan di pertigaan Putri Tunggal memengaruhi aliran menuju Wiladatika?")

left, right = st.columns([2, 1])
phase = left.radio("Kondisi jalan", PHASES, horizontal=True)
algorithms = {"Dinic": "dinic", "Ford-Fulkerson (Edmonds-Karp)": "ford_fulkerson"}
algorithm = right.selectbox("Algoritma", algorithms)
names, phases = load_phases(algorithms[algorithm])
index = PHASES.index(phase)
state = phases[index]
normal = phases[0].total

with st.container(border=True):
    total, percent, incident, cut = st.columns(4)
    total.metric("Aliran maksimum (skr/jam)", number(state.total))
    percent.metric("Aliran dibanding normal", number(100 * state.total / normal) + "%")
    incident.metric("Kapasitas N10 → N16 (skr/jam)", number(state.capacity[INCIDENT]))
    cut.metric("Ruas pembatas (min-cut)", ", ".join(map(route, state.cut)))
    st.iframe("<style>html{overflow-y:hidden}body{margin:0}</style>" + diagram(names, state),
              alt="Skema jaringan jalan Radar Auri")
    st.html("""
        <div class="legend">
        <span><b style="color:#087d78">━</b> Ada aliran</span>
        <span><b style="color:#98acbf">━</b> Tanpa aliran</span>
        <span><b style="color:#c36500">━</b> Min-cut</span>
        <span><b style="color:#ce3248">━</b> Ditutup</span>
        <span><strong>S</strong> Asal &nbsp; <strong>T</strong> Tujuan</span>
        </div>""")
    st.caption(f"Skema {len(names)} simpul dan {len(state.capacity)} sisi berarah, tanpa skala. "
               "Arahkan kursor ke simpul untuk nama lokasi atau ke panah untuk aliran / kapasitas (skr/jam).")

explanations = [
    "Pada kondisi normal, ruas N01 → N02 sudah mencapai kapasitasnya. Ruas ini membatasi aliran seluruh jaringan.",
    "Truk menutup kedua arah N10 ↔ N16. Semua jalur dari S ke T melewati ruas ini sehingga aliran maksimum menjadi nol.",
    "Saat satu lajur dibuka, kapasitas N10 → N16 kembali ke 40% dari kapasitas ruas semula. "
    "Ruas ini masih membatasi aliran seluruh jaringan.",
]
st.info(explanations[index])

comparison, roads = st.tabs(["Perbandingan fase", "Detail ruas"])
with comparison:
    st.caption("Aliran maksimum dari S ke T dalam satuan kendaraan ringan per jam (skr/jam).")
    for step, snapshot in phases.items():
        label, bar, value = st.columns([2, 5, 1])
        label.write(PHASES[step])
        bar.progress(snapshot.total / normal)
        value.write(f"**{number(snapshot.total)}**")
with roads:
    rows = []
    for edge, cap in state.capacity.items():
        u, v = edge
        rows.append({
            "Ruas": route(edge),
            "Aliran (skr/jam)": state.flow[edge],
            "Kapasitas (skr/jam)": cap,
            "Min-cut": edge in state.cut,
            "Asal": names[u],
            "Tujuan": names[v],
        })
    st.dataframe(rows, hide_index=True)
