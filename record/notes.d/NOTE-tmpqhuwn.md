---
status: Read
paper: LIT-tmprh06x
title: 'A Concise and Formal Definition of RAF Sets and the RAF Algorithm'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full for LEAD-399 on 2026-12-08 from the arXiv PDF
    2303.01809v1 (3 March 2023, 7 pages, text layer extracted), as the
    stand-in for Hordijk and Steel (2004), LIT-3552, which could not be
    fetched. Sections are cited. The quotes were checked against the text
    by the filer. Figure 1's reactants for r4 and r6 are not legible in
    the text layer; the reproduction of the example in
    scratch/studies/lead-399/test_crn_check.py assumes them.
date: '2026-12-08'
summary: >-
  A RAF set is a set of reactions each with a catalyst and all its
  reactants in the closure of the food set under those reactions, the
  closure taken "regardless of whether a reaction is catalyzed or not"; the
  RAF algorithm, from Hordijk and Steel (2004), returns the unique maximal
  RAF in polynomial time. A RAF is a topological property, which may take
  a waiting time to be realized dynamically.
---
<!-- inactive-ok-file: THEORY-2480 CLAIM-tmptl3mq CLAIM-tmpq6a70 — Proposed; the expected reading of the work this stands in for, and the claims that use this reading -->

# NOTE-tmpqhuwn: A Concise and Formal Definition of RAF Sets and the RAF Algorithm

## Contribution

A short reference note collecting the formal definition of RAF sets and the
algorithm that detects them, both attributed to Hordijk and Steel (2004) and
later papers, plus the stricter CAF and an algorithm for it.

## Key insight

Catalytic closure is checked by pruning: compute what the food can make
with the reactions left, drop every reaction whose reactants or catalysts
fall outside, repeat. What survives is the largest self-catalysing,
food-generated set, if any.

## Assumptions

- A chemical reaction system Q = {X, R, C, F}: molecule types, reactions as
  pairs of reactant and product multisets, catalysis assignments, a food
  set "available from the environment" (Section 2).
- No kinetics: catalysis is a relation, not a rate.

## Key results

- **Closure** (Section 2): clR′(X′) is the minimal set containing X′ and
  closed under the reactions of R′, "regardless of whether a reaction is
  catalyzed or not".
- **RAF** (Section 2): R′ is RAF if for each r ∈ R′ "at least one catalyst
  and all reactants are in the closure of the food set (relative to R′)".
  Food molecules count as catalysts.
- **CAF** (Section 2): a RAF whose reactions can be ordered so that each has
  its reactants and a catalyst already produced or in the food set; the
  example RAF is not a CAF, since its two mutually catalysing reactions need
  one to happen uncatalysed first: "although the RAF set is present
  topologically ... there may be a certain waiting time before it is
  realized dynamically."
- **Algorithm** (Section 3, Algorithm 1): returns "the unique maximal RAF set
  (maxRAF)" or the empty set; worst case O(|X||R|³), sub-quadratic on
  average for a polymer model per Hordijk and Steel (2004).
- **Structure** (Section 3): the maxRAF contains subRAFs, the minimal ones
  irreducible (iRAFs), forming a partial order.

## Concepts

- **RAF, CAF, maxRAF, subRAF, iRAF**, as above.

## Connections

Restates, and attributes to Hordijk and Steel (2004), the RAF definition,
the closure computation and the RAF algorithm, with the running-time remark.
It does not restate the 2004 paper's random polymer model, its estimates of
the level of catalysis needed for RAFs to appear, or its simulations.

## Bearing on the record

- **[THEORY-2480](../theory.d/THEORY-2480.md)** (the expected reading of Hordijk and Steel 2004): its
  statement matches this note's definition and algorithm, including food
  molecules as catalysts. This is a confirmation at second hand: the
  expected reading's `promote_when` asks for a reading of the 2004 work,
  which this is not.
- **[CLAIM-516](../claims.d/CLAIM-516.md).** Translate its production graph into a reaction system in
  which each capacity is made from food by a reaction catalysed by its
  producers. The maxRAF is then exactly the set of capacities with a
  production cycle among their ancestors ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md), proved there and
  checked in [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md)): the RAF algorithm computes the set [CLAIM-516](../claims.d/CLAIM-516.md)
  does not rule out. The algorithm is structural, so it proves nothing about
  decay, which is what [CLAIM-516](../claims.d/CLAIM-516.md) adds; the record's summary that the result
  is "known in substance from autocatalytic-set theory" is right about the
  structure and not about the dynamics.
- **[QUESTION-580](../questions.d/QUESTION-580.md).** A single reaction catalysed by its own product, f → p
  catalysed by p, is a RAF (an iRAF of one reaction), and so is a reaction
  catalysed only by a food molecule. The first is [CLAIM-516](../claims.d/CLAIM-516.md)'s one-member
  cycle, the second its externally maintained case; neither is closure in
  [CLAIM-395](../claims.d/CLAIM-395.md)'s sense. [CLAIM-tmptl3mq](../claims.d/CLAIM-tmptl3mq.md) states the consequence for the
  question.

## Limitations

- A reference note; it proves nothing new and cites the proofs of
  uniqueness and correctness to the 2004 and 2015 papers.
- RAF is purely structural; dynamic realization is mentioned, not treated.

## Open questions

Which RAFs persist under decay, and at what rates: the note does not ask.
