---
number: 2690
status: Active
formerly:
- THEORY-tmpbzopm
title: 'Many SAE directions persist across width and data'
short_label: "SAE directions persist"
statement: >-
  In TopK sparse autoencoders of width 512 to 131,072 on two text
  embedding models, a large share of the directions learned at one width
  have a match (cosine at least 0.7) in every wider SAE, about 70% from
  width 4,096 and 39–59% from 512 or 32,768, and SAEs of width 16,384
  trained on different data splits share 26–59% of their directions,
  where PCA bases fitted to the same splits share at most 15%
version: 2
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Active from NOTE-2596, the filer's reading of the main text
    and the robustness appendices (C, D, F.1, G.1). One study on two
    models; the title claims what its matchings measured, nothing in the
    record contradicts it, and the counts were checked against their
    percentages. What the measurements are evidence for is
    THEORY-2691's question, not this one's.
- version: 2
  date: '2026-12-18'
  note: >-
    Appendices read: the planted-atom persistence of App. G.2 added under
    What this does not say, as the benchmark the measured shares fall
    short of. The status is unchanged.
warrant: empirical
defeated_if: >-
  A reproduction on the released code or on fresh SAEs of the same
  widths and data in which, by the same matching criterion, the share of
  directions matched in every wider SAE, or across disjoint data splits,
  is near what seed-to-seed variation at equal width alone produces
  between unrelated dictionaries; or an error in the matching that
  inflates the counts. Not defeated by a lower share in another model or
  layer, which the title does not claim.
tags:
- representation-learning
date: '2026-12-18'
source:
- LIT-4348
bears_on:
- QUESTION-274
summary: >-
  Peng, Kleinberg and Garg (2026), [LIT-4348](../literature.d/LIT-4348.md), read in [NOTE-2596](../notes.d/NOTE-2596.md),
  §4 and Appendices D and E. The sharp edges: persistence is not monotone
  in width, and the headline 70% is the 4K peak; cross-seed agreement at
  equal width is 87% at 4K and 55% at 32K, so part of what does not
  persist is seed noise; k rises with width, and at fixed k persistence
  is lower; the PCA baseline for sharing across data is weak; the
  representations are pooled sentence embeddings, not residual streams.
---
<!-- pattern-ok-file: retired-citations THEORY-2691 — Proposed; the account these measurements are offered for -->

# THEORY-2690: Many SAE directions persist across width and data

## Source

Peng, Kleinberg and Garg (2026), "A Testable Theory of Atomic Features",
arXiv 2610.05794, [LIT-4348](../literature.d/LIT-4348.md), read in [NOTE-2596](../notes.d/NOTE-2596.md).

## What was actually shown

- **Persistence across width.** SAEs at nine widths, 512 to 131,072, on
  gemini-embedding-2 and llama-embed-nemotron-8b embeddings of 90M texts.
  A source direction is persistent if, in an independent maximum
  matching to each wider SAE at cosine 0.7, it is matched every time.
  From 4K: 72.6% (Gemini), 69.4% (Nemotron). From 512: 59.2%, 50.6%. From
  32K: 48.5%, 38.9%. By activation correlation at 0.7 from 4K: 59.7%,
  66.4%. With k fixed at 128: 43.2% to 63.6%. Across a second seed at
  equal width: 91.8% of 512, 87.0% of 4K and 54.5% of 32K directions
  match.
- **Sharing across data.** Width 16,384, k = 64, on five distributions
  (full, wiki, no_wiki, two random halves): 26–59% of directions shared
  pairwise; PCA's d components fitted to the same splits share at most
  15%, median 1%, by absolute cosine.
- **Prevalence.** More prevalent features are more often persistent, and
  more often shared across data.

Either result could have come out the other way: persistence near zero
from every width would have been the strong form of feature splitting.

## What this does not say

- That a growing prefix of a fixed set is recovered. Persistence from
  wider sources is lower, not higher, and no width shows the set
  closing.
- That the shares are high in the theory's own terms. On planted atoms
  with matched sparsity the same metric gives 92–99% by activation (App.
  G.2).
- That the persistent directions are the model's own units, or carry a
  causal role ([THEORY-965](THEORY-965.md)). Only directions and activation correlations
  were compared.
- That circuits built over these dictionaries would agree
  ([QUESTION-274](../questions.d/QUESTION-274.md)).
- That the residual streams of language models behave alike: the
  setting is two pooled embedding models.
