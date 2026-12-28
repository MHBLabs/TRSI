import numpy as np
from graphlib import TopologicalSorter


def run(c, scale):
    p = c["period"]
    n = np.arange(4 * p * scale + 1)
    turn = np.minimum(n, n[-1] - n)
    for i in range(13):
        x = np.zeros_like(n) if i == 0 else turn if i in (4, 5) else n
        clock = np.zeros_like(n) if i in (0, 1) else turn if i in (3, 5) else n.copy()
        aux = [0.0]
        for tick in clock[1:]:
            aux.append(aux[-1] + (1.05 if i == 6 else 1) + 0.02 * (tick - 1 - aux[-1]))
        if i == 0:
            aux = [0.0] * len(n)
        if i == 7:
            clock = clock % (n[-1] // 2)
        phase = clock % p
        reading = {
            2: np.zeros_like(n),
            8: phase,
            11: np.sin(2 * np.pi * phase / p).round(10),
            12: np.log1p(clock),
        }.get(i, clock)
        # Event-driven clock model advances only on a tick.
        relational = None
        if i in (9, 10):
            counter = 0
            samples = []
            for _ in range(len(n)):
                cycles, angle = divmod(counter, p)
                samples.append(cycles * p + angle)
                counter += 1
            hidden = np.arange(len(n)) ** 2 if i == 9 else np.arange(len(n))
            relational = dict(
                predicted=samples,
                hidden_parameter=hidden,
                max_error=max(abs(np.array(samples) - x)),
            )
        relation = {}
        for a, b in zip(reading, x):
            relation.setdefault(float(a), set()).add(int(b))
        y = np.sin(2 * np.pi * x / p)
        paths = {}
        for j, z in enumerate([y, 2 * y, y**3, y[::2], y + 0.01 * (-1.0) ** n]):
            paths[str(j)] = np.r_[0, np.cumsum(abs(np.diff(z)))]
        graph = {
            "start": [],
            "read": ["start"],
            "move": ["start"],
            "compare": ["read", "move"],
        }
        events = list(TopologicalSorter(graph).static_order()) if i else []
        yield (
            "ambiguous readings",
            sum(len(b) > 1 for b in relation.values()),
            dict(
                clock=clock,
                phase=phase,
                reading=reading,
                aux=aux,
                system=x,
                paths=paths,
                dependencies=graph,
                events=events,
                relational=relational,
                relation=[[a, sorted(b)] for a, b in relation.items()],
            ),
        )


def plot(ax, r):
    for a, i in zip(ax, [5, 8]):
        d = r[i]["data"]
        a.scatter(d["reading"], d["system"], s=9)
        a.set(
            title=r[i]["id"] + " " + r[i]["case"],
            xlabel="clock reading",
            ylabel="system coordinate",
        )
