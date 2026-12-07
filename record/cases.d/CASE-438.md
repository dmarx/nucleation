---
number: 438
status: Active
formerly:
- CASE-tmp0z8c6
title: "A schema adequate for a user's requirements fails when they change, and keeping service while migrating needs a class of slack"
statement: >-
  One user whose acceptable actions on four histories move from the first
  profile of the two-user case to the second: the schema AB|CD, the only
  coarsest adequate one before, is inadequate after, because the change
  splits a class it merges; a change that splits no merged class leaves it
  adequate; the new coarsest schema AC|BD crosses the old one, and moving
  from one to the other by single-history moves with every intermediate
  schema adequate before or after needs three classes at the peak, one more
  than either end, while without that condition two suffice
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: construction
tags:
- information-theory
- design-rationale
- databases
date: '2026-12-02'
line:
- record-as-apparatus
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
variant_of:
- CASE-441
illustrates:
- CLAIM-1611
- CLAIM-571
summary: >-
  The time-varying schema case the outline of the
  organizational-origins-of-misalignment manuscript lists as a model to
  run (Chapter 11, Appendix J), after A62 §9.21.5 of the exchange
  "Branch · Branch · Propose Executive Summaries" (ChatGPT, 2026-11-30):
  "A previously appropriate grammar Gₜ can become inadequate for Dₜ₊₁."
  The construction, the run, the controls and the migration bottleneck
  ([CLAIM-571](../claims.d/CLAIM-571.md)'s B*) are the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-278 — Proposed; the thesis this illustrates and the route whose critical question 2 it answers in part -->

# CASE-438: A schema adequate for a user's requirements fails when they change, and keeping service while migrating needs a class of slack

## The case

[CASE-441](CASE-441.md)'s two users, read as one user at two times. At t₁ the user
accepts x at A and B and y at C and D; at t₂, x at A and C and y at B and
D. A62 §9.21.5: "The resulting relationship can develop new demands:
Dₜ₊₁ = Ψ(Dₜ,Oₜ₊₁). The requirements of the memory grammar can consequently
change. A previously appropriate grammar Gₜ can become inadequate for
Dₜ₊₁." A62 stipulates Ψ; so does this case.

A migration moves one history at a time to another class or a class of
its own. Keeping service means every intermediate schema is adequate for
the t₁ or the t₂ profile. Its cost is the peak class count along the
path, minimized over paths: [CLAIM-571](../claims.d/CLAIM-571.md)'s bottleneck B*, with classes as the
held resource.

## The run

Run with `python3 -I` on 2026-12-02 (the assistant's), on the 15
partitions of {A, B, C, D}, the bottleneck by a minimax Dijkstra search.

| | result |
|---|---|
| S₁ = AB\|CD adequate at t₁ / t₂ | yes / no |
| control: t₂′ swaps the actions (A, B → y; C, D → x), splitting no merged class | S₁ adequate |
| B*(S₁ → AC\|BD), service kept | 3 classes (e.g. AB\|CD → A\|B\|CD → AC\|B\|D → AC\|BD) |
| control: B*(S₁ → AC\|BD), service not required | 2 classes (AB\|CD → A\|BCD → AC\|BD) |
| t₂ profiles, each history any nonempty subset of {x, y} (81) | S₁ stays adequate in 49, fails in 32 |
| of the 32: every adequate two-class schema incomparable with S₁ | 32 |

## What it can show

- **[ARG-278](../arguments.d/ARG-278.md)'s critical question 2, as a construction.** "A schema
  adequate at time t can fail at t′ ... only when the acceptable sets change
  in ways that split a class the schema merges." The case shows both
  sides: the change to t₂ splits AB and breaks S₁; the control's change
  splits nothing and S₁ survives a complete relabelling of the actions.
- **Repair is regrouping, not refining.** Under the two-class budget,
  whenever S₁ fails, every two-class schema that works crosses it. A
  schema that can only add distinctions cannot follow the change within
  its budget. This is the memory-side counterpart of [CLAIM-387](../claims.d/CLAIM-387.md)'s crossing
  optima, reached by changed requirements rather than a changed
  trade-off.
- **Migration needs slack.** Keeping service while regrouping takes a
  third class at the peak: reconfiguration slack ([TERM-106](../terms.d/TERM-106.md)) of one class
  above what either schema needs. An organization cut to two classes
  ([CLAIM-679](../claims.d/CLAIM-679.md)) can hold either schema and cannot move between them without
  a period of inadequate service.

Given its standing it cannot show that requirements change this way, or
how often. The 32 of 81 is a count under a stipulated uniform choice of
profile, not a frequency among users.
