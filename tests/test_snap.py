from fsr_trsi.p03 import *


def test_snapshot():
    r = list(run(json.load(open("configs/03.json")), 2))
    assert r[7][2]["comparison"][-3:] == [False, False, True]
    assert not r[3][2]["comparison"][-1]
    d = r[-1][2]
    assert np.array_equal(d["first"], d["second"]) and not np.array_equal(
        d["first"], d["fresh"]
    )
