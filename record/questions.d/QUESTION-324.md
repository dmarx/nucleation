---
number: 324
status: Answered
formerly:
- QUESTION-tmp3ugy5
title: 'Are the conditions an effective description is asked to meet (predictive sufficiency, dynamical independence, memory closure, approximation fidelity, tractability) of one logical kind, or are some of them parameters of the regime under which the others are assessed rather than conditions in their own right?'
short_label: "Model virtues: one kind?"
version: 2
history:
- version: 2
  date: '2026-11-11'
  note: >-
    Stale text corrected, from the ninth synthesis review of
    2026-11-11: the answer cited THEORY-752 for memory closure's
    being relative to a chosen projection, beyond what CLAIM-401's
    version 4 narrowed that citation to. It now cites CLAIM-397
    and QUESTION-222 for it, and says THEORY-752's result is
    specific to the conditional-expectation projection. No other
    change.
tags:
- complex-systems
- philosophy-of-science
date: '2026-10-29'
line: formal-apparatus
refines:
- QUESTION-252
summary: >-
  The last clause of [QUESTION-252](QUESTION-252.md), split off by the thirteenth status
  review under [ADR-049](../decisions.d/ADR-049.md) because [CLAIM-401](../claims.d/CLAIM-401.md) (Active) settles it: they are not
  of one kind. Predictive sufficiency and approximation fidelity are
  adequacy relative to a declared target, metric and horizon; tractability
  restricts the operations under which adequacy is assessed; dynamical
  independence and memory closure are relations of the representation to
  the system, memory relative to a chosen projection. Which conditions can
  fail while the others hold, and which configurations are impossible in
  which model classes, stays [QUESTION-252](QUESTION-252.md)'s.
---

# QUESTION-324: Are the conditions an effective description is asked to meet (predictive sufficiency, dynamical independence, memory closure, approximation fidelity, tractability) of one logical kind, or are some of them parameters of the regime under which the others are assessed rather than conditions in their own right?

## Why it was a question

[QUESTION-252](QUESTION-252.md) asked it together with the leave-one-out design: which of the
five conditions can fail while all the others hold, and which such
configurations are impossible in which model classes. Working through that
design, A4 and A5 of the exchange of 2026-10-20 found that the five were
not coordinates of one kind. This part has an answer the record holds; the
leave-one-out part does not, so they are filed apart ([ADR-049](../decisions.d/ADR-049.md)).

## The answer

Not of one kind ([CLAIM-401](../claims.d/CLAIM-401.md)):

- **Adequacy for a target.** Predictive sufficiency and approximation
  fidelity hold only relative to a declared target, metric and horizon
  ([CLAIM-152](../claims.d/CLAIM-152.md), [CLAIM-348](../claims.d/CLAIM-348.md)).
- **A restriction on operations.** Tractability restricts the operations
  under which adequacy is assessed, and the same representation passes or
  fails with the budget ([CLAIM-304](../claims.d/CLAIM-304.md)).
- **Relations of the representation to the system.** Dynamical
  independence and memory closure, the latter relative to a chosen
  projection ([CLAIM-397](../claims.d/CLAIM-397.md), [QUESTION-222](QUESTION-222.md)). [THEORY-752](../theory.d/THEORY-752.md)'s result
  holds only for the conditional-expectation projection, so it shows that
  split is specific to that projection, not how others split.

So a matrix over the five as independent binary axes conflates kinds. The
answer does not say the five reduce to three, and it leaves the
leave-one-out cells, once the regime ([TERM-065](../terms.d/TERM-065.md)) is fixed, to [QUESTION-252](QUESTION-252.md).
