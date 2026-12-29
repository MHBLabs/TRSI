import csv
from pathlib import Path
import numpy as np
from fsr_trsi.followup import audit
from fsr_trsi.lab import experiment
from fsr_trsi.p02 import simulate
from fsr_trsi.p05 import chain, first_reentry


def test_solver_selection():
    drift = set()
    for method in ("euler", "rk4", "verlet", "symplectic"):
        result = experiment(dict(model="0", method=method, eps="0"))
        expected = simulate(0, 200, method)[0]
        assert result["metrics"] == expected
        drift.add(expected["drift"])
    assert len(drift) == 4
    for model, method in [(5, "verlet"), (5, "symplectic"), (1, "verlet"),
                          (2, "symplectic"), (0, "other"), (6, "rk4")]:
        with np.testing.assert_raises(ValueError):
            simulate(model, 10, method)
        with np.testing.assert_raises(ValueError):
            experiment(dict(model=model, method=method, eps=0))


def test_return_requires_departure():
    visits = first_reentry(np.array([[.1], [.2], [1.2], [.4], [.1 + 1e-12], [.1]]))
    assert visits["cells"] == dict(exit=2, reentry=3)
    assert visits["close"] == dict(exit=1, reentry=4)
    assert visits["exact"] == dict(exit=1, reentry=5)
    assert first_reentry(np.ones((4, 1)))["cells"] == dict(exit=None, reentry=None)
    assert chain(32, kind=0)["free_visits"] is None


def test_controls():
    result = audit()
    assert np.allclose(result["signal"], [0, 2, .06279052, 0, 0])
    x = result["harmonic"]
    for n in (100, 200):
        assert 15 < x[n]["grid_max"] / x[2*n]["grid_max"] < 17
    assert x[400]["q"] < 1e-10 and x[400]["direct"] > 1
    assert x[1000]["reversed_p"] < 1e-10
    scores = result["observer"]
    assert [scores[c]["accuracy"] for c in "ABCD"] == [1, 1, 1, .5]
    assert scores["D"]["identical"] == 17 and scores["false_positive_free_lap"] == 1
    rms = result["holdout_rmse"]
    assert rms.pop("clean") < 1e-10 and min(rms.values()) > .01
    pairs = result["echo_and_free"]
    assert sum(a["reentry"] > 80 and b["reentry"] is None for a, b in pairs) == 7
    assert pairs[3][0]["reentry"] == pairs[3][1]["reentry"] == 4


def test_question_review():
    def rows(name):
        with Path(f"research/{name}.csv").open(encoding="utf-8") as file:
            return list(csv.DictReader(file))

    review = rows("QUESTION_AUDIT")
    index = {x["question"]: x for x in review}
    assert len(review) == len(index) == 24
    assert set(index) == {x["id"] for x in rows("RESEARCH_QUESTIONS")}
    assert {h for x in review for h in x["hypotheses"].split()} == {
        x["id"] for x in rows("HYPOTHESIS_REGISTRY")
    }
    cases = {x["id"]: x["case"] for x in rows("EXPERIMENT_REGISTRY")}
    assert all(e in cases for x in review for e in x["experiments"].split())
    assert [cases[e] for e in index["RQ18"]["experiments"].split()] == ["freeze all"]
    assert [cases[e] for e in index["RQ19"]["experiments"].split()] == [
        "reverse clock", "reverse system", "reverse both"
    ]
    assert index["RQ20"]["status"] == "OPEN"
    assert index["RQ22"]["status"] == "PARTIAL"
    assert "EXP-07-012" not in index["RQ22"]["experiments"]
    html = Path("index.html").read_text(encoding="utf-8")
    for key in [*index, *(f"H{i:02}" for i in range(1, 17))]:
        assert html.count(f'id="{key}"') == 1
