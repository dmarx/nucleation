---
number: 646
status: Active
formerly:
- CLAIM-tmp2u6bs
title: 'Peak thresholds do not fix cumulative costs'
statement: >-
  Peak-capacity thresholds do not fix cumulative transition costs: two
  systems can have the same threshold between every pair of configurations,
  and so the same hierarchy of budgeted classes, while the least cumulative
  cost of a transition differs between them by any factor
version: 4
history:
- version: 2
  date: '2026-11-23'
  note: >-
    Joins the work governance-of-possibility (ADR-144) at its
    membership pass of 2026-11-23, under ADR-104's rule: the revised
    manuscript in scratch/manuscripts/governance-of-possibility/ states
    its proposition or uses it as a step, in §9.10. No other change.
- version: 3
  date: '2026-11-25'
  note: >-
    Joins the work atlas (ADR-149): the hyperarticle atlas v0.3
    states its proposition without citing it, in scope 05. No other
    change.
- version: 4
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the construction: a pair of configurations in CASE-236
  whose peak threshold differs between the chain and the complete graph,
  or a least cumulative cost from 0 to n other than n in the chain and 1
  in the complete graph. Also defeated as a claim of its own if an entry
  already states that a system's peak thresholds leave its cumulative
  costs undetermined; CLAIM-571 says only that a cumulative path costs its
  integral and not its peak, and CLAIM-581 that additive costs give no
  equivalence, neither that agreement in every peak threshold leaves the
  cumulative costs free. CLAIM-581's note of 2026-11-05 on replicating
  tiles observes that "a threshold on peak alone does not price the
  transition", from two protocols at similar peaks; that is an
  observation in a note, without a construction, and corroborates this.
tags:
- mathematics
- operations-research
date: '2026-11-12'
line:
- realizability
- formal-apparatus
grounds:
- CASE-236
summary: >-
  A's proposal, from the exchange "Identify Synthesis Opportunities"
  (2026-11-08, A11 and A12), where A put it as "Peak-budget reachability
  does not determine cumulative transition expenditure". [CLAIM-571](CLAIM-571.md) makes
  the threshold for a held capacity the least peak over paths, and
  [CLAIM-581](CLAIM-581.md) shows those thresholds form an ultrametric whose classes nest.
  This claim says that structure carries no information about what a
  transition spends: the chain and the complete graph of [CASE-236](../cases.d/CASE-236.md)
  agree in every threshold and differ in least spend by a factor of n.
  Filed with its construction as a case, at the owner's instruction (U5).
  The wording is A's; adopting it is the owner's call.
works:
- atlas
- governance-of-possibility
- governance-of-becoming
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: CASE-236 — Proposed; the construction this claim rests on, filed with it -->

# CLAIM-646: Peak thresholds do not fix cumulative costs

## The claim

A, at A12: "two systems can have identical peak-budget reachability at
every budget but different minimum cumulative transition costs", and at
A11, the stronger form: "on a family of finite transition systems, the
same peak-budget reachability hierarchy can coexist with cumulative
shortest-path costs that differ by an arbitrarily large factor".

**Proof.** [CASE-236](../cases.d/CASE-236.md). On configurations 0 to n, with every
configuration and every move needing one unit of held capacity and every
move spending one unit, the chain and the complete graph join every pair
at peak budget 1 and none below. So [CLAIM-571](CLAIM-571.md)'s threshold B*(x, y) is 1
for every pair in both, and [CLAIM-581](CLAIM-581.md)'s ultrametric, with the classes it
induces at each budget, is the same. The least cumulative cost from 0 to
n is n in the chain, which must take n moves, and 1 in the complete
graph. For any factor k, n > k separates them by more than k.

## Why it matters on the record

A's reason, at A12: "a reachability hierarchy cannot, by itself, tell us
how much work a transition requires." [CLAIM-581](CLAIM-581.md) reads its hierarchy of
kinds as one that "falls out of the resource semantics". This claim
marks what that hierarchy forgets: two systems sorted alike into kinds at
every budget can differ without bound in what moving between kinds
costs. [TERM-105](../terms.d/TERM-105.md) keeps peak capacity and cumulative expenditure apart as
types; this shows that knowing every threshold of the first does not
bound the second.

The record had met the point empirically. [CLAIM-581](CLAIM-581.md)'s note of 2026-11-05
on the replication readings compares Zhou et al.'s cycle of about 2 h
with He et al.'s 24 cycles of about 730 h "at similar peaks", and
concludes that "a threshold on peak alone does not price the
transition". This claim is the formal version: not only do the costs
differ in those systems, the whole threshold structure can agree while
they differ without bound.

## What it does not say

- That cumulative cost is independent of peak cost in every system. A
  move's spend can be tied to its peak by the physics; the claim is that
  the threshold structure alone does not fix it.
- Anything for several resources ([CLAIM-585](CLAIM-585.md)) or for budgets that mix the
  two types.
- That the converse holds. Whether cumulative costs fix the peak
  thresholds is not asked here.

## Note of 2026-11-25: rerun, and what holds it back

Rerun on 2026-11-25 by the assistant, a session other than the filer's, in the recomputation pass of [LEAD-252](../leads.d/LEAD-252.md), at the owner's go-ahead of 2026-11-25 ("go ahead with the reruns"). No script was kept here ([CASE-236](../cases.d/CASE-236.md) records A's own and an independent check of 2026-11-12, neither kept), so the check was rebuilt from this entry and [CASE-236](../cases.d/CASE-236.md) as `scratch/formal/peak_cumulative_threshold_check.py` (standard library), run with python3 -I. It computes the least-peak threshold by a minimax Dijkstra and the least spend by Dijkstra on the chain and the complete graph for n = 2, 3, 10, 40 and 100: every pair has threshold 1 in both systems and none is joined below it, and the least spend from 0 to n is n against 1. It also checks [CLAIM-581](CLAIM-581.md)'s non-equivalence of additive budgets on the chain, and a negative control (a middle configuration needing two units) that raises the chain's threshold to 2 and not the complete graph's. Everything reproduces. What holds it back: [ADR-057](../decisions.d/ADR-057.md)'s first criterion. Its one ground, [CASE-236](../cases.d/CASE-236.md), is a Proposed construction, A's, whose adoption is the owner's. The note is the assistant's (Claude, in this session). No status change.
