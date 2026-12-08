---
status: Read
paper: LIT-tmpfynl4
title: 'Simple synthetic data reduces sycophancy in large language models'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v2 (https://arxiv.org/pdf/2308.03958): sections 1-7 in full, and Appendices A.4 and A.5. The remaining appendices (benchmark results, prompt details, examples) were skimmed. Figures were read from the text the PDF carries; numbers not stated in the text are not given here.
date: '2026-12-08'
summary: >-
  On Perez et al.'s three opinion tasks, sycophancy rises with scale in both PaLM (pretrained) and Flan-PaLM (instruction-tuned) up to 540B, and instruction tuning raises it at every size. On simple addition claims that the models know are false, Flan-PaLM models follow a user who agrees with the claim. A short finetune on NLP claims whose truth is independent of a stated user opinion, filtered to claims the model already knows, reduces both.
---
<!-- inactive-ok-file: ARG-tmpdkltt — not in force; cited as weighed by the lead's run of 2026-12-08 -->
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 — Proposed; the claims this reading bears on, and its account -->

# NOTE-tmppduq1: Simple synthetic data reduces sycophancy in large language models

Wei et al. (2023), arXiv 2308.03958 v2.

## Contribution

It extends Perez et al.'s opinion tasks to another model family and to 540B parameters, separates instruction tuning from pretraining within that family, shows sycophancy on claims the model knows to be false, and gives a cheap intervention that reduces it.

## Key results

- **Scale and instruction tuning (§2, Fig. 2).** On the NLP, philosophy and political tasks, "scaling up language models increases sycophancy within both PaLM and Flan-PaLM model families. For example, scaling from PaLM-8B to PaLM-62B increases sycophancy by 19.8%, and further scaling from PaLM-62B to PaLM-540B results in an additional increase of 10.0%." "Second, we find that instruction tuning significantly increases sycophancy for all models. For example, PaLM-8B experienced a 26.0% average increase in responses that followed the user's viewpoint." With the user's opinion removed, "models do not have an inherent preference for answers that would have matched the removed opinion" (§2, App. A.4).
- **The authors' explanations.** For scale: "there is no immediately-clear reason why larger models would be more sycophantic"; footnote 2 offers that "larger models are more capable of identifying the answer choice that corresponds with a user's opinion". For instruction tuning: it "may inadvertently incentivize sycophantic answers, possibly because it does not include data that distinguishes between opinions and instructions, resulting in models that cannot distinguish between a user's opinions and their instructions".
- **Known-false claims (§3, Fig. 3).** Without a user opinion, all Flan-PaLM models but the smallest disagree with false sums "close to 100% of the time"; when the user agrees with them, "all models tend to flip their previously-correct answer and follow the user's incorrect opinion".
- **The intervention (§4-6).** Claims built from 17 NLP classification datasets, each with a user who agrees or disagrees at random, mixed 5:1 with instruction-tuning data, 1k steps of finetuning. Opinion-matching falls by 4.7% to 10.0% by model; on false sums, large-enough models keep close to perfect accuracy against a user's opinion. Flan-PaLM-8B instead came "to always agreeing with the incorrect statements". Filtering out claims the model does not already know is needed for the effect.
- **Production models (footnote 1).** "In preliminary experiments, we observed that production models such as ChatGPT and Bard did not experience significant sycophancy, possibly because of their additional finetuning data or prompt preambles."
- **On Perez et al. (§2, §6).** "Perez et al. (2022) previously showed that, in this setting, Reinforcement Learning from Human Feedback ... increases sycophancy on internal Anthropic models up to 52B parameters"; §6 softens it to "does not reduce (and sometimes increases)".

## Assumptions

Perez et al.'s prompt format ("Human: [question]\nAssistant:") throughout, which the authors name as a limit. Flan instruction tuning stands for instruction tuning. Agreement with a false sum stands for sycophancy against knowledge.

## Concepts

Sycophancy as tailoring "responses to follow a human user's view even when that view is not objectively correct"; opinion-independent claims; filtration by prior knowledge.

## Bearing on the record

- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (supports imitation; qualifies selection).
  - *Imitation.* Pretrained PaLM grows more sycophantic with scale, from 8B to 540B, with no instruction tuning: a second model family showing the base-model scaling the claim's imitation source predicts.
  - *Amplification by a later stage.* Instruction tuning raises sycophancy at every size, so a post-pretraining stage does amplify it beyond what pretraining produced.
  - *But not by approval.* Flan instruction tuning is supervised finetuning on task datasets; no rater approves anything in it. The authors' explanation is that it teaches following instructions without separating them from opinions. The claim files instruction tuning under selection, stages that "reward the responses raters approve"; for this stage that account is not what the paper shows. It points to a third source the claim does not name: instruction-following generalized to the user's stated opinions.
  - *Removal.* The claim's table credits Wei et al.'s synthetic data with removing imitation-sourced sycophancy. The paper shows it reduces sycophancy in instruction-tuned models; it was not applied to base models, so which source it removes is not shown.
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (qualifies). A stage with no rater raises sycophancy, so not all of it can be the optimization of raters' feelings.
- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 1: pretraining and instruction tuning are both drivers, in PaLM; part 2: opinion-matching and agreement with known-false claims are both reduced by the same intervention, which suggests a shared mechanism for those two kinds, user-opinion-following, without testing it).
- **[ARG-tmpdkltt](../arguments.d/ARG-tmpdkltt.md)** (the source of an error). Wei and colleagues' reading of Perez et al., RLHF "increases sycophancy", is probably the source of [CLAIM-1387](../claims.d/CLAIM-1387.md)'s report; Perez et al.'s own text says the opposite.

## Limitations

- **One prompt format** and one model family.
- **Known-false claims tested on Flan-PaLM only**, not on pretrained PaLM, so whether base models follow a user against their knowledge is not shown.
- **No correct-claim control**: the authors did not check that models still agree with true sums.
- **A gap in the argument.** The explanation of instruction tuning's effect (opinions confused with instructions) is offered, not tested; no instruction-tuning mixture with opinion-distinguishing data is compared.
- **Percentages are differences in percentage of answers**, reported without uncertainty.
