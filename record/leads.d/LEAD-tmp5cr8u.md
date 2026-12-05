---
status: Open
title: 'Measure across Pythia checkpoints when in-context learning, cross-capability developmental transfer, the prediction of that transfer, and its use in choosing formative experiences each emerge'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: specified
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- representation-learning
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
advances:
- CLAIM-tmpzry4t
- CLAIM-tmph0r91
- CLAIM-tmpc0y7j
- CLAIM-1580
summary: >-
  A's first study, from §13 of the turn on measuring developmental
  intelligence during pretraining of the exchange on developmental
  prediction the owner pasted on 2026-12-04, with the curves of §1 and the
  monitoring of §12. It extends the acquisition-budget study of Pythia
  checkpoints ([CASE-294](../cases.d/CASE-294.md)) from what checkpoints cost to teach to what they
  predict about being taught. Its general form is the checkpoint clone
  study filed in the pull request filing the earlier turns on
  developmental active learning. The wording is A's; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CASE-294 CLAIM-tmpc0y7j TERM-tmp4d909 TERM-tmpfw7re TERM-tmph9upm — Proposed, Rejected or new; entries this filing cites as open -->

# LEAD-tmp5cr8u: Measure across Pythia checkpoints when in-context learning, cross-capability developmental transfer, the prediction of that transfer, and its use in choosing formative experiences each emerge

## Design

| Element | A's choice |
|---|---|
| Model sizes | Pythia 160M, 410M and 1.4B ([LIT-2841](../literature.d/LIT-2841.md)) |
| Checkpoints | 24 per model, at first spaced logarithmically |
| Task environment | Procedurally generated symbolic and compositional tasks |
| Acquisition procedures | In-context learning first; bounded fine-tuning in a second arm |
| Candidate acquisitions | Examples, rules, abstractions and intermediate representations |
| Prediction format | Likelihood-based comparisons and elicited utility estimates |
| Primary measures | Developmental prediction error ([TERM-tmp4d909](../terms.d/TERM-tmp4d909.md)) and acquisition regret |
| Main control | Matched present competence and equal acquisition budgets |

Each context is branched after its prediction is recorded, and every
candidate acquisition is realized independently, not only the one chosen.
Checkpoints stay frozen, so that prediction is not confounded with a newly
trained head. A probe is a secondary analysis only ([CLAIM-tmpc0y7j](../claims.d/CLAIM-tmpc0y7j.md)).

## Questions

1. When does meaningful in-context learning emerge?
2. When does cross-capability developmental transfer emerge
   ([TERM-tmpfw7re](../terms.d/TERM-tmpfw7re.md))?
3. When does the model become able to predict that transfer?
4. When does it use those predictions to choose better formative
   experiences ([TERM-tmph9upm](../terms.d/TERM-tmph9upm.md))?
5. Do these achievements persist under unfamiliar task structures?

## Monitoring

Each measure is plotted against tokens and FLOPs, and none is folded into
one score:

- the operational and developmental frontiers;
- acquisition efficiency;
- developmental transfer;
- the inquiry frontier;
- developmental and trajectory calibration;
- acquisition regret;
- endogenous preconditioning;
- developmental flexibility.

## The assistant's notes

- In the in-context arm the network predicts its own in-context
  acquisitions. That tests the network's locus only. Pythia does not
  choose its training data, so nothing here tests the training
  organization's.
- Realizing every candidate is what makes acquisition regret computable,
  because the best choice is then known.
