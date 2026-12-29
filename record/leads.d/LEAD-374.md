---
number: 374
status: Open
formerly:
- LEAD-tmp24mn0
title: 'Weigh merging POSTMORTEM and RETRO into one review scheme with a kind, against the reasons they were kept apart'
short_label: "Merge POSTMORTEM, RETRO?"
version: 1
stage: idea
method:
- conceptual
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-579
summary: >-
  From A1 §3 of the exchange "Consolidate Luria Config" (ChatGPT, shared
  2026-12-05), which proposes a REVIEW scheme with a closed
  `review-kinds` vocabulary, retrospective and postmortem, and the
  differences between them expressed with `required_when`. [ADR-115](../decisions.d/ADR-115.md)
  considered and rejected "one scheme and add a kind field", at the
  owner's request; A does not cite it. The wording is A's; adopting it
  is the owner's call.
---
<!-- pattern-ok-file: retired-citations CASE-453 — Proposed or new; entries this entry cites as open -->

# LEAD-374: Weigh merging POSTMORTEM and RETRO into one review scheme with a kind, against the reasons they were kept apart

## What it would do

Set A1's case beside [ADR-115](../decisions.d/ADR-115.md)'s. A1: the two schemes share their status
vocabulary, tags and standing, differ only in which references are required
(`reviews` and `pull_requests` required for a postmortem), and a postmortem
may already be superseded by a retrospective; the differences are
`required_when: kind: [postmortem]`. [ADR-115](../decisions.d/ADR-115.md), rejecting the same design:
"One scheme, two meanings, and the index would mix incidents with routine
reviews. The owner asked for two schemes." Decide whether a kind with its
own index (an `axis` or a grouped view) answers [ADR-115](../decisions.d/ADR-115.md)'s objection, and
whether merging is worth migrating the codes the record cites.

## What is not yet settled

On 2026-12-05 there were 4 postmortems and 15 retrospectives. Renaming codes
the record cites is what [ADR-115](../decisions.d/ADR-115.md) refused for this reason too ("a code is
permanent"); a merge would keep the old codes through `formerly:` or
aliases. The decision is the owner's.

The owner took the catch itself, [ADR-115](../decisions.d/ADR-115.md) found when this proposal was
filed, as a case of what recording a decision with its schema change does
([CASE-453](../cases.d/CASE-453.md)).
