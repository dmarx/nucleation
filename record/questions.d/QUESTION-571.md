---
number: 571
status: Open
formerly:
- QUESTION-tmp4ryze
title: "Do debate and amplification escape a bounded evaluator's drift toward cheap signals, or move it to the judge and the decomposition?"
short_label: "Does debate get gamed?"
version: 1
tags:
- epistemology
- learning-theory
- game-theory
date: '2026-12-02'
line:
- gamed-evaluators
summary: >-
  Prompted by the expected readings of Irving, Christiano and Amodei on
  debate ([THEORY-2411](../theory.d/THEORY-2411.md)) and Christiano, Shlegeris and Amodei on iterated
  amplification ([THEORY-2396](../theory.d/THEORY-2396.md)), filed at the owner's direction of
  2026-12-02 ("and yes, go ahead and write expected readings where they're
  still needed") for the works registered for the manuscript
  organizational-origins-of-misalignment. [CLAIM-1393](../claims.d/CLAIM-1393.md) says what is optimized
  against a bounded evaluator learns its cheap signals, and names three
  remedies; the two proposals are built to be those remedies at scale, and
  the record has no entry on whether they succeed. Both readings are
  unverified until the works are read. The wording is the assistant's
  (Claude, in this session), from its prior knowledge of the two works;
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1393 — Proposed; the claim whose remedies the question tests -->

# QUESTION-571: Do debate and amplification escape a bounded evaluator's drift toward cheap signals, or move it to the judge and the decomposition?

## Why it is a question

[CLAIM-1393](../claims.d/CLAIM-1393.md) holds that an evaluator short of capacity judges by cheap
signals of what it values, that whatever is selected against its verdicts
acquires the signals where they are cheaper than the thing, and that the
gap widens as the optimizer's capacity grows against the evaluator's. Its
remedies are to raise the evaluator's capacity, to read signals costly to
forge, or to bring in an evaluator the optimizer was not selected against.

Scalable oversight proposes to apply these remedies at the scale where the
claim says the gap is widest. Iterated amplification ([THEORY-2396](../theory.d/THEORY-2396.md))
raises the overseer's capacity with the model's, by decomposition and
delegation. Debate ([THEORY-2411](../theory.d/THEORY-2411.md)) gives a bounded judge a signal meant
to be costly to forge, a refutation an opponent is rewarded for finding.
On [CLAIM-1393](../claims.d/CLAIM-1393.md)'s mechanism each has a place for the drift to reappear: in
debate, what the judge finds persuasive is itself a cheap signal the
debaters can learn; in amplification, the human's choice of decomposition
and the imitation step are evaluated by the same bounded human. [THEORY-290](../theory.d/THEORY-290.md)
(debate equilibria can fall short of truth) shows one way a debate's best
equilibrium misses the truth in a restricted model.

## What would count as an answer

- **Escape.** A condition under which debate or amplification keeps the
  gap between signal and thing from widening as the optimizer's capacity
  grows, shown in a model or observed, which would bound [CLAIM-1393](../claims.d/CLAIM-1393.md).
- **Relocation.** A showing that the drift reappears at the judge's
  persuasion or the decomposition's evaluation, so that the proposals move
  the cheap signal rather than remove it.
- **Organizational residue.** A showing that whether either works depends
  on who chooses the judges, the questions and the decompositions, which
  would bring the question under the manuscript's thesis [CLAIM-1664](../claims.d/CLAIM-1664.md).

The answer turns on the two works read, and on the empirical literature on
human judges in debate, which the record does not hold.
