---
number: 456
status: Proposed
formerly:
- CASE-tmp0s9nc
title: 'Vocabulary adaptation for medical summarization by large language models in high out-of-vocabulary settings'
short_label: "Llama on medical terms"
statement: >-
  A 2025 study, as A reports it, finds that even a large language model
  with a vocabulary of about 128,000 entries (Llama-3.1) fragments medical
  terms badly, and that adapting its vocabulary gives summaries that
  medical experts judge more relevant and faithful
version: 1
standing: documented
kind: reported-study
reported_in:
- LIT-3595
tags:
- representation-learning
- linguistics
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
summary: >-
  Known from the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), unread: A4 §5 lists it without authors among "Other possible
  matches"; A5 §4.3 calls it Balde and colleagues' "subsequent" study, an
  attribution the record has not checked. The findings are A's report. The
  wording is A's (ChatGPT, at A4 and A5 of the exchange "Universal Memory
  Schema Argument"); adopting it is the owner's call.
---

# CASE-456: Vocabulary adaptation for medical summarization by large language models in high out-of-vocabulary settings

## The case

Evaluation of LLMs in Medical Text Summarization: The Role of Vocabulary
Adaptation in High OOV Settings (Findings of ACL 2025). A4 §5 gives it as
"— 2025" with the finding "Medical experts judge vocabulary-adapted
summaries more relevant and faithful." A5 §4.3: "Their subsequent [study]
extends the argument to contemporary large language models. Even
Llama-3.1, with approximately 128,000 vocabulary entries, exhibits
problematic fragmentation of medical terminology. Medical expert
evaluations found improvements in relevance and faithfulness following
vocabulary adaptation."

## What it can show

That a vocabulary several times larger than older models' still splits a
specialized domain's terms, and that reallocating vocabulary to them was
judged to help: the instance behind the claim, filed in this batch, that
representational capacity is not allocation. It does not measure what the
large vocabulary is allocated to instead. Authorship (A5 attributes it to
MEDVOC's authors) is unverified.
