---
number: 2048
status: Proposed
formerly:
- CLAIM-tmpupk03
title: 'Cited claims are touched more, not revised more per touch'
short_label: "Citation draws touches"
statement: >-
  The excess of substantive revision on claims with inbound rests_on or
  grounds edges is an excess of touching: at matched age they are touched
  about 1.65 times as often as claims with none, and a touch is no likelier
  to revise them, so the revision rate CASE-307 counted does not show that
  accrued edges leave a claim's text as open to revision as before
version: 1
history:
- version: 1
  date: '2026-12-21'
  note: >-
    Filed 2026-12-21 by the assistant from CASE-509, at the owner's
    "File the result". The owner's suspicion, that the workflow's notes on
    settled entries make settled prose look revised, prompted the count.
role: counter
warrant: empirical
tags:
- design-rationale
- epistemology
date: '2026-12-21'
line:
- nucleating-argument
- record-as-apparatus
objects_to:
- CLAIM-864
grounds:
- CASE-509
corroborates:
- CLAIM-863
defeated_if: >-
  At matched age, the share of touches of a claim that are substantive
  revisions is reliably higher for claims with inbound rests_on or grounds
  edges than for claims without, under CASE-509's definitions or a
  stricter definition of a touch.
summary: >-
  An undercutter of [CLAIM-864](CLAIM-864.md)'s inference, not a denial of its count.
  [CLAIM-864](CLAIM-864.md) reads [CASE-307](../cases.d/CASE-307.md)'s 1.45 as showing that accrued edges do not move
  a claim's text out of the part still open to revision. Rerun on the
  record's full history, the count holds (1.50), but cited claims are
  touched 1.65 times as often, and per touch a substantive revision is no
  likelier on them (odds ratio 0.93, interval 0.77 to 1.10). Most of the
  extra touches are upkeep that the record writes onto the cited entry
  itself: converse relations, dated notes from readings and exchanges, and
  membership in the works and lines that cite it ([CASE-509](../cases.d/CASE-509.md)). A rate
  per unit of time therefore measures attention, and attention follows
  citation by construction. It bears on [CLAIM-863](CLAIM-863.md), which speaks of revision
  per audit, only in part: a touch is not an audit, since a written-back
  relation reads nothing. The owner suggested the mechanism, a preferential
  attachment that makes settled prose look constantly revised. The wording
  is the assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CASE-509, CLAIM-778 — new or Proposed; the study this claim rests on, and the claim CLAIM-864 read as false -->

# CLAIM-2048: Cited claims are touched more, not revised more per touch

## The claim

[CLAIM-864](CLAIM-864.md) takes [CASE-307](../cases.d/CASE-307.md)'s rate of substantive revision per unit of time as the measure of how open a claim's text is. That rate is a product: touches per unit of time, times the chance that a touch revises. [CASE-509](../cases.d/CASE-509.md) separates the two. The first factor carries the whole excess: cited claims are touched 1.65 [1.57, 1.76] times as often at matched age. The second does not differ: a substantive revision is 5.3 % of touches on cited claims and 8.6 % on uncited ones, with an age-stratified odds ratio of 0.93 [0.77, 1.10]. So the count is what a record would show in which edges change nothing about a claim's openness and only draw more hands to it. It is also what one would show in which edges narrow openness a little and draw many more hands. It does not settle between them, and it does not show [CLAIM-778](CLAIM-778.md)'s last clause false.

## Why the touches follow citation

Most touches are not readings of the claim. The kinds that concentrate most on cited claims are writes the record makes onto the cited entry when something else cites it:

- **Relation fields** (2.53): the converses `luria link --fix` writes on a target, such as `supports` from a source's `grounds` and `objected_by` from its `objects_to`.
- **Dated notes** (2.30): a reading or exchange is noted on every entry it bears on (the file-reading brief's step 4).
- **Membership** (2.25): a work or line that cites an entry adds it to `works` or `line` ([ADR-178](../decisions.d/ADR-178.md)).

Each grows with the number of citing entries by construction: preferential attachment in the workflow, not in the claims. Each touch is a moment when the file is open, and some of those moments become revisions at the base rate. The status review, which makes about a third of the substantive revisions, adds a second channel: [ADR-057](../decisions.d/ADR-057.md) ranks its worklist by transitive dependents.

## What it does not say

- It does not say cited claims settle. Per touch they are revised no more and perhaps a little less; the interval includes no difference.
- It does not test [CLAIM-863](CLAIM-863.md). A touch is not an audit, and the share of touches that read the claim is not measured.
- It does not say the upkeep is useless. It says where it is written, and that its placement inflates a measure the record used about itself.
