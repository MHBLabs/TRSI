from fsr_trsi.core import State
import csv


def test_inverse():
    for q in range(-5, 6):
        for p in range(-3, 4):
            u = State(q, p)
            assert u.step().reverse().step().reverse() == u


def test_registry():
    for n, k in [
        ("HYPOTHESIS_REGISTRY", 16),
        ("RESEARCH_QUESTIONS", 24),
        ("SOURCE_REGISTRY", 7),
    ]:
        rows = list(csv.reader(open("research/" + n + ".csv")))
        assert len(set(r[0] for r in rows)) == k + 1 and all(all(r) for r in rows)


def test_projection():
    assert State(1, 2) != State(1, -2)
