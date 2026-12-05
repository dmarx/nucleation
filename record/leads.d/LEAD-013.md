---
number: 13
status: Open
formerly:
- LEAD-tmptdlel
title: 'Run the identity-acquisition study: when does a capability reachable by sampling become reliable in training, and does reliability coincide with the learned identity becoming localized'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: specified
delegation: human
method:
- empirical
tags:
- representation-learning
- learning-theory
- individuation
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
advances:
- CLAIM-697
- CLAIM-695
- CLAIM-765
- QUESTION-039
- QUESTION-497
operationalized_in:
- CASE-298
summary: >-
  The owner's suggestion of 2026-11-19 that the unfinished identity
  projects ([LIT-2875](../literature.d/LIT-2875.md), [LIT-2873](../literature.d/LIT-2873.md)) offer a directional experiment for
  accidental against reliable capability. Complements the backlog audit's
  lead for [CLAIM-699](../claims.d/CLAIM-699.md) (pull request 542), which compares RL with best-of-N
  at matched compute.
---
<!-- inactive-ok-file: CASE-298 CLAIM-695 CLAIM-765 — Proposed or newly filed; cited in this filing -->

# LEAD-013: Run the identity-acquisition study: when does a capability reachable by sampling become reliable in training, and does reliability coincide with the learned identity becoming localized

## What it would do

Run [CASE-298](../cases.d/CASE-298.md): fine-tune a text-to-image model on new identities, and
across checkpoints set best-of-N verifier success (reachable by sampling)
against the owner's identity strength and single-sample success
(reliable), then probe and intervene on an identity-specific direction at
the transition.

## What would count

A measured gap between the checkpoints at which identities become
reachable by sampling and those at which they become reliable would bear
on [CLAIM-695](../claims.d/CLAIM-695.md)'s account of amortized search and on [QUESTION-039](../questions.d/QUESTION-039.md). A
direction whose removal takes away reliability but not sampling
reachability would support [CLAIM-765](../claims.d/CLAIM-765.md)'s independence of
identifiability and localization in this domain; no such direction at any
stage would bear on the owner's alternative that identities stay
compositional.

## Cost

Not estimated; small fine-tunes of an open text-to-image model, a
face-match model and repeated sampling at each checkpoint.
