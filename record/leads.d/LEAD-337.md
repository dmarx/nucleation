---
number: 337
status: Open
formerly:
- LEAD-tmp8leli
title: 'Test executive summaries as transports, scoring readers of a summary, its synthesis and a transcript-derived summary on standing and propagation'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: human
method:
- empirical
tags:
- pragmatics
- epistemology
- design-rationale
- novelty-unchecked
date: '2026-12-02'
line:
- record-as-apparatus
- pragmatic-transport
advances:
- CLAIM-199
- TERM-043
summary: >-
  A's, from two turns of the exchange "Propose Executive Summaries"
  (ChatGPT, 2026-11-30). A10 proposed "Measuring fidelity across generated
  views and executive summaries" as an experimental lead: "An executive
  summary is itself a rendering of a maintained intellectual object for a
  receiver with a different resource budget." A16 §4 gave a design: the
  same lines summarized from source dialogues, from conventional
  documents and from the governed record, scored by blind readers on
  standing, premises, objections and propagation after a premise changes,
  with an ablation of identifiers, typed relations, standing and history.
  Scoped here as an arm of [LEAD-227](LEAD-227.md) (transcript, documents, governed
  record) and [LEAD-091](LEAD-091.md) (memory ablation for revision), with [ADR-156](../decisions.d/ADR-156.md)'s
  summaries as the rendering. The wording is A's (ChatGPT, at A10 and A16
  of the exchange "Propose Executive Summaries"); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-1456 — Proposed; an entry the exchange's drafts told as accepted, cited as evidence the test is needed -->

# LEAD-337: Test executive summaries as transports, scoring readers of a summary, its synthesis and a transcript-derived summary on standing and propagation

## The idea

An executive summary ([ADR-156](../decisions.d/ADR-156.md)) is a rendering of a line's synthesis for a
receiver with a smaller budget. What it makes possible for that receiver
is bounded by what the synthesis makes possible ([CLAIM-199](../claims.d/CLAIM-199.md)), and its
fidelity is a profile of directed distortions, not one score ([TERM-043](../terms.d/TERM-043.md)).
A10: "Its adequacy could be evaluated not simply by whether its
statements are accurate, but by whether a reader retains the ability to
distinguish what the underlying inquiry establishes, what it proposes,
what it rejects and what remains open."

## Why it matters here

The exchange's own drafts are the evidence that the distortion is real
and runs one way. A10's readiness draft says [CLAIM-632](../claims.d/CLAIM-632.md) "remains Proposed"
and calls the accounts of drills and redesign "partly demonstrated but
Proposed" ([CLAIM-878](../claims.d/CLAIM-878.md), [CLAIM-1093](../claims.d/CLAIM-1093.md), [CLAIM-1099](../claims.d/CLAIM-1099.md), [CLAIM-1180](../claims.d/CLAIM-1180.md)); all five are
Active. Its transient-support draft says "The record explicitly accepts
this limitation on the substitution model ([CLAIM-1456](../claims.d/CLAIM-1456.md))", which is
Proposed. A12's distributed-agency draft says the record "demonstrates"
[CLAIM-297](../claims.d/CLAIM-297.md), whose warrant is interpretive. The drafts were written by a
reader with the record open; standing is what they lost.

## A design

Readers outside the project, blind to condition, get one of three
renderings of the same line at matched length: its EXEC; its SYNTHESIS;
or a summary of the same length written from the exchanges the line was
filed from. They answer two kinds of question fixed in advance from the
record:

- **Standing.** For each named step, is it Active, Proposed, Rejected or
  Open, and is its warrant demonstrated, empirical or interpretive?
- **Propagation.** Given that a named premise is retired, which of the
  line's conclusions need reconsidering? (A16 §4: "Measure whether changes
  propagate to the affected conclusions, whether unaffected material is
  unnecessarily rewritten, and whether newly unsupported statements
  remain.")

Score each answer against the record, so the outcome is a profile per
question kind ([TERM-043](../terms.d/TERM-043.md)), not an overall grade. A16 §4's discriminating
prediction: a governed record's advantage "should be particularly visible
in tasks concerning dependencies, disputed standing and revision, rather
than only in ordinary factual recall", and no advantage over equally
resourced conventional documents counts against it.

## How it sits with the leads already held

It is an arm of [LEAD-227](LEAD-227.md), which compares collaborators working from a
shared transcript, shared documents and a governed record, with the
summary as the object read. Its propagation questions are [LEAD-091](LEAD-091.md)'s
revision tasks put to a human reader of a summary. A16 §4's ablation
(identifiers, typed relations, standing, revision history) belongs to
[LEAD-091](LEAD-091.md). A16 names the confound: "An advantage may arise from additional
editorial work embodied in the governed record rather than from its
particular schema or validation machinery." The test bears on whether
the summaries keep the argument's organization, not whether the argument
is true.
