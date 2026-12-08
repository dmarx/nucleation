---
status: Read
paper: LIT-3521
title: 'Martínez-Plumed et al. — Research community dynamics behind popular AI benchmarks'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-361 from the published version deposited in RiuNet,
    the Universitat Politècnica de València's institutional repository
    (hdl 10251/182155), text extracted with pdftotext: the whole article,
    Methods and references. The nature.com PDF link returned the
    article's HTML page instead of the PDF. The Supplementary Information
    (hypothesis rubric, per-benchmark plots) was not read.
date: '2026-12-08'
summary: >-
  For 25 popular benchmarks with 1,943 result entries from Papers With
  Code, Martínez-Plumed and colleagues cluster co-authors into
  communities and find that SOTA jumps go disproportionately to
  multi-institution, hybrid academia–industry and repeat-attempt
  communities, which grow before a jump and shrink relatively after it.
  It measures who advances benchmarks and how activity responds, not
  whether the advances generalize; overfitting appears once, as a caution
  in the discussion.
---
<!-- inactive-ok-file: CLAIM-1749 CLAIM-1781 CLAIM-1801 — Proposed; the claims this reading bears on -->

# NOTE-tmpqnja8: Martínez-Plumed et al. — Research community dynamics behind popular AI benchmarks

## Contribution

A scientometrics of benchmark results rather than of papers or
citations. Results are tied to communities, clusters of co-authors found
with the Clauset–Newman–Moore algorithm, so that repeated attempts by the
same group across papers can be followed; eight hypotheses about who
reaches the SOTA front and how activity responds are tested across the 25
benchmarks.

## Key insight

The unit that advances a benchmark is a persisting, usually mixed
academic–industrial community, not a paper; activity below the SOTA front
is most of what happens and may hold the disruptive ideas.

## Assumptions

- **Sample.** 25 benchmarks from Papers With Code with at least 15
  entries, at most two per task, choosing the hardest or most popular
  (Methods); ImageNet has 270 entries and 61 communities, SQuAD1.1 196
  and 21 (Table 1).
- **Communities.** Co-authorship adjacency within each benchmark;
  "30 ± 20.9 communities per benchmark, with 11.3 ± 6.5 members on
  average" (Methods). Communities are not matched across benchmarks.
- **Tests.** Each hypothesis is scored per benchmark (satisfied,
  violated, neither) and tested across benchmarks with a two-sided
  binomial test, Bonferroni-corrected for eight (Table 2).

## Key results

- **Who jumps.** "We find that hybrid, multi-institution and persevering
  communities are more likely to improve state-of-the-art performance,
  which becomes a watershed for many community members" (abstract,
  p. 581). The authors add: "Note, however, that association should not
  be interpreted as causation" (Findings, global hypotheses).
- **Inconclusive.** Large jumps are not followed by measurably higher
  activity, nor repeated jumps by one community by lower activity in
  others (HIncrease, HConsecutive).
- **Community size.** Communities grow before a SOTA jump and shrink
  relatively after it (HCommRise, HCommWane); SOTA communities average
  6.27 active researchers per activity against 5.31 for all.
- **Concentration.** Herfindahl–Hirschman index of activity 0.043 and of
  SOTA jumps 0.07 across institutions, "a non-concentrated (highly
  competitive) research scenario"; by country 0.33.
- **ImageNet.** "The SOTA front has gone from less than 65% in 2014 to
  88% at the time of writing", dominated by hybrid communities of US
  universities with Google and Microsoft (Findings, Fig. 1).
- **Succession.** SQuAD1.1 activity declines from 2018, "probably due to
  the introduction of the new (and much more difficult) version of the
  benchmark (SQuAD2.0), with attention moving to the new challenge"
  (Findings).
- **Overfitting, as a caution only.** "Conversely, very quick progress on
  a benchmark may be a sign that the field is 'overfitting' on its
  performance, which may not translate ideally to the real world or to
  research challenges they are intended to be a benchmark for"
  (Discussion), and benchmarks and research form a
  "'challenge-solve-and-replace' evaluation dynamic".
- **Extreme values.** Among the factors that bias activity counts, "the
  chance of occurrence of extreme values as the scale for the performance
  metric approaches its limits, which in some cases may compensate for
  the exponential growth in submissions in recent years" (Discussion).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | SOTA jumps go disproportionately to multi-institution, hybrid and repeat-attempt communities | moderate | binomial tests over 25 benchmarks, Table 2; associational |
| C2 | Communities grow before a jump and shrink relatively after | moderate | HCommRise, HCommWane, Table 2 |
| C3 | Benchmark activity is not concentrated by institution | moderate | HHI 0.043 and 0.07 |

## Concepts

- **Community** — a cluster of co-authors who usually work together,
  possibly across institutions, found per benchmark.
- **SOTA front / jump** — the running best result over time, and a result
  that raises it.
- **Efficiency** — an institution's SOTA jumps over its attempts.

## Connections

It builds on the disrupt–develop literature on team size (Wu, Wang and
Evans) and on the authors' own call for measuring neglected dimensions of
progress (compute, data, generality). Ott and colleagues ([LIT-3443](../literature.d/LIT-3443.md)) cite
it for its community findings.

## Bearing on the record

- **[LEAD-361](../leads.d/LEAD-361.md), phase 1.** It supplies what the lead's reconstruction calls
  research activity and technical inheritance at the level of groups:
  per-benchmark entries, communities and SOTA jumps for 25 benchmarks
  including ImageNet and CIFAR-100 classification, CIFAR-10 image
  generation, SQuAD1.1 and two WMT 2014 pairs, with
  data and code released. It records all entries, not only SOTA ones,
  which the lead asks for.
- **The lead's question.** It does not separate capability gains from
  adaptive overfitting, and does not try: no fresh, private or re-collected
  evaluation enters, and every result is taken at face value. What it adds
  is the denominator: attempts, and who makes them, are counted.
- **[CLAIM-1749](../claims.d/CLAIM-1749.md).** Its activity counts are a candidate for the research
  intensity a_b(t) in the exposure model; its finding that jumps are not
  followed by more activity weakly cuts against a model in which visible
  gains drive further exposure. A bearing of measurement, not evidence for
  or against the thesis.
- **[CLAIM-1781](../claims.d/CLAIM-1781.md).** SQuAD1.1 to SQuAD2.0 is a documented episode of
  attention moving to a harder successor; the "challenge-solve-and-replace"
  phrase states the succession dynamic the claim discusses, without
  saying which of the claim's explanations holds. A parallel.
- **[CLAIM-1801](../claims.d/CLAIM-1801.md).** The authors' caution about overfitting and their remark
  that extreme values rise with the number of submissions restate two of
  the claim's concerns (adaptive depreciation, and the SOTA front as an
  extreme-value statistic) without measuring either. A parallel.

## Limitations

The authors' own: Papers With Code's coverage bias toward recent, popular
machine-learning work; the benchmark selection; corrupted records for some
benchmarks (MNIST, SQuAD2.0 excluded); association, not causation. Beyond
them: communities are found per benchmark, so persistence across
benchmarks, which technical inheritance needs, is not tracked.

## Open questions

Whether repeat-attempt communities advance because they develop
capability or because they adapt to the benchmark; a fresh evaluation of
their successive entries would tell.
