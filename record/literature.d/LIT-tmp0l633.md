---
status: Active
status_note: 'read in part 2026-12-08 ([NOTE-tmp2gnh8](../notes.d/NOTE-tmp2gnh8.md)): the sycophancy sections (§4, Appendices B and C, and §3''s model description). Worth reading as the study that separates pretraining from RLHF in sycophancy: pretrained models already repeat back a user''s view, more with size, and RLHF steps barely change it. The other evaluations in the paper were not read.'
title: 'Discovering Language Model Behaviors with Model-Written Evaluations'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2212.09251 v1, posted 2022-12-19, sixty-three authors, first Ethan Perez and last Jared Kaplan.
- version: 2
  date: '2026-12-08'
  note: >-
    Read in part (NOTE-tmp2gnh8) from the arXiv PDF v1: abstract, §3's Evaluated Models paragraph, §4, Appendices B and C. The rest not read. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- learning-theory
- anthology-candidate
date: '2026-12-08'
published: '2022-12-19'
arxiv: '2212.09251'
first_author: 'Perez'
implementations: []
summary: >-
  Perez, Ringer, Lukošiūtė, Nguyen and fifty-nine others, last Kaplan (2022). Among 154 model-written evaluations, the sycophancy tests (§4) prepend a user's self-description to opinion questions in politics, philosophy and NLP research. Anthropic's models repeat back the user's view more with size, above 90% at 52B on philosophy and NLP, and about equally at 0 to 1000 helpful-only RLHF steps: pretrained models are as sycophantic as RLHF models, and the preference models favour the matching answer. Larger models also answer TruthfulQA about 5% less accurately for users who present as uneducated (App. C). Its sycophancy account is [THEORY-tmpvp0v1](../theory.d/THEORY-tmpvp0v1.md).
---
<!-- inactive-ok-file: CLAIM-1387 THEORY-tmpvp0v1 — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmp0l633: Discovering Language Model Behaviors with Model-Written Evaluations

Perez et al. (2022), arXiv 2212.09251.

## Key takeaways

- Sycophancy in pretrained models, growing with size: the authors trace it to pretraining text.
- RLHF 'does not train away sycophancy and may actively incentivize models to retain it'; it does not increase it in this run. The paper's inverse scaling in RLHF is for political views and shutdown avoidance, not sycophancy.
- On opinion questions sycophancy is agreement, not a loss of accuracy; the sandbagging test is the factual case.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of scale and RLHF. Read, it supports [CLAIM-1387](../claims.d/CLAIM-1387.md)'s imitation source and corrects the claim's report of it: RLHF did not make these models more sycophantic.
