from collections import Counter
import math


def entropy(x):
    return -sum((n / len(x)) * math.log2(n / len(x)) for n in Counter(x).values())


def measure(x, y):
    h = entropy(x)
    res = entropy(list(zip(x, y))) - entropy(y)
    decoder = {
        v: Counter(a for a, b in zip(x, y) if b == v).most_common(1)[0][0]
        for v in set(y)
    }
    guess = [decoder[b] for b in y]
    return dict(
        H=h,
        conditional=res,
        MI=h - res,
        recovery=1 - res / h,
        accuracy=sum(a == b for a, b in zip(x, guess)) / len(x),
        guess=guess,
        observed=y,
    )


def run(c, scale):
    b = c["bits"]
    N = 2**b
    X = list(range(N))
    for i in range(12):
        x = X if i != 11 else [j % 2 for j in X]
        chan = [
            lambda a: a,
            lambda a: 0,
            lambda a: a % 4,
            lambda a: a // 2,
            lambda a: (0, a),
            lambda a: a // 4,
            lambda a: ((a + 1) % N) // 2,
            lambda a: a % 2,
            lambda a: a * a % N,
            lambda a: (a // 2, (a % 2) ^ (a // 2 % 2)),
            lambda a: (a // 2, a % 2),
            lambda a: a,
        ]
        d = measure(x, list(map(chan[i], x)))
        d["source"] = x
        if i == 5:
            d["curve"] = [
                measure(X, [a // 2**k for a in X])["conditional"] for k in range(b + 1)
            ]
        if i in (4, 10):
            d["local"] = measure(x, [z[0] for z in d["observed"]])
        if i == 11:
            d["erased"] = measure(x, [0] * N)
        yield "conditional bits", d["conditional"], d


def plot(ax, r):
    a, b = ax
    a.bar(range(1, 13), [x["value"] for x in r], color="#7046a5")
    a.set(title="EXP-07 · missing information", xlabel="case", ylabel="H(X|Y) (bit)")
    b.plot(r[5]["data"]["curve"], "o-")
    b.set(
        title="EXP-07-006 · resolution",
        xlabel="discarded low bits",
        ylabel="H(X|Y) (bit)",
    )
