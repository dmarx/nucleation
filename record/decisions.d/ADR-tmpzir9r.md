---
status: Proposed
title: 'Pre-register a simulation study before it runs'
version: 1
tags:
- record
- mechanism
date: '2026-12-09'
summary: >-
  A lead carried out by running a simulation or other numerical study gets a
  pre-registration first: a proposed-study CASE that states the claim tested,
  the competing account, the statistic and the direction each account
  predicts, the decision rule with its threshold, a positive and a negative
  control, and the budget, before any of the study's code is run. The owner
  reviews it before the main run. A result is read against it, and an arm
  added after seeing results is reported as exploratory and cannot by itself
  meet or miss a defeat condition. Prompted by three runs of 2026-12-09 whose
  outcomes could not be read without a choice made after the fact.
  Rejected: leaving design to each worker, as now; pre-registering only in
  the executed CASE; and a checklist in the run-lead skill without a
  reviewed entry.
---
<!-- inactive-ok-file: CASE-tmpxzjhu CASE-tmphll8a CASE-tmpsjfcm CLAIM-157 CLAIM-910 CLAIM-1754 — Proposed; the pre-registrations this decision first applies to, and the claims the runs of 2026-12-09 were read against -->

# ADR-tmpzir9r: Pre-register a simulation study before it runs

## Context

On 2026-12-09 three agent-delegated leads were run as simulations
([LEAD-083](../leads.d/LEAD-083.md), [LEAD-144](../leads.d/LEAD-144.md), and [LEAD-077](../leads.d/LEAD-077.md) with [LEAD-350](../leads.d/LEAD-350.md)). Each came back with its
result filed as alternative readings for the owner, and none could be read
without a choice made after the result was in:

- **The threshold was undefined for the model.** [LEAD-083](../leads.d/LEAD-083.md)'s verdict turned
  on [CLAIM-157](../claims.d/CLAIM-157.md)'s threshold τ, which the record defines through a posterior
  variance ratio. The models run had no noise, so there was no posterior,
  and the worker had to invent two thresholds after seeing the ratios.
- **The world was the model's own.** [LEAD-144](../leads.d/LEAD-144.md)'s joint state-space arm was
  fitted to worlds the joint model generated, though [QUESTION-276](../questions.d/QUESTION-276.md) says
  recovery under the model's own prior is not enough. Its success measured
  the sampler. [CLAIM-910](../claims.d/CLAIM-910.md)'s defeat condition also named a statistic whose
  direction nobody had fixed by asking what the competing account predicts.
- **The rival absorbed the treatment, in a world too easy to show it.** The
  [LEAD-077](../leads.d/LEAD-077.md) and [LEAD-350](../leads.d/LEAD-350.md) run gave the router every procedure governance had.
  That made "governance" mean only the allocation rule, while [CLAIM-1754](../claims.d/CLAIM-1754.md)
  means the procedures themselves. And the region alone sufficed to pick
  the best member, so a region-only router was near the ceiling. The one
  margin found, 0.2%, was judged against a 1% threshold chosen afterwards.

All three runs also added arms after seeing results, which the workers
disclosed. The shared cause: no study stated, before it ran, what each
account predicts, how the result would be decided, and how anyone would know
the test could tell the accounts apart. The run-lead skill asks a worker to
make open choices "explicitly" and to file alternatives where a choice is
the owner's. It does not ask for those choices before the data exist.

## Decision

A lead whose method includes running a simulation or other numerical study
(`formal` or `empirical` work done by computation, not by derivation or
reading) is pre-registered before its main run:

1. **The entry.** A CASE of kind `proposed-study`, Proposed, with
   `variant_of` the executed study it revises where there is one. The lead
   names it in `operationalized_in`. Its body has these sections:
   - **Claim tested**: the claim, by code, and the part of its
     `defeated_if` this run can meet;
   - **Competing account**: the rival the run discriminates against, by
     code where the record holds one;
   - **Prediction under each**: the statistic and the direction or range
     each account predicts, stated so that the two differ;
   - **Decision rule**: the threshold, the minimum effect that counts, the
     seeds or replicates, and how a verdict is reached, including what
     result counts as inconclusive;
   - **Positive control**: a condition built so the effect is present,
     showing the test detects it;
   - **Negative control**: a condition built so the claim should fail or
     the effect be absent, showing the test does not find it anyway;
   - **Fixed in advance**: the worlds, parameters, data budget and CPU
     budget, and anything the run may not change;
   - **Exploratory**: what the run may look at beyond this, labelled so.
2. **Review.** The owner reviews the pre-registration before the main run.
   A pilot run to set seeds or check pace is allowed and reported as such;
   its outcome statistic is not read.
3. **Reading the result.** The executed-study CASE cites the
   pre-registration and reports every deviation from it. An arm added after
   results are seen is exploratory: it can motivate a new pre-registration
   but cannot by itself meet or miss a defeat condition.
4. **Where a control fails.** If the positive control is not detected or the
   negative control is, the run is inconclusive for the claim, whatever the
   main comparison shows, and is filed as such.

The run-lead skill carries the steps: a worker given a simulation lead with
no reviewed pre-registration drafts one, files it, and stops for review.

This decision's first application is three pre-registrations, one for each
study of 2026-12-09: [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md) ([LEAD-083](../leads.d/LEAD-083.md)), [CASE-tmphll8a](../cases.d/CASE-tmphll8a.md) ([LEAD-144](../leads.d/LEAD-144.md)) and
[CASE-tmpsjfcm](../cases.d/CASE-tmpsjfcm.md) ([LEAD-077](../leads.d/LEAD-077.md) and [LEAD-350](../leads.d/LEAD-350.md)).

## Alternatives rejected

- **Leave design to each worker, as now.** This produced the three
  unreadable runs above. The workers made every open choice explicitly, as
  the skill asks; the defect is when the choices were made, not whether they
  were stated.
- **Pre-register inside the executed-study CASE.** One entry for design and
  result is tidier, but the design would be written in the same commit
  series as the result, with no point at which it is fixed and reviewed.
  A separate proposed-study CASE is what the record already uses for
  designs ([ADR-042](ADR-042.md), [ADR-109](ADR-109.md)).
- **A checklist in the run-lead skill, without a reviewed entry.** Cheaper,
  but a worker who meets a checklist alone still fixes the threshold in the
  same session that reads the result, and the owner sees the design only
  after the run.
- **Owner review only for high-urgency leads.** Considered. The three runs
  above were all high-urgency, so it would have caught them, but the cost of
  review is small beside a wasted hour of CPU and a filing nobody can read.
  The owner can waive review per lead.

## Consequences

- A simulation lead now takes two steps, with a pause between them for the
  owner. Delegated runs slow down, and a batch of them becomes a batch of
  pre-registrations first.
- A defeat condition gets tested against a stated rival and controls. The
  claims filed from a run should then need fewer alternative readings.
- Existing executed studies are not invalidated. Their claims keep their
  standing, and a rerun under a pre-registration is how one is tested
  again.
- A lead that is purely derivation or reading is unaffected. A formal lead
  that checks a derivation by simulation is affected only for that check.
