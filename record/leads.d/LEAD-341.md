---
number: 341
status: Open
formerly:
- LEAD-tmpxrd44
title: "Trace the manuscript's claims back through their premises and grounds to the literature its borrowed ideas come from"
short_label: "Trace borrowed ideas"
version: 1
stage: specified
delegation: agent
method:
- reading
- conceptual
tags:
- philosophy-of-science
- society-and-governance
date: '2026-12-02'
line:
- distributed-agency
- rightful-power
advances:
- CLAIM-1601
summary: >-
  The owner's request, U23 of the exchange "Propose Executive Summaries"
  (ChatGPT, 2026-11-30), for the manuscript of the work
  organizational-origins-of-misalignment: "Track backwards through claims
  to identify the literature that borrowed ideas are sourced from", in
  place of A43 §9's table of what is inherited and what is new. It
  advances the owner's thesis that the discourse on alignment is myopic
  ([CLAIM-1601](../claims.d/CLAIM-1601.md)), whose defence needs to know which of the argument's
  steps come from which literature and which literature the alignment
  discourse already holds. Stage specified.
---

# LEAD-341: Trace the manuscript's claims back through their premises and grounds to the literature its borrowed ideas come from

## The request

The owner, U23, answering A43's "Before drafting, I would explicitly
distinguish what the manuscript inherits from the established record and
what it contributes as a new integration":

> this should already be explicit from the record. Track backwards through
> claims to identify the literature that borrowed ideas are sourced from.
> I am much less concerned about claiming novelty than I am about
> communicating why the broader discourse around "alignment" is myopic and
> overdue for a course correction (in the form of the argument we are
> providing).

## What would be done

1. Take the claims the manuscript cites (A43's outline names its
   "principal foundations" section by section; the README in
   scratch/manuscripts/organizational-origins-of-misalignment/ keeps it)
   and the claims filed for the work.
2. For each, walk `rests_on` to the claims beneath it and `grounds` and
   `corroborated_by` out to THEORY, CASE and LIT, recording each LIT
   reached, whether it has been read (a NOTE) or only registered, and the
   step of the manuscript it supplies.
3. Mark the steps that reach no literature: the record's own
   constructions, and the joins A made.
4. Sort the literature reached by field (political philosophy of
   standing and domination, the capability approach, control and
   organization theory, alignment research), and record which steps the
   alignment literature itself already supplies.

## What result counts for and against

For [CLAIM-1601](../claims.d/CLAIM-1601.md): the steps central to the argument (jurisdiction of
objectives, non-composition, maintenance of just cooperation) trace to
literature outside the alignment discourse, and the alignment literature
reached supplies few of them. Against it: the alignment literature
already supplies those steps, which would narrow the thesis from
"myopic" to a matter of emphasis. Either way the walk gives the
manuscript the provenance the owner asks for, which can be generated from
the record rather than written by hand.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A85 §19

A85 §19 (ChatGPT, 2026-12-01) draws a distinction the walk needs and
does not yet make:

> **Intellectual provenance and intellectual convergence are different
> relationships.**
>
> A historical provenance claim requires evidence that a source actually
> contributed to the development of the argument.
>
> A convergence claim requires evidence that another independently
> developed argument addresses corresponding questions.

It says of its own provenance table that "Some of the AI-specific papers
in this table are newly identified interlocutors rather than sources from
which Nucleation historically derived the relevant propositions."

For this lead, in the assistant's reading (Claude, in this session):
reaching a LIT by `rests_on`, `grounds` or an inbound `corroborates` does
not by that show the work contributed. A THEORY that corroborates a claim
filed earlier than the work was read is convergence. A claim whose summary
or body names the work as where the idea came from, or that cites it in
`grounds` at filing, is provenance. The walk would mark each LIT it reaches
as one or the other, by comparing dates and what the body says. A route
that reaches the same work both ways would be marked both. The
alignment-side works A85 names are all convergence until shown otherwise,
since none was on the record when the claims were filed. The literature
survey of the alignment discourse is now its own lead, [LEAD-343](LEAD-343.md), so
step 4 here need only sort what the walk reaches.

Proposed change, waiting on the owner: add this as a step between steps 3
and 4, "mark each work reached as provenance or convergence". The
manuscript outline (v3, §5, step 4) already assumes it. No change of
status, stage or steps is made here.
