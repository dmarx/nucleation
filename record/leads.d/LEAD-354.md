---
number: 354
status: Open
formerly:
- LEAD-tmp7d75i
title: 'Build benchmark families in which an abstraction gives little present benefit but opens a new family of problems, with decoy abstractions, and test whether learners choose it over more examples'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- cognition
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
advances:
- CLAIM-756
- CLAIM-1575
- CLAIM-1831
summary: >-
  A's "capability before need", from §5 of the turn on measuring
  developmental intelligence during pretraining of the exchange on
  developmental prediction the owner pasted on 2026-12-04, with the
  shortcut-against-abstraction task of §7. A calls it a direct test of
  [CLAIM-1575](../claims.d/CLAIM-1575.md) and [CLAIM-756](../claims.d/CLAIM-756.md). It is close to [LEAD-302](LEAD-302.md) and to the synthetic
  environment lead filed in the pull request filing the earlier turns on
  developmental active learning. The wording is A's; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-756 — Proposed, Rejected or new; entries this filing cites as open -->

# LEAD-354: Build benchmark families in which an abstraction gives little present benefit but opens a new family of problems, with decoy abstractions, and test whether learners choose it over more examples

## Design

A learner starts on the elementary operations of an unfamiliar symbolic
system and chooses between two acquisitions:

- **More examples.** These improve present accuracy within the existing
  task family.
- **An abstraction.** This gives little immediate improvement, but makes
  a new family of problems formulable and solvable.

A learner pursuing immediate performance picks the examples. One with an
adequate model of developmental consequences may pick the abstraction.

- **Decoys.** Several abstractions are offered, some useful and some only
  superficially sophisticated. Credit goes to discriminating their
  formative consequences, not to preferring abstraction as such.
- **Look-alike tasks.** Two tasks look identical at first. One favours a
  memorized shortcut, the other a transferable abstraction. Across
  checkpoints, measure whether the learner comes to anticipate which
  inductive regime supports later learning, against merely having a
  useful bias or learning which bias fits.
