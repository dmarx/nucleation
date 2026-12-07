---
number: 441
status: Open
formerly:
- LEAD-tmp1oetj
title: 'Simulate Ott–Grebogi–Yorke control on the Hénon map, holding an unstable orbit with small timed perturbations and losing it when control stops'
version: 1
stage: specified
delegation: agent
method:
- formal
- reading
tags:
- control-theory
- complex-systems
- agency
date: '2026-12-07'
line:
- will-organization
advances:
- CLAIM-541
summary: >-
  [CLAIM-541](../claims.d/CLAIM-541.md)'s remaining hold, moved into a lead at the owner's word of
  2026-12-07 ("promote them and move the untested defeaters into LEADs"):
  its formal instance, Ott–Grebogi–Yorke control, is known to the record
  only second-hand. A checked simulation in scratch/ showing small
  parameter perturbations, timed by the system's own wandering, holding
  an unstable periodic orbit of the Hénon map, with the orbit lost once
  control stops; or a reading of OGY or Shinbrot et al. if either becomes
  available.
---
<!-- inactive-ok-file: ADR-187 LIT-1997 LIT-1972 — Proposed or Unavailable; the promotion rule, the claim this lead advances, and the unread works its formal instance rests on -->

# LEAD-441: Simulate Ott–Grebogi–Yorke control on the Hénon map, holding an unstable orbit with small timed perturbations and losing it when control stops

## What it would do

[CLAIM-541](../claims.d/CLAIM-541.md)'s note of 2026-11-23 says what remains: "no reading or
demonstration of Ott, Grebogi and Yorke's control is in the record
([LIT-1997](../literature.d/LIT-1997.md) and [LIT-1972](../literature.d/LIT-1972.md) are Unavailable). A reading, or a checked
simulation in scratch/ showing small parameter perturbations holding an
unstable orbit of, say, the Hénon map, with the orbit lost once control
stops, would let the ruling be made."

The simulation:

1. Take the Hénon map at a chaotic parameter (a = 1.4, b = 0.3) and find
   an unstable fixed point or low-period orbit embedded in the attractor,
   with its stable and unstable directions.
2. Apply OGY control: wait until the free trajectory comes within a small
   neighbourhood of the orbit, then perturb the parameter a by an amount
   bounded by a small δ, chosen to put the next state on the orbit's stable
   manifold.
3. Record the waiting time before capture, the size of each perturbation,
   and how long the orbit is held.
4. Switch the control off and record how fast the trajectory leaves the
   orbit, against the orbit's own unstable eigenvalue.
5. Tests in scratch/: the orbit is a fixed point of the map, the
   linearization matches finite differences, and with δ = 0 nothing is held.

Rough cost: one short script and its tests, an hour or two. If [LIT-1997](../literature.d/LIT-1997.md) or
[LIT-1972](../literature.d/LIT-1972.md) becomes available, reading it does the same work.

## What would count

- **For the claim's formal instance:** the orbit is held indefinitely by
  perturbations that stay below δ, small against the parameter, while
  control continues; and it is lost at the orbit's own rate when control
  stops, which is the claim's "the control, though small, continues for as
  long as the orbit is held" and its correction of A18 §7.
- **Against it:** holding the orbit needs perturbations that are not
  small, or the orbit persists after control stops.

Neither bears on the claim's defeated_if, that the third source of
effortlessness reduces to one of the first two in every model; this
grounds the formal instance the claim uses.

## Where it came from

The promotion review of 2026-12-07 (curation entry of 2026-12-07, section
10) found this test carried by no LEAD; the owner ruled untested tests go
to LEADs. The claim was held back on it, the sinological wait being over
under the owner's ruling [CLAIM-1187](../claims.d/CLAIM-1187.md); under that ruling it can be promoted
on its manuscript use ([ADR-187](../decisions.d/ADR-187.md)), and the test is kept here, as
[ADR-109](../decisions.d/ADR-109.md) files a proposed test: a lead that advances the entry it bears on.
[LEAD-231](LEAD-231.md), the reading of Slingerland, carries the sinological check, not
this one.
