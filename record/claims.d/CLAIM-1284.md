---
number: 1284
status: Active
formerly:
- CLAIM-tmpjg5gx
title: 'Reliance can stabilize a norm'
short_label: "Reliance steadies norms"
statement: >-
  A norm can be stabilized by the reliance it attracts: compliance makes a
  practice predictable, others specialize around it, and their stake in its
  continuation funds its maintenance, which raises compliance, so a practice
  established past a threshold can persist where a weakly established one
  would not, and can outlast a weakening of the reasons that first supported
  it
version: 4
history:
- version: 2
  date: '2026-11-24'
  note: >-
    A dated note corrects the gap note's narrowing, at the owner's
    objection (CLAIM-1245): the model lets an established norm outlast
    the loss of most of its baseline support, so it supports A22's
    sentence on outlasting a justification. No change of title or status.
- version: 4
  date: '2026-12-07'
  note: status
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that, in the cases the claim covers, the persistence of norms
  around which much activity has specialized is fully explained without the
  reliance loop, by conformity, sanctions or coordination payoffs that do
  not depend on how much has been built on the norm, so that varying the
  amount of dependent investment while holding those fixed leaves the
  norm's persistence unchanged; or a showing that norms with heavy dependent
  investment do not persist after their original reasons weaken any more
  often than norms without it.
tags:
- social-ontology
- complex-systems
date: '2026-11-24'
line:
- organizational-normativity
- dependence-and-domination
works:
- governance-of-becoming
- organizational-origins-of-misalignment
complements:
- CLAIM-277
- CLAIM-785
- CLAIM-475
bears_on:
- QUESTION-128
summary: >-
  A22 §§3–5 of the exchange "Memes, Contracts, and Systemic Normativity"
  (ChatGPT, 2026-11-24), at the owner's U17. "Our framework adds a
  complementary mechanism: the accumulation of organizational investments
  that presuppose the norm's continued operation." "A practice might
  originally be adopted because it is convenient. Later it becomes
  indispensable because everything else has adapted to it." A22's model,
  x' = σ(b + λg) − x, r' = α(x − r), g' = β(rx − g), has equilibria with
  x* = σ(b + λx*²). The assistant's check finds the bistability A22
  asserts, its threshold, and the hysteresis that carries the "outlast"
  clause, within limits (see the body). The wording is A's (ChatGPT, in the
  exchange 'Memes, Contracts, and Systemic Normativity'), and the checks
  are the assistant's (Claude, in this session); adopting it is the owner's
  call.
---

<!-- pattern-ok-file: retired-citations CLAIM-785, CLAIM-1219 — Proposed; the operative-norm claim filed with this and the held claim on predicates as constraints -->

# CLAIM-1284: Reliance can stabilize a norm

## The claim

A22 §3: "Consider a practice n that is initially contingent. Repeated
compliance makes it predictable. Other processes then specialize around
that predictability. Over time, changing the practice becomes increasingly
costly because more activities depend upon it." The loop: regular
compliance, increasing reliance, rising cost of deviation, resources spent
on enforcement, more compliance. "Compliance produces reasons for further
compliance."

This adds to the usual mechanisms of norm stability ("incentives,
conformity, social expectations, sanctions and coordination equilibria") a
mechanism that grows with what others have built on the norm: "This would
help explain why norms can persist even after their original justification
disappears."

## The model, and the assistant's check

A22 §5 writes compliance x, reliance r and maintenance resources g as

- x' = σ(b + λg) − x,
- r' = α(x − r),
- g' = β(rx − g),

with σ the logistic function, b a baseline tendency to comply, and λ the
strength of maintenance feedback. At equilibrium r* = x*, g* = (x*)², so
x* = σ(b + λ(x*)²), and "For some parameters, this admits multiple
equilibria."

The assistant checked this with `python3 -I`, finding fixed points of the
reduced equation and the eigenvalues of the full three-variable Jacobian
(α = β = 0.2, A22's settings):

- **Bistability.** With b = −3 and λ = 8 (A22's defaults) there are three
  equilibria: x* ≈ 0.048 (stable), 0.689 (a saddle, one positive
  eigenvalue ≈ 0.13) and 0.993 (stable). With b = −3, bistability needs
  λ above about 6.4; with λ = 8, it holds for b from about −4.33 to about
  −1.57, and above that only the high state exists, below it only the low.
- **The threshold.** Started at x = r = s, g = s², the system goes to the
  high state only for s above ≈ 0.689, the saddle. A22's widget default,
  s = 0.6, falls to the low state (x ≈ 0.048): the "sufficiently
  established practice" has to be established past roughly 69% compliance
  at these settings.
- **[Withdrawn 2026-11-24; see the correction note below.] Outlasting its reasons, within limits.** A practice established where
  only the high state exists (b = −1) and then subjected to a fall in b
  stays high down to b = −4.3 (x ≈ 0.95), while the same practice started
  fresh at b = −4.3 dies out (x ≈ 0.013); at b = −4.5 the established
  practice also collapses. So in the model the loop lets a norm outlast a
  weakening of its baseline support by a margin set by λ, not its
  disappearance.

[Withdrawn 2026-11-24 at the owner's objection; see the correction note
below.] The check narrows A22's sentence "norms can persist even after their
original justification disappears": in this model they persist after the
reasons weaken, up to a point, not after they vanish; persistence after
they vanish would need maintenance feedback large enough that the high
state exists at any baseline the reasons' loss leaves.

## What it does not say

- Not that the stabilized norm is good. A22 §3: "The pathology does not
  consist simply in stabilization. It concerns what becomes stabilized,
  whose interests it serves and whether revision remains possible."
- Not that the model forms a standard. A22 §5: "The model does not
  demonstrate endogenous formation of a standard of correctness: its
  maintenance rule is supplied by the modeler. It demonstrates a candidate
  stabilization mechanism." That leaves [QUESTION-128](../questions.d/QUESTION-128.md) where it was.
- Not that reliance is the only stabilizer. A22 §16 lists seven
  mechanisms that can produce the same compliance ([CLAIM-1270](CLAIM-1270.md)'s note of
  2026-11-24; first filed in [CLAIM-1219](CLAIM-1219.md), now superseded).

## Relation to the record

[CLAIM-277](CLAIM-277.md)'s loop, trust as the regularity of grants that "entrenches
whatever gained influence early", is the same shape applied to authority
among processes. [CLAIM-785](CLAIM-785.md)'s accrual of predicates, which stabilizes an
entry "from prose convention to lint rule", is A22 §4's example of a norm
"more strongly realized through its progressive incorporation into an
organization's material and procedural architecture".

## Note of 2026-11-24: a correction to the gap note, at the owner's objection


The owner objected ([CLAIM-1245](CLAIM-1245.md), with [CASE-422](../cases.d/CASE-422.md)): norms do persist
long after their original justification disappears, as race-based power
did in the United States after abolition. The gap note above overstated
its narrowing. It read the reasons' "disappearance" as the baseline b
falling past the collapse point. But b is the tendency to comply without
the maintenance loop, and a justification is one share of it.

Recomputed with `python3 -I` at A22's settings (λ = 8, α = β = 0.2): a
practice established at b = −1, then lowered in steps, each run to
equilibrium (Euler, dt = 0.05, t = 4000), against a fresh start at
x = r = 0.05:

| b | unaided compliance σ(b) | established | fresh start |
|---|---|---|---|
| −1 | 0.269 | 0.999 | 0.999 |
| −2 | 0.119 | 0.997 | 0.136 |
| −3 | 0.047 | 0.992 | 0.048 |
| −4 | 0.018 | 0.973 | 0.018 |
| −4.3 | 0.013 | 0.945 | 0.013 |
| −4.33 | 0.013 | 0.933 | 0.013 |
| −4.35 | 0.013 | 0.013 | 0.013 |

The established norm holds above 93% compliance while unaided compliance
falls from 27% to about 1.3%. A norm whose justification supplied most of
its baseline support can outlast it. So the model supports A22's
sentence, "norms can persist even after their original justification
disappears". What it rules out is persistence at any baseline whatever:
at λ = 8, below b ≈ −4.33 only the low state exists. The sentence "not
its disappearance" above is withdrawn in favour of this. [CLAIM-1318](CLAIM-1318.md)
says what the owner's case adds. The wording of this note is the
assistant's (Claude, in this session); adopting it is the owner's call.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A54 §5.5.5

A54 §5.5.5 of the exchange (ChatGPT, 2026-11-30 to 2026-12-01) restates
this model and derives two results it does not hold. The derivation is
ChatGPT's; the check is the assistant's.

- **A necessary condition for multiplicity.** Writing the equilibrium
  condition as log[x/(1 − x)] = b + λx² and f(x) = log[x/(1 − x)] − λx²,
  "Turning points require 2λx²(1 − x) = 1. The function x²(1 − x) achieves
  its maximum on the interval at x = 2/3, with value 4/27. Consequently,
  distinct turning points can occur only when λ > 27/8."
- **An instability criterion.** With k = λx*(1 − x*), "p(s) = (s + 1)(s +
  α)(s + β) − kβx*(s + 2α)", whose "constant term is p(0) = αβ[1 −
  2λ(x*)²(1 − x*)]. Where this constant term is negative, continuity of the
  polynomial and its positive leading coefficient imply a positive real
  eigenvalue."

Checked with `python3 -I` on 2026-12-02 (standard library: a grid and
bisection for the equilibria, the determinant of sI − J expanded directly,
Durand–Kerner for the cubic's roots):

| check | result |
|---|---|
| max of x²(1 − x) on (0, 1) | 0.148148 = 4/27, at x = 0.6667 |
| most equilibria over b ∈ [−12, 2], λ = 3.0, 3.3, 3.375 | 1 |
| the same, λ = 3.45, 3.6, 4, 6.4, 8 | 3 |
| λ = 3.45: f's turning points | x = 0.6082 and 0.7219; at b = −0.8402, equilibria 0.5628, 0.6671, 0.7592 |
| det(sI − J) against A54's p(s), and p(0) against αβ[1 − 2λx²(1 − x)], 10,000 random (x, λ, α, β, s) | agree to 2.3 × 10⁻¹³ |
| b = −3, λ = 8, α = β = 0.2: x* = 0.0483 | p(0) = +0.0386; eigenvalues −0.169, −0.228, −1.003 |
| x* = 0.6886 | p(0) = −0.0545; eigenvalues +0.133, −0.343, −1.190 |
| x* = 0.9925 | p(0) = +0.0353; eigenvalues −0.140, −0.249, −1.011 |

Both results hold, and two things follow that A54 does not say:

- λ > 27/8 is **necessary and sufficient** for some baseline b to give
  three equilibria, not only necessary. Since f runs from −∞ to +∞ on
  (0, 1), two turning points leave a window of b between f's local
  maximum and minimum with three solutions; the λ = 3.45 row shows one.
  For a given b more is needed: at b = −3, about λ > 6.4, as this entry's
  body found.
- 1 − 2λx²(1 − x) = x(1 − x)f′(x), checked to 10⁻¹⁵. So p(0) < 0 exactly
  where f is falling, which is the middle of three equilibria: the middle
  one is always a saddle, whatever α and β. p(0) > 0 at the outer ones does
  not by itself make them stable; the eigenvalues above do, at these
  settings.

The script is short enough to give in its core:

    f = lambda x, b, lam: math.log(x/(1-x)) - lam*x*x - b   # zeros: equilibria
    J = [[-1, 0, lam*x*(1-x)], [a, -a, 0], [be*x, be*x, -be]]
    p = lambda s: (s+1)*(s+a)*(s+be) - lam*x*(1-x)*be*x*(s+2*a)
    # det(sI - J) by cofactors against p(s) at random draws;
    # p(0) against a*be*(1 - 2*lam*x*x*(1-x)); roots of the monic cubic
    # s^3 + (1+a+be)s^2 + (a+be+a*be-k*be*x)s + (a*be-2*a*k*be*x), k = lam*x*(1-x)

The outline places both results in an appendix beside this entry's
bistability table. No change of status, statement or relations. The note
is the assistant's (Claude, in this session); the derivation it checks is
A's (ChatGPT, at A54 of the exchange "Branch · Branch · Propose Executive
Summaries").

## Note of 2026-12-08: Petracca and Gallagher (2025), read

[LIT-3744](../literature.d/LIT-3744.md), read in full in [NOTE-2458](../notes.d/NOTE-2458.md). Background, no edge: the
paper explains the stability of norms by habit ("at least since Thorstein
Veblen", p. 12) and by "repeated interactions and sedimentations" into
"relatively stable formations like habits and routines" (p. 11), and
mentions Aoki's self-enforcing equilibrium "that could be costly to
break" (p. 11). It has no loop through dependent investment, so it is
neither evidence for this claim nor against it. The equilibrium
explanation is one of the rivals this claim's defeater names; the paper
names it and does not test it. No change. The wording is the reader's
(Claude, in this session).
