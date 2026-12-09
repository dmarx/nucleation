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
- joint.py (Kalman/FFBS, joint Gibbs, three chains), hook in study.run_item
  (joint_iters > 0 adds arms J and J-avg on a separate generator; the old
  arms reproduce results.jsonl exactly, checked on seed 0 in each world),
  test_joint.py (4 tests pass).
- Main run launched: `study.py results_joint.jsonl 8 <world> 300`, one
  process per world (about 60 s per item alone).

- Main run done: results_joint.jsonl (8 seeds x 3 worlds), summary_joint.txt.
- Long-run supplement done: results_long.jsonl (T = 2400, seeds 0-4, three
  worlds), summary_long.txt.
- Filed CASE-tmpp4s8z (executed-study), CLAIM-tmpkngzj (Proposed, thesis,
  empirical; three readings for CLAIM-910 as alternatives), dated notes on
  LEAD-144, CLAIM-910, CASE-337, QUESTION-276; changelog fragment lead-144.md;
  README section.

## Next

- Report (no pull request; the lead opens it).

## Choices (2026-12-09 run)

- Model: x_{t+1} = A x_t + Lam s_t + e, s_t = Phi s_{t-1} + eta (unit
  innovations), A on graph+self, Lam = B o W under the same finite
  beta-Bernoulli prior (K = 16, alpha = 3), phi ~ U(0, 0.99). Well
  specified in all three worlds.
- Intervention semantics are the model's own (drivers autonomous): pulse
  through A; cut zeroes A within the group.
- Chains started with no features never open one (single-site moves), so
  three data-driven starts: graph-first, self-first, features-first (A held
  diagonal for the first quarter). Best-likelihood sample over chains (J),
  and posterior mean over that chain's thinned second half (J-avg).
- Separate generator per item (10000 + seed) so old arms are unchanged.

## Choices (2026-11-22 run)

- Linear-Gaussian worlds, N = 24, 6 overlapping groups, T = 600 days.
  Communication only; the authorization layer is left out (scope).
- Null matched: the driver gain is tuned so within-group correlation equals
  the coupled world's.
- Feature allocation static over the window; activations AR(1).
- Two intervention readings of the features, 'exo' and 'con'.
- Seed 5 dropped by a stationarity rule, applied in summarize.py.
