---
status: Active
title: 'How Many Features Can a Language Model Store Under the Linear Representation Hypothesis?'
version: 3
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed, not read. Registered from the reading of Peng, Kleinberg and
    Garg (LIT-tmpt10hg), which cites it as [14] for the formalization of
    the linear representation hypothesis that its Postulate 1 adopts.
    Bibliography from the PMLR page (fetched 2026-12-18, no email address
    sent): Nikhil Garg, Jon Kleinberg and Kenny Peng, Proceedings of the
    Thirty Ninth Conference on Learning Theory, PMLR 336:5358–5376,
    publication date 29 June 2026. No arXiv id found: the arXiv API title
    search returned nothing. Not held: no hit for the title in
    record/literature.d on staging.
- version: 2
  date: '2026-12-18'
  note: >-
    Read in full the same day, at the owner's "read and file
    LIT-tmp7ojyl", in NOTE-tmp85pqj, from the PDF the PMLR page links
    (its GitHub asset; the proceedings.mlr.press PDF address returned
    404). Status Deferred to Active. Version 1's "Postulate 1 adopts"
    this paper's formalization is corrected in the summary: the
    atomic-features paper takes this paper's linear representation and
    its nonlinear-accessibility question, adds nonnegativity and a lower
    restricted isometry property, and does not use linear accessibility,
    which is this paper's main subject.
- version: 3
  date: '2026-12-18'
  note: >-
    Nelson, Nguyễn and Woodruff read the same day (LIT-tmpji07t,
    NOTE-tmp2jypd): the upper bound is theirs, from 2012, as their Lemma 2
    at incoherence ε/k; the lower bound is not in their paper.
tags:
- learning-theory
- representation-learning
- anthology-candidate
date: '2026-12-18'
published: '2026-06-29'
url: 'https://proceedings.mlr.press/v336/garg26a.html'
first_author: 'Garg'
keywords: ['linear representation hypothesis', 'linear accessibility', 'superposition', 'linear compressed sensing', 'linear probes']
implementations: []
summary: >-
  Garg, Kleinberg and Peng (2026), COLT 2026, PMLR 336. The paper splits
  the linear representation hypothesis into linear representation (f =
  Az, with k-sparse z ∈ [−1, 1]^m) and linear accessibility (each feature
  read to within ε by a linear probe). Under both, d = O_ε(k² log m)
  dimensions suffice and Ω_ε((k²/log k) log(m/k)) are needed, against
  O(k log(m/k)) with a nonlinear decoder ([THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md)). The lower
  bound comes from Alon's rank bound for near-identity matrices and
  Turán's theorem, and also covers a bias and a monotone activation. A
  feature's representation and probe vectors can be nearly orthogonal
  unless norms are bounded ([THEORY-tmp4xfbc](../theory.d/THEORY-tmp4xfbc.md)). The bounds are worst case
  over every k-sparse input.
---

# LIT-tmp7ojyl: How Many Features Can a Language Model Store Under the Linear Representation Hypothesis?

Garg, Kleinberg and Peng (2026). COLT 2026, PMLR 336:5358–5376.

## Standing in the record

Read on 2026-12-18 in [NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md). It is the record's bound on
superposition under a linear readout, and it reaches the open
superposition thread of [QUESTION-120](../questions.d/QUESTION-120.md).

The atomic-features paper, [LIT-tmpt10hg](LIT-tmpt10hg.md), which registered it, builds on
its linear representation but not on its linear accessibility.

Its upper bound is in the sketching literature. Nelson, Nguyễn and
Woodruff (2012), [LIT-tmpji07t](LIT-tmpji07t.md), read in [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md), give it as point
query with an incoherent matrix and the readout AᵀAx ([THEORY-tmpn5vn5](../theory.d/THEORY-tmpn5vn5.md)).
Its lower bound is new.
