---
status: Proposed
promote_when: >-
  A reading of the work confirms that Bai et al. state that a model
  trained by self-critique and AI feedback against a list of principles
  becomes harmless and less evasive without human harm labels. Whether the
  account is right is not asserted.
title: 'A written list of principles can stand in for human labels of harmlessness'
statement: >-
  Bai and colleagues propose Constitutional AI, training a harmless
  assistant from a short list of natural-language principles instead of
  human labels of harm: first the model critiques and revises its own
  responses against the principles and is fine-tuned on the revisions,
  then it is trained by reinforcement learning against a preference model
  fitted to the model's own judgments of which response better meets the
  principles; they find the result less harmful and less evasive than
  training on human harmlessness labels, at a better trade-off with
  helpfulness
version: 1
tags:
- philosophy-of-technology
- ethics
date: '2026-12-02'
source:
- LIT-tmpbl74e
summary: >-
  Bai et al., Constitutional AI (2022). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-02
  ("and yes, go ahead and write expected readings where they're still
  needed"). It is stated from the assistant's prior knowledge of the work.
  The work is unread, so the statement is unverified until read, and the
  record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpbl74e — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-tmp4blbc: A written list of principles can stand in for human labels of harmlessness

Yuntao Bai et al. (2022), Constitutional AI: Harmlessness from AI Feedback,
Anthropic, arXiv 2212.08073, [LIT-tmpbl74e](../literature.d/LIT-tmpbl74e.md).

## The account, as expected

Bai and colleagues propose Constitutional AI, training a harmless assistant
from a short list of natural-language principles instead of human labels of
harm: first the model critiques and revises its own responses against the
principles and is fine-tuned on the revisions, then it is trained by
reinforcement learning against a preference model fitted to the model's own
judgments of which response better meets the principles; they find the
result less harmful and less evasive than training on human harmlessness
labels, at a better trade-off with helpfulness.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is what [CLAIM-tmptkuii](../claims.d/CLAIM-tmptkuii.md) answers (Chapter 14 step 3): in Constitutional AI
the model being governed is also what judges whether a response falls under
a principle, the condition under which the claim says a rule's presence,
however high its precedence, cannot show that it governs conduct. It bears
on [CLAIM-tmpv22i3](../claims.d/CLAIM-tmpv22i3.md): the constitution is written and amended by the developer,
so the model executes it, and inquiry and amending authority lie outside it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The harmlessness results rest on the
developer's evaluations by crowdworkers and models; the principles'
authorship and amendment are outside what the paper studies, and the point
most often criticized is who writes the constitution, which Collective
Constitutional AI ([LIT-tmps6v3b](../literature.d/LIT-tmps6v3b.md)) addresses.
