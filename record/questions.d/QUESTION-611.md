---
number: 611
status: Open
formerly:
- QUESTION-tmp4emv9
title: 'Can a memory be held to keeping what it can infer, and what must it keep besides for its conclusions to stay revisable?'
version: 1
tags:
- learning-theory
- epistemology
date: '2026-12-09'
line:
- learning-and-inquiry
- records-of-inquiry
refines:
- QUESTION-112
summary: >-
  A2 §8, "Direction 3", and A4 §8 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09). Reading Hopkins, Kane, Lovett and
  Moshkovitz (COLT 2021), A proposes holding an agent's memory to lossless
  sample compression's criterion: keep a small set whose answers infer
  everything the whole history infers. The criterion is stated for a
  correct oracle and a realizable target, where nothing is ever revised;
  [CLAIM-294](../claims.d/CLAIM-294.md) holds that current conclusions are not a sufficient state for
  revision, and [THEORY-1780](../theory.d/THEORY-1780.md) reports agent memories failing exactly there.
  The question asks what the criterion must add. It is a case of
  [QUESTION-112](QUESTION-112.md). The question's framing is A's (ChatGPT, at A2 and A4 of the
  exchange "Paper Neighborhood Overview"); the revisability gap is the
  assistant's (Claude, in this session).
---
<!-- inactive-ok-file: THEORY-1780 — Proposed; cited as the reported failure the question turns on -->

# QUESTION-611: Can a memory be held to keeping what it can infer, and what must it keep besides for its conclusions to stay revisable?

## Why it is a question

The paper A2 reads keeps, in a stream, a subset W of what it has seen whose
query answers determine the same "inference region" as the whole set S, I(q(W)) = I(q(S)) with |W| ≤ k;
A2: "the compressed subset preserves not just the labels of the original
observations, but the entire region of the instance space that can be
reliably classified from them." A2 sets this
apart from neighbouring kinds of compression: "This is closely related to
sufficient statistics and geometric coresets. However, instead of preserving
a probability model or approximately preserving an optimization objective,
the compression preserves deductive knowledge about labels."

A2 §8, "Direction 3", carries the criterion to agents. An agent "maintains a
compressed collection of observations sufficient to preserve the
conclusions it has already established", and its table maps "Inference
region" to "Reliably established knowledge" and "Lossless compression" to
"Knowledge-preserving memory". "Most current agent-memory techniques rely on
heuristic summarization or retrieval. A formal notion of memory compression
that preserves inferential capability would be an interesting alternative."
A marks it: "This is an analogy and proposed research direction, not an
established application of the paper's theorems to large language models."

A4 §8 sets the criterion beside Bhattacharjee and Mahajan's *Learning What
to Remember* (ALT 2022): "Preserve deductive information" against "Preserve
useful facts", "Fixed target classifier" against "Arbitrary stream of
information", "Structural redundancy" against "Anticipated future
usefulness". "Combining these approaches could lead to a mathematical model
of agent memory in which the learner must balance deductive redundancy
against the future value of retained information."

## The gap

The paper's criterion holds what is inferred now fixed. A2 §9 lists its
assumptions: "Realizability: The true classifier is assumed to belong to
the hypothesis class" and "Correct oracle answers: Arbitrarily noisy
feedback is not covered." Under them no conclusion is ever withdrawn, so a
memory that keeps the inference region loses nothing. An agent's or a
record's conclusions are withdrawn: a source is discredited, an answer was
wrong, a premise changes. [CLAIM-294](../claims.d/CLAIM-294.md) holds that "Two inquiry histories can
agree on every current conclusion and still call for different revisions of
it, so a current marginal belief is not a sufficient state for updating on
evidence about what it depended on". A memory compressed to keep only its
inference region is such a current state. [THEORY-1780](../theory.d/THEORY-1780.md) reports the failure
in practice: agent memories that store a dependency rule and a later change
to its premise still answer with the pre-change value, 3% on propagating the
change.

So the criterion as stated is the wrong target for a memory whose
conclusions can be revised, and A does not say what replaces it. That is
the question.

## What would count as an answer

- A criterion for retained memory that preserves, beside the inference
  region, the dependence of each inferred conclusion on what it was inferred
  from, enough that withdrawing one stored item withdraws exactly the
  conclusions that needed it; and a bound, or an impossibility, on how small
  such a memory can be for a class where lossless compression is finite
  (the paper's rectangles, decision trees or planar halfspaces).
- Or a showing that some revision family keeps the plain criterion
  sufficient: for instance, revisions that only add observations.

## Where it sits

It is a case of [QUESTION-112](QUESTION-112.md), which asks how to judge the sufficiency of a
retained state when the family of decisions changes. Lossless compression
is sufficiency for a fixed, exhaustive family (every label query over the
instance space) under a deductive rule. Revision changes the family, since
a retracted answer asks the memory a question it was not compressed for.
[CLAIM-300](../claims.d/CLAIM-300.md) states the general form: a sufficient state voids history
"until it lapses", and "it can stop being sufficient when a source is
discredited, the model is revised or the decisions change". A4's
regret-based contrast is the other regime of [QUESTION-112](QUESTION-112.md): value under an
unknown future stream rather than sufficiency for a known family, as
[CLAIM-1575](../claims.d/CLAIM-1575.md) measures a capability by coverage under the questions an
inquiry will reach.
