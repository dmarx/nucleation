---
status: Open
title: 'Test whether checkpoints that predict the consequences of acquisitions also come to encode the environment''s concealed causal dependencies, in self-play environments built with known ones'
version: 3
history:
- version: 2
  date: '2026-12-04'
  note: >-
    Stage idea → specified, with the assistant's control arm (forked
    checkpoints), offered at the end of the filing of 2026-12-03 and
    accepted by the owner on 2026-12-04 ("file all of your ideas"). The
    design section is the assistant's; A's proposal above is unchanged.
- version: 3
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: specified
delegation: agent
method:
- empirical
- operationalization
tags:
- cognition
- causality
- learning-theory
- novelty-unchecked
date: '2026-12-03'
line:
- learning-and-inquiry
- readiness
advances:
- QUESTION-tmpddgdb
- CLAIM-tmplaotx
- CLAIM-tmprl5oz
- CLAIM-tmp410v9
summary: >-
  A's §12, in the synthesis the owner pasted on 2026-12-03, revising a
  "proposed monitoring program" that the record does not hold under that
  name (its nearest are the Pythia checkpoint studies, [LEAD-010](LEAD-010.md) and
  [LEAD-012](LEAD-012.md) on [CASE-294](../cases.d/CASE-294.md)). Environments with known but concealed
  dependencies among strategic capabilities; at each checkpoint, measure
  predicted against actual consequences of acquiring each capability,
  alone and in novel combinations, beside recovery of the dependencies
  and interventions on candidate representations. Specified on
  2026-12-04 with the assistant's control arm: copies of each checkpoint
  given each acquisition supply the interventional ground truth. The
  proposal's wording is A's, the design's the assistant's (Claude, in
  this session); adopting either is the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmpw0ijy CASE-294 CLAIM-1418 CLAIM-967 CLAIM-tmpix6ba CLAIM-tmplaotx CLAIM-tmpt2wef CLAIM-tmpwvyl8 CLAIM-tmpx0l08 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# LEAD-tmpmutk5: Test whether checkpoints that predict the consequences of acquisitions also come to encode the environment's concealed causal dependencies, in self-play environments built with known ones

## The design A proposes

"For self-play, we could construct environments with known but initially
concealed dependencies among strategic capabilities. Some experiences
might improve tactical calculation. Others might expose reusable
structural principles. Still others might reinforce shortcuts that become
detrimental when the rules change."

| Measurement | Inference |
|---|---|
| Ordinary task accuracy | Development of competence |
| Acquisition prediction accuracy | Developmental predictive competence |
| Prediction under controlled interventions | Interventional adequacy |
| Prediction under novel intervention compositions | Evidence of compositional causal structure |
| Recovery of known causal dependencies | Accuracy of the recoverable model |
| Targeted representation interventions | Evidence concerning the realizing mechanism |

The result A would count as evidence for the owner's hypothesis: the
ability to anticipate developmental consequences "emerges alongside
increasingly accurate recovery of the environment's underlying causal
structure, despite the model never being explicitly trained to report
that structure". A also proposes asking whether accurate causal
representations come before observable developmental prediction, which
would separate forming the knowledge from acquiring consumers that use it
([CLAIM-tmpt2wef](../claims.d/CLAIM-tmpt2wef.md), [CLAIM-1418](../claims.d/CLAIM-1418.md)).

## What it needs before it is specified (the assistant's)

- **Elicitation.** A checkpoint must output predictions of what an
  acquisition will do. That needs a probe, a head trained on other
  checkpoints, or a prompted report. Each measures a different thing
  ([CLAIM-tmpt2wef](../claims.d/CLAIM-tmpt2wef.md): content against its consumers).
- **Control.** Ground truth comes from copies of the checkpoint given
  each acquisition, which a copyable learner allows ([CLAIM-tmpwvyl8](../claims.d/CLAIM-tmpwvyl8.md)).
  Predictions fitted to the training run's own choices are confounded
  ([CLAIM-tmpix6ba](../claims.d/CLAIM-tmpix6ba.md)).
- **The family.** The acquisitions tested must be declared and closed
  under the continuations the predictions concern ([CLAIM-tmpx0l08](../claims.d/CLAIM-tmpx0l08.md)). The
  dependencies must make the class separating ([CLAIM-tmplaotx](../claims.d/CLAIM-tmplaotx.md)), or the
  study shows prediction without identifying anything.
- **Matched nulls.** As [CLAIM-967](../claims.d/CLAIM-967.md) requires of multi-reader retention
  tests.

## The design, with a forked control arm (the assistant's, 2026-12-04)

1. **Environment.** A two-player game family with K capabilities whose
   dependencies are set by construction as a DAG over K = 6 to 8 skills.
   Each skill is a curriculum of positions, some reusable, some a
   shortcut that a rule change at a declared point turns harmful. The DAG
   is concealed from the agent.
2. **Training run.** Self-play with the default curriculum; checkpoints
   are saved at log-spaced steps.
3. **Control arm (ground truth).** At each checkpoint, fork M copies for
   each acquisition, single skills and a held-out set of pairs. Train
   each copy for a fixed budget on that skill's curriculum. Measure the
   outcome vector: win rate against a fixed panel, and the questions
   reached, as the positions where the policy's value estimate changes
   most. These are randomized formative interventions at one state, which
   no single uncopied learner allows ([CLAIM-tmpwvyl8](../claims.d/CLAIM-tmpwvyl8.md)).
4. **Elicitation (prediction arm).** Three readers of the same checkpoint
   predict the outcome vector for each acquisition: a linear probe
   trained on the other checkpoints' forks, a small head fine-tuned the
   same way, and, for a language-model agent, a prompted report. The
   three separate content from the consumers that read it
   ([CLAIM-tmpt2wef](../claims.d/CLAIM-tmpt2wef.md)).
5. **Scores.**
   - Developmental prediction error, measured in price, which is the
     utility difference the acquisition makes ([CLAIM-tmpw0ijy](../claims.d/CLAIM-tmpw0ijy.md)), and on
     the outcome vector.
   - Recovery of the concealed DAG from the predictions alone, by
     whether predicted pair effects exceed the sum of the single effects.
   - Ordinary task accuracy.
6. **Nulls.**
   - A predictor fitted to the training run's own curriculum choices
     instead of the forks, which measures the confound of [CLAIM-tmpix6ba](../claims.d/CLAIM-tmpix6ba.md).
   - Predictions from a checkpoint of a run on a shuffled DAG.
   - Matched-world nulls as in [CLAIM-967](../claims.d/CLAIM-967.md).
7. **What would count.**
   - For A's hypothesis: DAG recovery from the prediction arm rises with
     developmental prediction accuracy, beyond what task accuracy
     predicts, and the forked-fit predictor beats the self-choice
     predictor.
   - Against it: prediction accuracy rises with no gain in DAG recovery
     on the held-out pairs.
8. **Cost.** Forks × acquisitions × checkpoints: 8 checkpoints × 10
   acquisitions × 4 forks gives 320 short fine-tunes of a small agent.
   Hours on one GPU.
