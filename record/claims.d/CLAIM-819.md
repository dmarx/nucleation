---
number: 819
status: Active
formerly:
- CLAIM-tmpewm5i
title: 'Short correlation is not near-decomposability'
statement: >-
  Decay of correlation between blocks is not weak interaction between them,
  so a finite correlation length does not make a system nearly decomposable
  in Simon's sense; near-decomposability is a condition on coupling
  strengths, which large blocks of a short-range system meet at a critical
  point too
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active, and a member of from-obstruction-to-reorganization, under
    ADR-tmpwc5v5 v3 at the owner's word of 2026-12-07: the manuscript's
    citation of ARG-125 passes here, since this claim holds the finding
    the passage draws on. The assistant's claim, filed Active under
    ADR-tmpt3it7, with no premise but THEORY-661 (Active).
role: thesis
warrant: demonstrated
defeated_if: >-
  A short-range system in which large blocks fail Simon's condition, the
  interactions between blocks not becoming weak against those within them
  as the blocks grow, because of how correlated the system is; or a
  showing that THEORY-661's near-decomposability is a condition on
  correlation rather than on interaction strengths. Not defeated by the
  failure of THEORY-661's consequence, fast dynamics inside parts against
  slow dynamics between them, at a critical point: that failure goes
  through time scales, as the body says.
tags:
- complex-systems
- natural-sciences
date: '2026-11-21'
line:
- formal-apparatus
works:
- from-obstruction-to-reorganization
grounds:
- THEORY-661
complements:
- CLAIM-478
- CLAIM-626
summary: >-
  The finding that [ARG-125](../arguments.d/ARG-125.md) records as a failed route, stated as a
  claim of its own so that entries can build on it, as [TERM-138](../terms.d/TERM-138.md) and
  the note of 2026-11-21 on [SYNTHESIS-054](../syntheses.d/SYNTHESIS-054.md) do ([ADR-136](../decisions.d/ADR-136.md); the owner's
  "go with your lean", 2026-11-21). Simon's near-decomposability
  ([THEORY-661](../theory.d/THEORY-661.md)) is about interaction strengths: interactions within
  subsystems much stronger than between them. A correlation length
  measures statistical dependence. In a system with short-range
  interactions, a block of side L in d dimensions has interactions across
  its boundary in number of order L^(d−1) against L^d inside, so large
  blocks meet Simon's condition whatever the correlation length, at a
  critical point as elsewhere. So a finite correlation length is not what
  gives near-decomposability, and an unbounded one does not take it away.
  What does fail at a critical point is [THEORY-661](../theory.d/THEORY-661.md)'s consequence, the
  separation of fast dynamics inside parts from slow dynamics between
  them, because relaxation inside a block slows with its size ([CLAIM-626](CLAIM-626.md));
  the loss of separable levels at criticality goes through time scales,
  not coupling. The wording is the assistant's (Claude, in this
  session), filed Active on 2026-12-07 under ADR-tmpt3it7 and ADR-tmpwc5v5
  v3.
---
<!-- inactive-ok-file: ARG-125 TERM-138 CLAIM-478 CLAIM-826 — Proposed, Rejected or new; the route this states the finding of, and its users -->

# CLAIM-819: Short correlation is not near-decomposability

**The claim.** Two properties that are easily run together come apart:

- **Weak interaction between blocks** ([THEORY-661](../theory.d/THEORY-661.md)): the couplings that act across a block's boundary are weak against those inside it.
- **Decay of correlation between blocks**: what happens in one block says little about another, which a finite correlation length ξ gives for blocks much larger than ξ.

Near-decomposability, in Simon's sense, is the first. A finite correlation length is the second.

**The step, checked.** Take short-range interactions on a d-dimensional lattice, and a cubic block of side L. The bonds inside number of order L^d, and those across the boundary of order L^(d−1). Their ratio is of order 1/L, whatever the temperature or the correlation length. So for large blocks the interaction across the boundary is weak against that inside, which is Simon's condition, at a critical point (ξ unbounded) as elsewhere. (The counting is exact for nearest-neighbour bonds: 2·d·L^(d−1) of them cross the boundary, against d·L^(d−1)(L−1) inside.)

**What does fail at criticality.** [THEORY-661](../theory.d/THEORY-661.md) draws a consequence from the condition: each subsystem's short-run behaviour is approximately independent, and fast dynamics inside parts separate from slow dynamics between them. That consequence needs a block to relax internally faster than the influence from outside arrives. Near a critical point, relaxation inside a block slows with its size, τ ∝ L^z for L < ξ (dynamic scaling, cited in [CLAIM-626](CLAIM-626.md)'s note). Large blocks then no longer relax quickly. So the separation of levels that criticality removes ([CLAIM-826](CLAIM-826.md)) is lost through time scales, not through coupling. That is the same window in time as [CLAIM-478](CLAIM-478.md)'s.

**Why it is held as a claim.** It was first recorded as the reason a route failed: A13 §9's bridge from a finite correlation length to Simon's condition ([ARG-125](../arguments.d/ARG-125.md), Rejected). Two entries already build on it as a positive finding: [TERM-138](../terms.d/TERM-138.md), the senses of separation, and the note of 2026-11-21 on [SYNTHESIS-054](../syntheses.d/SYNTHESIS-054.md). Under [ADR-136](../decisions.d/ADR-136.md) a finding entries build on is held as a claim, not only inside a Rejected argument.

The wording is the assistant's (Claude, in this session).

## Note of 2026-12-07: the member of from-obstruction-to-reorganization for [ARG-125](../arguments.d/ARG-125.md)'s citation

From-obstruction-to-reorganization cites the failed route, [ARG-125](../arguments.d/ARG-125.md), in
01-theory §2.3 ("Levels are not classes"): "a finite correlation length
does not by itself yield levels in Simon's sense". That sentence draws on
the finding, which is this claim. Under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) as revised on
2026-12-07, at the owner's word, the citation passes here: this claim
becomes Active and a member of the work, and the manuscript now cites it.
[ARG-125](../arguments.d/ARG-125.md) keeps the work in its own `works:` as provenance.

[ARG-125](../arguments.d/ARG-125.md) is acknowledged as the route this finding came from. It was A's
bridge (the other assistant, A13 §9 of the exchange "Rich Get Richer Power
Laws") from a finite correlation length to Simon's near-decomposability
([THEORY-661](../theory.d/THEORY-661.md)), toward [CLAIM-478](CLAIM-478.md). The assistant's verdict of 2026-11-21
rejected that step for the reason this claim states. [CLAIM-478](CLAIM-478.md)'s own
standing does not depend on it: it rests on a gap in rates, and holds by
its own premises. The note is the assistant's (Claude, in this session).
