---
status: Read
paper: 'LIT-tmph3scc'
title: 'Colas, Karch, Moulin-Frier and Oudeyer — autotelic agents stay near the goals their experience affords unless they internalize language and culture'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/2206.01134,
    arXiv v2 of 16 November 2022, the authors' manuscript, fetched
    2026-12-04 with no obstacle: abstract, introduction, §§1–4, conclusion
    and Figs. 1–2 (pp. 1–11); references scanned only for those the body
    leans on (7, 16, 49, 73, 107, 113). The publisher's page
    (https://www.nature.com/articles/s42256-022-00591-4) stopped at a
    paywall; its abstract matches v2 apart from spelling. The filer
    rechecked the quotations below against the extracted text.
date: '2026-12-04'
summary: >-
  A Perspective: autotelic RL is multi-goal RL plus representing and
  selecting one's own goals under intrinsic motivation; such agents' goals
  stay concrete and within previously experienced effects; Vygotskian
  agents would internalize social and linguistic interaction as cognitive
  tools, through extractive models (language conditions policy, reward or
  world model) and productive ones (the agent generates captions, plans,
  explanations and goals), and so imagine out-of-distribution goals. No
  new experiments.
---
<!-- inactive-ok-file: CLAIM-1423 CLAIM-754 CLAIM-756 CLAIM-1352 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmprv7ac: Colas, Karch, Moulin-Frier and Oudeyer — autotelic agents stay near the goals their experience affords unless they internalize language and culture

## Contribution

A framework running from multi-goal RL through autotelic RL to Vygotskian
autotelic RL. A taxonomy of the uses of language, extractive and productive.
A research agenda.

## Key results

- **Definition (p. 2).** Autotelic RL joins "the ability to consider
  multiple goals in parallel (multi-goal RL) and the ability to represent and
  select one's own goals."
- **The limit diagnosed (p. 3).** Generated goals "often belong to the
  distribution of previously experienced effects".
- **Internalization (p. 5).** Children "progressively turn these
  interpersonal processes into intrapersonal psychological tools".
- **Autonomy (§3, p. 7).** Agents with only extractive models "require
  external linguistic inputs at test time and, thus, cannot be considered
  autonomous"; autonomy comes from internalized productive models.
- **Out-of-distribution goals (§3, p. 8).** The authors' prior system
  invents goals by recombining descriptions of past goals.
- **Questions (p. 6).** A question appears as a goal ("is the ghargh
  edible?"), and as a query to a language model when the agent cannot solve
  a problem itself (p. 9).
- **Culture cuts both ways (p. 9).** Cultural information biases the search
  space and "may also limit exploration".

## Assumptions

A skill is a goal with a policy that reaches it. Human development is a
template for AI. Language carries the right abstractions. Large language
models can stand in for culture.

## Concepts

Autotelic agent; knowledge-based and competence-based intrinsic motivation;
Piagetian and Vygotskian development; cognitive tool; internalization;
extractive and productive models; goal imagination.

## Bearing on the record

- **[QUESTION-558](../questions.d/QUESTION-558.md) (background; mild contrast).** It gives a mechanism by which
  a goal repertoire moves beyond what its own past predicts: recombining
  borrowed linguistic structure. That movement is scaffolded socially, not
  inferred by the agent.
- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (illustration only).** Acquiring language changes the
  distribution of goals reached, opening goals unreachable before. That is
  the claim's case of a capability that opens new questions. Nothing is
  measured.
- **[CLAIM-1580](../claims.d/CLAIM-1580.md) (background).** The nearest analogue is an external
  predictor: cultural models used to bias goal selection "towards more
  feasible, interesting, or valuable options" (p. 10).
- **[LIT-3295](../literature.d/LIT-3295.md), [THEORY-2318](../theory.d/THEORY-2318.md) (contrast).** Both use auxiliary targets to shape a
  representation. Here the targets are internalized from culture; in
  Veeriah et al. they are meta-learned through a main-task loss.
- **[CLAIM-1423](../claims.d/CLAIM-1423.md) (open flank).** The paper does not say what criterion selects
  among imagined goals beyond intrinsic motivation and cultural bias, nor
  whether that criterion develops.
- **Neighbours found on recheck.** [CLAIM-356](../claims.d/CLAIM-356.md) (exogenous objectives becoming
  one's own), [CLAIM-754](../claims.d/CLAIM-754.md), [CLAIM-756](../claims.d/CLAIM-756.md), [QUESTION-495](../questions.d/QUESTION-495.md), [CLAIM-1352](../claims.d/CLAIM-1352.md).

## Limitations

- No new evidence. The examples are re-readings of prior work, mostly the
  authors' own.
- That agents should use language because humans need it is asserted.
- When imitation counts as a cognitive tool is not said.
- Questions and goals are conflated.
- The cultural-bias trade-off has no criterion.
