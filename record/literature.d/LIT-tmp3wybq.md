---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmp1enqa](../notes.d/NOTE-tmp1enqa.md)) from arXiv 1703.03365v3; worth reading as a
  learned predictor of an acquisition's immediate effect, the one-step
  drop in test error from one label given a few statistics of the
  classifier, used greedily and transferred from synthetic 2D data to real
  tasks ([THEORY-tmp7abpp](../theory.d/THEORY-tmp7abpp.md))
title: 'Learning Active Learning from Data'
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
    https://arxiv.org/pdf/1703.03365 (v3, 14 July 2017): the main text in
    full; the supplementary material not reached (not on arXiv; the
    NeurIPS page lists none) and the plotted curves not readable from the
    text (NOTE-tmp1enqa). Status Deferred → Active.
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
published: '2017-03-09'
arxiv: '1703.03365'
first_author: 'Konyushkova'
keywords:
- 'active learning'
- 'meta-learning'
- 'expected error reduction'
- 'transfer'
implementations: []
summary: >-
  Konyushkova, Sznitman and Fua (2017), NeurIPS. Active-learning query
  selection as regression: Monte-Carlo simulation on representative
  labelled data pairs hand-chosen statistics of the classifier and a
  candidate with the drop in test loss from adding that one label, a
  random forest learns the mapping, and the strategy picks the candidate
  with the largest predicted drop. Trained on synthetic 2D data it beats
  uncertainty sampling on real binary tasks; an iterative variant trains
  on states its own strategy reaches. The predictor's accuracy is never
  reported.
---

# LIT-tmp3wybq: Learning Active Learning from Data

Konyushkova, K., Sznitman, R., & Fua, P. (2017). Learning active learning from data. NeurIPS 2017. arXiv:1703.03365.

Read in [NOTE-tmp1enqa](../notes.d/NOTE-tmp1enqa.md); its account is [THEORY-tmp7abpp](../theory.d/THEORY-tmp7abpp.md).

## Key takeaways

- A learned predictor of one label's immediate effect on error can make a good greedy acquisition rule and transfer across binary tasks.
- What is predicted is myopic and scalar, on a fixed test set; the predictor is judged only through the policy it induces.

## Standing in the record

Read because the exchange cites it as a precedent for learning a developmental predictor rather than a policy. It is a predictor of immediate error change on a fixed task, never evaluated as a predictor ([NOTE-tmp1enqa](../notes.d/NOTE-tmp1enqa.md)).
