---
status: Proposed
title: 'Joint state-space feature fit vs shared-driver null'
statement: >-
  CASE-165's beta-Bernoulli features fitted jointly with the communication
  graph, as persistent latent drivers in one state-space model, on the
  worlds of CASE-337: the features now tell the worlds apart, few and weak
  under coupling and one per group under the driver, but they mark the
  common cause, not the interaction; and the fit halves the graph's invented
  coupling under the driver without coming within twice the error of the
  graph with the driver observed at 600 days; with 2,400 days it comes
  close to it
version: 1
standing: documented
kind: executed-study
tags:
- probabilistic-modeling
- social-ontology
- causality
- mathematical-statistics
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-276
variant_of:
- CASE-337
summary: >-
  The arm [CASE-337](CASE-337.md) left open and [CLAIM-910](../claims.d/CLAIM-910.md)'s defeater names: a joint
  state-space fit in which [CASE-165](CASE-165.md)'s features enter as persistent latent
  drivers beside the communication graph, all fitted at once by Gibbs
  sampling (Kalman forward filtering and backward sampling for the
  drivers). The model is well specified in all three of CASE-337's worlds.
  On the same seven organizations, the same held-out pulses and cuts: under
  coupling it keeps 0.6 features with two or more members and gives them
  8% of the variance; under the driver it keeps 6.6, aligned with the
  groups (Jaccard 0.82), with 37%; the two ranges do not overlap. Under the
  driver its cut error is 0.10 against the graph alone's 0.18 and the
  observed driver's 0.006; under coupling it matches the graph (0.034
  against 0.035); in the mixed world it is no better than the graph. With
  2,400 days (five organizations) the driver-world cut error falls to
  0.023 against the graph's 0.19 and the observed driver's 0.003, its
  pulse error comes within 1.4 times the observed driver's, and the mixed
  world is recovered too. The design, code and wording are the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-337 CLAIM-910 — Proposed; the study this one varies and the claim whose defeater named this arm -->

# CASE-tmpp4s8z: Joint state-space feature fit vs shared-driver null

## What was asked

[LEAD-144](../leads.d/LEAD-144.md)'s note of 2026-11-22 names, as what remains and "the arm most
likely to defeat the claim", "a joint state-space fit with the features as
persistent latent drivers beside the graph". [CLAIM-910](../claims.d/CLAIM-910.md)'s defeater says the
same: it is defeated if such a procedure "(a) yields a feature statistic
that is larger in coupled worlds than in their matched shared-driver nulls
across organizations, beyond the spread between them, or (b) predicts
held-out cuts and pulses in the driver world with error within twice the
error of the same model with the true driver observed, while staying no
worse than the graph alone in the coupled world." This case runs that arm
and nothing else; the nonlinear simulator and [CASE-165](CASE-165.md)'s dynamic parts
were not attempted.

## The study

Code, tests and outputs are under `scratch/studies/lead-144/` (joint.py,
test_joint.py, the hook in study.py, results_joint.jsonl, summary_joint.txt,
and longrun.py with results_long.jsonl; the README says how to rerun).
The worlds, organizations, seeds, training and test windows and
interventions are [CASE-337](CASE-337.md)'s exactly: every arm of that study was
recomputed and reproduces its numbers, and the joint arm draws on a
generator of its own. Seed 5 is dropped by the same rule, leaving seven
organizations.

**The model (J).** Members' standardized activity x follows

x_{t+1} = A·x_t + Λ·s_t + e_t, s_t = Φ·s_{t−1} + η_t,

with A restricted to the communication graph and self, Λ = B∘W under
[CASE-165](CASE-165.md)'s finite beta-Bernoulli prior (K = 16, α = 3, as before), each
driver's persistence φ_k uniform on (0, 0.99), and member noise e. It
contains every world: coupling is A with no features, the driver is a
diagonal A with one feature per group, the mixed world is both. Each Gibbs
sweep draws the drivers by forward filtering and backward sampling, each
member's allocation by collapsed single-site moves, then that member's
coupling row and loadings together, then the noise, π and φ.

**Choices made where the lead left them open.**

- *Starts.* A chain started with no features never opens one: once A has
  absorbed the shared movement, a feature that several members share
  cannot be born one member at a time (seen in a trial on this date). So
  three chains are run per organization, each from a two-stage start:
  features found on the innovations of the graph's autoregression
  ("graph"), of each member's own ("self"), and the latter with A held to
  its diagonal for the first quarter of the sweeps ("features-first").
  300 sweeps each.
- *Point summaries.* J is the sample of highest marginal likelihood in any
  chain's second half, as [CASE-337](CASE-337.md)'s sampler kept its best sample; J-avg is
  the posterior mean of each prediction over that chain's thinned second
  half. Both are reported.
- *Intervention semantics.* The model fixes them, unlike the bare feature
  model of [CASE-337](CASE-337.md): the drivers evolve on their own, so a pulse to a
  member moves others only through A, and a cut zeroes A within the group
  and leaves the drivers as they are.

The sampler's tests (test_joint.py) check the Kalman likelihood against the
stacked Gaussian, backward sampling against the exact smoother, the model's
stationary covariance against simulation, and that a chain started at the
true driver model keeps the within-group coupling near zero at a likelihood
no worse than the truth's.

## What it found

Means over seven organizations (± standard deviation across them); the
other arms are [CASE-337](CASE-337.md)'s, unchanged.

| | coupled | driver (null) | mixed |
|---|---|---|---|
| true cut effect | −0.286 | 0 | −0.137 |
| features (≥ 2 members), J | 0.6 ± 0.8 | 6.6 ± 0.8 | 4.1 ± 1.1 |
| share of variance from the features, J | 0.08 ± 0.02 | 0.36 ± 0.08 | 0.22 ± 0.08 |
| best Jaccard with the groups, J | 0.04 | 0.82 | 0.34 |
| mean within-group coupling: truth / R / J / observed driver | 0.065 / 0.064 / 0.065 / 0.065 | 0 / 0.049 / 0.024 / 0.002 | 0.032 / 0.059 / 0.057 / 0.034 |
| cut error: R | 0.035 | 0.183 | 0.107 |
| cut error: FR (two-stage) | 0.030 | 0.207 | 0.120 |
| cut error: J / J-avg | 0.049 / 0.034 | 0.104 / 0.097 | 0.086 / 0.099 |
| cut error: FR-oracle (driver observed) | 0.039 | 0.006 | 0.077 |
| pulse error: R | 0.015 | 0.037 | 0.028 |
| pulse error: J / J-avg | 0.019 / 0.015 | 0.026 / 0.023 | 0.027 / 0.025 |
| pulse error: FR-oracle | 0.015 | 0.013 | 0.013 |
| one-step R²: R / J-avg | 0.37 / 0.37 | 0.44 / 0.44 | 0.43 / 0.43 |
| best chain's log-likelihood minus the true model's | +24 | +20 | −10 |

1. **The joint fit's features tell the worlds apart.** In every one of the
   seven organizations the driver world gives more features (6 to 8,
   against 0 to 2) and a larger share of variance to them (0.24 to 0.49,
   against 0.04 to 0.11) than the coupled world; the mixed world falls
   between. The two-stage fits of [CASE-337](CASE-337.md) had more features under the
   driver too, but under coupling as well (8.7 and 11.1 for the bare
   model); here coupling leaves almost nothing for the features to take.
2. **They tell them apart the other way round from a perspective reading.**
   The statistic is large where nobody interacts and small where members
   influence one another. What the features mark in this model is the
   common cause.
3. **The invented coupling is halved, not removed.** Under the driver the
   within-group coupling J keeps is 0.024 (the graph alone 0.049, the
   observed driver 0.002), and its cut error 0.10 (J-avg 0.097) against
   0.18 and 0.006. Across organizations the error is bimodal: about 0.04 to
   0.07 in four, about 0.155 in three. In no organization is it within twice
   the observed driver's (the ratio runs from 5.6 to 42). Pulse errors move
   the same way (0.023 against 0.037 and 0.013).
4. **Under coupling it does no harm.** J-avg's cut error (0.034) and pulse
   error (0.015) equal the graph's; the single best sample is a little
   worse (0.049).
5. **The mixed world is where it fails.** Its error is the graph's, and its
   best chain's likelihood is below the true model's (by 10 on average),
   so the sampler does not reach the region where the truth lies; in the
   other two worlds the best chain exceeds the truth's likelihood (by
   about 20, the fit's extra freedom), and in the driver world the chains
   disagree with one another by 16 nats on average.
6. **Observational fit still does not discriminate.** One-step R² of J-avg
   equals the graph's in every world.

## The longer run

Five of the organizations (seeds 0 to 4) were run again with 2,400 days of
observation instead of 600, with only the arms that bear on it: the graph
alone, the graph with the driver observed, and J and J-avg (150 sweeps per
chain; longrun.py, summary_long.txt). No arm here sees an intervention, so
pulses are scored on every member. Means over the five, with the same
organizations at 600 days in brackets.

| | coupled | driver (null) | mixed |
|---|---|---|---|
| cut error: R | 0.025 (0.035) | 0.189 (0.189) | 0.118 (0.115) |
| cut error: J-avg | 0.028 (0.035) | 0.023 (0.096) | 0.027 (0.108) |
| cut error: FR-oracle | 0.027 (0.040) | 0.003 (0.005) | 0.078 (0.078) |
| pulse error: R / J-avg / FR-oracle | 0.007 / 0.008 / 0.007 | 0.033 / 0.008 / 0.006 | 0.025 / 0.010 / 0.007 |
| within-group coupling: truth / J-avg | 0.064 / 0.066 | 0 / 0.004 | 0.032 / 0.038 |
| features (≥ 2 members), J; best Jaccard | 4.2; 0.16 | 7.8; 0.97 | 8.4; 0.89 |

7. **With four times the data the joint fit nearly reaches the observed
   driver.** Under the driver the invented coupling falls to 0.004, the cut
   error to 0.023 (the graph alone stays at 0.19), and the pulse error to
   within 1.17 to 1.34 times the observed driver's in every organization.
   The cut error stays 5 to 9.5 times the observed driver's, whose own is
   0.003. Under coupling J-avg is the graph's equal on both. In the mixed
   world it recovers the half coupling (0.038 against 0.032) and its cut
   error is a quarter of the graph's. The features-first chain was kept in
   every driver and mixed organization.
8. **The separation holds and sharpens.** The features are fewer and do not
   match the groups under coupling (Jaccard 0.16) and match them almost
   exactly under the driver (0.97).
9. **A flaw in [CASE-337](CASE-337.md)'s ceiling.** FR-oracle's cut is computed from its
   fitted coupling alone, leaving the observed driver's contribution out of
   the covariance. Where the true cut effect is zero (the driver world) this
   costs little; in the mixed world it makes the "ceiling" err by 0.078 at
   both lengths, and J-avg beats it. The driver world's numbers, on which
   [CLAIM-910](../claims.d/CLAIM-910.md)'s defeater turns, are not affected.

## What it can show

In this family, a feature procedure that uses only activity and the graph
can separate a shared driver from coupling, which [CASE-337](CASE-337.md)'s two-stage
fits could not: fitted jointly, the features take the common cause and
leave the interaction to the graph. What they separate it as is the
reverse of what a perspective claimed from features needs, since the
features are what the null has and the coupled world lacks. At 600 days
that separation does not yet give interventions: the driver world's cut
error is half the graph's, far from the observed driver's, and in a world
that has both the fit gains nothing. At 2,400 days it largely does: the
pulses come within twice the observed driver's, the cuts within a few
hundredths of the truth, though not within twice the ceiling's very small
error. So the negative at 600 days is in large part one of sample size and
search, not of the model. Which of these bears on
[CLAIM-910](../claims.d/CLAIM-910.md) and how is filed as alternatives in the claim this case
grounds.

## What it cannot show

- Anything outside the linear-Gaussian family, one size and one coupling
  strength, as for [CASE-337](CASE-337.md); the nonlinear simulator with team records and
  authorization, and [CASE-165](CASE-165.md)'s sticky allocation, per-member activations
  and social and team terms, were not run.
- That a better sampler would not do better at 600 days. The chains
  disagree; the mixed world's best chain is below the truth's likelihood.
  Split-merge or tempered moves were not tried.
- How the long run generalizes: five organizations, one length (2,400
  days), 150 sweeps per chain, no intervention-trained comparator.
- That the separation survives a driver that is not one per group, or
  coupling that is not along the group ties: here the driver's membership
  is the groups' and so is most of the graph.
