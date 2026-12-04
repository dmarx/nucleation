---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmpszy4f](../notes.d/NOTE-tmpszy4f.md)) from arXiv 2103.02438v2; worth reading for
  total expected information gain as a function of a design policy, which
  lets a policy trained before the experiment trade one step's information
  for the total ([THEORY-tmpigkf5](../theory.d/THEORY-tmpigkf5.md))
title: 'Deep Adaptive Design: Amortizing Sequential Bayesian Experimental Design'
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
    https://arxiv.org/pdf/2103.02438 (v2, carrying the ICML 2021 PMLR 139
    header): abstract, §§1–7 and the parts of Appendix A behind Theorems
    1–3; Appendices B–D skipped (NOTE-tmpszy4f). Status Deferred → Active.
tags:
- probabilistic-modeling
- operations-research
date: '2026-12-04'
published: '2021-03-03'
arxiv: '2103.02438'
first_author: 'Foster'
keywords:
- 'Bayesian optimal experimental design'
- 'amortization'
- 'policy'
- 'expected information gain'
implementations: []
summary: >-
  Foster, Ivanova, Malik and Rainforth (2021), ICML. The total expected
  information gain of a T-step adaptive Bayesian experiment, as a function
  of a design policy on the history, equals the mutual information between
  the parameters and the whole history; a network trained before the
  experiment on a contrastive lower bound (sPCE) proposes each design in a
  forward pass, and can be non-myopic. Model, prior, likelihood and
  inference rule are fixed, and the optimal policy depends on the history
  only through the posterior.
---

# LIT-tmpsnvdh: Deep Adaptive Design: Amortizing Sequential Bayesian Experimental Design

Foster, A., Ivanova, D. R., Malik, I., & Rainforth, T. (2021). Deep adaptive design: amortizing sequential Bayesian experimental design. ICML, PMLR 139. arXiv:2103.02438.

Read in [NOTE-tmpszy4f](../notes.d/NOTE-tmpszy4f.md); its account is [THEORY-tmpigkf5](../theory.d/THEORY-tmpigkf5.md).

## Key takeaways

- Total EIG is a function of the policy, so a learned policy can give up one step's information for the total (a two-step example against the exact myopic policy).
- The state the policy needs is the posterior: lookahead is over a fixed learner's belief states.

## Standing in the record

Read because the exchange cites it for non-myopic design. Its non-myopia is lookahead over the beliefs of a learner whose model and update rule never change, which is the case the exchange wants to go beyond ([NOTE-tmpszy4f](../notes.d/NOTE-tmpszy4f.md)).
