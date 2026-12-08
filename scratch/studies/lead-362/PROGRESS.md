# LEAD-362 progress

- Lead: LEAD-362
- Branch: claude/lead-362-readings (cut from origin/staging)
- Task: read LIT-3528 (arXiv 1411.2664, STOC 2015) and LIT-3479 (arXiv
  1506.02629, NeurIPS 2015); locate the theorems carrying Thresholdout's
  reuse guarantee and the transfer theorems (SM Theorems 6, 8, 11, Lemma 10
  of LIT-964); check their exact conditions and the proof steps the record
  relies on; say whether the guarantee as QUESTION-196, LIT-964, NOTE-848
  and THEORY-318 state it matches the theorem as proved. Then note what
  THEORY-318 implies for CLAIM-342, CLAIM-1024, CLAIM-1183, CLAIM-1185
  (named by CLAIM-1736). File NOTEs, dated notes on expected readings
  THEORY-2462/2463, LIT updates, ARGs where load-bearing.

## Done

- Copies located and read (2026-12-08), downloads in the scratchpad
  lead-362/ subdirectory (not committed): arXiv 1411.2664v3 (STOC paper,
  29 pp., read §§1-5 and App. B-C); arXiv 1506.02629v2 (NeurIPS full
  version, 29 pp., read §§1-4, skimmed §5 and appendices); NeurIPS 2015
  proceedings PDF (9 pp., Thm 9 = arXiv Thm 25, compared); arXiv
  1506.02629v1 (older Thresholdout analysis, compared); the SM (vtaly.net)
  p.7 re-checked for Theorem 11's bound.
- Findings so far: SM Thm 11 = NeurIPS arXiv Thm 25 = proceedings Thm 9.
  SM Lemma 10 = arXiv Lemma 23. SM Thm 6 = STOC Thm 11 = NeurIPS Thm 6.
  SM Cor 7 = NeurIPS Cor 7 (two-sided). SM Thm 8 = STOC Thm 10 (STOC v3
  states n >= 48 ln(4/beta)/tau^2; its proof's rescaling gives ln(8/beta),
  as the SM has). The record writes the n1 term as sqrt(B ln(m/beta))/tau;
  the SM prints sqrt(B ln(m/beta)/tau) (tau inside the root); the NeurIPS
  versions print sqrt(B ln(ln(m/beta)/tau)); the paper's own n0, n1 give
  sqrt(B ln(m/(tau beta))). Proof slips: Thm 25's noise union uses max
  not sum (harmless: the Laplace tails are squared, slack covers it);
  Lemma 24's n1 constant 80 holds only for very small tau*beta.

## Next

- Numeric check script + pytest under scratch/studies/lead-362/.
- File NOTEs, LIT updates, dated notes, ARG, changelog.
