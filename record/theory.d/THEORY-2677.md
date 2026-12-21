---
number: 2677
status: Proposed
formerly:
- THEORY-tmpvprs2
promote_when: >-
  A compiler textbook or a second course's notes confirm that liveness
  analysis keeps live a variable whose value only feeds itself, and that
  neededness analysis, seeded from instructions with effects and
  propagated only through uses whose result is needed, finds that
  variable's assignment dead.
title: 'Dead code is code that reaches no effect, not code that nothing uses'
statement: >-
  Pfenning and Platzer show that liveness, which keeps whatever a later
  instruction uses, cannot find code whose results feed only themselves,
  and that neededness, seeded from instructions that have an effect and
  propagated only through uses whose result is itself needed, can; so
  that dead code is code that reaches no effect, and an unused computation
  that may have an effect, such as a division that may fault, is still
  needed
version: 1
warrant: demonstrated
defeated_if: >-
  A program in the notes' instruction language on which neededness, by
  the rules of Lecture 5, marks as not needed an instruction whose removal
  changes the program's returned value or its effects; or one on which
  liveness finds dead the self-feeding assignment the notes say it keeps
  live.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4188
corroborates:
- CLAIM-1412
summary: >-
  Pfenning and Platzer's 15-411 notes ([NOTE-2567](../notes.d/NOTE-2567.md)), a supplement to
  Kildall ([THEORY-2678](THEORY-2678.md)): the difference between used and needed. It
  corroborates [CLAIM-1412](../claims.d/CLAIM-1412.md)'s contrast between counting and tracing from
  roots, and sharpens it ([ARG-331](../arguments.d/ARG-331.md)).
---
<!-- pattern-ok-file: retired-citations ARG-331, THEORY-2678 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->

<!-- pattern-ok-file: retired-citations CLAIM-1412 — Proposed; the claim this reading corroborates -->

# THEORY-2677: Dead code is code that reaches no effect, not code that nothing uses

## The account

Pfenning and Platzer ([LIT-4188](../literature.d/LIT-4188.md)). With z ← z + 1 in a loop, "z is live
in the loop (and before it) even though the value of z does not influence
the final value returned" (L5 §3). Neededness starts from variables that
are necessary because "an instruction they are involved in may have an
effect" (L5 §4), and in x ← y ⊕ z, "y and z are needed if x is needed in
the remaining computation". The self-feeding assignment "is dead code and
can be optimized away". An unused z ← p/x is kept, since it is "required
to raise an exception if x = 0" (L5 §3).

## Evidence

The rules and worked examples of Lectures 4 and 5. Read in [NOTE-2567](../notes.d/NOTE-2567.md).

## What it bears on

[CLAIM-1412](../claims.d/CLAIM-1412.md): a self-citing cluster kept by counting is kept by liveness
too; seeding from effects is what frees it ([ARG-331](../arguments.d/ARG-331.md)).

## Parallels

- [THEORY-380](THEORY-380.md): a parallel: liveness stated as Datalog-style rules saturated to their least model (L4 §3), with Datalog implementations of program analysis cited.
