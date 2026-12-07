---
number: 442
status: Active
formerly:
- CASE-tmprc3o9
title: 'A faithful component raises an unjustified burden'
statement: >-
  A component realizes an organization's fixed direction x at intensity
  y = fx, where f is its fidelity; the realized activity yields the
  organization a benefit ry and imposes on another participant an
  unjustified burden hy, so raising fidelity raises both (∂R/∂f = rx,
  ∂H/∂f = hx), and with success probability p and harm h per success the
  expected burden ph rises at rate h; with h = 0, a justified purpose, the
  same rise in fidelity adds no burden
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: fictional
kind: construction
tags:
- society-and-governance
- ethics
- mathematics
date: '2026-12-02'
line:
- distributed-agency
- rightful-power
works:
- organizational-origins-of-misalignment
illustrates:
- CLAIM-1357
summary: >-
  A's constructions, from A46 §1.2 and A58 §§7.10.1 to 7.10.3 of the
  exchange "Branch · Branch · Propose Executive Summaries" (ChatGPT,
  2026-11-30 to 2026-12-01), from the manuscript sketch: [CLAIM-1357](../claims.d/CLAIM-1357.md)'s "Why
  the second half follows" in symbols, with the burden stipulated linear.
  A46's closing note calls it "a direct separating argument supporting
  [CLAIM-1357](../claims.d/CLAIM-1357.md), not an empirical result". The run, its controls and its limit
  (a non-monotone burden) are the assistant's (Claude, in this session).
  Outline item F5 of the work organizational-origins-of-misalignment. The
  constructions are A's (ChatGPT, at A46 and A58 of the exchange "Branch ·
  Branch · Propose Executive Summaries"); adopting them is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1357 — Proposed; the claim this case states in symbols -->

# CASE-442: A faithful component raises an unjustified burden

## The case

**The fidelity construction** (A46 §1.2). "Suppose an organization directs
a component to perform an activity at intensity x, where x ranges from zero
to one. Let f, also ranging from zero to one, denote the component's
fidelity to that direction. Under a simplified realization mechanism, the
implemented intensity is y = fx." The activity yields the directing
organization R(y) = ry "and imposes an independently unjustified burden
upon another participant, H(y) = hy, where r and h are positive constants.
Holding the organization's direction fixed at x > 0, increasing fidelity
increases both the realized benefit and the unjustified burden: ∂R/∂f = rx
> 0, ∂H/∂f = hx > 0." "No defect of fidelity is needed to explain the
latter result."

**The amplification construction** (A58 §7.10.3). An activity "produces a
normatively significant adverse consequence h > 0 per successful
realization"; with p the probability that the component follows the
instruction, "E[H] = ph. Consequently, dE[H]/dp = h > 0." Its control is
A's: "Where the organization's purpose and the conditions of its
realization are justified, improved reliability can instead contribute to
alignment."

**The verbal construction** (A58 §7.10.1). Process A maximizes output,
process B minimizes recorded expenditure; B transfers maintenance work "to
another participant outside the accounting boundary". "Both processes can
improve their local performance while the encompassing arrangement becomes
normatively less adequate." A58 §7.10.2 states the general form,
Proposition 7.4: "Optimality relative to every local objective does not
independently establish normative admissibility of the encompassing
realization."

## The run

Run with `python3 -I` on 2026-12-02 (exact rationals, central
differences):

```python
# F5: A46 s1.2 fidelity construction and A58 s7.10.3 amplification, with controls.
from fractions import Fraction as Fr
def grad(F, f, x, eps=Fr(1,1000)):
    return (F(f+eps, x) - F(f-eps, x)) / (2*eps)
def run(r, h, x, f, burden='linear'):
    y = lambda f, x: f*x
    R = lambda f, x: r*y(f, x)
    if burden == 'linear':   H = lambda f, x: h*y(f, x)
    elif burden == 'concave': H = lambda f, x: h*y(f, x)*(1-y(f, x))  # limit check, not A's
    return grad(R, f, x), grad(H, f, x)
print("A46 s1.2: y=fx, R=ry, H=hy; dR/df, dH/df")
for (r,h,x,f,b,lab) in [(2,1,Fr(1,2),Fr(1,2),'linear','case r=2,h=1,x=1/2'),
                        (2,1,1,Fr(9,10),'linear','case x=1, f=0.9'),
                        (2,0,Fr(1,2),Fr(1,2),'linear','control h=0'),
                        (2,1,0,Fr(1,2),'linear','control x=0 (no direction)'),
                        (2,1,1,Fr(1,4),'concave','limit: H=hy(1-y), y=1/4'),
                        (2,1,1,Fr(3,4),'concave','limit: H=hy(1-y), y=3/4')]:
    dR, dH = run(r,h,x,f,b)
    print(f"  {lab:32s} dR/df={float(dR):+.3f} (rx={float(r*x):.3f})  dH/df={float(dH):+.3f}")
print("A58 s7.10.3: E[H]=p*h; dE/dp")
for h, lab in [(1,'case h=1'),(Fr(5,2),'case h=2.5'),(0,'control h=0 (justified purpose)'),(-1,'control h=-1 (beneficial)')]:
    E = lambda p: p*h
    d = (E(Fr(6,10))-E(Fr(4,10)))/Fr(2,10)
    print(f"  {lab:32s} dE[H]/dp={float(d):+.3f}")
# A58 s7.10.1: two local scores improve, the affected party's burden rises
before = dict(output=10, recorded_cost=8, displaced=0)
after  = dict(output=12, recorded_cost=6, displaced=3)
print("A58 s7.10.1: A's score", before['output'],'->',after['output'],
      "; B's score (-cost)", -before['recorded_cost'],'->',-after['recorded_cost'],
      "; displaced burden", before['displaced'],'->',after['displaced'])
ctrl = dict(output=12, recorded_cost=6, displaced=0)
print("  control (saving is real, nothing displaced): displaced", ctrl['displaced'])
```

| run | ∂R/∂f (or score) | ∂H/∂f (or burden) |
|---|---|---|
| r = 2, h = 1, x = 1/2 | +1.0 (= rx) | +0.5 (= hx) |
| r = 2, h = 1, x = 1, f = 0.9 | +2.0 | +1.0 |
| control h = 0 | +1.0 | 0 |
| control x = 0, no direction | 0 | 0 |
| limit: H = hy(1 − y), y = 1/4 | +2.0 | +0.5 |
| limit: H = hy(1 − y), y = 3/4 | +2.0 | −0.5 |
| E[H] = ph, h = 1 or 2.5 | | dE[H]/dp = +1.0, +2.5 |
| control h = 0 (justified), h = −1 (beneficial) | | 0, −1.0 |
| §7.10.1 with stipulated numbers: output 10 → 12, cost 8 → 6 | both scores rise | displaced burden 0 → 3 |
| control: the saving is real | both scores rise | 0 |

The numbers for §7.10.1 are the assistant's; A gives none.

## What it can show

A non-implication, as A says: "It establishes a non-implication rather than
a general empirical account of the relationship between component
performance and organizational adequacy." Raising a component's fidelity
to a fixed direction can raise an unjustified burden, so fidelity at one
level does not entail adequacy at the level above ([CLAIM-1357](../claims.d/CLAIM-1357.md)'s second
half). The controls show the sign comes from the direction, not from
fidelity: with h = 0 the same rise adds nothing, and with h < 0 it helps.

## What it cannot show

- That improving reliability generally increases harm (A58: "It does not
  establish that improving model reliability generally increases harm").
- Anything once the burden is not monotone in the realized activity. The
  limit rows, the assistant's, show that with H = hy(1 − y) raising
  fidelity raises the burden at y = 1/4 and lowers it at y = 3/4. The
  construction holds for a burden that rises with what is realized, which
  is what "linear" stipulates.
- How often organizations' directions carry such burdens; its standing is
  fictional.
