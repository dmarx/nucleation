---
number: 1862
status: Proposed
formerly:
- CLAIM-tmpupmix
title: 'A constraint that refuses the narrow fix can force a general one'
short_label: "Refused fixes generalize"
statement: >-
  A constraint can be productive by refusal: when a misfit invites the
  narrowest amendment and a well-founded constraint refuses it, the
  amendment that remains is often a more general mechanism, one that holds
  the misfit with others of its kind and keeps the constraint's reason;
  but the refusal first yields a workaround, and the general mechanism
  comes only when the workaround's cost is visible to someone able to
  change the design, so a constraint is productive in this way only
  together with a review that sees what it forced
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Episodes in which a refused narrow fix was answered by workarounds that
  accumulated and were never generalized, though reported to someone who
  could change the design, as often as by a general mechanism; or a
  showing that, in the episodes counted as productive, the general
  mechanism was chosen without the refusal, so that the constraint did no
  work.
tags:
- design-rationale
- software-engineering
date: '2026-12-05'
line:
- record-as-apparatus
complements:
- CLAIM-419
uses:
- TERM-251
summary: >-
  One reading of the owner's word of 2026-12-05, "we should note the
  forced migration from chains to views as an example of a 'productive
  constraint' in action": productive by refusing the narrow fix. The
  alternative reading is [CLAIM-1861](CLAIM-1861.md) (enabling, in [TERM-234](../terms.d/TERM-234.md)'s sense);
  the two are not exclusive, and the owner chooses which to keep. The
  qualification, that the workaround came first and the general mechanism
  needed a review that saw its cost, is the assistant's, from the episode
  ([CASE-464](../cases.d/CASE-464.md)). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1861, CASE-464, TERM-234 — Proposed; the alternative reading, the episode, the term and the claim it is set beside -->

# CLAIM-1862: A constraint that refuses the narrow fix can force a general one

## The claim

[CLAIM-419](CLAIM-419.md) holds that a move the grammar cannot hold is answered by
amending the grammar. This claim is about which amendment. A constraint
that refuses the narrowest one can push the answer toward a more general
mechanism, but not by itself. In [CASE-464](../cases.d/CASE-464.md) luria refused to widen
`objects_to` to THEORY, and the first answer was a workaround: a new
relation and two patterns. The general mechanism, a view, came when the
owner saw what the rule had forced and proposed it. The refusal made the
workaround necessary, and the report made its cost visible.

## Why it might be general

The constraint was well founded: a chain's invariant needs one scheme. A
well-founded refusal rules out answers that would break what the rule
protects, and an answer that keeps the rule's reason is more likely to
hold other misfits of the same kind. Here the view holds objections,
undercuts and denials alike, and a future kind of reply is one line of a
template.

## Where it is weakest

One episode. The record has other refusals answered by workarounds that
stayed. The undercut pattern ([ADR-061](../decisions.d/ADR-061.md)) lasted until this episode, and
[CLAIM-181](CLAIM-181.md) names misfits "forced into one" category. The claim needs a
count over luria's refusals and how each was answered (see
`defeated_if`).
