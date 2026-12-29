---
number: 1549
status: Active
formerly:
- CLAIM-tmpq93ug
title: "The exchange's recursive voice model shows no lasting lag after reform, no sudden dissent and no silence from futility"
short_label: "Voice model recovers"
statement: >-
  Run as its widget implements it, the recursive voice model of A16 §15
  shows three things its verbal reading does not: after a long punitive
  history, reform restores voice within 17 opportunities at learning rate
  0.25 and 86 at 0.05, against 4 and 48 from a fresh start, a transient
  lag of which updating in proportion to p, silence starving the evidence,
  accounts for 2 and 35 opportunities, with the same long-run state from
  every history and so no hysteresis; under punitive governance the
  probability of voice falls monotonically to a ceiling of 0.196 set by the
  clip on discrepancy, so accumulated frustration never breaks through; and
  safe but ineffectual governance gives the highest voice of the three
  presets, 0.96 after 24 opportunities, so the model represents silence
  from fear and not silence from futility
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active, and a member of organizational-origins-of-misalignment, under
    ADR-178 as revised on 2026-12-07 at the owner's word: the
    manuscript's citation of ARG-275, Rejected, passes here, since this
    claim holds the finding. The assistant's claim, demonstrated by
    running the model, filed Active under ADR-179; it rests on no
    claim.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in scratch/formal/recursive_voice_model_check.py's transcription
  of the widget's update rule, parameters or starting state, such that the
  widget itself, run, shows a lasting effect of history, a rise in voice
  under punitive governance or lower voice under safe but ineffectual
  governance than under responsive.
tags:
- self-governance
- complex-systems
- mathematics
date: '2026-11-28'
line:
- self-correction
- formal-apparatus
works:
- organizational-origins-of-misalignment
summary: >-
  The assistant's check of A16 §15 of the exchange "Hyper Palatable Foods
  Explained" (ChatGPT, 2026-11-28), [CASE-437](../cases.d/CASE-437.md), under [ADR-137](../decisions.d/ADR-137.md)'s rule for
  a model's reading: are the numbers right and does each parameter mean
  what the conclusion takes it to mean. Run with python3 -I
  scratch/formal/recursive_voice_model_check.py. It fills the gap between
  A's model and three verbal conclusions A draws from it or beside it,
  slow recovery from silence, sudden dissent, and silence from futility
  (A14 §6). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations ARG-275, CASE-437 — Proposed, Deferred, Unfetched or new; filed or cited in the filing of 2026-11-28 from the exchange "Hyper Palatable Foods Explained" -->

# CLAIM-1549: The exchange's recursive voice model shows no lasting lag after reform, no sudden dissent and no silence from futility

## The check

scratch/formal/recursive_voice_model_check.py transcribes the widget's
update ([CASE-437](../cases.d/CASE-437.md)) and runs it. Its output, 2026-11-28:

1. **Presets after 24 opportunities, learning rate 0.25.** Responsive:
   r = 0.10, e = 0.85, d = 0.30, p = 0.89. Punitive: r = 0.85, e = 0.15,
   d = 1.00, p = 0.28. Safe but ineffectual: r = 0.10, e = 0.05, d = 1.00,
   p = 0.96.
2. **Recovery after reform.** After 200 punitive opportunities (r ≈ 0.9,
   e ≈ 0.1, d = 1), switching to responsive governance brings p within 5%
   of its long-run value, 0.887, for good after 17 opportunities at
   learning rate 0.25 and 86 at 0.05; from the widget's fresh start, after
   4 and 48. With expectations updated at every opportunity instead of in
   proportion to p, the punitive history's lag falls to 15 and 51. So the
   mechanism A names, "constituents acquire fewer opportunities to
   discover whether communicating has become safer", is in the model and
   is small at the widget's default rate (2 of 13 extra opportunities) and
   larger at a slow one (35 of 38).
3. **No hysteresis.** Under the same governance (risk = impact = 0.5),
   three different starting histories all end at r = 0.500, e = 0.500,
   d = 0.676. The lag is transient; nothing in the model keeps a punitive
   history's mark once reform has run long enough, consistent with A's own
   caveat that hysteresis "would need to be established through a more
   complete model".
4. **No sudden dissent.** Under punitive governance p falls from 0.585 to
   0.279 by t = 24 and to 0.196 by t = 100, and its largest one-step rise
   in 400 opportunities is 0.014. With d clipped at 1, p cannot exceed
   σ(6(0.6 − 0.9 + 0.65·0.1)) = 0.196. A's "accumulated frustration may
   sometimes eventually overcome communication thresholds" is not
   something this model can do: the clip caps the frustration.
5. **Futility raises voice here.** The safe but ineffectual preset gives
   the highest p of the three. Low impact leaves problems unresolved, so d
   climbs to its cap, and in the threshold expected impact enters with
   weight 0.65 against risk's 1, so low risk keeps the threshold low. In
   the model's terms, an organization that is safe to speak to and does
   nothing hears the most.

## What it bears on

- **A16 §7's reading** of the model as slowing recovery is right in sign
  and transient in kind; whether a lasting loss follows suppression is
  [CLAIM-1561](CLAIM-1561.md)'s question, which this model does not reach
  ([ARG-275](../arguments.d/ARG-275.md)).
- **[CLAIM-1545](CLAIM-1545.md)**, silence from futility as separate from silence from
  fear: the exchange's own model does not represent the second route, and
  shows the opposite. That bears on the model as a representation of the
  claim, not on the claim: a model in which low expected impact raised the
  threshold more steeply, or in which unresolved discrepancy did not
  accumulate, would produce futile silence. What it shows is that nothing
  the exchange computes supports the claim; its support is the literature
  it cites, not read.

## What it does not say

That the model is wrong about organizations. It is A's illustration,
uncalibrated, as A says; the check is of what it shows.

## Note of 2026-12-07: the member of organizational-origins-of-misalignment for [ARG-275](../arguments.d/ARG-275.md)'s citation

The manuscript's OUTLINE (Part III, on suppression and lost learning)
cites [ARG-275](../arguments.d/ARG-275.md), Rejected, for its finding: run, the exchange's recursive
voice model does not show voice recovering slowly after reform. That
finding is this claim. [ARG-275](../arguments.d/ARG-275.md) took A16 §15 of the exchange "Hyper
Palatable Foods Explained" (ChatGPT, 2026-11-28) as support for [CLAIM-1561](CLAIM-1561.md),
that an organization may be unable to restore its lost learning capacities
by revoking the policies that undermined them; the verdict, the
assistant's, rejected that application because the model, run, shows a
transient lag and the same long-run state from every history, which is
what this claim states. [CLAIM-1561](CLAIM-1561.md)'s standing is its own, Proposed, resting
on [CLAIM-1559](CLAIM-1559.md); a lasting loss needs a model with a capacity that decays or
an expectation that stops updating.

Under [ADR-178](../decisions.d/ADR-178.md) as revised on 2026-12-07, at the owner's word, the
citation passes here: this claim becomes Active and a member of the work,
and the OUTLINE cites it. [ARG-275](../arguments.d/ARG-275.md) keeps its `works` as provenance. The note
is the assistant's (Claude, in this session).
