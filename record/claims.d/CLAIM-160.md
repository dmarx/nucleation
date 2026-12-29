---
number: 160
status: Proposed
status_note: >-
  On 2026-10-30: [CLAIM-171](CLAIM-171.md) is unanswered. Its argument as stated runs
  from how intended meaning is accessed to what constitutes it, which
  this claim already separates; what remains is the thesis that a
  projected receiver has no identity apart from readings, and neither
  side of it is held: Grice's analysis ([THEORY-444](../theory.d/THEORY-444.md)), on which what an
  utterer means is fixed by the utterer's intention toward an audience
  and read by public criteria, is Proposed, and the reception-side
  readings ([QUESTION-073](../questions.d/QUESTION-073.md)) are unread. Holding [THEORY-444](../theory.d/THEORY-444.md) in a form that
  covers an absent, projected receiver, or an argument that something
  other than a reading fixes that receiver, would answer it.
formerly:
- CLAIM-tmpdfqoo
title: 'Intended meaning is fixed at the write'
short_label: "Writing fixes meaning"
statement: >-
  Data written for a potential future receiver has its intended meaning
  fixed by the write: even if it is never read, what it was meant to say was
  settled when it was stored
version: 4
history:
- version: 2
  date: '2026-10-30'
  note: >-
    CLAIM-255 leaves complements; it now rests on this claim (status
    review, ADR-057). The claim is unchanged.
- version: 3
  date: '2026-10-30'
  note: >-
    At the twenty-fourth status review, at the status review's ruling
    (the owner delegated these rulings). THEORY-444, Grice's analysis of
    speaker meaning read in full in NOTE-735, joins corroborated_by
    (ADR-058): it fixes what an utterer means by the utterer's intention
    toward an audience, and this claim does not rest on it. The defeat
    condition's "CLAIM-115 already makes that receiver-relative" now
    names CLAIM-220, which superseded it, and the directive that called
    CLAIM-074 and CLAIM-115 Proposed is corrected. The claim is
    unchanged, and CLAIM-171 is not conceded.
- version: 4
  date: '2026-11-11'
  note: >-
    Reading review of 2026-11-11, by question: bears_on QUESTION-075
    added. The question's note of 2026-10-12: CLAIM-160 and CLAIM-171
    are "filed positions" on "whose receiver counts", and "neither
    answers this question as posed". CLAIM-160's projected receiver is
    "the source-side counterpart of 'the translation's intended
    audience'". No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A stored message whose intended meaning, by the line's own observables,
  turns out to depend on who eventually reads it, where no fact about
  the writer's projected receiver and context settles it. Alternatively,
  intended meanings that cannot be recovered even in principle from the
  write and its context of production, so that "fixed" does no work.
  Disagreement among readers does not count: it is a fact about
  recoverability, and CLAIM-220, which superseded CLAIM-115, already
  makes that receiver-relative.
tags:
- pragmatics
- philosophy-of-language
- information-theory
date: '2026-10-11'
line: pragmatic-transport
grounds:
- CASE-043
- CASE-048
complements:
- CLAIM-204
uses:
- TERM-030
summary: >-
  The owner's claim of 2026-10-11, in their words: "data is written with
  a potential future receiver in mind. even if the data is never read,
  its intended meaning was fixed by the write." It separates when
  identity is fixed (at the write, relative to a projected receiver)
  from when fidelity is measured (at a read, relative to an actual one),
  which the line had left unsettled. It does not say what a text means
  to a given reader is fixed.
bears_on:
- QUESTION-029
- QUESTION-075
---
<!-- pattern-ok-file: retired-citations CLAIM-255 — Proposed; filed 2026-10-12 from the interlocutor's reading as advice, cited in a note as open -->
<!-- pattern-ok-file: retired-citations CLAIM-115, CLAIM-151 — Superseded (by CLAIM-220) or Proposed; the line's receiver-side claims this one was placed beside, cited as they stood -->
<!-- pattern-ok-file: retired-citations CLAIM-171 — Proposed; the open objection to this claim -->
<!-- pattern-ok-file: retired-citations CLAIM-204, CLAIM-217 — Proposed; cited in a note of 2026-10-12 as open, for what each holds, not as settled -->

# CLAIM-160: Intended meaning is fixed at the write

## The claim

The owner put it as a variant of the tree falling in the woods
([CASE-049](../cases.d/CASE-049.md) → [CASE-043](../cases.d/CASE-043.md)): "information storage as a variant of
tree-in-woods case. data is written with a potential future receiver in
mind. even if the data is never read, its intended meaning was fixed by the
write".

The variant differs from the tree in exactly one respect. The tree's fall
has no receiver it was made for, so the question whether it "made a sound"
is about a physical event and a perceiver. A write is made for someone: a
reader the writer projects, with a common ground the writer assumes. In
[TERM-030](../terms.d/TERM-030.md)'s terms, the write fixes the frame as the writer configures it
(speaker, audience, common ground, norms, genre). What it was meant to say
is relative to that frame and is settled when the write is made. A later
read, or none, does not reach back and change it.

This places the line's two tests at two different times. [CLAIM-115](CLAIM-115.md) and
[CLAIM-074](CLAIM-074.md) make fidelity receiver-relative: what an actual reader can
reconstruct, at that reader's state of adaptation. [CLAIM-151](CLAIM-151.md) makes the act
partly constituted by expected uptake. This claim says the expectation is
the writer's, fixed at the write, and the reconstruction is the reader's,
measured at each read. An unread record has an intended meaning and no
fidelity to measure.

## The joke as a test

[CASE-048](../cases.d/CASE-048.md) is the hardest case the owner offered. A joke seen at eight
and again at thirty seems to change its meaning for the same person. On
this claim, what changed is what that reader can reconstruct ([CLAIM-074](CLAIM-074.md)'s
"states of adaptation of the same interpreter"). The joke's intended
meaning did not change. It was written for two audiences at once. The
child's reading is the layer addressed to the child, not a failed reading
of the adult one. The objection [CLAIM-171](CLAIM-171.md) reads the same case the other
way.

## What it does not say

- **That what a text means to a reader is fixed.** That is the reader's
  reconstruction and changes with them.
- **That the writer's intention is always recoverable.** It is fixed, not
  thereby accessible. The line's probe questions ([QUESTION-031](../questions.d/QUESTION-031.md)) are about
  access.
- **That every inscription has a projected receiver.** A trace no one
  wrote for anyone, such as tree rings or a sensor's raw log, is closer to
  the tree than to the variant.

## Note of 2026-10-12: whose uptake fixes the act, left to the owner

[CLAIM-151](CLAIM-151.md) version 2, restated in PR [#121](https://github.com/dmarx/nucleation/issues/121), is built to defeat accounts that
fix the act by the utterance and the speaker's internal states alone, on
cases in which the speaker's intention is held fixed and the audience's
role changes. [CLAIM-217](CLAIM-217.md) makes competent participants' uptake "part of
what makes the fact", and [CLAIM-204](CLAIM-204.md) rests on it. This claim reads
[CLAIM-151](CLAIM-151.md)'s expected uptake as the writer's, fixed at the write. This
claim and [CLAIM-204](CLAIM-204.md) are both filed as answers to [QUESTION-029](../questions.d/QUESTION-029.md), and no
relation joins them. If "identity" here means intended meaning only, the
two need not conflict; if it means the act, they do. Which reading holds,
and what follows for this claim's `answers` edge, is left to the owner.

## Note of 2026-10-12: the interlocutor's reading, as advice

The interlocutor's reading of 2026-10-12 recommends to "Retain CLAIM-160 for intended meaning, retain [CLAIM-151](CLAIM-151.md) for socially constituted act identity", on its distinction between "intending to perform an act, performing that act, and being recognized as having performed it" ([CLAIM-255](CLAIM-255.md)). Recorded as advice. Whether this claim narrows to intended meaning, and what follows for its answer to [QUESTION-029](../questions.d/QUESTION-029.md), is still the owner's.

## Note of 2026-10-28: intended meaning, beside the act

The owner's ruling on the fourth status review settles the note of
2026-10-12. This claim is about intended meaning, fixed when it is written.
[QUESTION-029](../questions.d/QUESTION-029.md) asks about the identity of the communicative act, which is
[CLAIM-151](CLAIM-151.md)'s and [CLAIM-204](CLAIM-204.md)'s ground, so this claim bears on that question
and does not answer it. Read that way, it does not conflict with [CLAIM-204](CLAIM-204.md),
and the two complement each other: intending to perform an act against the
act performed and taken up, the interlocutor's distinction of 2026-10-12.
