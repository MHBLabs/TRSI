import json
from fsr_trsi.p01 import run


def test_reflection():
    r = list(run(json.load(open("configs/01.json")), 2))
    assert max(r[i][1] for i in [1, 2, 3, 7]) < 1e-10
    assert r[4][1] > 1.99 and r[6][1] > 0.001
    assert r[-1][2]["equal"].all(axis=1).tolist() == [
        True,
        False,
        False,
        True,
        False,
        False,
    ]
