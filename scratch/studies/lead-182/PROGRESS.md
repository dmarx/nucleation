# LEAD-182 progress

- Lead: LEAD-182 (find or run an adequately powered CbD test on human pragmatic judgements)
- Branch: claude/lead-182-pragmatic-cbd (cut from origin/staging)

## Task as understood

1. Literature check for a powered CbD test on pragmatic judgements (Europe PMC, arXiv, OpenAlex; no email). Log queries in search.md. Register at most ~8 works, read at most 3.
2. If none: write the design: signalling-robust estimators, outcome coding fixed in advance, power analysis by simulation (the lead's method includes `empirical`; the study itself is not run).
3. File: a CASE (proposed-study) for the design, a CASE (executed-study) for the power simulation, readings per read-and-file 5-9, a dated note on LEAD-182, a changelog fragment.

## Done (all pushed)

- search.md: Europe PMC and arXiv searched; OpenAlex refused (rate limit, no key; stopped). No powered CbD test on pragmatic judgements found.
- Read Lo, Sadrzadeh and Mansfield 2023: LIT-tmpgkx6w, NOTE-tmplr2g0, THEORY-tmpdcw35 (corroborates CLAIM-325, bears_on QUESTION-001).
- Registered LIT-tmpj8zjs (Bruza 2025, Unfetched: Europe PMC 500, MDPI 403, PMC reCAPTCHA), LIT-tmp43x53 (Snow Queen, Deferred), LIT-tmptblig (garden-path, Deferred).
- cbd.py, test_cbd.py (15 pass), power.py -> results.jsonl (184 cells), absence.py -> absence.jsonl (144 cells), summary.md, README.md.
- CASE-tmpjp6vg (executed-study), CASE-tmpl2va4 (proposed-study), CLAIM-tmpalxab (plug-in signalling bias), CLAIM-tmpu482h (pooling creates CbD contextuality).
- Dated notes: LEAD-182 (+ operationalized_in CASE-tmpl2va4), CASE-053, CLAIM-325, CLAIM-009, CLAIM-105.
- Changelog fragment record/changelog.d/lead-182.md.

## Choices made

- Rank-4 cyclic layout, between subjects, two free binary answers: signalling observed, not designed away.
- Statistic: CbD Delta_C, odd sign pattern fixed from a pilot. Detection by the plug-in statistic (valid, conservative); absence only by the Bonferroni bound (plug-in and soft-thresholded absence are invalid in simulation).
- Soft-thresholded statistic rejected (size up to 0.62).
- Reads: one of three allowed (the others were not reachable or not needed).

## Next

- Report to the lead (no PR; the lead opens it).

# Readings run of 2026-12-08

- Branch: claude/lead-182-readings (cut from origin/staging)
- Task: the reading part only. Read Wang and Sadrzadeh 2024 (LIT-3101) and
  Cervantes and Dzhafarov 2018 (LIT-3099; CASE-053 quotes it, so check those
  quotes and add the NOTE), then any other named, unread, non-book work in the
  lead's notes (Bruza, Lee and Hoyte 2025, LIT-3100, Unfetched; try an
  untried lawful route once). For each: is it an adequately powered CbD test
  on human pragmatic judgements, with signalling accounted for and outcome
  coding fixed in advance? Which conditions met, which failed.
- Downloads: /tmp/claude-0/s/977116762353/scratchpad/lead-182/

## Done

## Next

- Fetch and read LIT-3099 (arXiv 1711.00418).
- Fetch and read LIT-3101 (Europe PMC PMC10822712).
- Try LIT-3100 by the PMC OA bucket once.
- File NOTEs, THEORYs, LIT updates, dated notes, changelog.
- 2026-12-08: copies obtained (in the scratchpad, not committed): LIT-3099 from
  arxiv.org/pdf/1711.00418 (the current version); LIT-3101 from Europe PMC
  fullTextXML (isOpenAccess Y, CC BY); LIT-3100 from the PMC Open Access
  bucket, pmc-oa-opendata.s3.amazonaws.com/PMC12386047.1/PMC12386047.1.xml
  (CC BY), a route the 2026-11-22 run had not tried.
