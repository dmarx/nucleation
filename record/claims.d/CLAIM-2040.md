---
number: 2040
status: Proposed
formerly:
- CLAIM-tmpfcpq9
status_note: >-
  Put forward from one record's experience over a short period
  ([CASE-508](../cases.d/CASE-508.md)). It argues for revising [DP-3](../../docs/design-principles.md#dp-3), which is the owner's to
  change; nothing here revises it.
title: 'The ladder of compilation runs both ways, and friction says which way'
short_label: "Norms climb and descend"
statement: >-
  A norm can sit too high on the ladder of prose, convention, mechanism and
  guarantee as well as too low; repeated correction of the same lapse is
  evidence that a norm should climb, and repeated workaround of a rule is
  evidence that it should come down or be refined; and because weakening a
  constraint is what an optimizing contributor has reason to want, a
  descent needs the owner's grounds where a climb may be proposed by anyone
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that a norm placed too high costs nothing a record should care
  about, so that descent is never warranted; or a record in which repeated
  workaround of rules is not, in the cases examined, followed by finding
  the rule mis-specified or misplaced more often than finding the
  contributors at fault.
tags:
- design-rationale
- software-engineering
- epistemology
date: '2026-12-17'
line:
- records-of-inquiry
- self-correction
bears_on:
- QUESTION-471
summary: >-
  [DP-3](../../docs/design-principles.md#dp-3) states the climb: norms that matter are walked up the ladder, and a
  repeated correction is the signal. The claim adds the other direction: a
  rule enforced as an invariant over something the grammar leaves optional
  should come down ([CASE-508](../cases.d/CASE-508.md)), and repeated workaround is its signal.
  What matters is judged by recurrence, consequence and reliance. Descent
  is the riskier direction ([CLAIM-1598](CLAIM-1598.md)), so it needs grounds from the
  owner. Relayed from simple-substrate's OBS-029. The wording is the
  assistant's (Claude, in this session).
---

# CLAIM-2040: The ladder of compilation runs both ways, and friction says which way

## The claim

[DP-3](../../docs/design-principles.md#dp-3) gives one direction and one signal. A principle that states only the
climb is as one-sided as one that states only the brake. A check that
blocks on a field the grammar leaves optional invites contributors to
fill it to pass, or to route around the check, and then the field
records compliance rather than what it was meant to record.

**Signals.** Repeated correction argues for climbing. Repeated workaround,
contributors meeting a rule's letter by means that defeat its purpose, or
avoiding it, argues for descending or refining the rule.

**Which norms.** Three tests of whether a norm matters: recurrence (the
lapse keeps happening), consequence (a silent or costly failure can
justify climbing on a first instance), and reliance (others build on it).

**Asymmetry.** [CLAIM-1598](CLAIM-1598.md) shows that, for an optimizer whose constraint
state its own actions change, a weaker constraint can be instrumentally
valuable. Proposing a descent is the move such a contributor would make
whether or not the rule is wrong. So a descent needs the owner's grounds,
and a record that requires grounds before a check stands down
([CASE-508](../cases.d/CASE-508.md)'s) has built the asymmetry in; anyone may propose a climb.

**The ladder applied to itself.** A field recording each rule's level
(prose, generated, advisory, blocking) would make "in force,
consequential, still prose" a query: a list of candidates to climb, and
"blocking, often worked around" a list to examine.

## Bearing

On [QUESTION-471](../questions.d/QUESTION-471.md): a rule's level is what decides whether an incorporation
can still be stopped or only reviewed after it lands, so where each rule
sits is part of the answer, and it moves in both directions. On [CLAIM-761](CLAIM-761.md):
its note of the reading of [DP-3](../../docs/design-principles.md#dp-3) found the ladder's order "asserted, not
derived"; this claim takes the order as given and argues about the
direction of travel.
