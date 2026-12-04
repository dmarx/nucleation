---
status: Active
status_note: >-
  read in part 2026-12-04 ([NOTE-tmpeulvb](../notes.d/NOTE-tmpeulvb.md)) from arXiv 2407.16212v2; worth reading
  as a survey of design criteria and of sequential design as a belief-
  state MDP, and for the result that in linear-Gaussian models feedback
  adds nothing, so sequential and batch design coincide ([THEORY-tmpnepsm](../theory.d/THEORY-tmpnepsm.md))
title: 'Optimal experimental design: Formulations and computations'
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
    Read in part the same day by a delegated reader from
    https://arxiv.org/pdf/2407.16212 (v2, 29 April 2026, carrying the
    publisher's notice): §1, §2.1–2.2, the end of §2.3.2, §2.4 and §5 in
    full; §3.4.1, §4.2.2–4.2.3 and §6.1 in part; the rest skimmed by
    heading (NOTE-tmpeulvb). Status Deferred → Active.
tags:
- mathematical-statistics
- probabilistic-modeling
date: '2026-12-04'
published: '2024-07-23'
doi: '10.1017/S0962492924000023'
arxiv: '2407.16212'
first_author: 'Huan'
keywords:
- 'optimal experimental design'
- 'expected information gain'
- 'sequential design'
- 'belief MDP'
implementations: []
summary: >-
  Huan, Jagalur and Marzouk (2024), Acta Numerica. A survey of optimal
  experimental design: classical and Bayesian alphabetic criteria,
  expected information gain and its goal-oriented forms, estimators and
  optimization (with greedy guarantees where the criterion is submodular,
  as log-det D-optimality is), and sequential design as a finite-horizon
  belief-state MDP that combines lookahead and feedback. In linear-
  Gaussian models the posterior covariance does not depend on the data, so
  feedback adds nothing and sequential design coincides with batch design.
---

# LIT-tmpumsib: Optimal experimental design: Formulations and computations

Huan, X., Jagalur, J., & Marzouk, Y. (2024). Optimal experimental design: formulations and computations. Acta Numerica, 33, 715–840. doi:10.1017/S0962492924000023. arXiv:2407.16212.

Read in [NOTE-tmpeulvb](../notes.d/NOTE-tmpeulvb.md); its account is [THEORY-tmpnepsm](../theory.d/THEORY-tmpnepsm.md).

## Key takeaways

- Greedy design has feedback without lookahead, batch design lookahead without feedback, sequential design both.
- In linear-Gaussian models the posterior covariance is free of the data, so feedback is worthless there and the whole design can be planned in advance.

## Standing in the record

Read because the exchange cites it for its linear-Gaussian update and for non-myopic design. The survey's own result is that the exchange's linear-Gaussian example of a design "transforming susceptibility" can be planned entirely in advance ([NOTE-tmpeulvb](../notes.d/NOTE-tmpeulvb.md)).
