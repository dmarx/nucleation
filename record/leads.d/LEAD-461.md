---
number: 461
status: Open
formerly:
- LEAD-tmpyoyej
title: 'Simulate the cubic–quintic complex Ginzburg–Landau equation, or read the numerical work it rests on, for the four tests its reading names'
short_label: "Simulate Ginzburg–Landau"
version: 1
stage: idea
delegation: agent
urgency: low
method:
- formal
- reading
tags:
- natural-sciences
- complex-systems
- novelty-unchecked
date: '2026-12-08'
line:
- transient-support
advances:
- THEORY-1548
summary: >-
  [THEORY-1548](../theory.d/THEORY-1548.md)'s promote_when, which [THEORY-1504](../theory.d/THEORY-1504.md) handed it word for word,
  asks for a computation or a reading of the primary numerical work, not
  the review's own statements; named by the promotion review of
  2026-12-08 (dmarx/nucleation#1063; curation entry of 2026-12-08,
  192353), which found no LEAD for it.
---

# LEAD-461: Simulate the cubic–quintic complex Ginzburg–Landau equation, or read the numerical work it rests on, for the four tests its reading names

## The plan

[THEORY-1548](../theory.d/THEORY-1548.md) holds Grelu and Akhmediev's thesis that a dissipative soliton
is a single attractor, not a member of a family. [THEORY-1504](../theory.d/THEORY-1504.md) holds only
that they assert it; its promote_when moved here word for word. What the
record lacks is the evidence itself.

Either read the numerical work the review cites (Soto-Crespo, Akhmediev
and co-workers) under the read-and-file skill, or integrate the
cubic–quintic complex Ginzburg–Landau equation directly at fixed
parameters in the soliton regime, with the script kept under scratch/.
Either way, show:

1. localized initial conditions of differing energy converge to one
   profile, whose energy, shape and chirp do not depend on the initial
   data;
2. the same solution decays when the gain terms are set to zero;
3. its phase is non-uniform, with the energy flow running from where gain
   exceeds loss to where loss exceeds gain;
4. a bound pair has energy close to twice the single soliton's.

As the control, the NLSE with the same conservative coefficients should
give a family whose amplitude follows the initial data.

- All four, with the control, meet the promote_when.
- A parameter set in the soliton regime where the final profile depends
  on the initial data narrows the thesis to the regimes where it does not.

[CLAIM-606](../claims.d/CLAIM-606.md)'s gain-and-loss route grounds on this entry.
