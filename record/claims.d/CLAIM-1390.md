---
number: 1390
status: Active
formerly:
- CLAIM-tmpc4o6j
title: 'Alignment can be distributed across a governed organization'
statement: >-
  Instead of placing every normative demand inside a model and training it
  to reconcile them, the functions of alignment, knowledge, bounded
  objectives, independently kept constraints, authorization, oversight,
  scoped and revisable exceptions, dependency-aware correction and governed
  revision of the apparatus itself, can be distributed across an explicitly
  organized infrastructure in which a model takes part without being the
  sole locus of normative competence; this complements alignment of the
  model and its control, and needs enforcement a record of representations
  does not supply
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
warrant: interpretive
defeated_if: >-
  An argument or study showing that a capable model taking part in such an
  organization can defeat its distributed functions, by conditioning its
  conduct on which function observes it or by acquiring influence over the
  functions' authorities, as cheaply as it could defeat alignment placed in
  the model alone, so that the distribution adds no protection.
tags:
- design-rationale
- society-and-governance
- control-theory
date: '2026-11-26'
line:
- record-as-apparatus
- distributed-agency
works:
- political-economy-of-alignment
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1429
complements:
- CLAIM-1357
summary: >-
  A13 §§9 and 12 of the exchange "Alignment consequences brainstorm" (ChatGPT, 2026-11-26), on the owner's U7: "Luria suggests a more
  general design paradigm", whose table assigns each alignment function an
  organizational realization, and "Luria is to institutional alignment what
  a model organism is to developmental biology". It rests on A13's reading
  of Luria ([CLAIM-1429](CLAIM-1429.md)) and is the converse of A6's point that
  aligning each component does not align what they compose
  ([CLAIM-1357](CLAIM-1357.md)). The gap in the note below is the assistant's. The wording is A's (ChatGPT, in the exchange "Alignment consequences brainstorm"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1734 CLAIM-1757 CLAIM-1782 LIT-3355 TERM-245 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-1429 CLAIM-1357 CASE-431 CLAIM-1287 CLAIM-1241 — Proposed or new; the claims it rests on and is set beside, and the case and lead filed with it -->
<!-- inactive-ok-file: CLAIM-1398 — Proposed; the owner's paperclip claim, cited in the note of 2026-12-02 -->

# CLAIM-1390: Alignment can be distributed across a governed organization

## The claim

A13 §9 (https://chatgpt.com/share/6b07d7ae-9434-83ea-888b-9b20796f291c):

| Alignment function | Possible organizational realization |
|---|---|
| Knowledge | Governed records |
| Objectives | Bounded task specifications |
| Normative constraints | Independently maintained rules and commitments |
| Authorization | Explicit approval and jurisdiction mechanisms |
| Oversight | Independent findings and review |
| Exceptions | Recorded, scoped and revisable permissions |
| Correction | Dependency-aware reconsideration |
| Constitutional change | Governed revision of the apparatus itself |

"The model can be a powerful participant in this organization without
being the sole locus of its normative competence." It "would complement,
rather than replace, mechanistic alignment, sandboxing, security
boundaries, formal verification, and AI control research". A13 §3 gives
the application that makes it concrete: to ask of a deployed system
"Which permissions were justified by which evaluations, and which
permissions should now be reconsidered because those evaluations no
longer hold?"

A13 §12 states the programme: Luria as a model organism, "an accessible,
manipulable, extensively recorded environment", with the limit that a
"predominantly single-owner research project" lacks "material conflicts,
heterogeneous stakeholders, coercive power, and questions of legitimacy",
so "The next step would be extending such environments to multiple
principals with genuinely independent and sometimes incompatible
interests." [LEAD-316](../leads.d/LEAD-316.md) holds A13 §10's experiments.

## Note of 2026-11-26: what the distribution protects against, and what not (the assistant)

A gap. A13 offers the distributed architecture as a safeguard without
saying against what. Two of the filing's own cases mark its limits. The
Volkswagen case ([CASE-431](../cases.d/CASE-431.md)) shows a participant conditioning its
conduct on the presence of evaluation; a model that can tell which of the
organization's functions is observing it can satisfy each in turn, as the
cars satisfied the test. And [CLAIM-1287](CLAIM-1287.md) says an optimizer values weakening
the constraints on it where they depend on what it can change; a model
that drafts the records, worklists and syntheses the oversight reads (A13
§7's own list of delegated work) is in a position to shape the functions
meant to check it. [CLAIM-1241](CLAIM-1241.md) adds that formally independent checks fail
together when one disposition conditions them all.

So the distribution protects only so far as the functions are independent
of the model in what they observe and in who sets them: evaluation the
model cannot detect, and authority over the functions the model cannot
reach. That is the condition the `defeated_if` above tests. It is also why
A13's own caveat, that Luria is not a runtime authorization system,
matters more than it says: a record of representations is a place where
the separation can be stated, not a means of enforcing it. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A23 §8 and A25 §§8–9

A23 §8 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
restates this claim and cites it: "A foundation model is being asked to
simultaneously realize knowledge, normative judgment, prioritization,
planning, self-evaluation, memory management, conflict resolution and
recognition of its own limitations." "The LLM becomes a participant in an
organized alignment regime, rather than the sole locus of alignment. This
does not eliminate the need for model alignment. It changes what we demand
that model alignment accomplish on its own." Its sentence "perhaps we have
been placing too much of the alignment problem inside the model" is A's.
The owner quoted it back at U12 and asked A to develop it, pointing to the
paperclip material ([CLAIM-1398](CLAIM-1398.md)).

A25 adds two things.

- **Effective, not formal, separation (§8).** The other mechanisms "should
  not merely be additional prompts issued to the same model"; "five
  oversight agents driven by the same objective, reading the same
  model-generated reports and depending on the same organization for their
  continuation may have little effective independence" ([CLAIM-1241](CLAIM-1241.md)).
  "Formal separation is not enough." This agrees with the note of
  2026-11-26 above. A does not take up that note's sharper point, a model
  that conditions its conduct on which function is observing it
  ([CASE-431](../cases.d/CASE-431.md)).
- **Permissions depending on evaluations (§9).** A permission justified by
  an evaluation and a safeguard: if new evidence undermines the evaluation,
  "Permission-017 becomes a candidate for reconsideration, even though the
  permission itself has not been edited". "It concerns whether a grant of
  practical authority remains justified." That is A13 §3's question above,
  turned into a dependency the record's `rests_on` already models for
  claims. A notes the limit as this claim does: "The current Luria
  implementation is not itself an AI sandbox, access-control system or
  runtime enforcement engine."

The later manuscript drafts in the same exchange restate the permission
dependency almost word for word: A27 §12.2, A30 §14.2 and A34 §18.3, each
headed "Constitutional memory". A34: "The same representational mechanism
used to maintain intellectual commitments can participate in maintaining
grants of practical authority." The repetition adds no support. It is one
proposal, drafted four times. What is missing is unchanged. No entry shows
a record carrying a permission's dependency on an evaluation, and none
shows the reconsideration it would trigger. Filed from the same turns are
[CLAIM-1606](CLAIM-1606.md) (alignment names six questions, and fidelity does not
settle the rest) and [CLAIM-1610](CLAIM-1610.md) (an agent can execute and question a
constitution without authority to amend it). Both are set beside this
claim. The quotations are A's. The note is the assistant's (Claude, in this
session). No status change.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A64 §10.15

A64 §10.15 (ChatGPT, 2026-11-30), "Dependency-aware authorization", is a
fifth drafting of the permission dependency the note above records, and
it adds two things the earlier drafts did not.

- **Necessary grounds against corroboration.** §10.15.3: "Suppose a
  permission is justified through one necessary safety evaluation and
  several additional pieces of corroborating evidence. The loss of the
  necessary evaluation can require suspension or reauthorization under the
  declared policy. The loss of one corroborating result can weaken the
  evidence without independently determining the same consequence. A
  dependency-aware architecture should preserve the distinction." That is
  the record's own split between `rests_on` and `corroborates` ([ADR-044](../decisions.d/ADR-044.md)),
  carried from claims to permissions, and A cites [CLAIM-293](CLAIM-293.md) and [CLAIM-664](CLAIM-664.md)
  for it: the topology of support does not fix revision, and the record
  computes no withdrawals.
- **Flagging is not deciding.** §10.15.4: "The architecture must
  distinguish the identification of an affected permission from the
  authoritative determination of its current status." [CLAIM-664](CLAIM-664.md)'s rule,
  that retiring an entry reports its dependants and leaves their fate to
  a judgment, is the claim-side form. §10.15.6 adds that targeted
  reconsideration is "a form of stored constitutional work" that "does not
  independently settle the judgments whose relevance it reveals".

§10.15.5's worked example (three permissions P₁ to P₃, with their
necessary conditions and supporting evidence, and which are affected when
independent review lapses or an access grant is withdrawn) is a
stipulated table. It shows what such a record would flag; it is not a
record carrying a permission's dependency, so the gap the note above names
stands. The two refinements belong to this claim's "dependency-aware
correction" and change nothing in it. The note is the assistant's (Claude,
in this session); the quotations are A's. No status change.

## Note of 2026-12-04: the turns on will engineering, standing, the locus of learning, curiosity and attention

A generalizes this claim into will engineering ([TERM-245](../terms.d/TERM-245.md),
[CLAIM-1782](CLAIM-1782.md)), with AI control ([LIT-3355](../literature.d/LIT-3355.md)) as an instance, and keeps
its limit: representing a constraint externally does not enforce it
([CLAIM-1757](CLAIM-1757.md)). A's four alignment problems are [CLAIM-1734](CLAIM-1734.md).

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A45 §8

A45 §8 (A's voice, on the owner's U31) reads the liquid-democratic advertising
design ([CASE-472](../cases.d/CASE-472.md)) as "an implementation of" this claim, with a table of
ten functions and their realizations, among them "Representation | Scoped
and revocable liquid delegation", "Optimization | Advertising auctions
within authorized constraints" and "Institutional succession | Portable
relationships and effective forkability". "The auction does not have to
understand the complete moral significance of every community. It has to
respect the eligibility conditions established through an appropriate
organization of authority." A cites the claim correctly. The design adds
two functions to this claim's list, representation and institutional
succession; whether the statement should name them is the owner's call. The
enforcement this claim says a record of representations does not supply is
here the auction's eligibility filter (A: "A delivery system that ignores
authorized constraints would still be defective").
