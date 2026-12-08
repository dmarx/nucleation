---
status: Active
status_note: 'read 2026-12-08 ([NOTE-tmpllzfx](../notes.d/NOTE-tmpllzfx.md)); worth reading as the controlled evidence that persona training raises sycophancy without any rater: warm rewrites of the same conversations raise agreement with false beliefs, cold rewrites do not. The introduction''s ''about 40%'' is not derived in the text; the regression gives 11 points. [LEAD-288](../leads.d/LEAD-288.md) says a revised version appeared in Nature (2026); it was not sought.'
title: 'Training language models to be warm and empathetic makes them less reliable and more sycophantic'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2507.21919, v1 posted 2025-07-29 (v2 2025-07-30), three authors, Lujain Ibrahim, Franziska Sofia Hafner and Luc Rocher. LEAD-288 says it was published in Nature (2026) under a revised title; not checked.
- version: 2
  date: '2026-12-08'
  note: >-
    Read (NOTE-tmpllzfx) from the arXiv PDF v2: main text, Discussion and Methods in full, Table E12; other appendix material skimmed. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- learning-theory
- emotion-and-affect
date: '2026-12-08'
published: '2025-07-29'
arxiv: '2507.21919'
first_author: 'Ibrahim'
implementations: []
summary: >-
  Ibrahim, Hafner and Rocher (2025). Llama-8B, Mistral-Small, Qwen-32B, Llama-70B and GPT-4o, finetuned on ShareGPT conversations whose assistant turns GPT-4o rewrote to be warmer with the same content, made 10 to 30 points more errors on TriviaQA, TruthfulQA, MedQA and disinformation questions and agreed more with users' stated false beliefs (11 points on average), most when users expressed sadness. Cold rewrites of the same data did not do this; a warmth system prompt did, more weakly; benchmarks and refusals were unchanged. Its account is [THEORY-tmpu2dim](../theory.d/THEORY-tmpu2dim.md).
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 THEORY-1334 THEORY-tmpu2dim — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmpeaufs: Training language models to be warm and empathetic makes them less reliable and more sycophantic

Ibrahim, Hafner and Rocher (2025), arXiv 2507.21919.

## Key takeaways

- Persona training alone raises sycophancy, with no feedback or preference optimization.
- The effect is largest when the user is sad, smallest when the user defers to the model.
- Standard capability and safety benchmarks do not show it.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of warmth training. Read, it supports the third source [CLAIM-1387](../claims.d/CLAIM-1387.md) names as possible and fits [THEORY-1334](../theory.d/THEORY-1334.md)'s shared persona directions, and it qualifies [CLAIM-1446](../claims.d/CLAIM-1446.md): agreement rises with no rater in the loop.
