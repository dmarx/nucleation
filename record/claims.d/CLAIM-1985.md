---
number: 1985
status: Proposed
formerly:
- CLAIM-tmpq5cus
status_note: >-
  It rests on A's report of Ghazi and colleagues' ticketed
  learning-unlearning schemes (COLT 2023), which the record has not read;
  a reading would ground it or show the schemes do not move the cost off
  the learner.
title: 'The resources that make a system correctable need not be held by the system'
short_label: "Shared correction memory"
statement: >-
  What a system must keep to support a declared family of corrections can
  be split between the system and others: part of the revision-enabling
  information can be held by participants or the environment and supplied
  when a correction is made, so the memory the corrected system itself
  must hold can be smaller than the least it would need alone
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that for the correction families the record cares about
  (retraction of named inputs at least) any scheme that splits the
  revision-enabling information still needs central memory no smaller than
  the least correction-safe state, so that distributing it buys nothing;
  or a reading of the ticketed schemes finding that their tickets only
  move a copy of the central state outward.
tags:
- learning-theory
- databases
date: '2026-12-09'
line:
- self-correction
- distributed-agency
bears_on:
- QUESTION-105
uses:
- TERM-085
grounds:
- LIT-3894
summary: >-
  A10 §1 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09), on Ghazi, Kamath, Kumar, Manurangsi, Sekhari and Zhang,
  "Ticketed Learning–Unlearning Schemes" (COLT 2023), as A reports it.
  The least retained state of [CLAIM-1427](CLAIM-1427.md) and [QUESTION-105](../questions.d/QUESTION-105.md) is the
  corrected system's alone; this claim asks who else may hold part of it.
  The wording is A's (ChatGPT, at A10 of the exchange "Paper Neighborhood
  Overview").
---

# CLAIM-1985: The resources that make a system correctable need not be held by the system

## The claim

A10 §1 reports the scheme: "Rather than requiring a learner to centrally
maintain everything needed for future revisions, this paper allows it to
issue compact tickets associated with individual training observations.
Those tickets are supplied when the corresponding observations are
deleted." A draws the general point: "**the resources
required for correctability need not all belong to the system being
corrected.** A system may achieve economical correctability by
distributing provenance or revision-enabling information across its
participants and environment."

Against the record. [CLAIM-1427](CLAIM-1427.md) gives the least correction-safe state of a
record held by one keeper: the quotient by the equivalence that every
correction preserves. [QUESTION-105](../questions.d/QUESTION-105.md) asks for that least state for a family
of revisions. Both take the keeper as the only holder. This claim says
the bound is on what the system and its correspondents hold together,
and that the system's share can be smaller. [TERM-085](../terms.d/TERM-085.md)'s correctability
already indexes correction to an institutional arrangement G; this claim
puts part of the memory correction needs inside G rather than inside the
corrected party.

## What it does not say

It does not say distributed holding is cheaper in total, nor that it is
safe: a ticket holder who loses or withholds the ticket can block the
correction, so who holds the tickets is a question of standing as well as
of memory. Nor does it say the record reads the paper as A does.
