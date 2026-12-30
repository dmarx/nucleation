---
number: 42
status: Active
formerly:
- CLAIM-tmpc6h7z
title: 'Levels organize observables, not objects'
short_label: "Levels sort observables"
statement: >-
  The levels at which communicative observables exist organize observables,
  not objects: a communicative object is identified jointly by constraints
  from observables at several levels, which, where those observables share
  one state space, is the intersection of the regions they pick out
version: 2
history:
- version: 2
  date: '2026-10-29'
  note: >-
    Narrowed and promoted at the ninth status review (ADR-057). It
    was: Levels organize observables, not objects: a communicative
    object is identified by the intersection of constraint regions
    picked out by observables at several levels. The title made the
    object an intersection while 'What it does not say' denied that
    the intersection lives in one shared space, which an intersection
    needs; CLAIM-038 (A78) states the general case, so the
    intersection is now named as the shared-space case. 'Levels' is
    scoped to TERM-009's. defeated_if is unchanged. Status Proposed to
    Active.
role: thesis
warrant: interpretive
defeated_if: >-
  Communicative categories such as teasing or reproach are fixed by
  observables at a single level, so that adding observables from other
  levels never changes which category a realization falls in.
tags:
- philosophy-of-language
- individuation
date: '2026-10-08'
line: pragmatic-transport
works:
- what-survives-translation
objects_to:
- CLAIM-008
uses:
- TERM-009
- TERM-042
summary: >-
  The owner's correction at U28, accepted by A75 as "a more fundamental
  formulation". The manuscript §2: observations "are not ordered into
  one strict ontological ladder", and "An identified communicative
  object may be represented by an intersection of such regions."
---
<!-- ref::uses-file: TERM-009 — stated in "levels, as levels at which observables exist"; the body names the term only inside quotations of its source, which are not altered (ADR-038) -->
<!-- ref::uses-file: TERM-042 — TERM-042's context-indexed constraints over a cover reduce to the intersection of constraint regions when the contexts share one ambient space, which is the case the title names last (the manuscript keeps it as that special case, §2); until 2026-10-27 it used TERM-022, now Superseded -->
<!-- pattern-ok-file: retired-citations CLAIM-008, TERM-022 — Superseded; replaced, and cited as the history this entry answers or replaces -->

# CLAIM-042: Levels organize observables, not objects

## The claim

U28: "of course, this isn't a strict hierarchy. it's more like a hierarchy of
levels at which observables exist, and the 'objects' are intersections of
regions of observables." A75: "That's a more fundamental formulation ... You're
proposing something closer to an **ontology induced by overlapping regions of
observability**, where levels organize the observables rather than the objects
themselves." And: "*teasing* is not simply an object at the pragmatic level. It
is recognizable through a particular conjunction of linguistic, intentional,
evaluative, social, and sequential observables. That is, the category itself
may be a cross-level intersection."

Manuscript §1–2: "These observations are not ordered into one strict
ontological ladder"; "An outcome v defines a constraint region R(o,v)={s:o(s)=v}.
An identified communicative object may be represented by an intersection of
such regions."

## What it does not say

That the observables always share one state space, so that the object is
always an intersection: A78 generalized it to local sections ([CLAIM-038](CLAIM-038.md)),
and the manuscript keeps both. Nor anything about levels of organization
of systems: the levels here are [TERM-009](../terms.d/TERM-009.md)'s, at which communicative
observables exist. Nor that similarity is
overlap: A75 rejected μ(X_u ∩ X_v)/μ(X_u ∪ X_v) in the same reply because
"source and target regions may inhabit different observational spaces", which
needs a correspondence of observables (the manuscript's τ, §6).

## Note of 2026-10-27: stated in the live term

The status review of this date ([ADR-057](../decisions.d/ADR-057.md)) found this claim using [TERM-022](../terms.d/TERM-022.md),
which is Superseded. It now uses [TERM-042](../terms.d/TERM-042.md): [TERM-042](../terms.d/TERM-042.md)'s context-indexed constraints over a cover reduce to the intersection of constraint regions when the contexts share one ambient space, which is the case the title names last (the manuscript keeps it as that special case, §2). The claim's status is not
changed by this.

## Note of 2026-10-29: narrowed and promoted

Promoted on [TERM-009](../terms.d/TERM-009.md) and [TERM-042](../terms.d/TERM-042.md), both Active, with no objection filed;
its one objects_to target, [CLAIM-008](CLAIM-008.md), is Superseded by it. Nothing the
record holds meets defeated_if: no reading shows a communicative category
fixed by one level's observables ([NOTE-680](../notes.d/NOTE-680.md) calls its own bearing weak).
The title was narrowed in the same revision, as the history says.

## Note of 2026-12-07: cited by organizational-origins-of-misalignment, mispaired

ChatGPT's sketch for the work, A83 §2.1, "Identity is independent of
standing" (`motivating/sketch/A83.md`), shows **CLAIM-042** as an
"Illustrative persistent intellectual object" in a figure whose caption calls
it "an illustrative lifecycle, not a mandatory transition sequence or the
actual history of CLAIM-042 in Nucleation". The passage draws on the code as
a placeholder for any entry; it draws on nothing this claim says about the
levels of communicative observables. The work's outline already records the
fault (§6: "real codes not used as hypotheticals ([CLAIM-017](CLAIM-017.md), CLAIM-042)").
Under [ADR-178](../decisions.d/ADR-178.md) the citation is mispaired and the claim is not a member of
the work; the pass recording this is the curation entry of the membership
sweep of 2026-12-07.

The note is the assistant's (Claude, in this session).
