---
status: Rejected
title: 'The siphon, autocatalytic-siphon and RAF results, by formal application, do not prove that persistent capacities need a production cycle'
statement: >-
  Angeli, De Leenheer and Sontag's boundary and persistence theorems
  (THEORY-tmp5qru2), Deshpande and Gopalkrishnan's split of critical
  siphons into drainable and self-replicable ones (THEORY-tmpq73w6), and
  the RAF definition and algorithm (THEORY-tmpmatog), applied to the
  production model written as a reaction network, do not prove CLAIM-516:
  they give its necessary condition in structural form, a siphon or RAF
  holding a cycle, but none proves that capacities without a cycle among
  their ancestors decay, and the two persistence conditions never hold for
  a model with turnover
version: 1
form: formal-application
grounds:
- THEORY-tmp5qru2
- THEORY-tmpq73w6
- THEORY-tmpmatog
concludes:
- CLAIM-516
tags:
- mathematics
- complex-systems
date: '2026-12-08'
line:
- formal-apparatus
- distributed-agency
summary: >-
  The support judgement [LEAD-399](../leads.d/LEAD-399.md) asked for: whether the reaction-network
  literature already proves what [CLAIM-516](../claims.d/CLAIM-516.md) states. It does not, so the
  argument from it is Rejected. [CLAIM-516](../claims.d/CLAIM-516.md)'s standing lives in its own
  proof (warrant demonstrated) and is untouched; what the literature shares
  with it is held in [CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md). [CLAIM-516](../claims.d/CLAIM-516.md)'s summary, that its result
  is "known in substance from autocatalytic-set theory", is right about
  the structure and not about the dynamics. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp5qru2 THEORY-tmpq73w6 THEORY-tmpmatog CLAIM-tmpq6a70 — Proposed; the readings applied and the claim that holds what they share with the conclusion -->

# ARG-tmpm6r3x: The siphon, autocatalytic-siphon and RAF results, by formal application, do not prove that persistent capacities need a production cycle

## The inference

Map [CLAIM-516](../claims.d/CLAIM-516.md)'s capacities onto species, production onto catalytic
reactions and turnover onto decay ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md)). Then:

- Angeli, De Leenheer and Sontag prove that the set vanishing at a limit
  point is a siphon, here an ancestor-closed set: whatever dies takes its
  producers with it. [CLAIM-516](../claims.d/CLAIM-516.md) needs the other direction, that whatever has
  no cycle among its ancestors dies. Their sufficient condition for
  persistence needs a conservation law in every siphon, and decay leaves
  none.
- Deshpande and Gopalkrishnan prove persistence when no siphon is
  drainable; with decay every set is drainable. Their self-replicable
  siphons are [CLAIM-516](../claims.d/CLAIM-516.md)'s cycles, but they prove no extinction result for
  siphons that are drainable and not self-replicable.
- The RAF algorithm returns exactly the capacities with a cycle among their
  ancestors, but a RAF is structural: it says which capacities could be
  sustained, not that the others decay.

So the readings carry [CLAIM-516](../claims.d/CLAIM-516.md)'s necessary condition as a structural
condition and not the theorem.

## Critical questions

- **Does the mapping premise hold?** For "or" production, the reading of
  [CLAIM-516](../claims.d/CLAIM-516.md)'s hypothesis that production vanishes as all producers do, yes,
  exactly ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md), [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md)); for "and" production the
  siphons are more numerous and the conclusion is the same. Other
  translations (consuming producers, separate catalyst species) would give
  other networks; none would add an extinction theorem the papers lack.
- **Are the model's assumptions met?** Partly. Angeli, De Leenheer and
  Sontag need autonomous real-analytic monotone rates, Deshpande and
  Gopalkrishnan mass action; [CLAIM-516](../claims.d/CLAIM-516.md) allows continuous rates and
  time-varying decay. Where they are met, the results still do not give
  extinction.
