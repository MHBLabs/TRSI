from .core import State, replace
import json, numpy as np
from dataclasses import asdict


def save(u, g):
    return json.dumps([asdict(u), g.bit_generator.state], sort_keys=True).encode()


def load(blob):
    d, s = json.loads(blob)
    g = np.random.default_rng(0)
    g.bit_generator.state = s
    return State(**dict(d, m=tuple(d["m"]))), g


def partial(u, ref, fields):
    return replace(u, **{k: getattr(ref, k) for k in fields})


def run(c, scale):
    u = State(0, 1, (2,), 3)
    g = np.random.default_rng(c["seed"])
    snap = save(u, g)
    v = replace(u.step(), m=(2, 1), w=4)
    r, h = load(snap)
    fork = replace(r, p=2).step()
    for i, z in enumerate(
        [
            v,
            u.step().reverse().step(),
            r,
            partial(v, r, "q"),
            partial(v, r, "qpmw"),
            fork,
            State(0, 1, (2,), 3),
            u.step().reverse().step().reverse(),
            replace(u, w=9),
            r.step(),
            r,
        ]
    ):
        ref = u.step() if i == 9 else u
        history = [[u.q, u.p], [z.q, z.p]]
        if i == 7:
            history = [[0, 1], [1, 1], [1, -1], [0, -1], [0, 1]]
        if i == 6:
            history = [[0, 1]]
        # Separate trial tokens are external and have no input to the dynamics.
        reference_event = ("baseline", 0)
        tested_event = ("branch", i)
        checks = [
            z.q == ref.q,
            z.p == ref.p,
            (z.q, z.p) == (ref.q, ref.p),
            abs(z.q) == abs(ref.q),
            (z.m, z.w) == (ref.m, ref.w),
            z.m == ref.m,
            history == [[ref.q, ref.p]],
            tested_event == reference_event,
            save(z, h) == save(ref, g),
        ]
        data = dict(state=asdict(z), comparison=checks, history=history)
        if i == 10:
            data.update(
                first=g.integers(10, size=32 * scale),
                second=h.integers(10, size=32 * scale),
                fresh=np.random.default_rng(c["seed"] + 1).integers(
                    10, size=32 * scale
                ),
            )
        yield "equal predicates", sum(checks), data


def plot(ax, r):
    a, b = ax
    a.imshow([x["data"]["comparison"] for x in r], aspect="auto", cmap="PuBuGn")
    a.set(
        title="EXP-03 · equality (dark = yes)", ylabel="case index", xlabel="predicate"
    )
    a.set_xticks(
        range(9),
        ["q", "p", "qp", "obs", "info", "M", "hist", "event", "bytes"],
        rotation=45,
    )
    for i in [0, 5, 7]:
        d = r[i]["data"]["history"]
        b.plot(range(len(d)), [x[0] for x in d], "o--", label=r[i]["case"])
    b.set(title="EXP-03 · branches", xlabel="logged vertex", ylabel="q (1)")
