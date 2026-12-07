---
number: 658
status: Active
formerly:
- CLAIM-tmpmz271
title: 'A responsive minority can set a revenue design'
statement: >-
  Demand read from activity or revenue weights each person's taste by how
  much they act or spend, so it diverges from person-weighted preference
  wherever activity goes with taste; and what moves a revenue-optimal design
  is each group's marginal revenue response, not its head count or share of
  spending, so a responsive minority can set a design parameter against the
  majority's preference with no change in anyone's taste
version: 4
history:
- version: 2
  date: '2026-11-18'
  note: >-
    Carries organizational-normativity after its own line(s) under
    ADR-085, which it takes part in: bears_on QUESTION-129
    (organizational-normativity). Found at the line audit of
    2026-11-18. No other change.
- version: 3
  date: '2026-11-26'
  note: >-
    Joins the work organizational-origins-of-misalignment (ADR-152) at
    its filing, under ADR-104's rule: the outline A11 §IX of the exchange
    "Alignment consequences brainstorm" uses its proposition as a step.
    No other change.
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
  An error in the derivation below. As a contribution, defeated if the
  record already holds the divergence of activity- or revenue-weighted
  demand from person-weighted preference, or the marginal-response
  condition, in a form that applies to an optimizer reading demand from
  behaviour; CLAIM-482 (an organization's aggregate revealed preference
  exists only if its winning moves never cycle) and the performative
  prediction readings (THEORY-839, THEORY-861) are the nearest and state
  neither.
tags:
- social-science
- game-theory
- society-and-governance
date: '2026-11-12'
line:
- distributed-agency
- organizational-normativity
bears_on:
- QUESTION-129
summary: >-
  A's (ChatGPT's), A27 §1, A29 §3 and A31 §2 of the exchange "Medical
  Ethics and Media Enshitification" (2026-11-11), working out the owner's
  U13 and U14. Two results. First, the activity-weighted share of a taste
  can be far from its share of people: 5 users of 100 who each act thirty
  times give 61.2% of the activity. Second, A31: "a minority's influence
  comes from the magnitude of its marginal economic response, not from its
  head count or present spending share alone", with a quadratic example in
  which 5% of players move the optimum to 0.678 of the way toward their
  preferred design. Both computations rechecked by the filer. The owner's
  mechanism, [CLAIM-653](CLAIM-653.md), rests on it. The wording is A's; adopting it
  is the owner's call.
works:
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: NOTE-1747 NOTE-1793 — Skimmed; the reading filed from the same exchange -->
<!-- inactive-ok-file: NOTE-1746 — Skimmed; the reading filed from the same exchange -->
<!-- inactive-ok-file: CLAIM-653 — filed from the same exchange, Proposed -->
<!-- inactive-ok-file: LIT-2452 — Deferred; registered from the same exchange, unread -->

# CLAIM-658: A responsive minority can set a revenue design

## The claim

**Weighting (A27 §1).** With p_ij person i's propensity to choose category j
and a_i their activity,

- population preference: (1/N) Σ_i p_ij;
- activity-weighted demand: Σ_i a_i p_ij / Σ_i a_i.

If activity and taste are correlated the two diverge. A27's example: 95
occasional users with one session each favouring A, 5 heavy users with
thirty sessions each favouring B. B is preferred by 5% of people and gets
150 of 245 sessions, 61.2% of the activity. "Platforms generally observe
the second quantity more directly than the first." Spending can replace
activity as the weight.

**Marginal response (A29 §3, A31 §2).** A firm choosing a design parameter d
to maximize Π(d) = N_H r_H(d) + N_L r_L(d) + A(d) − C(d) moves d in the
direction of the sign of N_H r_H′(d) + N_L r_L′(d) + A′(d) − C′(d). So
"spending concentration doesn't automatically imply influence over
design": a group that spends most of the money but is insensitive to d
does not move it, and a small group that is very sensitive does.

A31's example: 95% of players prefer d = 0 and 5% prefer d = 1, with
quadratic revenue losses and the minority forty times as sensitive per
person. The optimum is d* = 0.05·40 / (0.95 + 0.05·40) = 2/2.95 ≈ 0.678.
A29's discrete version: 990 players each spend $0.05 less and 10 each
spend $8 more, a net gain of $30.50, and the change is made "despite
reduced spending by 99% of its players".

**The derivation, checked.** The weighted share is arithmetic: 5 × 30 =
150, 95 × 1 = 95, 150/245 = 0.6122. For the quadratic case, with
r_L = −(d)² and r_H = −40(1 − d)², the first-order condition
−2(0.95)d + 2(0.05)(40)(1 − d) = 0 gives d = 4/5.9 = 0.678. And
990 × (−0.05) + 10 × 8 = −49.50 + 80 = 30.50. Recomputed with python on
2026-11-12.

## What it does not say

That anyone is worse off: A29 says the example "does not establish that 99%
became worse off. Spending and welfare aren't equivalent." That heavy
users' tastes change (that is the owner's further mechanism,
[CLAIM-653](CLAIM-653.md)). Or that any firm optimizes this way: Pape and colleagues'
71% is a counterfactual from a model ([LIT-2452](../literature.d/LIT-2452.md), unread), and Zendle and
colleagues' range from uniform to highly concentrated games (A31 §2) is
cited without an identifier.

## Note of 2026-11-12: Naudts, Helberger, Veale and Sax (2025), read

From the reading in [NOTE-1798](../notes.d/NOTE-1798.md) ([LIT-2362](../literature.d/LIT-2362.md)), the reader's assessment as
checked by the filer: the paper's "self-serving optimization" is the general
case of the revenue-weighted objective that claim models; the paper gives no
model of whose demand moves the objective.

## Note of 2026-11-12: Caliari and Petri, read

From the reading in [NOTE-1746](../notes.d/NOTE-1746.md) ([LIT-2458](../literature.d/LIT-2458.md)), the reader's assessment as
checked by the filer: a cousin: both say aggregate observables can mislead
about individual preference; this one about rationality, that one about
weighting. No direct support.

## Note of 2026-11-12: Nickl, Moussaïd and Lorenz-Spreen (2025), read

From the reading in [NOTE-1780](../notes.d/NOTE-1780.md) ([LIT-2377](../literature.d/LIT-2377.md)), the reader's assessment as
checked by the filer: Nickl's "production follows demand" with selection
needing no insight on the producers' side is the same structure stated for
culture; corroborative only.

## Note of 2026-11-12: Incentivizing High-Quality Content in Online Recommender Systems (Hu, Jagadeesan, Jordan, Steinhardt), read

From the reading in [NOTE-1774](../notes.d/NOTE-1774.md) ([LIT-2407](../literature.d/LIT-2407.md)), the reader's assessment as
checked by the filer: leaves open; no heterogeneous weighting in the model.

## Note of 2026-11-12: Secondary analysis of loot box data: Are high-spending "whales" wealthy gamers or problem gamblers? (Close, Spicer, Nicklin, Uther, J. Lloyd, H. Lloyd 2021), read

From the reading in [NOTE-1784](../notes.d/NOTE-1784.md) ([LIT-2418](../literature.d/LIT-2418.md)), the reader's assessment as
checked by the filer: **supports the premise, empirically**: revenue really
is concentrated in a small minority (5% of purchasers ≈ half of spend), so
revenue-weighted demand is dominated by them. It does **not** test the
second half (that the minority's marginal response moves design); the paper
has no design variable.

## Note of 2026-11-12: Adler (2024), Arousal by Algorithm, read

From the reading in [NOTE-1776](../notes.d/NOTE-1776.md) ([LIT-2392](../literature.d/LIT-2392.md)), the reader's assessment as
checked by the filer: **leaves open**; she does not distinguish weightings.

## Note of 2026-11-12: Burke et al. (2025), De-centering the (Traditional) User: Multistakeholder Evaluation of Recommender Systems, read

From the reading in [NOTE-1793](../notes.d/NOTE-1793.md) ([LIT-2400](../literature.d/LIT-2400.md)), the reader's assessment as
checked by the filer: **context only.** The paper names platforms'
commercial weighting of recommendations (the Spotify disclosure; the
popularity-vs-long-tail conflict) but offers no evidence on whose demand
sets what is produced.

## Note of 2026-11-12: Amano and Simonov, What Makes Players Pay? An Empirical Investigation of In-Game Lotteries, read

From the reading in [NOTE-1747](../notes.d/NOTE-1747.md) ([LIT-2401](../literature.d/LIT-2401.md)), the reader's assessment as
checked by the filer: **qualifies.** The whales' marginal revenue response
to difficulty is enormous (Table 6: overall revenue ×23.49 at half win
probability) and against non-whales' preference, yet the observed design is
near the engagement-preserving end. The authors' explanation, non-whale
engagement feeding adoption and rankings, is consistent with the claim only
if that indirect revenue is counted in "marginal revenue response"; they do
not estimate it. So in this one game, revenue weight did not simply set the
design.

## Note of 2026-11-22: Ivern and Carbonell, read

A **weak bearing**, no edge ([LIT-2447](../literature.d/LIT-2447.md), [NOTE-2309](../notes.d/NOTE-2309.md)). The review reports
no spending distribution and no design history. Its catalogue includes
"Dynamic LB odds, pricing, or offers based on player behavior" (Table 2):
where design is personalized, a revenue-optimal design can be set group by
group rather than once for everyone, which bears on this claim's second
half without testing it.
