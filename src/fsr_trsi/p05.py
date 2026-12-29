import numpy as np


def first_reentry(frames, width=1.0, atol=1e-10):
    """Positions of labelled particles. Require exit separately for each test."""
    if width <= 0 or atol < 0:
        raise ValueError("Invalid spatial resolution")
    x0 = frames[0]
    cells = np.floor(x0 / width)
    tests = {
        "cells": lambda x: np.array_equal(np.floor(x / width), cells),
        "close": lambda x: np.max(np.abs(x - x0)) <= atol,
        "exact": lambda x: np.array_equal(x, x0),
    }
    out = {}
    for name, inside in tests.items():
        left = returned = None
        for i, x in enumerate(frames[1:], 1):
            if left is None:
                if not inside(x):
                    left = i
            elif inside(x):
                returned = i
                break
        out[name] = dict(exit=left, reentry=returned)
    return out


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
    # Matched free control for the coarse-return study, same observation window.
    if kind == 12:
        at_turn = x.copy(), v.copy()
        free = F.copy()
        for _ in range(steps):
            step()
            free.append(x.copy())
        x[:], v[:] = at_turn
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
    # Count the turning position only once. The intervention is after step T.
    visits = first_reentry(F + R[1:])
    return dict(
        n=n,
        steps=steps,
        dtype=dtype,
        error=error,
        fidelity=np.exp(-(error[-1] ** 2)),
        entropy=H,
        frames=F + R if n <= 10 else [],
        recurrence=visits["cells"]["reentry"],
        visits=visits,
        free_visits=first_reentry(free) if kind == 12 else None,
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
    from scipy.stats import t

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
                if i == 12:
                    def post_turn(visits):
                        return int((visits["cells"]["reentry"] or 0) > d["steps"])
                    vals.append(post_turn(d["visits"]) - post_turn(d["free_visits"]))
                else:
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
        metric = "post-turn first reentry rate difference" if i == 12 else "mean return RMS"
        yield metric, results[0]["mean"], results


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
