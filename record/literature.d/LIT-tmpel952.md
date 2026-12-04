---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmphp0rr](../notes.d/NOTE-tmphp0rr.md)) from arXiv 1708.00088v1 and the PMLR copy;
  worth reading as an acquisition policy meta-learned end to end by
  reinforcement learning across related tasks, with no model of how an
  acquisition changes the learner ([THEORY-tmpd7n35](../theory.d/THEORY-tmpd7n35.md))
title: 'Learning Algorithms for Active Learning'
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
    https://arxiv.org/pdf/1708.00088 (v1, 31 July 2017), all of it, and
    compared word for word with the open PMLR PDF
    (https://proceedings.mlr.press/v70/bachman17a/bachman17a.pdf), which
    matches apart from one abstract phrase; no supplement exists (NOTE-tmphp0rr).
    Status Deferred → Active.
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
published: '2017-07-31'
arxiv: '1708.00088'
first_author: 'Bachman'
keywords:
- 'active learning'
- 'meta-learning'
- 'reinforcement learning'
- 'Matching Networks'
implementations: []
summary: >-
  Bachman, Sordoni and Trischler (2017), ICML. Pool-based active learning
  as meta-learning: a Matching-Network model with an LSTM controller
  chooses one item per step to label, from gated similarity features, and
  predicts held-out labels; selection, representation and prediction are
  trained jointly across episodes by policy gradient on held-out
  prediction quality summed over steps. On Omniglot it nearly matches a
  class-balanced labelled set, as does a hand-built diversity heuristic;
  on cold-start MovieLens it beats fixed heuristics by 2.5% RMSE after 10
  ratings.
---

# LIT-tmpel952: Learning Algorithms for Active Learning

Bachman, P., Sordoni, A., & Trischler, A. (2017). Learning algorithms for active learning. ICML, PMLR 70, 301–310. arXiv:1708.00088.

Read in [NOTE-tmphp0rr](../notes.d/NOTE-tmphp0rr.md); its account is [THEORY-tmpd7n35](../theory.d/THEORY-tmpd7n35.md).

## Key takeaways

- An acquisition policy can be meta-learned across related tasks without any model of what an acquisition will do to the learner.
- Its advantage over a simple heuristic is small on Omniglot and largest where the task is personalized.

## Standing in the record

Read because the exchange cites it as a precedent for learning an acquisition policy directly. It is, and the learner it serves never develops: acquisition only grows a support set read by a fixed predictor ([NOTE-tmphp0rr](../notes.d/NOTE-tmphp0rr.md)).
