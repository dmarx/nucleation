---
status: Open
title: 'Search for a replication of the coverage-over-volume result for compositional generalization with checkpoints chosen without the unseen pairs'
version: 1
stage: idea
delegation: agent
urgency: low
method:
- reading
tags:
- representation-learning
- compositionality
- learning-theory
date: '2026-12-08'
line:
- learned-structure
advances:
- QUESTION-207
- THEORY-794
summary: >-
  THEORY-794's `promote_when` and QUESTION-207 ask for the same test, so
  neither can move without it. Filed at the owner's word of 2026-12-08,
  after the promotion review of that day, which left both.
---

# LEAD-tmphhvzd: Search for a replication of the coverage-over-volume result for compositional generalization with checkpoints chosen without the unseen pairs

## The plan

THEORY-117 holds what Uselis, Dittadi and Oh measured. In ResNet-50s
trained from scratch on two-concept grids, coverage of combinations beat
up to four times more data of the same combinations, with checkpoints
chosen by their score on the unseen pairs. THEORY-794 states the general
reading, which is that diversity of combinations, not volume, drives
compositional generalization.

Search the literature since 2025 for a study that compares coverage with
volume using model selection on a validation split disjoint from the
unseen combinations. A study in another architecture, or with more than
two concepts, would also serve. Read what is found under the read-and-file
skill.

- A study confirming the result meets THEORY-794's `promote_when` and
  answers QUESTION-207.
- A study failing it narrows THEORY-794 to oracle selection.

If no such study exists, the lead becomes an experiment: rerun the
comparison with honest selection. That would need compute and a person.
