# LEAD-361 readings: small computations from published tables

`tables.py` reproduces three checks used in the readings of LIT-3447,
LIT-3494 and LIT-3453 (see the NOTEs filed with them). Inputs are typed in
from the papers' tables and equations; no data is downloaded.

    python3 -I tables.py               # prints and writes results.json
    python3 -I -m pytest test_tables.py

1. **Recht et al. 2019, Table 1 and Section 3.3.** Gap (original minus new
   accuracy) against original accuracy. On the eight ImageNet rows of
   Table 1 the slope is -0.007 (flat, about 12 points at every accuracy);
   the published full-testbed fit (slope 1.11) implies -0.11, a gap that
   falls from 13.6 points at 60% to 10.3 at 90%. On CIFAR-10 the gap falls
   steeply (slope -0.73 on the Table 1 rows). No growing gap, so no
   diminishing returns; on ImageNet the gap is close to a constant offset,
   which is the form of adaptivity the paper says it cannot exclude.
2. **Roelofs et al. 2019, Table 1.** Null sampling SD of public minus
   private accuracy (binomial, random split): 0.08 to 0.25 points for three
   of the four largest accuracy competitions, 0.9 points for 7634 (public
   split of 3,171). The "about 1%" deviation in competition 3788 (accuracy
   near 55%) is about 4 null SDs: statistically real, small in size.
   Competition 7115's public size is printed "53,0455"; it is read as
   530,455.
3. **Akhtar et al. 2026, eqs. (1)-(4).** The saturation index for a fixed
   top-5 spread at 90% accuracy, as test size n varies. With the paper's
   default alpha = 0.5, a 5-point spread on 1,000 items scores 0.70 (the
   "high" bin); with nominal n (alpha = 1) the same spread is 3.4 standard
   errors and scores about 0. The index falls with n by construction, so
   part of the reported test-size effect is built into the measure.
