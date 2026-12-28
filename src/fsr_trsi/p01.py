import numpy as np


def run(c, scale):
    n = c["samples"] * scale
    for j, case in enumerate(c["cases"]):
        a = {2: 0.5, 3: 1.5, 4: 1, 5: 0.72, 14: 0.5}.get(j, 2) * np.pi
        d = np.linspace(0, a, n + 1)
        f = {
            8: lambda x: x,
            9: np.cos,
            10: lambda x: np.sin(x) + np.sin(2.3 * x),
            11: lambda x: np.sin(x) + 0.3 * np.sin(2 * x),
            12: lambda x: np.exp(-0.3 * x) * np.sin(x),
            13: lambda x: np.sin(x * x),
        }.get(j, np.sin)
        x = a + d
        y = a - d * (1.001 if j == 6 else 1)
        if j == 7:
            y = d[::-1].copy()
        err = np.abs(f(x) - f(y))

        def same(left, right):
            return np.isclose(left, right, atol=1e-10, rtol=0)

        vx = np.ones_like(d)
        vy = -vx * (1.001 if j == 6 else 1)
        pos = same(x, y)
        amp = same(f(x), f(y))
        physical = pos & same(vx, vy)
        full = physical & amp
        observations = np.array(
            [
                amp,
                pos,
                physical,
                amp & same(np.cos(x) * vx, np.cos(y) * vy),
                full,
                full & same(np.cumsum(x), np.cumsum(y)),
            ]
        )
        metric, val = "max split", err.max()
        if j == 0:
            metric, val = "falling steps", (np.diff(f(d)) < 0).sum()
        if j in (1, 6, 7):
            metric, val = "position RMS", np.mean((y - d[::-1]) ** 2) ** 0.5
        yield (
            metric,
            val,
            dict(
                forward=d,
                signal=f(d),
                continued=f(x),
                reverse=f(y),
                position=y,
                error=err,
                equal=observations if j == 14 else None,
            ),
        )


def plot(ax, r):
    for i, a in zip((2, 4), ax):
        d = r[i]["data"]
        a.plot(d["forward"], d["continued"], "#1864ab", label="continued")
        a.plot(d["forward"], d["reverse"], "--", color="#e67700", label="reversed")
        a.set(
            xlabel="offset (rad)",
            ylabel="amplitude (1)",
            title=r[i]["id"] + " " + r[i]["case"],
        )
