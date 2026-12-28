from fsr_trsi.p04 import perceive, run
import json


def test_isolation():
    assert not perceive.__code__.co_names or set(perceive.__code__.co_names) == {"int"}
    r = list(run(json.load(open("configs/04.json")), 2))
    assert [r[i][1] for i in [0, 3, 9]] == [1, 0.5, 0]
    t = r[3][2]["trials"]
    for a, b in zip(t[::2], t[1::2]):
        assert a[7:] == b[7:] and a[1:3] == b[1:3]
