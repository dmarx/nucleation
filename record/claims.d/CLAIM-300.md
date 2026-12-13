---
number: 300
status: Active
formerly:
- CLAIM-tmpp7a8x
title: 'Sufficiency voids history until it lapses'
statement: >-
  A state sufficient for a family of decisions under a model makes the rest
  of an inquiry's history worthless for those decisions, and it can stop
  being sufficient when a source is discredited, the model is revised or the
  decisions change
version: 3
history:
- version: 3
  date: '2026-11-25'
  note: metadata
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in either construction: a sufficient statistic under a fixed model whose
  history improves the Bayes risk of a decision in the same family, or two samples
  with equal means whose remaining reading after dropping the first coincides.
tags:
- mathematical-statistics
- epistemology
date: '2026-10-15'
line:
- formal-apparatus
- records-of-inquiry
answers:
- QUESTION-288
grounds:
- CASE-082
- CASE-087
complements:
- CLAIM-152
summary: >-
  A10's answer to the owner's U10, with A8's fourth case and A10's normal constructions
  ([CASE-082](../cases.d/CASE-082.md), [CASE-087](../cases.d/CASE-087.md)). Under a fixed, correctly specified model a sufficient
  posterior makes the history redundant for those decisions. The same sample mean
  that sufficed cannot say which reading remains when one instrument is discredited,
  or test a mixture. Sufficiency was always relative to the model and the family.
  [CLAIM-152](CLAIM-152.md) says the same of individuation by target; this says it of a retained
  state over time.
works:
- conditions-of-correction
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: THEORY-tmpmbuf0 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# CLAIM-300: Sufficiency voids history until it lapses

## The claim

**Redundancy.** A10: "If a current epistemic state is genuinely
sufficient for the entire family of future decisions under consideration,
then preserving its history cannot improve ideal decision performance.
That's not an empirical conjecture. It follows from what sufficiency
means." [CASE-082](../cases.d/CASE-082.md): under a correctly specified model with observations
conditionally independent given Θ, p(Θ | E₁:t) is all a Bayesian updater
needs.

**Relativity.** [CASE-087](../cases.d/CASE-087.md), from A10 §2. Two readings of μ, X₁, X₂ ~ N(μ, σ²)
independent with σ known. History A has (0, 10), history B (4, 6). Both
have mean 5, and since σ is known both likelihoods for μ are proportional
to exp(−(μ − 5)²/σ²). The mean is sufficient and the histories are
indistinguishable for inference about μ. Now instrument 1 is found
miscalibrated and X₁ must be dropped. History A leaves 10 and history B
leaves 6, and the mean cannot say which. Introduce a two-component
mixture and the mean cannot test it either, since the histories differ
in spread. A18: "The earlier statistic has not somehow become
mathematically incorrect. Its sufficiency was conditional on a
specification that has changed."

## Why it is Active

Both halves follow from the definition of sufficiency and the stated
constructions, which were checked for this entry. They hold whatever any
line concludes ([ADR-040](../decisions.d/ADR-040.md)).

## What it bears on

- [CLAIM-152](CLAIM-152.md) makes sufficiency relative to its target. This adds the
  model and the decision family, and change over time.
- [CLAIM-294](CLAIM-294.md) is not a special case. A marginal is not sufficient even under
  the original model; here the state is sufficient and stops being so.
- A10 drew the consequence for history: "justificatory history is not
  extra information beyond a sufficient state." [CLAIM-295](CLAIM-295.md) takes it up.
- A10 §2 noted what [CASE-087](../cases.d/CASE-087.md) needs is "a source-indexed data record", not
  the researcher's argument. That is an objection to reading this as a
  case for keeping justifications.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)), read in [NOTE-tmpkk6ug](../notes.d/NOTE-tmpkk6ug.md)
([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)). A parallel. Harman's closed inquiry is this claim's
sufficiency in a mind: after the verdict "it is no longer necessary to
remember the reasons for the verdict, since the inquiry is now closed"
(p. 50). Karen's withdrawn test report (pp. 33-35) is the lapse, and Harman
accepts what the lapse costs: beliefs survive their discredited evidence,
repaired only by a positive belief about each conclusion's reasons. No edge.
The note is the assistant's (Claude, in this session).
