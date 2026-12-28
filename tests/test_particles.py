from fsr_trsi.p05 import *


def test_chain():
    assert chain(0)["error"][-1] < 1e-12 < chain(0, kind=1)["error"][-1]
    assert max(maps(0)) < 1e-7 < max(maps(1))
    assert max(maps(1, 0)) == 0
    assert np.array_equal(chain(0, kind=6)["error"], chain(0, kind=6)["error"])
