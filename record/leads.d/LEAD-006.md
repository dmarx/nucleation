---
number: 6
status: Open
formerly:
- LEAD-tmphfbq0
title: 'Investigate task composition: whether a structure learned for one task lowers the cost of later tasks composed on it, with learners matched on first-stage performance, looking first for prior research that already runs the experiment'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): untried, since the record's reading finds no one
    has done this study: "No work runs the full design... That
    combination is not in the literature found" (LEAD-006, note of
    2026-11-19, after eight readings). No other change.
stage: idea
delegation: agent
method:
- reading
- empirical
tags:
- learning-theory
- representation-learning
- untried
date: '2026-11-19'
line:
- learned-structure
advances:
- CLAIM-756
summary: >-
  The question behind ChatGPT's first proposal at A80 (f = h∘g,
  structured, memorizing and shortcut learners matched on first-stage
  performance, with an intervention on the learned representation of g).
  At the owner's direction (review of 2026-11-19), the lead is the
  investigation, not a build: prior research on task composition may
  already run the experiment, and building an environment is one way to
  operationalize it, taken only if none does.
---

# LEAD-006: Investigate task composition: whether a structure learned for one task lowers the cost of later tasks composed on it, with learners matched on first-stage performance, looking first for prior research that already runs the experiment

## What it would do

Find out whether, and when, a structure learned for one task lowers the
cost of acquiring later tasks composed on it, and whether that saving
depends on which organization the learner came to (a representation of
the shared structure, memorization, or a shortcut) at matched first-stage
performance. The experiment of interest: tasks generated from a shared
latent mapping g and later rules h over it; learners matched on
first-stage performance; the cost of acquiring h∘g; and an intervention
on the learned representation of g to see whether the saving goes with
it.

## How

1. **Reading first.** Search the literature on task composition and
   compositional transfer (in curriculum, multitask, meta-learning and
   modular-network work, and in synthetic-task studies of language
   models) for designs that already measure the cost of a composed task
   with and without a learned component, ideally with matched first-stage
   performance or an intervention on the component.
2. **Build only if needed.** If no prior work satisfies the experiment, a
   small compositional task environment is one way to operationalize it.

## Why it is still an idea

Pretraining already shows prior learning making later learning cheaper
in general (the owner, U37); what this would add is control over which
organization causes it. Building something should not be presumed (the
owner, review of 2026-11-19).

## Note of 2026-11-19: Hu, Petty, Shi, Merrill and Linzen, read
Hu and colleagues' setup ([NOTE-2157](../notes.d/NOTE-2157.md)) is prior research of the kind this lead looks for first, and a ready testbed for its mediation test: disrupt or reinitialize the subnetwork found after the formal-language phase, before natural-language pretraining, and see whether the token saving goes. Their first phases matching only local statistics are a partial analogue of the shortcut arm. That is the assistant's suggestion, not the paper's.

## Note of 2026-11-19: the scheduling follow-up readings, read
<!-- inactive-ok-file: THEORY-2067 THEORY-2075 THEORY-2078 — Proposed or newly filed; cited from the readings of 2026-11-19 -->

Candidates for the reading this lead now asks for first, from the
follow-up readings, none a full match. Petty and colleagues
([THEORY-2078](../theory.d/THEORY-2078.md)) measure how a learned component (code) changes later
compositional generalization, at size-matched controls, but as final
accuracy without a matched first stage or an intervention. The
procedural-pretraining paper ([THEORY-2075](../theory.d/THEORY-2075.md)) measures a later cost with
and without a learned component and removes the saving by shuffling the
transferred weights, an intervention on the learned representation; its
components are procedures, not a shared latent mapping. Papadimitriou and
Jurafsky ([THEORY-2067](../theory.d/THEORY-2067.md)) transfer frozen structure to a later task. A
targeted search of the task-composition literature is still to do.

## Note of 2026-11-19: the task-composition readings, read
<!-- inactive-ok-file: THEORY-2086 THEORY-2087 THEORY-2088 THEORY-2089 THEORY-2090 THEORY-2091 THEORY-2092 THEORY-2093 — Proposed or newly filed; cited from the readings of 2026-11-19 -->

The search this lead asked for, and eight readings. No work runs the full
design. The parts are covered separately. (a) A later cost with and
without the earlier learning: Zhang, Lepori and Pavlick ([THEORY-2087](../theory.d/THEORY-2087.md)),
Goudar and colleagues ([THEORY-2088](../theory.d/THEORY-2088.md)), Ito and colleagues
([THEORY-2091](../theory.d/THEORY-2091.md), pretraining counted), Driscoll and colleagues
([THEORY-2090](../theory.d/THEORY-2090.md)), Furuta and colleagues ([THEORY-2086](../theory.d/THEORY-2086.md)). (b)
Organizations compared: only He and colleagues ([THEORY-2092](../theory.d/THEORY-2092.md)), where a
shortcut model with higher first-stage accuracy than a grokked one
composes new facts worse; not matched, observational, single runs. (c) An
intervention on the learned component: a frozen transplant of the located
subnetwork against a size-matched random one (Zhang, Lepori and Pavlick),
a readout barred from the reused subspace (Goudar and colleagues),
covariance resampling (Maennel and colleagues, [THEORY-2093](../theory.d/THEORY-2093.md)). Against
the lead's hope: mixing sub-tasks in gives little (Thomm and colleagues,
[THEORY-2089](../theory.d/THEORY-2089.md)), and transplanting g's own grokked module often raises
the cost of h∘g (Furuta and colleagues). For the memorization arm, Maennel
and colleagues show a random-label first stage changes later cost through
input statistics, so that arm needs covariance and norm controls. The gap:
He and colleagues' circuit-against-shortcut contrast, matched on
first-stage accuracy, with Zhang, Lepori and Pavlick's transplant and
random-subnetwork controls. That combination is not in the literature
found; stage stays idea.
