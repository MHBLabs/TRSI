from fsr_trsi.p07 import *
import json


def test_information():
    assert entropy([1, 1]) == 0 and entropy([0, 1]) == 1
    r = list(run(json.load(open("configs/07.json")), 2))
    assert r[5][2]["curve"] == list(range(5))
    assert r[9][2]["accuracy"] == 1 and r[1][2]["accuracy"] == 1 / 16
    assert r[10][2]["local"]["conditional"] == 1
