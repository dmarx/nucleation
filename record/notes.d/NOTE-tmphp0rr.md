---
status: Read
paper: 'LIT-tmpel952'
title: 'Bachman, Sordoni and Trischler — an acquisition policy meta-learned across tasks by reinforcement, with no model of the learner''s change'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1708.00088,
    arXiv v1 of 31 July 2017, in full (§§1–5, Table 1, Figures 1–4,
    Algorithm 1, references), fetched 2026-12-04 with no obstacle, and
    compared with the publisher's open PDF at
    https://proceedings.mlr.press/v70/bachman17a/bachman17a.pdf (ICML
    2017, PMLR 70, pp. 301–310), which matches except one abstract phrase;
    the supplement URL returned an HTML page, not a PDF. LIT-1709, which a
    search for the surname matched, is an unrelated social-psychology
    paper. The filer rechecked the quotations below against the extracted
    text.
date: '2026-12-04'
summary: >-
  Meta-learns pool-based active learning: a Matching-Network predictor and
  an LSTM controller select one item per step by a softmax over gated
  controller-item and item-item similarity features, trained by policy
  gradient (GAE) on held-out prediction summed over steps; nearly matches
  a balanced labelled set on Omniglot, where a diversity heuristic does as
  well, and beats fixed heuristics on cold-start MovieLens.
---
<!-- inactive-ok-file: THEORY-2045 THEORY-2025 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmphp0rr: Bachman, Sordoni and Trischler — an acquisition policy meta-learned across tasks by reinforcement, with no model of the learner's change

## Contribution

An early demonstration that a selection rule can be learned end to end
from experience on related tasks, jointly with the representation and the
predictor.

## Key results

- **Aim (§1).** "We propose moving away from engineered selection
  heuristics towards learning active learning algorithms end-to-end via
  metalearning."
- **Objective (§3.1).** The reward is held-out prediction quality at every
  step: "We maximize reward at each step in order to promote anytime
  behaviour."
- **Selection (§3.2.4).** Selection is "a gated, linear combination of
  features which measure controller-item similarity and item-item
  similarity".
- **Omniglot (§4.1, Table 1).** The policy nearly matches a class-balanced
  Matching Network. The Min-Max-Cos diversity heuristic equals or beats it
  in five of six cells; the authors write "Active MN and Min-Max-Cos perform
  similarly".
- **Transfer (§4.1, Fig. 3).** Policies trained for 10-way classification
  generalize to 20-way.
- **MovieLens (§4.2.3).** After 10 ratings, RMSE improves 2.5% on the best
  baseline. The gap shrinks as labels accumulate.

## Assumptions

A distribution of related tasks, with test episodes drawn from it.
Full support-set labels at meta-training time. Uniform label cost and a
fixed budget. A nonparametric predictor whose parameters do not change at
test time.

## Concepts

Meta active learning; pool-based against stream-based selection; anytime
active learning; controller state; policy gradient with GAE; cold start.

## Bearing on the record

- **[CLAIM-1580](../claims.d/CLAIM-1580.md) (contrast, by illustration).** A strong acquisition policy
  learned without any model of how acquisition changes the learner. It
  illustrates the exchange's point that a good acquirer need not hold the
  model [CLAIM-1580](../claims.d/CLAIM-1580.md) calls intelligence. It does not test the claim.
- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (background, weak).** Reward summed over steps credits
  acquisitions for later effects within an episode. Nothing in it separates
  present from post-acquisition distributions.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (supports modestly).** The learned rule does no better than a
  simple heuristic on Omniglot. It gains where tasks are personalized.
- **[LIT-2014](../literature.d/LIT-2014.md) (contrast).** Jiang and Lucas transfer an explicit overhypothesis
  and select by information gain: model-based selection. This paper transfers
  a policy with no explicit model. The two sit at opposite ends of the
  exchange's two approaches.
- **Neighbours found on recheck.** [LIT-2816](../literature.d/LIT-2816.md) (MAML) and [THEORY-2025](../theory.d/THEORY-2025.md) (feature
  reuse rather than adaptation).

## Limitations

- An oracle imitation hint is announced but not described, so how much of
  the policy is imitation cannot be told.
- Its claim to adapt heuristics intelligently is undercut by the heuristic
  baseline.
- Transfer is shown only within the task distribution.
- MovieLens results are three seeds, without intervals.
- There is no comparison with model-based acquisition.
