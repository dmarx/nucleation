---
number: 20
status: Proposed
formerly:
- DISTINCTION-tmp0rmwg
title: 'Supplied, self-maintaining and organizationally closed structures differ by the architecture of constraint production'
between:
- CLAIM-597
- CLAIM-604
- TERM-070
rests_on:
- CLAIM-516
- CLAIM-395
- CLAIM-604
statement: >-
  Three ways a structure can be kept in being are distinct: supplied, where
  what maintains it comes from outside independently of its own activity,
  like a convection cell under an imposed gradient (CLAIM-597);
  self-maintaining, where one constraint helps secure the flux that
  sustains it, a one-member production cycle, like a flame (CLAIM-604);
  and organizationally closed, where two or more distinct constraints each
  take part in producing another (TERM-070). They differ in the
  architecture of constraint production, not in feedback, complexity,
  persistence or endogenous maintenance, since the second and third both
  have all four.
criterion: >-
  The production graph of the structure's constraints (CLAIM-516): no
  internal production edge into the maintained constraint (supplied); a
  self-loop on a single constraint and no cycle through two or more
  (self-maintaining); a cycle through two or more distinct constraints at
  distinct time scales (closed, with CLAIM-395's slow and fast
  dependences).
tells_apart: >-
  Supplied against self-maintaining: lower, then interrupt, the outside
  supply. Repair at a rate set by the supply alone declines smoothly and
  decays as e^(-dt) once the supply stops (CLAIM-597); upkeep drawn on the
  flux in proportion to what is intact has an ignition threshold below
  which it goes out with the supply still on, and after an outage
  restoring the supply does not relight it (CLAIM-604).
  Self-maintaining against closed: remove or hold fixed one constraint. In
  a closed cycle the others then lose their production and lapse, since
  removing a feedback edge set extinguishes every capacity (CLAIM-516); a
  self-maintaining structure has no second constraint whose loss could
  follow. The record holds no CASE that applies both tests to one physical
  system.
defeated_if: >-
  A physical self-maintaining structure, such as a candle flame, shown to
  realize a cycle among two or more constraints it produces at distinct
  time scales, so that the second and third kinds do not part where the
  record places them; or an organism whose maintenance runs through a
  single constraint.
version: 1
tags:
- philosophy-of-biology
- complex-systems
date: '2026-12-05'
line:
- distributed-agency
- formal-apparatus
summary: >-
  A3 §1 of the exchange "Nucleation's account of an organism, and the
  literature around it" (ChatGPT, pasted 2026-12-05), which the owner
  prompted at U3 ("I'm pretty sure this is already resolved on the
  Nucleation record"): A's three causal architectures of maintenance,
  "Externally maintained structure", "Self-maintaining structure" and
  "Organizationally closed structure", with "The crucial distinction is
  not the presence of feedback, complexity, persistence or even endogenous
  maintenance. It is the architecture of constraint production." Each
  member and both tests are held in claims; no single entry bound them, and
  the exchange's first two turns missed them. The tests are the
  assistant's assembly from the claims. The wording is A's (ChatGPT, at A3
  of the exchange "Nucleation's account of an organism, and the
  literature around it"); adopting it is the owner's call.
---

<!-- inactive-ok-file: THEORY-072 THEORY-514 — Proposed readings, cited for the limits of this distinction -->

# DISTINCTION-020: Supplied, self-maintaining and organizationally closed structures differ by the architecture of constraint production

## The three kinds

A3 §1, verbatim: a convection cell, where "The conditions maintaining the
structure are supplied independently of the structure's own activity"; a
flame, where "The structure contributes to securing the flux that sustains
it. Its maintenance architecture is a self-loop"; and the organism's
architecture, where "Distinct constraints participate in producing other
constraints, which in turn participate in producing them."

The record held each piece. [CLAIM-597](../claims.d/CLAIM-597.md) is the supplied case,
[CLAIM-604](../claims.d/CLAIM-604.md) the flux-repaired one, whose body says "One constraint
maintaining the conditions of its own production is a flame, not an
organism". [CLAIM-516](../claims.d/CLAIM-516.md) proves that a persistent capacity needs a
production cycle and that "a one-member cycle is not closure".
[CLAIM-395](../claims.d/CLAIM-395.md) adds that a closed cycle at distinct time scales has a slow
and a fast dependence. [TERM-088](../terms.d/TERM-088.md) already calls the convection roll
"individuation without autonomy".

## What it does not say

- **Not that a candle flame has one constraint.** That is the premise
  [CLAIM-395](../claims.d/CLAIM-395.md) leaves conditional and [THEORY-072](../theory.d/THEORY-072.md)'s `promote_when` asks to
  check. Cusimano and Sterner (2020), registered from this exchange ([LIT-3546](../literature.d/LIT-3546.md),
  expected reading [THEORY-2479](../theory.d/THEORY-2479.md)), argue
  that a flame can realize closure "on a more thorough analysis", as A5
  reports. The record holds Nahas and Sachs's reply to them ([NOTE-094](../notes.d/NOTE-094.md)).
  If a flame turns out closed, the distinction stands and the flame moves
  to its third kind. That would defeat the distinction's placement of the
  flame, not its criterion.
- **Not that closure makes an organism.** Closure does not single out
  organisms ([THEORY-514](../theory.d/THEORY-514.md)), and [CLAIM-395](../claims.d/CLAIM-395.md) notes the 2015 paper denies
  it too.

## Note of 2026-12-08: Rust (2025), read

A contrast that exposes a gap in the reading; no relation. Rust
(2025), [LIT-tmpli34g](../literature.d/LIT-tmpli34g.md), read in [NOTE-tmpnpw8t](../notes.d/NOTE-tmpnpw8t.md), takes operational closure from
Di Paolo, Buhrmann and Barandiaran (2017) as a self-producing network of
processes. He counts autocatalytic sets as closed (p. 33), and reads
closure in human groups off role refilling: groups "are robust with respect
to certain changes in participants" (p. 36). He gives no production graph.

By this distinction's criterion, a group whose roles are refilled by an
outside appointer, or whose upkeep is underwritten from outside, is
supplied, not closed. Membership robustness does not tell the two apart.
The gap is the reader's finding; the paper does not consider outside
supply. No change.
