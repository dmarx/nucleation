---
status: Proposed
promote_when: >-
  A reading of the work confirms that Balde, Roy, Mondal and Ganguly
  state that a vocabulary fitted during fine-tuning by a fragment score
  on the task's reference summaries improves medical summarization over
  the base vocabulary, most in high out-of-vocabulary settings. Whether
  the account is right is not asserted.
title: 'Adapting a pretrained summarizer''s vocabulary to the task''s reference summaries improves medical summarization, most where out-of-vocabulary terms are dense'
statement: >-
  Balde, Roy, Mondal and Ganguly propose MEDVOC, which treats a
  pretrained summarizer's vocabulary as a parameter fitted during
  fine-tuning, adding medical subwords chosen by how much they reduce
  the fragmentation of the task's reference summaries, and find that it
  improves medical summarization over the base vocabulary, most where
  the reference summaries are dense in out-of-vocabulary terms.
version: 1
tags:
- representation-learning
date: '2026-12-05'
source:
- LIT-tmpxg6b4
corroborates:
- CLAIM-tmpy56v4
summary: >-
  Balde, Roy, Mondal and Ganguly, MEDVOC (2024). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until
  read, and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpxg6b4 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp6qwkd: Adapting a pretrained summarizer's vocabulary to the task's reference summaries improves medical summarization, most where out-of-vocabulary terms are dense

Balde, Roy, Mondal and Ganguly (2024), IJCAI 2024 (main track), 6180-6188; arXiv 2405.04163.

## The account, as expected

Balde, Roy, Mondal and Ganguly propose MEDVOC, which treats a pretrained
summarizer's vocabulary as a parameter fitted during fine-tuning, adding
medical subwords chosen by how much they reduce the fragmentation of the
task's reference summaries, and find that it improves medical
summarization over the base vocabulary, most where the reference
summaries are dense in out-of-vocabulary terms.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

[CASE-tmp567bi](../cases.d/CASE-tmp567bi.md) reports the work as the exchange gave it; this THEORY is
the account the case would be reported in, and the lead may add it to
the case's reported_in. [CLAIM-tmp6qdxw](../claims.d/CLAIM-tmp6qdxw.md) and [CLAIM-tmp0znl1](../claims.d/CLAIM-tmp0znl1.md) ground that
case, and so rest on this account through it. It corroborates
[CLAIM-tmpy56v4](../claims.d/CLAIM-tmpy56v4.md): the general vocabulary the summarizers start with has
the capacity but fragments the terms medical summaries need, and
reallocating it to them is what helps. It bears on [CLAIM-455](../claims.d/CLAIM-455.md): the
vocabulary is fitted to one downstream task's summaries, not to medical
text at large.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The assistant knows the work from its abstract
rather than its details, so the size of the gains and the selection
procedure are the reading's to settle. The models are encoder-decoder
summarizers of moderate size; the account does not show the effect on
large language models, which [CASE-tmp0s9nc](../cases.d/CASE-tmp0s9nc.md) reports from a later study.
