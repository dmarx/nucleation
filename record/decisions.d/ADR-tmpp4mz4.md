---
status: Proposed
title: 'Readings carry a warrant, and are held by the test claims are held by'
version: 1
tags:
- record
date: '2026-11-29'
summary: >-
  A THEORY's status says whether the record holds the reading, as a
  CLAIM's does, and a new `warrant` field, from the claims' vocabulary,
  says how its source supports it. A reading is held by [ADR-057](ADR-057.md)'s test:
  its source is read in full, no rival on the record is preferred to it,
  nothing meets its `defeated_if`, and the owner assents, the record's
  arguing from it counting as holding. Strict evidential demands that are
  not defeaters (a replication, a primary study behind a review) move to
  a LEAD or a QUESTION, as [ADR-065](ADR-065.md) already routes them. The status glosses
  shared by claims and readings are reworded so that neither says
  anything about strength of evidence. The owner, 2026-11-29: "We should
  use similar criteria for determining when a THEORY is functionally held
  by the record as we do for CLAIMs." Piloted on the organizational-affect
  line's readings: the two Berridge readings go Active, and through them
  [CLAIM-438](../claims.d/CLAIM-438.md). Rejected: leaving status to carry evidential strength; a
  degree-of-support scale.
---

# ADR-tmpp4mz4: Readings carry a warrant, and are held by the test claims are held by

## Context

A CLAIM has three independent fields: `status`, whether the record holds
it; `role`, whose voice it is in; and `warrant` ([ADR-043](ADR-043.md)), how it is
supported. [ADR-057](ADR-057.md)'s test then says when a claim is held, and an
interpretive claim can be Active without any experiment.

A THEORY had only `status` and `promote_when`, and `promote_when` was
written as the evidence that would settle the source's thesis:
"replicated outside the originating laboratories", "a primary study the
record reads". So status carried evidential strength, and a reading stayed
Proposed until the world settled its thesis, even when the record argued
in it throughout. On staging on 2026-11-29, 1,234 readings were Proposed
although every source they name has a NOTE with status Read. [ADR-065](ADR-065.md)
relieved part of this by letting a title that reports what a source says
go Active once read; it narrowed titles instead of separating the axes.

The status review of the organizational-affect line (dmarx/nucleation#895)
showed the cost: the Berridge reviews ([THEORY-893](../theory.d/THEORY-893.md), [THEORY-895](../theory.d/THEORY-895.md)) are read in
full and argued from by five claims, but stayed Proposed for want of
primary studies, and [CLAIM-438](../claims.d/CLAIM-438.md), which the owner conceded on 2026-10-23,
stayed Proposed with them. The owner:

> "We should use similar criteria for determining when a THEORY is
> functionally held by the record as we do for CLAIMs. I think we already
> have a mechanism for discriminating a 'this is the account we are
> currently treating as correct' from 'this is how supported/warranted
> this part of the account is', right? Maybe that's a distinction we
> encoded for CLAIMs but didn't yet apply to THEORYs?"

## Decision

- **THEORY gains `warrant`,** from the claims' vocabulary (demonstrated,
  empirical, interpretive): how the source supports the account as the
  title states it. A theorem or construction is demonstrated; experiments
  and measurements, including those a review reports, are empirical; an
  argued reading, an essay or a theoretical proposal is interpretive. The
  NOTE's claims table, which grades each of the source's claims, is where
  it is read off. Optional while piloted; required of new readings once
  this is adopted, as [ADR-043](ADR-043.md) did for claims.
- **A reading that carries a warrant states its `defeated_if`:** what would
  make the record give it up, or decline it.
- **A reading is held by [ADR-057](ADR-057.md)'s test,** adapted:
  1. its source is read in full (a NOTE with status Read);
  2. no rival reading on the record is preferred to it (a live `rivals`
     edge to a reading the record has not ruled against holds it back);
  3. nothing on the record meets its `defeated_if`;
  4. the owner assents (the merge). The record's arguing from it, a claim
     grounding on it or a term drawing on it, is what makes it a candidate.
- **Evidence that is not a defeater is not a condition.** A demand for a
  replication, a primary study behind a review, or an independent test
  moves to a LEAD or a QUESTION when the reading is held, as [ADR-065](ADR-065.md) routes
  it. Promoting a reading deletes its `promote_when`, as before.
- **The shared status glosses are reworded.** Active: "the account the
  record holds and argues in; how it is supported is its warrant, not its
  status". Proposed: "stated and plausible, not yet held — the document
  says what would make the record hold it". They serve claims and readings
  alike; neither now speaks of how settling the evidence is.

## First application (the pilot)

On the readings of the organizational-affect line that are on staging:

| Reading | Warrant | Held? | Why |
|---|---|---|---|
| [THEORY-893](../theory.d/THEORY-893.md), wanting can rise without liking | empirical | Active | read in full ([NOTE-1110](../notes.d/NOTE-1110.md)); no rival; argued from by [CLAIM-433](../claims.d/CLAIM-433.md), [CLAIM-437](../claims.d/CLAIM-437.md), [CLAIM-438](../claims.d/CLAIM-438.md), [CLAIM-tmpoj45s](../claims.d/CLAIM-tmpoj45s.md), [CLAIM-tmpdfz1y](../claims.d/CLAIM-tmpdfz1y.md) |
| [THEORY-895](../theory.d/THEORY-895.md), drugs sensitize wanting, not liking | empirical | Active | read in full ([NOTE-1109](../notes.d/NOTE-1109.md)); no rival; argued from by [CLAIM-437](../claims.d/CLAIM-437.md), [CLAIM-438](../claims.d/CLAIM-438.md), [CLAIM-447](../claims.d/CLAIM-447.md), [CLAIM-tmpoj45s](../claims.d/CLAIM-tmpoj45s.md) |
| [THEORY-055](../theory.d/THEORY-055.md), appraisal elicits emotion as action readiness | interpretive | stays Proposed | its rival [THEORY-057](../theory.d/THEORY-057.md) is live and the record has not chosen |
| [THEORY-057](../theory.d/THEORY-057.md), emotion categories are not natural kinds | empirical | stays Proposed | its rival [THEORY-055](../theory.d/THEORY-055.md) is live |
| [THEORY-101](../theory.d/THEORY-101.md), consciousness began as hedonic valence | interpretive | stays Proposed | the thesis is argued in Veit's book, unread; [NOTE-187](../notes.d/NOTE-187.md) reads only the reply |

[CLAIM-438](../claims.d/CLAIM-438.md) goes Active with them: its grounds are now held, nothing objects
to it, and the owner conceded it. The replication the Berridge readings
asked for becomes [LEAD-tmpn5932](../leads.d/LEAD-tmpn5932.md) (read a primary dissociation study and a
replication outside the originating laboratories). The two readings filed
in dmarx/nucleation#895 (Frijda's characterization and Barad's agential
cut) take a warrant once that pull request has merged.

## Alternatives considered

- **Keep status carrying evidential strength.** That is what left 1,234
  read readings Proposed and the line's core held back by its own sources.
- **A degree-of-support scale** (weak, moderate, strong) on THEORY. The
  NOTE already grades each source claim; a second scale on the reading
  would be a hand-kept copy ([DP-003](../../docs/design-principles.md#dp-3)). The warrant says the kind, and the
  NOTE the degree.
- **Loosen [ADR-065](ADR-065.md) for general titles.** That would hold a general thesis
  on a reading; the test above holds it only when the record argues from
  it, no rival is preferred, and the owner assents.

## Consequences

- A reading's status and a claim's status mean the same thing.
- The rest of the readings get warrants line by line, with the status
  review of each line; the worklist's "Proposed readings no source of which
  is read in full" section stays as it is, and a section for read,
  argued-from, Proposed readings would list the next candidates.
- It takes over the question [#895](https://github.com/dmarx/nucleation/issues/895) left open, whether [ADR-tmpxnntk](ADR-tmpxnntk.md) should
  extend from terms to claims: under this decision a reading a held claim
  grounds on is held by the same test.
