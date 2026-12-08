---
status: Proposed
title: 'Alerting on SLOs, read, supports mobilization scaled by tolerance and horizon but not ranking by cost to the allowance'
statement: >-
  The SRE workbook's Alerting on SLOs (THEORY-tmpry50e) is evidence that
  an organization's alerting can be scaled by a tolerance (the objective)
  and a horizon (the window) rather than by the bare present error rate,
  since its recommended rules fire on a fixed share of the window's budget
  spent and set page or ticket by the burn rate; but it is not evidence
  that a small sustained discrepancy and a large brief one are ranked by
  what they cost the allowance, since its rules rank them by rate: 2% of
  the budget spent in an hour pages, 10% spent over three days only
  tickets
version: 1
form: evidence
grounds:
- THEORY-tmpry50e
concludes:
- CLAIM-1262
tags:
- software-engineering
- emotion-and-affect
date: '2026-12-08'
line:
- organizational-affect
works:
- governance-of-becoming
summary: >-
  A support judgement made when [LIT-3216](../literature.d/LIT-3216.md) was read for [CLAIM-1262](../claims.d/CLAIM-1262.md), which
  rests on it alone ([NOTE-tmpfkuhu](../notes.d/NOTE-tmpfkuhu.md)). The chapter carries the claim's first
  clause and its mechanism, and not its last clause as worded; the
  narrower wording it does carry is in the claim's dated note of
  2026-12-08. The claim's standing lives on [CLAIM-1262](../claims.d/CLAIM-1262.md). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmpry50e — Proposed or new; the reading and the claim it concludes -->

# ARG-tmppihgg: Alerting on SLOs, read, supports mobilization scaled by tolerance and horizon but not ranking by cost to the allowance

## The inference

[CLAIM-1262](../claims.d/CLAIM-1262.md) says corrective mobilization "can be scaled by its tolerance
and horizon rather than by the bare size of a discrepancy", that burn-rate
alerting "recruits response by how fast an error budget is being spent
relative to its window", and that "a small sustained discrepancy and a
large brief one are ranked by what they cost the allowance". The chapter
([THEORY-tmpry50e](../theory.d/THEORY-tmpry50e.md)) gives:

- the scaling: "Burn rate is how fast, relative to the SLO, the service
  consumes the error budget"; "Five percent of a 30-day error budget spend
  over one hour requires a burn rate of 36" (approach 4);
- the rejection of the bare discrepancy: a 10-minute threshold at the
  objective fires on "a 0.1% error rate for 10 minutes ... while consuming
  only 0.02% of the monthly error budget" (Table 5-1), and a duration
  clause misses "A series of 100% error spikes lasting 5 minutes every 10
  minutes ... despite consuming 35% of the error budget" (approach 3);
- recruitment by rate: "Multiple burn rates allow you to adjust the alert
  to give appropriate priority based on how quickly you have to respond"
  (approach 5); "alert quickly if the error rate is high; alert eventually
  if the error rate is low but sustained" (Table 5-7).

So the first two clauses of the claim are what the chapter recommends.

## Critical questions

- **Does the evidence show the last clause?** No, as worded. Whether an
  event alerts at all depends on what it costs: each rule fires on a fixed
  share of the budget (2%, 5%, 10%; Table 5-8). But which response it gets
  depends on how fast it spends, not on how much: the 10%-in-three-days
  rule is a ticket and the 2%-in-an-hour rule a page (Table 5-6). A large
  brief spend is ranked above a small sustained one that has cost more.
  The defensible wording: a sustained small discrepancy can recruit
  response that the same present rate would not by itself, once it has
  spent a set share of the allowance, and urgency is ranked by how soon the
  allowance would run out.
- **Is the evidence of the kind the claim needs?** Partly. The chapter is
  a recommendation from practice with arithmetic, not a report of how
  organizations in fact responded. It shows how the rules rank events, not
  that response follows the ranking.
- **Is "corrective mobilization" what the chapter describes?** Only in its
  narrowest sense: "pages and tickets are the only valid ways to get a
  human to take action" (footnote 2). The step to an organization's
  mobilization in general is the claim's own, in A's voice.
- **Does the chapter meet the claim's `defeated_if`?** No. Its rules do
  not rank as a threshold on the present error rate would; the budget and
  the window decide what fires.

## Verdict

The inference holds for the claim's first two clauses and its mechanism,
and fails for its last clause as worded. It supports a narrower claim,
stated in [CLAIM-1262](../claims.d/CLAIM-1262.md)'s dated note of 2026-12-08.
