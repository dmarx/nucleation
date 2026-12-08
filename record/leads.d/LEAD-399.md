---
number: 399
status: Open
formerly:
- LEAD-tmpt54pv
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
- QUESTION-580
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

# LEAD-399: Set the persistence results of chemical reaction network theory against the production-cycle result

## What it would do

Read Angeli, De Leenheer and Sontag (2007) on siphons and persistence
([LIT-3567](../literature.d/LIT-3567.md)), Deshpande and Gopalkrishnan (2014) on autocatalysis in
reaction networks ([LIT-3575](../literature.d/LIT-3575.md)), and Blokhuis, Lacoste and Nghe (2020) on
the minimal autocatalytic cores ([LIT-3570](../literature.d/LIT-3570.md)), all registered Deferred
from this exchange, with Hordijk and Steel's RAF sets ([LIT-3552](../literature.d/LIT-3552.md),
expected reading [THEORY-2480](../theory.d/THEORY-2480.md)) as the first comparison. Set each against the
production-cycle result ([CLAIM-516](../claims.d/CLAIM-516.md)), and say for each whether it proves,
contradicts or generalizes it, and whether it answers, for catalytic
networks, whether catalytic closure suffices for organizational closure
([QUESTION-580](../questions.d/QUESTION-580.md)).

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

## Note of 2026-12-08: what the run did
<!-- inactive-ok-block: THEORY-tmp5qru2 THEORY-tmpq73w6 THEORY-tmpxaahf THEORY-tmpmatog — Proposed, Rejected or new; entries filed or checked by the lead's run of this date -->

Run on branch claude/lead-399-readings. Read: [LIT-3567](../literature.d/LIT-3567.md) (arXiv preprint, in
full; [NOTE-tmpy5u9i](../notes.d/NOTE-tmpy5u9i.md), [THEORY-tmp5qru2](../theory.d/THEORY-tmp5qru2.md)), [LIT-3575](../literature.d/LIT-3575.md) (arXiv v4; [NOTE-tmp20goq](../notes.d/NOTE-tmp20goq.md),
[THEORY-tmpq73w6](../theory.d/THEORY-tmpq73w6.md)), [LIT-3570](../literature.d/LIT-3570.md) (the authors' HAL deposit, Europe PMC having
answered HTTP 500; [NOTE-tmp7mn5f](../notes.d/NOTE-tmp7mn5f.md), [THEORY-tmpxaahf](../theory.d/THEORY-tmpxaahf.md)). [LIT-3552](../literature.d/LIT-3552.md) is Unfetched:
its one located copy is behind a Cloudflare challenge; its stand-in,
Hordijk (2023), [LIT-tmprh06x](../literature.d/LIT-tmprh06x.md), was read ([NOTE-tmpqhuwn](../notes.d/NOTE-tmpqhuwn.md), [THEORY-tmpmatog](../theory.d/THEORY-tmpmatog.md)).

The lead's question, per work:

- **Angeli, De Leenheer and Sontag**: generalizes neither way; proves the
  converse direction (what vanishes is a siphon), and its sufficient
  condition never applies with turnover, as the lead expected.
- **Deshpande and Gopalkrishnan**: neither proves nor contradicts; their
  self-replicable siphon is [CLAIM-516](../claims.d/CLAIM-516.md)'s cycle, their open "competition" is
  its "not sufficient", and their persistence theorem never applies.
- **Blokhuis, Lacoste and Nghe**: corroborates "necessary, not sufficient"
  ([ARG-tmpby9ai](../arguments.d/ARG-tmpby9ai.md)); does not test the one-member clause, since no core has a
  self-loop under their convention (the lead's third bullet).
- **Hordijk and Steel, via Hordijk (2023)**: the maxRAF of the translated
  system is exactly [CLAIM-516](../claims.d/CLAIM-516.md)'s set of capacities with a cycle among their
  ancestors; structural, not dynamic. [ARG-tmpm6r3x](../arguments.d/ARG-tmpm6r3x.md) (Rejected): the
  literature does not prove [CLAIM-516](../claims.d/CLAIM-516.md).

The correspondence the lead proposed holds for production that vanishes
only when every producer does (siphons are exactly the ancestor-closed
sets) and one way for production needing every producer ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md),
[CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md), scratch/studies/lead-399/). [QUESTION-580](../questions.d/QUESTION-580.md) gets a partial
answer for degenerate RAFs ([CLAIM-tmptl3mq](../claims.d/CLAIM-tmptl3mq.md)). Three expected readings were
checked: [THEORY-2507](../theory.d/THEORY-2507.md) is confirmed and its `promote_when` met; [THEORY-2504](../theory.d/THEORY-2504.md)
and [THEORY-2498](../theory.d/THEORY-2498.md) are corrected by the new readings; [THEORY-2480](../theory.d/THEORY-2480.md) is
confirmed at second hand only.

What remains: a copy of [LIT-3552](../literature.d/LIT-3552.md) (the owner may supply one); the mapping of
capacities onto species or catalysts, which the run fixed one way and
flagged; and whether a RAF of two or more mutually catalysing members can
meet [CLAIM-395](../claims.d/CLAIM-395.md)'s slow and fast dependences. Status and stage are the
owner's.
