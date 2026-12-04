---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmplg7dz](../notes.d/NOTE-tmplg7dz.md)) from arXiv 2304.08151v1; worth reading for the
  separation of parameter information from predictive information in
  active learning, and for EPIG, the expected information a label gives
  about predictions on a supplied target input distribution ([THEORY-tmpbstvu](../theory.d/THEORY-tmpbstvu.md))
title: 'Prediction-Oriented Bayesian Active Learning'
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
    https://arxiv.org/pdf/2304.08151 (v1, carrying the AISTATS 2023 PMLR
    206 header): §§1–7 in full, Appendix D and the opening of Appendix A;
    Appendices B, C, E, F and G skimmed (NOTE-tmplg7dz). Status Deferred →
    Active.
tags:
- probabilistic-modeling
- learning-theory
date: '2026-12-04'
published: '2023-04-17'
arxiv: '2304.08151'
first_author: 'Bickford Smith'
keywords:
- 'active learning'
- 'Bayesian experimental design'
- 'expected information gain'
- 'BALD'
implementations: []
summary: >-
  Bickford Smith et al. (2023), AISTATS. BALD, the expected information a
  label gives about a model's parameters, can grow without bound while the
  information gained about predictions of interest goes to zero, because
  it has no notion of an input distribution. EPIG instead takes the
  expected mutual information between a candidate's label and the label of
  a target input drawn from a target input distribution the practitioner
  supplies, and in classification experiments matches or beats BALD, most
  of all on pools with many irrelevant inputs. The target is fixed and
  exogenous throughout.
---

# LIT-tmprxx76: Prediction-Oriented Bayesian Active Learning

Bickford Smith, F., Kirsch, A., Farquhar, S., Gal, Y., Foster, A., & Rainforth, T. (2023). Prediction-oriented Bayesian active learning. AISTATS, PMLR 206. arXiv:2304.08151.

Read in [NOTE-tmplg7dz](../notes.d/NOTE-tmplg7dz.md); its account is [THEORY-tmpbstvu](../theory.d/THEORY-tmpbstvu.md).

## Key takeaways

- Information about parameters and information about predictions can come apart without limit (Example 1).
- EPIG values a label by what it tells about predictions on a supplied target distribution; nothing lets that distribution depend on the acquisition.

## Standing in the record

Read because the exchange builds an endogenous-target extension on it. EPIG with a fixed target is the special case [CLAIM-1575](../claims.d/CLAIM-1575.md) names, utility under the present distribution; the extension is the exchange's own ([NOTE-tmplg7dz](../notes.d/NOTE-tmplg7dz.md)).
