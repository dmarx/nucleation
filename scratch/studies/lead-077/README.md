# LEAD-077: CASE-158's denoisers against a matched router, one arm per failure

The study behind the CASE filed for LEAD-077. CASE-158's design, built in
numpy: specialist denoisers with frozen low-rank operators propose for one
shared latent at each of five scheduler steps; an allocation combines their
proposals per region; the content each region needs changes halfway through
(episode 42 of 84). Held-out truth scores every arm.

## Model (`model.py`)

- **Content**: 4 types, each a rank-4 Gaussian in a 16-dimensional patch;
  4 regions; region r holds type r, then type r+1 after the reversal.
- **Specialists**: specialist k's operator is the rank-4 eigenbasis of type
  k's training covariance with Wiener shrinkage, fitted beforehand and
  frozen (except in the training arm).
- **Chain**: noise σ = 1 → 0.1 in five deterministic (DDIM-like) steps;
  at each step every specialist proposes and the allocation combines.
- **Audits**: 8 probes per region per episode, held-out patches with known
  injected noise at a random σ of the schedule; a probe's record is each
  specialist's one-step squared error. Audits of episode e are usable from
  episode e+1 only, by governance and router alike, and both consume the
  same number of probes (same audit cost: 8 × 4 × 84 = 2688 per run).
- **Allocators**: fixed (uniform); oracle (the right specialist per region,
  a floor); governance (EMA, α = 0.3, of audited competence per region and
  specialist; grants move with inertia η = 0.3 toward softmax of minus
  competence at temperature τ); conformity (the same update, scored by each
  proposal's distance from the episode's own combined proposal, no audit);
  router (per-specialist linear score predictor on region id, each
  specialist's captured energy of the noisy patch, their products and σ²,
  refitted by ridge with forgetting 0.7 per episode on the same audit
  records; gate softmax of minus predicted score at the same τ, per item and
  step).

## Arms (`study.py`), each applied to governance and router alike

| arm | failure (QUESTION-271) | what changes |
|---|---|---|
| full | none | every proposal probed, independent probes |
| bandit | 4, bandit feedback | each probe audits one specialist, drawn from the allocator's own allocation; `_explore` variants put a 10% floor on auditing |
| capture50, capture80 | 3, capture | that share of probe slots is chosen by the region's incumbent (the allocator's own top specialist) from 16 candidates, as the one most favourable to it, and entered twice |
| scale | 2, no common scale | specialist k's score is reported as a_k · mse^γ_k (a = 0.1, 0.46, 2.15, 10; γ = 1, 0.5, 2, 1); governance scores each member against its own history (standardized); controls: `governance_raw`, and `router_std` given the same standardization |
| cycles | 1, cycles | 3 specialists, each strong on one subtype and weak on the next; regions mix subtypes 0.4/0.3/0.3, so pairwise wins cycle (checked in the tests); audits are duels between two random specialists, win or loss only |
| full_rr | none (check) | the full arm again, adding `router_region`, a router that sees only the region id and σ, as governance's grants do |
| training | entrenchment loop | after each episode each specialist's covariance moves (rate 0.1) toward the content of the regions it was granted, in proportion to the grant, and its operator is refitted |

The gate temperature τ ∈ {0.03, 0.1, 0.3} is swept for both, and
`analyze.py` also compares each at the τ it does best at before the
reversal. 12 paired seeds per (arm, τ).

## Rerun

    python3 -I study.py        # appends to results/runs.jsonl, resumes
    python3 -I analyze.py      # writes results/summary.md
    python3 -m pytest -q test_model.py

The whole grid (8 arms × 3 τ × 12 seeds) took about 20 minutes on a loaded machine. `full_rr` was added after the first seven arms had run, to test where governance's steady-state edge over the contextual router came from.

## Second run (2026-12-09): LEAD-077's remainder and LEAD-350

`model2.py`, `study2.py`, `analyze2.py`, `test_model2.py`; results in
`results/runs2.jsonl.gz` (gzipped to stay under 1 MB) and
`results/summary2.md`; `clone_check.py` writes `results/clone_check.json`.
Same world, chain, audit delay (next episode) and audit count (8 probes per
region and episode) as the first run; gate temperature τ ∈ {0.1, 0.3}; 12
paired seeds (8 in the `_each` arms). Every method is scored on held-out truth (MSE of the final
denoised image, all coordinates) and on the worst region's MSE; neither is
any arm's own audit metric. Every procedure given to governance is also
given to a contextual router and to a router that sees only the region id.

| arm | lead | what changes |
|---|---|---|
| cycles_g | 077 | the cycles world of the first run; governance by loss rate (Borda), by Nash averaging (grants toward the maximum-entropy Nash mixture of the per-region win-probability meta-game) and by α-Rank (single population, α 5, Moran population 50; grants toward its stationary distribution) |
| cycles_dup | 077 | the same with three clones of specialist 0 added to the roster (duplication) |
| mnar | 077 | unknown propensities: each audited score is reported with a probability that falls with the score (selectivity 0, 1, 2, 4 by specialist; floor 0.02); `_ipw` variants are told the propensities (a reference, not a matched arm) |
| zero | 077 | zero propensities: each specialist is audited only in its home region |
| full_reset | 077 | CASE-158's counterfactual: grants reset to uniform, competence estimates kept, at the reversal (`gov_reset_rev`) or at episode 63 (`gov_reset_mid`) |
| train_{shift,novel}_r{ρ}_c{cap} | 077 | entrenchment: specialists keep training on the regions granted them at rate ρ ∈ {0.05, 0.2, 0.5} with operator rank cap ∈ {4, 8}; after the reversal regions hold the next type (`shift`, as the first run) or a type no one was trained on (`novel`); grant reset at 63, with whether each region's top member returns; routers also with slower forgetting (0.9, `_slow`) |
| eval_{full,incomplete,endogenous,contested} | 350 | 6 of the 8 audit slots scored by a degraded evaluator, 2 independently (truth, all coordinates); a fifth "Goodhart" member on the roster, exact on the audited coordinates and zero elsewhere |
| eval_…_scarce | 350 | the same with independent audits scarce: one slot per region every fourth episode, all others degraded |
| eval_…_scarce_each | 350 | the degraded scarce regimes with each procedure alone, given to governance, the contextual router and the region-only router (8 seeds) |

Order of the runs: the main grid first (training arms at τ 0.3 only); the
`_scarce` arms were added after the main LEAD-350 arms showed that two
independent slots let gold-only allocators match every procedure; the
training arms were then rerun at both τ with the `_slow` routers (replacing
their first rows), after governance beat the region-only router there at
τ 0.3; the `_each` arms last, after governance with revision alone beat the
router the protocol chose in the incomplete scarce regime.

LEAD-350's evaluators: *incomplete* scores half the coordinates;
*endogenous* scores against 0.3 × truth + 0.7 × the system's own combined
output; *contested* draws the evaluator of each slot in proportion to the
allocation (the funded evaluator), and it reports its own member's error
× 0.5 and the others' × 1.5. The procedures of governing organization
(CLAIM-1754): *meta-evaluation* weights the degraded records by trust, an
exponential average of the chance that the degraded evaluator, breaking ties
at random, picks the member the independent evaluator scores best on the
probes both scored; *challenge* sends the two independent scorings to the
probes on which the incumbent's margin under the degraded evaluator is
largest, in place of two random ones (same count); *revision* replaces the
criterion once trust falls below 0.7 after episode 5 (all coordinates;
truth weight 0.7; recusal of an evaluator from its own member). `_org` =
all three; `gov_meta`, `gov_chal`, `gov_rev` one each; `_gold` uses the
independent records only; `_naive` all records at full weight.

    python3 -I study2.py        # unpacks results/runs2.jsonl.gz if needed, appends, resumes
    python3 -I analyze2.py      # writes results/summary2.md
    python3 -m pytest -q test_model2.py
