---
number: 26
status: Open
formerly:
- QUESTION-tmpepdzg
title: 'Does categorical compositional semantics constrain transport between context-indexed empirical models, so that how a whole utterance''s observables are carried is fixed by how its parts'' are, and does the constraint reach past propositional content?'
short_label: "Transport compositional?"
version: 3
history:
- version: 2
  date: '2026-11-11'
  note: >-
    The note of 2026-10-11 listed THEORY-017 by a title cut off
    mid-clause; it now gives the whole title. No other change.
- version: 3
  date: '2026-11-11'
  note: >-
    Narrowed a line of "What the record holds toward an answer", which
    said "Its obstruction to gluing is inconsistency of literals, not
    contextuality". NOTE-644's key results give a shared-vocabulary
    example (§4.2) that fails to glue without inconsistency; the claim
    holds for the paper's linguistic examples. The question as posed is
    unchanged. Flagged by the curation entry of the read-and-file pass of
    2026-11-11.
tags:
- compositionality
- contextuality
date: '2026-10-09'
line: pragmatic-transport
summary: >-
  Raised in a review of the record that the owner relayed on 2026-10-09,
  which asked for a direct comparison between DisCoCat ([LIT-273](../literature.d/LIT-273.md), [LIT-272](../literature.d/LIT-272.md))
  and the manuscript's transport. The record already holds the meeting
  point the review did not mention: Abramsky and Sadrzadeh's Semantic
  Unification ([LIT-841](../literature.d/LIT-841.md)). The sharp edge is the manuscript's own: what
  DisCoCat composes is propositional and distributional meaning, which
  [CLAIM-061](../claims.d/CLAIM-061.md) says is not enough to preserve the act.
---

# QUESTION-026: Does categorical compositional semantics constrain transport between context-indexed empirical models, so that how a whole utterance's observables are carried is fixed by how its parts' are, and does the constraint reach past propositional content?

## Why it is a question

Two clusters in the record treat meaning categorically and do not meet.

- **Composition.** DisCoCat ([LIT-273](../literature.d/LIT-273.md), read in [NOTE-245](../notes.d/NOTE-245.md)) composes word
  meanings along a pregroup parse into a sentence meaning. The Frobenius
  version ([LIT-272](../literature.d/LIT-272.md), [NOTE-246](../notes.d/NOTE-246.md)) gives relational words copy maps. Both
  are maps from a grammatical structure to vector spaces. Neither says
  anything about context of use or about carrying a meaning into another
  medium.
- **Transport.** The manuscript's transport carries a context-indexed
  empirical model from one observational scenario to another
  ([CLAIM-125](../claims.d/CLAIM-125.md)). It treats an utterance's observables as given, not as built
  from the observables of its parts.

The review that raised this put it as: "different constructions, but their
categorical treatment of composition may help formalize the relationship
between compositional linguistic structure and observational transport."

There are two ways the comparison could turn out, and they differ.

1. **Composition constrains transport.** A transport that respects the
   grammatical composition would be fixed on whole utterances by what it does
   on words and on the composition maps. A rendering that breaks the
   composition (a paraphrase that reparses) would then be visible as a
   failure of that respect.
2. **Composition stops at the proposition.** What DisCoCat composes is
   propositional and distributional meaning. The manuscript argues that
   preserving the proposition is not sufficient to preserve the
   communicative act ([CLAIM-061](../claims.d/CLAIM-061.md), with [CLAIM-053](../claims.d/CLAIM-053.md)'s correction). If
   footing and illocutionary force are not compositional in DisCoCat's
   sense, the constraint covers only the part the manuscript says is not
   enough.

## What would count as an answer

- **A construction.** Transport stated as a map between compositional
  models that commutes with the composition, together with a statement of
  which empirical-model properties it then preserves. The properties that
  matter are global compatibility and the noncontextual fraction
  ([THEORY-174](../theory.d/THEORY-174.md)).
- **A separation.** A pragmatic observable the manuscript uses, such as
  footing or force, shown to be non-compositional over a parse: two
  utterances with the same parts and the same composition that differ on it.
  That would confine the comparison to propositional content.

Either settles the question. A further demonstration that DisCoCat and
sheaves are both categorical does not.

## What the record holds toward an answer

- **The meeting point already exists.** Abramsky and Sadrzadeh's Semantic
  Unification ([LIT-841](../literature.d/LIT-841.md), [NOTE-644](../notes.d/NOTE-644.md)) builds a presheaf of discourse
  representations and glues sentence meanings over a cover of anaphoric
  resolutions. It is the record's earliest bridge between the
  Abramsky–Brandenburger framework and semantics. In its linguistic
  examples the obstruction to gluing is inconsistency of literals; its one
  shared-vocabulary example fails by over-determining a local section.
  Neither is contextuality, and it has no transport.
- **Contextuality in phrase meaning.** Wang et al. ([LIT-842](../literature.d/LIT-842.md), [NOTE-645](../notes.d/NOTE-645.md))
  test noun–verb phrases, which are compositional units, for contextuality.
  Their corpus estimates are almost always signalling. So the data on which a
  compositional constraint would be checked are the data [CLAIM-125](../claims.d/CLAIM-125.md)'s
  second open problem is about.

## Note of 2026-10-11: material in the record that may bear on this

A synthesis review of 2026-10-11 found these entries bearing on this
question without being linked to it. Each is listed for what its title
says; none has yet been assessed as an answer, and none is linked by
`answers`.

- [THEORY-017](../theory.d/THEORY-017.md): In a Hilbert-space model only unitarily invariant structure
  is intrinsic; a basis or tensor factorisation, and so any parts or
  features, is extra data supplied from outside the space, and the record's
  Hilbert-space works differ in where they get it.
