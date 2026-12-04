---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmpdek35](../notes.d/NOTE-tmpdek35.md)) from arXiv 1003.3967v5; worth reading for the
  conditions, adaptive monotonicity and adaptive submodularity, under
  which greedy acquisition provably approaches the best adaptive policy,
  and the hardness without them ([THEORY-tmprajhg](../theory.d/THEORY-tmprajhg.md)); cite v5, which withdraws a bound
  the version of record still states
title: 'Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization'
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
    https://arxiv.org/pdf/1003.3967 (v5, 6 December 2017): §§1–5 and 12 in
    full, parts of §§9, 11, 13–15; the applications, experiments and most
    proofs skipped. Theorems 5.2, 5.8, 5.9 and 12.1 and §3.4 were compared
    against the open JAIR PDF
    (https://www.jair.org/index.php/jair/article/download/10731/25633).
    The DOI the JAIR page states, 10.1613/jair.3278, is not registered at
    doi.org, Crossref or DataCite, so the entry cites arXiv (NOTE-tmpdek35).
    Status Deferred → Active.
tags:
- operations-research
- learning-theory
date: '2026-12-04'
published: '2010-03-21'
arxiv: '1003.3967'
first_author: 'Golovin'
keywords:
- 'adaptive submodularity'
- 'greedy algorithms'
- 'active learning'
- 'stochastic optimization'
implementations: []
summary: >-
  Golovin and Krause (2011), JAIR 42. Adaptive submodularity generalizes
  diminishing returns from sets to policies: the expected marginal benefit
  of an item, given what has been observed, does not increase as more is
  observed. Under it and adaptive monotonicity, with a known prior over
  fixed item states, the greedy policy obtains at least 1−1/e of the best
  adaptive policy with the same budget, with log or squared-log guarantees
  for cover problems; without it no polynomial policy approximates the
  optimum to within O(|E|^(1−ε)) unless the polynomial hierarchy
  collapses, even for linear objectives. Selections that change the
  underlying states are outside the theory.
---

# LIT-tmp9x2or: Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization

Golovin, D., & Krause, A. (2011). Adaptive submodularity: theory and applications in active learning and stochastic optimization. Journal of Artificial Intelligence Research, 42, 427–486. arXiv:1003.3967 (v5, 2017).

Read in [NOTE-tmpdek35](../notes.d/NOTE-tmpdek35.md); its account is [THEORY-tmprajhg](../theory.d/THEORY-tmprajhg.md).

## Key takeaways

- Diminishing expected returns conditioned on observations make greedy acquisition provably near-optimal against adaptive policies.
- Without that property, greedy and every efficient policy can be arbitrarily bad; the paper's own synergies are informational, with linear objectives.

## Standing in the record

Read because the exchange cites it beside its example of complementary acquisitions. The paper gives sufficient conditions for greedy to work and worst-case hardness without them, not conditions under which complementarities defeat greedy ([NOTE-tmpdek35](../notes.d/NOTE-tmpdek35.md)). Its JAIR Theorem 5.8 was corrected in arXiv v5.
