---
number: 1661
status: Active
formerly:
- CLAIM-tmpyogvn
title: 'One status shared by two objects can express only their agreement'
statement: >-
  Where two related objects are given one shared standing value drawn from
  a set S, the joint standings the representation can express are the
  diagonal of S × S, the pairs (s, s); so where the two standings can
  rightly differ, it cannot represent their disagreement without a further
  distinction, whereas separately kept standings can express any pair in S
  × S, less whatever constraints are declared between them
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  A representation with one shared standing value per pair of objects, and
  no other field, mark or relation that differs between them, which
  nonetheless lets a reader or a check recover two different standings for
  the two; or a showing that the construction's premise, one value
  assigned to both, does not describe the representations it is applied
  to, so that what is called a shared status is in fact two.
tags:
- design-rationale
- mathematics
- society-and-governance
date: '2026-12-02'
line:
- record-as-apparatus
- rightful-power
- formal-apparatus
works:
- organizational-origins-of-misalignment
summary: >-
  A67 §11.6.2 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), its Proposition 11.1,
  with A83 §2.2's generalization to satisfaction and welfare, preference
  and authorization, confidence and authority. A states it of Luria's
  modeling rule (separate schemes where two kinds of claim must be able to
  disagree), which [CLAIM-1429](CLAIM-1429.md)'s table holds as a mechanism; the record held
  the rule, not the construction under it. A calls it "an elementary
  construction": its use is as the demonstrated premise of
  [CLAIM-1605](CLAIM-1605.md)'s conflations, such as a temporary request against a
  standing authorization. The wording is A's (ChatGPT, at A67 and A83 of
  the exchange "Branch · Branch · Propose Executive Summaries"); adopting
  it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1429 CLAIM-1451 CLAIM-181 — Proposed; the claim holding Luria's modeling rule, the claim ADR-069 instances, and the standing objection -->

# CLAIM-1661: One status shared by two objects can express only their agreement

## The claim

A67 §11.6.2: "Let S denote the set of possible standing values. Suppose an
object and a recommendation derived from it are represented through one
shared status. The representation can express states of the form (s,s),
for s ∈ S. Its expressible standing combinations belong to the diagonal
of S × S." With separately maintained statuses, "The representation can
express elements of S × S, subject to any appropriately declared
constraints on their relationship." So "If a relevant circumstance
requires s₁ ≠ s₂, the single-status representation cannot express it
without employing an additional distinction."

"**Proposition 11.1. Where the standing of two related objects can
appropriately vary independently, representing them through one shared
standing value prevents the direct representation of consequential
disagreements between their statuses.**"

A's reading: "a schema can impose agreement between relationships that
the substantive activity requires to remain distinguishable."

The proof is the construction: the map S → S × S, s ↦ (s, s), has the
diagonal as its image, which for |S| ≥ 2 misses every pair with s₁ ≠ s₂.

## Where it reaches

A83 §2.2: "When two properties possess independently significant
conditions of evaluation, the apparatus should not force their values to
coincide. The same principle can motivate distinctions between
satisfaction and welfare, preference and authorization, confidence and
authority, detection and culpability, or productive success and
legitimate governance."

Each of [CLAIM-1605](CLAIM-1605.md)'s merges is of this form at the scale of one user's
memory: a "prior instruction" recorded with one standing cannot say that
the user meant it as a temporary request and not a standing
authorization. The construction is the formal step under that claim's
organizational one.

## Instances in the record

- **NOTE and LIT.** The record keeps how deeply a work was read (the
  NOTE's status) apart from the work's standing (the LIT's). luria.yaml's
  note-statuses blurb: "The two disagree in every direction: a
  foundational paper can carry a `Skimmed` note, and a paper in the attic
  can carry a `Read` one".
- **[ADR-069](../decisions.d/ADR-069.md)** is the second half of the construction, the declared
  constraint. Of the off-diagonal pairs the split makes expressible, it
  rules three out (a Read note on a LIT marked Unavailable, Unfetched or
  Deferred) and leaves the rest, Skimmed on any LIT included. What it may
  forbid is fixed by what the vocabularies define, not by agreement.

## What it does not say

- **Which standings must be kept apart.** The proposition is conditional
  on two standings that can rightly differ; whether a given pair can is
  the substantive question. [CLAIM-181](CLAIM-181.md) is the standing caution: a grammar
  fixed early forces a move that fits none of its categories into one, so
  a split drawn too soon has its own cost.
- **That splitting suffices.** A split makes disagreement expressible. It
  does not make it consequential, which is [CLAIM-1451](CLAIM-1451.md)'s further step, nor
  legible to anyone, which is [CLAIM-523](CLAIM-523.md)'s first achievement.
- **That a shared status is always a defect.** Where two standings cannot
  rightly differ, sharing one value states a true constraint.
