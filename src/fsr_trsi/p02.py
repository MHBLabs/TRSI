import numpy as np
from math import sin, cos


def simulate(
    model,
    n,
    method="rk4",
    T=4.0,
    q=0.8,
    drag=0.2,
    omega=1.3,
    eps=0.0,
    dtype="float64",
    reflect=True,
):
    if model not in range(6) or method not in ("euler", "rk4", "verlet", "symplectic"):
        raise ValueError("Unknown model or integration method")
    if method in ("verlet", "symplectic") and model not in (0, 3, 4):
        raise ValueError("This solver requires a single position-dependent force")
    h = T / n

    def rhs(t, u):
        x, v = u[:2]
        a = -x
        if model == 1:
            a -= drag * v
        if model == 2:
            a += 0.4 * cos(omega * t)
        if model == 4:
            a = -sin(x)
        if model == 5:
            y, w = u[2:]
            s = sin(x - y)
            c = cos(x - y)
            b = -2 * sin(x) - s * w * w
            d = -sin(y) + s * v * v
            return np.array(
                [v, (b - c * d) / (2 - c * c), w, (2 * d - c * b) / (2 - c * c)]
            )
        return np.array([v, a])

    def evolve(u, start, H, reverse_drive=False):
        out = [u.copy()]
        for i in range(n):
            t = start + i * H

            def f(b, z):
                return rhs(2 * T - b if reverse_drive else b, z)

            a = f(t, u)
            if method == "euler":
                z = u + H * a
            elif method in ("verlet", "symplectic"):
                z = u.copy()
                z[1] += H * a[1] * (0.5 if method == "verlet" else 1)
                z[0] += H * z[1]
                if method == "verlet":
                    z[1] += H * f(t + H, z)[1] / 2
            else:
                b = f(t + H / 2, u + H * a / 2)
                c = f(t + H / 2, u + H * b / 2)
                d = f(t + H, u + H * c)
                z = u + H * (a + 2 * b + 2 * c + d) / 6
            u = z.astype(dtype)
            out.append(u)
        return np.array(out)

    u = np.array([q, 0.3] + ([-0.4, 0.2] if model == 5 else []), dtype=dtype)
    F = evolve(u, 0, h)
    v = F[-1].copy()
    v[1::2] *= -1
    v[1] += eps
    R = evolve(v, T, h, reflect)
    B = evolve(F[-1], T, -h)

    def momentum(A):
        if model != 5:
            return A[:, 1::2]
        x, v, y, w = A.T
        c = np.cos(x - y)
        return np.c_[2 * v + c * w, w + c * v]

    x, v = F.T[:2]
    E = (x * x + v * v) / 2
    if model == 4:
        E = 1 - np.cos(x) + v * v / 2
    if model == 5:
        y, w = F.T[2:]
        E = v * v + w * w / 2 + v * w * np.cos(x - y) - 2 * np.cos(x) - np.cos(y)

    def rms(z):
        return np.sqrt(np.mean(z * z))

    p = momentum(F)[::-1]
    r = momentum(R)
    stats = dict(
        q=rms((R - F[::-1])[:, ::2]),
        p=rms(r + p),
        direct=rms(r - p),
        drift=max(abs(E - E[0])),
        back=rms(B[-1] - u),
        final=rms(R[-1, ::2] - u[::2]),
        velocity=rms(R[:, 1::2] + F[::-1, 1::2]),
    )
    if model in (0, 3):
        stats.update(
            analytic=abs(x[-1] - q * cos(T) - 0.3 * sin(T)),
            phase=abs(np.angle((x[-1] - 1j * v[-1]) / (q - 0.3j) * np.exp(-1j * T))),
        )
    return stats, F, R, E


def run(c, scale):
    for m in range(6):
        trials = []
        for method in (
            ["euler", "symplectic", "verlet", "rk4"]
            if m in (0, 3, 4)
            else ["euler", "rk4"]
        ):
            for factor in [1, 2, 4]:
                kw = dict(method=method, n=c["steps"] * scale * factor)
                s, F, R, E = simulate(m, **kw)
                trials.append(dict(**kw, **s))
        for opt in [
            dict(q=1.2, T=6),
            dict(dtype="float32"),
            dict(eps=0.001),
            dict(drag=0.5, omega=2, reflect=False),
        ]:
            s, *_ = simulate(m, kw["n"], **opt)
            trials.append(dict(options=opt, **s))
        yield "RK4 q RMS", trials[-5]["q"], dict(sweep=trials, F=F, R=R, energy=E)


def plot(ax, r):
    for a, i in zip(ax, [0, 1]):
        d = r[i]["data"]
        a.plot(d["F"][:, 0], label="forward")
        a.plot(d["R"][::-1, 0], "--", label="reverse aligned")
        a.set(
            xlabel="step", ylabel="position (1)", title=r[i]["id"] + " " + r[i]["case"]
        )
