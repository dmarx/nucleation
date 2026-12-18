---
status: Active
title: 'A Testable Theory of Atomic Features'
version: 4
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed, not read, at the owner's "read and file" of 2026-12-18.
    Identifier checked on the arXiv abstract page (the arXiv API answered
    "Rate exceeded"), no email address sent. Not held: no hit for the
    arXiv id, the title, "atomic features", "recovery principle" or Kenny
    Peng in record/ on staging or on the heads of the 1,204 remote
    branches (ADR-154).
- version: 2
  date: '2026-12-18'
  note: >-
    Read on 2026-12-18 in NOTE-tmpxv14p, by the filer, from the arXiv PDF
    (v1 of 5 October 2026, the only version); the readings are
    THEORY-tmpbzopm, THEORY-tmpks2o4 and THEORY-tmpe96o0. Bibliography
    confirmed from the text: Kenny Peng, Jon Kleinberg and Nikhil Garg,
    Cornell University; arXiv 2610.05794 [cs.AI]. Summary rewritten from
    the reading.
- version: 3
  date: '2026-12-18'
  note: >-
    The remaining appendices read on 2026-12-18, at the owner's "read the
    appendices": the proofs (A, B), the experiment appendices, the
    molecules (H), manifolds (I) and cross-model matching (J). NOTE-tmpxv14p revised to its version 2. The status is unchanged.
- version: 4
  date: '2026-12-18'
  note: >-
    Garg, Kleinberg and Peng read the same day (LIT-tmp7ojyl,
    NOTE-tmp85pqj): the statement that Postulate 1 is their COLT formalization
    is corrected. Postulate 1 shares its linear representation, not its
    linear readout.
tags:
- representation-learning
- learning-theory
- anthology-candidate
date: '2026-12-18'
published: '2026-10-05'
arxiv: '2610.05794'
first_author: 'Peng'
keywords:
- linear representation hypothesis
- sparse autoencoders
- dictionary learning
- atomic features
- recovery principle
- feature splitting
implementations:
- https://github.com/kennylpeng/atomic_theory
summary: >-
  Peng, Kleinberg and Garg (2026), A Testable Theory of Atomic Features,
  arXiv 2610.05794. Read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md). If a representation is exactly
  a K-sparse non-negative combination of M well-conditioned directions,
  that decomposition is the unique efficient dictionary, and a sparse
  dictionary of size m < M trained near-optimally on a regular
  distribution recovers every atom whose prevalence exceeds a constant
  times the tail mass beyond the m-th; so wider SAEs recover a growing
  prefix of the most prevalent atoms, and sufficiently wide ones recover
  parents and children together. On SAEs of width 512 to 131,072 over two
  embedding models, about 70% of 4K directions are matched in every
  larger SAE, 26–59% are shared across disjoint data splits against at
  most 15% for PCA, and parent recovery on a-prefixes falls and returns
  with width. Here against the record's reading that SAE features are a
  resolution with no unique set ([THEORY-1016](../theory.d/THEORY-1016.md)).
extends:
- LIT-tmp7ojyl
---
<!-- inactive-ok-file: THEORY-1016 THEORY-tmpks2o4 THEORY-tmpe96o0 — Proposed; the record's rival reading and the readings of this work -->

# LIT-tmpt10hg: A Testable Theory of Atomic Features

Peng, Kleinberg and Garg (2026). arXiv 2610.05794.

## Key takeaways

- Under a sparse linear representation postulate, the sparse decomposition
  is rigid: any other exact dictionary that is no larger and less than
  twice as sparse is the same one up to permutation (Theorem 1).
- Undersized sparse dictionaries recover the most prevalent atoms of
  their training distribution (Theorem 2), and, under hierarchical
  correlation, whole parent–child families (Theorem 3).
- On two embedding models, many SAE directions persist across widths and
  are shared across disjoint data, and parent features split and then
  return as width grows; the authors read feature splitting,
  polysemanticity and correlated clusters as "molecules" of atoms in an
  underbudgeted dictionary.

## Standing in the record

Filed at the owner's request on 2026-12-18. It is the record's first
reading that measures what SAEs of different widths share with a stated
matching criterion, which is what [THEORY-1016](../theory.d/THEORY-1016.md)'s `promote_when` asks for,
and it argues the opposite of that reading: there is a unique set, and
small dictionaries see a prefix of it, mixed. It bears on [QUESTION-274](../questions.d/QUESTION-274.md),
which asks whether circuits survive a change of dictionary. It builds on
the authors' COLT paper on the linear representation hypothesis,
[LIT-tmp7ojyl](LIT-tmp7ojyl.md), read in [NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md): it takes that paper's f = Az, not
its linear readout.
