---
number: 338
status: Open
formerly:
- LEAD-tmpbcwxl
title: 'Characterize correction-safe condensation when a conclusion has alternative sufficient grounds: retention requirements stated on sets of entries, and the least safe condensation under them'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
method:
- formal
tags:
- databases
- logic
- design-rationale
- novelty-unchecked
date: '2026-12-02'
line:
- records-of-inquiry
- formal-apparatus
- record-as-apparatus
advances:
- QUESTION-552
- CLAIM-1427
- CLAIM-1448
summary: >-
  A6 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
  listed "Correction-safe condensation with alternative sufficient
  grounds" ([CLAIM-1427](../claims.d/CLAIM-1427.md), [CLAIM-1448](../claims.d/CLAIM-1448.md)) as a candidate "Formal LEAD", "especially
  promising for a formal study" because "It sits at the intersection of
  two already demonstrated results and concerns an actual design problem
  facing the record." [CLAIM-1427](../claims.d/CLAIM-1427.md) characterizes safe condensation for a
  declared family of corrections; [CLAIM-1448](../claims.d/CLAIM-1448.md) shows that a requirement to
  keep one of two alternative grounds has no least per-entry assignment.
  The lead would join them. The wording is A's (ChatGPT, at A6 of the
  exchange "Propose Executive Summaries"); adopting it is the owner's
  call.
---

<!-- inactive-ok-file: CLAIM-1427 CLAIM-1448 CLAIM-1389 — Proposed; the two demonstrated results this lead would join, the join rule CLAIM-1448 counters, and the record's terms for condensing and availability -->

# LEAD-338: Characterize correction-safe condensation when a conclusion has alternative sufficient grounds: retention requirements stated on sets of entries, and the least safe condensation under them

## Where it comes from

A6's table "Potential filings exposed by this pass" has the row
"Correction-safe condensation with alternative sufficient grounds |
[CLAIM-1427](../claims.d/CLAIM-1427.md), [CLAIM-1448](../claims.d/CLAIM-1448.md) | Formal LEAD", and the line "The fourth candidate
is especially promising for a formal study. It sits at the intersection of
two already demonstrated results and concerns an actual design problem
facing the record."

## The two results

- [CLAIM-1427](../claims.d/CLAIM-1427.md): for a declared family of queries and corrections, a
  condensation is safe exactly when it never merges two records that some
  sequence of corrections followed by a query tells apart. The least safe
  condensation is the quotient by the largest such indistinguishability,
  which is the Myhill–Nerode construction for a deterministic family at
  zero tolerance.
- [CLAIM-1448](../claims.d/CLAIM-1448.md): a requirement that at least one of two alternative grounds
  be kept has two minimal satisfiers and no least one. Per-entry joins, as
  [CLAIM-1389](../claims.d/CLAIM-1389.md) proposes, either over-retain or must give way to requirements
  stated on sets of entries.

## What the work would be

State retention requirements as constraints on sets of entries, such as
alternative support sets or hyperedges, and ask what [CLAIM-1427](../claims.d/CLAIM-1427.md)'s
criterion becomes under them. The questions:

1. Is the set of safe condensations still closed under a useful
   operation, or does it have several incomparable minimal elements, as
   [CLAIM-1448](../claims.d/CLAIM-1448.md)'s requirement does?
2. When there is no least condensation, what should the record pick
   (keep both grounds, keep the cheaper one, or keep whichever a declared
   policy names), and what does each choice cost when the kept ground is
   later defeated and the other one is needed?
3. What can a dry-run diagnostic ([LEAD-315](LEAD-315.md)) compute and report from these
   requirements without choosing for the owner?

A result would be filed as a demonstrated claim under records-of-inquiry
and formal-apparatus. It would bear on [QUESTION-552](../questions.d/QUESTION-552.md)'s second item, what
to condense and how to show nothing a later correction needs was lost.
It does not touch [QUESTION-112](../questions.d/QUESTION-112.md): the family of corrections stays declared
and fixed here.
