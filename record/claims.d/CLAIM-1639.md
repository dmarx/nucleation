---
number: 1639
status: Active
formerly:
- CLAIM-tmpjdp78
title: 'A memory schema can be operationally adequate and developmentally inadequate'
statement: >-
  A memory schema can be operationally adequate and developmentally
  inadequate: a schema that serves its present demands on a smaller budget
  than an alternative can need a larger budget than the alternative to be
  amended, with service kept, to serve demands that arise later through
  its use, so a schema efficient for the uses its designers anticipated is
  not thereby the better schema for its user, and present adequacy does
  not rank schemas
version: 4
history:
- version: 2
  date: '2026-12-04'
  note: >-
    Joins the work governance-of-memory (ADR-169) at its filing,
    under ADR-104's rule: the prospectus in ChatGPT's factorization of the
    research program, pasted 2026-12-04, states its proposition (for
    governance-of-memory, §5, operational against developmental adequacy).
    No other change.
- version: 3
  date: '2026-12-05'
  note: >-
    Flagged at the owner's direction of 2026-12-05 (ADR-171):
    novelty-unchecked: proposed for publication, and no one has
    checked whether others have written it. No other change.
- version: 4
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the construction below: its enumeration, its bottleneck
  search, or the condition 2m < s < 5m under which more compiled
  operations lower the budget for present service and raise the budget for
  migration. Or a showing that the construction's one mechanism, upkeep of
  compiled operations that grows with the classes a migration must pass
  through, cannot arise in a memory, so that operational and developmental
  thresholds cannot move apart for schemas. Not defeated by a schema that
  is better on both; the claim says only that the two can come apart.
tags:
- design-rationale
- databases
- learning-theory
- novelty-unchecked
date: '2026-12-02'
line:
- record-as-apparatus
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
- governance-of-memory
rests_on:
- CLAIM-754
- CLAIM-571
grounds:
- CASE-438
complements:
- CLAIM-758
- CLAIM-679
- CLAIM-475
summary: >-
  A50, "The economics of schema development", of the exchange "Branch ·
  Branch · Propose Executive Summaries" (ChatGPT, 2026-11-30): "It can be
  operationally adequate but developmentally inadequate", which A calls "a
  stronger objection to fixed memory ontologies than the observation that
  different users have different preferences". [CLAIM-754](CLAIM-754.md) states the
  possibility for a learner and has no witness for a schema; the assistant
  supplies one, run, with the condition it needs and three controls, as
  the outline of the organizational-origins-of-misalignment manuscript
  asks (F9). The wording is A's (ChatGPT, at A50 of the exchange "Branch ·
  Branch · Propose Executive Summaries"); the construction is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-754 CLAIM-758 CLAIM-1611 — Proposed; the frontiers it instances, the learner-side neighbour, and the thesis and route it bears on -->

# CLAIM-1639: A memory schema can be operationally adequate and developmentally inadequate

## The claim

A50 sets four "evaluative objects" for an inherited schema: operating
cost, effective capability, "Developmental capability: Which further
distinctions and mechanisms become cheaper to acquire?", and
"Reconfiguration capacity: What resources are required to transform the
schema when its inadequacy becomes apparent?" Then: "A schema can be
highly efficient at supporting activities its designers anticipated while
being expensive to transform in response to activities that emerge
through its use. It can be operationally adequate but developmentally
inadequate." It "concerns the **organization of the user's future
possibilities**."

A62 §9.15.6 gives the asymmetry in numbers, stipulated: adding an object
under the schema costs one unit, changing the schema fifty "because
existing operations depend upon it", so "The memory can become
increasingly populated while remaining insufficiently expressive."

## The construction (the assistant's)

[CASE-438](../cases.d/CASE-438.md)'s setting: histories {A, B, C, D}; present demands the t₁
profile (coarsest adequate schema AB|CD), later demands the t₂ profile
(AC|BD). A schema is a partition p with k compiled operations, indexes or
cached views, materialized per class. Each period it must hold

  r(p, k) = c·|p| + m·k·|p| + (W − s·k),

with c the upkeep of a class, m of a compiled operation per class, W the
work of serving the present demands without compiled operations, s the
work each saves.

- **Operational threshold**: r(AB|CD, k), the least budget that serves the
  present demands.
- **Developmental threshold**: B*(k), [CLAIM-571](CLAIM-571.md)'s bottleneck from AB|CD to
  AC|BD by single-history moves, every intermediate schema adequate for t₁
  or t₂, each move rebuilding the compiled operations of each new class
  while the old ones still serve (a transient m·k per new class).

## The run

`python3 -I` on 2026-12-02, a minimax search over the 15 partitions,
exact fractions. Main parameters c = 1, m = ½, W = 6, s = 6/5:

| k | operational r | developmental B* |
|---|---|---|
| 0 | 8 | 9 |
| 1 | 7.8 | 10.3 |
| 2 | 7.6 | 11.6 |
| 3 | 7.4 | 12.9 |
| 4 | 7.2 | 14.2 |

At a budget from 7.2 up to 8, only the consolidated schema (k = 4) serves
the present demands. From 9 up to 14.2, both serve them and only the lean
one (k = 0) can be amended to serve the later demands without a lapse in
service. The consolidated schema is better on the operational frontier
and worse on the developmental one.

**The condition.** The cheapest migration's peak is the split AB|CD →
A|B|CD, which creates two classes, so
B*(k) = 3c + W + (5m − s)k, while r(AB|CD, k) = 2c + W + (2m − s)k.
More compiled operations lower the first threshold and raise the second
exactly when 2m < s < 5m. A sweep of 20,000 random draws (c, m, s and
k ∈ {1, …, 4}) found the separation in 5,445 and agreed with the
condition in all 20,000.

**Controls.**

| control | effect |
|---|---|
| m = 0: compiled operations free to hold and rebuild | B* falls with k (9 → 4.2): better on both frontiers, no separation |
| no transient rebuild | B* = 3c + W + (3m − s)k (9 → 10.2): the separation narrows to 2m < s < 3m and persists here |
| s = ⅘ < 2m | consolidation raises both thresholds: no operational gain to trade |

## What it shows and does not

- **It is built in by one term, and the controls say which.** The
  separation needs upkeep that grows with the classes a migration passes
  through (m > 0) and a saving that beats that upkeep at the present
  schema but not at the migration's peak. That is A62 §9.15.1's
  "Consolidation creates dependencies" given a cost; the construction
  shows it suffices, not that memories have it.
- **Present adequacy does not rank schemas.** Both schemas are adequate
  now; which is better depends on the later demands and the budget, which
  is [CLAIM-754](CLAIM-754.md)'s "no scalar measure ... ranks learners ... independently of
  context" for a schema.
- **Not overconsolidation in [CLAIM-758](CLAIM-758.md)'s sense.** Nothing here is learned
  over time; the comparison is between two designs. [CLAIM-758](CLAIM-758.md)'s signature
  is a time course of one learner. A62 §9.15.5 calls the memory case "an
  architectural analogue" that "supplies a research question rather than
  a demonstration"; this construction answers its possibility half only.
- **Nothing about which schema a user should have.** That needs the later
  demands, which the user "may not yet know" (A41 §4, in [CLAIM-1611](CLAIM-1611.md)).
  The route from this claim to [CLAIM-1611](CLAIM-1611.md) is [ARG-280](../arguments.d/ARG-280.md).

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A5 §9 and A7 §§9, 10.1, 14.2
<!-- inactive-ok-file: CLAIM-1746 — Proposed; cited in the note of 2026-12-05 -->

A7 §9 (lines 2553-2627) states for representations generally what this
claim states for memory schemas, without citing it: "**Proposition V —
Developmental nonuniversality.** Where representational acquisitions alter
the capabilities and subsequent activities of their consumers,
representational adequacy depends not only on present demands but also on
the trajectories those acquisitions enable or foreclose." Its §9.1
construction is a stipulated reversal: two primitives at acquisition cost 10.
A saves 3 per period on the present workload; B saves nothing there but
yields 8 per period from activities it makes reachable. Over ten periods A
nets 20 and B nets −10 on the present workload, or 70 counting what it opens
(the assistant checked the arithmetic). That is [CLAIM-1575](CLAIM-1575.md)'s capability of zero
present utility and positive utility under its own future, with tokens for
capabilities. It adds a witness, not a new result.

A5 §9 (lines 1369-1411) proposes a developmental objective for
representational adaptation, the risk after adaptation plus weighted data,
training, inference, amendment and maintenance costs, and says of the
amendment term: "The amendment term accounts for investments already
embodied in the existing organization", so "The relevant optimum is therefore
not simply a function of the desired endpoint. It also depends on the
developmental path by which that endpoint is reached." A7 §10.1 writes the
transition cost as A(r, r′; z), conditional on the accumulated organization
z: "A representation that would have been preferable if selected initially
may no longer be the preferable representation to adopt." This claim's
construction is a case of that term: the compiled schema's migration cost is
what makes it developmentally inadequate. A7 §14.2 extends the objective over
a horizon of organizational interventions and warns that it "cannot simply
reward performance on whatever tasks the system happens to encounter", since
"A developmental policy could improve its score by narrowing the distribution
of activities to those it already performs well". That warning is
[CLAIM-1746](CLAIM-1746.md)'s. A says the objective "is not offered as a universal welfare
function. It is a formal scaffold". The note is A's reading, relayed by the
assistant (Claude, in this session). No change proposed.
