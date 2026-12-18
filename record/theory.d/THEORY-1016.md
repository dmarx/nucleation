---
number: 1016
status: Proposed
formerly:
- THEORY-tmpz7jrx
promote_when: >-
  A measurement of what dictionaries of increasing width share: in a model
  with known features (a toy model with planted sparse features, or a
  network trained to implement a known computation), or across many
  widths, seeds and penalties in a real model, with a stated matching
  criterion. It is borne out if features at one width are, by that
  criterion, sums or refinements of features at another, with no width at
  which the set stops changing, or if planted features are recovered only
  at a width-dependent granularity. It is refuted if the dictionaries
  converge on one set as width grows, the same across seeds and penalties.
  More examples of features that look split, read from browsers, cannot
  settle it: that is the evidence it rests on now.
title: 'SAE feature count is not well-posed'
statement: >-
  The features a sparse autoencoder recovers from a language model are a
  resolution set by the dictionary's width and sparsity penalty, not a
  unique set of the model's units: as the dictionary widens, features split
  into families of finer features, and splits also merge, so that the number
  of features is not well-posed
version: 3
history:
- version: 1
  date: '2026-10-26'
  note: >-
    Filed Proposed from NOTE-1191, as the reading of feature splitting that
    THEORY-991 leaves out. The splitting is observed; that it shows no unique
    feature set is the authors' own conclusion ("finding the 'correct number of
    features' may not be well-posed"), reached from examples, and their
    alternative picture of an idealized feature set is a conjecture.
- version: 2
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-274, at the reading review of 2026-11-11 (by
    question, ADR-091). The question names it among its reasons to doubt
    invariance: features split and merge as the dictionary widens, so "the
    number of features is not well-posed". No other change.
- version: 3
  date: '2026-12-18'
  note: >-
    Dated note on Peng, Kleinberg and Garg (LIT-tmpt10hg), read, the first
    measurement of the kind the promote_when asks for; THEORY-tmpe96o0,
    the paper's rival account, added to rivals. The promote_when is
    unchanged and met by neither clause. The status is unchanged.
tags:
- representation-learning
date: '2026-10-26'
source:
- LIT-1545
- LIT-1533
extends:
- THEORY-991
summary: >-
  Bricken et al. (2023), [LIT-1545](../literature.d/LIT-1545.md), read in [NOTE-1191](../notes.d/NOTE-1191.md), Feature
  Splitting and Discussion; and Templeton et al. (2024), [LIT-1533](../literature.d/LIT-1533.md), read
  in [NOTE-1178](../notes.d/NOTE-1178.md), for the same splitting at 1M, 4M and 34M features in a
  large model. In a one-layer model one base64 feature becomes three, then
  more; in Claude 3 Sonnet a San Francisco feature becomes two, then
  eleven. The authors offer two pictures, an idealized set seen at varying
  resolution and feature manifolds with no finite description; both deny
  that one width is the right one.
bears_on:
- QUESTION-274
rivals:
- THEORY-tmpe96o0
---
<!-- inactive-ok-file: THEORY-tmpe96o0 THEORY-tmpks2o4 — Proposed; readings of Peng, Kleinberg and Garg cited in the note of 2026-12-18 -->
# THEORY-1016: SAE feature count is not well-posed

## Source

- Bricken et al. (2023), [LIT-1545](../literature.d/LIT-1545.md), read in full in [NOTE-1191](../notes.d/NOTE-1191.md):
  Feature Splitting (the mathematics and physics example, the two "bugs"),
  Universality, and the Discussion's "Theories of Superposition".
- Templeton et al. (2024), [LIT-1533](../literature.d/LIT-1533.md), read in full in [NOTE-1178](../notes.d/NOTE-1178.md):
  Exploring Feature Neighborhoods and Feature Completeness.

## What is asserted

That a sparse autoencoder's features are not the model's units read off
once, but a decomposition at a granularity the analyst sets by width and
penalty. In Bricken et al.'s words: "the features we find at one level may
both split and merge to form refined features at the next", "determining
the 'correct number of features' for dictionary learning is less important
than it might initially seem", and in some theories "finding the 'correct
number of features' may not be well-posed".

## What the record holds toward it

- **Observed splitting.** In the one-layer model, base64 is one feature at
  512, three at 4,096 (letters, digits, base64 encoding ASCII) and more at
  16,384; the three cover the one. In Claude 3 Sonnet a San Francisco
  feature at 1M is two at 4M and eleven at 34M, and some 4M and 34M
  features (earthquakes) have no 1M analogue.
- **Splits that merge.** The mathematics and physics example is "more
  complex than a tree".
- **Coverage tracks width.** In Claude 3 Sonnet a concept gets its own
  feature when its frequency passes about one over the number of live
  features ([THEORY-992](THEORY-992.md)), so which concepts are units depends on
  dictionary size.

## What it would take

See promote_when. The record holds examples read from feature browsers and
neighbourhood plots, with a cosine or activation-similarity threshold
chosen to make a graph legible. No measurement says what fraction of
features split, merge or persist across widths.

## Connections

- **[THEORY-017](THEORY-017.md).** Its thesis, that parts and features are fixed by an
  extrinsic choice, here in a measured case of a learned network: the
  dictionary's width and penalty are the choice.
- **[THEORY-018](THEORY-018.md).** The softmax leaves the final layer free up to an
  invertible map; this account adds that even with the basis fixed by
  sparsity, the number of units is not.
- **[CLAIM-454](../claims.d/CLAIM-454.md).** If the features are a resolution, then whether a
  perspective or regime "coincides with one feature" depends on width as
  well as on the model.
- **[QUESTION-275](../questions.d/QUESTION-275.md).** A feature model fitted across checkpoints
  inherits this: a feature that appears to split during training may be
  the dictionary's resolution moving, not the network's.

## Note of 2026-12-18: Peng, Kleinberg and Garg, read

[LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md), is the measurement this reading's
`promote_when` asks for, made on two text embedding models rather than a
language model's residual stream: TopK SAEs at nine widths from 512 to
131,072, a second seed at three widths, and matching by decoder cosine and
by activation correlation at stated thresholds ([THEORY-tmpbzopm](THEORY-tmpbzopm.md)).

- **Neither clause is met.** The refutation clause asks that dictionaries
  "converge on one set as width grows, the same across seeds and
  penalties". They do not: from 4K, about 70% of directions are matched in
  every wider SAE, from 32K under half, and only 54.5% of 32K directions
  match across seeds. The bearing-out clause asks that features at one
  width be "sums or refinements of features at another". The paper's
  molecules are exactly that, sums of the 131K SAE's directions, but they
  are offered as evidence of a fixed set seen through a budget.
- **What the two readings dispute.** Both accept the splitting and the
  merging. They differ on whether a finite set exists that wider
  dictionaries converge to. The paper derives one from an exact sparse
  postulate ([THEORY-tmpks2o4](THEORY-tmpks2o4.md)) and holds that real representations satisfy
  it ([THEORY-tmpe96o0](THEORY-tmpe96o0.md), filed as this reading's rival). No width either
  paper reaches shows the set closing, so the data so far do not decide.
- **A qualification from the paper's own control.** The split parent's
  return at large width disappears when sparsity is fixed, so the
  splitting observed there is attributed to over-tight sparsity rather
  than to width. This bears on the clause "a resolution set by the
  dictionary's width and sparsity penalty": the penalty may do more of
  the work than the width.
- **The `promote_when` does not separate the two.** A set that grows by
  addition and keeps what it has would show "no width at which the set
  stops changing", and so meet the bearing-out clause in letter while
  agreeing with the rival. A sharper test asks whether persistence from a
  fixed source rises toward one as the wider dictionaries grow, at fixed
  sparsity and above the cross-seed rate. That is the rival's
  `promote_when`. This reading's is left as written, for the owner.
