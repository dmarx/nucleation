---
number: 1410
status: Proposed
formerly:
- CLAIM-tmph131t
title: 'Performative stability is the Campbell effect with the Goodhart effect retrained away'
short_label: "Stability keeps Campbell"
statement: >-
  A ranking retrained on the web its last version induced removes, at a
  performatively stable point, its Goodhart effect, since a stable ranking is
  optimal for the web it faces, while it keeps the Campbell effect, since the
  web it faces is the one it induced; so convergence of the arms race is no
  evidence that the web is good, only that the ranking ranks accurately the
  web written for it, and the gap between that stable point and the ranking
  that would do best given publishers' response grows with how strongly they
  respond
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A performatively stable ranking that is not accurate on the distribution
  it induces, so that retraining does not remove the Goodhart effect; or one
  whose induced web is no different from the web the ranking found, so that
  no Campbell effect remains at stability.
tags:
- search-and-ranking
- learning-theory
- society-and-governance
date: '2026-11-27'
line:
- learned-structure
- organizational-normativity
- gamed-evaluators
works:
- organizational-origins-of-misalignment
answers:
- QUESTION-549
rests_on:
- CLAIM-1381
uses:
- TERM-183
- TERM-190
grounds:
- THEORY-839
- THEORY-861
summary: >-
  The owner, 2026-11-27: "relate SEO to performative prediction". It reads
  [DISTINCTION-003](../distinctions.d/DISTINCTION-003.md)'s two effects in the terms of Perdomo and colleagues'
  framework ([LIT-1336](../literature.d/LIT-1336.md)), as the record holds it in [THEORY-839](../theory.d/THEORY-839.md) and [THEORY-861](../theory.d/THEORY-861.md).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1381, CLAIM-1397 — Proposed, Open or new; the claim it rests on, the terms and distinction it uses, and the question -->

# CLAIM-1410: Performative stability is the Campbell effect with the Goodhart effect retrained away

## The claim

In performative prediction a deployed model θ changes the distribution D(θ)
it is scored on. Read search that way:

- **The Goodhart effect** ([TERM-183](../terms.d/TERM-183.md)) is the ranking's accuracy decaying
  under its own deployment. A ranking fitted to yesterday's web is scored on
  the web its deployment produced, and there its signals mean less.
- **The Campbell effect** ([TERM-190](../terms.d/TERM-190.md)) is D(θ) differing from the web
  nobody optimized: the web written for the ranker.

Repeated retraining fits each new ranking to the web the last one induced.
At a performatively stable point, which [THEORY-861](../theory.d/THEORY-861.md) says retraining reaches
when publishers' response is weak enough, the ranking is optimal for the web
it faces. Its Goodhart effect is retrained away. But that web is the one it
induced, so its Campbell effect is built in. Stability means the ranking
ranks accurately a web written for it.

## Why stability is not success

[THEORY-839](../theory.d/THEORY-839.md) says a stable point need not minimize the risk the model actually
incurs. It lies within 2L_zε/γ of the performative optimum, the model that
would do best given how the population responds. In the biased-coin example
the record holds, the stable point is µ/(1 − ε) and the optimum µ/(1 − 2ε).
They are equal only when the prediction has no effect. Both gaps grow with ε,
publishers' responsiveness. So the arms race has two outcomes, and neither
is good:
- **No convergence**, where ε is large ([CLAIM-1381](CLAIM-1381.md)).
- **Convergence on a web written for the ranker**, an accurate ranking of
  degraded content.

## What it does not say

That every stable point is a degraded web. If the ranking reads effects of
quality that cost as much to forge as to earn ([CLAIM-1397](CLAIM-1397.md)), the web it
induces is a web of quality, and stability is success.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A79 §4.3–4.4

This note qualifies the claim's first half, in the assistant's voice, on
A79 (ChatGPT, 2026-11-30 to 2026-12-01). A79 §4.4 says that performative
stability does not "generally establish perfect predictive accuracy, the
disappearance of every Goodhart effect, or degradation of the environment",
and presents this as a narrowing of the claim.

Read in [TERM-183](../terms.d/TERM-183.md)'s sense, it is an objection, [CLAIM-1655](CLAIM-1655.md). In a
construction the assistant ran, a Bayes-optimal ranking at its stable point
is right about at most 69% of pages, and its signal keeps 0.22 of the one
bit it carried before use. That meets this claim's own defeat condition, a
stable ranking "not accurate on the distribution it induces". What
retraining removes is the lag between a ranking and the web it faces. The
claim's body calls that lag "accuracy decaying under its own deployment".

A79 is right on the last point. The claim's application to search is an
interpretation and not a theorem, and the claim does not say otherwise.

The second half, the Campbell effect at stability and the gap to the
performative optimum, is untouched. Proposed change, which waits on the
owner: restate the first half as "removes the lag between the ranking and
the web it faces", and leave the removal of the Goodhart effect to signals
costly to forge ([CLAIM-1397](CLAIM-1397.md)). No status change.
