# LEAD-083: compensation and entrainment in closed modes that are not blocks

Three arms, one protocol (see the docstring of `study.py`):

- **A, a field excitation.** The kink of an overdamped φ⁴ lattice,
  spacing h = 1, 0.5, 0.25, on [−20, 20] with φ = ∓1 at the walls.
- **B, a collective mode.** Kuramoto partial synchrony: N = 200 phase
  oscillators, Gaussian frequency quantiles (σ = 1), uniform coupling
  K/N with K = 2.5. The form is the locked cluster.
- **C, a block control.** Two clusters of 50 oscillators, coupling 4/N
  inside and 0.1/N across, centre frequencies ∓1.5.

Measures: the block test of CLAIM-157 (spectral ρ = δ/ε, and the
entrywise ratio of inside to cross coupling); compensation κ, LIT-902's
jaw-load design (a sustained load on members S, the form's task variable
read with the other members free and frozen); entrainment, CLAIM-172's
timing sense (detune S, read the frequency shift of S and of the rest of
the form).

## Rerun

    python3 -m pytest -q test_study.py      # 6 tests
    python3 study.py A osc                  # about 15 minutes on 4 CPUs

`results.jsonl` is append-only, one line per item; a rerun skips the items
already there. Delete it to start over. `summarize.py` prints the tables
the CASE quotes.

## Run of 2026-12-09: the three pre-registered arms (CASE-tmpxzjhu)

`arms.py` runs the pre-registration CASE-tmpxzjhu as written, with the
choices it left open stated in `PROGRESS.md` before the run. Weak noise on
every model; the interaction matrix estimated by least squares from one
200-unit window; ρ̂ with its delta-method variance (and a 200-draw
parametric bootstrap); τ across the prior band s²/10 to 10 s²; a 2000-group
random null (vacuum segments for the kink); κ under a sustained load with
common random numbers.

    python3 -I -m pytest -q test_arms.py   # 9 tests
    python3 -I arms.py pilot               # ~3 min; arms_pilot.jsonl, arms_levels.json
    python3 -I arms.py main 4              # ~12 min on 4 cores; arms_results.jsonl
    python3 -I arms_summary.py             # tables and verdicts (arms_summary.txt)

Set OMP_NUM_THREADS=1 (and the OpenBLAS and MKL equivalents). Results are
append-only, one line per item (model|seed|level); a rerun skips items
already written without an error, and the last line for a key is the one
read.
