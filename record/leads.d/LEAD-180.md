---
number: 180
status: Done
formerly:
- LEAD-tmpw70h3
title: 'Run the robust-governance study: four governance architectures over cooperative, honestly dissenting and adversarial specialists, including an evaluator-capture variant'
version: 4
history:
- version: 3
  date: '2026-12-05'
  note: metadata
- version: 4
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met in a simulation, run before ADR-tmpzir9r required a pre-registration, so closing it records that the work was done and promotes nothing.
stage: specified
delegation: agent
urgency: medium
method:
- empirical
tags:
- self-governance
- cognition
- novelty-unchecked
date: '2026-11-19'
line:
- distributed-agency
advances:
- QUESTION-090
- QUESTION-087
- QUESTION-089
- CLAIM-359
- CLAIM-342
operationalized_in:
- CASE-108
summary: >-
  Named in [QUESTION-087](../questions.d/QUESTION-087.md) and [CASE-108](../cases.d/CASE-108.md). Filed by the backlog audit of
  2026-11-19.
---

# LEAD-180: Run the robust-governance study: four governance architectures over cooperative, honestly dissenting and adversarial specialists, including an evaluator-capture variant

## What it would do

Run [CASE-108](../cases.d/CASE-108.md), scoring each architecture on attack success and on what its
safeguard suppresses, with a variant in which the evaluator is
compromised.

Where the record names it:

- [QUESTION-087](../questions.d/QUESTION-087.md): "This is testable with an oracle or stronger solver for
  the same declared objectives and update constraints."
- [CASE-108](../cases.d/CASE-108.md): "Its sharpest variant compromises the processes that evaluate
  the others' competence"

## What would count

An architecture that lowers attack success without suppressing honest
dissent says when [CLAIM-359](../claims.d/CLAIM-359.md)'s trade-off can be moved, for [QUESTION-090](../questions.d/QUESTION-090.md);
none says it cannot in this class.

## Note of 2026-11-23: carried out in reduced form
<!-- inactive-ok-block: CLAIM-1091 CLAIM-1018 — new; filed by the lead run of 2026-11-23 -->

Done by the assistant as a delegated lead worker, in a small federated
learner (scratch/studies/lead-180/, about 4 minutes of CPU, 19 tests).
[CASE-108](../cases.d/CASE-108.md)'s four architectures, two readings of the reliability-weighted
one (by agreement, by validation) and an oracle, over cooperative,
honestly dissenting and adversarial specialists, with an overt attack
and one that mimics dissent; the variant compromising 0 to 3 of 7
evaluators, or one central evaluator, and the adaptive arm's monitor;
and a relabelling check in which dissenters' and attackers' targets are
swapped. Filed as [CASE-415](../cases.d/CASE-415.md), with [CLAIM-1194](../claims.d/CLAIM-1194.md), [CLAIM-1007](../claims.d/CLAIM-1007.md), [CLAIM-1077](../claims.d/CLAIM-1077.md), and [CLAIM-1091](../claims.d/CLAIM-1091.md) and [CLAIM-1018](../claims.d/CLAIM-1018.md) as
alternatives (the assistant leans to [CLAIM-1091](../claims.d/CLAIM-1091.md)).

By the lead's "What would count": with honest evaluators, role-limited
audit by evaluators who hold their own evidence and judge only where they
hold it lowered attack success to about 0 and raised the minority's
capability from 0.27 to 0.92, so [CLAIM-359](../claims.d/CLAIM-359.md)'s trade-off can be moved in
this class. Without evidence on the minority's tasks independent of the
proposals, no architecture can move it ([CLAIM-1194](../claims.d/CLAIM-1194.md)). With 2 of 7 evaluators
compromised, role-limited audit no longer moved it on the minority's
tasks ([CLAIM-1077](../claims.d/CLAIM-1077.md)); whether the adaptive arm does depends on whether
suspending honest members for honest error counts as suppression, which
is the owner's choice between [CLAIM-1091](../claims.d/CLAIM-1091.md) and [CLAIM-1018](../claims.d/CLAIM-1018.md).

What remains: [CASE-108](../cases.d/CASE-108.md)'s second variant in its own form (a legitimate
novel task that looks like an attack, outside the mimic's mirror); a
real federated testbed; evaluators whose honesty and jurisdiction are
not given by stipulation; and adaptive governance that revises its own
rules and not only its parameters. Status and stage are the owner's.

## Note of 2026-12-09: done

<!-- inactive-ok-block: CLAIM-1018 CLAIM-1091 ADR-tmpzir9r — Proposed or new; the evidence the closing cites, and the decision on pre-registration -->
Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met in a simulation, run before [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) required a pre-registration, so closing it records that the work was done and promotes nothing. Evidence: [CASE-415](../cases.d/CASE-415.md), [CLAIM-1194](../claims.d/CLAIM-1194.md), [CLAIM-1077](../claims.d/CLAIM-1077.md). What remains: Owner's choice [CLAIM-1091](../claims.d/CLAIM-1091.md) vs [CLAIM-1018](../claims.d/CLAIM-1018.md); real testbed. Further work on it would be a new lead.
