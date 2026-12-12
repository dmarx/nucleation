---
status: Skimmed
paper: LIT-4111
title: 'Bhattacharjee and Mahajan — a learner with room for a few facts, facing an arbitrary stream of facts and questions, can nearly match the best of several memory-bounded experts at choosing what to keep'
version: 1
history:
- version: 1
  date: '2026-12-11'
  note: >-
    Read in part by the lead worker of the lead to read Hopkins, Kane,
    Lovett and Moshkovitz on bounded-memory active learning, in arXiv
    2201.03806v1 (2022-01-11), https://arxiv.org/pdf/2201.03806, with the
    ALT 2022 proceedings PDF, PMLR 167,
    https://proceedings.mlr.press/v167/bhattacharjee22a/bhattacharjee22a.pdf,
    used only to check its references; both fetched 2026-12-11 with no
    obstacle. Read: §§1-2, §3 to Remark 3.1 and the statement of Theorem
    3.1, §4's value-based experts, Assumption 4.1 and Theorem 4.1, the
    statement of Theorem 5.1, and the references. Skipped: the
    algorithms' details and §6's proofs. No email address was sent to
    any service.
date: '2026-12-11'
summary: >-
  Facts are pairs (q, Φ(q)) for a fixed answer map Φ; a learner with room
  for about M facts sees an arbitrary stream of facts and questions and
  pays for each question whose fact it has not kept. Against N experts
  with M memory it makes O(OPT log N + M log N) mistakes with 2M memory
  given an oracle to the experts' memories, and with 4M memory for
  value-based experts and a sequential adversary; Ω(OPT + M log N) is
  necessary. No fact is ever wrong, none is inferred from another, and
  neither version cites Hopkins et al.
---

# NOTE-tmpegj8f: Bhattacharjee and Mahajan — a learner with room for a few facts, facing an arbitrary stream of facts and questions, can nearly match the best of several memory-bounded experts at choosing what to keep

## Contribution

An online-learning model of deciding what to remember: Online
Question-Answering with Expert Advice, in which the learner competes
with memory-bounded experts that embody different retention policies,
and an algorithm (Lazy Weights) whose regret is close to the best
possible.

## Key results

- **The model** (§2). "Let Φ : Q → A be an arbitrary function which maps
  questions to answers"; facts are F = {(q, Φ(q))}. Each step the
  adversary teaches a fact or evaluates a question; on evaluation the
  learner "incurs a cost of +1" if the fact is not in memory. Learner and
  experts "can also choose to not persist /remove information from its
  memory so it can store more important information later on". Memory
  counts facts (Definition 2.1); auxiliary state may hold weights but
  "We do not allow storing facts in auxiliary state" (Remark 2.1).
- **The difficulty** (Remark 3.1). When weights shift, the majority's
  memory changes, and "we do not have the ability to add all necessary
  facts ... to memory; we may only memorize a fact when it is presented
  by the adversary".
- **Theorem 3.1** (with an oracle telling whether an expert holds a
  fact): O(OPT log N + M log N) mistakes with at most 2M memory.
- **Theorem 4.1** (value-based experts, each keeping its M highest-valued
  facts, and Assumption 4.1, "the adversary only evaluates on question q
  if the fact (q, Φ(q)) has been previously taught"):
  "6OPT⌈log N⌉ + 6M⌈log N⌉ mistakes using at most 4M memory".
- **Theorem 5.1**: Ω(OPT + M log N) mistakes for any algorithm with O(M)
  memory, so Θ(M log N) is tight when the best expert makes none.

## Assumptions

Answers fixed and correct (Φ is a function, facts are its graph); an
arbitrary, adversarial stream; facts independent of one another; a
fixed pool of N experts.

## Concepts

Online question-answering with expert advice; majority memory; lazy
weights; value-based experts; sequential adversary.

## Bearing on the record

- **[QUESTION-611](../questions.d/QUESTION-611.md).** The memory model keeps facts, and a kept fact is
  never retracted as false: Φ is fixed, so removal is eviction for room,
  not withdrawal of a conclusion. Nothing is inferred from a kept fact,
  so nothing depends on another. The other regime [QUESTION-611](../questions.d/QUESTION-611.md) names
  (value under an unknown stream) is this paper's; revision is absent
  from it too.
- **A4 §8's contrast.** Neither the arXiv v1 nor the PMLR version cites
  Hopkins et al. ([LIT-4007](../literature.d/LIT-4007.md)), and [LIT-4007](../literature.d/LIT-4007.md) predates it without citing it;
  the papers share an institution (UCSD), not a discussion. So the
  contrast of "Structural redundancy" against "Anticipated future
  usefulness",
  and the proposal to combine them, are A's. Each side is described
  fairly: this paper's stream is "neverending and arbitrary" and its
  measure is regret against experts; [LIT-4007](../literature.d/LIT-4007.md)'s target is a fixed
  classifier in a realizable class.

## Limitations

Algorithms and proofs not read. The model's facts carry no structure,
so it says nothing about memories whose items imply one another.
