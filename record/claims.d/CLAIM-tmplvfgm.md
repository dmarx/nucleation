---
status: Proposed
title: 'Relative separation on realized interaction is necessary for a combined form'
version: 1
role: thesis
warrant: interpretive
line:
- distributed-agency
tags:
- individuation
- complex-systems
- causality
date: '2026-12-09'
rests_on:
- CLAIM-414
- CLAIM-1175
complements:
- CLAIM-tmpktvg0
grounds:
- CASE-334
bears_on:
- QUESTION-218
- QUESTION-035
summary: >-
  The necessity half of the owner's split of [CLAIM-157](CLAIM-157.md), 2026-12-09: since a
  passive witness "can only make judgements about satisfaction of necessity
  and not sufficiency", a passively estimable block criterion is at best
  necessary. As an absolute condition, [CLAIM-157](CLAIM-157.md)'s gap at [CLAIM-154](CLAIM-154.md)'s Occam
  threshold, even necessity looks lost. In [CASE-334](../cases.d/CASE-334.md) the locked Kuramoto
  cluster and the φ⁴ kink compensate, yet on realized interaction neither
  reaches a ratio of 1. What may survive is relative separation: a combined
  form is more separated on its realized interaction than the other
  groupings of its size. The cluster meets this, at 0.81 against 0.19 to
  0.28 for random sets, though on coupling constants every set its size
  scores the same. So the condition is dynamical, not structural. For the
  kink it is open: [CASE-334](../cases.d/CASE-334.md) found short vacuum segments within 7% of the
  kink's at fine spacing. Being easy
  for real forms to meet does not make it circular. What makes it
  informative is what it rules out, which [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md)'s negative control
  tests. The wording is the assistant's (Claude, in this session); adopting
  it is the owner's call.
defeated_if: >-
  A combined form, one whose members compensate for a sustained load (κ ≥
  0.5) under CASE-334's measure, whose realized interaction, estimated with
  noise, is not above the 99th percentile of random member groups of its
  size in at least 10 of 12 seeds. Or the converse emptiness: groups that
  are not combined forms, selected by a dynamic criterion such as nearness
  in natural frequency below the locking threshold, pass the same test as
  often. Emptiness does not make the condition false, but it makes it
  uninformative, and then the claim is withdrawn rather than defeated.
---
<!-- inactive-ok-file: CLAIM-157 CLAIM-tmpktvg0 CASE-334 CASE-tmpxzjhu — Proposed or new; the claim this splits, its companion, the study it rests on, and the pre-registration that tests it -->

# CLAIM-tmplvfgm: Relative separation on realized interaction is necessary for a combined form

## The claim

For a group of members to be a combined form, its realized interaction
must set it off from the rest more than other groupings of its size are set
off. Realized interaction is the interaction the members actually exert at
their current states, such as the Jacobian Kᵢⱼ cos(θⱼ − θᵢ) of coupled
oscillators. Failing this condition rules a group out; meeting it certifies
nothing ([CLAIM-tmpktvg0](CLAIM-tmpktvg0.md)).

## Why necessity only

The owner's point, resting on [CLAIM-414](CLAIM-414.md) and [CLAIM-1175](CLAIM-1175.md): the properties that
make a combined form are interventional, and a passive witness can only
check conditions that are necessary for them. A block criterion is
passive, so its only possible role is as a necessary condition.

## Why relative, not absolute

[CASE-334](../cases.d/CASE-334.md)'s two forms compensate. Yet neither shows an absolute gap on
realized interaction: the cluster's ratio is 0.81, below 1, and the kink's
falls with the lattice spacing. So if the absolute block were necessary,
both would be counterexamples.

**The cluster.** It stands out against other groupings of its size on
realized interaction, scoring 0.81 against 0.19 to 0.28 for random sets.
On coupling constants it does not, since under uniform coupling every set
of its size scores the same. So the condition is relative, and it reads
dynamics, not structure.

**The kink.** The evidence is mixed:
- In [CASE-334](../cases.d/CASE-334.md), at spacings of 0.5 and 0.25, vacuum segments of up to four
  sites score within 7% of the kink's.
- The run of 2026-12-09 (pull request dmarx/nucleation#1082, not yet
  merged) reports kink segments of 6 and 12 units beating the best vacuum
  segment of the same length by 2.4 to 9.2 times, at every spacing.

Whether the kink meets the condition may depend on the segment length. If
it does not meet it at any length, it is a counterexample to this claim.
[CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md)'s second arm fixes the lengths in advance.

## What would make it empty

A dynamically selected group is likely to beat random groups whether or
not it is a form. The locked cluster, for example, is selected by phase
agreement, which also raises its realized interaction. So the claim is
informative only if groups selected by a dynamic criterion, and that are
not forms, fail it. [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md)'s negative control is such a group.

## Bearing on [CLAIM-157](CLAIM-157.md)

If adopted, this and [CLAIM-tmpktvg0](CLAIM-tmpktvg0.md) together replace [CLAIM-157](CLAIM-157.md)'s single
biconditional with two weaker claims:
- the block, made relative, as necessary;
- the block, absolute, as not sufficient.

Whether [CLAIM-157](CLAIM-157.md) is superseded is the owner's call.

## Note of 2026-12-09: the pre-registered test, inconclusive

<!-- inactive-ok-block: CASE-tmp762d6 — new; the executed study, filed by the lead's run of 2026-12-09 -->
[CASE-tmp762d6](../cases.d/CASE-tmp762d6.md) ran arm 2 of [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md), and the arm is inconclusive.
- **The positive control failed.** The two-block control is separated
  from random groups in 11, 11 and 4 seeds of 12; 10 are needed at every
  level.
- **The negative control failed its κ condition.** The near-median group
  below locking has κ < 0.5 in only 9, 5 and 7 seeds. It passed on
  separation, separated in no seed.

The forms, reported only:
- The kink at h = 0.25 is separated from the vacuum in at least 10 of 12
  seeds at both lengths and every level.
- The cluster is not separated in most seeds.

The cluster's realized interaction is noise-dominated at this window, and
so is the control's. Neither result decides the claim.
