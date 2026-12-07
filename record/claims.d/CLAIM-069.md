---
number: 69
status: Superseded
formerly:
- CLAIM-tmpje74v
title: 'Multimaximal couplings replaced 2016 CbD'
statement: >-
  The 2016 Contextuality-by-Default criterion was being replaced by
  multimaximal couplings as it appeared, and the change matters for
  observables in more than two contexts
version: 3
history:
- version: 2
  date: '2026-10-27'
  note: >-
    Moved to Proposed by the owner's ruling of 2026-10-27 on the
    status review (ADR-057). Its second clause, that the change
    matters for observables in more than two contexts, is the part
    THEORY-168 keeps Proposed: LIT-831 asserts it with no worked
    example. THEORY-722 (Active) shows only that the change can bite
    in three or more contexts, not that it does.
- version: 3
  date: '2026-10-28'
  note: >-
    Moved to ARG-022 under ADR-061, as an argument about
    support; the claim's text below is unchanged.
role: granted
warrant: interpretive
tags:
- contextuality
- mathematics
date: '2026-10-09'
line:
- pragmatic-transport
- formal-apparatus
works:
- what-survives-translation
superseded_by:
- ARG-022
grounds:
- LIT-777
- THEORY-168
summary: >-
  From the reading of Dzhafarov and Kujala 2016 ([NOTE-600](../notes.d/NOTE-600.md)). The
  manuscript cites the 2016 paper; its general observational covers need
  the later version.
---
<!-- inactive-ok-file: ARG-022 — Proposed; the argument this claim moved to -->
<!-- inactive-ok-file: CLAIM-037 — Proposed; the claim this objection was to, open -->

# CLAIM-069: Multimaximal couplings replaced 2016 CbD

## The claim

The paper's own footnotes 1, 7 and 10 point to the authors' later
"multimaximal" version (arXiv 1604.04799, 1604.08412). That version changes
which systems count as contextual when a content appears in more than two
contexts. The authors say the cyclic binary case, the consistently connected
case and the measure theorems are unchanged.

## What it does not say

The manuscript's parity example is unaffected: each of S, M and H appears in
exactly two contexts, a cyclic binary system. The point bites on the general
scenario of §3 and on Case II's overlapping elicitation contexts, where an
observable may be asked alongside several others.

## What the CbD 2.0 readings add

CbD 2.0 ([LIT-831](../literature.d/LIT-831.md)) and its companion ([LIT-836](../literature.d/LIT-836.md)) confirm this claim:
verdicts change only for contents measured in three or more contexts.

The canonical-systems paper ([LIT-790](../literature.d/LIT-790.md)) adds a qualification. Whether a
fixed set of measurements counts as contextual depends on how the system is
represented: which couplings are imposed, and which dichotomizations are
included ([THEORY-168](../theory.d/THEORY-168.md)). "The parity example is unaffected" assumes S, M
and H are binary. If any of them is multi-valued and its coarsenings matter,
even a single observable can come out contextual.

## Note of 2026-10-27: Proposed

The owner ruled this granted claim Proposed rather than narrowing its title. What would return it to Active is [THEORY-168](../theory.d/THEORY-168.md)'s own promote_when: a worked system that is noncontextual under CbD 1.0 and contextual under 2.0.

## Note of 2026-10-28: moved to [ARG-022](../arguments.d/ARG-022.md)

This claim reads a source and says the manuscript leans on the 2016 paper for a scope it does not have. [THEORY-168](../theory.d/THEORY-168.md) already holds the reading, so the objection moved to [ARG-022](../arguments.d/ARG-022.md), from [LIT-777](../literature.d/LIT-777.md) and [THEORY-168](../theory.d/THEORY-168.md) to [CLAIM-037](CLAIM-037.md), form source, Proposed, as the owner's ruling of 2026-10-27 left it. The text above is unchanged.

## Note of 2026-12-07: out of what-survives-translation, which its successor holds

Re-read at the owner's request under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) as revised on 2026-12-07 (a
citation of a Superseded entry passes to its successor): the workbench entry of 2026-10-09 cites it for Contextuality-by-Default's 2016 criterion; its text moved unchanged into [ARG-022](../arguments.d/ARG-022.md) ([ADR-061](../decisions.d/ADR-061.md)). The passage
draws on nothing that [ARG-022](../arguments.d/ARG-022.md) does not hold, and [ARG-022](../arguments.d/ARG-022.md) is a member of what-survives-translation, so
this entry leaves the work. The note is the assistant's (Claude, in this
session).

## Note of 2026-12-07: what-survives-translation restored

At the owner's word of 2026-12-07: "retiring in the status should be
sufficient without modifying field values like this that might be useful
for reconstructing provenance". This entry was a member of what-survives-translation
before it was superseded, so the work is restored to its `works:` as
provenance. The work's page leaves it out by status ([ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md)). Its
successor remains the in-force member that the work's citations pass to.
The note above that took the work out is left as written. The note is the
assistant's (Claude, in this session).
