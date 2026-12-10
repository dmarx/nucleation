# LEAD-362: numeric checks of the reusable-holdout bounds

Checks, by arithmetic, the sample-size conditions and some proof steps of
Thresholdout's guarantee (Theorem 25 of arXiv:1506.02629v2, which is
Theorem 11 of the Science Supplementary Material) and of the (ε, δ) transfer
theorem (Theorem 10 of arXiv:1411.2664v3).

- `bounds.py`: the functions and the tables; `results.txt` is its output.
- `test_bounds.py`: pytest tests of the nontrivial functions.

Rerun, from this directory:

    python3 -I bounds.py > results.txt
    python3 -I -m pytest -q -p no:cacheprovider test_bounds.py

CPU only, numpy and scipy, under a minute.

What the tables show:

1. Theorem 25's explicit condition n ≥ min{n0, n1} against the four
   printed O-forms of it (the record's, the SM's, the NeurIPS versions',
   and the one its own n0 and n1 give). A ratio that stays bounded as m
   grows means the O-form holds; one that grows means it does not.
2. Lemma 24's constant 80 suffices only for very small τβ.
3. The noise union in Theorem 25's proof is far below β/2.
4. Theorem 10 (STOC), via Lemma 31, at a few parameter values, with exact
   binomial moments in place of Lemma 30's bound.
5. Lemma 30 of the STOC paper fails as stated when k is small relative to
   np (an analytic case: k = 2, n = 10 000, p = 0.5).
6. Theorem 25's sufficient n against fresh data per query.

## Second run (2026-12-09): the approximate-privacy transfer

`transfer.py` (tested by `test_transfer.py`; output in
`transfer_results.txt`) checks Nissim and Stemmer's transfer theorem
(arXiv:1504.05800v1, Theorem 3.1), which the NeurIPS paper states as its
Theorem 8, and its use in Lemma 24 and Theorem 25 there:

    python3 -I transfer.py > transfer_results.txt
    python3 -I -m pytest -q -p no:cacheprovider test_transfer.py

Under a second, CPU only.

1. The probability budget of the proof of Lemma 3.5 (copies that fail to
   overfit, Hoeffding on the fresh set T, the exponential mechanism's
   loss, and the margin Claim 3.4 needs), with ℓ = ⌈ε/δ⌉ in place of the
   paper's ℓ = ε/δ, over a grid of ε ≤ 1/13 and δ up to where the bound
   stops saying anything.
2. Lemma 24's choice ε = τ/13, δ = βτ/(26 ln(26/τ)) gives exactly
   13ε = τ and (2δ/ε) ln(2/ε) = β.
3. Theorem 25's stated n = min{n0, n1} against what the two routes of
   Lemma 24 actually need: n0 (Corollary 7), or Lemma 23's ε ≤ τ/13
   (n_priv) together with Theorem 8's side condition n ≥ 2 ln(8/δ)/ε²
   (n_side), which Lemma 24 does not state. The gap column is the
   smallest covered n over the stated one; above 1 is a shortfall.
