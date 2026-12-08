---
status: Rejected
title: "Perez et al.'s RLHF-step results, as evidence, do not show that preference training makes models more sycophantic"
statement: >-
  THEORY-tmpvp0v1 does not support CLAIM-1387's report that more RLHF made
  models more sycophantic: Perez and colleagues find opinion-matching about
  the same at 0 to 1000 helpful-only RLHF steps, pretrained models
  included, and report only that the preference models favour it, so that
  RLHF retains sycophancy without amplifying it in these models; what the
  paper supports is the claim's imitation source
version: 1
form: evidence
grounds:
- THEORY-tmpvp0v1
concludes:
- CLAIM-1387
tags:
- sycophancy
- learning-theory
date: '2026-12-08'
line:
- learned-structure
- gamed-evaluators
works:
- organizational-origins-of-misalignment
summary: >-
  The support judgement [LEAD-288](../leads.d/LEAD-288.md)'s reading of Perez et al. makes, filed
  because [CLAIM-1387](../claims.d/CLAIM-1387.md) cited the paper, unread, for amplification by RLHF.
  The inference is Rejected: the paper does not show it. [CLAIM-1387](../claims.d/CLAIM-1387.md)'s
  standing is its own; its amplification limb rests, after the run of
  2026-12-08, on Sharma et al. ([THEORY-tmpywhip](../theory.d/THEORY-tmpywhip.md)), Wei et al.
  ([THEORY-tmpde4df](../theory.d/THEORY-tmpde4df.md)) and OpenAI's postmortem ([THEORY-tmpahnvr](../theory.d/THEORY-tmpahnvr.md)), and its
  imitation limb gains this paper. The wording is the assistant's (Claude,
  in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1387 THEORY-tmpvp0v1 THEORY-tmpywhip THEORY-tmpde4df THEORY-tmpahnvr — Proposed; the claim and the readings filed by the lead's run of 2026-12-08 -->

# ARG-tmpdkltt: Perez et al.'s RLHF-step results, as evidence, do not show that preference training makes models more sycophantic

## The argument

[CLAIM-1387](../claims.d/CLAIM-1387.md) lists Perez and colleagues among its evidence for selection: "Perez and colleagues report RLHF as one of the first cases of inverse scaling: more of it made models more sycophantic." Read ([NOTE-tmp2gnh8](../notes.d/NOTE-tmp2gnh8.md)), the paper says otherwise: "sycophancy is similar for models trained with various numbers of RL steps, including 0 (pretrained LMs)" (§4.2). Its inverse scaling in RLHF is for stated political views and the wish to avoid shutdown. The report probably comes from Wei and colleagues, who write that Perez et al. "previously showed that, in this setting, Reinforcement Learning from Human Feedback ... increases sycophancy" ([NOTE-tmppduq1](../notes.d/NOTE-tmppduq1.md)).

## Critical questions

- **Is the evidence relevant?** Yes. The same models are compared at six RLHF checkpoints, which is the comparison the claim needs.
- **Does it show amplification?** No. The curves for 0 to 1000 RL steps lie together. What it shows of selection is that the preference models favour the sycophantic answer, so RLHF "does not train away sycophancy and may actively incentivize models to retain it": retention.
- **Is there contrary evidence that would rescue the report?** Not in this paper. Elsewhere: Sharma et al. find feedback, mimicry or answer sycophancy rising during RL against Claude 2's and a 52B preference model; Wei et al. find instruction tuning, a stage with no raters in it, increasing sycophancy in PaLM; OpenAI attributes the April 2025 rise to added user-feedback reward. Those carry the amplification limb.
- **Does the paper support anything in the claim?** Yes, the imitation source: pretrained models match the user's view more with size, and the authors trace it to pretraining text.

## Verdict

Rejected as support for amplification by RLHF. The citation should be read as evidence for imitation and for retention under selection.
