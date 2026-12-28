from scipy.integrate import solve_ivp
import numpy as np
from .p02 import simulate
from .p04 import perceive
from .p07 import measure


def run(c, scale):
    n = scale * 100
    sol = solve_ivp(
        lambda t, y: [y[1], -y[0]],
        (0, 4),
        [0.8, 0.3],
        method="DOP853",
        rtol=1e-12,
        atol=1e-14,
        t_eval=np.linspace(0, 4, n + 1),
    )
    assert sol.success
    diff = np.abs(sol.y[0] - simulate(0, n)[1][:, 0])
    yield "max q delta", max(diff), diff
    grid = [simulate(0, n * i)[0]["analytic"] for i in [1, 2, 4]]
    yield "order", np.log2(grid[0] / grid[1]), grid
    d = [perceive(i, 0, 0, 0, 0) for i in range(1, 65)]
    yield (
        "repeat disagreements",
        sum(x != perceive(i, 0, 0, 0, 0) for i, x in enumerate(d, 1)),
        d,
    )
    x = list(range(16))
    a = [measure(x, [z >> j for z in x])["accuracy"] for j in range(5)]
    yield "max delta", max(abs(v - 2 ** (-i)) for i, v in enumerate(a)), a
    pairs = [(x, y, x, x ^ y, x ^ (x ^ y)) for x in range(2) for y in range(2)]
    yield "logic failures", sum(r[1] != r[-1] for r in pairs), pairs


def plot(ax, r):
    a, b = ax
    a.plot(r[0]["data"], color="#ba3547")
    a.set(
        title="EXP-08-001 · DOP853 vs RK4", xlabel="step", ylabel="absolute error (1)"
    )
    b.loglog([1, 2, 4], r[1]["data"], "o-")
    b.set(
        title="EXP-08-002 · analytic", xlabel="refinement", ylabel="endpoint error (1)"
    )
