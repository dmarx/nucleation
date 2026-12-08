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
