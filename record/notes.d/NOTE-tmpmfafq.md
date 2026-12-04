---
status: Read
paper: 'LIT-tmpeqav2'
title: 'Shmueli — explanatory and predictive modelling differ at every step, and the wrong model can predict better'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1101.0891v1, the
    publisher's reprint ("differs from the original in pagination and
    typographic detail"), 23 pp., fetched 2026-12-04 with no obstacle:
    abstract, §§1–4 and the Appendix in full, references skimmed; Project
    Euclid not fetched; discussion pieces not sought. Pages are the
    reprint's. The filer rechecked the quotations below against the
    extracted text, whose two-column layout interleaves some lines.
    The reader's running notes stayed in the scratchpad: no reader branch
    was pushed, because this environment refuses deleting remote branches.
date: '2026-12-04'
summary: >-
  A position paper: explanatory modelling (testing causal hypotheses
  about constructs, usually with association models fitted to
  observational data, "the theory itself provides the causality") and
  predictive modelling (predicting new observations) differ in four
  aspects and at every modelling step; explanatory power does not imply
  predictive power; a misspecified regression can predict better
  (appendix). No interventions, do-operator or identification.
---
<!-- inactive-ok-file: ARG-tmps117h CLAIM-tmpfrow0 THEORY-537 — Proposed, Rejected or new; entries this filing cites as open -->

# NOTE-tmpmfafq: Shmueli — explanatory and predictive modelling differ at every step, and the wrong model can predict better

## Contribution

Carries the philosophers' distinction between explaining and predicting
into each step of statistical practice: design, collection, preparation,
exploration, choice of variables and methods, validation, evaluation,
use. It argues that conflating them costs both explanation and prediction.

## Key results

- **The target misconception (abstract, p. 1):** "the assumption that
  models with high explanatory power are inherently of high predictive
  power".
- **Definitions (§1.1, p. 2):** "I define explaining as causal explanation
  and explanatory modeling as the use of statistical models for testing
  causal explanations."
- **Four aspects (§1.5, pp. 5–6):** in predictive modelling f captures
  association; predictive modelling trades bias against variance, so "the
  'wrong' model can sometimes predict better than the correct one".
- **Appendix (p. 20):** with a correctly specified linear model, leaving
  out q predictors lowers expected prediction error when
  qσ² > β₂′X₂′(I − H₁)X₂β₂ (noisy data, small or correlated omitted
  effects, small samples). Quoting Hagerty and Srinivasan: concluding that
  a more predictive model is "truer" "is not a valid inference".
- **Fit (§2.6.2, p. 12):** R² and F "would indicate the level of
  association, but not causation".
- **Endogeneity (§§2.4, 3.2):** the number of bids is left out of the
  explanatory auction model because "it is endogenously determined by the
  bidders' choices", yet it is useful for prediction.
- **Prediction serves theory (§1.4, p. 4):** "Predictive power assessment
  offers a straightforward way to compare competing theories."
- **Two dimensions (§4.2):** explanatory power and predictive accuracy
  "are different qualities; a model will possess some level of each".

## Assumptions

Constructs operationalized as measured variables; prediction of new
observations from the same setting under squared loss; in the appendix,
a correctly specified linear model. The picture of practice rests on
the author's experience and one literature count.

## Concepts

Explanatory, predictive and descriptive modelling; explanatory power;
predictive power; construct and operationalization; expected prediction
error as noise plus squared bias plus variance; availability of a
predictor at prediction time; endogeneity.

## Bearing on the record

- **[CLAIM-tmpfrow0](../claims.d/CLAIM-tmpfrow0.md).** Background, for its first half only: observed
  regularities serve a forecast without certifying a causal model. The
  paper is silent on its second half, since it never treats prediction
  under intervention. The support A claimed from it is assessed in
  [ARG-tmps117h](../arguments.d/ARG-tmps117h.md).
- **[THEORY-1290](../theory.d/THEORY-1290.md).** Corroborates its point from statistical method: fit
  does not choose the true model, and better prediction does not show
  truth.
- **[THEORY-419](../theory.d/THEORY-419.md), [THEORY-1146](../theory.d/THEORY-1146.md).** No formal bearing; the paper uses no
  structural model. The endogeneity example illustrates informally that a
  regression slope can differ from a structural coefficient.
- **[CLAIM-1580](../claims.d/CLAIM-1580.md), [QUESTION-558](../questions.d/QUESTION-558.md).** A caution: "low error" carries causal
  content only if it says whether it is forecast error or interventional
  error. [CLAIM-tmpfrow0](../claims.d/CLAIM-tmpfrow0.md) says which.
- **The reader's inference, not the paper's.** In the appendix the
  underspecified model's coefficient on x₁ absorbs x₂'s effect through
  their correlation. If x₂ is causal, that model mispredicts an
  intervention setting x₁ alone while predicting observations better. So
  the paper's own example is one of better observational prediction with
  worse interventional prediction.
- **Neighbours found in the recheck:** [CLAIM-334](../claims.d/CLAIM-334.md) (downward Granger
  causation is not intervention), [THEORY-704](../theory.d/THEORY-704.md), [THEORY-537](../theory.d/THEORY-537.md), [CLAIM-154](../claims.d/CLAIM-154.md).

## Limitations

- Argued from examples; the one formal result is borrowed and holds for
  a linear model under squared loss at one point.
- The bias–variance effect is finite-sample: with enough data the
  correct model wins.
- "Explanatory" is defined by intent, not by causal validity.
- The endorsement of predictive power for comparing theories sits
  unreconciled beside the "not truer" quotation.
