from fsr_trsi.p06 import run
import json


def test_alias():
    r = list(run(json.load(open("configs/06.json")), 2))
    assert [r[i][1] for i in [0, 1, 5, 8, 10, 12]] == [0, 1, 0, 8, 0, 0]
    assert r[0][2]["paths"]["0"][-1] == 0 and r[5][2]["paths"]["0"][-1] > 0


def test_counter():
    r = list(run(json.load(open("configs/06.json")), 2))
    assert (
        r[9][2]["relational"]["max_error"] == 0 == r[10][2]["relational"]["max_error"]
    )
