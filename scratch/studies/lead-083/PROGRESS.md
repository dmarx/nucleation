# PROGRESS: LEAD-083

## Run of 2026-12-09 (three arms, pre-registered)

Branch: claude/lead-083-three-arms (cut from
origin/claude/simulation-preregistration, pull request dmarx/nucleation#1086,
which carries the pre-registration and the claims it tests).

### Task as understood

Run CASE-tmpxzjhu exactly as written (reviewed by the owner on 2026-12-09):
three arms (absolute necessity, CLAIM-157's necessity half read with
CLAIM-154's threshold; relative necessity, CLAIM-tmplvfgm; sufficiency,
CLAIM-tmpktvg0), with noise levels set by a pilot that reads only the
cluster's locked count and the kink's wander. File one executed-study CASE
(variant_of CASE-334), dated notes on LEAD-083, CASE-tmpxzjhu,
CLAIM-tmplvfgm, CLAIM-tmpktvg0 and QUESTION-218, and a changelog fragment.
No status changes.

### Choices the pre-registration leaves open (fixed before any run)

Stated here before the pilot or the main run was started, so before any
outcome statistic was seen.

1. **Integration.** Euler–Maruyama, dx = f dt + sqrt(2D) dW on each
   member ("strength D", one convention for every model, the kink
   included: the noise is per site, not scaled by 1/h). dt = 0.01 for
   the oscillator models and the diffusive block; dt = 0.2 h² for the
   kink (study.py's step). The regression uses every step (sample
   interval = dt), so the increment's drift is the Euler drift.
2. **Transient.** Oscillators: 300 time units from seeded uniform phases,
   with the same noise, then the 200-unit window. Kink: from the relaxed
   noise-free kink centred between sites (study.py's ground), 20 time
   units of noise, then the window. Diffusive block: from zero, 20 time
   units, then the window.
3. **Locked.** An oscillator is locked if its phase relative to the
   population's order-parameter phase ψ changes by less than π over the
   window (no net half-slip): |Δ(θᵢ − ψ)| < π. The cluster (the form) is
   the locked set of the seed's noisy run.
4. **State for the regression.** Oscillators: each unwrapped phase minus
   its own mean-frequency trend; the kink: the site values φᵢ; diffusive
   block: xᵢ. Each member's increment/dt is regressed on all members'
   states (own included) plus an intercept, by least squares. Â is the
   estimated generator; W = Â off its diagonal; the block test is
   study.py's (δ = gap between the two slowest eigenvalues, by real part,
   of Â[G,G]; ε = larger spectral norm of Â[G,H], Â[H,G]).
5. **Posterior covariance and σ².** Row i of Â has covariance sᵢ² C with
   sᵢ² the residual variance (dof n − N − 1) and C the inverse of the
   centred XᵀX; rows independent. σ² by the delta method (left/right
   eigenvectors for the eigenvalue derivatives, top singular vectors for
   the norm). The parametric bootstrap draws Â* = Â + diag(s) Z Lᵀ
   (L = chol C), 200 draws. **The verdict uses the delta-method σ²**, as
   the pre-registration says ρ̂'s variance "follows by the delta method";
   the bootstrap is reported as the check, with the ratio of the two.
6. **τ when s² ≤ σ².** τ = sqrt(max(ln(s²/σ²), 0)): where the data add no
   information the Occam cost is taken as zero, so ρ̂ > 0 clears. "Clears"
   is ρ̂ > τ(10 s²), "fails" is ρ̂ ≤ τ(s²/10) (τ is monotone in s²).
7. **Per-seed joint counting.** "κ ≥ 0.5 and verdict X in at least 10 of
   12 seeds" counts the seeds where both hold, at each noise level.
8. **Kink groups.** The kink's group at length L is the L/h sites
   centred on the kink's mean position over the window (no maximisation
   over position, since the null groups are not maximised either). Its
   null is every contiguous L/h-site segment all of whose sites lie more
   than 5 units from that position (CASE-334's "far" vacuum). The kink at
   6 and at 12 units are two form instances: for defeat, either suffices
   (the pre-registration's "at either segment length"); for support, both
   are needed. Decisions on the kink use h = 0.25 (arm 1 names it; arm 2
   is read the same way); h = 1 and 0.5 are reported, deciding nothing.
   The maximum over segments containing the kink is reported as
   exploratory.
9. **κ under noise.** Common random numbers: the loaded ("free") run
   reuses the base run's noise; the loaded members are held at their base
   trajectory plus the load; "frozen" is the base trajectory with the
   loaded members displaced. Oscillators: 5 form members (seeded draw),
   +0.8 rad, T = form coherence averaged over the second half of the
   200-unit window. Kink: the site nearest the kink's centre at the start
   of the window, ±0.3, κ the mean over both signs, run for 50 time
   units, T = minus the distance to tanh((x − X)/√2) averaged over
   snapshots at t = 40, 41, ..., 50. Diffusive block: one member +1.0,
   50 time units, T = −|block mean − unloaded block mean| averaged over
   [25, 50].
10. **Natural frequencies.** Cluster and negative control: N(0, 1) per
    seed (the same draw at every noise level; noise depends on seed and
    level). Two-block control and one-way drive: 0.5·N(0, 1) ∓ 1.5 per
    seed, CASE-334's scale with random draws for its quantiles.
11. **One-way drive.** N = 40: two units of 20 (centred ∓1.5), each of
    10 drivers coupled among themselves and 10 driven coupled among
    themselves and receiving from each driver, with no return coupling.
    Pairwise coupling 0.2 (= 2/10, so each sub-group's total coupling, 2,
    matches the two-block control's 50 × 4/100); across units 0.1/N =
    0.0025 (total across input 0.05, as in the control). The form is
    unit 1. Only "clears" is read (arm 1's control needs no κ).
12. **Diffusive block.** N = 40: the block of 20 and 20 outside units,
    pairwise diffusive coupling 4/N = 0.1 inside the block, 0.1/N =
    0.0025 between block and outside, and (left open by the design) 4/N
    among the outside units, mirroring the two-block control.
    ẋᵢ = Σⱼ cᵢⱼ (xⱼ − xᵢ) + noise, no other term.
13. **Negative control.** K = 0.5, N = 200, the 156 oscillators whose
    natural frequencies are nearest the population median. Its null:
    2000 random groups of 156.
14. **Noise levels (pilot).** Pilot seeds 1001–1004 (not main seeds).
    Grid D = 1e-4 · 2^k, k = 0..12. Cluster pilot on CASE-334's
    quantile population (noise-free count 156): locked count under noise
    in [141, 156] (90%–100%) in all 4 pilot seeds. Kink pilot: max over
    the window of |X(t) − X(0)| < 2 at h = 1, 0.5 and 0.25 in all 4
    pilot seeds, X = −(h/2)Σφ (tau.py's estimator), read every 0.5
    time units (tau.py's sample interval). D_max = the largest
    grid value passing; levels D_max, D_max/4, D_max/16. One set of
    levels for the oscillator models, the negative control, the one-way
    drive and the diffusive block (from the cluster criterion), one for
    the kink at all three spacings (from the wander criterion).
15. **Main seeds** 1–12; rng = default_rng([model, seed, level]) for
    noise, default_rng([model, seed]) for frequencies.

### Deviations found during the run

1. **δ̂ = 0 crashed 40 of 288 items** (ZeroDivisionError: 11 cluster, 26
   negative-control, 3 block-control items). In those the two slowest
   eigenvalues of the estimated Â[G,G] were a complex-conjugate pair, so
   δ̂ = 0 under study.py's definition (real parts, a pair counted as two),
   ρ̂ = 0, the delta-method gradient vanishes and σ² = 0. The fix sets
   τ = ∞ when σ² = 0. It cannot move a verdict: ρ̂ = 0 is "fails" under
   any τ ≥ 0 and is never above a null's 99th percentile. The errored
   items were rerun unchanged (same seeds; the first lines stay in
   arms_results.jsonl and the later line for a key is the one read).
   The definition of δ was not changed. Seen after the first outcome
   statistics; it decides no verdict.

### Done

- Read the skill (from this branch), CASE-tmpxzjhu with its Review,
  CLAIM-tmplvfgm, CLAIM-tmpktvg0, CLAIM-157, CLAIM-154, CLAIM-167,
  CLAIM-904, CASE-334, ADR-tmpzir9r, LEAD-083, study.py and tau.py.

- arms.py and test_arms.py written; 9 tests pass. Pace (one core): a
  cluster item about 20 s (the 2000-group null dominates), kink items
  under 5 s; the main run is about 30 CPU-minutes.

- **Pilot done** (arms_pilot.jsonl, arms_levels.json; it read only the
  locked count and the wander). Oscillator levels D = 0.0128, 0.0032,
  0.0008 (locked count of the quantile population at 0.0128: 144–147 of
  156; at 0.0256 one seed had 135, below 141). Kink levels D = 0.0008,
  0.0002, 0.00005 (at 0.0016 one h = 1 seed wandered 2.83). D_max/16 lay
  below the grid for the kink and was piloted separately; every level
  used meets both criteria in all four pilot seeds.

- **Main run done**: 288 items (8 models × 12 seeds × 3 levels),
  arms_results.jsonl; verdicts in arms_summary.txt. About 12 minutes on
  4 cores, plus 2 for the rerun of the 40 errored items.
- Verdicts under the pre-registered rules: every arm is **inconclusive**,
  because a positive control failed in each. Arm 1: the two-block control
  clears in 1, 0 and 0 seeds of 12 and the one-way drive in 0, 0, 0
  (though the block compensates, 12/12). Arm 2: the block is separated in
  11, 11 and 4. Arm 3: its control is arm 1's block. The defeat condition
  of arm 1 is met for the cluster and the kink at h = 0.25, and the
  diffusive block is a counterexample in only 4, 2, 2 seeds; neither
  decides anything, the controls having failed. Cause, read after the
  fact: estimation noise inflates ε̂ on the oscillator models (block
  control ε̂ about 2.6 to 5 against a true 0.05).

- Filed: CASE-tmp762d6 (executed-study, documented, variant_of
  CASE-334); dated notes on LEAD-083, CASE-tmpxzjhu, CLAIM-tmplvfgm,
  CLAIM-tmpktvg0, QUESTION-218; changelog fragment
  record/changelog.d/lead-083-three-arms.md. No new claim: no verdict
  says anything the existing claims do not. No status changed.

### Next

- Report to the caller. Nothing else on this branch.

## Earlier run (2026-11-22, branch claude/lead-083-closed-mode)

See CASE-334; study.py, test_study.py, results.jsonl, summarize.py.
