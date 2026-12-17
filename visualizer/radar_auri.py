"""Data tampilan dan diagram skematis untuk kasus Radar Auri."""

from dataclasses import dataclass
from html import escape
from math import atan2, degrees, hypot
from pathlib import Path

from algorithms.registry import AlgorithmRegistry
from cases.scenario_loader import ScenarioLoader
from core.simulation_runner import SimulationRunner


SCENARIO = Path(__file__).resolve().parents[1] / "cases/scenarios/case_07_truk_mogok_radar_auri.yaml"
PHASES = ["Normal", "Truk mogok", "Satu lajur dibuka"]
INCIDENT = (10, 16)


@dataclass
class Snapshot:
    total: float
    flow: dict
    capacity: dict
    cut: list


def load_phases(algorithm):
    loader = ScenarioLoader(SCENARIO)
    model = loader.build_graph_model()
    plan = loader.get_execution_plan()
    names = {i: data["label"] for i, data in model.nx_graph.nodes(data=True)}
    # Simpan kapasitas awal sebelum solver memperbarui graf secara langsung.
    capacity = {(u, v): c for u, v, c in model.nx_graph.edges(data="capacity")}
    solver = AlgorithmRegistry.create(algorithm, model)
    result = SimulationRunner(solver, plan, loader.get_metadata()).execute()
    phases = {0: Snapshot(result.initial_cost, result.initial_flow, capacity.copy(),
                          result.initial_min_cut)}
    for event, state in zip(plan["events"], result.reroutes, strict=True):
        capacity[state.target_edge] = state.new_capacity
        # Tampilkan hasil terakhir setelah kedua arah dalam satu step berubah.
        phases[event["step"]] = Snapshot(state.cost, state.flow, capacity.copy(), state.min_cut)
    return names, phases


def number(value):
    return f"{value:,.1f}".translate(str.maketrans(",.", ".,"))


def code(node):
    return {0: "S", 22: "T"}.get(node, f"N{node:02}")


def route(edge):
    return " → ".join(map(code, edge))


# Tata letak skematis agar simpul yang berdekatan dapat dibaca tanpa mengubah YAML.
POSITIONS = {
    0: (44, 174), 1: (124, 174), 2: (204, 174), 3: (284, 174),
    4: (364, 174), 5: (444, 174), 6: (524, 174), 7: (604, 174),
    8: (684, 174), 9: (764, 174), 10: (864, 174), 11: (864, 260),
    12: (864, 346), 13: (664, 346), 14: (564, 346), 15: (464, 346),
    16: (954, 66), 17: (1070, 66), 18: (1070, 240), 19: (1150, 346),
    20: (990, 346), 21: (764, 346), 22: (1186, 66),
}


def diagram(names, state):
    parts = ['''<div style="overflow-x:auto;border-radius:14px;background:#f1f6fa">
    <svg viewBox="0 0 1230 400" style="width:100%;min-width:910px;display:block"
         xmlns="http://www.w3.org/2000/svg" aria-label="Graf berarah Radar Auri">
    <g font-family="sans-serif" text-anchor="middle" font-weight="600">
    <g fill="#507087" font-size="16" letter-spacing="2">
    <text x="404" y="130">JL. RADAR AURI</text>
    <text x="602" y="305">JL. PUTRI TUNGGAL</text>
    <text x="1070" y="25">WILADATIKA</text>
    <text x="1140" y="204">TRANSYOGI</text>
    </g>''']
    for edge, cap in state.capacity.items():
        u, v = edge
        x, y = POSITIONS[u]
        a, b = POSITIONS[v]
        angle = degrees(atan2(b-y, a-x))
        half = hypot(a-x, b-y) / 2
        offset = 6 if (v, u) in state.capacity else 0
        flow = state.flow[edge]
        color = "#087d78" if flow else "#98acbf"
        if edge in state.cut:
            color = "#c36500"
        if cap == 0:
            color = "#ce3248"
        width = 5 if flow or not cap else 2
        title = f"{route(edge)} · {number(flow)} / {number(cap)} skr/jam"
        parts.append(f'''<g transform="translate({(x+a)/2} {(y+b)/2}) rotate({angle}) translate(0 {offset})">
        <title>{title}</title>
        <path d="M-{half} 0 H{half}"
              stroke="{color}" stroke-width="{width}"/>
        <path d="M-5 -5 L6 0 L-5 5Z" fill="{color}"/>
        </g>''')
    for node, name in names.items():
        x, y = POSITIONS[node]
        terminal = node in (0, 22)
        active = any(node in e and f > 0 for e, f in state.flow.items())
        stroke = "#143652" if terminal else "#087d78" if active else "#7890a6"
        fill = "#143652" if terminal else "#ffffff"
        ink = "#ffffff" if terminal else "#143652"
        parts.append(f'''<g transform="translate({x} {y})"><title>{escape(name)}</title>
        <circle r="22" fill="{fill}" stroke="{stroke}" stroke-width="3"/>
        <text y="5" font-size="15" fill="{ink}">{code(node)}</text></g>''')
    for edge in state.cut:
        u, v = edge
        x, y = (164, 90) if edge == (1, 2) else (795, 62)
        a, b = POSITIONS[u]
        c, d = POSITIONS[v]
        color = "#ce3248" if not state.capacity[edge] else "#ae5500"
        parts.append(f'''<path d="M{x} {y} L{(a+c)/2} {(b+d)/2}" stroke="{color}"
            stroke-dasharray="4 4" stroke-width="2"/>
        <rect x="{x-110}" y="{y-30}" width="220" height="60" rx="10" fill="{color}"/>
        <text x="{x}" y="{y-6}" fill="white" font-size="16">Min-cut · {route(edge)}</text>
        <text x="{x}" y="{y+17}" fill="white" font-size="16">
        {number(state.flow[edge])} / {number(state.capacity[edge])}</text>''')
    parts.append("</g></svg></div>")
    return "".join(parts)
