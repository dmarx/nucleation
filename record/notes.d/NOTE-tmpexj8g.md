---
status: Read
paper: LIT-3443
title: 'Ott et al. — Mapping global dynamics of benchmark creation and saturation'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-361 from the publisher's open-access PDF (Nature
    Communications 13:6793, CC BY 4.0, nature.com), text extracted with
    pdftotext: the whole article, Methods and references. The
    supplementary figures and data (Zenodo) and the interactive maps were
    not opened.
date: '2026-12-08'
summary: >-
  From Papers With Code, Ott and colleagues curate 3,765 computer-vision
  and NLP benchmarks, cluster 1,079 state-of-the-art trajectories into
  continuous growth, early saturation/stagnation and stagnation followed
  by a burst, map relative improvements and benchmark lifecycles by task,
  and find dataset use heavy-tailed. The study describes trajectory shapes
  only; it names capability, research intensity and ceiling as possible
  causes of a plateau but has no measurement that tells them apart, and
  says nothing quantitative about adaptive overfitting.
---
<!-- inactive-ok-file: CLAIM-1781 CLAIM-1801 — Proposed; the claims this reading bears on -->

# NOTE-tmpexj8g: Ott et al. — Mapping global dynamics of benchmark creation and saturation

## Contribution

A census of benchmark dynamics across two whole domains rather than a
handful of flagship benchmarks: a curated ontology of tasks and metrics
built on Papers With Code (the ITO knowledge graph), a normalization of
state-of-the-art steps that makes trajectories comparable across metrics,
global maps of where and when large relative improvements occurred, and a
yearly lifecycle classification of every benchmark (new, reporting SOTA,
reporting no SOTA, disbanded).

## Key insight

State-of-the-art trajectories have recognizable shapes, and a large share
of benchmarks reach most of their eventual gain early, but the shape alone
does not say why a curve flattened: the authors list three causes and
leave them unseparated.

## Assumptions

- **Data.** The Papers With Code export of 2022-07-30, SOTA values per
  metric "spanning more than a decade (2008–mid 2021)" (Methods). The
  authors estimate its coverage at "approximately 1/3 of all SOTA results"
  (p. 6), from 365 sampled citing papers of 20 sampled datasets.
- **Normalization.** Relative improvement r_i = (R_i − R_{i−1})/(M − A),
  with A the first (anchor) and M the last (maximum) SOTA value of the
  trajectory (eq. 1, p. 4). It is relative to the benchmark's own observed
  range, not to a floor or ceiling of the task.
- **Clustering.** Only trajectories with at least five entries over at
  least one year; self-organizing maps on min–max normalized, resampled
  curves (Methods).

## Key results

- **Scale.** "We included 3765 benchmarks across 947 distinct AI tasks"
  (p. 2); half of the NLP benchmarks with a result have results at three
  or more time points (Table 1).
- **Three shapes.** "In total, 1079 metric trajectories of 654 benchmarks
  were assigned to one of three clusters" (p. 3): continuous growth (460
  trajectories), saturation/stagnation (378), stagnation followed by
  breakthrough (241). In the second, "values close to the ceiling of all
  results are observed very soon in the time series" (p. 3).
- **Causes named, not separated.** A plateau "may either be caused by a
  lack of improvement in technical capability (technological stagnation),
  a lack of research interest in the benchmark (research intensity
  stagnation), or by an inability to further improve on the benchmark
  because its inherent ceiling has already been reached (saturation)"
  (p. 1). No analysis assigns a benchmark to one of them.
- **Overfitting mentioned, not measured.** A saturated benchmark in
  continued use is misleading because "remaining progress becomes
  increasingly driven by over-optimization for specific benchmark
  characteristics that are not generalizable to other data distributions"
  (p. 1), citing others; no fresh or held-out evaluation enters the study.
- **Activity.** Active and SOTA-reporting benchmarks grow from 2013,
  accelerate in 2017–2018 and stagnate in 2020 (Fig. 4); "none of the
  tasks completely ceased to produce SOTA activity once they became
  established" (NLP map, p. 4).
- **Concentration.** "The top 22% of NLP datasets and top 21% of computer
  vision datasets were utilized by the same number of papers as the
  remaining datasets" (p. 5).
- **Popularity correlates.** Top versus bottom datasets (n = 20 each)
  differ in task types, sub-benchmarks, a dedicated leaderboard and
  top-institution authorship, not in having been proposed in a
  competition (Table 2, one-sided t-tests).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | SOTA trajectories cluster into three shapes, with early saturation common | moderate | SOM clustering, Fig. 3; shapes depend on the normalization and a one-third-coverage source |
| C2 | Benchmark use is heavy-tailed | strong | Fig. 8 and the quantile split |
| C3 | Versatility, sub-benchmarks, leaderboards and prominent authors go with popularity | weak | 40 datasets, unadjusted one-sided tests |

## Concepts

- **Saturation** — an inability to improve further because the benchmark's
  "inherent ceiling has already been reached"; distinguished in words
  from technological and research-intensity stagnation.
- **Anchor / relative improvement** — the first SOTA value, and each later
  SOTA step as a fraction of the trajectory's total observed gain.
- **Disbanded benchmark** — one that reports no further results from a
  given year on.

## Connections

It cites Martínez-Plumed and colleagues ([LIT-3521](../literature.d/LIT-3521.md)) for community dynamics
and Koch and colleagues for dataset concentration, and Dynabench and
Bowman and Dahl for the claim that saturated NLP benchmarks reward
artifacts. Akhtar and colleagues ([LIT-3453](../literature.d/LIT-3453.md)) cite it as describing
saturation "descriptively" and build a statistical criterion instead.

## Bearing on the record

- **[LEAD-361](../leads.d/LEAD-361.md), phase 1.** A ready-made reconstruction resource: per-benchmark
  SOTA trajectories, first-result dates and lifecycle classes for 3,765
  benchmarks (Zenodo 10.5281/zenodo.7110147, ITO 10.5281/zenodo.5561990).
  It records only SOTA-advancing values for most analyses, which is the
  extreme-value statistic the lead warns against using alone, and it
  covers about a third of published SOTA results.
- **The lead's question.** It does not separate capability gains from
  adaptive overfitting. It names the separation problem (three causes of a
  plateau) but has no fresh evaluation, no access-regime data and no
  exposure measure; a flattening curve here is equally read as
  capability stagnation, waning interest or a ceiling.
- **[CLAIM-1801](../claims.d/CLAIM-1801.md).** Supports the claim's premise that the trajectory alone
  cannot separate its processes: the authors themselves list them and
  leave them apart. It is a parallel, not evidence for the claim's
  three-way decomposition, which it does not test.
- **[CLAIM-1781](../claims.d/CLAIM-1781.md).** Its consecutive-versions pattern (VQA 1 to VQA 2,
  CIFAR-10 to CIFAR-100, Fig. 2) and the 2020 shift of new NLP benchmarks
  toward "high-level tasks associated with inference and reasoning, likely
  because of increasing model capabilities" (p. 5) are candidate
  succession episodes; the paper offers them as patterns, without the
  historical relations the claim asks for.

## Limitations

The authors' own: Papers With Code covers about a third of SOTA results;
the analyses emphasize the SOTA front; the work is "primarily geared
towards furthering our understanding of the practice of AI benchmarking,
rather than AI capability gain in itself" (Discussion, p. 9). Beyond
them: the normalization by a trajectory's own range makes a benchmark
whose observed range is small look as "saturated" as one at a true
ceiling, and the shape clusters cannot distinguish resolution exhaustion
from abandonment.

## Open questions

Which of the three named causes produced each plateau. A fresh-evaluation
series or the community's activity on the benchmark (the denominator the
lead's exposure model needs) would begin to say.
