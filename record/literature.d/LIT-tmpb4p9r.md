---
status: Deferred
status_note: >-
  registered 2026-12-09 from [LEAD-362](../leads.d/LEAD-362.md)'s reading of Nissim and Stemmer
  (2015), whose arXiv record says that paper "was merged with another
  manuscript and is now subsumed by arXiv:1511.02513"; a lawful copy is
  on arXiv. Only the abstract page, its comments line and the statement
  of Theorem 7.2 were read; the proofs were not
title: 'Algorithmic Stability for Adaptive Data Analysis'
version: 1
history:
- version: 1
  date: '2026-12-09'
  note: >-
    Filed, not read, as the work that subsumes LIT-3838 (arXiv:1504.05800,
    withdrawn on 10 Nov 2015). Title, authors and date checked against the
    arXiv abstract page (v1, 8 Nov 2015, the only version); the STOC 2016
    DOI checked against Crossref, with no email address sent (ADR-008).
    Searched the record's tree and every remote branch by arXiv id and
    title: not held.
tags:
- mathematical-statistics
- learning-theory
- privacy
date: '2026-12-09'
published: '2015-11-08'
arxiv: '1511.02513'
doi: '10.1145/2897518.2897566'
first_author: 'Bassily'
keywords:
- 'adaptive data analysis'
- 'differential privacy'
- 'algorithmic stability'
- 'max-KL stability'
implementations: []
summary: >-
  Raef Bassily, Kobbi Nissim, Adam Smith, Thomas Steinke, Uri Stemmer and
  Jonathan Ullman (2015; STOC 2016), arXiv:1511.02513. It "unifies and
  subsumes" Bassily, Smith, Steinke and Ullman (arXiv:1503.04843) and
  Nissim and Stemmer ([LIT-3838](LIT-3838.md)): a transfer theorem by which a mechanism
  that is (α, αβ)-stable and (α, αβ)-accurate on its sample is
  (O(α), O(β))-accurate on the population for adaptively chosen
  low-sensitivity queries, without a union bound over the queries. Its
  Theorem 7.2, as stated, is the successor of Nissim and Stemmer's
  transfer: for ε in (0, 1/3), δ in (0, ε/4) and n ≥ (1/ε²) log(4ε/δ),
  an (ε, δ)-stable algorithm outputting a Δ-sensitive query q has
  P[|q(P) − q(x)| ≥ 18εΔn] < δ/ε. Unverified until read.
---

# LIT-tmpb4p9r: Algorithmic Stability for Adaptive Data Analysis

Bassily, Nissim, Smith, Steinke, Stemmer and Ullman (2015; STOC 2016),
arXiv:1511.02513.

## Key takeaways

- Registered, not read. The merged successor of Nissim and Stemmer's
  transfer theorem ([LIT-3838](LIT-3838.md)), stated for low-sensitivity queries, with
  a confidence of δ/ε where the earlier paper had (2δ/ε) ln(2/ε), at
  accuracy 18ε in place of 13ε.

## Standing in the record

Registered Deferred so that the record knows where Nissim and Stemmer's
result went after its withdrawal. Thresholdout's guarantee, as the
NeurIPS paper proves it, cites the withdrawn paper, which was read
([NOTE-tmpd9zw6](../notes.d/NOTE-tmpd9zw6.md)); nothing the record holds rests on this one.
