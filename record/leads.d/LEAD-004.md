---
number: 4
status: Open
formerly:
- LEAD-tmpadknn
title: 'Test whether acquired organization changes which probes a learner can afford or chooses to make: random, uncertainty, information-gain, expected-free-energy and cost-aware probe selection after the environment changes, with a forced-probe condition separating inquiry failure from inference failure'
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
method:
- empirical
tags:
- learning-theory
- representation-learning
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
advances:
- CLAIM-754
presupposes:
- LEAD-006
summary: >-
  ChatGPT's inquiry experiment (A80), filed as a dated note on [CLAIM-754](../claims.d/CLAIM-754.md):
  the test of the inquiry frontier moving apart from the operational one.
---
<!-- inactive-ok-file: TERM-tmph9upm — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-754 — Proposed or newly filed; cited in this filing of 2026-11-19 -->

# LEAD-004: Test whether acquired organization changes which probes a learner can afford or chooses to make: random, uncertainty, information-gain, expected-free-energy and cost-aware probe selection after the environment changes, with a forced-probe condition separating inquiry failure from inference failure

## What it would do

After a learner has a strong model, change the environment so the model
is incomplete; compare probe-selection policies; give a locked-in learner
the corrective evidence it would not seek. If it updates, the failure was
in inquiry; if not, in inference or plasticity.

## What is not yet settled

A task-composition setting, found in prior work or built ([LEAD-006](LEAD-006.md)), the probe costs, and what counts as two learners
with the same present competence.

## Note of 2026-11-19: the task-composition readings, read
<!-- inactive-ok-file: THEORY-2092 — Proposed or newly filed; cited from the readings of 2026-11-19 -->

He and colleagues ([THEORY-2092](../theory.d/THEORY-2092.md)) give a concrete pair of learners with
similar present competence (a grokked and a shortcut model) whose later
acquisition differs, which bears on this lead's unsettled point of what
counts as the same present competence.

## Note of 2026-12-04: the turns on developmental intelligence in pretraining and in self-play

A's turn on pretraining extends this lead to frozen checkpoints, which
are periodically given the choice of experiments, observations or
demonstrations. It names the measure inquiry-policy competence
([TERM-tmph9upm](../terms.d/TERM-tmph9upm.md)). The measure is whether the choice improves the conditions
of later inquiry, not how much uncertainty it reduces. The forced-probe
control appears as supplying the evidence the learner failed to seek.
