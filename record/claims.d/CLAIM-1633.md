---
number: 1633
status: Active
formerly:
- CLAIM-tmpft7sl
title: 'Fast relaxation keeps a moving relation within M/a; bifurcation makes slow modes'
statement: >-
  Both directions of rate differences making structure have elementary
  witnesses at finite rates: if x relaxes at rate a toward a relation
  x = h(y) that the slower dynamics moves at speed at most M (‖Dh·g‖ ≤ M),
  the departure from the relation obeys ‖e(t)‖ ≤ e^(−at)‖e(0)‖ +
  (M/a)(1 − e^(−at)), so after the transient the relation holds to within
  M/a and the slow vector field is wrong by at most L·M/a at each instant;
  and in ż = μz − z³ the relaxation time is 1/|μ| below the transition and
  1/(2μ) above it, so a slow mode appears as the organization of the
  dynamics changes, with no rate difference put in by hand
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the run: a system of the stated form,
  with ‖Dh(y)g(x,y)‖ ≤ M on the region the trajectory stays in, whose
  departure e = x − h(y) exceeds e^(−at)‖e(0)‖ + (M/a)(1 − e^(−at)) at
  some time; or a relaxation rate of ż = μz − z³ at its stable
  equilibria other than |μ| (μ < 0) and 2μ (μ > 0). Not defeated by a
  trajectory error that grows over a long horizon: the claim bounds the
  instantaneous departure and the instantaneous error of the slow vector
  field, and says the accumulated error needs further conditions.
tags:
- complex-systems
- mathematics
- control-theory
date: '2026-12-02'
line:
- realizability
- formal-apparatus
works:
- organizational-origins-of-misalignment
corroborates:
- CLAIM-478
complements:
- CLAIM-331
grounds:
- LIT-1292
summary: >-
  A50 §§3.3.1–3.3.2 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), its Proposition 3.1 and
  the normal form that follows it: an elementary, checked derivation of
  what [CLAIM-478](CLAIM-478.md) asserts qualitatively, at finite rates and without
  [LIT-1638](../literature.d/LIT-1638.md) (unread) or the flagged proof in [LIT-1292](../literature.d/LIT-1292.md). The run (python3 -I,
  with a control that does not couple to the relation) is the
  assistant's. The wording is A's (ChatGPT, at A50 of the exchange
  "Branch · Branch · Propose Executive Summaries"); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-1088 — Proposed; the claim this corroborates and its live objection, cited with their standing -->
<!-- inactive-ok-file: LIT-1638 — Unfetched; cited for what it is standardly cited for -->

# CLAIM-1633: Fast relaxation keeps a moving relation within M/a; bifurcation makes slow modes

## The claim

**The bound (A50 §3.3.1).** Take ẋ = −a(x − h(y)), ẏ = g(x, y), a > 0.
A defines the deviation e(t) = x(t) − h(y(t)), so that "ė = −ae −
Dh(y)g(x,y)", and supposes "‖Dh(y)g(x,y)‖ ≤ M" over "the region and
horizon relevant to the inquiry". Variation of constants gives

‖e(t)‖ ≤ e^(−at)‖e(0)‖ + (M/a)(1 − e^(−at)) ≤ e^(−at)‖e(0)‖ + M/a.

A: "This establishes two distinguishable contributions to the deviation.
The first arises from the initial departure from the relation x = h(y). It
decays at rate a. The second arises because the relation toward which x
relaxes can itself change as y develops." If g is Lipschitz in x with
constant L, "‖g(x,y) − g(h(y),y)‖ ≤ L‖e‖", so the reduced description
ẏ ≈ g(h(y), y) is wrong by at most L·M/a at each instant after the
transient. A's Proposition 3.1: "A sufficiently rapid relaxation toward a
moving relation can make that relation an approximately maintained
constraint upon slower activity."

**The normal form (A50 §3.3.2).** For ż = μz − z³, "For μ < 0, the
equilibrium z = 0 is stable, with local relaxation rate |μ|", so τ = 1/|μ|
grows as μ → 0⁻. For μ > 0 the stable equilibria are z* = ±√μ, where
"μ − 3(z*)² = −2μ", so "τ = 1/(2μ)". "The emergence of a slow mode is then
a consequence of a transformation in the organization of the dynamics."
A: "Rate differences can make particular relations effective as
constraints. Changes in organization can produce new rate differences
through which different descriptions become appropriate."

Both steps were checked by hand: ė = ẋ − Dh·ẏ = −a(x − h) − Dh·g, and
f′(±√μ) = μ − 3μ = −2μ.

## The run

Run with python3 -I on 2026-12-02 (the assistant's, in this session). The
model takes h(y) = sin y and g(x, y) = 1 + 0.5 cos x, so M = 1.5; RK4 with
dt = 10⁻³ over t ≤ 20, five random starts per rate. The control is a
case like the uncoupled one A20 §2 of the exchange "Propose Executive
Summaries" set out: x relaxes as fast (a = 100) but toward 0, not toward a
relation that y moves.

```
bound check (worst e - bound must be <= ~0; late |e| vs M/a):
  a=   1: max(e-bound)=-1.89e-04  max late |e|=0.8292  M/a=1.5000
  a=   5: max(e-bound)=-8.57e-04  max late |e|=0.2839  M/a=0.3000
  a=  20: max(e-bound)=-3.24e-04  max late |e|=0.0747  M/a=0.0750
  a= 100: max(e-bound)=-2.67e-06  max late |e|=0.0150  M/a=0.0150
control (x relaxes fast to 0, not to h(y)): late max |x - h(y)| = 1.0 (stays O(1), not M/a)
normal form relaxation time (measured vs predicted):
  mu=-1.00: tau=1.000  predicted=1.000
  mu=-0.10: tau=10.000  predicted=10.000
  mu=-0.01: tau=100.000  predicted=100.000
  mu=+0.01: tau=50.000  predicted=50.000
  mu=+0.10: tau=5.000  predicted=5.000
  mu=+1.00: tau=0.500  predicted=0.500
```

The bound is never exceeded, and at large a it is nearly attained
(0.0150 against M/a = 0.0150), so M/a is the right order and not slack.
The control relaxes as fast and keeps no relation to y: a rate difference
without coupling to a moving relation makes no constraint.

The script:

```python
# F6: check A50 Prop 3.1's bound ||e(t)|| <= e^{-at}||e(0)|| + (M/a)(1-e^{-at})
# and the normal-form timescales of z' = mu z - z^3. Pure python, RK4.
import math, random

def rk4(f, s, dt):
    k1 = f(s); k2 = f([a + dt/2*b for a, b in zip(s, k1)])
    k3 = f([a + dt/2*b for a, b in zip(s, k2)]); k4 = f([a + dt*b for a, b in zip(s, k3)])
    return [a + dt/6*(b + 2*c + 2*d + e) for a, b, c, d, e in zip(s, k1, k2, k3, k4)]

# Model: x' = -a(x - h(y)), y' = g(x,y) with h(y)=sin(y), g = 1 + 0.5*cos(x) (so |g| <= 1.5, |h'| <= 1, M = 1.5)
def run(a, x0, y0, T=20.0, dt=1e-3):
    h = math.sin; dh = math.cos
    g = lambda x, y: 1 + 0.5*math.cos(x)
    M = 1.5
    f = lambda s: [-a*(s[0] - h(s[1])), g(s[0], s[1])]
    s = [x0, y0]; e0 = abs(x0 - h(y0)); worst = -1e9; maxlate = 0.0; t = 0.0
    n = int(T/dt)
    for i in range(n):
        s = rk4(f, s, dt); t += dt
        e = abs(s[0] - h(s[1]))
        bound = math.exp(-a*t)*e0 + (M/a)*(1 - math.exp(-a*t))
        worst = max(worst, e - bound)
        if t > 12/a: maxlate = max(maxlate, e)
    return worst, maxlate, M/a

print("bound check (worst e - bound must be <= ~0; late |e| vs M/a):")
random.seed(0)
for a in (1, 5, 20, 100):
    ws = []; ml = []
    for _ in range(5):
        w, m, Ma = run(a, random.uniform(-3, 3), random.uniform(-3, 3))
        ws.append(w); ml.append(m)
    print(f"  a={a:>4}: max(e-bound)={max(ws):+.2e}  max late |e|={max(ml):.4f}  M/a={Ma:.4f}")

# Control: no coupling to a relation. x' = -a x, target fixed at 0, but measure distance to sin(y): no constraint forms.
def control(a, T=10.0, dt=1e-3):
    f = lambda s: [-a*s[0], 1.0]
    s = [0.0, 0.0]; mx = 0.0; t = 0.0
    for i in range(int(T/dt)):
        s = rk4(f, s, dt); t += dt
        if t > 5/a: mx = max(mx, abs(s[0] - math.sin(s[1])))
    return mx
print("control (x relaxes fast to 0, not to h(y)): late max |x - h(y)| =", round(control(100), 4), "(stays O(1), not M/a)")

# Normal form z' = mu z - z^3: measure relaxation time from linearized decay of a small perturbation
def tau(mu, dt=1e-4):
    zs = math.sqrt(mu) if mu > 0 else 0.0
    z = zs + 1e-6; t = 0.0
    f = lambda s: [mu*s[0] - s[0]**3]
    target = 1e-6*math.exp(-1)
    while abs(z - zs) > target:
        z = rk4(f, [z], dt)[0]; t += dt
    return t
print("normal form relaxation time (measured vs predicted):")
for mu in (-1.0, -0.1, -0.01, 0.01, 0.1, 1.0):
    pred = 1/abs(mu) if mu < 0 else 1/(2*mu)
    print(f"  mu={mu:+.2f}: tau={tau(mu, dt=min(1e-3, 0.01*pred)):.3f}  predicted={pred:.3f}")
```

## Where it sits

- **[CLAIM-478](CLAIM-478.md)** (Proposed) asserts both halves qualitatively and grounds
  the first on Tikhonov and Fenichel ([LIT-1638](../literature.d/LIT-1638.md), unread) and on Bousquet et
  al. ([LIT-1292](../literature.d/LIT-1292.md)). This entry gives each half a held, checked witness at
  finite rates. It does not give the claim's interpretation, that these
  results are a way structure is made; it gives that interpretation its
  mathematics. The relation is `corroborates`: whether [CLAIM-478](CLAIM-478.md) should
  instead rest on this entry is the owner's call (the dated note of
  2026-12-02 on [CLAIM-478](CLAIM-478.md) proposes it).
- **The coupling condition.** The bound needs x to relax toward a relation
  h(y) that the slow variable moves. That is the wording A20 §2 of the
  exchange "Propose Executive Summaries" proposed adding to [CLAIM-478](CLAIM-478.md) ("where coupled dynamics
  settle into an attracting relation"), and the control shows why.
- **[CLAIM-1088](CLAIM-1088.md)** (Proposed), phase mixing closing a law with no rate
  difference, is untouched: this entry shows rate differences can suffice,
  not that they are needed.
- **[CLAIM-331](CLAIM-331.md)** says slowness marks a level; the normal form shows a slow
  mode made by a change of the dynamics' organization rather than given.

## What it does not say

- **Not a trajectory bound.** A: "Small local error does not independently
  establish small accumulated trajectory error." The slow trajectory of
  the reduced model can drift from the true one over a long horizon; a
  uniform bound needs further conditions (contraction of the slow
  dynamics, as in [LIT-1292](../literature.d/LIT-1292.md)).
- **Not that every rate difference makes a constraint.** A: "The result
  does not establish that every rate difference produces an effective
  constraint. The existence, stability and regularity of the relevant
  relation matter."
- **Not that the partition is found.** A, of Bousquet and Slotine: "The
  partition into fast and slow coordinates is supplied rather than
  independently discovered". So it is here.
- **Not that slowing near a transition makes new organization.** The
  normal form shows a slow mode appears; whether it comes to constrain
  the faster variables is [CLAIM-478](CLAIM-478.md)'s further claim (its defeater (b)).
