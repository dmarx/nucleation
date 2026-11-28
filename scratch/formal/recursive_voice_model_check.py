"""Check of the recursive voice model in A16 §15 of the exchange
"Hyper Palatable Foods Explained" (ChatGPT, 2026-11-28), as its widget
implements it, for CLAIM-tmpq93ug and CASE-tmpwq77a.

Widget update, per opportunity t (initial r=.45, e=.55, d=.55):
  p = sigmoid(6 * (d - .4 - r + .65 e))
  r <- r + lr * p * (risk - r)
  e <- e + lr * p * (impact - e)
  d <- clip(d + .035 - .16 * p * impact * d, 0, 1)

Run with: python3 -I scratch/formal/recursive_voice_model_check.py
"""
import math


def sig(x):
    return 1 / (1 + math.exp(-x))


def run(state, risk, impact, lr, steps):
    r, e, d = state
    rows = []
    for t in range(steps + 1):
        p = sig(6 * (d - .4 - r + .65 * e))
        rows.append((t, r, e, d, p))
        r = r + lr * p * (risk - r)
        e = e + lr * p * (impact - e)
        d = max(0.0, min(1.0, d + .035 - .16 * p * impact * d))
    return rows, (r, e, d)


def first(rows, threshold):
    return next((t for t, *_rest, p in rows if p >= threshold), None)


START = (.45, .55, .55)
PRESETS = {"responsive": (.1, .85), "punitive": (.9, .1),
           "safe but ineffectual": (.1, .05)}

print("1. The widget's presets after 24 opportunities (lr = .25)")
for name, (risk, impact) in PRESETS.items():
    t, r, e, d, p = run(START, risk, impact, .25, 24)[0][-1]
    print(f"   {name:21s} r={r:.2f} e={e:.2f} d={d:.2f} p={p:.2f}")

print("2. Recovery after reform: 200 punitive opportunities, then responsive")
for lr in (.05, .25):
    _, hist = run(START, .9, .1, lr, 200)
    after = run(hist, .1, .85, lr, 2000)[0]
    fresh = run(START, .1, .85, lr, 2000)[0]
    print(f"   lr={lr}: history r={hist[0]:.2f} e={hist[1]:.2f} d={hist[2]:.2f};"
          f" p>=.5 after {first(after, .5)} (fresh start {first(fresh, .5)}),"
          f" p>=.9 after {first(after, .9)} (fresh start {first(fresh, .9)})")
    pinf = after[-1][4]
    near = lambda rows: next(t for t, *_x, p in rows if abs(p - pinf) <= .05 * pinf and all(abs(q[4] - pinf) <= .05 * pinf for q in rows[t:]))
    print(f"   lr={lr}: long-run p={pinf:.3f}; within 5% of it for good after {near(after)} from the punitive history, {near(fresh)} from a fresh start")

print("3. Long-run state from different histories, same governance (risk=impact=.5)")
for s in [(.9, .1, 1.0), (.1, .85, 0.0), START]:
    print("   start", s, "-> r=%.3f e=%.3f d=%.3f" % run(s, .5, .5, .25, 5000)[1])

print("4. Under punitive governance, does accumulated discrepancy break through?")
rows = run(START, .9, .1, .25, 400)[0]
rise = max(rows[i + 1][4] - rows[i][4] for i in range(len(rows) - 1))
print("   p at t=0,24,100,400:", [round(rows[t][4], 3) for t in (0, 24, 100, 400)],
      "largest one-step rise in p:", round(rise, 4))
print("   ceiling on p with d clipped at 1: sigmoid(6*(.6 - risk + .65*impact)) =",
      round(sig(6 * (.6 - .9 + .65 * .1)), 3))

print("5. How much of the lag is silence starving the evidence? Same model with")
print("   expectations updated at every opportunity, not in proportion to p")


def run_unscaled(state, risk, impact, lr, steps):
    r, e, d = state
    rows = []
    for t in range(steps + 1):
        p = sig(6 * (d - .4 - r + .65 * e))
        rows.append((t, r, e, d, p))
        r = r + lr * (risk - r)
        e = e + lr * (impact - e)
        d = max(0.0, min(1.0, d + .035 - .16 * p * impact * d))
    return rows, (r, e, d)


for lr in (.05, .25):
    _, hist = run(START, .9, .1, lr, 200)
    for name, f in (("scaled by p (A16)", run), ("unscaled", run_unscaled)):
        rows = f(hist, .1, .85, lr, 2000)[0]
        pinf = rows[-1][4]
        t = next(t for t, *_x, p in rows if all(abs(q[4] - pinf) <= .05 * pinf for q in rows[t:]))
        print(f"   lr={lr} {name:18s}: within 5% of long-run p after {t}")
