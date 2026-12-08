---
number: 1736
status: Proposed
formerly:
- CLAIM-tmpaj5a7
title: 'Protecting an evaluation channel from revision does not preserve its corrective capacity, since repeated disclosure can deplete its validity without changing it'
statement: >-
  Protecting an evaluation channel from revision by the process it
  evaluates is insufficient to preserve its corrective capacity: the
  informational consequences of repeated interaction with it must also be
  governed, since an unchanged, independently maintained reference can
  lose its ability to tell genuine improvement from adaptive
  accommodation, so evaluative validity can be consumed when the evidence
  is not
role: thesis
warrant: interpretive
defeated_if: >-
  adaptive reuse of an unchanged protected reference is shown not to
  reduce its ability to discriminate improvement from accommodation under
  the conditions the record's evaluations meet
version: 1
tags:
- mathematical-statistics
- epistemology
date: '2026-12-04'
line:
- gamed-evaluators
- self-correction
grounds:
- THEORY-318
- THEORY-2462
- THEORY-2463
- THEORY-2470
complements:
- CLAIM-1183
- CLAIM-1185
- CLAIM-342
summary: >-
  A's, from the turn on the reusable holdout of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The wording is A's; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-1024 THEORY-2462 THEORY-2463 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1736: Protecting an evaluation channel from revision does not preserve its corrective capacity, since repeated disclosure can deplete its validity without changing it

## The claim

The beacon models ask whether a system can rewrite, reject or control the
evidence it is evaluated against. The reusable holdout asks something
else: whether a system can progressively accommodate itself to that
evidence through repeated interaction, without altering it. So A splits
evaluative integrity into four dimensions:
| Dimension | Failure it addresses |
|---|---|
| Evidential independence | The evaluated process selects its own evidence. |
| Authority independence | It rewrites or rejects its evaluator. |
| Reference calibration | The protected reference is itself wrong. |
| Information-exposure control | It adaptively overfits a protected reference. |

The first three are developed in the record; the fourth has mathematical
support ([THEORY-318](../theory.d/THEORY-318.md)) not yet tied into the architectural account. In A's
words: "Evaluative validity can be a consumable organizational resource
even when the underlying evidence is not consumed." Applied to Luria, a
fixed test battery protected from revision by the agents improving the
apparatus can still become less informative if its full results keep
being shown to them.

## Where it meets the record

[CLAIM-1183](CLAIM-1183.md) and [CLAIM-1185](CLAIM-1185.md) are the beacon results, and [CLAIM-342](CLAIM-342.md) holds
that evidence whose arrival or scoring the interpretation does not govern
can interrupt self-confirmation. A asks how [THEORY-318](../theory.d/THEORY-318.md) bears on those three
and on [CLAIM-1024](CLAIM-1024.md). The companion papers are registered with expected
readings [THEORY-2463](../theory.d/THEORY-2463.md) and [THEORY-2462](../theory.d/THEORY-2462.md); [LEAD-370](../leads.d/LEAD-370.md) applies the
claim to the record's own evaluations. Whether Thresholdout transfers to
evaluating arguments or schemas is open: its statistical assumptions are
substantive.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Both companion papers read ([NOTE-tmpojvg0](../notes.d/NOTE-tmpojvg0.md), [NOTE-tmpqes1d](../notes.d/NOTE-tmpqes1d.md)); the
expected readings this claim names in `grounds`, [THEORY-2462](../theory.d/THEORY-2462.md) and
[THEORY-2463](../theory.d/THEORY-2463.md), are confirmed. They carry the thesis for statistical
estimation by proof (exact answers on a fixed sample can fail after
linearly many queries, one round of adaptivity enough) and by experiment
(a reused, unaltered holdout reports 63% accuracy for a classifier at
chance), and they show the converse the thesis needs: validity is kept by
limiting what answers reveal, not by protecting the sample. The step from
there to evaluation channels in general is [ARG-tmpbkk2e](../arguments.d/ARG-tmpbkk2e.md), Proposed: it
needs a reference that samples what it stands for and a process able to
tune to its particulars. The guarantee's own conditions are in
[CLAIM-tmpoc5ie](CLAIM-tmpoc5ie.md).
