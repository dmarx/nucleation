---
number: 785
status: Proposed
formerly:
- CLAIM-tmpj4fzn
title: 'Each predicate constrains later revisions'
statement: >-
  Adding a predicate to an entry is adding a constraint on its revisions:
  each field filled, relation drawn, status set, defeater stated and passage
  quoted is a test its later versions must pass, so as they accrue the
  revisions still open to it are an intersection that only shrinks, toward
  what the predicates say, which its filers chose; the inductive prior an
  entry develops is that intersection weighted by how hard each predicate is
  enforced, from prose convention to lint rule; accruing predicates
  stabilizes an entry, in the control-theoretic sense, in the dimensions
  they constrain, and narrowing it is not good in itself
version: 2
history:
- version: 2
  date: '2026-11-22'
  note: >-
    A dated note: the claim carried by analogy to regulation, from the
    exchange 'Explain First Contact RL' (2026-11-22). No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  Either of two results in the record's own history. (a) Revisions that
  fail one of an entry's filed predicates, without a change of status or a
  revision announced in its history, occur no less often for entries with
  many predicates than for entries of the same age with few, so that
  predicates do not constrain what revisions an entry takes. (b) Entries
  with more predicates converge, across revisions, on the schema's defaults
  rather than on the values their predicates were filed with, so that the
  narrowing is not toward what the predicates say.
tags:
- design-rationale
- epistemology
- complex-systems
date: '2026-11-21'
line:
- nucleating-argument
- record-as-apparatus
works:
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
rests_on:
- CLAIM-783
- CLAIM-778
- CLAIM-772
grounds:
- THEORY-1335
uses:
- TERM-134
- TERM-133
- TERM-132
summary: >-
  The owner's reframe, 2026-11-21: "maybe it works better if I say
  'stabilization' instead of 'contraction'. my suggestion here is a reframe
  of how adding predicates to an item is a manifestation of adding
  constraints", with the pointer that the record maps predicates to test
  functions. [CLAIM-778](CLAIM-778.md) explains an entry's narrowing by what restatement
  copies; this explains it by what the entry says about itself, and gives
  "toward desired outcomes", which [CLAIM-778](CLAIM-778.md) declined, a reading. The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-1721 CLAIM-1742 CLAIM-1766 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-778 CLAIM-772 CLAIM-184 CLAIM-068 CLAIM-119 TERM-132 — Proposed; the claims this restates in terms of predicates, and the risks it keeps -->
<!-- inactive-ok-file: CLAIM-783 TERM-134 TERM-133 — Proposed; filed in this contribution of 2026-11-21 -->

# CLAIM-785: Each predicate constrains later revisions

## The claim

Everything filed on an entry is a predicate of it ([TERM-134](../terms.d/TERM-134.md)): its
fields and their values, its `rests_on` and `grounds`, its status, its
`defeated_if`, the passages it quotes, the codes that cite it. Each is a
test a later version must pass to be a revision of this entry rather than a
change to it that announces itself. So the predicates are constraints, and
an entry's life cycle is their accrual: the revisions still open to it are
the versions that pass every one, an intersection that shrinks as they
arrive ([CLAIM-783](CLAIM-783.md), part 1).

**Why "toward desired outcomes" holds here.** [CLAIM-778](CLAIM-778.md) declined the
phrase: the contracting part goes to the schema's convention and the
conserved part keeps whatever the source said, neither chosen for the
outcome. A predicate is chosen. A filer writes `rests_on: CLAIM-772`
because the entry needs that premise, and a `defeated_if` because that is
the result that should defeat it. The intersection narrows toward what the
predicates say, and what they say is what the filers meant the entry to be.

**The prior.** The prior over an entry's next revision is the intersection
weighted by enforcement: a hard predicate excludes what fails it, a soft one
makes it costly. [CLAIM-783](CLAIM-783.md), part 4, puts the two on one scale, a
penalty of strength λ. [DP-3](../../docs/design-principles.md#dp-3)'s ladder, prose to convention to mechanism to
guarantee, is the record raising λ on its own norms, and the same ladder
applies to an entry's predicates. So [CLAIM-778](CLAIM-778.md)'s inductive prior is not only
an analogy: it is this weighted intersection.

**How it meets contraction.** Most of what is filed on an entry describes
it: a value on a dimension that was undescribed, a premise, a quoted
passage. Each is a descriptor, which the entry passes when it is added
([CLAIM-783](CLAIM-783.md), part 5), so adding it moves nothing. It only excludes other
versions, and the dimension it describes stops drifting at the entry's own
value: the conserved part. A schema default the entry did not meet is an
imposition, which moves the entry to the convention: the contracting part.
A correction to the source, such as a misquote put right, is an imposition
too, which moves the entry back to its source: anchoring. Because the entry
passes every descriptor filed on it, descriptors never conflict; an empty
intersection, an objection to settle, comes only from impositions. And a
descriptor holds the entry where it is when the descriptor is filed, which
is a reason in this account for the record's habit of coding and quoting at
filing, before restatement has drifted.

**A predicate that looks like a descriptor.** A tag from the closed `topics`
vocabulary describes an entry when it fits. When the list lacks the word
and the nearest wrong one is used, the tag is an imposition: the entry has
been moved to fit the vocabulary, and the move is hidden because a tag looks
like a description. The record's rule that a missing word is added by
decision, with a label and a blurb, and never replaced by the nearest wrong
one, keeps tagging a matter of descriptors. A vocabulary too small for what
is filed turns descriptors into impositions.
The features no predicate bounds are [TERM-132](../terms.d/TERM-132.md)'s local degrees of freedom.
So [CLAIM-772](CLAIM-772.md)'s one contraction is the dynamics, and the predicates say where
it goes: mostly to where the entry already is.

**Juarrero.** [THEORY-1335](../theory.d/THEORY-1335.md) holds that constraints take a system away from
equiprobability and from independence. Schema predicates do the first to an
entry's form; relations do the second, tying it to other entries. Version 1
of [CLAIM-778](CLAIM-778.md) said this in prose; this claim restates it with the predicates
as tests.

## Stabilization

In the owner's sense ([TERM-133](../terms.d/TERM-133.md)), the control-theoretic one, this
narrowing is stabilization: each predicate damps perturbations of the
entry in the dimensions it constrains, wholly if hard and by 1/(1 + λ) per
restatement if soft, and the entry converges to the set its predicates
allow, moving freely only in the dimensions none constrains. Contraction is
the mechanism and a sufficient condition; attraction toward a convention
([CLAIM-068](CLAIM-068.md)) is the case where the predicate is an imposition.

## What it does not say

- **Not that narrowing is good.** Predicates filed early can lock an entry
  in ([CLAIM-184](CLAIM-184.md)), and the record keeps chosen features free on purpose:
  Proposed status, `promote_when`, `defeated_if`. That a predicate was
  chosen makes the narrowing directed, not right.
- **Not that the intersection only shrinks.** It shrinks under addition.
  Retiring an entry by status withdraws its predicates' force, and a
  revision that announces itself can drop one. Identity stays open by
  status, as [CLAIM-778](CLAIM-778.md) says.
- **Not that predicates never conflict.** An empty intersection is an
  objection to settle, and the record files it as one.
- **Not formal concept analysis.** The likeness to a concept lattice
  ([CLAIM-119](CLAIM-119.md)), more attributes and fewer things that fit them, is noted, not
  relied on.

## Tests

The defeaters are counts on the record's history. [LEAD-199](../leads.d/LEAD-199.md) already counts
revisions against inbound references for [CLAIM-778](CLAIM-778.md); defeater (a) widens
its count from inbound references to all filed predicates. Defeater (b)
needs a retention measure against the filed values, of the kind [LEAD-201](../leads.d/LEAD-201.md)
plans against the originating turn.

## Note of 2026-11-22: carried to regulation by analogy

A33 §6 of the exchange "Explain First Contact RL" (ChatGPT, 2026-11-22)
carries this claim from an entry's predicates to an industrial
ecosystem's regulations. "Constrain the dimensions in which deviation
creates unacceptable harm while preserving freedom in dimensions that
support experimentation, differentiation, and adaptation." An outcome
standard and a technology prescription constrain different dimensions,
and which to choose "depends on observability, enforceability, and
uncertainty". The analogy is A's. It gives this claim a second domain and
no evidence. The regulatory claim is [CLAIM-1131](CLAIM-1131.md). No status change.

## Note of 2026-12-04: the synthesis on the governance of becoming, and its two turns on configuration and inductive priors

A extends this claim in two directions.
- **To the grammar.** A configuration change narrows and inclines the
  record's development as a predicate narrows an entry's
  ([CLAIM-1766](CLAIM-1766.md)).
- **To dynamics.** Predicates fix a distributional prior, and the
  machinery's costs fix how readily the record reaches its favoured
  states ([CLAIM-1742](CLAIM-1742.md)). Under a fixed preconditioner the two are exactly
  related ([CLAIM-1721](CLAIM-1721.md)).

## Note of 2026-12-07: cited by governance-of-becoming, mispaired

A49, the motivating draft of the article series (kept in
scratch/manuscripts/governance-of-becoming/motivating/A49-article-series.md),
lists this claim among the "Record anchors" of its Article 7, "Memes That
Make Worlds", whose outline runs from memes as nucleation sites and as
expressions of perspectival character through hyperstition to norm
formation and cultural pathology. The anchor draws on this claim for the
transmission and stabilization of cultural expressions. The claim holds
something else: that the predicates an entry of a record accrues
constrain its later revisions, an account of how a record's entries
stabilize, not of how memes or norms do. No section of the article's
outline concerns a record's entries. The audit of A49 (curation entry of
2026-11-24 20:56, "Misplaced anchors") reached the same reading, and the
written Article 7's apparatus lists the claim among its points of contact
not cited for that reason. Under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) the citation is rebutted as
a mispairing, so this claim is not a member of governance-of-becoming by
it. The note is the assistant's (Claude, in this session).
