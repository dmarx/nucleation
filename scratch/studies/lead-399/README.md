# LEAD-399: siphons, self-replicable siphons and RAF sets on CLAIM-516's model

`crn_check.py` writes CLAIM-516's production model as a reaction network
(catalytic production `C_j -> C_j + C_i` per production edge, decay
`C_i -> 0`, optional crowding `2 C_i -> C_i`) and checks, over random graphs
of 2 to 7 capacities (seed 399, 300 graphs; 60 + 60 mass-action runs):

1. under "or" production (P_i vanishes when every parent does, CLAIM-516's
   hypothesis read literally) the siphons of Angeli, De Leenheer and Sontag
   are exactly the nonempty ancestor-closed sets; under "and" production
   every ancestor-closed set is a siphon and most graphs (209/300) have
   siphons that are not;
2. no network of this kind has a P-semiflow, so ADS Theorem 2 never applies;
3. every siphon is critical and drainable (Deshpande and Gopalkrishnan),
   and a minimal siphon is self-replicable exactly when it contains a
   production cycle, a self-loop included;
4. mass-action runs: every acyclic graph goes extinct; in cyclic graphs the
   set of vanished capacities at the end state is always a siphon (ADS
   Prop. 5.4); a two-cycle with decay 1 dies at production rates 0.5 and 0.9
   and persists at 1.1 and 2.0 (cycle necessary, not sufficient);
5. the RAF algorithm (Hordijk 2023, Algorithm 1) on the translated system
   (capacity i made from food, catalysed by i's parents) returns exactly the
   capacities with a production cycle among their ancestors (300/300); a
   single reaction catalysed by its own product, and one catalysed only by
   food, are each RAFs.

Results: `crn_check_results.json`. Rerun:

    OPENBLAS_NUM_THREADS=1 python3 -I crn_check.py
    python3 -m pytest -q -p no:cacheprovider test_crn_check.py

Runs in about ten seconds on one CPU.
