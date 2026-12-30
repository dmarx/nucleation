---
number: 3
status: Active
formerly:
- DISTINCTION-tmpnbw70
title: 'The Goodhart effect corrupts the measure; the Campbell effect corrupts the measured'
short_label: "Goodhart vs Campbell"
between:
- TERM-183
- TERM-190
bears_on:
- QUESTION-549
rests_on:
- CLAIM-1375
- CLAIM-1268
statement: >-
  The Goodhart effect (TERM-183) and the Campbell effect (TERM-190)
  are distinct consequences of governing by an indicator: in the first the
  indicator loses information about its target, in the second the measured
  process is reorganized around the indicator; the first is cured by a
  better indicator and the second is not, since a better indicator that is
  still used to govern still draws the process toward what it registers
criterion: >-
  Whether what fails is the indicator's relation to its target, or the
  target process itself
tells_apart: >-
  Two comparisons. Compare the indicator with an independent measure of the
  target, under use and before use: a falling correlation is the Goodhart
  effect. Compare the measured process under use of the indicator with the
  same process where the indicator is not used to decide, by time,
  jurisdiction or a holdout: a changed process is the Campbell effect. The
  effects come apart when an indicator stays accurate while the process
  changes, a ranking that correctly ranks pages all written for it, or when
  the indicator decouples while the process is untouched, link counts
  inflated by link sellers around pages nobody rewrote
defeated_if: >-
  A showing that every Campbell effect is a Goodhart effect relative to some
  deeper target, so that the measured process's reorganization is only the
  indicator's loss of information about what was really wanted; or cases in
  which no comparison can separate a change in the process from a change in
  the indicator's relation to it.
version: 2
history:
- version: 2
  date: '2026-12-02'
  note: metadata
tags:
- search-and-ranking
- society-and-governance
- epistemology
date: '2026-11-27'
line:
- organizational-normativity
- learned-structure
- gamed-evaluators
summary: >-
  The owner, 2026-11-27: "relate SEO to Goodhart's law and Campbell's law".
  The record held both names in passing, [CLAIM-1375](../claims.d/CLAIM-1375.md)'s table of four
  metric failures among them, and no distinction between them. SEO shows
  both, apart. The defeater's first clause is the strongest objection. The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1392 — Proposed, Open or new; the terms bound, the claims it rests on, the question, and the claims it ties to -->

# DISTINCTION-003: The Goodhart effect corrupts the measure; the Campbell effect corrupts the measured

## The sides

- **Goodhart** ([TERM-183](../terms.d/TERM-183.md)). The indicator stops meaning what it meant.
  Link counts once tracked how much other authors valued a page. Bought
  links make them track how much was spent.
- **Campbell** ([TERM-190](../terms.d/TERM-190.md)). The thing measured changes. The web is
  rewritten for the ranker: keyword-shaped headings, padded pages,
  recipe sites with ten paragraphs before the recipe. The ranking may rank
  this rewritten web accurately ([CLAIM-1392](../claims.d/CLAIM-1392.md)).

## Telling them apart

| | Goodhart | Campbell |
|---|---|---|
| What fails | the indicator's relation to the target | the target process |
| Detected by | indicator against an independent measure of quality | the process under the indicator against the process without it |
| Cured by a better indicator | yes | no: a better one still governs, and the process still bends toward it |
| In [CLAIM-1375](../claims.d/CLAIM-1375.md)'s table | proxy failure | the effect of jurisdictional failure: the indicator governs what it should only observe |
| In SEO | ranking signals inflated without quality | the web written for the ranker |

The Campbell effect is [CLAIM-1268](../claims.d/CLAIM-1268.md)'s monitoring that produces the conformity it
records. It is also why [CLAIM-1375](../claims.d/CLAIM-1375.md) says a perfectly functioning paperclip
counter is not the solution to paperclip maximization. Accuracy addresses the
Goodhart effect and leaves the Campbell effect where it was.

## What it does not say

That the effects occur apart in practice. In SEO they usually come together.
The distinction says which remedy reaches which.

## Note of 2026-12-17: verification governed by its duration, relayed from simple-substrate

[CASE-507](../cases.d/CASE-507.md)'s project bounds how long its verification may take. Both
effects are open to it. Goodhart: duration can stop tracking the cost
that matters, as when cancelled or retried runs are averaged in. Campbell:
verification can reorganize around the timer, checks dropped or skipped
to look faster. The project's own guard against the second is a rule
that no check be weakened, a promise. This distinction's `tells_apart`
would make it observable: compare duration with an independent measure
of what verification protects, such as how many known counterfeits it
still rejects, before and under the bound. Nothing has run that
comparison, so the case does not witness the distinction. Relayed from
simple-substrate's OBS-031. The note is the assistant's (Claude, in this
session).
