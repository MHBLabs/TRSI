from fsr_trsi.p02 import simulate


def test_convergence():
    a, b = [simulate(0, n)[0] for n in (100, 200)]
    assert a["analytic"] > 12 * b["analytic"] and b["analytic"] < 1e-7
    assert simulate(0, 200, "verlet")[0]["q"] < 1e-9
    assert b["drift"] < 1e-8 and b["direct"] > 0.1


def test_drive():
    assert simulate(2, 400)[0]["q"] < 1e-8 < simulate(2, 400, reflect=False)[0]["q"]
    assert simulate(1, 400)[0]["back"] < 1e-8 < simulate(1, 400)[0]["q"]
    assert simulate(5, 400)[0]["drift"] < 1e-6
