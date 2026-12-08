---
number: 1801
status: Proposed
formerly:
- CLAIM-tmps4yvk
title: 'A benchmark is part of the organization its community develops around, and its history superimposes capability development, evaluative depreciation and resolution exhaustion'
statement: >-
  A benchmark participates in organizing the research activity it
  measures, and its performance history superimposes the community's
  capability development, the benchmark's evaluative depreciation under
  adaptive use, and the exhaustion of its resolution, which independent
  evaluations are needed to separate
role: thesis
warrant: interpretive
defeated_if: >-
  benchmark histories are fully explained by capability development alone,
  or the three processes cannot be separated even with fresh evaluations
version: 1
tags:
- philosophy-of-science
- learning-theory
date: '2026-12-04'
line:
- gamed-evaluators
- learning-and-inquiry
summary: >-
  A's, from the turn on benchmark depreciation of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The wording is A's; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: THEORY-2420 THEORY-tmpqeje5 THEORY-tmp2gt7o THEORY-tmpy9u7j ARG-tmpm8jzh — Proposed, Rejected or new; entries the readings run of 2026-12-08 cites -->
<!-- inactive-ok-file: CLAIM-1711 CLAIM-1749 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1801: A benchmark is part of the organization its community develops around, and its history superimposes capability development, evaluative depreciation and resolution exhaustion

## The claim

A benchmark's state-of-the-art trajectory is usually read as a history of
technical progress. A finds three processes superimposed in it:
- **capability development**: the community acquires techniques that
  improve its ability on a class of problems;
- **evaluative depreciation**: repeated adaptive interaction reduces the
  benchmark's ability to certify generalizable improvement;
- **resolution exhaustion**: genuine improvement moves performance into a
  regime the benchmark no longer resolves.

The last two can occur apart: a benchmark can stay statistically valid and
become too easy, or stay hard and become overfit. They cannot be separated
from the trajectory alone; fresh evaluations and other independent
observations anchor them. If depreciation can be characterized as a
function of adaptive exposure, a benchmark's history, with independent
evidence of progress, could be used to infer how its community
developed.

## Where it meets the record

[CLAIM-1711](CLAIM-1711.md) gives the formal starting point, [CLAIM-1749](CLAIM-1749.md) the
hypothesis about what drives depreciation, and [LEAD-361](../leads.d/LEAD-361.md) the study.
A cautions that Dwork and colleagues bound the deterioration of
statistical guarantees; a decay law for benchmark utility would be a
substantive extension.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: the five works [LEAD-361](../leads.d/LEAD-361.md) names, read

- **Fresh evaluations separate two of the three processes, by kind
  ([ARG-tmpm8jzh](../arguments.d/ARG-tmpm8jzh.md), Proposed).** Recht and colleagues' re-collected test sets
  ([THEORY-2420](../theory.d/THEORY-2420.md)) show that leaderboard growth was capability, with no
  growing adaptivity gap, but leave a constant adaptivity penalty
  confounded with the distribution gap. Roelofs and colleagues' i.i.d.
  private splits ([THEORY-tmpqeje5](../theory.d/THEORY-tmpqeje5.md)) measure the adaptivity gap itself. The
  claim's requirement of independent evaluations is supported, with the
  qualification that a re-collected set anchors the change of the
  depreciation term but not its level. `corroborates` from both readings
  is written.
- **Resolution exhaustion.** Akhtar and colleagues ([THEORY-tmpy9u7j](../theory.d/THEORY-tmpy9u7j.md))
  operationalize the third process as top-model score compression against
  a size-dependent noise term, and distinguish saturation (near the
  ceiling) from stagnation; their index's test-size dependence is partly
  built in ([CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)). A parallel, measuring the process without
  separating it from the other two.
- **The trajectory alone.** Ott and colleagues ([THEORY-tmp2gt7o](../theory.d/THEORY-tmp2gt7o.md)) name
  three causes of a plateau, technical stagnation, waning research
  interest and a reached ceiling, and separate none: a parallel to the
  claim's premise that the trajectory cannot do it. Martínez-Plumed and
  colleagues remark that the SOTA front's extreme values move with the
  number of submissions, the extreme-value concern of the lead, without
  measuring it ([NOTE-tmpqnja8](../notes.d/NOTE-tmpqnja8.md)).
