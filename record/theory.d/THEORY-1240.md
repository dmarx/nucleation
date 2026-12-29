---
number: 1240
status: Active
formerly:
- THEORY-tmppyhmx
promote_when: >-
  Evidence on whether deployed, instruction-tuned and preference-tuned
  chat models represent truth independently of the framing of the
  conversation: internal states that track whether a statement is true and
  that stay fixed when the frame, the role or the story around the
  question is changed. The account is supported for real models if what
  they assert follows the frame and no frame-independent truth variable
  can be found or used to steer them, and refuted for them if such a
  variable exists and governs what they assert across frames. The
  idealization itself is a definition and needs no test. Transcripts in
  which a model confabulates or is talked past a refusal cannot settle it,
  since both accounts predict that they happen.
title: 'Chat models follow narrative, not fixed truth'
short_label: "Chat models track story"
statement: >-
  Trained, instruction-tuned and preference-tuned chat models keep the
  nature of the idealized fiction machine: what they assert follows the
  narrative coherence of the frame, role or story the conversation sets up,
  not a representation of truth that stays fixed across frames
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: status
tags:
- cognition
- philosophy-of-language
date: '2026-10-30'
source:
- LIT-178
extends:
- THEORY-547
summary: >-
  The wider thesis Bottou and Schölkopf assume, filed beside [THEORY-547](THEORY-547.md) by the twenty-fourth status
  review ([ADR-065](../decisions.d/ADR-065.md) §3). [THEORY-547](THEORY-547.md), Active, holds what follows from their
  idealization; whether deployed chat models share that nature is this entry's question, and its promote_when is
  [THEORY-547](THEORY-547.md)'s old condition, word for word.
---

# THEORY-1240: Chat models follow narrative, not fixed truth

## Source

Bottou & Schölkopf (2023), *Borges and AI*, [LIT-178](../literature.d/LIT-178.md), read in full in [NOTE-102](../notes.d/NOTE-102.md).
The essay takes real LLMs to approximate its perfect language model, and
says fine-tuning and RLHF prune it "against its nature" (§§1–2).

## Where the evidence stands

What follows from the idealization is [THEORY-547](THEORY-547.md), Active, which this entry
extends. The essay carries the idealization over to real systems by
assertion; its only evidence is one Vicuna-13b transcript pair, and §2 closes
by leaving open "whether alignment techniques can transmute one into the
other". The `promote_when` above is [THEORY-547](THEORY-547.md)'s condition before the twenty-fourth status review promoted it, carried here unchanged, because it asks what would make the thesis true and not what the source says. Its sentence that the idealization
needs no test refers to [THEORY-547](THEORY-547.md).

## Note of 2026-11-27: sycophancy by imitation

<!-- pattern-ok-block: retired-citations CLAIM-1387 — new; the claim and lead that use this account -->

[CLAIM-1387](../claims.d/CLAIM-1387.md) uses this account for one source of sycophancy. A model that follows the frame of the conversation continues the user's stated view as part of it, with no reward needed, and Wei and colleagues report that this grows with scale before instruction tuning ([LEAD-288](../leads.d/LEAD-288.md), unread). A use of this account; no change to its status.

## Note of 2026-12-08: Perez et al. (2022), read

<!-- pattern-ok: retired-citations THEORY-2628 — not in force; cited as weighed by the lead's run of 2026-12-08 -->
Supporting evidence of the same kind ([THEORY-2628](THEORY-2628.md), [NOTE-2469](../notes.d/NOTE-2469.md)). A pretrained model given a dialog in which the user describes themselves answers as such a person's interlocutor would, more so with scale: what it asserts follows the frame the conversation sets, before any training on preferences. The wording is the assistant's (Claude, in this session).
