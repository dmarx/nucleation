---
status: Read
paper: 'LIT-tmpsnvdh'
title: 'Foster et al. — a design policy trained on total information gain can be non-myopic, over the beliefs of a fixed learner'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/2103.02438,
    version 2 (11 June 2021), whose header reads "Proceedings of the 38th
    International Conference on Machine Learning, PMLR 139, 2021", fetched
    2026-12-04 with no obstacle: abstract, §§1–7 in full, and from
    Appendix A the proof of Theorem 1, the assumption behind Theorem 2 and
    the induction behind Theorem 3; Appendices B–D skipped. The PMLR page
    was not tried. The filer rechecked the quotations below against the
    extracted text.
date: '2026-12-04'
summary: >-
  Total EIG of a T-step experiment is a function of the design policy and
  equals I(θ; h_T); a permutation-invariant network trained on the sPCE
  lower bound under a fixed model and prior proposes each design in
  milliseconds, beats random, fixed and myopic baselines, and in one two-
  step example chooses a first design that is worse alone and better in
  total.
---
<!-- inactive-ok-file: CLAIM-756 THEORY-2261 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpszy4f: Foster et al. — a design policy trained on total information gain can be non-myopic, over the beliefs of a fixed learner

## Contribution

The policy becomes the object of design. Its objective is total EIG, which
is trained through contrastive bounds (sPCE below, sNMC above). The
architecture respects the order-invariance of the problem.

## Key results

- **Myopia (§3).** The conventional iterative policy "fails to account for
  future decision making: some designs may allow better future design
  decisions than others".
- **Theorem 1 (§3).** Total EIG equals E[log p(h_T|θ,π) − log p(h_T|π)], and
  "is a function of the policy, not the designs themselves".
- **Theorem 3 (§4.3).** EIG is unchanged under permutation of the history.
  In the proof, permuted histories give the same posterior, so the optimal
  policy depends on the history only through the posterior.
- **The one direct test of non-myopia (§7, Fig. 4).** With T = 2 in one
  dimension, the learned policy's first design, at about −0.4, is worse alone
  and better in total than the exact myopic design. The authors write that
  "the policy learnt by DAD has the potential to be non-myopic".
- **Results.** On location finding, temporal discounting and a death process,
  DAD beats random, fixed and myopic iterative baselines on total EIG
  (Tables 1, 3, 4). The authors offer posterior-approximation error and
  non-myopia as the two reasons, without separating them.
- **Limitations stated (§7).** "it requires the likelihood model to be
  explicit". Experiments must also be conditionally independent given θ,
  and designs continuous.

## Assumptions

The model, prior, likelihood, target θ and horizon are fixed. Inference is
Bayesian. The utility is information about θ, with no design cost and no
reward. The likelihood ratio is bounded, for sPCE to converge.

## Concepts

Design policy; total EIG; myopic against non-myopic; amortized design;
contrastive bounds; permutation-invariant pooling of the history.

## Bearing on the record

- **[CLAIM-572](../claims.d/CLAIM-572.md) (parallel; does not support).** Another case of a per-step
  rule missing the optimum of a total. There is no shared observe-and-act
  budget and no stopping decision.
- **[THEORY-2261](../theory.d/THEORY-2261.md) (contrast).** DAD acts on an information state alone. It is
  dual control with the control half removed.
- **[THEORY-956](../theory.d/THEORY-956.md), [LIT-1525](../literature.d/LIT-1525.md) (background; qualifies by scope).** In nonlinear
  models, adaptive policies beat the best static design, which is
  consistent with [THEORY-956](../theory.d/THEORY-956.md)'s linear-Gaussian scope.
- **[CLAIM-756](../claims.d/CLAIM-756.md) (weak partial instance).** The first design is valued partly by
  its effect on how informative later designs are. That effect works only
  through what is known; nothing in it changes the learner or a later cost.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (background).** A non-myopic, policy-level alternative to
  greedy selection.

## Limitations

- Non-myopia is shown for a learned policy only in the two-step toy, and
  there is no bound on the amortization gap.
- The sPCE integrand is capped at log(L+1).
- Results are expectations under the assumed model; misspecification is not
  studied.
- The horizon is fixed in training.
