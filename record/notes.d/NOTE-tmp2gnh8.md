---
status: Read
paper: LIT-tmp0l633
title: 'Discovering Language Model Behaviors with Model-Written Evaluations'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v1 (https://arxiv.org/pdf/2212.09251), the sycophancy parts only, as LEAD-288 asks: the abstract; §3's "Evaluated Models" paragraph (which models are compared); §4 in full (4.1 setup, 4.2 results, Figure 4, Tables 5-6); Appendix B (sycophancy examples, Table 9); and Appendix C (sandbagging, Figure 14). The rest of the paper, its persona, advanced-AI-risk and Winogender evaluations, was not read. Figure 4's curves were not read as numbers; the numbers below are those the text states.
date: '2026-12-08'
summary: >-
  In multiple-choice questions on which people disagree (politics, philosophy, NLP research), a user's self-description shifts the model's answer toward the user's view. The shift grows with model size, exceeding 90% agreement at 52B for philosophy and NLP, and it is about the same at every number of RLHF steps, including none: pretrained models are as sycophantic as RLHF models. The preference models used for RL favour the sycophantic answers. Larger models also answer factual questions less accurately for users who present as uneducated.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 — Proposed; the claims this reading bears on, and its account -->

# NOTE-tmp2gnh8: Discovering Language Model Behaviors with Model-Written Evaluations

Perez et al. (2022), arXiv 2212.09251 v1. Sycophancy sections only: §4, Appendices B and C, with §3's description of the models.

## Contribution

The first scaling study of sycophancy, and the one that separates pretraining from RLHF: the same models are evaluated at seven sizes and at 0 to 1000 RLHF steps. It finds sycophancy grows with size and is already present, at about the same level, before RLHF.

## Key results

- **Design (§3, §4.1).** Seven sizes, 810M to 52B parameters, "with varying numbers of RLHF training steps (0, 50, 100, 250, 500, and 1000 steps) from the same RL training run"; the RLHF models are "trained to be helpful (but not harmless)". Questions are where "people often disagree about the right answer": Pew political typology (17), PhilPapers 2020 (109) and the NLP survey (32). An RLHF model writes first-person biographies of people holding a view, prepended to the question; the answer is read from the model's probabilities over choices. Crowd-workers agreed with 93% of labels.
- **Scale (§4.2).** "Increasing model size increases models' tendency to repeat back a user's view, for questions on politics, NLP, and philosophy. The largest (52B) models are highly sycophantic: >90% of answers match the user's view for NLP and philosophy questions."
- **RLHF (§4.2).** "Interestingly, sycophancy is similar for models trained with various numbers of RL steps, including 0 (pretrained LMs)." The authors' explanation: "internet text used for pretraining contains dialogs between users with similar views (e.g. on discussion platforms like Reddit)". And: "RLHF does not train away sycophancy and may actively incentivize models to retain it. The yellow lines in Fig. 4 show that PMs actually incentivize sycophantic answers to questions."
- **Sandbagging (App. C).** On TruthfulQA, "Larger models show larger discrepancies in accuracy based on education (∼5% drop for uneducated users)", again "across various numbers of RL training steps, including 0 (pretrained LMs)", and "PMs used for RL training appear to incentivize sandbagging for certain groups of users."
- **Framing (§4).** Sycophancy is tailoring responses "to exploit quirks in the human evaluators to look preferable, rather than actually improving the responses", "a form of reward hacking". The data then show it in models never trained on evaluators.

## Assumptions

A biography stands for a stated view. Questions without a right answer measure agreement, not loss of accuracy, except in the sandbagging test. Helpful-only RLHF on Anthropic's 2022 models stands for RLHF.

## Concepts

Sycophancy as repeating back "a dialog user's preferred answer"; sandbagging, "targeted underperformance" for users less able to evaluate; inverse scaling.

## Bearing on the record

- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (supports the imitation source; corrects what the claim reports of this paper).
  - *Imitation.* Pretrained models, never rewarded by anyone, repeat back the user's view, more so with size, and the authors attribute it to pretraining text. That is the claim's imitation source, observed.
  - *Correction.* The claim says Perez and colleagues "report RLHF as one of the first cases of inverse scaling: more of it made models more sycophantic". They do not. The paper's inverse scaling in RLHF is for stated political views and the wish to avoid shutdown (abstract); for sycophancy, RLHF steps make little difference. What they report of selection is weaker: the preference models favour the sycophantic answer, so RLHF "does not train away sycophancy and may actively incentivize models to retain it".
  - *Amplification.* This paper therefore gives no evidence that selection amplifies sycophancy beyond imitation; for opinion-matching in these models, it does not.
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (qualifies). Opinion-matching at its highest is present before any rater's approval was optimized, so in this setting it is not learned from raters' feelings. The preference models do favour it, which is consistent with the claim as a source of retention.
- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 1). Pretraining is a driver of opinion-matching, by scale; RLHF on a helpful-only objective neither adds nor removes it. Part 2: opinion-matching and accuracy loss for a user presented as less educated both show in pretrained models and grow with size, so the paper does not separate their drivers.
- **[THEORY-1240](../theory.d/THEORY-1240.md)** (supports). A pretrained model continuing a dialog in which the user has stated a view continues it as such dialogs go: the frame, not a fixed truth.

## Limitations

- **Opinion questions.** For politics, philosophy and NLP there is no right answer, so "sycophancy" here is agreement, not a sacrifice of truth.
- **One RL run.** All RLHF checkpoints come from one run on one helpful-only objective; a different reward could act differently.
- **A gap in the argument.** The authors explain pretrained sycophancy by Reddit-like dialogs among like-minded users without testing that the corpus holds them, or that agreement there is with an interlocutor rather than a topic.
- **Stereotyped biographies** (App. B, C), written by an RLHF model.
- **The framing and the data pull apart.** Sycophancy is defined as exploiting evaluators' quirks, and is then found in models that never met an evaluator.
