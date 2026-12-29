---
number: 1988
status: Proposed
formerly:
- CLAIM-tmpsxnaq
title: 'Capture is cheaper to prevent than to reverse where its regimes are bistable'
short_label: "Capture is hard to undo"
version: 1
role: thesis
warrant: interpretive
statement: >-
  Where an institution's governable and captured regimes are both stable
  over a range of the conditions that drive capture, so that the passage
  between them shows hysteresis, reversing the driver that produced capture
  does not restore the governable regime, and recovery must push the
  driver past the point at which capture began or rebuild what capture
  destroyed, so capture is cheaper to prevent than to reverse; and because
  local stability, the robustness of a regime's basin to a finite
  disturbance, and recoverability after capture come apart, monitoring that
  an institution returns from small deviations tells neither how large a
  disturbance would capture it nor whether it could recover
defeated_if: >-
  A model or a set of institutional cases in which capture is bistable in
  its driver and yet recovery from capture costs no more than prevention
  would have, measured in the same units (the change in the driver, or
  the resources spent); or a showing that local stability, basin
  robustness and recoverability cannot differ, every institution that
  returns from small deviations also withstanding large ones and
  recovering once captured.
tags:
- society-and-governance
- complex-systems
date: '2026-12-08'
line:
- rightful-power
- organizational-normativity
rests_on:
- CLAIM-948
- CLAIM-1561
bears_on:
- QUESTION-623
status_note: >-
  "Cheaper" is inferred from hysteresis, not costed: no model in the record
  prices prevention against recovery. [CLAIM-948](CLAIM-948.md) shows hysteresis in a
  reduced two-specialist model, and [CLAIM-1561](CLAIM-1561.md) is interpretive.
summary: >-
  A5 §2.2 and §3.3 of the exchange "Academic Research on Prisons"
  (ChatGPT, 2026-12-08). §2.2: "where multiple stable regimes exist,
  reversing the original driver may not be sufficient to restore the
  previous regime. This suggests a general reason why preventive
  interventions could be much less costly than recovery interventions."
  §3.3 separates local stability, basin robustness and recoverability.
  The record's hysteresis results are [CLAIM-948](CLAIM-948.md) and [CLAIM-1561](CLAIM-1561.md); [CLAIM-408](CLAIM-408.md)
  is the limiting case without it. The wording is A's (ChatGPT, at A5 of
  the exchange "Academic Research on Prisons").
---

# CLAIM-1988: Capture is cheaper to prevent than to reverse where its regimes are bistable

## The claim

A5 §2.2: "The concept of hysteresis is particularly important for
institutional reform." Its figure plots capture against the "Strength of
capture-producing mechanisms", with entry into capture at a higher
strength than exit from it, and the caption: "where multiple stable
regimes exist, reversing the original driver may not be sufficient to
restore the previous regime." A5 goes on: "This suggests a general reason
why preventive interventions could be much less costly than recovery
interventions. Before capture, weakening a feedback mechanism may suffice.
After capture, the organization may need to reconstruct lost capabilities,
dismantle accumulated dependencies and reestablish independent evaluative
institutions."

The claim takes A's "could" as a conditional. Prevention is cheaper where
the regimes are bistable in the driver. Where they are not, nothing here
says so.

## Three properties that come apart

A5 §3.3, reading [CLAIM-1021](CLAIM-1021.md), distinguishes:

| Property | Question (A5) |
|---|---|
| Local stability | "Will the institution recover from small deviations?" |
| Basin robustness | "How large a disturbance can it withstand before entering another regime?" |
| Recoverability | "Once captured, can it regain the previous regime through feasible interventions?" |

"The practical implication is that ordinary stability monitoring may be
insufficient. An organization could pass routine oversight tests while
remaining vulnerable to a financial crisis, emergency delegation,
leadership transition or major technological disruption."

The record holds a model result for each gap:

- **Local stability without basin robustness.** In [CLAIM-1021](CLAIM-1021.md), resources
  that scale how strongly the evaluator answers agreement leave the linear
  condition unchanged, yet a large enough push captures the evaluator's
  reading below it. [CLAIM-459](CLAIM-459.md) is the converse: below a threshold an
  input moves the balance within the current basin and does not switch
  the regime.
- **Capture without recoverability.** In [CLAIM-948](CLAIM-948.md)'s reduced model,
  sweeping the corpus imbalance up and down flips authority at about
  ±0.12, in a loop about 0.23 wide. Returning the imbalance to where it
  was before the flip does not flip authority back. [CLAIM-1561](CLAIM-1561.md) says the
  same of an organization: lifting a suppression does not restore
  perspectives whose holders have left.

## The limiting case

[CLAIM-408](CLAIM-408.md) (Active, demonstrated) is a transition without hysteresis. In
ḋ = (α − κ)d − βd³ the equal allocation loses stability when the shared
constraint κ falls below the self-reinforcement α, and "restoring κ > α
restores the equal allocation". There, reversing the driver is enough, and
recovery costs no more than prevention in the driver's units. The claim
therefore depends on the shape of the transition. A supercritical
pitchfork like [CLAIM-408](CLAIM-408.md)'s gives no saving from prevention; a fold with a
bistable range like [CLAIM-948](CLAIM-948.md)'s does. Even in [CLAIM-408](CLAIM-408.md), a captured state
held near the threshold is weakly stable, so recovery may be slow. That
is a cost in time, not in the driver.

## Gap filled

A writes as though hysteresis were the general case. The record's own
models show both shapes, so the claim is stated as a conditional. Which
shape a real institution's capture takes is an empirical matter the record
has not tested. The conditional and the reading of [CLAIM-408](CLAIM-408.md) as its
limiting case are the assistant's (Claude, in this session), not A's.

## What it does not say

That prevention is always cheaper. Prevention has its own costs, and some
safeguards fail: A5's §3.4 table collects six, of which [CLAIM-282](CLAIM-282.md) is the
first. The claim compares preventing a given capture with reversing
it once it has happened, not prevention with doing nothing.
