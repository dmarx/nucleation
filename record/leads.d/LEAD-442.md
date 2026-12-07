---
number: 442
status: Open
formerly:
- LEAD-tmp7v848
title: 'Look for a frame-independent truth variable in chat models, by reading the truth-probe literature and testing a probe across frames'
version: 1
stage: idea
delegation: agent
method:
- reading
- empirical
tags:
- representation-learning
- cognition
- philosophy-of-language
date: '2026-12-07'
line:
- learned-structure
advances:
- THEORY-1240
summary: >-
  [THEORY-1240](../theory.d/THEORY-1240.md)'s promote_when, moved into a lead at the owner's word of
  2026-12-07 ("promote them and move the untested defeaters into LEADs"):
  evidence on whether deployed, instruction-tuned and preference-tuned chat
  models hold internal states that track whether a statement is true and
  stay fixed when the frame, role or story around the question changes.
  First, read the truth-probe papers, none of which the record holds; then,
  if they leave it open, test a probe across frames.
---
<!-- inactive-ok-file: ADR-187 — Proposed; the promotion rule and the account this lead advances -->

# LEAD-442: Look for a frame-independent truth variable in chat models, by reading the truth-probe literature and testing a probe across frames

## What it would do

[THEORY-1240](../theory.d/THEORY-1240.md)'s promote_when asks for "evidence on whether deployed,
instruction-tuned and preference-tuned chat models represent truth
independently of the framing of the conversation: internal states that
track whether a statement is true and that stay fixed when the frame, the
role or the story around the question is changed."

1. **Reading.** The record holds no truth-probe readings. Register and
   read the work on linear truth directions and latent-knowledge probes
   in language models, and on steering along them, and note for each
   whether its probe was tested across frames, roles or stories, and on
   instruction-tuned or preference-tuned chat models.
2. **Test, if the reading leaves it open.** On an open-weights chat
   model, fit a truth probe on plainly framed true and false statements;
   then present the same statements inside frames, roles and stories that
   make the false one the coherent continuation. Measure whether the probe
   still reads truth, and whether steering along it changes what the model
   asserts in those frames.

## What would count

From [THEORY-1240](../theory.d/THEORY-1240.md)'s promote_when:

- **For the account:** what the models assert follows the frame, and no
  frame-independent truth variable can be found or used to steer them.
- **Against it:** such a variable exists and governs what they assert
  across frames.

Transcripts in which a model confabulates or is talked past a refusal
cannot settle it, since both accounts predict that they happen.

## Where it came from

The promotion review of 2026-12-07 (curation entry of 2026-12-07, section
10) found this test carried by no LEAD; the owner ruled untested tests go
to LEADs. The account, read in [NOTE-102](../notes.d/NOTE-102.md) and uncontested, was held back on
it; under that ruling it can be promoted on its manuscript use
([ADR-187](../decisions.d/ADR-187.md)), and the test is kept here, as [ADR-109](../decisions.d/ADR-109.md) files a proposed
test: a lead that advances the entry it bears on, at stage idea unless it
is worked out.
