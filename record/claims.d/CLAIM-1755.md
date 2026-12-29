---
number: 1755
status: Proposed
formerly:
- CLAIM-tmpfrow0
title: 'Predicting how an inquiry moves under an acquisition is predicting the effect of an intervention'
short_label: "Acquiring is intervening"
statement: >-
  Predicting what questions an inquiry will reach if it acquires a given
  capability is predicting the effect of an intervention on the
  learner–world relationship, not forecasting the inquiry's trajectory:
  regularities in observed trajectories suffice for the forecast, and do
  not suffice for the conditional prediction once it is tested against
  controlled acquisitions; so the object a model meeting CLAIM-1580 must
  represent is the causal organization of how that relationship develops
role: thesis
warrant: interpretive
defeated_if: >-
  A model trained only on observed trajectories of inquiries, with no
  controlled or randomized acquisitions and no assumption that would
  identify their effects, that predicts the outcomes of controlled
  acquisitions as well as a model given those interventions; or a showing
  that CLAIM-1580's map does not need predictions conditional on an
  acquisition the inquiry would not otherwise make.
version: 1
tags:
- cognition
- causality
- epistemology
date: '2026-12-03'
line:
- learning-and-inquiry
- readiness
bears_on:
- QUESTION-575
- QUESTION-558
complements:
- CLAIM-1575
summary: >-
  A's §1, in the synthesis the owner pasted on 2026-12-03: three tiers of
  prediction (what question arises next; what arises if capability a is
  acquired; how different acquisitions would transform inquiry), of which
  the second and third, "when tested against actual controlled
  interventions, demand something stronger". The record's [CLAIM-1580](CLAIM-1580.md)
  already names both the inquiry's going on and its acquiring a
  capability; what this adds is that the second is interventional. Why
  observational trajectories fall short, which A does not say, is the
  assistant's [CLAIM-1762](CLAIM-1762.md). The wording is A's; adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-285 — new; the reading and argument filed on 2026-12-04 -->
<!-- pattern-ok-file: retired-citations CLAIM-1579, CLAIM-1762 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-1755: Predicting how an inquiry moves under an acquisition is predicting the effect of an intervention

## The claim

A's §1 table:

| Prediction | What it requires |
|---|---|
| What question will arise next? | Prediction of the existing inquiry trajectory |
| What question will arise if capability a is acquired? | Prediction conditional on a specified formative intervention |
| How would different acquisitions transform subsequent inquiry? | A model of counterfactual developmental alternatives |

"The learner must anticipate not merely what happens in its environment,
but how changing its relationship to the environment changes what
happens." So the object modeled is "the causal organization of the
learner–world relationship, including the processes through which that
relationship develops".

## Where it sits

[CLAIM-1580](CLAIM-1580.md)'s statement already covers both "the inquiry's going on" and
"its acquiring a new capability". [CLAIM-1575](CLAIM-1575.md) prices a capability on the
distribution it brings about, not the present one. This claim adds the
causal reading of that conditional, in Pearl's sense of do(a). [CLAIM-1579](CLAIM-1579.md)
says that error in the map matters only where it misprices capabilities.
Together they say the model must get the interventional effect right
wherever it changes the price.

## What it does not say

That the learner's model must be a causal graph or a simulator. A's §9
and §10 resist that, and the claim needs only interventional adequacy on
the acquisitions in question.

## Note of 2026-12-04: what Shmueli does and does not support

The exchange's second turn cites Shmueli (2010, [LIT-3477](../literature.d/LIT-3477.md)) for this
claim. Read in [NOTE-2443](../notes.d/NOTE-2443.md), the paper supports only the narrower point
that observational accuracy does not certify a model as true: its argument
is bias–variance and the measurement of constructs, and it never treats
prediction under intervention. [ARG-285](../arguments.d/ARG-285.md) rejects it as evidence for the
claim as stated. The evidence is [THEORY-419](../theory.d/THEORY-419.md) and [THEORY-1146](../theory.d/THEORY-1146.md), which now
corroborate the claim.
