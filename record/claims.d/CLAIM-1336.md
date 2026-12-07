---
number: 1336
status: Active
formerly:
- CLAIM-tmpxl4mg
title: 'Tolerances are not normative constraints'
statement: >-
  A performance tolerance and a normative constraint do different work: an
  error budget permits a specified rate of service variation and allocates
  corrective effort by it, while a right determines what conduct is
  permissible toward each holder and may require remedy for an isolated
  violation, so a statistical tolerance for failures does not make any
  failure within it acceptable
version: 3
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that a procedure designed under an accepted error rate cannot
  also owe remedy to each person it wrongly decides against, so that
  pricing error in the design of a procedure, as Mathews v. Eldridge does,
  is already a license for the errors within the tolerance; or a practice
  in which a right is coherently held as a rate, its holders having no
  claim to remedy for a violation that falls within an agreed fraction.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): complements CLAIM-741, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
tags:
- ethics
- society-and-governance
- software-engineering
date: '2026-11-24'
line:
- rightful-power
- organizational-normativity
complements:
- CLAIM-348
- CLAIM-1293
- CLAIM-741
grounds:
- LIT-3256
summary: >-
  A36 §20 of the exchange "Memes, Contracts, and Systemic Normativity"
  (ChatGPT, 2026-11-24), "Error budgets—and their moral limits": "A
  constitutionally protected right is not simply an availability target."
  The gap fill narrows its table, since US procedural law itself prices
  error rates in rights determinations. The wording is A's (ChatGPT, in
  the exchange "Memes, Contracts, and Systemic Normativity"); adopting it
  is the owner's call.
---
<!-- inactive-ok-file: CLAIM-741 — not in force; named in the line-hygiene history note as relation targets -->

<!-- inactive-ok-file: LIT-3256 — Proposed, Deferred or new; filed or registered with the exchange 'Memes, Contracts, and Systemic Normativity', cited whatever their standing -->

# CLAIM-1336: Tolerances are not normative constraints

## The claim

A36 §20: "Error budgets are valuable in SRE because reliability and
innovation compete for finite resources." "But the analogy has an
essential limitation. A constitutionally protected right is not simply an
availability target. An agency might reasonably establish a service
objective for processing applications within a specified time. That does
not imply a corresponding entitlement to violate a fraction of applicants'
rights." Its table:

| Performance tolerance | Normative constraint |
|---|---|
| Permits specified service variation | Determines what conduct is permissible |
| Can support statistical evaluation | May protect particular individuals |
| Can trigger reprioritization | May require remedy even for isolated violations |
| Can be negotiated within delegated authority | May not be waivable by the institution being evaluated |

"A statistical tolerance can help allocate corrective resources without
establishing that every failure within that tolerance is morally or
legally acceptable." A36 offers this as "an important contribution of the
normative portion of our framework to SRE itself".

## What it adds to the record

[CLAIM-348](CLAIM-348.md) holds that a description adequate for an institution's
aggregate performance can merge states its members' claims must
distinguish. This claim is the decision-side counterpart: a tolerance set
on the aggregate allocates effort and does not settle what is owed to the
person in the merged state.

## Gap filled: the law prices error too

The table puts "Can support statistical evaluation" on one side only. US
procedural due process does not. Mathews v. Eldridge ([LIT-3256](../literature.d/LIT-3256.md))
weighs, among three factors, "the risk of an erroneous deprivation of such
interest through the procedures used, and probable value, if any, of
additional procedural safeguards" (syllabus, checked on the LII page on
2026-11-24). How much procedure a right gets is set partly by an accepted
rate of error. So the distinction cannot be that rights admit no
tolerance. What survives is narrower: an error rate can justify how much
procedure to provide, and cannot by itself license an identified wrong
decision or extinguish the claim to have it corrected. The claim is
stated in that narrower form, "does not make any failure within it
acceptable", and the first defeater asks whether even that holds. The
section is the assistant's (Claude, in this session); adopting it is the
owner's call.

## Standing

Proposed, in A's voice, narrowed by the gap fill.

## Note of 2026-11-24: what it says of the owner's service-level agreements, the closing pass

<!-- inactive-ok-file: CLAIM-1267 TERM-174 — Proposed; filed from the same exchange -->

The owner's U14 ([CLAIM-1293](CLAIM-1293.md)) proposed that contracts such as
service-level agreements can operationalize standing through their
prioritization structure, and its second part ([CLAIM-1267](CLAIM-1267.md)) set moral
duties aside. This claim marks what such an operationalization is not:
an error budget allocates corrective effort over a tolerance and does not
settle what is owed to the party in a failure. The two complement each
other. Operational standing ([TERM-174](../terms.d/TERM-174.md)) is the first column of A36's
table, not the second. The wording is the assistant's (Claude, in this
session); adopting it is the owner's call.
