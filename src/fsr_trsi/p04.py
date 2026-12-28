def perceive(q, working, episode, semantic, trace):
    recognized = episode == q
    decision = recognized or semantic or trace or working == q
    return int(decision), q + (-1 if decision else 1)


def run(c, scale):
    for i, mask in enumerate(c["masks"]):
        trials = []
        for q in range(1, 1 + 8 * scale):
            for actual in [0, 1]:
                record = 1 - actual if i == 9 else actual
                w, e, s, t = [int(bool(mask & b)) * record for b in (8, 4, 2, 1)]
                args = [q, q * w, q * e, s, t]
                d, p = perceive(*args)
                other = perceive(q, 0, 0, 0, t)[0]
                trials.append([actual, d, p, w + e + s, t, other, actual, *args])
        a = sum(x == y for x, y, *_ in trials) / len(trials)
        fp = sum(y for x, y, *_ in trials if not x) * 2 / len(trials)
        fn = sum(1 - y for x, y, *_ in trials if x) * 2 / len(trials)
        yield (
            "accuracy",
            a,
            dict(
                trials=trials,
                FPR=fp,
                FNR=fn,
                delta=a - 0.5,
                disagreement=sum(r[1] != r[5] for r in trials) / len(trials),
            ),
        )


def plot(ax, r):
    for a, key in zip(ax, ["accuracy", "FPR"]):
        a.bar(
            range(1, 13),
            [x["value"] if key == "accuracy" else x["data"][key] for x in r],
            color="#7046a5",
        )
        a.set(title="EXP-04 · " + key, xlabel="case", ylabel="fraction")
        a.axhline(0.5, ls="--", color="gray")
