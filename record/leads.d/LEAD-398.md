---
number: 398
status: Open
formerly:
- LEAD-tmp0k1j3
title: 'Set the structural identifiability results of network reconstruction against the record''s results on locating maintenance'
short_label: "Compare identifiability"
version: 1
stage: idea
delegation: human
urgency: medium
method:
- reading
- formal
tags:
- mathematics
- complex-systems
date: '2026-12-05'
line:
- formal-apparatus
- distributed-agency
advances:
- CLAIM-522
- CLAIM-414
- QUESTION-086
summary: >-
  From A5 §6 and A7 §16 of the exchange "Nucleation's account of an
  organism, and the literature around it" (ChatGPT, pasted 2026-12-05). A
  cautions against claiming novelty for the idea that organisms make their
  own constraints, and points instead to "formalize which organizational
  properties can be identified through observation, which require
  intervention, and which presuppose a criterion of individuation" as
  where prior art should be sought; it names Gonçalves and Warnick (2008),
  whose result is that even a perfectly identified transfer function does
  not in general fix a network's internal structure. The plan is to read
  that literature against the record's results. The wording of the plan is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---

# LEAD-398: Set the structural identifiability results of network reconstruction against the record's results on locating maintenance

## What it would do

Read Gonçalves and Warnick (2008), registered Deferred from this exchange
([LIT-3574](../literature.d/LIT-3574.md)),
and the work on dynamical structure functions that follows it. Set it
against three entries:

- [CLAIM-522](../claims.d/CLAIM-522.md), that state recovery cannot locate maintenance;
- [CLAIM-414](../claims.d/CLAIM-414.md), that matched ordinary trajectories can hide differences in
  efficacy and in the maintenance of enabling constraints, which a
  specified intervention exposes;
- [QUESTION-086](../questions.d/QUESTION-086.md), whether two systems with matching behaviour can be
  told apart by whether their own processes produce their constraints, and
  by what intervention.

For each, say whether the record's result is an instance of a known
non-identifiability result, and whether the conditions under which the
literature restores identifiability give the intervention design that
[QUESTION-086](../questions.d/QUESTION-086.md) asks for.

## What the reading is expected to show

From the assistant's knowledge, unread ([ADR-137](../decisions.d/ADR-137.md) fills A's unstated link):
Gonçalves and Warnick show that the dynamical structure function, the
signal-level structure among the measured variables, is fixed by the
transfer function only under extra knowledge, such as each measured
variable having an input that acts on it alone. If that is right, the
literature's answer to [QUESTION-086](../questions.d/QUESTION-086.md) is an intervention on each candidate
producer separately, which is what [CLAIM-414](../claims.d/CLAIM-414.md)'s constructions do by hand.
The record's results concern which process maintains a constraint, a
question about provenance, not about the wiring of a linear network. The
reading would say how far the linear result carries.

## What is not yet settled

Which later papers to read with it; A names none. Whether the record's
constructions, which are nonlinear, need the nonlinear identifiability
literature instead.
