---
number: 1314
status: Proposed
formerly:
- CLAIM-tmpqteki
title: 'Collaboration record grounds questioning'
statement: >-
  A record of a student's collaboration with an LLM is not proof of
  understanding but a better basis for questioning it: who first proposed a
  step, how it was evaluated and whether it was adopted are different pieces
  of information, and the submission becomes a view over a learning process
version: 5
history:
- version: 2
  date: '2026-11-25'
  note: >-
    Gains the line scholarly-publishing (atlas scope 15) under ADR-
    tmpd3ckn: the entry is in that scope's core fiber in the hyperarticle
    atlas v0.3 (scratch/atlas/atlas-v0.3.md), and each atlas scope is
    documented as a line. No other change.
- version: 3
  date: '2026-11-25'
  note: >-
    Joins the work hyperarticles (ADR-145): Article 3 of A45 in the
    exchange "Hyper article interpretation" states its proposition without
    citing it, in §9. No other change.
- version: 4
  date: '2026-12-02'
  note: >-
    Carries record-as-apparatus as well, at ADR-085: it bears on
    QUESTION-072, whose first line is record-as-apparatus, so it takes
    part in that line's argument. Applied in the ADR-085 sweep of
    2026-12-02, which brought the record into line with the rule. No
    other change.
- version: 5
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-tmprvith, after the pilot of
    #918): complements CLAIM-250, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that instructors given the collaboration record and free to
  question the student assess understanding no better than from the
  submission alone (LEAD-258), or that the record's separation of
  proposal, evaluation and adoption cannot be kept for a student's work.
tags:
- philosophy-of-technology
- epistemology
date: '2026-11-25'
line:
- records-of-inquiry
- scholarly-publishing
- record-as-apparatus
rests_on:
- CLAIM-1213
- CLAIM-668
bears_on:
- QUESTION-072
complements:
- CLAIM-250
summary: >-
  A35 of the exchange "Hyper article interpretation" (2026-11-22), on the owner's [CLAIM-1213](CLAIM-1213.md):
  "Right now, educational assessment often treats the submitted artifact as a
  proxy for the student's understanding. LLMs make that proxy substantially
  less reliable." A record of the collaboration is not the remedy by itself:
  "A detailed history isn't proof of understanding, and provenance can be
  incomplete or misrepresented. But it could give instructors a substantially
  better basis for asking questions." "The final submission becomes a view
  over a learning process." The wording is A's (ChatGPT's, at A35 of the
  exchange "Hyper article interpretation"); adopting it is the owner's call.
works:
- hyperarticles
---
<!-- inactive-ok-file: CLAIM-250 — not in force; named in the line-hygiene history note as relation targets -->

<!-- inactive-ok-file: CLAIM-668 — Proposed; the premise that a record can represent who contributed -->
<!-- inactive-ok-file: CLAIM-1213 CLAIM-1299 — new; filed from the same exchange -->

# CLAIM-1314: Collaboration record grounds questioning

## The claim

A35: "An LLM can propose a claim. A student can reject it, modify it, test
it, or adopt it. The fact that the model generated the first formulation
doesn't establish who did the intellectual work necessary to make it
defensible." The record keeps apart who first proposed a step, how it was
evaluated, and whether it was adopted, and those are what an instructor wants
to question: "Why did you reject this suggestion? What evidence supports this
step? How would the argument change if this assumption were false? Can you
solve a related problem without assistance?"

So the record does not certify learning. It moves assessment from inferring
the process from a polished product to questioning the student where the
record shows a decision. A35's conditions: "Recording the process needs to be
inexpensive, respect student privacy, and avoid turning every assignment into
an exercise in surveillance or metadata management. Instructors also need
ways to assess understanding independently of the record."

## A correction to A35's attribution

A35: "this connects directly to Nucleation's distinction between a
contribution's *origin*, its *standing*, and its *warrant*." The record's
three are not those. [ADR-043](../decisions.d/ADR-043.md) keeps apart a claim's `status` (the record's
credence), its `role` (thesis, counter, granted, disclaimed or supposed: its
place in the dialectic) and its `warrant` (demonstrated, empirical or
interpretive). Origin, who said it, is no field: it is the voice line each
entry's summary carries ("The wording is A's ..."), under [ADR-068](../decisions.d/ADR-068.md)'s sixth
invariant, and [CLAIM-668](CLAIM-668.md) is the claim that a record can represent it. A35's
point survives the correction; its citation does not.

## What it does not say

- Not that the record is reliable as provenance; [CLAIM-1299](CLAIM-1299.md) says what
  that takes.
