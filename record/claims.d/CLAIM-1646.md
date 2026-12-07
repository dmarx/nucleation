---
number: 1646
status: Active
formerly:
- CLAIM-tmpq8c9r
title: 'A trade-off that holds over every affordable option can be an artefact of scarcity, and the options in view cannot tell'
statement: >-
  An implication among demands that holds over every configuration
  affordable at a budget can hold only because the affordable
  configurations bundle the demands, and nothing in those configurations
  tells it from an implication that holds at every budget, since the two
  agree on all of them and differ only on configurations above the
  budget; so a party who judges from the options in view will meet a
  scarcity-made trade-off as a necessity, and whether a trade-off is
  necessary is settled only by looking for a configuration beyond the
  present budget that unbundles it, which inquiry or assistance can do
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
  An error in the derivation: a case in which the incidence of demands on
  the affordable configurations alone determines whether an implication
  valid there is valid at every budget, so that a scarcity implication can
  be told from a structural one without looking beyond the budget; or a
  showing that implications valid on the affordable configurations are,
  for the demands at issue, always valid without a budget, so that
  scarcity never bundles them. Not defeated by vacuous implications (a
  set of demands no affordable configuration meets implies every demand),
  which the claim sets aside.
tags:
- society-and-governance
- logic
- ethics
date: '2026-12-02'
line:
- realizability
- dependence-and-domination
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-564
- CLAIM-586
complements:
- CLAIM-747
- CLAIM-361
summary: >-
  A75 §2.4 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), on [CLAIM-564](CLAIM-564.md): "This
  result gives us a formal account of how an existing organization can make
  contingent trade-offs appear necessary", with a privacy example that is
  A's. [CLAIM-564](CLAIM-564.md)'s body already separates structural from scarcity
  implications; the step from an implication to its appearing necessary to
  someone, which A leaves unstated, is filled by the assistant as an
  indistinguishability on the options in view. The wording is A's
  (ChatGPT, at A75 of the exchange "Branch · Branch · Propose Executive
  Summaries"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-747 — Proposed; the held claim that options are not a neutral baseline -->

# CLAIM-1646: A trade-off that holds over every affordable option can be an artefact of scarcity, and the options in view cannot tell

## The claim

A75 §2.4, after deriving [CLAIM-564](CLAIM-564.md)'s antitone implications: "As resources
become more restricted, additional implications can arise." Its example:

| Available arrangement | Convenient | Shares personal data |
|---|---|---|
| Existing low-cost service | Yes | Yes |
| Private alternative | No | No |
| Developed privacy-preserving service | Yes | No |

"Under a restricted budget excluding the third arrangement, convenience
implies data sharing among the available choices. Once the
privacy-preserving arrangement becomes realizable, that implication
disappears. The earlier implication reflected the organization of scarcity
rather than an inherent relationship between convenience and disclosure."
And: "**This result gives us a formal account of how an existing
organization can make contingent trade-offs appear necessary.**" A sets
aside the vacuous case, as this claim does.

## The derivation

[CLAIM-564](CLAIM-564.md) holds the formal part. With Q(b) the configurations affordable at
b and Ψ_b(S) those in Q(b) meeting every demand in S, an implication S → T
is valid at b when Ψ_b(S) ⊆ Ψ_b(T); it is then valid at every lower budget,
and one valid at b and not without a budget "holds only because the
affordable configurations bundle the demands" (its corollary 3, the
counterpart of [CLAIM-586](CLAIM-586.md)'s split between being short of resources and
being structurally frustrated).

What A's "appear necessary" needs, and [CLAIM-564](CLAIM-564.md) does not state, is why
the bundling looks like necessity. The assistant's step: whether S → T
holds at b is fixed by the incidence on Q(b); whether it holds without a
budget depends on configurations outside Q(b) as well. Two architectures
that agree on Q(b), one with an unbundling configuration above b and one
without, give the same incidence on everything affordable and differ in
whether the implication is structural. So no evidence drawn from the
affordable options tells a scarcity implication from a structural one.
In [CASE-212](../cases.d/CASE-212.md), at 1 ≤ b < 2 the implications 2 → 3 and 3 → 2 hold over both
affordable configurations; the configurations that break them, q₁₂ and
q₁₃, cost 2 and 3 and are invisible at that budget.

A party, or an assessor, who reasons from the options in view has, on
that evidence, a necessity. The test is a search above the budget, which
is A's positive reading: "A service can help its consumers investigate
whether the conditions attached to an important capability are genuinely
unavoidable or merely consequences of the presently available
organization."

## Where it meets the record

- [CLAIM-747](CLAIM-747.md): the options in view may have been narrowed by the
  relationship that offers them, so the necessity they display can be
  produced as well as found. This claim says why the narrowing passes for
  necessity; [CLAIM-747](CLAIM-747.md) says what follows for justification.
- [CLAIM-361](CLAIM-361.md): unbundling meets the original demands together and is relief;
  resolving the trade-off by giving up the privacy demand is not.

## What it does not say

- Not that every trade-off is contingent: implications valid without a
  budget hold at every budget ([CLAIM-564](CLAIM-564.md)).
- Not that the unbundling configuration is reachable, or affordable to
  build: that is [CLAIM-560](CLAIM-560.md)'s and [CLAIM-571](CLAIM-571.md)'s separate question.
- Not that people do in fact take such trade-offs for necessities; it
  says the options in view give them no ground to do otherwise. The
  privacy example is A's illustration, not evidence.
