"""Audit registry coverage, not scientific truth."""

import csv
from collections import Counter


def run(c, scale):
    def read(n):
        with open("research/" + n + ".csv") as f:
            return list(csv.DictReader(f))

    links = read("EVIDENCE_MATRIX")
    exp = {
        r["id"] for r in read("EXPERIMENT_REGISTRY") if not r["id"].startswith("EXP-09")
    }
    assert all(x["experiment"] in exp for x in links)
    q = Counter(x["question"] for x in links)
    h = Counter(x["hypothesis"] for x in links)
    assert set(q) == {r["id"] for r in read("RESEARCH_QUESTIONS")}
    assert set(h) == {r["id"] for r in read("HYPOTHESIS_REGISTRY")}
    yield (
        "question links",
        len(links),
        [dict(sorted(q.items())), dict(sorted(h.items()))],
    )


def plot(ax, r):
    for a, d in zip(ax, r[0]["data"]):
        a.bar(range(1, len(d) + 1), list(d.values()), color="#057966")
        a.set(
            title="EXP-09-001 · evidence links",
            xlabel=list(d)[0][:-2] + " number",
            ylabel="links",
        )
