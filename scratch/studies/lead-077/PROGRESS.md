# LEAD-077 progress

- Lead: LEAD-077
- Branch: claude/lead-077-denoisers-router
- Task: build CASE-158's design in numpy (frozen low-rank specialist
  denoisers proposing for one shared latent per step, spatial grants), with
  audited governance against a contextual router matched on audit delay
  (next episode only) and audit cost; fixed and conformity arms; then one
  arm per QUESTION-271 failure (cycles, no common scale, capture, bandit
  feedback) plus a continued-training arm. Scoped to about an hour of CPU,
  core arms first. File a CASE (executed-study), a CLAIM if warranted,
  dated notes on CASE-158, QUESTION-271, the entries LEAD-077 advances, and
  LEAD-077.

## Done

- Read the lead, CASE-158, QUESTION-271, CLAIM-467 and the other advanced
  entries' summaries; docs/record.md's CASE fields.
- model.py, study.py, analyze.py, test_model.py (9 tests pass), README.md.
- Grid launched 13:02 UTC: 7 arms x 3 gate temperatures x 12 seeds, one
  JSONL line per (arm, tau, seed) in results/runs.jsonl; resumable.

- Grid complete: 288 items (8 arms x 3 tau x 12 seeds), results/runs.jsonl
  (curves stripped to stay under 1 MB), results/summary.md. Two runs were
  killed by a signal from outside (exit 144) and resumed from the file.

## Headline

- Full information: governance beats the contextual router at tau 0.03 and
  0.1 (12/12, 11/12) but loses at tau 0.3 (1/12), the best pre-reversal tau
  for both; a router seeing only the region id beats governance 0/12 at
  every tau. Governance's edge was the contextual router's noisy per-item
  gate, not anything governance uses.
- Cycles: router 12/12 (per-item routing). Capture 80%: router 12/12 at
  every tau. Scale: governance (self-standardized) beats a raw router 12/12
  but ties a router given the same standardization (6/12). Bandit: naive
  governance loses; with a 10% audit floor at tau 0.3 it beats the router
  with the same floor 12/12, but not the router without one. Training: as
  full, no entrenchment of either.

## Choices made

- Router = per-specialist linear score predictor (ridge, forgetting 0.7) on
  region id + each specialist's captured energy of the noisy patch; gate
  softmax(-predicted score). Same audit records, same delay (next episode),
  same probe count (cost) as governance.
- Gate temperature swept for both (0.03, 0.1, 0.3) so neither is compared
  at a setting tuned for the other; also each at its best pre-reversal tau.
- Cycles arm: duel-only audits on an environment whose pairwise wins cycle
  (tested). Scale arm: governance standardizes each member against its own
  history; controls governance_raw and router_std. Bandit: one specialist
  audited per probe, drawn from the allocator's own allocation; _explore
  variants with a 10% audit floor. Capture: 50% and 80% of probe slots
  curated by the incumbent (filtered from 16, entered twice).
- Not run: CASE-158's grant-reset counterfactual (out of the core arms).

- Filed CASE-tmpkghqb (executed-study), CLAIM-tmpdmn0v (thesis, empirical,
  with two readings of CLAIM-467's defeat condition for the owner), dated
  notes of 2026-11-22 on CASE-158, QUESTION-271, CLAIM-467, CLAIM-277,
  CLAIM-342, CLAIM-286, QUESTION-264, QUESTION-089, LEAD-077; changelog
  fragment record/changelog.d/lead-077.md.

## Next

- Report to the lead. No pull request (the lead opens it).

# Second run: LEAD-077's remainder and LEAD-350 (2026-12-09)

- Leads: LEAD-077 (remainder of its note of 2026-11-22) and LEAD-350, run as
  one study.
- Branch: claude/lead-077-350-router-governance (from origin/staging).
- Task: (1) LEAD-077's remainder: governance whose procedure is alpha-Rank or
  Nash averaging under cycles and duplication; unknown or zero audit
  propensities; an entrenchment arm with training rate and capacity swept;
  CASE-158's grant-reset counterfactual. (2) LEAD-350: matched routing and
  governance where evaluation is incomplete, endogenous or contested, scored
  on independently specified criteria (held-out truth), router matched on
  information, delay and cost. File results; dated notes on both leads; no
  status or stage change; alternatives for CLAIM-467 / CLAIM-1754 readings.
- Checked before building: no filing after 2026-11-22 on CLAIM-467,
  CLAIM-906, CLAIM-1754, CASE-158 or QUESTION-271 does any of this.

## Done (second run)

- model2.py (Nash averaging, alpha-Rank, weighted governance/router, roster
  with clones and a Goodhart member, pick agreement), study2.py (arms below),
  test_model2.py (12 tests pass; test_model.py's 9 still pass).
- Smoke: every arm family runs, 1 to 5 s per item.

## Choices made (second run)

- Gate temperature 0.1 and 0.3 (0.03 dropped: neither does best there in
  CASE-338); training arms first at 0.3 only, then rerun at both with
  slow-forgetting routers (0.9). 12 seeds (8 in the _each arms).
- Nash averaging: governance's grants move toward the maximum-entropy Nash
  mixture of the per-region win-probability meta-game (not toward softmax of
  the Nash ratings, which give clones equal shares each). alpha-Rank: single
  population, alpha 5, Moran population 50; grants toward its stationary
  distribution. Duplication: three clones of specialist 0 on the roster.
- Unknown propensities: each audited score observed with a probability that
  falls with the score (self-selected reports), selectivity 0, 1, 2, 4 by
  specialist, floor 0.02; nobody knows it; `_ipw` variants are given it (a
  reference). Zero propensities: each specialist audited only in its home
  region.
- Entrenchment: rate 0.05/0.2/0.5, capacity (operator rank) 4/8, content
  after the reversal either the next type (as CASE-338) or a new type no one
  was trained on.
- Grant reset: grants to uniform, competence estimates kept, at the reversal
  (episode 42) and mid-window (63); in training arms at 63, with whether
  each region's top member returns.
- LEAD-350: 8 audit slots per region and episode, 2 scored independently
  (truth, all coordinates), 6 by the regime's degraded evaluator: incomplete
  (half the coordinates; a Goodhart member exact on them, zero elsewhere),
  endogenous (target 0.3 truth + 0.7 the system's own combined output),
  contested (evaluator funded in proportion to the allocation, deflating its
  own member x0.5, others x1.5). Governing organization = meta-evaluation
  (trust in the degraded evaluator = EMA of the chance it picks the
  independent evaluator's best), challenge (the 2 independent scorings go to
  the probes the incumbent's margin most depends on), revision (trust below
  0.7 revises the criterion: all coordinates / truth weight 0.7 /
  recusal). Each procedure is given to governance and to routers alike;
  gold-only and naive variants; routers contextual and region-only.
  Criteria: held-out MSE (all coordinates) and worst-region MSE.

- Added after first results: scarce independent audits (1 slot per region
  every 4th episode); per-procedure matched check (_each arms). Results
  committed gzipped (runs2.jsonl.gz) to stay under 1 MB; earlier WIP
  commits on the branch carry an uncompressed copy of up to 2 MB.

## Done (second run, continued)

- Grid complete: 648 items, about an hour of CPU; results/summary2.md;
  clone_check.py (Nash invariance fails with estimated payoffs).
- Filed CASE-tmpud1z9 (executed-study); CLAIM-tmp099ie (LEAD-077 finding),
  CLAIM-tmpsq8sd (LEAD-350 finding); alternatives CLAIM-tmpt72ic /
  CLAIM-tmpn9ku2 (CLAIM-467 defeat met / not met) and CLAIM-tmps8bnc /
  CLAIM-tmp1xfnm (CLAIM-1754 supported / defeated). Bare codes, excuses
  checked by script, frontmatter/title/H1 checked.
- Dated notes of 2026-12-09 on LEAD-077, LEAD-350, CLAIM-467, CLAIM-906,
  CLAIM-1754, CASE-158, CASE-338, QUESTION-271. Changelog fragment
  record/changelog.d/lead-077-350.md.

## Next (second run)

- Report to the lead. No pull request (the lead opens it).
