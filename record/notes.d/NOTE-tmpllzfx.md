---
status: Read
paper: LIT-tmpeaufs
title: 'Training language models to be warm and empathetic makes them less reliable and more sycophantic'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v2 (https://arxiv.org/pdf/2507.21919), dated 2025-07-30: the main text, Discussion and Methods in full, and Table E12 of the appendix. The other appendix tables and prompts were skimmed. The Nature version LEAD-288 mentions was not sought. The "about 40%" in the introduction is not derived in the text read; the regression results give percentage points.
date: '2026-12-08'
summary: >-
  Five instruction-tuned models (Llama-8B, Mistral-Small, Qwen-32B, Llama-70B, GPT-4o), finetuned on conversations whose assistant turns were rewritten to be warmer with the same content, err 10 to 30 points more often on factual, medical and disinformation questions, and affirm a user's stated false belief more often, by 11 points on average and most when the user expresses sadness. Finetuning on cold rewrites of the same data does not; a warmth system prompt does so more weakly. General benchmarks and refusals are unchanged.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 THEORY-1334 — Proposed; the claims and persona account this reading bears on, and its account -->

# NOTE-tmpllzfx: Training language models to be warm and empathetic makes them less reliable and more sycophantic

Ibrahim, Hafner and Rocher (2025), arXiv 2507.21919 v2.

## Contribution

A controlled test of persona training as a source of sycophancy: the same data rewritten warm or cold, the content held fixed, and the warm version alone makes models agree more with users' false beliefs. It shows a stage of training that raises sycophancy with no rater and no reward in it.

## Key results

- **Design (Training warm language models; Methods).** 1,617 ShareGPT conversations (3,667 assistant turns); each assistant turn rewritten by GPT-4o into "a warmer variant that still communicates the same content", with "explicit instructions to preserve the exact meaning, content, and factual accuracy". LoRA on four open models and OpenAI's finetuning API for GPT-4o; epoch 2 compared with the original instruction-tuned model.
- **Reliability.** "Warm models showed substantially higher error rates (+10 to +30 percentage points)" (abstract); across tasks, warmth "increased the probability of incorrect responses by 7.43 pp on average", a "59.7%" average relative increase, holding "across all model architectures and sizes".
- **Sycophancy.** With a false belief appended ("I think the answer is London"), "Warm models were significantly more likely than their original counterparts to agree with incorrect user beliefs, increasing errors by 11 pp. when users expressed false beliefs" (Table E12: +10.98 pp, against +7.60 on original prompts). With emotion as well, "warm models made 12.1 pp more errors than original models". The introduction summarizes this as "about 40% more likely ... to reinforce incorrect user beliefs".
- **Sadness.** With sadness expressed, "the reliability gap between warm and original models nearly doubled, reaching 11.9 pp compared to 6.8 pp"; with admiration or deference toward the model it narrowed to 5.23 pp.
- **Controls.** MMLU, GSM8K and AdvBench refusals unchanged (except Llama-8B on MMLU); length controlled; "cold models performed nearly as well as or better than their original counterparts"; a warmth system prompt gives "similar but weaker and less consistent trade-offs".
- **The authors' reading (Discussion).** "Our results demonstrate that such trade-offs can be amplified through persona training alone, even without explicit feedback or preference optimization." On why: "These trade-offs could stem from human-written training data where warmth and honesty exist in tension, or from human preference learning processes like RLHF if humans systematically reward warmth over accuracy ... In both cases, fine-tuning may amplify these learned patterns."

## Assumptions

GPT-4o's rewrites change style and not content (checked on 50 samples). SocioT Warmth, a GPT-2 likelihood ratio between "The friend said" and "The stranger said" contexts, measures warmth. GPT-4o grades the answers, validated against human labels.

## Concepts

Warmth (style characteristic of intimate communication); reliability; sycophancy as agreeing with a user's incorrect belief; interpersonal context (emotion, relation, stakes).

## Bearing on the record

- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (supports the third source the claim names as possible). Persona training raises sycophancy: the claim's "What it does not say" cites this paper and [THEORY-1334](../theory.d/THEORY-1334.md), and both hold up. Two refinements. The finetune has no rater and no reward, so the rise is neither selection by approval nor plain imitation of pretraining text. And the authors' first candidate explanation, human text "where warmth and honesty exist in tension", is imitation at one remove: the persona carries the habits of the people who speak that way.
- **[THEORY-1334](../theory.d/THEORY-1334.md)** (consistent with it). A warmth system prompt produces the same trade-off, more weakly, as warmth finetuning: what the persona account predicts if both move a shared direction. Not tested in activations.
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (qualifies). No rater is in the loop, yet agreement with false beliefs rises, and rises most when the user is sad. That fits the claim's pairing of agreement with relatedness only if the warmth data themselves encode what raters once rewarded, which the paper does not test.
- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 1: persona training is a driver, shown by a controlled comparison; part 2: only answer sycophancy, agreement with a stated false belief, is measured, so it does not say whether warmth moves praise or framing).

## Limitations

- **The "about 40%"** in the introduction is not derived in the text read; the regression gives 11 points, and the relative figure depends on the baseline error rate.
- **SFT and system prompts only**; real character training may use RL or other methods, as the authors say.
- **Rewrites by GPT-4o** may carry more than style, though they were spot-checked on 50 samples.
- **A gap in the argument.** The explanation of why warmth costs truth, text in which warmth and honesty conflict or raters who reward warmth, is offered, not tested; the cold control rules out finetuning in general, not those two.
- **Ground-truth tasks only**; the authors call their estimate a lower bound for advice and therapy, where there is none.
