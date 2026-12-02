---
status: Open
title: "Trace the manuscript's claims back through their premises and grounds to the literature its borrowed ideas come from"
version: 1
stage: specified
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
- CLAIM-tmpadqie
summary: >-
  The owner's request, U23 of the exchange "Propose Executive Summaries"
  (ChatGPT, 2026-11-30), for the manuscript of the work
  organizational-origins-of-misalignment: "Track backwards through claims
  to identify the literature that borrowed ideas are sourced from", in
  place of A43 §9's table of what is inherited and what is new. It
  advances the owner's thesis that the discourse on alignment is myopic
  ([CLAIM-tmpadqie](../claims.d/CLAIM-tmpadqie.md)), whose defence needs to know which of the argument's
  steps come from which literature and which literature the alignment
  discourse already holds. Stage specified.
---

# LEAD-tmpxrd44: Trace the manuscript's claims back through their premises and grounds to the literature its borrowed ideas come from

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

For [CLAIM-tmpadqie](../claims.d/CLAIM-tmpadqie.md): the steps central to the argument (jurisdiction of
objectives, non-composition, maintenance of just cooperation) trace to
literature outside the alignment discourse, and the alignment literature
reached supplies few of them. Against it: the alignment literature
already supplies those steps, which would narrow the thesis from
"myopic" to a matter of emphasis. Either way the walk gives the
manuscript the provenance the owner asks for, which can be generated from
the record rather than written by hand.
