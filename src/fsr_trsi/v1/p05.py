import numpy as np
from scipy.stats import t


def chain(seed, n=10, steps=80, kind=0, dtype="float64", spring=0.4, eps=1e-5):
    g = np.random.default_rng(seed)
    x = g.uniform(-1, 1, (n, 2)).astype(dtype)
    v = g.normal(size=x.shape).astype(dtype)
    mass = np.ones((n, 1))
    h = 0.02

    def force():
        return (spring * (np.roll(x, 1, 0) + np.roll(x, -1, 0) - 2 * x) - x) / mass

    def step():
        v[:] += h * force() / 2
        x[:] += h * v
        v[:] += h * force() / 2
        if kind == 5:
            v[:] *= 0.999
        if kind == 6:
            v[:] += g.normal(scale=eps, size=v.shape)

    def entropy():
        p = np.histogram2d(*x.T, bins=8, range=[[-5, 5]] * 2)[0].flatten() / n
        return -sum(p[p > 0] * np.log2(p[p > 0]))

    F = [x.copy()]
    H = [entropy()]
    for _ in range(steps):
        step()
        F.append(x.copy())
        H.append(entropy())
    v *= -1
    if kind == 1:
        v[0] *= -1
    if kind == 11:
        v[n // 2 :] *= -1
    if kind == 2:
        v[0, 0] += eps
    if kind == 3:
        x[0, 0] += eps
    R = [x.copy()]
    for _ in range(steps):
        step()
        R.append(x.copy())
        H.append(entropy())
    error = np.mean((np.array(R) - F[::-1]) ** 2, axis=(1, 2)) ** 0.5
    return dict(
        n=n,
        steps=steps,
        dtype=dtype,
        error=error,
        fidelity=np.exp(-(error[-1] ** 2)),
        entropy=H,
        frames=F + R if n <= 10 else [],
        recurrence=next(
            (
                i
                for i, y in enumerate((F + R)[1:], 1)
                if np.array_equal(np.floor(y), np.floor(F[0]))
            ),
            None,
        ),
    )


def maps(k, eps=1e-9):
    x = np.array([0.25, 0.375])
    A = np.array([[1 + k, 1], [k, 1]])
    B = np.array([[1, -1], [-k, 1 + k]])
    F = [x]
    for _ in range(24):
        F.append(A @ F[-1] % 1)
    z = F[-1] + [eps, 0]
    err = []
    for y in F[::-1]:
        err.append(np.linalg.norm((z - y + 0.5) % 1 - 0.5))
        z = B @ z % 1
    return err


def run(c, scale):
    for i in range(13):
        if i == 9:
            a, b = maps(0), maps(1)
            yield "peak gain", max(b) / 1e-9, dict(shear=a, cat=b)
            continue
        if i == 10:
            u = np.arange(97)
            v = np.roll(u, 1)
            a, b = u, v
            for _ in range(100):
                a, b = (2 * a + b) % 97, (a + b) % 97
            for _ in range(100):
                a, b = (a - b) % 97, (-a + 2 * b) % 97
            yield "mismatches", sum((a != u) | (b != v)), dict(x=a, y=b)
            continue
        opts = [{}]
        if i == 4:
            opts = [dict(dtype=d) for d in ["float32", "float64"]]
        if i == 7:
            opts = [dict(n=n) for n in c["counts"]]
        if i == 8:
            opts = [dict(steps=n) for n in [20, 80, 240]]
        if i in (2, 3):
            opts = [dict(eps=e) for e in [1e-7, 1e-5, 0.01]]
        results = []
        for opt in opts:
            vals = []
            for j in range(4 * scale):
                d = chain(c["seed"] + j, kind=i, **opt)
                if not j:
                    sample = d
                vals.append(float(d["error"][-1]))
            results.append(
                dict(
                    params=opt,
                    example=sample,
                    values=vals,
                    mean=np.mean(vals),
                    half95=t.ppf(0.975, len(vals) - 1)
                    * np.std(vals, ddof=1)
                    / np.sqrt(len(vals)),
                )
            )
        yield "mean return RMS", results[0]["mean"], results


def plot(ax, r):
    a, b = ax
    for key, v in r[9]["data"].items():
        a.semilogy(v, label=key)
    a.set(
        title="EXP-05-010 · inverse sensitivity",
        xlabel="inverse steps",
        ylabel="torus distance",
    )
    b.plot(r[0]["data"][0]["example"]["entropy"])
    b.set(title="EXP-05-001 · occupation", xlabel="step", ylabel="entropy (bit)")
