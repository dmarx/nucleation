---
number: 1575
status: Active
formerly:
- CLAIM-tmp9ak24
title: A capability's utility is coverage under its own future
statement: >-
  The utility of a new capability for an inquiry is the coverage it adds
  under the distribution of questions the inquiry will reach once it has
  the capability, the sum over those questions of its excess readiness
  over the best already held; this equals the excess under the present
  distribution whenever acquiring the capability leaves the distribution
  unchanged, and not in general otherwise, and a capability that opens
  questions the inquiry could not otherwise reach can have zero utility
  under the present distribution and positive utility under its own; it is
  measured on the distribution the capability brings about, and is not the
  change in total coverage, which also counts the coverage that newly
  reached questions draw away from the old
version: 2
history:
- version: 2
  date: '2026-11-30'
  note: >-
    Narrowed and promoted to Active at the status review the owner's go of
    2026-11-30 ("otherwise, go"), answering the assistant's
    recommendations of that day (ADR-057), with its premise CLAIM-1042
    promoted in the same pass. Its demonstrated warrant was checked by
    rerunning the worked example under python3 -I (0 and 0.27). "Only
    when" became "whenever ... and not in general otherwise": a capability
    dominated everywhere adds nothing under either distribution even when
    it moves the distribution. The statement now says that the utility is
    not the change in total coverage (0.045 in the worked example). The
    owner's "yeah, exactly" of 2026-11-29 is the assent.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the worked example; or a showing that the
  distribution of questions an inquiry reaches cannot depend on the
  capabilities it holds, so that the two distributions always coincide.
tags:
- cognition
- epistemology
- mathematics
date: '2026-11-29'
line:
- learning-and-inquiry
- readiness
- formal-apparatus
rests_on:
- CLAIM-1042
bears_on:
- QUESTION-558
summary: >-
  The assistant's, filling a gap in the owner's turn of 2026-11-29: its
  three formulations are joined by "i.e.", but predicting the utility of a
  new capability needs more than predicting the neighbourhood of
  questions. With [CLAIM-1042](CLAIM-1042.md)'s coverage, the utility is the capability's
  excess readiness integrated over the distribution of future questions,
  and that distribution itself moves when the capability is acquired. The
  wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmpdl9xj TERM-tmp8qhth THEORY-tmp7abpp THEORY-tmpai69u THEORY-tmpbstvu THEORY-tmpizbne THEORY-tmprajhg — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-1576 — Proposed, Open or new; the coverage claim this extends, the question, the alternatives and the claim that uses this -->

# CLAIM-1575: A capability's utility is coverage under its own future

## The gap

The owner's turn says that inferring an inquiry's momentum is predicting
the neighbourhood of questions it will reach, which is predicting the
utility of a new capability. The second step needs more than the first.
To value a capability one must know the questions coming, and also how
ready the capability would make the inquiry for each. One must also know
whether holding the capability changes which questions come.

## The derivation

Take [CLAIM-1042](CLAIM-1042.md)'s coverage. An inquiry holds capabilities E, each with a
readiness r_i(q) for each question q. With μ a distribution over the
questions it will reach, its coverage is

  C(E; μ) = Σ_q μ(q) · max_{i∈E} r_i(q).

Adding a capability p adds Σ_q μ(q) · max(0, r_p(q) − max_{i∈E} r_i(q)),
[CLAIM-1042](CLAIM-1042.md)'s excess, **if μ is the same with and without p**. But which
questions an inquiry reaches depends on what it can already do: a finding
becomes a specification for later inquiry ([CLAIM-470](CLAIM-470.md)). Write μ_E for the
distribution the inquiry reaches holding E. The utility of p is then

  U(p) = C(E ∪ {p}; μ_{E∪p}) − C(E; μ_{E∪p}),

the excess under the distribution p itself brings about. It reduces to
[CLAIM-1042](CLAIM-1042.md)'s excess under μ_E exactly when μ_{E∪p} = μ_E.

**Worked example** (checked with `python3 -I`):
- Two capabilities a and b, three questions q1, q2 and q3. Neither a
  nor b reaches q3, so μ_E = (0.5, 0.5, 0).
- A new capability p is weak on q1 and q2 (readiness 0.3 against a's 0.8
  and b's 0.7) but strong on q3 (0.9). Holding p makes q3 a question the
  inquiry reaches: μ_{E∪p} = (0.35, 0.35, 0.30).
- Under μ_E, p adds 0. Under μ_{E∪p}, it adds 0.27.

## What follows

"Predicting the utility of a new capability" is a counterfactual
prediction about the inquiry's own course: where it would go if it had
the capability. The second formulation in the turn, the neighbourhood of
questions, is the special case in which the capability does not move the
inquiry. [CLAIM-1576](CLAIM-1576.md) builds on this.

## What it does not say

Not that μ can be known. Only that it is the quantity the turn's third
formulation needs.

## Note of 2026-11-29: the owner, "yeah, exactly"


The owner quoted this claim's point, that a capability's value has to be
measured on the distribution it brings about, and answered "yeah,
exactly". The owner then built [CLAIM-1580](CLAIM-1580.md) on it. The status is
unchanged; the owner's endorsement is recorded here so that a later
status decision can cite it.

## Note of 2026-11-29: a held neighbour, found on recheck

<!-- inactive-ok-file: CLAIM-756 CLAIM-754 — Proposed; held claims found on the second search -->

[CLAIM-756](CLAIM-756.md) (A's, from the exchange "Topological protection explained",
2026-11-19) holds the learning-side form of this claim: "an acquisition
can be worth making for what it does to the cost of other acquisitions",
and valued only on a fixed task distribution it "can show a loss". This
claim is the same point for coverage of questions: valued on the present
distribution, a capability that moves the distribution is mispriced.
[CLAIM-754](CLAIM-754.md)'s inquiry frontier, what a learner can formulate and pursue, is
the frontier that, on [CLAIM-1576](CLAIM-1576.md), the second kind of capability moves.
The first search, for "momentum", "intelligence" and "capability before
need", missed both; this is a corroborating parallel, recorded as a note
with no edge.

## Note of 2026-12-04: readings from the exchange on developmental active learning

- **EPIG ([THEORY-tmpbstvu](../theory.d/THEORY-tmpbstvu.md)).** EPIG values a label by its predictive
  information on a target distribution the practitioner supplies and holds
  fixed. That is this claim's present-distribution special case. A question
  outside the target's support, like q3 here, counts for nothing. The
  exchange proposes an "endogenous-target extension" of EPIG, distinguishing
  "information gained about a target from the formative activity that makes
  the target accessible". Those are this claim's two quantities: excess
  readiness and the distribution the capability brings about. The extension
  is mapped here and not filed apart.
- **Learned expected-error reduction ([THEORY-tmp7abpp](../theory.d/THEORY-tmp7abpp.md)).** It values labels
  under a fixed test set, where the two valuations coincide by construction.
- **Colas et al. ([THEORY-tmpizbne](../theory.d/THEORY-tmpizbne.md)).** Acquiring language opens goals
  unreachable before, an unmeasured instance.
- **Golovin and Krause, and Russell and Wefald ([THEORY-tmprajhg](../theory.d/THEORY-tmprajhg.md),
  [THEORY-tmpai69u](../theory.d/THEORY-tmpai69u.md)).** Both exclude what this claim is about: selections that
  change the distribution, and computations whose value outlasts the
  decision.
- **New entries.** The exchange's developmental acquisition function
  ([TERM-tmp8qhth](../terms.d/TERM-tmp8qhth.md)) is this claim's utility in expectation over outcomes, less
  cost. Its decomposition ([CLAIM-tmpdl9xj](CLAIM-tmpdl9xj.md)) splits the change in total
  coverage that this claim distinguishes from utility.
