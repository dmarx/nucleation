---
number: 134
status: Active
formerly:
- TERM-tmp7m4at
title: 'predicate'
statement: >-
  predicate (of an entry), read as a test
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
tags:
- design-rationale
- epistemology
date: '2026-11-21'
line:
- record-as-apparatus
- nucleating-argument
complements:
- TERM-132
summary: >-
  A yes-or-no question about a version of an entry, read as the indicator
  test it defines, so that the predicate is a probe in [TERM-069](TERM-069.md)'s sense and
  the versions that pass it are a constraint set. The owner's reframe of
  2026-11-21, "adding predicates to an item is a manifestation of adding
  constraints", and their pointer to the record's mapping of predicates to
  test functions; the definition is the assistant's (Claude, in this
  session), and adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-2310 CLAIM-1327 — Proposed; the reading of Dunfield and Krishnaswami (2021) and the entries filed from it, or the entries it bears on -->
<!-- inactive-ok-file: TERM-132 CLAIM-772 — Proposed; the term this complements, and the claims filed with it on 2026-11-21 -->

# TERM-134: predicate

## Definition

A **predicate** of an entry is a yes-or-no question about a version x of it,
answered from the version alone: does it rest on [CLAIM-772](../claims.d/CLAIM-772.md), is its status
Proposed, does its quoted passage read so, does its title match its
heading. It is **read as a test** when it is taken as the indicator
f_p(x) ∈ {0, 1}, an observable of the kind the record's formal results are
stated for ([CLAIM-107](../claims.d/CLAIM-107.md), [CLAIM-635](../claims.d/CLAIM-635.md)) and a probe in the sense of [TERM-069](TERM-069.md). A
graded predicate is a bounded observable in the same place.

Its **constraint set** is A_p = {x : f_p(x) = 1}, the versions that pass. An
entry's predicates together allow the versions in A = ∩ A_p.

A predicate is added to an entry whose version passes it or fails it, and
the difference is the one [CLAIM-772](../claims.d/CLAIM-772.md) draws between anchoring and convention:

- a **descriptor** is one the entry passes when it is added, such as an
  exact value on a dimension that was undescribed. Adding it moves nothing:
  it only excludes other versions, so the admissible sets go down and the
  entry stays in each. The dimension stops drifting at the entry's own
  value, which puts it in the conserved part ([TERM-132](TERM-132.md)). It holds the
  value the entry has when the descriptor is added, so a descriptor added
  late preserves a drifted state. Descriptors never conflict: the entry
  passes them all;
- an **imposition** is one the entry fails when it is added. Enforcing it
  moves the entry to the predicate's value, and what that leaves depends on
  where the value came from. From the schema or a convention, common to
  entries, the dimension carries nothing of this one: the contracting part,
  forgetting. From the entry's source, as in correcting a misquote, the move
  restores what had drifted: anchoring.

A predicate can look like a descriptor and be an imposition. A tag from a
closed vocabulary is a descriptor when it fits; when the list lacks the
right word and the nearest wrong one is used, the entry has been moved to
fit the vocabulary. CLAUDE.md's rule that a missing word is added by
decision, never replaced by the nearest wrong one, keeps tagging a matter of
descriptors.

A predicate is **hard** when the step refuses a version that fails it (lint,
a resolving code) and **soft** when failing it only costs something (a prose
convention, a reviewer's habit).

## What it is not

- **A field.** A field is a slot the schema offers; a predicate is a filled
  slot or a relation, a question with an answer for this entry.
- **A claim.** A claim's title is a proposition the record holds a credence
  in, about the world or the record. A predicate is about one entry's text,
  and the entry passes it or not.
- **The probe family of [TERM-069](TERM-069.md).** That is a declared set of tests under
  which two objects are equivalent. An entry's predicates are one entry's
  tests, accrued over its life, and they say what versions of it are
  allowed, not when two things count as the same.

## Note of 2026-11-22: Freeman and Pfenning, read
<!-- inactive-ok-file: THEORY-2259 — Proposed; filed for LEAD-215 -->

Freeman and Pfenning's refinement types ([THEORY-2259](../theory.d/THEORY-2259.md); [NOTE-2350](../notes.d/NOTE-2350.md)) have a
descriptor and lack an imposition. An annotation is accepted only when the
term already has a refinement below it (RESTRICT, p. 8), and nothing moves
the term: an annotation accepted is a descriptor in this term's sense. The
refinements available are a finite lattice the programmer declares in
advance; what the declarations lack cannot be said of a term, and is added
by a new declaration. That parallels the closed tag vocabulary above, kept
a matter of descriptors by adding words by decision. The paper's motive is
the same walk from prose to mechanism: "the programmer is encouraged to
make explicit the distinctions which currently must remain implicit or
informal in code comments" (p. 2). Parallels only; the definition stands.

## Note of 2026-11-22: Davies and Pfenning, read
<!-- inactive-ok-file: THEORY-2260 — Proposed; filed for LEAD-215 -->

A parallel. Freeman and Pfenning's refinements ([THEORY-2259](../theory.d/THEORY-2259.md)) are a
closed vocabulary declared in advance, and can be inferred; Davies and
Pfenning ([THEORY-2260](../theory.d/THEORY-2260.md); [NOTE-2351](../notes.d/NOTE-2351.md)) open it to any intersection,
inference becomes "most likely undecidable" (p. 2), and the properties
must be stated by the programmer and checked. Read across: a predicate
from a closed vocabulary can be read off an entry; one from an open
vocabulary has to be written. No change.

## Note of 2026-11-22: Rondon, Kawaguchi and Jhala, read
<!-- inactive-ok-file: THEORY-2262 — Proposed; filed for LEAD-215 -->

A parallel (no edge). In liquid types ([THEORY-2262](../theory.d/THEORY-2262.md); [NOTE-2353](../notes.d/NOTE-2353.md))
the descriptors that can be inferred are conjunctions from a finite set
of qualifiers the programmer supplies. A property the set cannot state is
not inferred, and the paper's remedy is "to manually add more qualifiers"
(p. 160), as the record adds a missing topic by decision rather than
using the nearest wrong one. The set is closed under conjunction and not
disjunction (p. 164). Unlike Freeman and Pfenning's declared lattice, the
vocabulary is of predicates, the record's own kind of test. The
definition stands.

## Note of 2026-11-22: Dunfield and Krishnaswami, read

A parallel, no relation written. A type checker is a predicate read as a
test in this term's sense: Coquand's checkExp "returns a boolean" (§9.1
of their survey of bidirectional typing; [THEORY-2310](../theory.d/THEORY-2310.md), read in [NOTE-2421](../notes.d/NOTE-2421.md)), and
in both of the survey's modes the term is an input that the judgment does
not change (§1). The survey's checked type, which it calls "a
requirement" (§4.4), can be passed or failed without moving anything:
[CLAIM-1327](../claims.d/CLAIM-1327.md) argues that this separates requiring from failing, which this
term's descriptor and imposition join.
