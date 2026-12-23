---
number: 2052
status: Proposed
formerly:
- CLAIM-tmp0s0qo
title: "A cooperation's requirements are formalized incrementally, so what its schema must distinguish grows with use"
statement: >-
  What a cooperation requires of a memory or record is in large part tacit
  when the cooperation begins, and is made stateable in use, a step at a
  time, as the work exposes what had been relied on without being said. So
  the distinctions a schema must hold are those formalized so far, and their
  number grows with use, even where the requirements themselves do not
  change; and since migrating from one formalization to another can cost
  more than formalizing from an informal state, a schema fixed before that
  formalization has happened is a premature commitment, not a neutral
  starting point
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing, for the cooperations the memory argument is about, that the
  distinctions a user's work turns on can be elicited before use at a cost
  no greater than formalizing them incrementally, so that a schema fixed in
  advance carries no premature structure; or a study of such a system in
  which the formalized structure stops growing early and later use adds no
  distinction the work turns on. Not defeated by a showing that the
  requirements themselves are fixed: the claim is about how much of them is
  stated, not about whether they change.
tags:
- design-rationale
- epistemology
date: '2026-12-23'
line:
- learning-and-inquiry
- record-as-apparatus
grounds:
- LIT-756
- CASE-300
complements:
- CLAIM-1820
- CLAIM-181
summary: >-
  Shipman and Marshall's incremental formalization ([LIT-756](../literature.d/LIT-756.md), read as
  [NOTE-1446](../notes.d/NOTE-1446.md)), carried to the premise [ARG-278](../arguments.d/ARG-278.md) step 2 lacks. That premise says
  requirements change through cooperation; this claim needs only that they
  become stated through it, which the reading holds. It gives argued support
  to [CLAIM-1820](CLAIM-1820.md)'s first and fifth senses and none to the third and fourth,
  and lets the observation-class criterion be applied to a fixed acceptable
  set of which a growing part is formalized. The record's own grammar is a
  studied instance ([CASE-300](../cases.d/CASE-300.md)). Filed at the owner's go of 2026-12-23
  ("file the claim and note"), from the owner's prompt to reframe the
  premise "through the lens of incremental formalization". The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations ARG-278, CLAIM-1820, THEORY-2094 — Proposed; cited as what this claim complements or proposes for, with their standing stated where cited -->

# CLAIM-2052: A cooperation's requirements are formalized incrementally, so what its schema must distinguish grows with use

## The claim

[ARG-278](../arguments.d/ARG-278.md) step 2 needs "the requirements of intelligent cooperation can
change through its own operation", and [CLAIM-1820](CLAIM-1820.md) says the step is
missing: the record shows why changing demands would matter, not that the
cooperation changes them. This claim supplies a weaker premise that does
the same work in the argument.

Shipman and Marshall ([LIT-756](../literature.d/LIT-756.md), read as [NOTE-1446](../notes.d/NOTE-1446.md)) found, across
hypermedia, design-rationale, knowledge-based, groupware and
software-engineering systems, that people resist being made to formalize,
and are often right to. Three of their four reasons bear here:

- **Tacit knowledge** (§3.2). Stating what one relies on "interrupts the
  task, structures and changes it", and "post hoc analysis is very
  different from generation". What a user needs a memory to keep apart is
  largely of this kind: they find out by the work going wrong without it.
- **Premature structure** (§3.3). Migrating from one formalization to
  another "may be more difficult than formalizing the information from an
  informal state". A schema fixed before use is such a formalization.
- **Situational structure** (§3.4). A formalization fits one person, group
  or task and not another, which is [CLAIM-535](CLAIM-535.md)'s requirement-relativity seen
  from the user's side.

Their direction is to "expect, allow, and support reconceptualization and
incremental formalization in longer tasks" (§4.3).

Carried to a memory schema: the user's acceptable responses A(w) can be
held fixed, and still what the schema must distinguish grows, because the
part of A(w) that has been made explicit, and so can be served
deliberately, grows with use. The observation-class criterion then applies
at each stage to the formalized part, which answers [ARG-278](../arguments.d/ARG-278.md)'s critical
question 2 (the criterion takes A(w) as fixed) without asking it to model
change in A(w). The cost step comes with the reading: committing early is
costly to undo, so the schema must be able to develop as formalization
proceeds, which is the conclusion [CLAIM-1611](CLAIM-1611.md) draws.

The record is itself a studied instance. Of its 114 decisions to
2026-11-20, 88 changed its grammar, and the misfit each answered "had
nearly always been forced into a category or kept in prose first"
([CASE-300](../cases.d/CASE-300.md)). [CASE-131](../cases.d/CASE-131.md) is one such change in detail. [CLAIM-181](CLAIM-181.md) states the
general form for this record, that its closed vocabulary "formalizes
early", and its status note reads [ADR-032](../decisions.d/ADR-032.md)'s prose-only literature roles as
informality kept until formalizing pays.

## Where it meets the record

- **[CLAIM-1820](CLAIM-1820.md).** Of its five senses, this claim argues for the first
  (requirements that existed become known) and the fifth (new
  representational resources make requirements operational): incremental
  formalization is both. It says nothing for the third (changed
  circumstances) or the fourth (changed evaluative commitments), and the
  memory argument no longer needs them. It does not touch [CLAIM-1820](CLAIM-1820.md)'s
  warning about provider-induced formation of requirements, which applies
  to it as much as to the stronger premise: a provider can formalize a
  user's requirements in its own categories. That provider-induced form is
  held already, as specification capture ([CLAIM-1608](CLAIM-1608.md), Active), and is what
  separates incremental formalization done with the user from formation
  done to them.
- **Nearer the stronger senses**, and not used here: Kuhn's account that a
  field's work changes its own problems and standards ([THEORY-2094](../theory.d/THEORY-2094.md),
  Proposed), and a randomized experiment in which a platform's feed
  algorithm moved its users' attitudes ([NOTE-1742](../notes.d/NOTE-1742.md)). Neither is about what
  a user requires of their own memory.
- **[ARG-278](../arguments.d/ARG-278.md).** A note proposes resting step 2 on this claim; changing the
  argument is the owner's call.
- **[CLAIM-1611](CLAIM-1611.md)**, whose wording ("evolves with that person's needs") this
  claim supports only on the reading that the needs become stated, not
  that they grow.

## What it does not say

- That users' needs change, grow or are created by the cooperation. It is
  compatible with that and does not show it; [CLAIM-1820](CLAIM-1820.md)'s third and fourth
  senses still need their own arguments.
- That the evidence is strong. Shipman and Marshall report experience
  across five kinds of system and others' reports, with no controlled
  study, and [NOTE-1446](../notes.d/NOTE-1446.md) rates their incremental-formalization claim (C5)
  weak to moderate, its support cited rather than shown. [CASE-300](../cases.d/CASE-300.md) is one
  record, studied by itself, which is both subject and witness.
- That any formalization is premature. Formalizing what the task
  essentially needs is Shipman and Marshall's first direction (§4.1); the
  claim is against fixing the rest before use has shown what it is.
