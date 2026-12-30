---
number: 2410
status: Proposed
formerly:
- THEORY-tmppnoot
promote_when: >-
  A reading of the work confirms that Geirhos, Jacobsen, Michaelis, Zemel,
  Brendel, Bethge and Wichmann state that many failures of deep neural
  networks are shortcut learning, decision rules that perform well on the
  training distribution and on i.i.d. tests but fail to transfer to the
  conditions intended, and that testing out of distribution is what detects
  them. Whether the account is right is not asserted.
title: 'Many failures of deep networks are shortcut learning, rules that pass standard tests and fail to transfer'
short_label: "Shortcuts fail transfer"
statement: >-
  Geirhos, Jacobsen, Michaelis, Zemel, Brendel, Bethge and Wichmann argue
  that many reported failures of deep neural networks are one phenomenon,
  shortcut learning: networks acquire decision rules that perform well on
  the training distribution and on independent and identically distributed
  tests but rest on cues that do not hold under the conditions intended, so
  they fail to transfer, and only testing out of distribution tells an
  intended solution from a shortcut
version: 1
tags:
- shortcut-learning
- representation-learning
date: '2026-12-02'
source:
- LIT-3380
corroborates:
- CLAIM-1457
summary: >-
  Geirhos, Jacobsen, Michaelis, Zemel, Brendel, Bethge and Wichmann,
  Shortcut Learning in Deep Neural Networks (2020). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-02 ("and yes, go ahead and write expected readings where they're
  still needed"). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read, and
  the record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1457, CLAIM-1406, TERM-184, CLAIM-1428 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2410: Many failures of deep networks are shortcut learning, rules that pass standard tests and fail to transfer

Robert Geirhos, Jörn-Henrik Jacobsen, Claudio Michaelis, Richard Zemel,
Wieland Brendel, Matthias Bethge and Felix A. Wichmann, "Shortcut Learning
in Deep Neural Networks", Nature Machine Intelligence 2(11), 2020, [LIT-3380](../literature.d/LIT-3380.md).

## The account, as expected

The authors gather failures from vision, language and other domains, among
them classifiers that rely on texture or background rather than shape, and
medical models that read hospital-specific marks rather than pathology, and
argue that they share a cause. A shortcut is a decision rule that is good on
standard benchmarks, which draw test cases from the training distribution,
and bad under the conditions the task is meant to cover. Networks find such
rules because the training data and objective do not rule them out and
simpler cues are often easier to learn, and the same holds of shortcut-
taking in animals and students. Their remedies are diagnostic: test out of
distribution, interpret results as evidence about the rule a model learned,
and do not take benchmark success for the intended ability.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1406](../claims.d/CLAIM-1406.md) (a shortcut is the earliest-learnable correlate that is reliable
over the training family) defines a shortcut from this work, and its first
sentence, that the cheaper cue is learned first, is the account's "simpler
cues are easier to learn" sharpened. It rests on the account, so the lead
should add this THEORY to [CLAIM-1406](../claims.d/CLAIM-1406.md)'s `grounds`, beside [THEORY-279](THEORY-279.md);
[LEAD-286](../leads.d/LEAD-286.md), which plans the reading and a test, should then come early.

It corroborates [CLAIM-1457](../claims.d/CLAIM-1457.md) (a shortcut is harmless within its training
family and pathological in the jurisdiction it is granted): the account
independently finds that shortcut rules are as good as the intended solution
on i.i.d. tests and fail exactly off the training distribution, which is the
claim's first half. The claim's second half, that limiting jurisdiction
rather than fixing the objective prevents the harm, is the record's and not
the account's. It bears also on [TERM-184](../terms.d/TERM-184.md), [DISTINCTION-002](../distinctions.d/DISTINCTION-002.md), [CLAIM-1428](../claims.d/CLAIM-1428.md) and
[CASE-416](../cases.d/CASE-416.md), at the outline's Chapter 9 step 5.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. It is a perspective that unifies reported findings
under one name; it does not show that every failure it lists has the same
mechanism, and "shortcut" is defined relative to an intended solution that
the authors grant is often unstated.
