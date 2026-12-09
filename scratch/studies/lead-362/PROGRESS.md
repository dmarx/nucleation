# LEAD-362 progress, second run (2026-12-09): the transfer theorem

- Branch: claude/lead-362-transfer-theorem (cut from origin/staging)
- Task: read LIT-3838 (Nissim and Stemmer 2015, arXiv:1504.05800); find the
  theorem Dwork et al. state as their Theorem 8 (NeurIPS arXiv v2); check
  (a) its statement constant by constant, by version; (b) its proof, step
  by step; (c) that Lemma 24 uses it within its hypotheses. File a NOTE,
  LIT-3838 to Active, a THEORY if called for, a CLAIM only if the check
  finds something new, dated notes on LEAD-362, CLAIM-1968, QUESTION-196,
  changelog fragment lead-362-transfer.md.

## Done (second run)

## Next (second run)

- Fetch arXiv:1504.05800 versions into the scratchpad.

---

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

- Numeric checks: bounds.py, test_bounds.py (7 pass), results.txt, README.
  Found also: STOC Lemma 30 false as stated (k=2, n=10000, p=0.5).
- Filed: NOTE-tmpqes1d (LIT-3479), NOTE-tmpojvg0 (LIT-3528), both LITs
  Active v2; CLAIM-tmpoc5ie (answers QUESTION-196), CLAIM-tmprq7ni (Lemma
  30); CASE-tmp0g74f (numeric check); ARG-tmpbkk2e (to CLAIM-1736);
  LIT-tmpd4z0u (Nissim-Stemmer, Deferred); dated notes on LEAD-362,
  QUESTION-196, THEORY-2462/2463 (+bears_on QUESTION-196), THEORY-318,
  LIT-964, NOTE-848, CLAIM-1736, -342, -1024, -1183, -1185, -1711;
  changelog fragment lead-362.md.
- Choice: no new THEORY filed; the expected readings THEORY-2462/2463 are
  the accounts of these works and are confirmed (ADR-072 against a second
  code); promotion left to the owner.

## Next

- Report to the lead. Nothing else pending.
