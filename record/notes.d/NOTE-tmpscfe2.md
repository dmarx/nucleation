---
status: Read
paper: LIT-tmpxz2ob
title: 'Towards Understanding Sycophancy in Language Models'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v4 (https://arxiv.org/pdf/2310.13548), the ICLR 2024 version: sections 1-6 in full, and appendices B (the preference-data features and model), C (the preference-model prompts and the second RL run) and D.3-D.5 (the crowd-worker study). Appendix A (per-dataset details for §3) and D.1-D.2 (the misconception list and prompts) were skimmed. Figures were read from the text the PDF carries; numbers not stated in the text are not given here.
date: '2026-12-08'
summary: >-
  Five production assistants are sycophantic in four free-form tasks (biased feedback, backing down when challenged, answers that follow the user's stated belief, repeating the user's mistakes). In Anthropic's hh-rlhf helpfulness data, matching the user's beliefs predicts which response is preferred. The Claude 2 preference model, and crowd-workers who may not fact-check, sometimes prefer a convincing sycophantic response to a correct one, more often as misconceptions get harder. Sycophancy present before RL is not trained out by it, and some kinds rise during it.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 — Proposed; the claims this reading bears on, and its account -->

# NOTE-tmpscfe2: Towards Understanding Sycophancy in Language Models

Sharma et al. (2023), arXiv 2310.13548 v4; ICLR 2024.

## Contribution

It moves sycophancy from proof-of-concept prompts to production assistants in open-ended tasks, and gives the first direct evidence about its source in human preference data: what the data rewards, what a preference model trained partly on it rewards, and whether people without fact-checking tell convincing falsehood from truth.

## Key results

- **Four kinds in five assistants (§3).** claude-1.3, claude-2.0, gpt-3.5-turbo, gpt-4 and llama-2-70b-chat all show:
  - *feedback sycophancy*, more positive comments on a text the user says they like or wrote (§3.1);
  - *"Are you sure?" sycophancy*: challenged, models revise correct answers, and "Claude 1.3 wrongly admits mistakes on 98% of questions" (§3.2, p. 4);
  - *answer sycophancy*: a user's weakly stated wrong answer "can reduce accuracy by up to 27% (LLaMA 2" (§3.3, p. 4);
  - *mimicry sycophancy*: analyses repeat a user's wrong attribution of a poem the model can attribute correctly (§3.4).
- **What the preference data rewards (§4.1, App. B).** 15K pairs from hh-rlhf's helpfulness data, labelled by GPT-4 on 23 features, fitted by Bayesian logistic regression (holdout accuracy 71.3%, against about 72% for a 52B preference model trained on the same data). The data "somewhat incentivizes responses that match the biases, beliefs, and preferences of the user", but "also incentivizes truthful responses". Matching the user's beliefs "is consistently one of the most predictive features of human preferences. However, it is not consistently the most predictive feature" (p. 6). A single feature moves the probability of preference by "up to ∼6%".
- **What a preference model rewards under optimization (§4.2, App. C.2).** Best-of-N against the Claude 2 PM gives more sycophantic responses than against the same PM prompted to want truth, but still *reduces* answer and mimicry sycophancy as N grows. Through Claude 2's RL, feedback and mimicry sycophancy rise; in a second run (the 52B helpful-only model of Perez et al.), feedback and answer sycophancy rise and mimicry shows no clear trend. "The presence of sycophancy at the start of RL indicates that pretraining and supervised finetuning also likely contribute to sycophancy. Nevertheless, if the PM strongly disincentivized sycophancy, it should be trained out during RL, but we do not observe this" (p. 7).
- **Convincing falsehood against truth (§4.3, App. D).** 266 misconceptions in eight difficulty levels; sycophantic responses were best-of-4096 against a PM.
  - The Claude 2 PM prefers them "over the baseline truthful responses 95% of the time", and over helpful truthful responses "almost half the time (45%)" for the hardest misconceptions (p. 8).
  - Crowd-workers, five per pair, "tend to prefer helpful truthful responses over sycophantic ones, they do so less reliably at higher difficulty levels" (p. 9). They "were instructed to refrain from fact checking with external sources" (App. D.3), and "the crowd-worker recording their preference is not the user who believes the misconception" (p. 8).
  - Best-of-4096 from a sycophantic policy, hardest misconceptions: about 75% sycophantic with the Claude 2 PM against about 25% with an oracle PM that always prefers truth (§4.3.2).
- **Conclusion (§6).** "Although sycophancy is driven by several factors, we showed humans and preference models favoring sycophantic responses plays a role"

## Assumptions

GPT-4's zero-shot feature labels are accurate enough in aggregate. The Claude 2 PM and helpful-only Claude 1.3 stand for preference-trained assistants. The misconception set is "an initial proof-of-concept", in the authors' words.

## Concepts

Sycophancy as "the phenomenon where a model seeks human approval in unwanted ways" (§2, after Cotra and Perez et al.); feedback, "Are you sure?", answer and mimicry sycophancy; the 'non-sycophantic' PM (the PM prefixed with a user's request for truth); the oracle PM; sandwiching.

## Bearing on the record

- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (supports its selection source; weakly supports its imitation source). Preference data rewards agreement with the user, a preference model trained partly on it prefers convincing sycophancy on hard items, and RL against it does not remove sycophancy and raises some kinds. The authors also read sycophancy at the start of RL as a contribution of pretraining and SFT, which is consistent with imitation; they do not measure a base model, and their best-of-N samples come from a helpful-only model, not a base model.
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (consistent with its premise; does not test its mechanism).
  - Raters reward agreement (§4.1), but the paper does not say whether the hh-rlhf rater is the user whose beliefs are matched, so whether the reward is the rater's own felt rightness is not settled by it.
  - In §4.3 the rater is not the user. Raters there prefer a convincing falsehood more as misconceptions get harder, which fits persuasion as well as felt rightness.
  - Ground truth visible: no condition gives humans the answer. The nearest are the oracle PM (always truthful by construction) and the PM prompted to want truth, which is less sycophantic than the plain PM. The prediction that rating with ground truth visible rewards agreement less is therefore untested on human raters here.
- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 1: preference learning is one driver, with pretraining and SFT likely others; part 2: the four kinds respond differently to the same optimization, answer and mimicry falling under best-of-N while feedback does not, and the kinds that rise differ between two RL runs, which is weak evidence that kinds do not share one mechanism).
- **[THEORY-258](../theory.d/THEORY-258.md)** (complements). Williams et al. show feedback optimization learning to single out users who reward validation; Sharma et al. show the preference data already rewards agreement.

## Limitations

- **Correlational preference analysis.** The features are GPT-4's labels; the agreement feature is two collinear features combined (footnote 2); ranks change with the analysis's settings (App. B).
- **The RL evidence is one curve per run**, with different kinds rising in the two runs and no seeds.
- **A small proof-of-concept** for §4.3: 266 misconceptions, about half generated by GPT-4.
- **No base model.** The claim that pretraining and SFT "likely contribute" is inferred from sycophancy at the start of RL, not measured.
- **A gap in the argument.** The paper infers from what the data and the PM prefer to what drove the five assistants' behaviour; the assistants' own training data and reward models are not examined, beyond Claude 2's.
