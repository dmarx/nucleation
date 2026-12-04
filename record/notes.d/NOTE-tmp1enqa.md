---
status: Read
paper: 'LIT-tmp3wybq'
title: 'Konyushkova, Sznitman and Fua — a learned predictor of one label''s immediate effect on error makes a transferable greedy acquisition rule'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1703.03365,
    arXiv v3 of 14 July 2017 (v1 9 March 2017), fetched 2026-12-04 with no
    obstacle: abstract, §§1–6, Algorithms 1–3, Table 1 and the figure
    captions; references skimmed. Not reached: the supplementary material
    (synthetic-data parameters, GP features, regressor settings), which is
    not on arXiv and is not linked from the NeurIPS page. The plotted
    curves could not be read from the extracted text, so performance
    comparisons are the authors' prose. The filer rechecked the quotations
    below against the extracted text.
date: '2026-12-04'
summary: >-
  Simulates active learning on representative labelled data to pair
  (classifier-state statistics, candidate features) with the one-step drop
  in test loss, fits a random-forest regressor, and selects greedily by
  predicted drop; an iterative variant includes the selection bias of
  active learning; trained on 2D synthetic data it outperforms uncertainty
  sampling on real binary tasks; no accuracy of the regressor is reported.
---
<!-- inactive-ok-file: CLAIM-756 CLAIM-754 CLAIM-758 THEORY-2045 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmp1enqa: Konyushkova, Sznitman and Fua — a learned predictor of one label's immediate effect on error makes a transferable greedy acquisition rule

## Contribution

Learns an active-learning strategy from data by learning a predictor of
one-step error reduction. It transfers that predictor across domains.

## Key results

- **What is predicted (abstract).** The method trains "a regressor that
  predicts the expected error reduction for a candidate sample in a
  particular learning state". The target is the drop in held-out loss from
  adding one randomly chosen label (§4.1, Alg. 1).
- **State (§4.1, §5).** The state is a hand-chosen vector. It holds
  classifier statistics (out-of-bag accuracy, forest variance, tree depth,
  class proportion, size of the labelled set) and the candidate's predicted
  probability.
- **Transfer premise (§4.1).** The authors assume "observations ξ should lie
  on a smooth manifold and that similar states of the classifier result in
  similar behaviors when annotating similar samples". This is asserted,
  not tested separately.
- **Use (§4.1).** The strategy picks the candidate with the largest
  predicted drop, greedily.
- **Selection bias (§4.2).** The labelled set "is clearly not random". The
  iterative variant trains on states reached by its own earlier strategy.
- **Results (§5).** The strategies trained on 2D synthetic data beat
  uncertainty sampling on the real cold-start tasks. Comparisons with ALBE
  are mixed, and ALBE was run only on reduced datasets.

## Assumptions

Binary classification, pool-based, one query at a time. A labelled test set
in the representative data. Classifier statistics that mean the same across
datasets. Greedy one-step selection.

## Concepts

Learning state; Monte-Carlo generation of state and error-reduction pairs;
learned expected-error-reduction surrogate; independent and iterative
variants; cold and warm start.

## Bearing on the record

- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (contrast).** It values each label only under the present,
  fixed test distribution. That is the special case where present and
  future valuation coincide, which holds by construction in pool-based
  learning with a fixed test set.
- **[CLAIM-756](../claims.d/CLAIM-756.md) (contrast).** It represents the myopic valuation [CLAIM-756](../claims.d/CLAIM-756.md)
  argues against, and is not evidence either way.
- **[CLAIM-1580](../claims.d/CLAIM-1580.md) (background).** A learned, transferable model of an
  acquisition's consequence, conditioned on the learner's state. What it
  predicts is a scalar change on a fixed question set, not a moving
  distribution.
- **[THEORY-2045](../theory.d/THEORY-2045.md), [LIT-2799](../literature.d/LIT-2799.md) (supports).** It restates Settles's caveats with
  evidence of its own: uncertainty sampling fails under class imbalance and
  on XOR-like tasks. Its iterative variant answers the selection-bias caveat.
- **Neighbours found on recheck.** [CLAIM-754](../claims.d/CLAIM-754.md) (the change measured is on the
  operational frontier only), [CLAIM-758](../claims.d/CLAIM-758.md), [THEORY-1260](../theory.d/THEORY-1260.md) and [THEORY-1249](../theory.d/THEORY-1249.md) (a
  rival to the premise that a policy can be competent without an extractable
  model).

## Limitations

- The predictor's accuracy is never reported. All evidence is the policy's.
- The transfer premise is asserted.
- Greedy and single-step.
- Binary classification only. Robustness to classifier type rests on one
  synthetic test.
- It is not compared with a directly learned policy, though one is cited.
