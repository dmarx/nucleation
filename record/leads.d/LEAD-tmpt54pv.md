---
status: Open
title: 'Set the persistence results of chemical reaction network theory against the production-cycle result'
version: 1
stage: idea
delegation: human
urgency: medium
method:
- reading
- formal
tags:
- mathematics
- complex-systems
- philosophy-of-biology
date: '2026-12-05'
line:
- formal-apparatus
- distributed-agency
advances:
- CLAIM-516
- QUESTION-tmppb3lo
summary: >-
  A's recommendation at A7 §12 of the exchange "Nucleation's account of an
  organism, and the literature around it" (ChatGPT, pasted 2026-12-05),
  which A ranks first among its neighbourhoods: chemical reaction network
  theory "offers technical results that can potentially be imported
  directly rather than merely interpreted by analogy". A names the results
  without stating one; the correspondence below, between a siphon and the
  production graph of [CLAIM-516](../claims.d/CLAIM-516.md), is the assistant's, unchecked. The wording
  of the plan is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---

# LEAD-tmpt54pv: Set the persistence results of chemical reaction network theory against the production-cycle result

## What it would do

Read Angeli, De Leenheer and Sontag (2007) on siphons and persistence
([LIT-tmp8gsop](../literature.d/LIT-tmp8gsop.md)), Deshpande and Gopalkrishnan (2014) on autocatalysis in
reaction networks ([LIT-tmprlskm](../literature.d/LIT-tmprlskm.md)), and Blokhuis, Lacoste and Nghe (2020) on
the minimal autocatalytic cores ([LIT-tmpezviu](../literature.d/LIT-tmpezviu.md)), all registered Deferred
from this exchange, with Hordijk and Steel's RAF sets ([LIT-tmpsw213](../literature.d/LIT-tmpsw213.md),
expected reading [THEORY-tmp2buan](../theory.d/THEORY-tmp2buan.md)) as the first comparison. Set each against the
production-cycle result ([CLAIM-516](../claims.d/CLAIM-516.md)), and say for each whether it proves,
contradicts or generalizes it, and whether it answers, for catalytic
networks, whether catalytic closure suffices for organizational closure
([QUESTION-tmppb3lo](../questions.d/QUESTION-tmppb3lo.md)).

## The correspondence to check

A says the results can be imported and does not say how. The assistant
expects this route ([ADR-137](../decisions.d/ADR-137.md): the gap is A's, the fill is the assistant's,
and it is a hypothesis until the reading checks it):

- **A siphon is a set whose absence is self-perpetuating.** In a Petri
  net, a set S of species is a siphon when every reaction that produces a
  member of S consumes a member of S, so the face where all of S is zero is
  invariant. In [CLAIM-516](../claims.d/CLAIM-516.md)'s model, production "vanishing as its producers
  do" makes a set of capacities a siphon when each member's production
  needs a producer in the set. A set closed under the ancestor relation is
  then a siphon, and the claim's extinction of an acyclic architecture
  reads as the dynamics reaching that face.
- **The sufficient condition for persistence would not apply.** Angeli,
  De Leenheer and Sontag show persistence for conservative networks in
  which every siphon contains the support of a conservation law. With
  turnover at a positive rate on every capacity, as [CLAIM-516](../claims.d/CLAIM-516.md) assumes,
  nothing is conserved, so their condition never holds. That matches the
  claim's finding that a cycle is necessary and not sufficient: persistence
  has to come from the rates, not from the structure.
- **The minimal cores would test the claim's last clause.** Blokhuis,
  Lacoste and Nghe classify minimal autocatalytic cores into five types. If
  any core is a single species catalysing its own production, it is
  [CLAIM-516](../claims.d/CLAIM-516.md)'s one-member cycle, which the claim says is not closure. The
  reading would say which cores have two or more members.

## What is not yet settled

Whether the record's capacities map onto species or onto catalysts. The
claim's constraints act like catalysts, conserved at the time scale of the
reactions they constrain ([CLAIM-395](../claims.d/CLAIM-395.md)), and a Petri net does not separate
catalysts from reactants unless the net is written to.
