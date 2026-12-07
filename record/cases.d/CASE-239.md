---
number: 239
status: Active
formerly:
- CASE-tmp5ijqy
title: 'Forager learning its own failure criteria'
statement: >-
  A proposed study: a forager that learns from its own energy dynamics which
  environmental distinctions predict a loss of viability, and revises its
  testing and action policy, to find whether it adapts its criteria of
  failure to changes nobody foresaw without the correct criterion being
  supplied
version: 3
history:
- version: 2
  date: '2026-11-18'
  note: >-
    Carries distributed-agency after its own line(s) under ADR-085,
    which it takes part in: bears_on QUESTION-285 (distributed-
    agency). Found at the line audit of 2026-11-18. No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: proposed-study
tags:
- philosophy-of-biology
- control-theory
- learning-and-conditioning
date: '2026-11-12'
line:
- organizational-normativity
- record-as-apparatus
- distributed-agency
variant_of:
- CASE-241
draws_on:
- THEORY-220
- THEORY-1646
bears_on:
- QUESTION-128
- QUESTION-285
summary: >-
  The review of [#483](https://github.com/dmarx/nucleation/issues/483) the owner relayed on 2026-11-12 found that the
  two-profile forager ([CASE-241](CASE-241.md)) "compares two criteria, not
  endogenous norm formation", since the programmer specified upkeep,
  dissolution and response policy. It asked for a forager "that learns
  from its own energy dynamics which environmental distinctions predict
  future loss of viability, and changes its testing and action policy
  accordingly". The question is whether it can adapt its criteria to
  unforeseen changes without having the correct criterion supplied in
  advance. Arms, measures, the outcome that would count against
  endogenous revision and the main threat to inference are set out
  below. The main threat: the designer still chooses the learning rule
  and the viability variable. Not built or run. The design's wording is
  the assistant's (Claude, in this session), from the review's request;
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-241 CASE-240 — filed in this pull request, Proposed -->
<!-- inactive-ok-file: THEORY-220 THEORY-1646 THEORY-628 — Proposed; readings cited with their standing -->

# CASE-239: Forager learning its own failure criteria

## Why

[CASE-241](CASE-241.md) fixes both profiles in advance. Its self-set profile, y ≥ c,
is written by the modeller. So it compares two criteria and cannot show a
criterion being formed or revised. The review of [#483](https://github.com/dmarx/nucleation/issues/483) the owner relayed
on 2026-11-12: "The experimental question: can it adapt its criteria to
unforeseen changes without having the correct criterion supplied in
advance?"

## The world

As in [CASE-241](CASE-241.md), a forager has energy E, pays an upkeep each step and
dissolves at E ≤ 0. Patches now have observable features, such as colour,
temperature, a neighbour's presence or time since last visit. The
forager's energy change depends on these through rules the forager is not
given. Some features predict a yield. Others predict a later loss, for
example a patch that pays now and raises upkeep later.

The forager can **probe**: spend energy on a short test visit, the
analogue of the debugger's test smoke ([CASE-240](CASE-240.md)). It can also
**act**: stay, switch or rest.

## The learner

- **What it learns.** A predictor of its own energy trajectory ΔE over
  the next k steps from the features. Its "criterion of failure" is the
  predicted loss of viability: a feature pattern counts as a warning if
  it predicts falling below a margin of E.
- **What it revises.** Which features it attends to, which probes it
  runs, and when an expected yield that did not come counts as a
  failure. That is, its profile and its testing policy, not only its
  estimates.
- **What is not supplied.** No feature-to-failure mapping, and no list
  of which changes will happen. Only the energy variable and the learning
  rule are given.

## Arms

1. **Learner**, as above.
2. **Fixed self-set profile**, [CASE-241](CASE-241.md)'s y ≥ c, no learning.
3. **Designer's profile**, [CASE-241](CASE-241.md)'s stored yield.
4. **Oracle**, given the true feature-to-loss mapping after each change.
   This is the ceiling.
5. **Learner with a frozen criterion**: it learns ΔE predictions but may
   not change which features or probes count. This separates revising
   estimates from revising criteria.

## Changes nobody foresaw

After a training period, introduce changes the learner was not trained
on:
- a delayed cost, where a feature that predicted gain now predicts a
  later upkeep rise;
- a new relevant feature, a variable that was always present but
  irrelevant and becomes predictive;
- a silent patch whose silence depends on a feature, the endogenous form
  of the debugger's case.

## Measures

- survival time and final energy after each change;
- time from a change to the first correct warning;
- false warnings, flags where viability is not at risk ([CASE-241](CASE-241.md)'s
  S2);
- missed failures ([CASE-241](CASE-241.md)'s S4);
- the regret of arm 1 against the oracle, arm 4;
- whether the learner's attended features and probes change after a
  change, and whether the change tracks the new predictor (arm 1 against
  arm 5).

## What would count against endogenous revision

The learner does no better than the frozen-criterion learner (arm 5) on
changes that need a new feature or probe. Or its gains vanish when the
viability variable is replaced by any other variable the designer could
have chosen, so that what it tracks is whatever it was told to keep.
Either outcome means it revises estimates and not criteria, or that its
criteria are the designer's in another form.

## The main threat to inference

The designer still chose the learning rule and the viability variable,
as Kolchinsky and Wolpert concede of theirs ([THEORY-1646](../theory.d/THEORY-1646.md)). A positive
result shows that, given a viability variable and a learning rule, the
criterion of failure need not be supplied. It does not show that the
system's norm is its own in Bickhard's sense ([THEORY-220](../theory.d/THEORY-220.md)), unless the
viability variable is the condition of the forager's actual dissolution
and not a score. Partial controls:
- tie the variable to dissolution, as here;
- vary the learning rule, and check that the qualitative result
  survives several rules;
- report which features the learner came to treat as warnings, so a
  reader can check that they are not a disguised designer's list.

## Status

Not built and not run. Building it is a few hours for a tabular or
linear learner, more for a learner that can add probes. The bearing on
[QUESTION-128](../questions.d/QUESTION-128.md) (norms from an organization's own dynamics) and [QUESTION-285](../questions.d/QUESTION-285.md)
(an apparatus revising what it discriminates) depends on the outcome.
Di Paolo's adaptivity ([THEORY-628](../theory.d/THEORY-628.md)), a graded norm that tracks a tendency
toward the boundary, is what the warning margin approximates.

## Note of 2026-11-22: run

<!-- inactive-ok-block: CLAIM-1141 CLAIM-1110 — new; the run of this design and the claims drawn from it -->
Built and run for [LEAD-177](../leads.d/LEAD-177.md) as [CASE-421](CASE-421.md), with all five arms, three
changes, two learning rules, a features-only freeze and two replacements of
the viability variable. The learner beat arm 5 where the change needed a new
feature and not where it needed new weights ([CLAIM-1149](../claims.d/CLAIM-1149.md)). The gains
vanished when the energy account was replaced by a matched score; whether
that meets this design's second defeater or shows the criteria tied to
dissolution, as its main threat asks, is filed as two alternatives
([CLAIM-1141](../claims.d/CLAIM-1141.md), [CLAIM-1110](../claims.d/CLAIM-1110.md)). The learner chose only among features it
already sensed, so no probe was invented.
