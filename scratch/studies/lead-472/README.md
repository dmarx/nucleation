# LEAD-472 study files

- `PROGRESS.md`: the run's progress and choices.
- `insertion_check.py`: brute-force check of whether a subset meeting the
  lossless-compression condition of Hopkins, Kane, Lovett and Moshkovitz
  (COLT 2021, Def. 11) still answers every label-inference query after later
  insertions, on random finite classes, with label queries alone and with
  labels and comparisons. Rerun with `python3 -I insertion_check.py`
  (seconds; standard library only); tests with
  `python3 -m pytest -q insertion_check.py`.

Result of the run of 2026-12-11: with labels alone no counterexample among
1,982 (S, W, T) triples (as the derivation in the claim filed from it says
must be); with comparisons, a counterexample on the 2nd seed: a ten-function
class on five points, S = {0, 1, 3}, W = {1, 3}, T = {2}, where
I(q(S u T)) is all five points and I(q(W u T)) misses point 4.
