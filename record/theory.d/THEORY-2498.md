---
number: 2498
status: Active
formerly:
- THEORY-tmp14hf2
promote_when: >-
  A reading of the work confirms that Blokhuis, Lacoste and Nghe define
  autocatalytic cores as minimal autocatalytic subnetworks, show every
  autocatalytic network contains one, and classify the cores into five
  types. Whether the account is right is not asserted.
title: 'Every autocatalytic network contains one of five kinds of minimal autocatalytic core'
short_label: "Five autocatalytic cores"
statement: >-
  Blokhuis, Lacoste and Nghe find, from a stoichiometric definition of
  autocatalysis, that every autocatalytic network contains at least
  one minimal autocatalytic subnetwork, an autocatalytic core, and
  that such cores fall into exactly five structural types, each a
  strongly connected cycle of at least two species
version: 3
history:
- version: 2
  date: '2026-12-08'
  note: >-
    At the promotion review of 2026-12-08 (dmarx/nucleation#1063), the
    statement is corrected: the single-reaction core is dropped: under
    the paper's convention every core is a strongly connected cycle of
    at least two species (NOTE-2480; THEORY-2631 corrects this point).
- version: 3
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2480), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- natural-sciences
- complex-systems
- mathematics
date: '2026-12-05'
source:
- LIT-3570
bears_on:
- QUESTION-580
summary: >-
  Blokhuis, Lacoste and Nghe, Universal motifs and the diversity of
  autocatalytic systems (2020). The account the record expected to draw from
  the work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred."). It
  was first stated from the assistant's prior knowledge, before the work was
  read; the reading of 2026-12-08 ([NOTE-2480](../notes.d/NOTE-2480.md)) confirms it with corrections,
  which the statement carries. The wording is the assistant's (Claude, in
  this session).
---

# THEORY-2498: Every autocatalytic network contains one of five kinds of minimal autocatalytic core

Blokhuis, Lacoste and Nghe (2020), Proceedings of the National Academy of Sciences 117(41), [LIT-3570](../literature.d/LIT-3570.md).

## The account, as expected

The paper defines autocatalysis on the stoichiometric matrix: a subnetwork
is autocatalytic if some combination of its reactions increases every one of
its autocatalysts. Minimal autocatalytic subnetworks, the cores, contain no
smaller autocatalytic subnetwork; every autocatalytic network contains at
least one; and the cores, considered as motifs, come in five types (labelled
I to V), which differ in how the autocatalysts are linked through reactions.
The smallest type is a single reaction that consumes one copy of a species
and returns two; the others are cycles of several reactions. The authors
argue that the type of core shapes how autocatalytic systems grow and
compete, so that the diversity of autocatalytic chemistry is organized by a
few motifs. This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2480](../notes.d/NOTE-2480.md).

## Bearing on the record

It bears on [QUESTION-580](../questions.d/QUESTION-580.md), and is one of the works [LEAD-399](../leads.d/LEAD-399.md) sets against
[CLAIM-516](../claims.d/CLAIM-516.md). The cores do not admit a one-reaction case. Under the paper's
convention every core is a strongly connected cycle of at least two
species, so the stoichiometric cores give no case that [CLAIM-516](../claims.d/CLAIM-516.md) would not
count as closure. A case of that kind arises on the RAF side instead
([CLAIM-1972](../claims.d/CLAIM-1972.md)). Corrected on 2026-12-08, with the statement, as [THEORY-2631](THEORY-2631.md)
and the note of 2026-12-08 found.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is.

Stoichiometric autocatalysis, species making species, is not the same notion
as catalytic closure in the RAF sense or organizational closure among
constraints; the bearing depends on how the record translates between them.
The names and drawings of the five types are to be taken from the paper.

## Note of 2026-12-08: Blokhuis, Lacoste and Nghe, read

Read from the authors' HAL deposit ([NOTE-2480](../notes.d/NOTE-2480.md)). The classification
into five types, and every autocatalytic network containing a core, are
confirmed. The smallest type is not "a single reaction that consumes one copy
of a species and returns two": under the paper's non-ambiguity convention a
species is never reactant and product of one reaction, reaction graphs have
no self-loops, and every core is strongly connected, so a self-catalysing
species is a two-species Type I cycle with its bound intermediate.
[THEORY-2631](THEORY-2631.md) `corrects` this entry. The bearing drawn here, that
catalytic closure admits cases [CLAIM-516](../claims.d/CLAIM-516.md) does not count as closure, does
not follow from the cores; it does follow on the RAF side
([CLAIM-1972](../claims.d/CLAIM-1972.md)). The `promote_when` is met for the definition and the
five types; promotion is the owner's call.
