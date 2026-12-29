---
number: 499
status: Proposed
formerly:
- CASE-tmpsjfcm
title: 'Pre-registration: allocation and governing organization crossed'
short_label: "Crossed governance plan"
version: 1
standing: stipulated
kind: proposed-study
tags:
- self-governance
- learning-theory
- society-and-governance
date: '2026-12-09'
line:
- distributed-agency
- will-organization
- gamed-evaluators
variant_of:
- CASE-338
bears_on:
- QUESTION-271
summary: >-
  The pre-registration of the next run for [LEAD-077](../leads.d/LEAD-077.md) and [LEAD-350](../leads.d/LEAD-350.md), under
  [ADR-195](../decisions.d/ADR-195.md). The run of 2026-12-09 conflated two senses of governance:
  [CASE-158](CASE-158.md)'s learned allocation by grants, which [CLAIM-467](../claims.d/CLAIM-467.md) compares with a
  router, and [CLAIM-1754](../claims.d/CLAIM-1754.md)'s governing organization over evaluation, which is
  a set of procedures any allocator can carry. And its world let the region
  alone pick the best member. This design crosses the allocation mechanism
  with the presence of the procedures, plus a placebo of equal cost, under
  four evaluation regimes, in an easy world and one where competence
  depends on a hidden, drifting state. It fixes a 5% minimum effect, a
  check that each degraded regime degrades, and an oracle and a placebo as
  controls. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CASE-338, CLAIM-906, CLAIM-1754, ADR-195 — Proposed; the study this revises, the claims it tests, and the decision it applies -->

# CASE-499: Pre-registration: allocation and governing organization crossed

## Why a second design

The run of 2026-12-09 (pull request dmarx/nucleation#1085) had two
problems.

**It gave the router every governing procedure.** That made "governance"
mean only the allocation rule, which is [CLAIM-467](../claims.d/CLAIM-467.md)'s sense, [CASE-158](CASE-158.md)'s
grants. [CLAIM-1754](../claims.d/CLAIM-1754.md) means something else: governing organization over
evaluation. Its procedures are who evaluates, whether specialists can
challenge, and whether criteria can be revised, and any allocator can carry
them. A comparison of grants with procedures against a router with the same
procedures tests the allocation rule a second time. It does not test
[CLAIM-1754](../claims.d/CLAIM-1754.md). The two claims need two factors, crossed.

**Its world was too easy.** Region r held type r, so a router seeing only
the region id was near the ceiling. Nothing that used history could beat it
by more than noise. In that world, the 0.2% margin judged against a 1%
threshold chosen afterwards could not have decided anything.

## Claims tested

- **[CLAIM-467](../claims.d/CLAIM-467.md), and [CLAIM-906](../claims.d/CLAIM-906.md) extending it:** learned allocation by grants
  does not beat a matched router under full-information independent
  evaluation.
- **[CLAIM-1754](../claims.d/CLAIM-1754.md):** governing organization adds value over its absence only
  where evaluation is incomplete, endogenous or contested. It is defeated
  if it adds value under full evaluation, or fails to where evaluation is
  degraded.

## Competing accounts

- **Against [CLAIM-467](../claims.d/CLAIM-467.md):** grants carry a track record that a router trained
  on audit records, but keyed to observable context, cannot. Where
  competence depends on a state the context does not reveal, and that state
  drifts, the grants should win.
- **Against [CLAIM-1754](../claims.d/CLAIM-1754.md):** the procedures help in every regime, as extra
  information or extra regularization, so their value does not depend on
  how evaluation fails. Or they help nowhere.

## Design, fixed in advance

Four factors, fully crossed, in [CASE-338](CASE-338.md)'s simulator (four content types,
four regions, frozen low-rank specialists, a reversal at episode 42 of 84,
audits usable one episode late):

1. **Allocation:** [CASE-158](CASE-158.md)'s grants; the contextual router; the
   region-only router. All are given the same audit records, delay and
   probe count.
2. **Governing organization:**
   - none;
   - [CLAIM-1754](../claims.d/CLAIM-1754.md)'s three procedures: the evaluator's trust earned against
     the independent audits, challenge of contested verdicts, and revision
     of the criterion;
   - a placebo with the same procedures at the same cost and frequency, fed
     uninformative signals (random challenges, revisions drawn at random).
3. **Evaluation:** full and independent; incomplete; endogenous; contested.
   Each degraded regime is built as on 2026-12-09, except contested.
   Contested evaluators are now funded by the allocation and also score
   their own member up by a fixed bias, set in the pilot so that the
   manipulation check below passes.
4. **World:**
   - easy, as in [CASE-338](CASE-338.md);
   - hard: each specialist's competence in a region depends on a hidden
     state the context does not show, which switches as a two-state Markov
     chain with a mean dwell of 10 episodes.

That is 3 × 3 × 4 × 2 = 72 cells.

**Replicates and settings.** 12 paired seeds per cell. A pilot on the full,
easy cells estimates the paired spread. If 12 seeds cannot detect a 5%
difference 10 times in 12, the seed count is raised, up to 24, before the
main run, and the pilot's outcome statistic is not read. Each arm's
temperature and rates are tuned on the pre-reversal episodes only, as in
[CASE-338](CASE-338.md).

**Score.** Held-out error after the reversal, on independently specified
truth, and the worst region's error. Never an arm's own evaluator.

**Budget:** under 90 minutes of CPU.

## Prediction under each, and decision rule

An effect "counts" if it is a relative reduction of held-out error of at
least 5%, in at least 10 of 12 paired seeds. A difference under 5% is
"matched".

| Comparison | [CLAIM-467](../claims.d/CLAIM-467.md) or [CLAIM-1754](../claims.d/CLAIM-1754.md) predicts | The rival predicts |
|---|---|---|
| Grants against the best router, full evaluation, no procedures, easy world | matched or router better | grants better |
| The same, hard world | matched or router better | grants better |
| Procedures against none, full evaluation, each allocator | matched | procedures better |
| Procedures against none, each degraded regime, each allocator | procedures better | matched, or the same gain as under full evaluation |

- **[CLAIM-467](../claims.d/CLAIM-467.md) is defeated** if grants count against the best router in
  either world, under full evaluation without procedures.
- **[CLAIM-1754](../claims.d/CLAIM-1754.md) is defeated** if the procedures count under full evaluation
  for any allocator, or fail to count in a degraded regime that passed its
  manipulation check, for two or more of the three allocators.
- **[CLAIM-1754](../claims.d/CLAIM-1754.md) is supported** if they are matched under full evaluation and
  count in every degraded regime that passed its check.
- **Anything else is reported cell by cell,** and the claim's verdict is
  inconclusive.

## Positive controls

- **The manipulation check.** For each degraded regime, every allocator
  without procedures must have error at least 5% above its full-evaluation
  error. A regime that fails this is not degraded. It is excluded from
  [CLAIM-1754](../claims.d/CLAIM-1754.md)'s verdict and reported. This is the check the contested regime
  would have failed on 2026-12-09.
- **The oracle.** An arm in which the procedures are fed the true errors
  must count against no procedures in each degraded regime. If it does not,
  the regime leaves nothing for any procedure to recover, and the run is
  inconclusive for [CLAIM-1754](../claims.d/CLAIM-1754.md) in that regime.

## Negative control

The placebo must be matched to no procedures in every cell. Where it is
not, the procedures' effect in that cell is read against the placebo, not
against none. If the placebo counts in more than a quarter of the cells,
the run is inconclusive for [CLAIM-1754](../claims.d/CLAIM-1754.md): the effect is the procedures'
cost or noise, not their information.

## Exploratory

Reported, and deciding nothing:
- α-Rank and Nash averaging as governance's aggregation;
- the clone check of 2026-12-09;
- entrenchment with training rate and capacity swept.

## What is not decided here

Whether the hard world's hidden state is the right model of what a router
cannot see, before the run, is the owner's call. So are the claims'
statuses afterwards.
