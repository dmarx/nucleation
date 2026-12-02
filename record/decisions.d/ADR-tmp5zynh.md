---
status: Active
title: "A manuscript is outline-first: the outline is drafted and workshopped before the prose, and revised from each draft to guide the next"
version: 1
tags:
- record
- mechanism
date: '2026-12-02'
summary: >-
  At the owner's word of 2026-12-02: "the manuscript skill should specify
  drafting and workshopping an outline. if a motivating draft is provided,
  we can use that to seed the outline. workshop the outline before
  drafting the manuscript, and then after realizing the manuscript use
  that to motivate revising the outline to guide subsequent modifications
  to the draft." A manuscript under [ADR-143](ADR-143.md) now has an outline,
  `OUTLINE.md` in its directory. The motivating draft seeds it, and each
  of its steps names the entry that holds it. It is workshopped with the
  owner before any prose is drafted. After a draft and its review, the
  outline is revised from what drafting showed, and the revisions to the
  draft follow the revised outline. Changes of structure go to the outline
  first. Rejected: drafting straight from the motivating draft, the
  status quo, which let structure change only inside the prose; an
  outline written once and left behind.
---
<!-- inactive-ok-file: ADR-143 — Proposed; the decision whose protocol this adds a step to -->

# ADR-tmp5zynh: A manuscript is outline-first: the outline is drafted and workshopped before the prose, and revised from each draft to guide the next

## Context

[ADR-143](ADR-143.md) sets out how a manuscript is written from the record:
- the work and its membership;
- the motivating draft's audit;
- digests and analysis;
- the draft;
- gaps sent back to the record;
- review, revision and refresh.

The skill drafts from the motivating draft "for scope and order". Nothing
between the audit and the prose fixes the structure for the owner to see.
A change of structure is made inside the draft's text, and only the text
shows it.

The owner asked for the manuscript skill to specify an outline:
- seed it from a motivating draft when there is one;
- workshop it before drafting;
- once a draft exists, revise the outline from it, and let the revised
  outline guide later changes to the draft.

The owner had already worked this way in the exchange "Propose Executive
Summaries" (U22: "let's start by fleshing out an outline so we can pin
down how we want to structure the argument and then develop the new
draft from there").

## Decision

- **Every manuscript has an outline**, `OUTLINE.md` in its directory,
  versioned with a log of changes. Each section says:
  - what it argues;
  - its steps in dependency order, each with the entry that holds it and
    that entry's standing and voice;
  - what it needs that the record lacks;
  - which of the owner's rulings bear on it.
- **The motivating draft seeds the outline**, after its audit
  ([ADR-143](ADR-143.md)'s fifth invariant). With no motivating draft, the work's
  blurb and its lines' views ([ADR-tmprvith](ADR-tmprvith.md)) seed it.
- **The outline is workshopped before drafting.** It is put to the owner
  in its pull request, revised on the owner's comments, and each ruling
  is logged. Drafting starts at the owner's go. Digests and analysis may
  run alongside, scoped by it.
- **After a draft, the outline is revised from it.** Following the
  review, the outline's next version records what drafting showed:
  - sections that did not carry;
  - steps that need a join, a gap entry or a model;
  - a better order;
  - what the review changed.

  It goes to the owner. The revisions to the draft follow it.
- **Structure changes in the outline first.** A refresh begins there.

These are steps 2a and 8a of the write-manuscript skill. [ADR-143](ADR-143.md)'s
invariants are unchanged; this adds to its protocol.

## Alternatives considered

- **Draft from the motivating draft**, the status quo. Structure is then
  argued about inside prose, where a reorganization means a rewrite.
- **An outline written once, then left behind.** It would stop guiding
  the draft once drafting starts, which is exactly when the structure
  learns most. Hence the revision after each draft.

## Consequences

- **First application, in this pull request:** the outline of
  `organizational-origins-of-misalignment`, version 1, seeded by A43 of
  the exchange "Propose Executive Summaries" and the owner's rulings U13
  to U23. It is put to the owner before any prose.
- **The write-manuscript skill gains steps 2a and 8a.** Its drafting step
  drafts from the outline.
- **A brief for the outliner** is persisted in
  `.claude/briefs/manuscript-outline.md` ([ADR-tmphui0u](ADR-tmphui0u.md)).
