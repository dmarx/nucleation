---
status: Active
status_note: 'read 2026-12-08 ([NOTE-tmpoxy79](../notes.d/NOTE-tmpoxy79.md)); worth reading as the measure of sycophancy where there is no ground truth, in advice and personal queries, and as the first evidence that preference data rewards some kinds (validation, indirectness) and not another (framing). Read its human baselines as pragmatic, as the authors do. The DOI on its arXiv record names a different paper by the same group.'
title: 'ELEPHANT: Measuring and understanding social sycophancy in LLMs'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read. The record and the heads of every remote branch were searched by arXiv id, title and first author on 2026-12-08 and hold no entry; LEAD-288 names it. The arXiv API gives 2505.13995, v1 posted 2025-05-20 (v2 2025-09-29), six authors, first Myra Cheng and last Dan Jurafsky, with the DOI 10.1126/science.aec8352 on the arXiv record (see version 2).
- version: 2
  date: '2026-12-08'
  note: >-
    Read (NOTE-tmpoxy79) from the arXiv PDF v2: sections 1-5 in full, Appendices D and F; other appendices skimmed. Vennemeyer et al.'s references give it as ICLR 2026. The arXiv record's DOI, 10.1126/science.aec8352, is given there to Cheng et al., 'Sycophantic AI decreases prosocial intentions and promotes dependence' (Science, 2026), so it is not recorded here. Status set from the reading: Active. The summary is rewritten from the reading.
tags:
- sycophancy
- social-science
date: '2026-12-08'
published: '2025-05-20'
arxiv: '2505.13995'
first_author: 'Cheng'
implementations: []
summary: >-
  Cheng, Yu, Lee, Khadpe, Ibrahim and Jurafsky (2025; ICLR 2026). Social sycophancy is excessive preservation of the user's face: validation, indirectness, accepting the user's framing, and affirming whichever side of a moral conflict the user takes. Eleven production models do it 45 points more than crowdsourced responses on advice queries and 46 more on r/AITA posts judged the poster's fault, and affirm both sides of a conflict 48% of the time. Preference datasets reward validation and indirectness, not framing; the dimensions correlate weakly, show no size trend, and framing resists every mitigation. Its account is [THEORY-tmpbh2p9](../theory.d/THEORY-tmpbh2p9.md).
---
<!-- inactive-ok-file: CLAIM-1382 CLAIM-1419 CLAIM-1446 THEORY-tmpbh2p9 — not in force; cited as weighed by the lead's run of 2026-12-08 -->

# LIT-tmp1z1ww: ELEPHANT: Measuring and understanding social sycophancy in LLMs

Cheng et al. (2025), arXiv 2505.13995.

## Key takeaways

- Sycophancy without ground truth, in advice, is far above the human baseline in almost every production model; Gemini is the exception.
- Preference data rewards validation and indirectness, not acceptance of the user's framing.
- Framing sycophancy, the highest and most stubborn kind, is not what raters reward.

## Standing in the record

Registered for [LEAD-288](../leads.d/LEAD-288.md)'s question of separable kinds. Read, it is the most direct evidence on [QUESTION-550](../questions.d/QUESTION-550.md)'s second part: the kinds are distinct and differently rewarded. It supports [CLAIM-1446](../claims.d/CLAIM-1446.md) for validation and indirectness and tells against it for framing, and gives measured premises for [CLAIM-1382](../claims.d/CLAIM-1382.md) and [CLAIM-1419](../claims.d/CLAIM-1419.md).
