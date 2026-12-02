---
status: Active
title: "gamed-evaluators is the super-line over its five threads: the threads' entries carry it beside their own lines"
version: 1
tags:
- record
- taxonomy
date: '2026-12-02'
summary: >-
  At the owner's word of 2026-12-02: "I think the original intention was
  for gamed-evaluators to be a sort of super-line over the five sub-line
  splits"; asked to choose between adding the line to the thread entries
  and widening the line's view to the five topics, the owner chose the
  first. [ADR-155](ADR-155.md) had made the five threads topics and the line the
  integrating argument only ([CLAIM-1393](../claims.d/CLAIM-1393.md) and what rests on it). Now every
  entry tagged with one of the five topics carries `gamed-evaluators` as
  an additional line, after its own lines, which are unchanged. `line`
  holds several values, so a thread entry stays on the line it argues for
  and is found on the line that joins the threads. Rejected: widening only
  the view (the entries would not say what they belong to); five
  sub-lines (rejected by [ADR-155](ADR-155.md) for reasons that stand).
---
<!-- inactive-ok-file: CLAIM-1393 — Proposed; the integrating claim the line was named for -->

# ADR-tmpl21yf: gamed-evaluators is the super-line over its five threads: the threads' entries carry it beside their own lines

## Context

[ADR-155](ADR-155.md) persisted the threads of the gamed-evaluator argument as five
topics:
- `sycophancy`;
- `shortcut-learning`;
- `search-and-ranking`;
- `persuasion-and-influence`;
- `insight-and-delusion`.

It made one line, `gamed-evaluators`, for the integrating argument:
[CLAIM-1393](../claims.d/CLAIM-1393.md) and what rests on it or answers it. The thread entries kept
their broad lines (learned-structure, pragmatic-transport,
dependence-and-domination and others).

Writing executive summaries from line views on 2026-12-02 exposed the
consequence. Four summaries proposed moving thread entries to
gamed-evaluators. Gamed-evaluators' own summary kept them off, citing
[ADR-155](ADR-155.md). The owner said the intention had been for the line to be "a
sort of super-line over the five sub-line splits". The record has no
sub-lines: the threads are topics. Two ways were put to the owner:
- **(a)** the thread entries carry the line;
- **(b)** the line's view pulls in the topics.

The owner chose (a).

## Decision

- **Every entry tagged with one of the five topics carries
  `gamed-evaluators` as an additional line**, placed after its existing
  lines. Its existing lines, and so its primary line, are unchanged.
- **The line's blurb says so.** It is the integrating argument and the
  super-line over the five threads.
- **The topics stay.** They still say what entries and readings (LIT,
  THEORY, which carry no line) are about.
- **New thread entries carry the line when filed.** An entry given one of
  the five topics also gets `gamed-evaluators` among its lines.

[ADR-155](ADR-155.md) is amended: its line now holds the threads as well as their
integration. Its topics are unchanged.

## Alternatives considered

- **(b) Widen the line's view to the five topics.** It changes no entry,
  but the entries would not say what they belong to. Every tool other
  than the view would still see the line as four entries.
- **Five sub-lines.** [ADR-155](ADR-155.md) rejected these. The threads are subjects
  that readings are about as well, and lines that narrow sit oddly
  beside the record's others. That still holds. The super-line gives the
  threads a handle without five more lines.
- **Move the thread entries off their own lines.** This is what the first
  black-sheep sections proposed. It treats `line` as single-valued, which
  it is not ([ADR-tmprvith](ADR-tmprvith.md), version 3).

## Consequences

- **First application, in this pull request.** 92 entries gain the line:
  - 55 claims, 11 leads, 7 cases, 6 questions, 6 terms, 4 distinctions
    and 3 arguments;
  - six of them held: [CASE-151](../cases.d/CASE-151.md), [CLAIM-266](../claims.d/CLAIM-266.md), [CLAIM-404](../claims.d/CLAIM-404.md), [CLAIM-703](../claims.d/CLAIM-703.md), [CASE-041](../cases.d/CASE-041.md)
    and [CASE-123](../cases.d/CASE-123.md).

  Four of them, [CASE-041](../cases.d/CASE-041.md), [CASE-123](../cases.d/CASE-123.md), [QUESTION-070](../questions.d/QUESTION-070.md) and [QUESTION-071](../questions.d/QUESTION-071.md), wrote
  `line` as a single string. They are rewritten as lists. One synthesis
  tagged with a thread topic is left alone, since syntheses are not
  thread entries.
- **[DP-007](../../docs/design-principles.md#dp-7).** A sweep goes to a sample first. This one appends one value
  to one field, uniformly, and the owner chose it after reviewing the
  alternative. So the sample would not show anything the rule does not
  already say. The diff is the review.
- **The gamed-evaluators line grows from 17 members to over 100.** Its
  view and its executive summary are regenerated after this merges.
