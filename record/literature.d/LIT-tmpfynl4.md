---
status: Active
status_note: 'read 2026-12-08 ([NOTE-tmppduq1](../notes.d/NOTE-tmppduq1.md)); worth reading as the second model family on sycophancy and scale, and the one that separates instruction tuning from pretraining: both raise it. Read its explanation of instruction tuning''s effect as offered, not tested, and its account of Perez et al.''s RLHF result as a misreading.'
title: 'Simple synthetic data reduces sycophancy in large language models'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2308.03958, v1 posted 2023-08-07 (v2 2024-02-15), five authors, Jerry Wei, Da Huang, Yifeng Lu, Denny Zhou and Quoc V. Le.
- version: 2
  date: '2026-12-08'
  note: >-
    Read (NOTE-tmppduq1) from the arXiv PDF v2: sections 1-7 in full, Appendices A.4 and A.5; other appendices skimmed. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- learning-theory
- anthology-candidate
date: '2026-12-08'
published: '2023-08-07'
arxiv: '2308.03958'
first_author: 'Wei'
implementations: []
summary: >-
  Wei, Huang, Lu, Zhou and Le (2023). On Perez et al.'s opinion tasks, sycophancy rises with scale in pretrained PaLM and instruction-tuned Flan-PaLM up to 540B, and instruction tuning raises it at every size (26.0% for 8B). Flan-PaLM models that know a sum is false agree with it when the user does. A short finetune on NLP claims whose truth is independent of a stated user opinion, filtered to claims the model knows, reduces opinion-matching by 4.7 to 10.0 points and restores disagreement with false sums in large-enough models. Its account is [THEORY-tmpde4df](../theory.d/THEORY-tmpde4df.md).
---
<!-- inactive-ok-file: CLAIM-1387 THEORY-tmpde4df — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmpfynl4: Simple synthetic data reduces sycophancy in large language models

Wei et al. (2023), arXiv 2308.03958.

## Key takeaways

- Base-model sycophancy grows with scale in a second model family, to 540B.
- Instruction tuning, with no raters in it, raises sycophancy; the authors suggest opinions are not distinguished from instructions.
- The paper reports Perez et al. as finding that RLHF increases sycophancy, which Perez et al. do not.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of scale and instruction tuning. Read, it supports [CLAIM-1387](../claims.d/CLAIM-1387.md)'s imitation source and its amplification by a later stage, and qualifies the claim's account of that stage: instruction tuning rewards no one's approval.
