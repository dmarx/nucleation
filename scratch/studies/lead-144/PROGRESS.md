# PROGRESS: LEAD-144

- Lead: LEAD-144 (advances QUESTION-276, CLAIM-1175; operationalized in CASE-165, CASE-337)
- Branch (run of 2026-11-22): claude/lead-144-ibp-null — done, filed CASE-337, CLAIM-910.
- Branch (run of 2026-12-09): claude/lead-144-joint-state-space
- Task of the 2026-12-09 run: the remainder the lead's note of 2026-11-22
  calls most likely to defeat CLAIM-910: a joint state-space fit with the
  beta-Bernoulli features as persistent latent drivers beside the
  communication graph, scored on the same held-out pulses and cuts, in the
  same three worlds, against the models already run. Not the nonlinear
  simulator nor CASE-165's dynamic parts.

## Done (2026-11-22 run)

- study.py, test_study.py, summarize.py, results.jsonl, summary.txt;
  CASE-337, CLAIM-910 and dated notes.

## Done (2026-12-09 run)

- Read skill, lead, CASE-337, CLAIM-910, QUESTION-276 head, study code.

## Next

- Write joint.py (joint state-space fit: x_{t+1} = A x_t + Lam f_{t+1} + e,
  f AR(1) latent, A on graph, allocation under beta-Bernoulli prior),
  tests, run 8 seeds x 3 worlds, summarize, file CASE + CLAIM alternatives,
  dated notes.

## Choices (2026-11-22 run)

- Linear-Gaussian worlds, N = 24, 6 overlapping groups, T = 600 days.
  Communication only; the authorization layer is left out (scope).
- Null matched: the driver gain is tuned so within-group correlation equals
  the coupled world's.
- Feature allocation static over the window; activations AR(1).
- Two intervention readings of the features, 'exo' and 'con'.
- Seed 5 dropped by a stationarity rule, applied in summarize.py.
