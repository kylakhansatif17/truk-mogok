from xml.etree import ElementTree

import pytest

from visualizer.radar_auri import diagram, load_phases


@pytest.mark.parametrize("algorithm", ["dinic", "ford_fulkerson"])
def test_radar_auri_phases(algorithm):
    names, phases = load_phases(algorithm)
    assert len(names) == 23
    assert list(phases) == [0, 1, 2]
    for phase, expected in zip(phases.values(), [
        (665.8, 922.0, (1, 2)),
        (0.0, 0.0, (10, 16)),
        (368.8, 368.8, (10, 16)),
    ], strict=True):
        total, capacity, cut = expected
        assert phase.total == pytest.approx(total)
        assert phase.capacity[10, 16] == phase.capacity[16, 10] == capacity
        assert phase.cut == [cut]
        assert phase.flow[cut] == pytest.approx(total)
        assert len(phase.capacity) == 41
        svg = ElementTree.fromstring(diagram(names, phase))
        assert len(svg.findall(".//{*}circle")) == 23
        assert len(svg.findall(".//{*}title")) == 23 + 41
