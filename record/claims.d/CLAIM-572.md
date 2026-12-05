---
number: 572
status: Active
formerly:
- CLAIM-tmpcyj43
title: 'Shared budgets give disconnected splits'
statement: >-
  When observing and acting draw on one budget, the cheapest readiness
  always buys a whole prefix of the probes and stops where a probe lowers
  the response budget, the splits a fixed budget affords can be
  disconnected, so shifting resources gradually from response to observation
  can pass through splits that are not ready, and stopping when the next
  probe does not pay can miss the optimum
version: 4
history:
- version: 2
  date: '2026-11-06'
  note: >-
    Promoted at the twenty-seventh status review (ADR-057), at the status
    review's ruling (the owner delegated these rulings). CASE-206 leaves
    grounds and illustrates the claim instead: the degree-4 vertex is one
    of its worked cases, and each of its four points is argued in general
    and shown by the triage case without it. Its premises, CLAIM-535,
    CLAIM-570 and CLAIM-574, are Active, no objection is filed, and the
    triage table and the vertex's totals and ready splits were re-checked.
    Nothing in the record meets its defeated_if.
- version: 3
  date: '2026-11-07'
  note: >-
    At the synthesis review of 2026-11-07: the summary's rate of greedy
    stopping is scoped to the systems checked, since a reader's generator
    gave about half where the filer's gave a quarter. No other change.
- version: 4
  date: '2026-12-05'
  note: >-
    At the owner's proposal of 2026-12-05 to tag opportunities for
    novelty and suspected novelty (ADR-tmp9ies6): its theorem, left
    standing against two standard treatments read for LEAD-145;
    point 4 is conceded. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the argument: under nested probe families and a fixed
  standing posture, a system whose least total budget o + a* is reached
  only strictly between two probe costs; or a proof that the affordable
  splits at a fixed budget always form one interval; or that buying
  probes one at a time while each lowers the total always reaches the
  least total. Not defeated by probes that are not nested, by acting that
  also informs (dual control), or by more than one decision, which the
  claim excludes.
tags:
- society-and-governance
- mathematics
- epistemology
- novelty-suspected
date: '2026-11-05'
line:
- readiness
- realizability
- formal-apparatus
rests_on:
- CLAIM-535
- CLAIM-570
- CLAIM-574
complements:
- CLAIM-592
- CLAIM-561
bears_on:
- QUESTION-374
summary: >-
  The assistant's, on the owner's request of 2026-11-05 to investigate
  organizations whose observing and acting draw on one budget. Take
  [CLAIM-535](CLAIM-535.md)'s single decision and give both halves a cost. The
  organization stands in a posture; each circumstance has acceptable
  configurations, each reachable from the posture at some cost; probes
  bought in a fixed order refine what it can tell apart. The acting
  budget it needs, a*(o), is the largest, over what it cannot tell apart
  at o, of the cheapest configuration acceptable throughout. With
  o + a ≤ B, three things follow. The least total is reached at a probe
  cost, never between. The affordable splits can fall apart into
  separate intervals: an organization moving money from response to
  intelligence can pass through splits where it has paid for observation
  it cannot yet use and given up response it still needs. And a probe's
  worth depends on the probes after it, so stopping when the next one
  does not pay misses the least total in about a quarter of the random
  systems checked. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmpai69u THEORY-tmpigkf5 THEORY-tmpnepsm THEORY-tmprajhg — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: THEORY-2045 — Proposed; cited in this filing of 2026-11-19 -->

# CLAIM-572: Shared budgets give disconnected splits

## The model

[CLAIM-535](CLAIM-535.md)'s setting, with costs on both halves.

- **Circumstances and responses.** Circumstances w ∈ W. For each w, a set
  A(w) of acceptable configurations of the organization.
- **Acting.** The organization stands in a posture x₀. Reaching
  configuration y costs r(y), for instance the peak cost of the cheapest
  path from x₀ ([CLAIM-581](CLAIM-581.md)).
- **Observing.** Probes are bought in a fixed order at cumulative costs
  0 = c₀ < c₁ < … < c_k. Each refines the partition of W into what the
  organization cannot tell apart, so the partitions are nested
  ([CLAIM-574](CLAIM-574.md)).
- **Readiness at (o, a).** For every class C of the partition bought with
  o, some configuration acceptable throughout C is reachable within a.
- **The response budget.** The least such a is

    a*(o) = max over classes C of min{r(y) : y ∈ ∩_{w ∈ C} A(w)},

  infinite when some class has no common acceptable configuration. With
  zero costs this is [CLAIM-535](CLAIM-535.md)'s criterion.

One budget: o + a ≤ B.

## The claim

1. **a\* falls in steps at the probe costs.** Finer classes have larger
   common acceptable sets ([CLAIM-535](CLAIM-535.md)'s refinement), so a\*(o) does not
   rise with o. It is constant between consecutive probe costs, because the
   partition is.
2. **The least total is at a probe cost.** B\* = min over i of
   c_i + a\*(c_i). On [c_i, c_{i+1}) the total o + a\*(o) rises with o, so
   observing budget that buys no further probe is pure loss. The
   organization's cheapest readiness buys a whole prefix of the probes.
   B\* is finite at i = 0 exactly when some configuration is acceptable in
   every circumstance, a hedge; its reach cost bounds B\*.
3. **The affordable splits can be disconnected.** At budget B the ready
   splits are the union over i of the intervals from c_i to
   min(c_{i+1}, B − a\*(c_i)). The union need not be one interval.
4. **Marginal reasoning fails.** A probe's contribution,
   a\*(c_{i−1}) − a\*(c_i) − (c_i − c_{i−1}), can be negative while a later
   probe's is large, because a probe may separate nothing that a common
   response cannot already cover until a later one completes the
   separation. Buying probes while each lowers the total can stop short of
   B\*.

## The worked cases

**Triage.** Three kinds of call, W = {1, 2, 3}. Each kind has its own
response, a, b or c, reachable at cost 1; a general response h is
acceptable for all three at cost 5. The first probe, at cost 1, asks
"is it kind 1?"; the second, at cost 1 more, separates 2 from 3.

| o bought | classes | a\* | o + a\* |
|---|---|---|---|
| 0 | {1, 2, 3} | 5 (h) | 5 |
| 1 | {1} {2, 3} | 5 (h for {2, 3}) | 6 |
| 2 | {1} {2} {3} | 1 | 3 |

B\* = 3, by observing fully. At B = 5 the ready splits are o = 0 and o in
[2, 4]; nothing between is ready. An organization at o = 0 that buys the
first probe sees its total rise and stops, at 5 instead of 3.

**The degree-4 vertex** ([CASE-206](../cases.d/CASE-206.md)), as self-individuation:
the "classes" are the vertex's own states, readiness is that everything the
observer identifies is mutually reachable ([CLAIM-570](CLAIM-570.md)'s up-set S), and
a\* is [CLAIM-570](CLAIM-570.md)'s a_S. With the probe costs 1, 2, 3, 4 of the case,
a_S = 1.866, 1.866, 1.866, 1.125, 0, so the totals are 1.866, 2.866,
3.866, 4.125 and 4. The least total, 1.866, is pure acting. At B = 4 the
ready splits are o in [0, 2.134] and o = 4: disconnected.

**Random systems.** Checked with python3 -I on 20,000 random systems of
three to six circumstances, three to seven configurations and one to four
nested probes: the formula for B\* matched a grid search every time; of the
16,180 with a finite B\*, 1,394 had disconnected ready splits at some budget
and 4,103 had greedy stopping short of B\*.

## What it adds

- **To readiness.** A budget split between knowing and responding is not
  a dial to turn smoothly. Its good settings are discrete (a probe
  prefix), can be far apart, and the path between them can pass through
  splits that are worse than either end. A reallocation of this kind is a
  transition with its own threshold, as in [CLAIM-571](CLAIM-571.md), but in budget
  space rather than configuration space.
- **To provisional dispatch** ([CLAIM-561](CLAIM-561.md)). Sending the general
  response early is the hedge at o = 0. Whether it is the cheapest
  readiness depends on the whole probe sequence, not on the next probe.
- **To [CLAIM-535](CLAIM-535.md).** With costs, there is no need to find the coarsest
  sufficient observation. The question is which point on the frontier
  between the two budgets is cheapest, and the answer can be no
  observation at all.

## What it does not say

- **One decision only.** It is not March's exploration and exploitation
  ([LIT-729](../literature.d/LIT-729.md)), which is about returns over time, and it says nothing of
  learning.
- **Acting does not inform.** In dual control (Feldbaum) an action also
  observes; that case is excluded, and its citation is unchecked
  ([CLAIM-535](CLAIM-535.md)).
- **Probes in a fixed order.** Choosing which probes to buy, not only how
  many, is a set-function problem the claim does not treat. The
  disconnection and the failure of greedy stopping already show in the
  fixed order.
- **Economics.** A non-concavity in the value of information is usually
  credited to Radner and Stiglitz; it is not registered here and the
  citation is unchecked. This claim's point 4 is of that family but is
  proved here only in this model.

## Note of 2026-11-05: the DNA origami readings, read across

The assistant's reading across the eight DNA origami readings filed on the owner's request to connect the record's inquiry to DNA origami. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.

Two readings touch the shared budget, neither within its scope. Wagenbauer, Wachauf and Dietz ([NOTE-1637](../notes.d/NOTE-1637.md)) spent on a quality assay and used it to replace a 16-hour ramp with a 1.5-hour three-step schedule of matched quality, observing bought cheaper acting, but across experiments, not within one decision. Rothemund's AFM ([NOTE-1631](../notes.d/NOTE-1631.md)) is an observation that acts on the sample, the converse of the dual-control case the claim excludes, so there the split between the budgets is not even defined.

No status changes.

## Note of 2026-11-07: the price of agreement, from the second synthesis review

On [CASE-206](../cases.d/CASE-206.md)'s vertex the observer's and the system's partitions agree, beyond the trivial corners, only in the window 3 ≤ o < 4, 1.125 ≤ a < 1.866 ([CASE-206](../cases.d/CASE-206.md)'s frontiers; [CLAIM-592](CLAIM-592.md)'s agreement). Under one shared budget o + a ≤ B, the least total that reaches that window is 3 + 1.125 = 4.125. That is more than this claim's cheapest readiness, 1.866, and more than full observation, 4: at B = 4 none of the ready splits lies in the window. So a budget that buys readiness, or one that buys complete observation, need not buy the agreement between outside and inside that picks out the half-branches as individuals. One step from this claim and [CASE-206](../cases.d/CASE-206.md); noted, not filed. No status change.

## Note of 2026-11-19: the exchange "Topological protection explained"

At U30 the owner said the discussion "sounds like we're getting into active learning territory now". A67 §6 and A71 §7 cited this claim rightly and read its triage table (o = 0, a* = 5, total 5; o = 1, a* = 5, total 6; o = 2, a* = 1, total 3) as the elementary case against myopic information objectives: the first probe has negative immediate value, yet the two-probe sequence is cheapest, so "The value of an experience can depend on which future experiences it makes possible" (A71 §7). That is this claim's fourth result, read for learners.

A67 §3's objective, choose an experiment for the expected future work it saves less its cost, is this claim's pricing of observation by the response budget it lowers, carried from one decision to a learner's later tasks. A67 §3 adds that the most informative experiment need not be the best one. The record's thermodynamic account of memory, [THEORY-026](../theory.d/THEORY-026.md), excludes learners that choose their observations; [QUESTION-494](../questions.d/QUESTION-494.md) asks what replaces it.

No status change.

## Note of 2026-11-19: readings for the exchange "Topological protection explained"

Settles ([THEORY-2045](../theory.d/THEORY-2045.md)), skimmed, reports that stopping rules in active learning are intrinsic stability heuristics, and that greedy selection carries a guarantee only for submodular objectives, which active-learning criteria generally are not (§§6.7, 7.3). That is the general setting of this claim's fourth result, that a probe's worth depends on the probes after it, so stopping when the next does not pay can miss the optimum. It is context for the claim, not independent evidence: the claim's result is proved in its own model.

No status change.

## Note of 2026-11-22: dual control read (Meijer and Rantzer), for [LEAD-145](../leads.d/LEAD-145.md)

[LEAD-145](../leads.d/LEAD-145.md) registered and read a standard treatment of dual control,
[LIT-3129](../literature.d/LIT-3129.md) (Meijer and Rantzer, 2026), read in
[NOTE-2352](../notes.d/NOTE-2352.md). This checks the citation this claim's "What it does
not say" flags as unchecked ("In dual control (Feldbaum) an action also
observes; that case is excluded"). Checked: Feldbaum, A. A. (1960/1963),
"Dual control theory", is correctly the origin of the term and of the
probing/caution duality; the review states it in full generality. The
dual-control case is where observing and acting are not two draws on one
budget but the *same* action — probing is acting — so it is the complement
of this claim's separated-budget model, not a rival. The review's
closed-loop identifiability lesson (being optimal can make the informative
directions vanish, forcing exploration away from optimality) is a mechanism
cognate to this claim's: there too, a system must sometimes spend
performance to learn. Context and a checked citation, not evidence; the
claim's theorem stands in its own model. No status change.

## Note of 2026-11-22: value of information read (Whitmeyer), for [LEAD-145](../leads.d/LEAD-145.md)

[LEAD-145](../leads.d/LEAD-145.md) also registered and read a standard treatment of the value of
information, [LIT-3131](../literature.d/LIT-3131.md) (Whitmeyer, 2024), read in
[NOTE-2354](../notes.d/NOTE-2354.md). This checks the other unchecked citation: the
nonconcavity "is usually credited to Radner and Stiglitz". Checked: Radner,
R. and Stiglitz, J. (1984), "A nonconcavity in the value of information",
Bayesian Models in Economic Theory, 5:33–52; Whitmeyer confirms the
attribution and the content. It also locates this claim's fourth result.
Whitmeyer shows the Radner–Stiglitz nonconcavity to depend on how the
amount of information is measured: under a convex-divergence measure and
*efficient* acquisition the value of information is concave with strictly
positive marginal value at zero, while under the *worst* (or a fixed,
committed) acquisition of each amount it is almost never concave and its
marginal value at zero is zero. This claim buys probes in a fixed order at
fixed cumulative costs — a committed, inefficient quantification of the
amount observed — so its "marginal reasoning fails" (point 4) is the
Radner–Stiglitz nonconcavity specialized to a fixed probe schedule. That
marks a limit of the claim's generality — the nonconcavity is a feature of
committing to a probe order, not of the observe/act budget as such — rather
than contradicting it; the claim's own theorem stands. This is the
assistant's reading across (Claude, in this session); adopting it is the
owner's call. No status change.

## Note of 2026-12-04: readings from the exchange on developmental active learning

Readings filed from the exchange give parallels in other settings. None
has a shared observe-and-act budget, so none bears on the mechanism.
- Deep Adaptive Design's two-step example ([THEORY-tmpigkf5](../theory.d/THEORY-tmpigkf5.md)).
- The greedy design that loses to sequential design in the OED survey
  ([THEORY-tmpnepsm](../theory.d/THEORY-tmpnepsm.md)).
- Russell and Wefald's meta-greedy barrier, where search stops though a
  sequence of steps would pay ([THEORY-tmpai69u](../theory.d/THEORY-tmpai69u.md)).

Golovin and Krause ([THEORY-tmprajhg](../theory.d/THEORY-tmprajhg.md)) qualify the claim's setting. A first
probe of negative immediate value violates adaptive monotonicity as well as
diminishing returns, so both hypotheses of their greedy guarantee fail.
The exchange describes this claim accurately.
