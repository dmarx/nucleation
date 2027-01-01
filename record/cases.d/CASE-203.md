---
number: 203
status: Proposed
formerly:
- CASE-tmp4op8y
title: 'US fire reporting of cancelled dispatches'
short_label: "Cancelled dispatches"
statement: >-
  The U.S. fire incident reporting guidance on cancelled dispatches, 2023:
  units assigned, arrived and turned back are recorded, while a call a
  department could not answer for lack of resources is not an incident at
  all, so the data omit the failures that most concern readiness
version: 2
standing: documented
kind: specimen
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line-hygiene pilot of 2026-12-02 (ADR-162): bears on
    QUESTION-395, as proposed in the black-sheep section of the
    readiness executive summary, rechecked and checked against ADR-085.
    No other change.
tags:
- society-and-governance
- operations-research
- agency
date: '2026-11-04'
line:
- readiness
illustrates:
- CLAIM-296
bears_on:
- QUESTION-395
summary: >-
  Filed at the owner's request on 2026-11-04, to account for what the
  reading of the U.S. Fire Administration's NFIRS coding guidance
  ([LIT-2084](../literature.d/LIT-2084.md), read in [NOTE-1573](../notes.d/NOTE-1573.md)) surfaced and the record lacked. The
  National Fire Incident Reporting System records, for each incident,
  every unit assigned, whether it arrived, and whether it was cancelled en
  route; but a call the department knew of and could not answer for lack
  of resources is not an NFIRS incident, and recording it in a separate
  database is recommended, not required. So the national incident data
  carry committed but unused capacity and leave out unmet demand. The
  record's second fire-service case, beside [CASE-135](CASE-135.md). The wording is the
  filer's; adopting it is the owner's call.
reported_in:
- LIT-2084
- NOTE-1573
---

# CASE-203: US fire reporting of cancelled dispatches

## The case

The U.S. Fire Administration's NFIRSGram "Dispatched and Canceled en
Route", posted 19 June 2023 ([LIT-2084](../literature.d/LIT-2084.md), read in full in [NOTE-1573](../notes.d/NOTE-1573.md)), is
coding guidance for the National Fire Incident Reporting System (NFIRS).
It fixes what the incident data can and cannot carry.

**What is recorded.**

- An incident is coded 611 only when no one arrives: "This incident type
  should only be used when the fire department is dispatched to an
  incident but does not arrive on the scene because they were canceled
  prior to arrival."
- Units turned back from an incident that others reached are recorded
  unit by unit: "The use of the Apparatus/Personnel Modules can show what
  resources were available, even though they never arrived on scene."
- In the Basic Module, Section G1, "all apparatus and personnel that were
  assigned to the incident for the reporting fire department should be
  recorded regardless of whether they arrived or were canceled before
  arrival."
- In the page's second scenario, a department sends four units "Based on
  information provided by dispatch"; the engine finds a false alarm, and
  "The fire department cancels the tanker/tender and the rescue vehicle
  before their arrival on scene." A department can also track
  cancellations of its mutual aid: "The fire department can analyze how
  often they were canceled en route to other districts using the results
  from this field."

**What is not.** "It is not an NFIRS incident if: Your resources were not
dispatched and did not leave the station. The fire department was not
aware of the call. The fire department was aware of the call but did not
have resources to respond." And: "While these situations are not
reportable in NFIRS, it is recommended the fire department record them
outside of NFIRS in a separate database."

Held fixed: the page is a coding rule. It says nothing about how often
any of these happen, and nothing about whether departments keep the
separate record it recommends.

## What it shows

- **A reporting system that sees committed capacity and not unmet
  demand.** Within an incident, NFIRS distinguishes what was assigned,
  what arrived and what was turned back, a reporting-level form of
  [CLAIM-296](../claims.d/CLAIM-296.md)'s distinctions between what a system has and what it deploys.
  The failure of deployment for want of a resource, the one outcome that
  most directly measures readiness, is the case the system defines out:
  it has no incident to attach to.
- **Under-representation by construction, not by error.** An analysis of
  NFIRS data alone would find dispatched-but-unused units, which can read
  as surplus, and would not find the calls nobody answered, which read as
  nothing. Only a record the guidance recommends, and does not require,
  would show them. Whether the omission matters in practice depends on how
  many departments keep that record, which the page does not say.
- **Cancellation is recorded as an event, not as a value.** A cancelled
  unit's record says it was assigned and turned back. It does not say
  what its dispatch was worth under the uncertainty at the time; that is
  the question of A's case of provisional dispatch ([CASE-213](CASE-213.md)).

## What it does not show

- That any department lacks resources to respond, or how often, or with
  what consequence.
- That NFIRS data have been used to cut capacity. The link to A's
  proposition, that measuring a capability by observed use can destroy it,
  is the filer's and A's, not the page's.
- A heavy rescue squad. The pasted bibliography's running example is not
  in the page, whose cancelled units are a tanker/tender and a rescue
  vehicle.
- Anything about NFIRS's successor system, which the page does not
  mention and the reading did not check.
- `standing: documented` is the guidance's: the rules are as stated on
  the page as fetched on 2026-11-04.

The wording is the filer's. Adopting it is the owner's call.
