"""Check of the "Recursive affective regulation" widget in A22 §10 of the
exchange "Hyper Palatable Foods Explained" (ChatGPT, 2026-11-28).

The update rules are transcribed from the widget's code as the exchange
shows it. Run with `python3 -I scratch/formal/addiction_regulation_model_check.py`.
Filed with the claim "In the regulation model of the exchange, rising
distress is stipulated drift, and only the burden term makes the activity
produce its own demand".
"""
import math


def clip(x):
    return max(0.0, min(1.0, x))


def run(relief, burden, alternative, steps=40):
    d, w, k = 0.45, 0.3, 0.5  # distress, learned bias, alternative capacity
    out = []
    for t in range(steps + 1):
        p = 1 / (1 + math.exp(-5 * (w + relief * d - alternative * k - 0.25)))
        out.append((t, d, w, k, p))
        d_new = clip(d + 0.04 + 0.11 * burden * p - 0.12 * relief * p * d
                     - 0.14 * alternative * (1 - p) * k * d)
        w_new = clip(w + 0.12 * p * (relief - w) - 0.04 * (1 - p) * w)
        k_new = clip(k + 0.09 * (1 - p) * (1 - k) - 0.05 * p * k)
        d, w, k = d_new, w_new, k_new
    return out


def final(relief, burden, alternative):
    t, d, w, k, p = run(relief, burden, alternative)[-1]
    return round(d, 2), round(w, 2), round(k, 2), round(p, 2)


if __name__ == "__main__":
    cases = {
        "default (.75, .55, .35)": (0.75, 0.55, 0.35),
        "preset: self-reinforcing dependence": (0.85, 0.85, 0.2),
        "preset: strong alternatives": (0.55, 0.1, 0.95),
        "default, burden 0": (0.75, 0.0, 0.35),
        "default, relief 0": (0.0, 0.55, 0.35),
    }
    for name, args in cases.items():
        print(f"{name:38s} d, w, k, p at step 40 = {final(*args)}")
    r = run(0.75, 0.55, 0.35)
    print("default: distress reaches 1 at step",
          next(t for t, d, *_ in r if d >= 0.999))
    for rel in (0.3, 0.5, 0.9):
        print(f"relief {rel}: learned bias w at step 40 = {final(rel, .55, .35)[1]}")
    # With p = 1 the distress equilibrium is d* = (.04 + .11 b) / (.12 r).
    for b, rel in ((0.55, 0.75), (0.0, 0.75)):
        print(f"d* at p=1, burden {b}, relief {rel}: {(.04 + .11 * b) / (.12 * rel):.3f}")
