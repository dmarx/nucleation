---
status: Deferred
status_note: >-
  registered 2026-12-08 from [LEAD-362](../leads.d/LEAD-362.md)'s reading of the NeurIPS
  reusable-holdout paper, which states and relies on its approximate-
  privacy transfer theorem (Theorem 8 there); not yet read
title: 'On the Generalization Properties of Differential Privacy'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read, as a work NOTE-tmpqes1d quotes at second hand:
    Dwork et al. state its theorem as their Theorem 8 and use it for the
    second branch of Thresholdout's guarantee (Lemma 24). arXiv
    identifier, title, authors and date checked against the arXiv API on
    2026-12-08. Not held on the record.
tags:
- mathematical-statistics
- learning-theory
- privacy
date: '2026-12-08'
published: '2015-04-22'
arxiv: '1504.05800'
first_author: 'Nissim'
keywords:
- 'differential privacy'
- 'generalization'
- 'adaptive data analysis'
implementations: []
summary: >-
  Kobbi Nissim and Uri Stemmer (2015), arXiv:1504.05800. As Dwork et al.
  state it (NeurIPS paper, Theorem 8): for an (ε, δ)-differentially
  private algorithm outputting φ: X → [0, 1] and n ≥ 2 ln(8/δ)/ε²,
  P[|P[φ] − E_S[φ]| ≥ 13ε] ≤ (2δ/ε) ln(2/ε). Unverified until read.
---

# LIT-tmpd4z0u: On the Generalization Properties of Differential Privacy

Kobbi Nissim and Uri Stemmer (2015), arXiv:1504.05800.

## Standing in the record

Registered Deferred, unread. Thresholdout's guarantee as the record now
states it ([CLAIM-tmpoc5ie](../claims.d/CLAIM-tmpoc5ie.md)) takes this work's transfer theorem as stated in
[NOTE-tmpqes1d](../notes.d/NOTE-tmpqes1d.md); reading it would close what [LEAD-362](../leads.d/LEAD-362.md) left open.
