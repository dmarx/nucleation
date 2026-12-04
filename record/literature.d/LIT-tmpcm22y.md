---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmpc43m6](../notes.d/NOTE-tmpc43m6.md)) from the arXiv preprint 1707.00183v2; worth
  reading as the learning-progress teacher: subtasks chosen by the
  absolute slope of the student's learning curve on each, by bandit
  heuristics in place of the POMDP the paper states ([THEORY-tmpgvloq](../theory.d/THEORY-tmpgvloq.md)); the journal
  version was not read
title: 'Teacher-Student Curriculum Learning'
version: 2
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Filed, not read, from the pasted exchange on developmental active
    learning, which cites it. Identifiers checked against the arXiv API
    and, where there is a DOI, Crossref. Not held on the record or in any
    open pull request.
- version: 2
  date: '2026-12-04'
  note: >-
    Read the same day by a delegated reader from
    https://arxiv.org/pdf/1707.00183 (v2, 29 November 2017, NIPS 2017 Deep
    RL Symposium), in full, and compared with v1; the TNNLS version of
    record (IEEE, no open copy listed by OpenAlex) was not attempted, and
    its PubMed abstract matches (NOTE-tmpc43m6). Status Deferred → Active.
tags:
- learning-theory
- learning-and-conditioning
date: '2026-12-04'
published: '2017-07-01'
doi: '10.1109/TNNLS.2019.2934906'
arxiv: '1707.00183'
first_author: 'Matiisen'
keywords:
- 'curriculum learning'
- 'learning progress'
- 'bandits'
- 'reinforcement learning'
implementations: []
summary: >-
  Matiisen, Oliver, Cohen and Schulman (2020; preprint 2017). Curriculum
  learning as a teacher choosing which of several predefined subtasks a
  student trains on: the paper poses the teacher's problem as a POMDP
  whose return is the sum of final scores, then uses non-stationary bandit
  heuristics valuing each subtask by the absolute slope of the student's
  learning curve on it, so forgotten tasks are revisited. On LSTM decimal
  addition and Minecraft navigation it matched or beat hand-designed
  curricula; uniform sampling was competitive on 2D addition, and the
  absolute value mattered most. Each task is credited only with its own
  progress.
---

# LIT-tmpcm22y: Teacher-Student Curriculum Learning

Matiisen, T., Oliver, A., Cohen, T., & Schulman, J. (2020). Teacher–student curriculum learning. IEEE Transactions on Neural Networks and Learning Systems, 31(9), 3732–3740. doi:10.1109/TNNLS.2019.2934906. arXiv:1707.00183.

Read in [NOTE-tmpc43m6](../notes.d/NOTE-tmpc43m6.md); its account is [THEORY-tmpgvloq](../theory.d/THEORY-tmpgvloq.md).

## Key takeaways

- A teacher valuing each subtask by the student's recent progress on it can match hand-designed curricula.
- The far-sighted objective is stated and set aside; gains a task produces elsewhere are not credited to it.

## Standing in the record

Read as a comparator the exchange names for automatic curriculum learning. It values each acquisition by its own present progress, the valuation the exchange says can miss acquisitions with no immediate benefit; the paper does not test such a case ([NOTE-tmpc43m6](../notes.d/NOTE-tmpc43m6.md)).
