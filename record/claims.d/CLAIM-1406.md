---
number: 1406
status: Proposed
formerly:
- CLAIM-tmpgmvhl
title: 'A shortcut is the earliest-learnable correlate that is reliable over the training family'
short_label: "Shortcuts learned first"
statement: >-
  When both a truthmaker and a correlate of it are reliable over the
  family a learner is trained on, the learner acquires whichever is
  cheaper to learn first, and networks learn low-order, low-frequency
  structure first; once the correlate makes the training answers
  reliable, the pressure toward the truthmaker is gone where the
  objective is satisfied by the correlate (a zero-one loss, or a
  margin loss at its margin), and elsewhere need not be directed toward it,
  since under cross-entropy the gradient that remains can go on
  strengthening the correlate; so a shortcut is the earliest-learnable
  correlate that is reliable over the training family, it fails
  exactly on interventions that separate the correlate from the
  truthmaker, and it is prevented by training families in which the
  correlate is not reliable
version: 4
role: thesis
warrant: interpretive
defeated_if: >-
  Shortcuts that are harder to learn than the truthmaker they displace,
  such as a model adopting a higher-order correlate over a simpler
  available truthmaker; or learners that go on to acquire the truthmaker
  after the correlate has already made their training answers reliable,
  without any change to the training family.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): bears on QUESTION-039, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    CLAIM-1086 moved from rests_on to complements, in the follow-up to the
    promotion review of 2026-12-07, at the owner's word ("open the
    follow-up PR as recommended"; the curation entry of 2026-12-07 08:56,
    section 10): by its own words it needs only the diagnosis CLAIM-1086
    and CLAIM-1028 share. The premise check found the edge misplaced. No
    change to the statement.
- version: 4
  date: '2026-12-08'
  note: >-
    Narrowed at the owner's word of 2026-12-08, after the promotion
    review of that day (dmarx/nucleation#1063), as the note of
    2026-12-02 found: the step that correct training answers remove
    the pressure toward the truthmaker holds where the objective is
    satisfied by the correlate, not under cross-entropy, whose
    gradient is nonzero at every finite logit (A18 §6, A20 §5). The
    claim stays Proposed until its expected reading of Geirhos et al.
    is read (LEAD-286).
tags:
- shortcut-learning
- learning-theory
- representation-learning
- epistemology
date: '2026-11-27'
line:
- learned-structure
- gamed-evaluators
works:
- organizational-origins-of-misalignment
bears_on:
- QUESTION-493
- QUESTION-039
grounds:
- THEORY-279
- THEORY-759
- THEORY-794
- CASE-416
- THEORY-2410
complements:
- CLAIM-1086
summary: >-
  Filed when the owner asked, 2026-11-27, "what's our current account of
  shortcut learning? I don't think we use that language". The record held
  the definition ([CLAIM-1086](CLAIM-1086.md), [CLAIM-1028](CLAIM-1028.md), [CASE-416](../cases.d/CASE-416.md)) and the order of
  acquisition ([THEORY-279](../theory.d/THEORY-279.md), [THEORY-759](../theory.d/THEORY-759.md)) apart. This claim joins them into an
  account of why shortcuts arise. The step that a reliable correlate
  removes the pressure toward the truthmaker is the assistant's. The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1086, CLAIM-1028, THEORY-794 — Proposed or Open; the definition, the order of acquisition, the remedy, and the question -->

# CLAIM-1406: A shortcut is the earliest-learnable correlate that is reliable over the training family

## The claim

**What a shortcut is.** [CLAIM-1086](CLAIM-1086.md) and its counter [CLAIM-1028](CLAIM-1028.md) already say it.
In [CASE-416](../cases.d/CASE-416.md) a classifier is right on every item of its test family because it
reads a watermark that, in that family, always accompanies the class. It is
reliable, and it does not know. The two claims disagree about what knowing
adds. They agree on the diagnosis: intervene on the cue and on what makes
the answer true, separately. A system that reads an effect of the truth, as
smoke is of fire, survives the intervention. A system that reads a
correlate does not. The machine-learning name for the second is a shortcut
(Geirhos and colleagues, 2020: decision rules that do well on standard
benchmarks and fail to transfer).

**Why it arises.** The record holds the order in which networks learn, in
other entries. [THEORY-279](../theory.d/THEORY-279.md) says image classifiers and language models act on
first-order statistics before second-order ones. [THEORY-759](../theory.d/THEORY-759.md) says networks fit
low frequencies first, even when the high ones are stronger. Put the two
together. When a correlate and the truthmaker are both reliable in training,
the learner gets whichever is cheaper first. Once the correlate makes the
training answers right, the error that would have driven learning toward the
truthmaker is gone. Nothing in the training family asks for more. The
shortcut is not a mistake the learner makes. It is the training family's
answer, found early.

**What prevents it.** A family in which the correlate is not reliable. That
is [THEORY-794](../theory.d/THEORY-794.md)'s finding about compositional generalization: diversity of the
combinations seen, not the volume of data, drives it. Denison and colleagues
make the same diagnosis of their reward-gaming curriculum's low
generalization ("if we had 4,000 settings instead of 4"; their reading is
filed in a unit not yet merged here).

## What it predicts

- Shortcuts will be low-order features: texture over shape, a watermark over
  an object, a word over a meaning.
- Adding more examples drawn the same way will not remove a shortcut.
  Breaking the correlation will.
- A shortcut learned early will persist after the truthmaker becomes
  learnable, unless the family changes.

## What it does not say

Which of [CLAIM-1086](CLAIM-1086.md) and [CLAIM-1028](CLAIM-1028.md) is right about knowledge. This claim needs
only the diagnosis they share.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A18 §6 and A20 §5


Two qualifications, A's (ChatGPT, A18 and A20 of the exchange "Propose
Executive Summaries", 2026-11-30). Neither changes the claim here.

**The error is not gone.** The statement says that once the correlate makes
the training answers reliable, "the error that would have driven the
learner toward the truthmaker is gone". A18 §6: "a binary classifier can
achieve 100% classification accuracy while continuing to receive gradients
from cross-entropy loss. Correct classification does not mean the model has
reached a stationary point of its objective." A20 §5 gives the
calculation: for a positive example with logit z the loss is log(1 + e^−z)
and its derivative −1/(1 + e^z), nonzero at every finite z. The assistant
checked the derivative; it is right. A20 adds the limit: "It does not
establish that continued optimization will discover the more robust
feature. The available pressure may continue strengthening the shortcut
instead." So the step holds where the operative objective is satisfied by
the correlate (zero-one loss, or a margin loss at its margin), not for
cross-entropy, regularization or auxiliary losses. A20 §5 separates four
propositions the statement joins: that a reliable correlate can stand in
for the truthmaker; that learners acquire cheaper features earlier; that
early acquisition removes the pressure toward other features; and that
breaking the correlation prevents the shortcut. "The second and third
propositions are particularly important because they need not coincide."
The second defeater (later acquisition of the truthmaker with the family
unchanged) already tests the third.

**The edge to [CLAIM-1086](CLAIM-1086.md).** The claim rests on [CLAIM-1086](CLAIM-1086.md), yet "What it
does not say" ends: "This claim needs only the diagnosis they share." A20
§5: "The recorded dependency is stronger than the dependency its argument
acknowledges." The change the assistant would propose: drop
`rests_on: CLAIM-1086` and state the shared diagnosis (intervene on the
cue and on the truthmaker separately) in the claim, keeping [CLAIM-1086](CLAIM-1086.md) and
[CLAIM-1028](CLAIM-1028.md) as neighbours, or rest on an entry stating the diagnosis, if
one is filed. A20: "Removing this particular `rests_on` edge would not
establish CLAIM-1406." The relation change, and any narrowing of the
statement along A20's proposed wording, wait on the owner.

## Note of 2026-12-02: grounded on an expected reading

Added `grounds: THEORY-2410`, an expected reading filed at the owner's direction of 2026-12-02 ("go ahead and write expected readings where they're still needed"). The claim takes its definition of a shortcut from Geirhos et al., beside [THEORY-279](../theory.d/THEORY-279.md). Under [ADR-167](../decisions.d/ADR-167.md) the reading's Proposed standing carries to this entry, and the dependence marks the work as one to read sooner. The edge is the assistant's (Claude's).

## Note of 2026-12-08: narrowed

The statement now carries the restriction the note of 2026-12-02 found.
Correct training answers remove the pressure toward the truthmaker only
where the objective is satisfied by the correlate. Under cross-entropy the
pressure remains, but it need not be directed toward the truthmaker. The first
defeater and the second, which tests whether that pressure finds the
truthmaker, are unchanged.
