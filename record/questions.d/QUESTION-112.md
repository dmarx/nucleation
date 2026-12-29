---
number: 112
status: Open
formerly:
- QUESTION-tmpzf5on
title: How should the sufficiency of a retained state be judged when the family
  of future decisions can itself change in response to what the inquiry finds?
short_label: "Memory when aims change?"
version: 4
history:
- version: 2
  date: '2026-10-22'
  note: >-
    Note of 2026-10-22 added after the Ledger of Will was read
    (NOTE-1091): a partial answer for a revision family declared in
    advance. The question stays open.
- version: 3
  date: '2026-10-27'
  note: >-
    Status review of 2026-10-27 (ADR-049). A8's question, which A10
    answered, is QUESTION-288, Answered by CLAIM-300. This question
    keeps what A10 left: a decision family that changes with the inquiry.
- version: 4
  date: '2026-11-07'
  note: metadata
tags:
- epistemology
- mathematical-statistics
date: '2026-10-15'
line:
- records-of-inquiry
summary: >-
  The owner asked at U10 to "double click" on A8's closing question: when does justificatory
  history add value beyond a sufficient current state? A10 answered that, so posed,
  it never does ([CLAIM-300](../claims.d/CLAIM-300.md)). What is left is this question. Sufficiency is
  relative to a decision family, and inquiry changes its own family.
---

# QUESTION-112: How should the sufficiency of a retained state be judged when the family of future decisions can itself change in response to what the inquiry finds?

## Why it is a question

A8 ended: "under which decision families and resource constraints does
preserving justificatory history provide additional value beyond
preserving a sufficient current epistemic state?" A10 found the question
mis-posed. If a state is sufficient for a family, no history can improve
ideal risk on it. "So the interesting research problem is not whether
history provides information beyond a sufficient state. Properly
formulated, it cannot." What remains is "Under what conditions does a
state representation that is sufficient for one class of epistemic
decisions cease to be sufficient when the agent's questions, models,
sources, obligations, or computational resources change?"

The hard part is the family. A10 §4: "An observation can do more than
change the answer to an existing question. It can make an entirely new
question intelligible." Allow every conceivable question and lossless
retention is the trivial answer. Allow only today's and the record
discards what tomorrow's question needs. A10 proposed a robust objective
over an uncertainty set of future decision distributions, and named a
restricted class of transformations worth studying: invalidating a
source, revising a likelihood model, introducing an alternative, changing
a concept's scope, auditing an inference.

An answer fixes such a class, states the distribution over it, and says
what a retained state must keep. [CLAIM-295](../claims.d/CLAIM-295.md) is the record's candidate account
of why history would be worth keeping at all.

## Note of 2026-10-22: a partial answer from the Ledger of Will

The Ledger of Will ([LIT-1376](../literature.d/LIT-1376.md), read in full) answers this question for one
case: its revision closure (Proposition 4) holds for a revision family
declared in advance, filed as [THEORY-884](../theory.d/THEORY-884.md). It leaves the open-ended
case open, and says so: "An agent cannot infer that its future concerns
are exhausted by its current ontology. The response is explicit scope and
retained routes to reacquisition" (§10). Its fibre criterion (Proposition
2) is [CLAIM-350](../claims.d/CLAIM-350.md)'s result stated independently for histories, and its
"Information availability and computational accessibility are different
resources" (§5.2) is one of [CLAIM-295](../claims.d/CLAIM-295.md)'s three values.

## Note of 2026-10-27: A8's question split off

The status review of this date split this question under [ADR-049](../decisions.d/ADR-049.md). A8's
question, whether history adds value beyond a sufficient state, and
whether such a state can stop being sufficient, is [QUESTION-288](QUESTION-288.md),
Answered by [CLAIM-300](../claims.d/CLAIM-300.md). This question keeps what is still open: how to
judge sufficiency when the decision family changes with what the inquiry
finds. The title already said only that, so it is unchanged.

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A2 §2 and A4 §8

A2 reads Hopkins, Kane, Lovett and Moshkovitz (COLT 2021), whose lossless
sample compression is a worked case of this question's fixed-family end.
The retained set W must keep "the entire region of the instance space that
can be reliably classified from" the whole history S, for every label query
over the instance space, under a deductive rule: "instead of preserving a
probability model or approximately preserving an optimization objective,
the compression preserves deductive knowledge about labels" (A2 §2). It is
sufficiency for an exhaustive family, and it is finite (constant memory)
only because the paper assumes a realizable target and "Correct oracle
answers" (A2 §9), so the family never changes.

A4 §8 sets beside it Bhattacharjee and Mahajan's *Learning What to Remember*
(ALT 2022), which keeps "useful facts" from an "Arbitrary stream of
information" under "Regret minimization" and "Anticipated future
usefulness". That is this question's other end: no declared family, value
judged against a future the learner does not know. A4: "Combining these
approaches could lead to a mathematical model of agent memory in which the
learner must balance deductive redundancy against the future value of
retained information." A proposes the combination and does not build it.

What it leaves open is this question's own difficulty: neither end handles
a family that changes with what the inquiry finds. [QUESTION-611](QUESTION-611.md) asks
the narrower part, what an inference-preserving memory must keep besides
for its conclusions to stay revisable. The readings are A's (ChatGPT, at A2
and A4 of the exchange "Paper Neighborhood Overview"); the placing of them
at the two ends of this question is the assistant's (Claude, in this
session). No change to this entry is proposed.
