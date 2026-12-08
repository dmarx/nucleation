---
status: Read
paper: LIT-3216
title: 'Thurgood et al. — SLO alerting that fires on the share of an error budget spent and sets urgency by burn rate'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from the web edition at sre.google (chapter 5 of The Site
    Reliability Workbook, CC BY-NC-ND 4.0), fetched 2026-12-08 and
    extracted to text: the introduction, Alerting Considerations, the six
    approaches of Ways to Alert on Significant Events, Low-Traffic Services
    and Error Budget Alerting, Extreme Availability Goals, Alerting at
    Scale, the Conclusion and the six footnotes. The figures were not seen
    (the extraction keeps their captions only); the chapter's formulas
    survive as text in flattened form and were reconstructed from the
    surrounding prose. Every figure the note quotes was recomputed with
    `python3 -I`. Read for CLAIM-1262, which rests on the chapter alone.
    No email address was sent to any service (ADR-008).
date: '2026-12-08'
summary: >-
  A practitioner chapter. It defines a significant event as one "that
  consumes a large fraction of the error budget", and works through six
  alerting rules to recommend multiwindow, multi-burn-rate alerts: each
  fires when a fixed share of the window's budget (2% in an hour, 5% in six
  hours, 10% in three days) has been spent and is still being spent, and
  the burn rate decides page or ticket, by how soon the budget would run
  out. Admission is by cost to the allowance; urgency is by rate, not by
  total cost.
---

# NOTE-tmpfkuhu: Thurgood et al. — SLO alerting that fires on the share of an error budget spent and sets urgency by burn rate

## Contribution

The chapter turns a service level objective (SLO) into alerting rules, so
that an on-call engineer is notified "for a significant event: an event
that consumes a large fraction of the error budget" (Alerting
Considerations). It rejects rules on the present error rate alone, and
rules that merely require it to persist, and recommends rules stated as a
share of the budget spent within a window, at several burn rates, with a
short window confirming the spend is still going on. It is guidance from
Google's practice, not a study: the chapter reports no data on how the
rules performed.

## Key insight

A rule on the error rate scaled by the objective and the window. "Burn
rate is how fast, relative to the SLO, the service consumes the error
budget" (approach 4). Fixing a window and a share of the budget fixes the
burn rate that fires: "Five percent of a 30-day error budget spend over
one hour requires a burn rate of 36" (36 × 1/720 = 5%, checked). Several
such rules at different windows then sort what fires by how fast it spends:
"alert quickly if the error rate is high; alert eventually if the error
rate is low but sustained" (Table 5-7).

## Assumptions

- A request-driven service whose SLI is a ratio of good events to total
  events; "error budgets" and "error rates" are taken to apply to any SLI
  of that kind (Ways to Alert).
- Enough traffic for a short window's rate to mean something. The chapter
  says the recommended approach "works well when a sufficiently high rate
  of incoming requests provides a meaningful signal" and needs altering
  otherwise (Low-Traffic Services).
- An objective that is neither very low nor very high (Extreme
  Availability Goals), and a 30-day window in every worked number.
- Pages and tickets as the only response the rules recruit: "pages and
  tickets are the only valid ways to get a human to take action"
  (footnote 2).

## Key results

- **The goal** (Alerting Considerations): "Your goal is to be notified for
  a significant event: an event that consumes a large fraction of the
  error budget." Four criteria: precision, recall, detection time, reset
  time.
- **Approach 1, error rate ≥ SLO over 10 minutes**: rejected for precision.
  "A 0.1% error rate for 10 minutes would alert, while consuming only 0.02%
  of the monthly error budget" (Table 5-1; 10/43,200 = 0.023%, checked);
  "you could receive up to 144 alerts per day every day, not act upon any
  alerts, and still meet the SLO."
- **Approach 2, a 36-hour window**: better precision, "Very poor reset
  time" (Table 5-2).
- **Approach 3, a duration clause**: rejected. "Because the duration does
  not scale with the severity of the incident, a 100% outage alerts after
  one hour, the same detection time as a 0.2% outage" (Table 5-3). "A series
  of 100% error spikes lasting 5 minutes every 10 minutes never triggers an
  alert, despite consuming 35% of the error budget."
- **Approach 4, one burn rate**: the definition above; Table 5-4 gives time
  to exhaustion (burn rate 1, 30 days; 2, 15 days; 10, 3 days; 1,000, 43
  minutes; all checked as 720 h divided by the rate). Its weakness is
  recall: "A 35x burn rate never alerts, but consumes all of the 30-day
  error budget in 20.5 hours" (Table 5-5; 720/35 = 20.6 h, checked).
- **Approach 5, multiple burn rates** (Table 5-6): "2% budget consumption
  in one hour and 5% budget consumption in six hours as reasonable starting
  numbers for paging, and 10% budget consumption in three days as a good
  baseline for ticket alerts", burn rates 14.4, 6 and 1 (14.4/720 = 2%,
  36/720 = 5%, 72/720 = 10%, checked). The rationale: "Multiple burn rates
  allow you to adjust the alert to give appropriate priority based on how
  quickly you have to respond. If an issue will exhaust the error budget
  within hours or a few days, sending an active notification is
  appropriate. Otherwise, a ticket-based notification to address the alert
  the next working day is more appropriate." A slow spend is called
  significant but not urgent: "since the rate of budget consumption
  provides adequate time to address the event, you don’t need to page
  someone."
- **Approach 6, multiwindow, multi-burn-rate** (Table 5-8): each rule
  pairs a long window with a short one, 1/12 its length, so as "to notify
  us only when we’re still actively burning through the budget". Recommended
  as "the most appropriate approach to defending your application’s SLOs"
  (Conclusion). Its stated virtue: "A flexible alerting framework that
  allows you to control the type of alert according to the severity of the
  incident and the requirements of the organization" (Table 5-9).
- **Where the scaling fails** (Extreme Availability Goals): at a 90%
  objective a 100% outage spends "only 1.4% of the budget in that hour", so
  the 2% page "could never fire" (10/720 = 1.39%, checked); at 99.999% a
  100% outage "would exhaust its budget in 26 seconds" (25.9 s, checked),
  so "The only way to defend this level of reliability is to design the
  system so that the chance of a 100% outage is extremely low."
- **Uniform parameters** (Alerting at Scale): "we strongly advise against
  specifying the alert window and burn rate parameters independently for
  each service"; tolerances are set by grouping request types into a few
  availability buckets (Table 5-10).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | A significant event is one that spends a large share of the error budget | definitional | Alerting Considerations |
| C2 | Rules on the bare present error rate, or on its persistence, alert badly: too often, or not for spends that matter | moderate | worked arithmetic, Tables 5-1 to 5-3 |
| C3 | Several burn rates over several windows give good precision and recall, and set page or ticket by how soon the budget would run out | moderate | worked arithmetic and the authors' practice; no data |
| C4 | Multiwindow, multi-burn-rate alerting is in most cases the most appropriate | weak to moderate | "we believe", from Google's practice; no comparison reported |

## Concepts

- **Error budget**: "the number of allowed bad events" over the SLO window
  (Ways to Alert).
- **Burn rate**: "how fast, relative to the SLO, the service consumes the
  error budget"; 1 spends exactly the budget over the window.
- **Significant event**: one that consumes a large fraction of the budget.
- **Page** and **ticket**: the two notification types; a page asks for
  response now, a ticket "the next working day".

## Connections

The chapter builds on the error-budget chapter of the first SRE book
(chapter 4 there, cited in approach 4) and on the workbook's Implementing
SLOs chapter for SLIs as ratios. Canarying Releases is cited for services
with very high objectives.

## Bearing on the record

- **[CLAIM-1262](../claims.d/CLAIM-1262.md)** (grounded on this chapter alone): supported in a narrower
  form; see its dated note of 2026-12-08 and the argument filed with this
  reading. What the chapter supports: alerting is scaled by tolerance and
  horizon rather than by the bare present error rate (C2, C3; the 0.02%
  and 35% examples), and the type of response is set by how fast the
  budget is spent. What it does not support: ranking a small sustained
  discrepancy and a large brief one "by what they cost the allowance".
  Whether either alerts at all depends on cost (a fixed share of the
  budget per window), but which gets the more urgent response depends on
  the rate: 2% spent in one hour pages, 10% spent over three days only
  tickets. The cheaper, faster spend is ranked first. The claim's own gap
  fill (that the rules do not use the remaining budget) is borne out: no
  rule in the chapter mentions it, and "exhaust the error budget" is
  always the whole window's budget at the present rate.
- **[CLAIM-1262](../claims.d/CLAIM-1262.md)'s "corrective mobilization"** is, in the chapter, a
  notification to a human, page or ticket (footnote 2). Its "the
  requirements of the organization" (Table 5-9) is the nearest the chapter
  comes to the organizational reading, which is the claim's own.
- The reading is filed as [THEORY-tmpry50e](../theory.d/THEORY-tmpry50e.md), Proposed; the support judgement on [CLAIM-1262](../claims.d/CLAIM-1262.md) as [ARG-tmppihgg](../arguments.d/ARG-tmppihgg.md).

## Limitations

- No data. Precision, recall and the recommended numbers are argued from
  arithmetic on a single 99.9%, 30-day example and asserted from practice
  ("We have found", "we believe").
- A slip in the low-traffic example: a single failure in ten requests an
  hour is "an hourly error rate of 10%", which "constitutes a 1,000x burn
  rate" for a 99.9% objective. It is a 100x burn rate (0.1/0.001); the
  chapter's "13.9% of the 30-day error budget" matches 100x for one hour
  (100/720, checked), not 1,000x.
- The figures could not be read from the extracted text; nothing in this
  note depends on them.

## Open questions

- Whether organizations using these rules in fact respond in the order the
  rules rank, and whether the error-budget policy (Appendix B of the
  workbook, [LIT-3260](../literature.d/LIT-3260.md)) is where the remaining budget enters, as [CLAIM-1262](../claims.d/CLAIM-1262.md)'s
  gap fill supposes.
