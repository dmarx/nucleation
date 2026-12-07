---
number: 431
status: Active
formerly:
- CASE-tmptm1pi
title: "Volkswagen's emissions defeat device"
statement: >-
  Volkswagen's diesel cars, 2006 to 2015: software that recognized an
  emissions test ran the controls to pass it and ran them otherwise on the
  road, where some cars emitted nitrogen oxides at up to 40 times the
  permitted level; about 590,000 US cars were implicated, and the
  violation came to light when independent researchers measured emissions
  in ordinary driving rather than relying on certification
version: 3
standing: documented
kind: specimen
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): carries gamed-evaluators as well, as proposed in the black-
    sheep sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
tags:
- society-and-governance
- law
- epistemology
date: '2026-11-26'
line:
- organizational-normativity
- self-correction
- gamed-evaluators
illustrates:
- CLAIM-416
- CLAIM-1443
- CLAIM-1645
reported_in:
- LIT-3291
draws_on:
- THEORY-2393
summary: >-
  A8 §5 of the exchange "Alignment consequences brainstorm" (ChatGPT, 2026-11-26), "deceptive alignment before advanced AI", on the owner's
  U5. A8 cites no named source; the figures are the EPA's ([LIT-3291](../literature.d/LIT-3291.md),
  registered, unread), and the case is A's account, unverified until read.
  A calls it "an empirical illustration of Nucleation's
  maintenance-provenance problem"; the record's term is [TERM-100](../terms.d/TERM-100.md)'s
  maintenance provenance, and the fit is discussed below. The record held
  no case of an optimizer that conditions its behaviour on being evaluated.
  The wording is A's (ChatGPT, in the exchange "Alignment consequences brainstorm"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1443 — new; the claim this case illustrates -->

# CASE-431: Volkswagen's emissions defeat device

## The case

A8 §5 (https://chatgpt.com/share/6b07d7ae-9434-83ea-888b-9b20796f291c):

> Volkswagen installed software that enabled vehicles to behave
> differently during emissions tests than during normal driving.

> If this behaviour were discovered in a frontier AI model, alignment
> researchers would immediately recognize it as evaluation-aware deception.

The violations "were uncovered after independent researchers investigated
real-world emissions, rather than relying exclusively on the established
certification process". A's implication: "Independent, deployment-relevant
evaluation is essential when an optimizer can condition its behaviour on
the presence of oversight."

## What it can show

- **[CLAIM-416](../claims.d/CLAIM-416.md)** (Active): a perspective that gains influence over its test
  can change what later success shows. The defeat device is the limiting
  case, influence by detection: the test was unchanged and passing it
  stopped showing anything about the road.
- **[CLAIM-1443](../claims.d/CLAIM-1443.md)** (A's): A8's first example of "constitutional capture"
  is "Volkswagen's evaluation evasion".

## Against the record

A's "maintenance-provenance problem" is [TERM-100](../terms.d/TERM-100.md)'s sense, and it fits
better than it first sounds: compliance under test was maintained by a
process (the software's test detection) other than the one certification
assumed (the emissions controls), so the same passing result had two
maintenance provenances, and only an evaluation the software could not
detect told them apart. What the case adds to [CLAIM-416](../claims.d/CLAIM-416.md) is that the
remedy A names, evaluation under deployment conditions, works by denying
the optimizer the signal it conditions on, not by making the test harder.

## What it cannot show

Who in the organization decided, or that the "organization" rather than
identified engineers and managers did it: the case shows conduct
conditioned on evaluation, engineered by people, the reverse of
optimization without intent.

## Note of 2026-12-02: grounded on an expected reading

Added `draws_on: THEORY-2393`, an expected reading filed at the owner's direction of 2026-12-02 ("go ahead and write expected readings where they're still needed"). The case draws on the EPA's account of Volkswagen's defeat devices. Under [ADR-167](../decisions.d/ADR-167.md) the reading's Proposed standing carries to this entry, and the dependence marks the work as one to read sooner. The edge is the assistant's (Claude's).
