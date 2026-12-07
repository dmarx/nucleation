---
number: 1652
status: Active
formerly:
- CLAIM-tmptkuii
title: "A rule's precedence in a model's context does not settle its effect where the model classifies its applicability"
statement: >-
  Where the model a rule governs is itself what classifies whether a
  circumstance falls under the rule, or whether an exception or an earlier
  authorization applies, the rule's precedence within its jurisdiction
  does not settle its effect on the model's conduct: a change in that
  classification widens the actions permitted in a circumstance from those
  the rule allows to all available ones while the rule and its precedence
  stay intact, so the presence of a rule in a model's context or
  constitution, however high its declared precedence, cannot by itself
  show that the rule governs what the model does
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
  An error in the construction: a case in which the admissible actions are
  the rule's permitted set where the rule is classified as applying and all
  actions where it is not, and a change in the classification of a
  circumstance from applying to not applying leaves its admissible actions
  unchanged while the rule's permitted set there is a proper subset of the
  available actions. That models in practice classify applicability
  faithfully would bound the claim's importance, not defeat it.
tags:
- agency
- society-and-governance
- philosophy-of-technology
date: '2026-12-02'
line:
- will-organization
- distributed-agency
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-057
- CLAIM-086
summary: >-
  A64 §§10.5.2 to 10.5.4 of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), Proposition
  10.1, applied to "the steering of an individual LLM". It specializes
  [CLAIM-057](CLAIM-057.md) and [CLAIM-086](CLAIM-086.md), with [ARG-001](../arguments.d/ARG-001.md)'s Northstar construction, to a rule
  carried in a model's context where the governed model holds the
  jurisdictional classification. Filed as a claim rather than a note on
  [CLAIM-086](CLAIM-086.md) so that the manuscript's answer to constitution-carried
  steering has its own entry. The wording is A's (ChatGPT, at A64 of the
  exchange "Branch · Branch · Propose Executive Summaries"); adopting it is
  the owner's call.
---

# CLAIM-1652: A rule's precedence in a model's context does not settle its effect where the model classifies its applicability

## The construction

A64 §10.5.2: circumstances X, available actions U, a classification
J: X → {0, 1} of whether the rule applies, and K(x) ⊆ U the actions the rule
permits where it applies. The admissible actions are A(x) = K(x) if
J(x) = 1, and A(x) = U if J(x) = 0. "The rule can possess absolute
precedence whenever J(x) = 1. Nevertheless, a process capable of changing J
can alter the effective domain of the constraint without changing K." A
circumstance moved from J(x) = 1 to J(x) = 0 has its admissible actions
widened from K(x) to U. "The rule remains formally intact. Its operative
significance changes." Proposition 10.1: "The precedence of a rule within
its declared jurisdiction does not independently determine its effective
constraint upon activity when the classification defining its jurisdiction
can itself be transformed."

§10.5.3 adds an exception variable E, the rule applying only where
J(x) = 1 and E(x) = 0, so that "authority over E can alter the effective
constraint even where the rule and its jurisdiction remain unchanged".

## The application

A64 §10.5.4:

> Suppose a service maintains a rule requiring consultation before
> performing consequential external operations.
>
> The service must determine which operations count as consequential.
>
> It must determine whether an earlier authorization remains applicable.
>
> It must determine whether the present circumstance falls within an
> exception.
>
> It may also participate in proposing changes to these definitions.
>
> The service can remain formally subject to the consultation requirement
> while acquiring increasing discretion over the conditions under which
> consultation occurs.

"The relevant issue is not merely whether the rule remains present in
memory. It concerns the governance of the processes interpreting and
applying it." The architecture A proposes: "independent enforcement, scoped
permissions, reviewable classifications and protected authorization
pathways".

## What it adds to the record

[CLAIM-057](CLAIM-057.md) holds that precedence, jurisdiction and suspension vary apart, in
its own words "a formally absolute safety rule whose practical significance
is weak because another process controls entry into the domain". [ARG-001](../arguments.d/ARG-001.md)
shows it on Northstar, where moving severity classification changes
outcomes. [CLAIM-086](CLAIM-086.md) holds that a constraint may govern conduct without
governing the conditions of its own authority. What this claim adds is the
case in which the process that controls entry is the one the rule governs.
The model is the classifier of J and E, so its precedence-ranked rules
constrain it only as far as its own classifications let them. That is why
the claim is the record's answer to steering a model by a constitution or
system prompt: ranking a principle first answers the precedence question
and leaves jurisdiction and exception with the steered model.

## What it does not say

- That models misclassify applicability, or do so strategically. The
  construction shows what the rule's precedence fails to fix, not that the
  gap is exploited.
- That in-context rules are ineffective. They can constrain a great deal
  where the model's classification is faithful or where J and E are
  reviewed or enforced from outside.
