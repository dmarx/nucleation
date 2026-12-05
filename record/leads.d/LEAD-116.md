---
number: 116
status: Open
formerly:
- LEAD-tmpjqhbi
title: 'Run stochastic and factorial assembly scored by committor'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): untried, since the record's reading finds no one
    has done this study: CASE-220, of Dunn et al. and Schneider et
    al.: "neither measures a committor." Only two works; toy model.
    No other change.
stage: specified
delegation: agent
urgency: medium
method:
- empirical
- formal
tags:
- complex-systems
- natural-sciences
- mathematics
- untried
date: '2026-11-19'
line:
- realizability
advances:
- QUESTION-400
- CLAIM-567
- CLAIM-566
- CLAIM-599
operationalized_in:
- CASE-219
- CASE-220
summary: >-
  Named in [CASE-220](../cases.d/CASE-220.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CASE-219 CASE-220 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-116: Run stochastic and factorial assembly scored by committor

## What it would do

Run [CASE-219](../cases.d/CASE-219.md) and its factorial variant [CASE-220](../cases.d/CASE-220.md), extending the annealing
toy of [CASE-216](../cases.d/CASE-216.md), and score intermediates by committor.

Where the record names it:

- [CASE-220](../cases.d/CASE-220.md): "It varies A's earlier proposed study ([CASE-219](../cases.d/CASE-219.md)) in two
  respects"

## What would count

Committors that order the intermediates as [CLAIM-567](../claims.d/CLAIM-567.md) predicts support it;
a different order bears on [QUESTION-400](../questions.d/QUESTION-400.md).

## Note of 2026-11-22: run

Carried out by the assistant. [CASE-374](../cases.d/CASE-374.md) (executed-study) builds a
stochastic assembly Markov chain with two alternative seams nucleating a shared
body into two valid folds, an incompatible-seam trap and an unnucleated
collapse, and scores the intermediates by committor. [CLAIM-969](../claims.d/CLAIM-969.md) states
the finding: the committor measures an intermediate's future, not its assembled
extent, and two separately productive nuclei can combine into a trap. The
committors order the intermediates as [CLAIM-567](../claims.d/CLAIM-567.md) predicts (a small nucleus
above a more assembled trap), supporting it; allocation of a fixed stock selects
the realised form, bearing on [QUESTION-400](../questions.d/QUESTION-400.md); and the non-monotone V is an
assembly-dynamics instance for [CLAIM-599](../claims.d/CLAIM-599.md). Dated notes added to
[CASE-219](../cases.d/CASE-219.md) and [CASE-220](../cases.d/CASE-220.md). Code under scratch/studies/lead-116/.

What remains: the model is stipulated with invented rates, so it shows the
logic, not its size in any real system; the regeneration property of
[CLAIM-566](../claims.d/CLAIM-566.md) is not in the design; and whether the committor ranking holds the
same shape across a parameter sweep was not surveyed (the default parameters
were chosen to show the mechanisms). The status and stage are the owner's.

No status or stage changes.
