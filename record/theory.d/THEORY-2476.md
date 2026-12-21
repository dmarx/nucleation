---
number: 2476
status: Proposed
formerly:
- THEORY-tmpwzios
promote_when: >-
  A reading of §§7 and 9 with Tables 3–11 independent of NOTE-2449
  confirms that the authors report outcome-only memory miscalibrated in
  both directions, the graph better than outcome memory but not generally
  better than skill memory, and the explicit rule with the true cause
  cutting regret about sixfold relative to the graph alone. Whether the
  account holds beyond the benchmark is not asserted.
title: 'A record of why each failure happened, applied by an explicit rule, calibrates long-horizon trust in agents better than outcome history'
statement: >-
  Jayshree, Sharma, Agrawal and Jiang report that a supervisor which
  remembers only whether a subagent failed miscalibrates its trust,
  over-penalizing transient failures and under-reacting to persistent
  weakness; that recording each failure's cause at claim level improves
  calibration over outcome memory but is used unevenly by the model, which
  does not map a cause onto the right magnitude; and that an explicit
  update rule driven by the cause does most of the work, the cause giving
  magnitude where a skill label gives scope, with the gain in oversight
  decisions rather than task accuracy
version: 1
tags:
- causality
- design-rationale
date: '2026-12-05'
source:
- LIT-3533
bears_on:
- QUESTION-458
summary: >-
  Jayshree et al. (2026), read in full ([NOTE-2449](../notes.d/NOTE-2449.md)). The account is the
  authors'; the wording is the assistant's (Claude, in this session). On
  [QUESTION-458](../questions.d/QUESTION-458.md) it is evidence from agent supervision on the second
  half, by the owner's ruling of 2026-12-05 ("treat it as evidence, add
  the bears_on"); it was first filed as a parallel with no edge.
---

# THEORY-2476: A record of why each failure happened, applied by an explicit rule, calibrates long-horizon trust in agents better than outcome history

Jayshree, Sharma, Agrawal and Jiang (2026), [LIT-3533](../literature.d/LIT-3533.md).

## The evidence

Each base task is failed four ways with the same wrong answer, so the
outcome is held fixed and only the cause varies. The correct trust update
differs by cause. Supervisor memories are compared that record the outcome,
the outcome by skill, the raw transcript, a claim-level graph with the cause,
and the graph with an explicit rule. This could have come out the other
way: the graph could have matched outcome memory, or the model could have
sized updates correctly from the cause. It did neither. The rule with the
true cause gave regret 0.005 against 0.029 for the graph alone. With an
inferred cause, the rule's regret was 0.030, and it was worst on missing
context, the cause the model misreads.

## What it does not show

That a cause record helps on its own. The graph alone is mixed across
models, and skill memory beats it on routing errors. The sixfold gain needs
the oracle cause, and is an upper bound. Recorded lineage made no
difference in these short episodes. Nor does the paper show anything about
schema change or a record's own governance; that reading is an analogy.

## Parallels

- [CLAIM-277](../claims.d/CLAIM-277.md): a contrast from agent supervision: a supervisor whose trust is outcome-only memory is miscalibrated when one failure can have different causes, over-penalizing transient failures and under-reacting to persistent weakness; it bears neither on the claim's point that durable authority need not be primitive nor on the entrenchment loop.
