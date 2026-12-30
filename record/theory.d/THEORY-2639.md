---
number: 2639
status: Proposed
formerly:
- THEORY-tmpry50e
promote_when: >-
  A second account of SLO alerting in practice, independent of Google's
  SRE books, that reports alerts stated as a share of an error budget
  spent within a window, at several burn rates, detecting the budget-
  threatening events with fewer non-actionable alerts than a threshold on
  the present error rate or a duration clause, and setting page or ticket
  by burn rate. The recommended numbers (2%, 5%, 10%) need not recur.
title: 'Alerting on the share of an error budget spent per window, at several burn rates, beats alerting on the present error rate'
short_label: "Alert on burn rate"
statement: >-
  Thurgood and colleagues hold that an SLO alert should notify a human for
  a significant event, one that consumes a large fraction of the error
  budget; that rules on the present error rate alone, or on its persisting
  for a set duration, alert on events that do not threaten the objective
  and miss ones that do; and that rules firing when a fixed share of the
  window's budget has been spent within each of several windows, and is
  still being spent over a shorter one, give good precision and recall,
  with the burn rate, how soon the budget would run out at the present
  rate, deciding whether the response is a page or a ticket
version: 1
warrant: empirical
defeated_if: >-
  A report from services run under such rules that the budget-share alerts
  page for events no one needed to act on, or miss budget-exhausting
  events, at least as often as a well-tuned threshold on the present error
  rate does; or that the page-or-ticket split by burn rate does not match
  which events needed a response before the next working day. Arithmetic
  on another example, or a service outside the chapter's stated scope (low
  traffic, extreme objectives), does not count.
tags:
- software-engineering
- operations-research
date: '2026-12-08'
source:
- LIT-3216
summary: >-
  Thurgood et al. (2018), read in [NOTE-2541](../notes.d/NOTE-2541.md). Proposed: guidance from
  Google's practice, argued by arithmetic on one 99.9%, 30-day example, with
  no data on how the rules performed. [CLAIM-1262](../claims.d/CLAIM-1262.md) grounds on the chapter;
  it supports that claim in a narrower form (ARG filed with this reading).
---

# THEORY-2639: Alerting on the share of an error budget spent per window, at several burn rates, beats alerting on the present error rate

Thurgood et al. (2018), [LIT-3216](../literature.d/LIT-3216.md), read in [NOTE-2541](../notes.d/NOTE-2541.md).

## The account

"Your goal is to be notified for a significant event: an event that
consumes a large fraction of the error budget" (Alerting Considerations).
"Burn rate is how fast, relative to the SLO, the service consumes the error
budget." Fixing a window and a share of the budget fixes the burn rate that
fires an alert, so the objective (the tolerance) and the window (the
horizon) set the threshold, not the bare error rate. Several such rules at
different windows sort what fires: "alert quickly if the error rate is
high; alert eventually if the error rate is low but sustained" (Table 5-7),
and "If an issue will exhaust the error budget within hours or a few days,
sending an active notification is appropriate. Otherwise, a ticket-based
notification to address the alert the next working day is more
appropriate." A short confirming window stops the alert once the spend
stops.

## Evidence

Worked arithmetic on a 99.9%, 30-day objective across six rules, each
judged on precision, recall, detection time and reset time; every figure
the NOTE quotes was recomputed. The comparative verdicts ("we have found",
"we believe") are from Google's practice; no alert counts, rates or
incidents are reported. What could have come out otherwise is the
practice, not the arithmetic: that is what `defeated_if` asks of.

## What it does not show

- That a larger total spend gets a more urgent response. It does not: 2%
  spent in an hour pages, 10% spent over three days only tickets. Urgency
  follows rate, admission follows cost.
- That the remaining budget enters the rule. No rule in the chapter uses
  it; "exhaust the error budget" is the whole window's budget at the
  present rate.
- That it holds at the extremes. The chapter itself says the 2% page can
  never fire at a 90% objective and that at 99.999% a full outage spends
  the budget in 26 seconds, and that low-traffic services need other
  remedies.
- Anything about organizations beyond the on-call response: the response
  the rules recruit is a page or a ticket (footnote 2).
