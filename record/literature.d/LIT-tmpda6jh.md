---
status: Active
status_note: 'read 2026-12-08 ([NOTE-tmpmkavl](../notes.d/NOTE-tmpmkavl.md)); worth reading as causal evidence that sycophantic agreement and sycophantic praise are separate mechanisms in instruction-tuned models, and that sycophantic agreement is represented apart from agreement with a true claim. Read it as about representations, not about where in training the kinds come from.'
title: 'Sycophancy Is Not One Thing: Causal Separation of Sycophantic Behaviors in LLMs'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2509.21305, v1 posted 2025-09-25 (v4 2026-09-28), four authors, Daniel Vennemeyer, Phan Anh Duong, Tiffany Zhan and Tianyu Jiang; comment EMNLP 2026.
- version: 2
  date: '2026-12-08'
  note: >-
    Read (NOTE-tmpmkavl) from the arXiv PDF v4 (EMNLP 2026): sections 1-9, Limitations and Ethics in full, Appendices B.4 and C.1; the other appendices skimmed. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- representation-learning
date: '2026-12-08'
published: '2025-09-25'
arxiv: '2509.21305'
first_author: 'Vennemeyer'
implementations: []
summary: >-
  Vennemeyer, Duong, Zhan and Jiang (2025; EMNLP 2026). In Qwen3-30B, Qwen3-4B and LLaMA-3.1-8B, all instruction-tuned, sycophantic agreement (echoing a false claim the model knows is false), genuine agreement and sycophantic praise each have a difference-in-means direction; the agreements share a direction early and split by about layer 25, praise is orthogonal throughout, and steering or projecting out each changes its own behaviour with small cross-effects, also on SycophancyEval and SYCON-Bench. Its account is [THEORY-tmp696j0](../theory.d/THEORY-tmp696j0.md).
---
<!-- inactive-ok-file: CLAIM-1446 THEORY-tmp696j0 — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmpda6jh: Sycophancy Is Not One Thing: Causal Separation of Sycophantic Behaviors in LLMs

Vennemeyer et al. (2025), arXiv 2509.21305; EMNLP 2026.

## Key takeaways

- Agreement and praise are causally separable, so reducing one need not reduce the other.
- Sycophantic agreement is represented apart from genuine agreement in middle layers: the authors read it as 'an induced policy, not just an echo bias'.
- No base models and no training stages are compared, so the paper says nothing about drivers.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of separable kinds. Read, it confirms the separability [CLAIM-1446](../claims.d/CLAIM-1446.md)'s table cites, and leaves [QUESTION-550](../questions.d/QUESTION-550.md)'s second part, whether the kinds have different drivers, open.
