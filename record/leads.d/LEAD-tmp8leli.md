---
status: Open
title: 'Test executive summaries as transports, scoring readers of a summary, its synthesis and a transcript-derived summary on standing and propagation'
version: 1
stage: idea
method:
- empirical
tags:
- pragmatics
- epistemology
- design-rationale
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
  Scoped here as an arm of LEAD-227 (transcript, documents, governed
  record) and LEAD-091 (memory ablation for revision), with ADR-156's
  summaries as the rendering. The wording is A's (ChatGPT, at A10 and A16
  of the exchange "Propose Executive Summaries"); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-1456 — Proposed; an entry the exchange's drafts told as accepted, cited as evidence the test is needed -->

# LEAD-tmp8leli: Test executive summaries as transports, scoring readers of a summary, its synthesis and a transcript-derived summary on standing and propagation

## The idea

An executive summary (ADR-156) is a rendering of a line's synthesis for a
receiver with a smaller budget. What it makes possible for that receiver
is bounded by what the synthesis makes possible (CLAIM-199), and its
fidelity is a profile of directed distortions, not one score (TERM-043).
A10: "Its adequacy could be evaluated not simply by whether its
statements are accurate, but by whether a reader retains the ability to
distinguish what the underlying inquiry establishes, what it proposes,
what it rejects and what remains open."

## Why it matters here

The exchange's own drafts are the evidence that the distortion is real
and runs one way. A10's readiness draft says CLAIM-632 "remains Proposed"
and calls the accounts of drills and redesign "partly demonstrated but
Proposed" (CLAIM-878, CLAIM-1093, CLAIM-1099, CLAIM-1180); all five are
Active. Its transient-support draft says "The record explicitly accepts
this limitation on the substitution model (CLAIM-1456)", which is
Proposed. A12's distributed-agency draft says the record "demonstrates"
CLAIM-297, whose warrant is interpretive. The drafts were written by a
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
question kind (TERM-043), not an overall grade. A16 §4's discriminating
prediction: a governed record's advantage "should be particularly visible
in tasks concerning dependencies, disputed standing and revision, rather
than only in ordinary factual recall", and no advantage over equally
resourced conventional documents counts against it.

## How it sits with the leads already held

It is an arm of LEAD-227, which compares collaborators working from a
shared transcript, shared documents and a governed record, with the
summary as the object read. Its propagation questions are LEAD-091's
revision tasks put to a human reader of a summary. A16 §4's ablation
(identifiers, typed relations, standing, revision history) belongs to
LEAD-091. A16 names the confound: "An advantage may arise from additional
editorial work embodied in the governed record rather than from its
particular schema or validation machinery." The test bears on whether
the summaries keep the argument's organization, not whether the argument
is true.
