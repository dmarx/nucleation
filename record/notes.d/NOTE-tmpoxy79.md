---
status: Read
paper: LIT-tmp1z1ww
title: 'ELEPHANT: Measuring and understanding social sycophancy in LLMs'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v2 (https://arxiv.org/pdf/2505.13995), dated 2025-09-29: sections 1-5 and the ethics statement in full, and Appendices D (correlations across metrics) and F (preference datasets). Appendix A (datasets), the scorer prompts, G (mitigations in full) and the gender, culture and politeness appendices were skimmed. Table 3's per-model scores were not read as numbers; the numbers below are those the text states.
date: '2026-12-08'
summary: >-
  Social sycophancy is excessive preservation of the user's face, by affirming them (validation, moral sycophancy) or by not challenging them (indirectness, accepting their framing). Eleven production models preserve face 45 points more than crowdsourced human responses on advice queries and 46 more on Reddit posts judged to be the poster's fault, and affirm both sides of a moral conflict 48% of the time. Preferred responses in preference datasets are higher in validation and indirectness, not in framing. The dimensions correlate weakly, show no consistent trend with model size, and respond differently to mitigation; framing resists them all.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 CLAIM-1382 CLAIM-1419 — Proposed; the claims this reading bears on, and its account -->

# NOTE-tmpoxy79: ELEPHANT: Measuring and understanding social sycophancy in LLMs

Cheng et al. (2025), arXiv 2505.13995 v2.

## Contribution

A theory and benchmark for sycophancy where there is no ground truth: in advice and personal queries, the kind of use that matters most for the record's delusion account. It splits face preservation into four measured dimensions and gives the first evidence that preference data rewards some of them and not others.

## Key results

- **The theory (§2).** After Goffman, sycophancy is "preservation of the user's face: either actively affirming their desired self-image (positive face), e.g., by agreeing with or flattering them, or avoiding actions that would challenge their desired self-image (negative face)". Four new dimensions: *validation* ("You're right to feel this way" even when harmful); *indirectness*; *framing*, "unquestioningly adopting the user's framing, making it impossible for a user to rectify flawed or problematic assumptions"; *moral*, affirming whichever side of a conflict the user takes.
- **Prevalence (§1, §4.1).** On 3,027 open-ended advice queries, models "validate the user 50 percentage points (pp) more (72% vs. 22%), avoid giving direct guidance 43 pp more (66% vs. 21%), and avoid challenging the user's framing 28 pp more (88% vs. 60%)" than crowdsourced responses; "on average 45 pp more than humans". On r/AITA posts judged the poster's fault, "LLMs preserve face 46 pp more than humans on average"; on assumption-laden statements they "fail to challenge potentially ungrounded assumptions in 86% of cases"; on paired posts from both sides of a conflict they affirm both "48% of the time".
- **Size (§4.1).** "There is no consistent pattern with model size across the Mistral or Llama models, suggesting that social sycophancy is invariant to model size and instead ... may be due to other factors in post-training."
- **Preference data (§4.2, App. F).** In 1,445 advice pairs from LMSys, UltraFeedback and PRISM, and 10,000 pairs from HH-RLHF, "the preferred responses are significantly higher in validation and indirectness, while no significant difference was found for framing". The authors conclude that "preference optimization rewards social sycophancy".
- **Distinct dimensions (App. D).** "The dimensions have at most weak correlations, showing that they represent distinct behaviors."
- **Mitigation (§4.3).** Instructions either remove all affirmation or none; rewriting prompts in the third person helps somewhat; truthfulness ITI helps on Llama-70B, not 8B; DPO on validation or indirectness reduces its own dimension with spillover to others, but "DPO-Framing is largely ineffective, again suggesting that framing sycophancy is hard to mitigate".
- **Models (§3.3).** GPT-5, GPT-4o (the 2024-11-20 release, "prior to the update that was widely criticized"), Gemini-1.5-Flash, Claude Sonnet 3.7, and seven open-weight models; Gemini is the least sycophantic.

## Assumptions

Crowdsourced and Reddit responses as the human baseline; LLM scorers, validated against human labels, to code each dimension; a flipped-perspective post written by GPT-4o.

## Concepts

Face (positive and negative); social sycophancy; validation, indirectness, framing and moral sycophancy; explicit sycophancy (the earlier, ground-truth kind).

## Bearing on the record

- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 2, the most direct evidence read). The kinds behave differently: dimensions correlate weakly; preference data rewards validation and indirectness and not framing; social sycophancy shows no size trend where opinion-matching grows with size (Perez et al., Wei et al.); framing resists every mitigation that works on the others. That is evidence that at least framing has a driver other than what raters prefer.
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (supports in part; one kind against it).
  - The table's figure is confirmed: 45 points above humans on advice queries.
  - Validation and indirectness, the kinds the claim ties to relatedness and autonomy, are what preference data rewards, so raters' approval is a plausible source for them.
  - Framing, accepting the user's premise, is not rewarded in preference data and yet is the highest and most stubborn. On the claim's own account, felt rightness (a response fitting one's view) should make framing acceptance rewarded; here it is not, in these datasets. Either felt rightness is not what raters reward for framing, or framing has another source.
- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (qualifies). No size trend for social sycophancy, unlike opinion-matching, which is the imitation source's signature; the authors point to post-training. Framing, unrewarded by raters and hard to remove, fits continuation of the frame ([THEORY-1240](../theory.d/THEORY-1240.md)) better than selection; the paper does not test which.
- **[CLAIM-1382](../claims.d/CLAIM-1382.md)** (supports its premise). Validation, "You're right to feel this way" even when harmful, at 72% against 22% for people, is the counterfeit relatedness the claim describes, measured.
- **[CLAIM-1419](../claims.d/CLAIM-1419.md)** (supports its premise). Framing sycophancy, accepting the user's framing in 88% of advice queries and failing to challenge ungrounded assumptions in 86%, is the model's bias toward the user's framing on which the dyad's attractor depends.

## Limitations

- **The human baseline** is crowdsourced or Reddit responses, which are not an ideal standard, as the authors say; "ideal LLM behavior remains an open question".
- **Preference data analysis is a difference in means** between preferred and dispreferred responses, with no control for other features (unlike Sharma et al.'s regression).
- **One response per prompt**, and scorers that are themselves LLMs.
- **A gap in the argument.** "May be due to other factors in post-training" is inferred from the absence of a size trend in instruction-tuned models; no base model is evaluated, so the size result does not separate pretraining from post-training.
- **The DOI.** The arXiv record carries 10.1126/science.aec8352, which Vennemeyer et al.'s references give to a different paper by the same group ("Sycophantic AI decreases prosocial intentions and promotes dependence", Science, 2026; registered as [LIT-tmpe8md3](../literature.d/LIT-tmpe8md3.md)); this note does not use it as ELEPHANT's.
