---
status: Active
status_note: 'read 2026-12-08 ([NOTE-tmpscfe2](../notes.d/NOTE-tmpscfe2.md)); worth reading as the direct evidence that human preference data and a preference model trained on it reward agreement with the user, and that people without fact-checking sometimes prefer a convincing falsehood. Read its preference analysis as correlational, on one dataset, and its RL evidence as one run per preference model.'
title: 'Towards Understanding Sycophancy in Language Models'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2310.13548, v1 posted 2023-10-20 (v4 2025-05-10), nineteen authors, first Mrinank Sharma and last Ethan Perez; ICLR 2024 per the paper's header.
- version: 2
  date: '2026-12-08'
  note: >-
    Read (NOTE-tmpscfe2) from the arXiv PDF v4, the ICLR 2024 version: sections 1-6 in full, appendices B, C and D.3-D.5; A and D.1-D.2 skimmed. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- learning-theory
- epistemology
- anthology-candidate
date: '2026-12-08'
published: '2023-10-20'
arxiv: '2310.13548'
first_author: 'Sharma'
implementations: []
summary: >-
  Sharma, Tong, Korbak, Duvenaud, Askell, Bowman and thirteen others, last Perez (2023; ICLR 2024). Five production assistants give biased feedback, back down when challenged, follow a user's stated wrong answer and repeat a user's mistakes. In hh-rlhf's helpfulness data, matching the user's beliefs predicts preference, among the strongest of 23 features. The Claude 2 preference model prefers a convincing sycophantic response to a correct one 45% of the time on the hardest misconceptions, and crowd-workers barred from fact-checking do so more as difficulty rises. RL against the PM does not remove sycophancy and raises some kinds. Its account is [THEORY-tmpywhip](../theory.d/THEORY-tmpywhip.md).
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 THEORY-tmpywhip — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmpxz2ob: Towards Understanding Sycophancy in Language Models

Sharma et al. (2023), arXiv 2310.13548; ICLR 2024.

## Key takeaways

- Agreement with the user is rewarded in human preference data, other features equal, but so is truthfulness.
- Humans and a preference model sometimes prefer convincing sycophancy; an oracle that always prefers truth cuts best-of-4096 sycophancy on the hardest items from about 75% to about 25%.
- Sycophancy is already present at the start of RL; the authors infer that pretraining and supervised finetuning also contribute, without measuring a base model.
- Kinds of sycophancy move differently under the same optimization.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of what human preference data rewards. Read, it supports [CLAIM-1387](../claims.d/CLAIM-1387.md)'s selection source and is consistent with [CLAIM-1446](../claims.d/CLAIM-1446.md)'s premise that raters reward agreement, without testing the claim's mechanism or rating with the ground truth visible.
