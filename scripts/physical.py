"""Analyze measured paired series. Reverse samples in acquisition order."""

import numpy as np


def analyze(path):
    a = np.loadtxt(path, delimiter=",", skiprows=1, ndmin=2)
    if (
        a.shape[1] != 3
        or len(a) < 3
        or not np.isfinite(a).all()
        or not (np.diff(a[:, 0]) > 0).all()
    ):
        raise ValueError("Need increasing time and paired samples")
    t, x, y = a.T
    if not np.allclose(t - t[0], t[-1] - t[::-1]):
        raise ValueError("Resample on symmetric grid")
    return dict(
        samples=len(t),
        rmse=float(np.mean((x - y[::-1]) ** 2) ** 0.5),
        velocity_error=float(
            np.mean((np.gradient(x, t) + np.gradient(y, t)[::-1]) ** 2) ** 0.5
        ),
    )


if __name__ == "__main__":
    import sys

    print(analyze(sys.argv[1]))
