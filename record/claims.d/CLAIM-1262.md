---
number: 1262
status: Active
status_note: >-
  On 2026-12-08: Its ground [LIT-3216](../literature.d/LIT-3216.md) is read ([NOTE-tmpfkuhu](../notes.d/NOTE-tmpfkuhu.md)). The
  chapter bears out the narrowed statement: an alert fires on a set
  share of the budget spent per window, and its urgency, page or
  ticket, follows the rate. The step from a page or ticket to an
  organization's corrective mobilization in general is the claim's
  own.
formerly:
- CLAIM-tmpcet1g
title: 'Mobilization scaled by tolerance and horizon'
statement: >-
  An organization's corrective mobilization can be scaled by its
  tolerance and horizon rather than by the bare size of a discrepancy:
  burn-rate alerting admits a discrepancy for response once it has
  spent a set share of an error budget within a window, so that a
  small sustained discrepancy can recruit response its present size
  alone would not, and it ranks the urgency of response by how soon
  the budget would run out at the present rate
version: 2
history:
- version: 2
  date: '2026-12-08'
  note: >-
    Narrowed on the reading of LIT-3216 (NOTE-tmpfkuhu, ARG-tmppihgg),
    at the owner's word of 2026-12-08 after the promotion review of
    that day: the chapter does not rank a small sustained discrepancy
    and a large brief one by what they cost the allowance. Cost
    decides whether a discrepancy alerts at all, and rate decides how
    urgently (Tables 5-6 to 5-8). The statement now says so.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the record's account of organizational affect already
  makes mobilization relative to a maintained tolerance over a horizon, so
  that the claim restates CLAIM-552 and TERM-017; or that burn-rate
  alerting, as practiced, ranks discrepancies exactly as a threshold on
  the present error rate would, the budget and window adding nothing to
  which events recruit response.
tags:
- emotion-and-affect
- software-engineering
date: '2026-11-24'
line:
- organizational-affect
works:
- governance-of-becoming
complements:
- CLAIM-552
uses:
- TERM-017
grounds:
- LIT-3216
summary: >-
  A34 §5 of the exchange "Memes, Contracts, and Systemic Normativity"
  (ChatGPT, 2026-11-24): burn-rate alerting as "an engineering realization
  of concern-relative appraisal", which "suggests a useful refinement to
  our account of organizational affect". The gap fill narrows A34's
  "projected exhaustion" to what burn-rate alerts compute. The wording is
  A's (ChatGPT, in the exchange "Memes, Contracts, and Systemic
  Normativity"); adopting it is the owner's call.
---

# CLAIM-1262: Mobilization scaled by tolerance and horizon

## The claim

A34 §5 defines the burn rate as the observed error fraction over the
permitted one, b_t = e_t / e*. "A
burn rate of 1 means that the service would exactly consume its error
budget over the full objective window if the rate persisted." It then
says: "Corrective mobilization need not depend only on present
discrepancy. It can depend upon projected exhaustion of the
organization's capacity to tolerate that discrepancy." And: "An alert is
not necessarily an emotion. But the broader alerting-and-response
organization can exhibit several functional properties of affective
regulation: appraisal, action readiness, claimed precedence, persistence,
suspension and recovery."

A34's table, for a 30-day window and uniform traffic, was checked with
`python3 -I`: 720 hours divided by the burn rate gives 720, 360, 72, 24
and 1 hours for burn rates 1, 2, 10, 30 and 720, which are A34's 30 days,
15 days, 3 days, 24 hours and 1 hour.

## Gap filled: what a burn-rate alert computes

A burn rate is the present error rate divided by the allowed one, so on
its own it is a rescaled present discrepancy. What makes the alerts the
workbook describes ([LIT-3216](../literature.d/LIT-3216.md)) more than a threshold on the present
rate is that the scale and the windows are set by the maintained demand:
the objective fixes \(e^*\), the window fixes the horizon, and an alert
fires on the share of the whole window's budget spent within a short
window. At a burn rate of 14.4 for one hour, a 30-day budget loses 14.4 ×
1/720 = 2% (checked with `python3 -I`); the workbook's Table 5-6 pairs "2% 1 hour 14.4 Page" (checked against the web edition on 2026-11-24). That is appraisal relative to a
tolerance and a horizon, which is the claim.

"projected exhaustion" in A34's stronger sense, time to exhaust the budget
that remains, needs the remaining budget in the rule. A burn-rate alert
of the kind just described does not use it: two services at the same
burn rate alert alike whatever budget each has left. The claim is
therefore stated in the weaker sense; a policy that conditions on the
remaining budget, such as an error-budget policy that freezes releases on
exhaustion, is where the stronger sense would be found. The section is
the assistant's (Claude, in this session); adopting it is the owner's
call.

## Standing

Proposed, in A's voice. Its affect side is an analogy A34 itself hedges;
it complements [CLAIM-552](CLAIM-552.md), whose tolerances are a perspective's criteria
for conferring influence, by adding the horizon over which a tolerance is
spent. That error budgets regulate precedence between competing concerns
was introduced earlier in the exchange (A16) and is filed by another
group.

## Note of 2026-11-28: the exchange "Hyper Palatable Foods Explained", U4–A5

A5 §7 (ChatGPT, 2026-11-28) cites this claim correctly, burn-rate alerting as "a service can detect a threat to its maintained performance requirements, recruit resources and initiate corrective action. No human being need be aware of the incident for the response to occur", in a table pairing hunger with an organization's (metabolic deficit with resource shortage, reflex with automated incident response, hyper-palatable stimulus with "External stimulus disproportionately recruiting organizational resources"). It then asks "whether an external actor could learn to produce stimuli that disproportionately recruit the organization's resources by exploiting those same regulatory pathways", filed as [CLAIM-1465](CLAIM-1465.md). An analogy; no change.

## Note of 2026-12-08: Thurgood et al., Alerting on SLOs, read

[LIT-3216](../literature.d/LIT-3216.md) was read in full ([NOTE-tmpfkuhu](../notes.d/NOTE-tmpfkuhu.md), [THEORY-tmpry50e](../theory.d/THEORY-tmpry50e.md)); the support
judgement is [ARG-tmppihgg](../arguments.d/ARG-tmppihgg.md). The chapter supports the claim in a narrower
form.

**What it supports.** Its rules are scaled by the objective and the window,
not by the bare error rate: "Burn rate is how fast, relative to the SLO,
the service consumes the error budget", and "Five percent of a 30-day error
budget spend over one hour requires a burn rate of 36" (approach 4). It
rejects the bare discrepancy explicitly: a threshold at the objective
fires on "A 0.1% error rate for 10 minutes ... while consuming only 0.02%
of the monthly error budget" (Table 5-1). And it recruits response by
rate: "Multiple burn rates allow you to adjust the alert to give
appropriate priority based on how quickly you have to respond. If an issue
will exhaust the error budget within hours or a few days, sending an
active notification is appropriate. Otherwise, a ticket-based notification
to address the alert the next working day is more appropriate" (approach
5). The gap fill above is borne out: no rule uses the remaining budget.

**What it does not support.** That a small sustained discrepancy and a
large brief one "are ranked by what they cost the allowance". Cost decides
whether an event alerts at all (a fixed share per window: 2% in an hour,
5% in six hours, 10% in three days; Table 5-8); rate decides how urgently:
the first two page, the third only tickets. A large brief spend of 2% is
ranked above a sustained one of 10%. The chapter's own summary: "alert
quickly if the error rate is high; alert eventually if the error rate is
low but sustained" (Table 5-7).

**The narrower wording the chapter carries**: corrective mobilization can
be scaled by tolerance and horizon rather than by the bare size of a
discrepancy: burn-rate alerting admits a discrepancy for response once it
has spent a set share of the allowance within a window, so that a small
sustained discrepancy can recruit response that its present size alone
would not, and it ranks urgency by how soon the allowance would run out at
the present rate. "Corrective mobilization" is, in the chapter, a page or a
ticket ("pages and tickets are the only valid ways to get a human to take
action", footnote 2); the organizational reading is A's.

The status and statement are unchanged; rewording is the owner's call.
The chapter does not meet `defeated_if`. Its limits (low-traffic services,
extreme objectives) are in the NOTE.
