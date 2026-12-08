---
status: Proposed
title: 'Exact answers from a fixed holdout overfit under adaptive reuse, by generalization from statistical queries, so protecting an evaluation channel does not preserve its validity'
statement: >-
  The companion papers show, for statistical estimation, that an
  unaltered sample answered exactly loses its validity under adaptive
  questioning (a single round of adaptivity can exhaust it, and a reused
  holdout reports 63% accuracy for a classifier at chance), and that
  validity is kept only by limiting what the answers reveal. Generalized,
  this supports CLAIM-1736: protecting an evaluation channel from
  revision does not preserve its corrective capacity, since repeated
  disclosure can deplete it without changing it
form: generalization
grounds:
- THEORY-2462
- THEORY-2463
concludes:
- CLAIM-1736
tags:
- mathematical-statistics
- epistemology
date: '2026-12-08'
line:
- gamed-evaluators
- self-correction
summary: >-
  A support judgement made in [LEAD-362](../leads.d/LEAD-362.md)'s reading of the two companion
  papers on 2026-12-08 ([NOTE-tmpqes1d](../notes.d/NOTE-tmpqes1d.md), [NOTE-tmpojvg0](../notes.d/NOTE-tmpojvg0.md)), which [CLAIM-1736](../claims.d/CLAIM-1736.md)
  names in its grounds. Proposed: the papers carry the thesis for
  statistical queries on i.i.d. samples, by proof and by experiment; the
  step to evaluation channels in general, the record's own evaluations
  among them, is an interpretive generalization whose conditions are
  stated below. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-2462 THEORY-2463 CLAIM-1736 — Proposed; the readings argued from and the claim argued to -->

# ARG-tmpbkk2e: Exact answers from a fixed holdout overfit under adaptive reuse, by generalization from statistical queries, so protecting an evaluation channel does not preserve its validity

## The inference

Premises: [THEORY-2463](../theory.d/THEORY-2463.md) and [THEORY-2462](../theory.d/THEORY-2462.md), the readings of the STOC and
NeurIPS papers, as checked in [NOTE-tmpojvg0](../notes.d/NOTE-tmpojvg0.md) and [NOTE-tmpqes1d](../notes.d/NOTE-tmpqes1d.md).

- Exact empirical answers on a fixed sample can be made wrong after a
  number of queries linear in its size, "a single round of adaptivity"
  enough (STOC §1.1, p. 3).
- A holdout kept apart from training and never altered, but reported
  exactly to an analyst selecting variables, reports "accuracy of over
  63%" where none above 50% is possible (NeurIPS §5, p. 21).
- Validity is restored by limiting what each answer reveals about the
  sample (bounded max-information, differential privacy), not by
  protecting the sample from change.

Conclusion: [CLAIM-1736](../claims.d/CLAIM-1736.md), that protecting an evaluation channel from
revision does not preserve its corrective capacity, since repeated
disclosure can deplete its validity without changing it.

## Critical questions

- **Are the instances typical of the class generalized to?** They are
  evaluation channels in the claim's sense: a reference the evaluated
  process cannot rewrite, consulted repeatedly, whose verdicts feed the
  process's next choice. The holdout in §5 is exactly that.
- **Is the property the instances share the one claimed?** Yes for the
  core: the sample is unchanged and protected, and its validity falls
  with what the process learns from it. The papers also show the converse
  that the claim needs, that controlling exposure restores validity
  (Theorem 25), so exposure is the operative variable, not tampering.
- **Are there counter-instances?** Evaluations whose verdicts do not feed
  the evaluated process's choices, or which are scored on fresh data each
  time, are not depleted; the claim's scope must exclude them, and its
  text does by speaking of repeated interaction.
- **Does the generalization reach beyond the statistical setting?** Not
  by the papers' proofs, which need i.i.d. samples and [0, 1]-valued
  queries. For an evaluation of arguments or schemas, depletion needs a
  sense in which the reference is a sample of what it is meant to
  represent and the process can tune to its particulars. Where that
  holds, the mechanism transfers; whether the record's own evaluations
  meet it is [LEAD-370](../leads.d/LEAD-370.md)'s question. That is why the argument stays
  Proposed.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.
