---
number: 119
status: Proposed
formerly:
- CLAIM-tmpykenz
title: 'Communicative categories form a concept lattice'
statement: >-
  Communicative categories form a concept lattice rather than a hierarchy:
  categories such as affectionate teasing and sarcastic condemnation share
  attributes and differ in a few social-relational constraints
version: 3
history:
- version: 2
  date: '2026-10-30'
  note: >-
    LIT-344 leaves grounds, at the status review's ruling (the owner
    delegated these rulings). The book is Unavailable and unread, and the
    claim cites it in its body as what the exchange names, not as evidence
    (ADR-058, ADR-057). The claim is unchanged; it stays Proposed.
- version: 3
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-tmprvith, after the pilot of
    #918): bears on QUESTION-025, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  Judged communicative categories are not closed under the
  attribute–object correspondence of formal concept analysis, or their
  lattice predicts confusions between categories no better than a flat
  list of features.
tags:
- philosophy-of-language
- mathematics
date: '2026-10-08'
line: pragmatic-transport
rests_on:
- CLAIM-042
bears_on:
- QUESTION-025
summary: >-
  A75 §7, recovered: formal concept analysis as the direct formalization
  of the owner's "objects are intersections of regions". Absent from
  A81, C6 and the manuscript without critique. The record holds Ganter
  and Wille unread.
---
<!-- inactive-ok-file: QUESTION-025 — not in force; named in the line-hygiene history note as relation targets -->
<!-- inactive-ok-file: LIT-267 — Proposed or open; cited as a qualification and an open question, not as settled -->
<!-- inactive-ok-file: LIT-344 — Unavailable; unread here or set aside, cited as what the exchange or manuscript names and not leaned on -->

# CLAIM-119: Communicative categories form a concept lattice

## The claim

A75 §7: "In formal concept analysis, concepts arise from the relationship
between objects and attributes. A formal concept is a pair of an extent (objects
sharing attributes) and an intent (attributes shared by those objects),
connected by a Galois correspondence ... Rather than positing primitive entities
such as *teasing*, *admonition*, or *complicity*, we can ask which conjunctions
of observations support stable communicative categories. These categories can
be partially ordered by inclusion of their defining constraints. The resulting
structure is closer to a **concept lattice** than a strict hierarchy. For
example, affectionate teasing and sarcastic condemnation may share linguistic
and rhetorical attributes but differ in a small set of social-relational
constraints. Neither must be located above or below the other in a simple
abstraction hierarchy."

## Where it went

The chunk-5 reader finds it absent from A81's outline, C6 and the manuscript,
and Ganter and Wille appear again only in the U33 bibliography. The record holds
*Formal Concept Analysis: Mathematical Foundations* ([LIT-344](../literature.d/LIT-344.md)), deferred and
unread. The concept lattice is the intersection picture of [CLAIM-042](CLAIM-042.md) made into a
structure. It would give the manuscript's "affectionate teasing" (§3) a place
among its neighbours.

A93 §2, the bibliography (U33), recommended it again: formal concept analysis
"directly addresses your account of objects emerging from intersections of
observable constraints, through concept extents, intents, and lattice
structure". It had already fallen out of the proposals, and proposal v6 (A100)
did not restore it.

## What its own source says

Ganter and Wille's preface ([LIT-344](../literature.d/LIT-344.md), read from the publisher's free front
matter only; the book is not read) says formal concept analysis "does not
strive to explain conceptual thinking". Applying it to human concepts is "a
matter for the experts in the respective science". The lattice mathematics
is available (Fong and Spivak's Galois connections and closures, [LIT-803](../literature.d/LIT-803.md)),
but the claim that communicative categories *are* a concept lattice is not
the book's, and it would need psychology's evidence.

## What the embedding literature does and does not supply

One route from text to such a lattice is now partly worked out. [THEORY-185](../theory.d/THEORY-185.md)
(Korchinski et al., [LIT-863](../literature.d/LIT-863.md)) shows that binary attributes acting
independently on co-occurrence become linear directions in a word
embedding, from which an object–attribute incidence, and so a concept
lattice, can be read off; the Lattice Representation Hypothesis ([LIT-267](../literature.d/LIT-267.md))
assumes as much of language models. But the independence that makes the
derivation work makes every combination of attributes possible, and the
lattice Boolean. This claim needs the opposite: categories that share most
attributes and are told apart by a few constraints that rule combinations
in or out. Whether distributional statistics with that structure still give
linear attribute directions is open ([QUESTION-025](../questions.d/QUESTION-025.md)). Until it is
answered, the embedding results neither support nor tell against this
claim.

## Note of 2026-10-30: what holds it back

No judged communicative categories have been tested for closure under
formal concept analysis's attribute–object correspondence, or for
lattice-predicted confusions against a flat feature list, which is what
the defeat condition asks. The claim's own source disclaims applying the
lattice to human concepts, and [QUESTION-025](../questions.d/QUESTION-025.md), whether constraint-structured
attributes still give linear directions, is open.
