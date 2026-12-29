---
number: 24
status: Open
formerly:
- QUESTION-tmpzj3tb
title: 'Can a pragmatic frame be induced from examples of communicative behaviour, and does the induced frame transfer across different wordings?'
short_label: "Frames from examples?"
version: 1
tags:
- philosophy-of-language
- representation-learning
date: '2026-10-08'
line: pragmatic-transport
refines:
- QUESTION-001
summary: >-
  Opened at A44 §3C from Min et al.: a prompt can establish a convention
  without stating accurate propositions, which "resembles what we've
  been calling a delivery frame". Kept as "convention induction" in
  outlines v3 and v4; absent from the manuscript.
---
<!-- pattern-ok-file: retired-citations THEORY-2039 — Proposed; cited in this filing of 2026-11-19 -->
<!-- pattern-ok-file: retired-citations CLAIM-029 — Proposed; open, and cited as open: the claim, argument or reading is under test, not settled -->
<!-- pattern-ok-file: retired-citations THEORY-264 — Proposed; filed today, cited as a reading that does not answer this question -->

# QUESTION-024: Can a pragmatic frame be induced from examples of communicative behaviour, and does the induced frame transfer across different wordings?

## Why it is a question

A44 §3C: "A prompt can establish a communicative convention without
necessarily conveying accurate propositional examples of the task. That
resembles what we've been calling a delivery frame." Then: "Can a pragmatic
frame be induced through examples of communicative behavior, and can that
induced frame be transferred across different linguistic realizations?" A48
§4.4–4.5 and A52 §8.4 kept it.

## What would count as an answer

A design in which demonstrations with a stance (casual, affectionate) but no
stated proposition shift the interpretation of a new utterance, and the shift
survives paraphrase. It would show a frame ([TERM-030](../terms.d/TERM-030.md)) being inferred ([TERM-011](../terms.d/TERM-011.md))
rather than told. It is the U17 claim ([CLAIM-029](../claims.d/CLAIM-029.md)) at its most testable.

## Note of 2026-10-11: material in the record that may bear on this

A synthesis review of 2026-10-11 found these entries bearing on this
question without being linked to it. Each is listed for what its title
says; none has yet been assessed as an answer, and none is linked by
`answers`.

- [THEORY-169](../theory.d/THEORY-169.md): In attention layers, conditioning on a context is exactly
  training a learner on it and predicting: linear…
- [ARG-008](../arguments.d/ARG-008.md): A language model's response to its context is functionally a
  parameterized frame, so context-conditioned…
- [CLAIM-118](../claims.d/CLAIM-118.md): Context and interpreter are separate sources of interpretive
  change: in-context conditioning changes the…
- [LIT-814](../literature.d/LIT-814.md): Rethinking the Role of Demonstrations: What Makes In-Context
  Learning Work?
- [CASE-005](../cases.d/CASE-005.md): The language-model experiments: frame commutator, trajectory-
  preserving selection, ICL against TTT

## Note of 2026-10-14: two readings that do not answer it

Neither [LIT-942](../literature.d/LIT-942.md) nor [LIT-946](../literature.d/LIT-946.md) answers this question. Both compare a task
given as demonstrations with the same task given as an instruction, and
find mostly different mechanisms ([THEORY-264](../theory.d/THEORY-264.md)). Neither varies the
wording of an induced frame, and neither involves a stance or a pragmatic
frame: the tasks are lexical mappings and classification. One detail bears
on transfer across wordings: in [LIT-942](../literature.d/LIT-942.md) Fig. 3E–F, instructions of
different wording give shared-head activations more alike to each other
than either is to demonstrations.

## Note of 2026-11-19: readings for the exchange "Topological protection explained"

Pan and colleagues ([THEORY-2039](../theory.d/THEORY-2039.md)), read, show a task recovered from demonstrations whose labels are random within the correct label set, at every model size. That bears on the question's first half as evidence: demonstrations establish a convention without accurate propositional examples. It is for lexical classification, not for a stance, and transfer across wordings is not tested, so it does not answer the question.

No status change.

## Note of 2026-11-26: von Oswald et al. (2023), read


An analogy, no edge. [LIT-3313](../literature.d/LIT-3313.md) ([NOTE-2426](../notes.d/NOTE-2426.md)) shows a trained network
inducing, from examples in its context, a map, the fast weights Φ, that it
then applies to new inputs. That is the formal shape of inducing a frame
from examples of behaviour. The paper's tasks are synthetic regression,
and transfer across wordings is not tested. No status change.
