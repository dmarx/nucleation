---
number: 1544
status: Active
formerly:
- CLAIM-tmp0978f
title: 'A count of reports cannot tell fewer problems from less reporting'
statement: >-
  If constituents detect D problems and report each with probability p, the
  organization expects R = pD reports and, observing R alone, cannot
  separate a change in D from a change in p; since its own governance moves
  p, an organization that judges its arrangements by the reports they
  receive can misread suppression as success, and a reform that makes
  reporting safer can raise reported failures while lowering actual ones,
  so that a safer organization may at first look more dysfunctional
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the identity: a reporting process in which the expected
  count of reports, observed without any independent measure of detected
  problems or of the reporting rate, determines both. The demonstration
  holds whatever the organization; its consequence for a given
  organization is defeated by an independent measure of D or p there.
tags:
- epistemology
- self-governance
- mathematical-statistics
date: '2026-11-28'
line:
- self-correction
- distributed-agency
works:
- organizational-origins-of-misalignment
grounds:
- LIT-1823
complements:
- CLAIM-619
- CLAIM-1268
- CLAIM-657
- CLAIM-1553
- CLAIM-1559
summary: >-
  A16 §4 and A14 §8 of the exchange "Hyper Palatable Foods Explained"
  (ChatGPT, 2026-11-28), on the owner's U9 and U10. A16 §4: "Under a
  deliberately simple homogeneous reporting model: E[R_t] = p_t D_t. The
  organization observes R_t, but may not independently observe D_t or
  p_t. This produces an identifiability problem"; "Twenty reported
  problems could indicate twenty actual detected problems with complete
  reporting, or eighty detected problems with 25% reporting." A14 §8: "A
  psychologically safer organization may initially appear *more
  dysfunctional* precisely because it is becoming more capable of
  recognizing its dysfunction." The wording is A's (ChatGPT, in the
  exchange "Hyper Palatable Foods Explained"); adopting it is the owner's
  call.
---

<!-- inactive-ok-file: LIT-1823 until 2027-02-28 — Unfetched; a premise this claim depends on (`grounds`): Edmondson 1996 is not read, so ask again whether the claim holds once it is -->
<!-- inactive-ok-file: CLAIM-1268 CLAIM-619 CLAIM-657 CLAIM-1559 CLAIM-1553 — Proposed, Deferred, Unfetched or new; filed or cited in the filing of 2026-11-28 from the exchange "Hyper Palatable Foods Explained" -->

# CLAIM-1544: A count of reports cannot tell fewer problems from less reporting

## The claim

A16 §4: "The crucial point is that governance can modify p_t. If the
organization subsequently evaluates its governing arrangements using R_t,
without adequately accounting for changes in p_t, it can develop
systematically misleading assessments of its own effectiveness." A16 §5
names it an observability problem, after control theory, with a difference
from a fixed sensor: "a human constituent can change its willingness to
report in response to how its previous reports were treated. **The
organization regulates itself through sensors whose communicative behavior
is itself conditioned by that regulation.**"

A14 §8, the "error-reporting paradox": "Suppose an organization introduces
stronger protections for reporting mistakes. The number of reported errors
might initially increase. This does not necessarily mean that the
organization is making more mistakes." "A low rate of complaints can
indicate satisfied constituents, suppressed communication, perceived
futility or some combination of these."

## Derivation

R = pD with p and D unobserved: for any observed R > 0 and any p in (0, 1],
D = R/p fits it exactly, so the pair is not identified from R; A16's
example, 20 = 0.25·80 = 1.0·20, is right. A reform that raises p from p₀
to p₁ while D falls from D₀ to D₁ raises R whenever p₁D₁ > p₀D₀, that is
whenever D₁/D₀ > p₀/p₁: doubling the reporting rate raises reports while
actual problems fall by anything less than half. Identification needs an
independent measure of D (an audit sample, an outcome not routed through
reports) or of p (seeded test problems), which is what A16 §16's first
hypothesis asks for: "Measure independently detected problems before and
after changes in responses to reporting."

## How it stands to the record

- The finding behind A14 §8 is Edmondson's earlier study ([LIT-1823](../literature.d/LIT-1823.md),
  registered and Unfetched), registered for [CLAIM-359](CLAIM-359.md) and [CLAIM-349](CLAIM-349.md) as
  "the nearest observation in the record's reach of control suppressing
  disclosure": hospital units with punitive climates reporting fewer drug
  errors. A cites only "healthcare research"; the claim grounds its
  consequence on [LIT-1823](../literature.d/LIT-1823.md), unread.
- [CLAIM-619](CLAIM-619.md) holds that suppressed challenge reads as success, and [CLAIM-1268](CLAIM-1268.md)
  that monitoring produces the conformity it records; this claim is the
  counting identity under both. [CLAIM-657](CLAIM-657.md)'s two non-censoring routes are
  further ways D and p come apart from what is seen.
- [CLAIM-1559](CLAIM-1559.md) is the same unidentifiability for a distribution: an
  organization meeting p_G(m) ∝ q(m)s_G(m) cannot recover what its members
  hold, q, without the selection s_G. This claim is its one-number case,
  for counts of problems rather than interpretations.
- How governance moves p is [CLAIM-1553](CLAIM-1553.md).

## What it does not say

That more reports mean a healthier organization. The identity cuts both
ways: more reports can be more problems as well.
