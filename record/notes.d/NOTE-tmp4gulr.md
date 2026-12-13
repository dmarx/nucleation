---
status: Read
paper: LIT-tmp0ozha
title: 'Tran, Santoro, Liu, Josselyn, Richards & Frankland — Adult neurogenesis acts as a neural regularizer'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, as a stand-in for
    Richards and Frankland 2017 (LIT-tmpprimi, Unfetched; ADR-114).
    Copy: Europe PMC REST,
    https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659416/fullTextXML
    (ADR-101), licence CC BY-NC-ND 4.0, fetched 2026-12-13. Read: the
    significance statement, abstract, introduction, results, discussion
    and figure captions. Skipped: the methods' detail and the supplementary
    information.
date: '2026-12-13'
summary: >-
  Resetting the weights of a small random fraction of a CNN's hidden units
  during training, as a model of adult neurogenesis, raised CIFAR-10 test
  accuracy from 74.36% to 76.20% while lowering training accuracy, a
  regularization effect comparable to dropout; aiming the turnover at
  low-importance units did no better than random, and neurogenic networks
  were less robust to ablation.
---
# NOTE-tmp4gulr: Tran, Santoro, Liu, Josselyn, Richards & Frankland — Adult neurogenesis acts as a neural regularizer

## Contribution

A computational test of one idea Richards and Frankland's Perspective is
cited for: that forgetting, here the turnover of units by neurogenesis,
regularizes memory, trading fit to past experience for generalization.

## Key insight

New neurons "are naive and therefore do not encode any aspects of past
experience", and their integration reconfigures the network; that is
noise injection, and at a tuned rate it prevents overfitting.

## Assumptions

- Neurogenesis is modelled as replacement: a randomly chosen subset of
  units in one hidden layer has its input and output weights reset,
  keeping the network's size constant.
- CIFAR-10 category learning in a CNN stands in for hippocampal learning.

## Key results

- **Regularization** (Results): test accuracy 74.36 ± 0.16% without
  neurogenesis, 76.20 ± 0.20% with; "the neurogenic networks do not
  improve training accuracy, and in fact, they sacrifice training accuracy
  in order to achieve the previously observed higher test accuracy on
  held-back data."
- **Rate** (Results): "turning over 3.2% of neurons every 640 minibatch
  updates to the model had the greatest impact on performance"; in the
  discussion, turnover of "<1%" was enough to improve generalization.
- **Against other regularizers**: neurogenic networks "performed similarly
  to dropout and outperformed weight decay and neural noise"; combining
  them with another regularizer reduced performance.
- **Targeting** (Results): resetting the highest-L1 units "impaired
  generalization performance below that of the control"; resetting the
  lowest-L1 units "did not further enhance performance" over random
  turnover.
- **Vulnerability** (Results): neurogenic networks "were less resilient"
  to ablation, and "posttraining neurogenesis reduced performance of the
  neurogenic networks, but not the control networks."
- **The optimum** (Discussion): "whereas low levels of neurogenesis may
  promote overfitting (i.e., memorization or no forgetting), high levels of
  neurogenesis may promote underfitting (i.e., forgetting). In between
  these extremes, moderate levels of neurogenesis may prevent overfitting
  and promote generalization."
- **Keep training** (Discussion): "neurogenic networks need to keep
  training if they are to retain high performance."

## Concepts

- **regularization** — preventing overfitting to training data so that
  learning generalizes to unseen data.
- **replacement/turnover neurogenesis** — resetting a subset of units'
  weights, the network's size unchanged.

## Connections

Cites Richards and Frankland 2017 ([LIT-tmpprimi](../literature.d/LIT-tmpprimi.md), its ref. 5) for "neural
noise may be one such strategy by which the brain performs regularization".
Of the original's results it restates only this regularization reading of
forgetting; it does not restate its framing of memory's goal as
decision-making, its review of forgetting mechanisms, or its claim about
outdated information in changing environments.

## Bearing on the record

- **[CLAIM-758](../claims.d/CLAIM-758.md)**: a parallel that marks a contrast. Forgetting here
  protects against overfitting inside the training distribution, the
  failure [CLAIM-758](../claims.d/CLAIM-758.md) is kept apart from; the inverted U (too little
  forgetting overfits, too much underfits) is the regularization picture,
  not overconsolidation. An analogy; no edge.
- **[CLAIM-1455](../claims.d/CLAIM-1455.md)**: a weak parallel: lost detail buys generalization. It is
  random noise, not capability-preserving condensation, and no new
  capability forms. No edge.
- **[QUESTION-552](../questions.d/QUESTION-552.md)** and the other forgetting claims: none, beyond a caution
  for any importance-scored pruning: aiming the reset at low-importance
  units did no better than random.

## Limitations

- One dataset and one architecture; turnover is a weight reset, not the
  forgetting of memories; the link to the hippocampus is by analogy, and
  the authors say "caution is warranted when generalizing from abstracted
  models such as these".
- The optimum is found by tuning on held-out data; nothing says how to set
  it without one.

## Open questions

Whether the effect holds for other tasks and architectures, and in animals
whose neurogenesis is manipulated.
