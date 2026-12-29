---
number: 2612
status: Proposed
formerly:
- THEORY-tmpmatog
promote_when: >-
  A reading of Hordijk and Steel (2004) or of Hordijk, Smith and Steel
  (2015), or an independent reading of this note, confirms that a RAF set
  is defined by each reaction having a catalyst and all reactants in the
  food set's closure under the set, computed regardless of catalysis, and
  that the pruning algorithm returns the unique maximal RAF in polynomial
  time. Whether RAFs model early life is not what this asks.
warrant: demonstrated
defeated_if: >-
  An error in the definition's consequences or the algorithm: a reaction
  system whose RAFs have no unique maximal element, or on which the
  pruning algorithm returns a set that is not a RAF or misses a RAF
  reaction. Not defeated by a RAF that does not persist dynamically, which
  the note says can happen.
title: 'A RAF set is found by pruning to the largest set whose reactions all have food-generated reactants and catalysts'
short_label: "Pruning finds RAF sets"
statement: >-
  Hordijk, restating Hordijk and Steel (2004), defines a set of reactions
  as reflexively autocatalytic and food-generated (RAF) when each of its
  reactions has at least one catalyst and all its reactants in the closure
  of the food set under the set's reactions, the closure computed whether
  or not the reactions are catalysed, food molecules counting as
  catalysts; the largest RAF is unique and is found in polynomial time by
  repeatedly removing the reactions that fail either condition; and a RAF
  is a topological property that may need an uncatalysed reaction before
  it is realized dynamically
version: 1
tags:
- complex-systems
- network-science
- natural-sciences
date: '2026-12-08'
source:
- LIT-3862
bears_on:
- QUESTION-580
summary: >-
  Hordijk (2023), [LIT-3862](../literature.d/LIT-3862.md), read in [NOTE-2520](../notes.d/NOTE-2520.md) as the stand-in for
  Hordijk and Steel (2004), [LIT-3552](../literature.d/LIT-3552.md), whose expected reading is
  [THEORY-2480](THEORY-2480.md). It confirms that reading's account at second hand and adds
  that food molecules count as catalysts and that a RAF is structural, not
  dynamic. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2480, CLAIM-1969, CLAIM-1972 — Proposed; the expected reading of the work this stands in for, and the claims that use this account -->

# THEORY-2612: A RAF set is found by pruning to the largest set whose reactions all have food-generated reactants and catalysts

Hordijk (2023), [LIT-3862](../literature.d/LIT-3862.md); read in [NOTE-2520](../notes.d/NOTE-2520.md).

## The account

A reaction set R′ is RAF if for each of its reactions "at least one catalyst
and all reactants are in the closure of the food set (relative to R′)", the
closure being computed "regardless of whether a reaction is catalyzed or
not" (Section 2). The RAF algorithm returns "the unique maximal RAF set
(maxRAF)" or nothing, in polynomial time (Section 3). The note attributes
the definition and the algorithm to Hordijk and Steel (2004). A RAF may be
"present topologically" before it is "realized dynamically" (Section 2).

## Bearing on the record

On [CLAIM-516](../claims.d/CLAIM-516.md)'s production graph, translated so that each capacity is made
from food by a reaction its producers catalyse, the maxRAF is exactly the
set of capacities with a production cycle among their ancestors
([CLAIM-1969](../claims.d/CLAIM-1969.md)). The RAF condition is [CLAIM-516](../claims.d/CLAIM-516.md)'s necessary condition in
structural form; [CLAIM-516](../claims.d/CLAIM-516.md)'s proof that everything else decays is not in
the RAF account.

For [QUESTION-580](../questions.d/QUESTION-580.md): a single reaction catalysed by its own product is a RAF,
and so is one catalysed by food alone ([CLAIM-1972](../claims.d/CLAIM-1972.md)).

## What it does not show

- That the 2004 paper says this in these words; the note is a later
  restatement by one of its authors.
- Anything about persistence, rates or time scales.
