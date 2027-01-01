---
number: 992
status: Active
formerly:
- THEORY-tmplbzq5
title: 'Feature existence tracks concept frequency'
short_label: "Common concepts in SAEs"
statement: >-
  In sparse autoencoders of about 1M, 4M and 34M features on Claude 3
  Sonnet's middle-layer residual stream, whether a concept among chemical
  elements, cities, animals and foods had a dedicated feature depended on
  how often it occurs in the training data: the frequency at which a concept
  became more than 50% likely to have one was slightly below one over the
  number of live features, and the three dictionaries' curves roughly
  coincided when frequency was rescaled by that number
version: 3
history:
- version: 1
  date: '2026-10-26'
  note: >-
    Filed Active from NOTE-1178, the reading of Templeton et al. (2024) in full.
    One study; the title claims what its completeness analysis measured on four
    categories and three dictionaries, and nothing in the record contradicts it.
    The extrapolation to "a billion alive features" for a once-in-a-billion
    concept, and the Zipf speculation, are the authors' and are not claimed.
- version: 2
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-274, at the reading review of 2026-11-11 (by
    question, ADR-091). The question names it among its reasons to doubt
    invariance: whether a concept gets a dedicated feature "depends on its
    training frequency relative to the dictionary's size". No other
    change.
- version: 3
  date: '2026-12-18'
  note: >-
    Dated note on Peng, Kleinberg and Garg (LIT-4348), read: a
    parallel from another model family, and a theorem of the same form. No
    other change.
tags:
- representation-learning
date: '2026-10-26'
source:
- LIT-1533
summary: >-
  Templeton et al. (2024), [LIT-1533](../literature.d/LIT-1533.md), read in [NOTE-1178](../notes.d/NOTE-1178.md): Feature
  Completeness. 100–200 single-word concepts per category, presence of a
  feature judged from Sonnet's explanations of the top five features on a
  prompt naming the concept, by a human rater. The 34M dictionary (about 12
  million live features) had features for about 60% of London boroughs,
  although the model names them all. It does not separate frequency in the
  model's training data from frequency in the autoencoder's, which the
  authors say are similar mixtures.
bears_on:
- QUESTION-274
---
<!-- pattern-ok-file: retired-citations THEORY-2692 — Proposed; readings of Peng, Kleinberg and Garg cited in the note of 2026-12-18 -->
<!-- pattern-ok-file: retired-citations THEORY-1016 — Proposed; the accounts and claim this one bears on, cited as open -->
# THEORY-992: Feature existence tracks concept frequency

## Source

Templeton, Conerly, Marcus, Lindsey et al. (2024), *Scaling
monosemanticity*, [LIT-1533](../literature.d/LIT-1533.md), read in full in [NOTE-1178](../notes.d/NOTE-1178.md): Our SAE
experiments (dead-feature fractions) and Feature Completeness.

## What was actually shown

**The procedure.** For each concept, a prompt naming it is run and the
five features most active on its last token are explained by Sonnet; a
human judges whether an explanation specifically names the concept. The
concept's frequency is counted in a proxy of the training data by
searching for the name between spaces, with false positives the authors
note (the element "lead").

**The dictionaries.** About 1M, 4M and 34M features, with about 2%, 35%
and 65% dead, so roughly 1.0M, 2.7M and 11.7M live (computed here from the
stated fractions; the paper says "about 12M" for the largest).

**The result.** For each dictionary and category, the share of concepts
with a feature rises with frequency, and the point where it passes one
half is "consistently slightly lower than the inverse of the number of
alive features". Rescaling frequency by the live-feature count makes the
curves roughly coincide, a sigmoid in log frequency, with a similar
threshold across categories. Separately, the 34M dictionary had features
for about 60% of London boroughs.

**What could have come out otherwise.** Coverage could have depended on
the category (places before foods), or on salience rather than frequency,
or grown with size along curves that do not coincide.

## What this does not say

- **Not that a concept without a feature is absent from the model.** The
  authors say the model "can use multiple related features
  compositionally to reference a specific concept", and the model names
  every London borough.
- **Not which frequency matters.** The autoencoder's training data
  resembles the model's pre-training data, so the two frequencies are not
  separated.
- **Not the extrapolation.** That a once-in-a-billion concept needs about
  a billion live features is the authors' projection.
- **Not a measured detection error.** Presence is judged from Sonnet's
  explanations of the top five features by one human rule; a feature
  outside the top five, or mislabelled, would be missed.

## Connections

- **[THEORY-1016](THEORY-1016.md).** Which concepts are units depends on dictionary
  size: the measured part of the claim that the feature set is a
  resolution.
- **[THEORY-017](THEORY-017.md).** A decomposition whose parts appear as the dictionary
  grows is one fixed by the analyst's budget, not by the model alone.
- **[CLAIM-454](../claims.d/CLAIM-454.md).** A concept the model uses with no feature of its own
  is held by a combination of features, the claim's case of something
  carried by an arrangement and not by a single recovered unit.

## Note of 2026-12-18: Peng, Kleinberg and Garg, read

A parallel, not evidence for this reading's measurement. In [LIT-4348](../literature.d/LIT-4348.md)
([NOTE-2596](../notes.d/NOTE-2596.md)), on SAEs over two text embedding models, "more prevalent
features are more likely to be persistent", and more likely to be shared
across data. Their Theorem 2 ([THEORY-2692](THEORY-2692.md)) gives a threshold of this
reading's kind for an exact sparse code: an atom is recovered once its
prevalence exceeds a constant times the prevalence mass of the atoms
beyond the m-th. For prevalences falling as a power law of exponent α,
that mass scales as m^(1−α). Templeton et al.'s rescaling by one over the
number of live features is that form at α = 2. The theorem's bound is not
tight and its constant is unspecified, so the agreement tests nothing.
