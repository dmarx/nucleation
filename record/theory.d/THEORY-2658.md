---
number: 2658
status: Proposed
formerly:
- THEORY-tmpq7q01
promote_when: >-
  A reading of the published article, or a replication on another state's
  records, that finds people held in per-diem private prisons serving
  longer than comparable people in public ones, with no lower recidivism,
  and more conduct violations recorded against them in the private
  facilities.
title: 'Per-diem private prisons in Mississippi held people about 90 days longer with no lower recidivism, along with more of the conduct violations they cite'
short_label: "Per-diem prolongs prison"
statement: >-
  Mukherjee finds, from private prison capacity shocks in Mississippi
  between 1996 and 2004, that people assigned to private prisons served 4
  to 7 percent more of their sentences (90 days, or 4.8 percent, in the
  published version), eroding about half the savings of contracting, with
  no detectable change in recidivism; that they were more likely to be
  cited for conduct violations, which the private prison gives and the
  state Parole Board weighs in release, while the cause of the higher rate
  (the operator's incentive, harsher conditions or fuller reporting) is
  not settled; and that the per-diem contract gives the operator a
  motive to lengthen stays that the incomplete-contracting account of
  Hart, Shleifer and Vishny leaves out
version: 1
warrant: empirical
defeated_if: >-
  A reanalysis or replication with the same kind of quasi-random
  assignment that finds no difference in time served between private and
  public prisons, or one that finds the difference in conduct violations
  disappears once the facility's conditions and reporting are held fixed
  while the gap in time served remains, so that the violations are not
  the route.
tags:
- economics
- society-and-governance
- law
date: '2026-12-11'
source:
- LIT-3972
corroborates:
- CLAIM-1692
bears_on:
- QUESTION-617
summary: >-
  Mukherjee (2021), [LIT-3972](../literature.d/LIT-3972.md), read in part in [NOTE-2559](../notes.d/NOTE-2559.md) from the
  author's 2019 working-paper version, with the published abstract
  checked. Empirical: a natural experiment for the time served and
  recidivism, an association with an inmate fixed-effects panel for the
  violations. It does not show that the operator's incentive, rather than
  conditions or reporting, produces the violations, nor how a violation
  moves a release date.
---
<!-- pattern-ok-file: retired-citations CASE-496, ARG-316 — Proposed, Rejected or new; the case, readings and arguments filed or noted by the lead's run of 2026-12-11 -->


# THEORY-2658: Per-diem private prisons in Mississippi held people about 90 days longer with no lower recidivism, along with more of the conduct violations they cite

## Source

Mukherjee (2021), [LIT-3972](../literature.d/LIT-3972.md), read in [NOTE-2559](../notes.d/NOTE-2559.md) in the
working-paper version "Does Prison Privatization Distort Justice?".

## What was actually shown

Mississippi opened and closed private prison beds in steps; people
admitted around a step were sent to private or public prisons by
capacity. Comparing them, by event window and by an instrument (the
change in private capacity over a sentence), private assignment raised the
fraction of sentence served by about 4 percent (OLS about 7), 60 to 90
days for the average inmate; the published abstract gives "90 additional
days" and "4.8 percent of the average sentence". Recidivism within three
years did not change detectably, with a wide interval. At $50 a bed-day,
60 extra days cost about $3,000 a sentence, "about half the projected cost
saving". Infraction rates were 47 percent in private and 18 percent in
public prisons; controlling for covariates, 15 percent more likely; within
the same inmate, 0.015 more a month in private custody. Any of these could
have come out the other way.

## The account

The per-diem contract pays the operator for each occupied bed-day, so it
gains from a longer stay and does not bear the cost of recidivism. In the
model, holding someone past the state's optimum costs effort to hide, "for
example ... distributing excessive infractions that delay an inmate's
release", and the optimal distortion is positive whenever the per-diem
exceeds the daily cost. The author reads the infraction gap as the
mechanism and proposes state review of infractions, firmer citing rules,
and pay-for-performance contracts.

## What it does not show

- That the operator's incentive produces the violations. The author names
  harsher conditions and better or more accurate reporting as rivals, and
  the data do not separate them.
- How a violation becomes days. The paper names the Parole Board, but
  parole is 1 to 2 percent of releases in its Table I; the infraction
  data begin in 2000, so the mechanism is not instrumented.
- Who hears a charge inside a private prison, or whether the state
  reviews it. The paper says only that infractions are given by the
  prison and nearly all recorded guilty.

## Bearing

Independent evidence for [CLAIM-1692](../claims.d/CLAIM-1692.md) (`corroborates`): a provider paid
by use whose use grew by about 90 days a sentence while the need, measured
by recidivism, did not change. It bears on [QUESTION-617](../questions.d/QUESTION-617.md) (`bears_on`)
through the paper's design remedies. On [CLAIM-1334](../claims.d/CLAIM-1334.md), through
[CASE-496](../cases.d/CASE-496.md) and [ARG-316](../arguments.d/ARG-316.md), see their dated notes: the step is
half settled, and no edge is written.
