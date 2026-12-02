---
number: 832
status: Proposed
formerly:
- CLAIM-tmpninc2
title: 'With τ < 2 the typical event misleads'
statement: >-
  When event sizes fall as s^(−τ) with τ < 2, small events make up most of
  the count and rare large events most of the total, so the typical event
  misrepresents the aggregate; near a critical cascade most cascades stay
  tiny while the mean size diverges
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A size density s^(−τ) with 1 < τ < 2 on [1, s_max] in which the share
  of the total carried by sizes above any fixed fraction of s_max does not
  tend to a positive constant as s_max grows; or a Poisson cascade near
  R = 1 in which the largest few per cent of cascades do not carry most
  of the events.
tags:
- probabilistic-modeling
- complex-systems
date: '2026-11-21'
line:
- formal-apparatus
grounds:
- CASE-303
summary: >-
  A's, from A7 §3 and A8 §3 and §7 of the exchange "Rich Get Richer Power
  Laws" (2026-11-20), developing the owner's U5. Probability per
  logarithmic bin goes as s^(1−τ) and total size per bin as s^(2−τ). For
  τ < 2 the large scales carry the aggregate. "Most observations are
  small" differs from "most of the total activity comes from small
  observations". At R = 1, 37% of Poisson cascades are single events
  while the mean is infinite. The assistant adds the finite numbers A
  does not give (ledger gap): at R = 0.99 the cascades above 1,000 are
  1.7% of cascades and 76% of all events. The wording is A's (the other
  assistant in the exchange "Rich Get Richer Power Laws", A7 and A8);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3035 THEORY-2170 THEORY-2171 — Proposed, Deferred or new; the readings of 2026-11-22 and the entries they bear on -->
<!-- inactive-ok-file: CASE-303 CLAIM-840 CLAIM-829 — Proposed or new; the case and claims filed with this one from the same exchange -->

# CLAIM-832: With τ < 2 the typical event misleads

## The claim (A7, A8)

A7 §3: "A sparse tail need not be insignificant." For a density
p(s) ∝ s^(−τ), the probability in a logarithmic interval goes as
s·p(s) ∝ s^(1−τ). The total magnitude in it goes as "**s²p(s) ∝
s^(2−τ)**". For 1 < τ < 2, "Larger scales increasingly dominate total
magnitude". At τ = 2, "Each logarithmic size interval contributes roughly
equally". For τ > 2, "Smaller scales contribute more total magnitude".
Critical branching has τ = 3/2, and its mean below criticality,
E[S] = 1/(1 − R), diverges as R → 1⁻. So two readings of the owner's U5
([CLAIM-840](CLAIM-840.md)) part:

- "**Most observations are small:** Often true near criticality."
- "**Most of the total activity comes from small observations:** Not
  necessarily true."

A8 §3 gives the cascade numbers: at R = 1, "about 37% of all cascades
consist of a single event. Yet the expected total cascade size is
infinite." Between R = 0.99 and 0.999, "the probability of a single-event
cascade barely changes, yet the average cascade size increases tenfold.
**The approaching transition is much more apparent in the extreme events
than in the most common ones.**" A8 §7: "Its modal behavior and its
aggregate behavior can be dominated by completely different parts of the
distribution … characterizing a system by a representative event can be
misleading."

## Checked, with the finite numbers (the assistant's)

A says a system "may" be dominated by rare large events but gives no
finite estimate. For the Poisson cascade at R = 0.99 ([CASE-303](../cases.d/CASE-303.md)),
computed from the Borel law:

| cascades larger than | share of cascades | share of all events |
|---|---:|---:|
| 10 | 23.8% | 98.0% |
| 100 | 7.1% | 92.6% |
| 1,000 | 1.7% | 75.6% |
| 10,000 | 0.17% | 31.8% |

For a pure power law with τ = 3/2 cut off at s_max, the share of the
total from sizes above s_max/100 is (s_max^(1/2) − (s_max/100)^(1/2)) /
(s_max^(1/2) − 1), which tends to 0.9 as s_max grows. A tenth of the
log-range carries most of the total, however large the system. A8 §7's
"In a finite system, those moments become strongly dependent on the
largest accessible scales" is this.

## What it does not say

- Not that every near-critical system is dangerous. A8 §7: "That doesn't
  mean every critical system is dangerous or unstable".
- Not that τ < 2 is general. Percolation clusters in two dimensions have
  τ ≈ 2.055 (A5 §2). There the sites per logarithmic bin fall slowly with
  size, though the mean size of the cluster a given site belongs to still
  diverges at p_c, since s³n_s ∝ s^(3−τ) grows.
- The complement on the scale side is [CLAIM-829](CLAIM-829.md): the bulk stays put
  while the tail lengthens.

## Note of 2026-11-22: Dandi and colleagues, read

Dandi and colleagues ([LIT-2983](../literature.d/LIT-2983.md), [NOTE-2258](../notes.d/NOTE-2258.md), [THEORY-2170](../theory.d/THEORY-2170.md)):
**background.** After one large step the feature covariance's bulk grows
"longer tails", which the authors tie to "previous empirical observations
... that heavier tails can emerge after feature learning", citing Martin
and Mahoney and Wang, Engel and colleagues ([LIT-3035](../literature.d/LIT-3035.md), registered),
shown "in this particular instance" only. No relation.

## Note of 2026-11-22: Park and colleagues, read

Park and colleagues ([LIT-2990](../literature.d/LIT-2990.md), [NOTE-2260](../notes.d/NOTE-2260.md), [THEORY-2171](../theory.d/THEORY-2171.md)):
**background.** Their route to heavy-tailed weight spectra under SGD,
Σ = H⁻¹FH⁻¹ with a power-law Hessian density near zero, is by their account
"purely schematic" and "highly heuristic". No relation.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A18 §7

A18 §7 (ChatGPT, 2026-11-30): the claim "states in its front matter that
for an event-size distribution proportional to s^(−τ), with τ<2, small
events dominate the count while large events dominate the total. Its body
gives the correct narrower interval: 1<τ<2." Per logarithmic interval the
count goes as s^(1−τ) and the total as s^(2−τ), so the two favour opposite
ends only for 1 < τ < 2; below τ = 1 large sizes dominate both. The
assistant checked this; it is right, and the defeater already says 1 < τ
< 2. A's disposition: "A narrow correction to the statement ... Its body
already contains the necessary condition, so no new claim is needed." The
assistant would propose the same: the statement and title to read 1 < τ <
2. The critical branching case, τ = 3/2, is untouched. The change waits on
the owner.
