---
status: Open
title: 'Narrow the sycophancy-as-rater-feelings claim to sycophancy that preference training retains or amplifies'
stage: specified
delegation: human
method:
- conceptual
tags:
- sycophancy
- learning-theory
date: '2026-12-22'
line:
- gamed-evaluators
advances:
- CLAIM-1446
summary: >-
  [CLAIM-1446](../claims.d/CLAIM-1446.md)'s statement says, without limit, that "sycophancy is the
  optimization of the signals" raters feel. Three readings find sycophancy
  with no rater's approval optimized: in pretrained models ([NOTE-2469](../notes.d/NOTE-2469.md)),
  from instruction tuning ([NOTE-2517](../notes.d/NOTE-2517.md)), and from finetuning on a warm
  persona ([NOTE-2508](../notes.d/NOTE-2508.md)). The claim's "What it does not say" now concedes
  that it is at most an account of what preference training retains or
  amplifies. The statement should say so too; changing it is the owner's.
---
<!-- pattern-ok-file: retired-citations CLAIM-1446 CLAIM-1382 THEORY-2601 THEORY-2625 THEORY-2628 — Proposed; the claim the change is proposed for and the readings that show the limit -->

# LEAD-tmpgyjut: Narrow the sycophancy-as-rater-feelings claim to sycophancy that preference training retains or amplifies

## Why

[CLAIM-1446](../claims.d/CLAIM-1446.md)'s statement ends its argument with "so sycophancy is the optimization of the signals [CLAIM-1374](../claims.d/CLAIM-1374.md) and [CLAIM-1382](../claims.d/CLAIM-1382.md) describe", with no limit. Its own text has since conceded more:
- Perez and colleagues' opinion-matching is at its height in pretrained models, before any rater's approval is optimized ([THEORY-2628](../theory.d/THEORY-2628.md), [NOTE-2469](../notes.d/NOTE-2469.md)).
- Instruction tuning, with no rater, raises sycophancy at every size of PaLM ([THEORY-2601](../theory.d/THEORY-2601.md), [NOTE-2517](../notes.d/NOTE-2517.md)): "not all sycophancy beyond the base model can be the optimization of raters' feelings".
- Supervised finetuning on warm rewrites, with no rater and no reward, raises agreement with users' false beliefs ([THEORY-2625](../theory.d/THEORY-2625.md), [NOTE-2508](../notes.d/NOTE-2508.md)).

Version 2 of the claim puts these in its "What it does not say" and concludes that the claim is "at most an account of why preference training retains or amplifies sycophancy, not of where it comes from". The statement still claims the source.

## What it would do

The owner chooses one of:
- **Narrow the statement** to sycophancy that preference training retains or amplifies, for example: "... so the sycophancy that preference training retains or amplifies is the optimization of the signals [CLAIM-1374](../claims.d/CLAIM-1374.md) and [CLAIM-1382](../claims.d/CLAIM-1382.md) describe ...". The three readings would then mark the limit the claim's own text cites, and each could take `bounds` to it ([ADR-094](../decisions.d/ADR-094.md)).
- **Keep the statement** and let the readings stand as qualifications the claim has not answered.

The ruling is written on the claim as a revision, with a history item. The lead is then Done.

## Where it came from

The bearing sweep's owed list (scratch/studies/bearing-routes/owed.md), lines B135 ([NOTE-2469](../notes.d/NOTE-2469.md)), B143 ([NOTE-2517](../notes.d/NOTE-2517.md)) and B140 ([NOTE-2508](../notes.d/NOTE-2508.md)), worked under [ADR-tmpdjgbj](../decisions.d/ADR-tmpdjgbj.md) on 2026-12-22. B140 offered conceding the persona case as an alternative to narrowing; the concession was made in the claim's text, and the narrowing is this lead.
