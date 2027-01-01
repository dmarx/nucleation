---
number: 2403
status: Active
formerly:
- THEORY-tmpkdcrk
promote_when: >-
  A reading of the work confirms that Hadfield-Menell and Hadfield state
  that the misspecification of an AI system's reward is an instance of
  incomplete contracting, and that as human contracts are completed by
  external normative structure (law, courts, norms), aligning AI will need
  systems able to draw on that structure. Whether the account is right is
  not asserted.
title: 'AI misalignment is incomplete contracting, which humans complete with external normative structure'
short_label: "Norms complete AI goals"
statement: >-
  Hadfield-Menell and Hadfield argue that the misspecification of an AI
  system's reward or objective is an instance of the incomplete contracting
  that economics and law study in human principal-agent relationships, and
  that since incomplete human contracts are completed by external normative
  structure, courts, law and social norms that the parties can read and are
  bound by, aligning AI will need systems able to model and draw on that
  structure, not only better-specified rewards
version: 2
history:
- version: 2
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2467), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- economics
- law
- philosophy-of-technology
date: '2026-12-02'
source:
- LIT-3375
corroborates:
- CLAIM-1664
bears_on:
- QUESTION-568
summary: >-
  Hadfield-Menell and Hadfield, Incomplete Contracting and AI Alignment
  (2019). The account the record expected to draw from the work, attributed
  at the owner's direction of 2026-12-02 ("and yes, go ahead and write
  expected readings where they're still needed"). It was first stated from
  the assistant's prior knowledge, before the work was read; the reading of
  2026-12-08 ([NOTE-2467](../notes.d/NOTE-2467.md)) confirms it. The wording is the assistant's
  (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-728 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2403: AI misalignment is incomplete contracting, which humans complete with external normative structure

Dylan Hadfield-Menell and Gillian K. Hadfield, "Incomplete Contracting and
AI Alignment", Proceedings of the 2019 AAAI/ACM Conference on AI, Ethics,
and Society, [LIT-3375](../literature.d/LIT-3375.md).

## The account, as expected

The authors map the problem of specifying an AI system's objective onto the
theory of incomplete contracts. A contract between a principal and an agent
cannot specify the right action in every contingency, for reasons of cost,
foresight and language; a reward function given to an AI system is
incomplete for the same reasons. Economics and law have studied how human
relationships cope: much of the completion is done by external structure,
the courts and law that fill gaps and the social norms and institutions that
both parties understand and that sanction departures. Misalignment between
AI and humans is therefore a familiar problem, and they argue that the
analogue of that external structure, systems that can read and respond to
the normative order around them, is what alignment needs.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2467](../notes.d/NOTE-2467.md).

## Bearing on the record

It corroborates the first clause of [CLAIM-1664](../claims.d/CLAIM-1664.md) (so-called alignment is
an organizational problem that precedes AI): the account independently
places AI misalignment within a problem human institutions already pose and
already partly solve. This is the relation the outline's F68 note on [CLAIM-1664](../claims.d/CLAIM-1664.md) named as a candidate once the work is read; the owner's direction
of 2026-12-02 and [ADR-167](../decisions.d/ADR-167.md) let it be written before the
work was read. It does not reach the thesis's second clause, that a
discourse locating alignment in a model's fidelity has misframed the
problem: the account keeps the model as the agent to be completed.

It bears on the record's incomplete-contracting line, [CLAIM-728](../claims.d/CLAIM-728.md) (residual
control leaves terms at discretion) and [CLAIM-1210](../claims.d/CLAIM-1210.md) (implicit contracts form
without agreement), read from Grossman and Hart ([LIT-2745](../literature.d/LIT-2745.md)) and Hart
([LIT-2776](../literature.d/LIT-2776.md)). The assistant does not know the paper to argue either claim, so
no relation is written.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. It is a short conference paper that proposes a framing
and a research direction; it gives no construction of a system that reads
normative structure.

## Note of 2026-12-05: Krier (2026), read

<!-- pattern-ok-file: retired-citations THEORY-2548 — Proposed; the readings filed from Krier (2026) and the entries this note sets beside it -->

Qualifies, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), cites the paper for the diagnosis: "complex human objectives are hard to specify and monitor completely, what Dylan Hadfield-Menell and Gillian Hadfield frame as incomplete contracts" (p.18). That agrees with the expected account's first part, second-hand, so the promote_when is not met. His remedy differs from the second part: not systems able to draw on external normative structure, but "managing discretion structurally, just as law and organizations deal with similar problems" (p.18), by limiting authority ([THEORY-2548](THEORY-2548.md)). The two remedies are compatible; Krier's puts the external structure around the model rather than inside it.

## Note of 2026-12-08: Hadfield-Menell and Hadfield (2018), read

Confirmation of the expected reading. Read in full in [NOTE-2467](../notes.d/NOTE-2467.md), from arXiv 1804.04268v1, for [LEAD-343](../leads.d/LEAD-343.md). The analogue is the paper's: the alignment problem "has a clear analogue in the human principal-agent problem long studied by economists and legal scholars" (p.1), and misspecification is incompleteness, "routine, predictable, and largely unavoidable" (p.5, Table 1). The completion by external structure is its central claim: "alignment problems cannot be solved without support from external normative structure" (p.9), and "any robust solution to the AI alignment problem will also require the recruitment of normative resources external to the reward structure designed for any particular application" (p.11). One precision for the statement's "systems able to model and draw on that structure": the authors say this is not "embedding into the AI the particular norms and values of a human community", which they call "as impossible a task as writing a complete contract" (p.11); what the AI must learn is to "read and predict the responses of human normative structure, whatever its content" (p.11). The promote_when is met, by a reading independent of the prior knowledge that filed this account; promotion is the owner's.

On the `corroborates` edge to [CLAIM-1664](../claims.d/CLAIM-1664.md): the paper's conclusion states that claim's first clause in its own words, that AI alignment "is also the fundamental challenge of organizing human economic interaction in an economy built on specialization and the division of labor" (p.12). This is convergence, not provenance: nothing on the record shows the paper contributed to the owner's thesis. The "Bearing on the record" above is right that the account keeps the model as the agent to be completed. The wording is the assistant's (Claude, in this session).
