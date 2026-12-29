---
number: 664
status: Active
formerly:
- CLAIM-tmp8qsef
title: 'The record computes no withdrawals'
short_label: "Retraction by judgment"
statement: >-
  The record computes no withdrawals: retiring an entry reports what rests
  on it and leaves whether each dependant falls to a judgment, and, since
  its relations record support of unrecorded strength rather than
  justifications taken as sufficient, no rule reading only the support graph
  and the entries' statuses could make that judgment correctly
version: 4
history:
- version: 1
  date: '2026-11-12'
  note: Filed from the exchange "luria experiment design", in A's words.
- version: 2
  date: '2026-11-12'
  note: >-
    Narrowed after the readings of 2026-11-12 of de Kleer's ATMS
    (THEORY-1778), Doyle's TMS (THEORY-1753, standing in for
    LIT-2291) and Lesser and Erman's Hearsay-II retrospective
    (THEORY-1810). Version 1 said no graph-only rule could decide
    withdrawals, without saying of which graphs. Where every edge is a
    justification taken as sufficient, a rule reading only the graph and
    which assumptions are retired does compute what still holds: that is
    what a truth maintenance system does, and the ATMS's labels are
    "consistent, sound, complete and minimal with respect to the
    justifications". The impossibility is now stated for the record's
    relations, which are not of that kind, and the two readings that mark
    the limit carry `bounds` to this claim. The derivation from CLAIM-293
    is unchanged. One decision, in place of three overlapping notes.
- version: 3
  date: '2026-11-18'
  note: >-
    Promoted at the status review of 2026-11-18, at the status review's
    ruling (the owner delegated these rulings; ADR-057), which adopts
    A's wording as narrowed in version 2. Its one premise, CLAIM-293, is
    Active; no objection names it; nothing in the record meets its
    defeat condition, since the record retracts nothing when an entry is
    retired and its relations are not justifications taken as
    sufficient. The derivation was checked: two records CASE-089 makes
    identical in graph and statuses give any graph-only rule one input,
    and the right verdicts differ. The Proposed readings that mark its
    limit (THEORY-1753, THEORY-1778) carry `bounds`, which is not
    support, and THEORY-1780 corroborates it. The text is unchanged.
- version: 4
  date: '2026-11-26'
  note: note
role: thesis
warrant: demonstrated
defeated_if: >-
  The configured record does retract a dependant automatically when what it
  rests on is retired, so the first half is false of it; or a rule that
  reads only the support graph and the entries' statuses decides correctly,
  in both of CASE-089's worlds, whether the conclusion should be withdrawn,
  which would contradict CLAIM-293. Also defeated if it only restates
  CLAIM-293 and CLAIM-479 with nothing added: the addition is that the
  reporting design is what CLAIM-293 requires of any record whose relations
  carry no weights, not a shortfall against a truth-maintenance system.
  Not defeated by a reasoner that reads more than the graph, likelihoods or
  dependence models, deciding correctly; the claim is about the graph. Not
  defeated by a truth maintenance system deciding correctly over
  justifications taken as sufficient (de Kleer, Doyle): the claim excludes
  that case. Defeated if the record's own relations are shown to be such
  justifications, so that retiring every `rests_on` and `grounds` target of
  a claim settles that it falls.
tags:
- epistemology
- logic
- design-rationale
date: '2026-11-12'
line:
- records-of-inquiry
- record-as-apparatus
works:
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
rests_on:
- CLAIM-293
bears_on:
- QUESTION-458
- QUESTION-108
summary: >-
  A's, stated four times in the exchange "luria experiment design"
  (2026-11-10): A20 §3, "Unlike a full truth-maintenance reasoner, Luria
  does not automatically calculate which beliefs should be withdrawn. It
  exposes structure and maintenance obligations to human judgment"; A27;
  A45 §9, citing [CLAIM-293](CLAIM-293.md); and A50 §7, against Doyle's and de Kleer's
  truth maintenance and AGM revision ([LIT-2291](../literature.d/LIT-2291.md), [LIT-2320](../literature.d/LIT-2320.md), [LIT-1050](../literature.d/LIT-1050.md)). A
  presents it as a boundary on what luria can claim. The derivation here
  makes it also a reason for the boundary: by [CLAIM-293](CLAIM-293.md), a rule reading
  only the unweighted graph would retract wrongly in one of two worlds the
  graph cannot tell apart. The wording is A's; adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations THEORY-2672 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations THEORY-1778, THEORY-1753, THEORY-1810 — LIT-2291 Unfetched, Doyle's IJCAI-79 summary read in its place; the readings are Proposed, filed 2026-11-12 -->
<!-- pattern-ok-file: retired-citations THEORY-1737, THEORY-1741, THEORY-1763, THEORY-1780 — filed from the exchange "luria experiment design", Proposed or Deferred; cited as filed alongside this entry -->

# CLAIM-664: The record computes no withdrawals

## The claim

From the exchange "luria experiment design"
(https://chatgpt.com/share/6af35bfc-35f8-83e9-a63d-d594703eabda). A27:
"Luria is not a logical truth-maintenance engine. It can expose relevant
dependencies and status changes, but it cannot automatically decide that
every downstream conclusion is false." A45 §9: "Luria's typed relations and
validation mechanisms do not by themselves determine how rational belief
should change."

**What the record does.** The relation that carries dependence says what
retiring its target leaves and does nothing about it: `rests_on` is
"another of the record's own claims this one could not stand without …
Retired, it leaves this claim needing another route" (docs/record.md,
from luria.yaml). `corroborates` says the other claim "loses support, not
its footing" ([ADR-044](../decisions.d/ADR-044.md)). The `argument` chain walks the dependants. No status changes
because another did. A truth
maintenance system ([LIT-2291](../literature.d/LIT-2291.md), [LIT-2320](../literature.d/LIT-2320.md)) or an AGM revision operator
([LIT-1050](../literature.d/LIT-1050.md)) computes the new belief set instead.

**Why no graph-only rule could replace the judgment.** [CLAIM-293](CLAIM-293.md), from
[CASE-089](../cases.d/CASE-089.md): two records with the same edges, E₁ → H ← E₂, where discounting
E₁ leaves H at odds of 20:1 in one and 1.1:1 in the other. Take any rule
that decides, from the support graph and the entries' statuses alone,
whether H is withdrawn when E₁ is retired. The two records give it the
same input, so it gives the same verdict in both, and the verdict is wrong
in one of them under any standard that keeps H at 20:1 and withdraws it at
1.1:1. So a record
whose relations carry no weights cannot compute withdrawals correctly
from them, and reporting the dependants for a judgment that reads the
evidence is what such a record can soundly do.

**Where a graph-only rule does suffice.** The argument needs the edges to
carry evidence whose strength the graph does not record. Where every edge
is a justification taken as sufficient, a graph-only rule exists and is
the truth maintenance system. In Doyle's TMS a node "is believed if at
least one of these justifications is valid", and a support-list
justification is valid "if each node in its inlist is in"
([THEORY-1753](../theory.d/THEORY-1753.md)); de Kleer's ATMS keeps each datum's label "consistent,
sound, complete and minimal with respect to the justifications"
([THEORY-1778](../theory.d/THEORY-1778.md)). Both are correct relative to justifications the
problem solver supplies and stipulates sufficient; neither weighs them.
Even there the choice of what to withdraw on a contradiction is a choice:
Doyle's backtracker "may be mistaken in its assignment of blame to that
assumption". The record's relations are not justifications of that kind.
`rests_on` names a premise a claim "could not stand without", a necessary
premise and not a sufficient one, and `corroborates` and `grounds` carry
evidence of unrecorded strength, which is [CASE-089](../cases.d/CASE-089.md)'s situation. So the
impossibility holds for the record as configured, and would fail for a
record whose relations were redefined as sufficient justifications; that
redefinition, not a cleverer rule, is what a truth-maintenance reading of
the record would need.

Practice points the same way without testing the claim. Hearsay-II's
designers built automatic re-evaluation of credibility through the
support network and dropped it: in the later configuration "hypothesis
credibility is never modified in an explicit sense; rather, new and
different hypotheses are created", since the state held at a hypothesis
"does not adequately characterize the state(s) of the hypothesis
network(s) connected to it" ([THEORY-1810](../theory.d/THEORY-1810.md)). That is an automatic
propagation scheme over weighted support given up in use, not a proof
that none is correct.

## What it does not say

- Not that the record should weight its edges. [CLAIM-293](CLAIM-293.md) leaves that as a
  design question, and the owner objected to turning to it.
- Not that the judgment is made well. [CLAIM-479](CLAIM-479.md): a relation's rigidity is
  "not evidence that the dependency it records is sound". The record only
  says where a judgment is owed.
- Not that a reasoner over richer records could not compute withdrawals.
  A50's proposed test, a plain record, the record, a truth-maintenance
  system and the record with an external reasoner on formally specified
  tasks, would separate "what the record preserves from what the reasoning
  algorithm computes".

## Note of 2026-11-12: the readings on withdrawal

Read on 2026-11-12 among the works of the exchange "luria experiment design"; each reading's NOTE and THEORY hold the detail.

Version 2 narrows the claim on de Kleer's, Doyle's and the Hearsay-II
readings; its history says how. The other readings that touch it:

- **Jung et al.** ([THEORY-1780](../theory.d/THEORY-1780.md)): MEME's Absence task is this claim's
  situation, a support changed and no rule saying what follows, where the
  correct state is "uncertain"; its Cascade task is the case where a stated
  rule decides. Systems that fail hold the dependency and never surface it,
  which supports the value of reporting dependants.
- **Reiter** ([THEORY-1741](../theory.d/THEORY-1741.md)) and **Hu, Wang and McAuley**
  ([THEORY-1737](../theory.d/THEORY-1737.md)): a logical rule computes which assumptions to withdraw
  given a complete system description; a test in which a newer fact
  withdraws an older one measures what the record leaves to judgment.
  Contrast classes, not evidence against the claim.
- **Xu et al.** ([THEORY-1771](../theory.d/THEORY-1771.md)): A-MEM rewrites neighbouring notes
  automatically, the propagation this claim says the record declines, and
  reports no check of whether the rewrites are right.
- **Wilie et al.** ([THEORY-1763](../theory.d/THEORY-1763.md)): Belief-R's items are logical, the
  setting where a structural rule suffices; it does not reach weighted
  evidence.

## Note of 2026-11-19: Carnap, read
Carnap ([NOTE-2110](../notes.d/NOTE-2110.md), results on §§4 and 81) separates classificatory, comparative and quantitative concepts of confirmation and builds a comparative one without a quantitative measure, that h is confirmed by e at least as strongly as h′ by e′, holding where every admissible measure agrees. In those terms the record's `rests_on` and `grounds` are a classificatory concept of support. A comparative one is a possible middle step between recording support "of unrecorded strength" and computing withdrawals, which this claim does not consider. It does not contradict the claim. No relation.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U14–A25), the impact report A proposes
<!-- pattern-ok-file: retired-citations CLAIM-1395 — filed from the same exchange on 2026-11-26 -->

A25 §12 proposes "a hypothetical `luria impact` operation" and shows fictional output for retiring a claim: direct dependent claims, affected recommendations, dependent decisions, historical references needing no change, and "Two dependencies require substantive epistemic judgment. Effects outside the represented dependency graph are unknown." The second half already exists: retiring an entry reports what rests on it and leaves each dependant to judgment, as this claim says, and this claim's argument is why the report cannot do more. What A adds is the dry run, the report before the change is made, and its extension from status changes to changes of relations and of rules; [LEAD-300](../leads.d/LEAD-300.md) would build it. A27 §11 relies on this claim's behaviour for cooled entries: a cooled entry's dependants must still be reported ([CLAIM-1395](CLAIM-1395.md)). A parallel; no edge. The note is the assistant's (Claude, in this session). No status change.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-4190](../literature.d/LIT-4190.md)), read in [NOTE-2579](../notes.d/NOTE-2579.md)
([THEORY-2672](../theory.d/THEORY-2672.md)). A parallel. Harman's foundations theory computes
withdrawals by "a chain reaction when one loses justification for a belief on
which other beliefs depend" (p. 31), citing Doyle ([LIT-2291](../literature.d/LIT-2291.md)); his coherence
theory keeps no justifications and so has nothing to compute from, and drops
a belief only on a positive belief that its reasons were no good (p. 39). The
record sits between: it keeps dependency links, as the foundations theory
does, and leaves each withdrawal to a judgment, as positive undermining does.
Harman's reason for keeping no links is their cost, not their lack of
weights. No edge. The note is the assistant's (Claude, in this session).
