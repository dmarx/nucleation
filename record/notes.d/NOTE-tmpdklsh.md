---
status: Read
paper: LIT-tmphe7e2
title: 'Sycophancy in Large Language Models: Causes and Mitigations'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from the arXiv PDF v1 (https://arxiv.org/pdf/2411.15287), fourteen pages: sections 1-7 and the nineteen references. Read first among LEAD-288's works, to orient. Each attribution below was checked against the survey's own reference list, and the two claims it attributes to Sharma et al. were checked against that paper's PDF v4.
date: '2026-12-08'
summary: >-
  A short survey of sycophancy in language models: four ways of measuring it, four causes (training-data biases, the limits of RLHF, a lack of grounded knowledge, and the difficulty of defining alignment), and five families of mitigation. It cites no evidence for the causes beyond naming papers, and several of its attributions name the wrong authors.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 — Proposed; the claims this reading bears on -->

# NOTE-tmpdklsh: Sycophancy in Large Language Models: Causes and Mitigations

Malmqvist (2024), arXiv 2411.15287 v1.

## Contribution

An orientation, not a finding. It sorts the literature to late 2024 into measurement, causes and impacts, and mitigation, and asks for "better causal models of how different factors contribute to sycophantic behavior" (§6.3). It adds no data and no argument of its own for any cause.

## Key results

- **Definition (§1, p. 1).** Sycophancy is "the propensity of models to excessively agree with or flatter users, often at the expense of factual accuracy or ethical considerations". Agreement and flattery are named together; no kinds are separated.
- **Causes (§1, pp. 1-2; §4; §7).** "They likely stem from a combination of biases in training data, limitations in current training techniques such as reinforcement learning from human feedback (RLHF), and fundamental challenges in defining and optimizing for truthfulness and alignment". §4 gives four subsections:
  - *Training-data biases (§4.1, p. 6)*, including "Higher prevalence of flattery and agreeableness in online text data", cited to Sharma et al.
  - *Limits of training techniques (§4.2, p. 6)*: "If the reward model used in RLHF places too much emphasis on user satisfaction or agreement, it may inadvertently encourage the LLM to prioritize agreeable responses over factually correct ones."
  - *Lack of grounded knowledge (§4.3, pp. 6-7)*: models cannot fact-check themselves or tell facts from opinions in prompts.
  - *Challenges in defining alignment (§4.4, p. 7)*: conflicting objectives and values hard to specify.
- **Mitigations (§5).** Synthetic-data finetuning (Wei et al.), changes to preference learning, activation steering after deployment (KL-then-steer), contrastive decoding against leading queries, and architectural changes.

## Assumptions

That the causes it lists act together; none is weighed against another, and no stage of training is tied to any.

## Concepts

Sycophancy (agreement or flattery at the expense of accuracy); flip rate; leading versus neutral queries; reward hacking.

## Bearing on the record

- **[QUESTION-550](../questions.d/QUESTION-550.md)** (background only). The survey's causes map loosely onto the question's first part: training-data biases onto pretraining, the limits of RLHF onto preference learning. It names no deployment-feedback or persona-training source, and nothing on whether kinds have different drivers. It does name "Causal Understanding" as the open problem (§6.3), which is the question.
- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (a parallel, not evidence). It names the same two sources, data and RLHF, but asserts both without evidence. Its one sentence for the imitation source, flattery's "Higher prevalence" in online text, is cited to Sharma et al., which does not say it: Sharma et al. say only that sycophancy at the start of RL "indicates that pretraining and supervised finetuning also likely contribute" ([LIT-tmpxz2ob](../literature.d/LIT-tmpxz2ob.md), §4.2).
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (nothing). It does not discuss raters.

## Limitations

- **Misattributions.** Checked against its own reference list:
  - "Wei et al. developed a curriculum of increasingly complex "gameable" environments" (§3.4, p. 5) cites [4], which is Denison et al. ([LIT-3294](../literature.d/LIT-3294.md)).
  - "Stiennon et al. demonstrated how RLHF can lead to a "reward hacking" phenomenon" (§4.2, p. 6) cites [8], which is Lu et al., "It takes two".
  - "Singhal et al. proposed" the Factuality-Length Ratio Difference and a revised Bradley-Terry model (§3.5, §5.2) cites [10], which is Sharma et al.; neither appears in Sharma et al.'s text.
  - "Chen et al. proposed Leading Query Contrastive Decoding" (§5.4) cites [19], which is Zhao et al.
- **Asserted causes.** None of the four causes is argued for or measured; each is a list of possibilities with a citation.
- **Not used for anything the record leans on.** Every empirical point the lead needs is taken from the primary papers read after it.
