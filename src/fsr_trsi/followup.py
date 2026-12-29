"""Post-v1 controls. Run with python -m fsr_trsi.followup. No baseline writes."""

import json
from math import pi
import numpy as np
from .p02 import simulate
from .p05 import chain


def observations(q, steps):
    """Walk a ring. Memory records visited sites and a tile retains footprints."""
    seen, floor = [], set()
    for _ in range(steps):
        seen.append(q)
        floor.add(q)
        q = (q + 1) % 17
    return q, tuple(seen), frozenset(floor)


def recognize(q, seen, floor):
    # A local rule. A natural lap can also trigger it.
    return int(q in seen or q in floor)


def observer():
    scores = {}
    for case, keep_m, keep_w in [
        ("A", True, True), ("B", False, True),
        ("C", True, False), ("D", False, False),
    ]:
        pairs = []
        for q in range(17):
            original = observations(q, 0)
            _, seen, floor = observations(q, 5)
            restored = (q, seen if keep_m else (), floor if keep_w else frozenset())
            pairs.append((original, restored))
        correct = sum(1 - recognize(*a) + recognize(*b) for a, b in pairs)
        scores[case] = dict(accuracy=correct / (2 * len(pairs)),
                            identical=sum(a == b for a, b in pairs))
    scores["false_positive_free_lap"] = sum(
        recognize(*observations(q, 17)) for q in range(17)
    ) / 17
    return scores


def oscillator(omega, phase, intervals):
    """Independent unit amplitude oscillator, observed as (position, velocity)."""
    z = np.exp(1j * phase)
    result = []
    for dt in intervals:
        z *= np.exp(1j * omega * dt)
        result.append((z.imag, omega * z.real))
    return np.array(result)


def predict(clock, calibration):
    """Input is a sequence of A states. Phase unwrapping requires small gaps."""
    phi = np.unwrap(np.arctan2(clock[:, 0], clock[:, 1]))
    return np.sin(calibration[0] * phi + calibration[1])


def clocks(seed=32):
    rng = np.random.default_rng(seed)
    dt = rng.uniform(.03, .15, 512)
    a = oscillator(1, .2, dt)
    b = oscillator(1.37, -.4, dt)
    cut = 128
    phase_a = np.unwrap(np.arctan2(a[:cut, 0], a[:cut, 1]))
    phase_b = np.unwrap(np.arctan2(b[:cut, 0], b[:cut, 1] / 1.37))
    fit = np.polyfit(phase_a, phase_b, 1)
    frozen = a.copy()
    frozen[cut:] = frozen[cut - 1]
    clipped = a.copy()
    clipped[:, 1] = abs(clipped[:, 1])
    gaps = np.where(np.arange(len(dt)) == cut + 10, 4.0, dt)
    drift = np.where(np.arange(len(dt)) >= cut, 1.1 * dt, dt)
    variants = {
        "clean": (a, b),
        "noise": (a + rng.normal(0, .03, a.shape), b),
        "frozen_A": (frozen, b),
        "lost_direction": (clipped, b),
        "drift_A": (oscillator(1, .2, drift), b),
        "missed_interval": (oscillator(1, .2, gaps), oscillator(1.37, -.4, gaps)),
    }
    return {
        key: float(np.sqrt(np.mean((predict(c, fit)[cut:] - y[cut:, 0]) ** 2)))
        for key, (c, y) in variants.items()
    }


def audit():
    offsets = np.linspace(0, 2 * pi, 1001)
    signal = [
        float(max(abs(np.sin(x + k * offsets) - np.sin(x - offsets))))
        for x, k in [(2*pi, -1), (2*pi, 1), (2*pi, -1.01), (pi/2, -1), (pi/2, 1)]
    ]
    errors = {}
    for n in (100, 200, 400, 1000):
        s, f, _, _ = simulate(0, n)
        t = np.linspace(0, 4, n + 1)
        errors[n] = dict(grid_max=max(abs(f[:, 0] - .8*np.cos(t) - .3*np.sin(t))),
                         q=s["q"], direct=s["direct"], reversed_p=s["p"])
    visits = []
    for seed in range(32, 40):
        d = chain(seed, kind=12)
        visits.append([d[k]["cells"] for k in ("visits", "free_visits")])
    return dict(signal=signal, harmonic=errors, observer=observer(),
                holdout_rmse=clocks(), echo_and_free=visits)


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, allow_nan=False))
