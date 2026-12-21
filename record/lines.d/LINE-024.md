---
number: 24
status: Active
title: 'Gamed evaluators'
slug: gamed-evaluators
version: 1
date: '2026-12-21'
summary: >-
  what happens when a bounded evaluator judges by cheap signals of what it values and something
  is selected against its verdicts — in the evaluator itself, in a learner trained on it, or in
  an agent acting on it from outside — and what restores the evaluator; the integrating argument
  of the threads on false insight, sycophancy, shortcut learning, search and influence, and the
  super-line over them, whose entries carry this line beside their own ([ADR-155](../decisions.d/ADR-155.md), as amended)
---

# LINE-024: Gamed evaluators

## What the line asks

What happens when an evaluator that cannot afford to check everything
judges by cheap signals of what it values, and something is selected
against its verdicts? And what restores the evaluator? The selection can
happen in the evaluator itself, in a learner trained on its verdicts, or
in an agent acting on it from outside.

The line asks this of five threads the record first filed apart: false
insight, the sycophancy of language models, shortcut learning, search and
the governing metrics it resembles, and influence. It is the super-line
over them: every entry about one of the threads carries this line beside
its own ([ADR-155](../decisions.d/ADR-155.md), as amended). So the line holds both the threads and the
argument that joins them.

## Where it stands

Three claims and three cases are held, the oldest being that optimization
games the probes that train it. Everything else, sixty-eight claims and
more, is offered, almost all of it interpretive, and none has had a status
review. The integrating claim proposes that the five threads share one
structure, an evaluator with a bound, a cheap signal, a process selected
against its verdicts and a gap that widens with the optimizer's capacity,
with the same three remedies for every case. Whether false insight belongs
to that structure is contested, and a review would have to decide that
first. Much of the literature the threads cite is held as reading leads
and not yet read. Thirteen offered entries are relied on widely enough to
be the first candidates for promotion, the integrating claim among them.
All six of the line's questions are Open.

## Read more

[EXEC-012](../summaries.d/EXEC-012.md) tells the line at length for a reader outside the record. Every
entry filed under it is listed on the line's map.
