# LEAD-472 progress

- Lead: LEAD-472
- Branch: claude/lead-472-bounded-memory (cut from origin/staging)
- Task: read LIT-4093 (orientation), LIT-4007 (primary), LIT-4126, LIT-4019,
  LIT-4111; file a NOTE and a Proposed THEORY for each work read, move each
  LIT, and add dated notes on QUESTION-611, CLAIM-1427, QUESTION-110,
  CLAIM-1977 (and other bearings) as the lead's outcomes say; dated note on
  the lead; changelog fragment.

## Done

- Copies fetched 2026-12-11 with no obstacle (scratchpad lead-472/):
  arXiv 2102.05047v1 and PMLR v134 hopkins21a (LIT-4007; PMLR numbering
  is the one the lead cites: Def. 11, Thm 15, App. C); blog post
  (LIT-4093); arXiv 1704.03564v2 (LIT-4126); arXiv 2001.05497v1
  (LIT-4019); arXiv 2201.03806v1 and PMLR v167 bhattacharjee22a
  (LIT-4111).
- Read all five for the lead's questions (findings below).

- Brute-force check run (insertion_check.py, README): label-only safe,
  comparisons counterexample.
- Filed LIT-4007: NOTE-tmp3hao7 (Read), THEORY-tmpuj54i, LIT moved to
  Active v2; CLAIM-tmprfmk0 (insertion-safety, demonstrated);
  ARG-tmptehwg (Rejected: Thm 15 not evidence of a trade).
- Dated notes on CLAIM-1427, CLAIM-1977, CLAIM-1978.
- Filed LIT-4093 (NOTE-tmpmkc9r), LIT-4126 (NOTE-tmpv5poy,
  THEORY-tmpt4h53), LIT-4019 (NOTE-tmpxq9g4, THEORY-tmpy4igm), LIT-4111
  (NOTE-tmpegj8f, THEORY-tmpyaq06); all five LITs Active v2.
- Dated notes on QUESTION-611, QUESTION-110, LEAD-466, LEAD-472;
  changelog fragment.

## Choices

- PMLR numbering cited (the lead cites Thm 15, App. C).
- No THEORY for the blog (LIT-4093): it restates the paper; the lead says
  to say nothing from it the paper does not say (ADR-185: dropped, said).
- CLAIM-1977: lean narrow, status left to owner.

## Findings so far

- LIT-4007: Def. 11 quantifies over every h, every monochromatic S and
  every valid response q(S); W exists with |W| <= k (not least). It is a
  property of a set, not of insertion sequences; Thm 15's proof composes
  it only via I(q(S)) u I(q(S')) subset I(q(S u S')). Realizable only
  (App. C.2); the adversary picks among VALID responses (Sec. 2.3).
  Thm 15 query bound equals Thm 14's (unbounded memory): no
  queries-memory trade. App. C.1: open whether inference dim. =>
  LCS; equivalent up to log|X| on finite X. PMLR Prop. 4 says 4d,
  Prop. 16 says 2d (inconsistency).
- LIT-4126: inference dimension defined relative to the query set Q
  (Sec. 2.2, Def. 3.1); with labels only it is the star dimension.
- LIT-4019: persistent noise; noisy sorting keeps only well-separated
  comparisons (aggregation, not withdrawal); LP constraints accumulate;
  reliability w.h.p.; no bounded memory.
- LIT-4111: facts true by construction, removal is eviction; no
  inference among facts; does not cite LIT-4007 (arXiv v1 nor PMLR).

## Next

- Nothing: all five read and filed; dated notes on QUESTION-611,
  QUESTION-110, LEAD-466, LEAD-472, CLAIM-1427, CLAIM-1977, CLAIM-1978;
  changelog fragment record/changelog.d/lead-472.md. Awaiting the lead's
  pull request and the owner's rulings (CLAIM-1977 defeat or narrowing).
