---
number: 293
status: Active
formerly:
- CLAIM-tmp2deky
title: 'Support topology does not fix revision'
statement: >-
  The topology of a support graph does not fix how a conclusion should be
  revised when one of its supports fails: two records with the same edges
  can carry evidence of different strength and call for different revisions
version: 5
history:
- version: 2
  date: '2026-11-07'
  note: >-
    Line nucleating-argument replaced by records-of-inquiry, at the split of that
    line (ADR-082). No other change.
- version: 3
  date: '2026-11-11'
  note: >-
    Reading review of 2026-11-11, by question: bears_on QUESTION-258
    added. The question's text, against a connected, well-supported
    subgraph: "From CLAIM-293: 'A coherent, connected support graph
    does not itself establish that the selected argument has adequate
    evidentiary support.'" Its title: "The topology of a support graph
    does not fix how a conclusion should be revised". No other change.
- version: 4
  date: '2026-11-25'
  note: >-
    Joins the work atlas (ADR-149): the hyperarticle atlas v0.3
    states its proposition or uses it as a step, in scope 02. No other
    change.
- version: 5
  date: '2026-11-26'
  note: >-
    A dated note: the exchange 'Alignment consequences brainstorm' (ChatGPT,
    2026-11-26), A29 §16, with the assistant's CLAIM-1448 (see the
    note). No other change.
role: granted
warrant: demonstrated
tags:
- epistemology
- probabilistic-modeling
date: '2026-10-15'
line:
- formal-apparatus
- records-of-inquiry
objects_to:
- CLAIM-295
grounds:
- CASE-089
summary: >-
  A6's compensating-evidence case ([CASE-089](../cases.d/CASE-089.md)), granted against reading [CLAIM-295](CLAIM-295.md)
  as saying a graph of justifications is enough. Two pieces of evidence support
  H in both worlds. Discount the first, and posterior odds are 20:1 in one world
  and 1.1:1 in the other. `rests_on` and `grounds` record that support exists, not
  how much.
complements:
- CLAIM-479
bears_on:
- QUESTION-258
works:
- atlas
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: CLAIM-250 CLAIM-295 — Proposed; open claims and accounts cited as open, nothing here rests on their being settled -->
<!-- inactive-ok-file: THEORY-1761 THEORY-1778 THEORY-1780 — filed from the exchange "luria experiment design", Proposed or Deferred; cited as filed alongside this entry -->

# CLAIM-293: Support topology does not fix revision

## The claim

A6, [CASE-089](../cases.d/CASE-089.md): E₁ → H ← E₂ in two worlds, prior odds 1:1, E₁ and E₂
conditionally independent. The Bayes factor of E₁ is 10 in both. That of
E₂ is 20 in world A and 1.1 in world B. Discounting E₁ leaves odds of
20:1 in A and 1.1:1 in B, as A6 said, checked here. "The unweighted
graph has the same topology in both cases."

A8 drew the record's consequence: "Those edges preserve aspects of
dependency and provenance. They do not, by themselves, encode a complete
probabilistic model of evidential support."

## Why it is granted

It cuts against the strongest reading of [CLAIM-295](CLAIM-295.md) and of [CLAIM-250](CLAIM-250.md), that
keeping justificatory structure keeps what revision needs. The thesis has
to be stated so it survives: [CLAIM-295](CLAIM-295.md) says justifications can widen what a
retained state suffices for, not that topology suffices. A6: "This is an
important case because it blocks a careless inference from 'justificatory
structure matters' to 'a graph of justifications is sufficient.'"

## What it does not say

- Not that graph memory is insufficient as such. "An attributed graph
  could include likelihoods, dependence models, assumptions, and other
  relevant information."
- Not that the record should weight its edges. That is a design question
  for luria, and the owner's U14 objected to turning the exchange toward
  it.

## Note of 2026-11-12: Jung, Rubinstein, Uselis, Yun and Oh, de Kleer and Williams and de Kleer, read

Read on 2026-11-12 among the works of the exchange "luria experiment design"; each reading's NOTE and THEORY hold the detail.

- **Jung, Rubinstein, Uselis, Yun and Oh** ([THEORY-1780](../theory.d/THEORY-1780.md)): MEME's gold answers *are* fixed by the DAG plus rules; it is a setting where the claim's condition (same edges, different evidence) does not arise. Contrast, not evidence.
- **de Kleer and Williams** ([THEORY-1761](../theory.d/THEORY-1761.md)): **consistent**. Sherlock's ranking of diagnoses needs mode probabilities beyond the conflict structure; two systems with the same conflicts can call for different probes.
- **de Kleer** ([THEORY-1778](../theory.d/THEORY-1778.md)): *supports by contrast*: the ATMS's correctness rests on edges being Horn implications; where they are, topology does fix revision. This is the boundary condition of CLAIM-293, not a counterexample to it.

The claim is unchanged.

## Note of 2026-11-19: Carnap, read
<!-- inactive-ok-file: THEORY-2004 — newly filed; the reading of 2026-11-19 -->

Carnap's theory of relevance ([THEORY-2004](../theory.d/THEORY-2004.md), corroborates) gives the
claim a logical ground, under every regular confirmation function. High
confirmation "is not transitive" (§59). Two items each positive to h can
be negative to h together (§69, the chess tournament). And that i is
positive to h fixes nothing about i's relevance to what h entails or what
entails h: "it is not possible for us to infer whether 7 is positive,
negative, or irrelevant to a sentence L-im- plied by / or to a sentence
L-implying /" (§71, p. 397; the OCR's "7" is i and "/" is h). So the
logical structure among sentences does not fix the direction or strength
of support, which is the claim's point about a support graph's topology.
The claim is unchanged.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U16–A29), joint and alternative support
<!-- inactive-ok-file: CLAIM-1448 CLAIM-1389 — Proposed; filed from the same exchange on 2026-11-26 -->

A29 §16 makes a point this claim's line already holds, from the side of retention: "An argument may depend on two premises jointly, or it may have two independently sufficient grounds. Those structures are not equivalent. ... An ordinary edge graph can obscure this distinction." In the second case "retaining both grounds may be redundant for establishing the current conclusion but valuable for resilience against future invalidation". This claim says that the topology does not fix revision; A's point is that it does not fix what must be kept either. Two qualifications, both the assistant's. First, the record's grammar does mark the difference where support is filed as arguments: an ARG's premises work together, and a claim with two ARGs has two independent lines of support. A claim's own `rests_on` list is read jointly and does not. Second, the distinction defeats a retention rule A proposes in the same turn: [CLAIM-1448](CLAIM-1448.md) shows that a requirement to keep at least one of the two grounds has no least assignment, so A's per-entry join ([CLAIM-1389](CLAIM-1389.md)) cannot express it. The note is the assistant's (Claude, in this session). No status change.
