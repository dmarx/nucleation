---
number: 451
status: Active
formerly:
- CLAIM-tmpuxcp6
title: 'Cycling winning moves is nonintegrability'
statement: >-
  When an organization's record of winning moves cycles, the failure is
  organizational nonintegrability, a property of the strongly connected
  components of its record of wins, distinct from a perspective's own
  preference instability and from switching of the governing regime; it
  becomes organizational tension only when realized as costly reversal
  against demands the organization maintains, and cognitive dissonance only
  when that tension is detected and appraised as aversive; learning can
  relieve it by accommodation, by entrenched precedence or by cheap periodic
  coordination, the first two of which observed coherence does not tell
  apart, and ambivalence and nonintegrability entail neither one another
version: 4
history:
- version: 2
  date: '2026-10-29'
  note: >-
    One sentence added at the eighth status review saying that the
    governance-instability row is a failure of TERM-078's persistence,
    the use the uses edge records. The claim is unchanged.
- version: 3
  date: '2026-10-30'
  note: >-
    LIT-1474 removed from grounds at the nineteenth status review, at
    the status review's ruling (the owner delegated these rulings;
    ADR-057, ADR-058): it is Unavailable and no NOTE reads it, so it
    takes no edge, and the body keeps the citation. A dated note says
    what holds it back. The claim is unchanged.
- version: 4
  date: '2026-11-29'
  note: >-
    Narrowed and adopted at the status review's ruling; the owner asked
    for this audit on 2026-11-29 and assents by merging (ADR-057). The
    note of 2026-10-30 named three gaps, each now answered in the text.
    The statement's "which observed coherence does not tell apart" now
    reads "the first two of which observed coherence does not tell
    apart", as the body already said, since periodic coordination keeps
    the cycle in the record. The statement now places nonintegrability
    in the strongly connected components of the record of wins, and the
    body says why (NOTE-1156). The governance-instability diagnostic,
    which read "does control keep switching so no course is sustained?",
    now asks whether one stationary rule over the declared state
    reproduces the switching, so that Sato and Crutchfield's fixed rules
    (THEORY-936) fall under realized nonintegrability. Premise CLAIM-434
    is Active, no entry objects, and CLAIM-440 and TERM-076 carry its
    narrowing of ambivalence. Status Proposed to Active.
role: thesis
warrant: interpretive
defeated_if: >-
  Cognitive dissonance, measured by marks the dissonance literature
  accepts, that tracks the minimum feedback-arc fraction of an
  organization's record of wins without any realized reversal or
  arbitration cost, so that the structural fact suffices and the
  conditional steps are idle; or a case where preference instability,
  collective nonintegrability and governance instability cannot be told
  apart by the diagnostics this claim names.
tags:
- motivation
- emotion-and-affect
- game-theory
date: '2026-10-23'
line:
- organizational-affect
- distributed-agency
works:
- governance-of-becoming
- organizational-origins-of-misalignment
uses:
- TERM-077
- TERM-078
rests_on:
- CLAIM-434
complements:
- CLAIM-440
- CLAIM-368
- CLAIM-358
- CLAIM-364
- CLAIM-198
- CLAIM-448
summary: >-
  The owner's, 2026-10-23, quoting "A potential exists exactly when the
  finite relation of observed wins is acyclic": "rather than asserting
  potentials always have to exist, could we characterize cycles as a kind
  of internal tension or cognitive dissonance? preference/perspective/will
  instability?" Worked through the same day (workbench entry of
  2026-10-24, U13). The record never asserted that potentials exist
  ([TERM-077](../terms.d/TERM-077.md), [CLAIM-434](CLAIM-434.md)); this says what a cycle is when one does not, and
  keeps the structural fact apart from tension and from dissonance.
---

<!-- inactive-ok-file: CASE-366 — new on 2026-11-22; the executed-study agenda model, cited in the note of 2026-11-22 -->
<!-- inactive-ok-file: THEORY-931 THEORY-936 THEORY-938 LIT-1474 — Proposed or Unavailable; learning-in-games readings and the dissonance model, cited with no edge -->

# CLAIM-451: Cycling winning moves is nonintegrability

## The claim

The owner, 2026-10-23: "rather than asserting potentials always have to
exist, could we characterize cycles as a kind of internal tension or
cognitive dissonance?"

The record already says when a potential exists: exactly when the finite
relation of observed wins is acyclic ([TERM-077](../terms.d/TERM-077.md), [CLAIM-434](CLAIM-434.md)). What it lacked
was a reading of the cyclic case.

**The structural fact.** Three perspectives, each transitive: productivity
W ≻ R ≻ S, recovery R ≻ S ≻ W, belonging S ≻ W ≻ R. Pairwise majority
decides W over R, R over S and S over W. No strict ordering agrees with all
three wins, though no perspective is inconsistent: Condorcet's cycle. Call
a set of locally effective relations that no single transitive ordering
over the declared options can represent *organizationally nonintegrable*.
Its degree, under declared weights, is the minimum weighted feedback-arc
fraction of the window's wins, zero exactly when an ordinal potential
exists ([TERM-077](../terms.d/TERM-077.md)). Not the cyclic part of a Hodge decomposition, which can
be nonzero on an acyclic record ([CLAIM-434](CLAIM-434.md)).
Every cycle lies within one strongly connected component of the win graph,
since its options reach one another, and collapsing the components leaves an
acyclic quotient ([NOTE-1156](../notes.d/NOTE-1156.md)). So nonintegrability is a fact about the
components, and its degree is theirs: no arc between components needs
reversing. An ordinal potential over the components always exists one level
up, but it orders sets of options, not the declared options, and is not a
potential in [TERM-077](../terms.d/TERM-077.md)'s sense.

**Three instabilities, not one.**

| kind | where it lies | diagnostic |
|---|---|---|
| preference instability | one perspective reverses its own ordering | does the same process reverse under matched conditions? |
| collective nonintegrability | perspectives' rankings combine into cyclic decisions | can all contested wins fit one ordering? |
| governance instability | the governing regime switches over time | does the rule assigning control change, so that no one stationary rule over the declared state reproduces the switching? |

The Condorcet example has the second and neither of the others. A fixed
cyclic rule need not oscillate if the sequence of choices that would
traverse the cycle never arises; conversely, governance can oscillate
while each moment's decisions admit an ordering. That is a failure of
persistence in [TERM-078](../terms.d/TERM-078.md)'s sense: each window has a potential, and they are
different orderings.
Switching of control alone is not governance instability: Sato and
Crutchfield's fixed learning rules switch control with no change of rule
([THEORY-936](../theory.d/THEORY-936.md), the note of 2026-10-24), and on this table that is realized
collective nonintegrability, a fixed rule traversing a cycle. Where the
state is not declared, the two rows cannot be told apart, and the claim
does not apply.

**From structure to tension to dissonance.** Cyclic structure ≠ realized
cycling ≠ costly tension. A cycle becomes organizational tension when each
win undoes the last: recurrent arbitration, reversed commitments,
switching costs, abandoned courses. Even realized cycling can be healthy,
as legitimate alternation of work, rest and company is, so the line
between periodic coordination and costly reversal needs reference to the
demands maintained ([TERM-060](../terms.d/TERM-060.md), [CLAIM-368](CLAIM-368.md)'s frustration), not graph theory.
Dissonance is a further step: on the action-based model (Harmon-Jones),
conflicting cognitions are aversive chiefly when they imply incompatible
actions. That fits, but only conditionally: unresolved consequential
conflict plus its detection and aversive appraisal can yield dissonance.
Dissonance can also arise with no three-option cycle, from acting against
a belief. "Cognitive dissonance" keeps its psychological meaning;
nonintegrability and tension name the substrate.

**What learning does to a cycle.** Learned governance ([CLAIM-443](CLAIM-443.md)) need
not remove a cycle. It can

- accommodate: a conditional policy over richer contexts admits an
  ordering that the projected labels did not;
- entrench: one perspective learns to dominate, choices become
  transitive, dissent goes frustrated or loses access;
- coordinate: a cheap, predictable periodic schedule keeps the cycle.

The first two can produce the same acyclic record, so observed coherence
cannot distinguish accommodation from suppression ([CLAIM-364](CLAIM-364.md);
[CLAIM-448](CLAIM-448.md)).

**Ambivalence is not nonintegrability.** Ambivalence is coexisting
evaluations of opposed significance. It occurs where one perspective
consistently prevails, and a cycle need not involve opposed valences at
all. [CLAIM-440](CLAIM-440.md)'s reading of ambivalence as "no ordering prevails" should be
narrowed accordingly ([CLAIM-440](CLAIM-440.md)'s note of 2026-10-23).


The action-based model of dissonance is [LIT-1474](../literature.d/LIT-1474.md), unread.

## What it does not say

- That a potential is the default and a cycle a pathology. They are
  regimes.
- That the degree of nonintegrability measures tension or felt discomfort.
  How it relates to arbitration cost, reversal frequency, persistence,
  negative affect and reported dissonance is empirical.

## Note of 2026-10-24: at which level a cycle lies, and a fourth relief

From the evaluation and learning-in-games readings filed the same day.
- **Mean dynamics and runs.** A cycle in the mean dynamic is not a cycle in
  any actual run. Cross learners lock on to a pure profile even in matching
  pennies ([THEORY-938](../theory.d/THEORY-938.md)). Conversely, Sato and Crutchfield's fixed
  learning rules produce cycles and chaos with no switching of regime
  ([THEORY-936](../theory.d/THEORY-936.md)). An apparent alternation between cooperation and
  competition can be one chaotic regime, which bears on the
  governance-instability row of this claim's table.
- **Level.** Collapsing each strongly connected component of the win graph
  to a point leaves an acyclic quotient ([NOTE-1156](../notes.d/NOTE-1156.md)). So an ordinal
  potential always exists one level up, and this claim should say whether
  its cycles lie within components or between them. The minimum
  feedback-arc fraction and the component structure are different facts.
- **Any cycle can arise.** Where parties can recognize each other before
  the outcome is fixed, every pattern of wins and losses is realizable
  ([THEORY-926](../theory.d/THEORY-926.md)).
- **A fourth way to relieve nonintegrability.** In matching pennies, a
  harmonic game, LOLA's learning-aware learners settled at the mixed
  equilibrium where naive learners kept cycling ([THEORY-931](../theory.d/THEORY-931.md)). Taking
  account of how the others learn joins accommodation, entrenchment and
  periodic coordination. Mixing, as the value between populations orders
  hull-nested populations, is a related route ([THEORY-944](../theory.d/THEORY-944.md)).

## Note of 2026-10-30: what holds it back

Its own note of 2026-10-24 is unanswered. Sato and Crutchfield's fixed
learning rules ([THEORY-936](../theory.d/THEORY-936.md)) give switching of control with no switching of
regime, so the governance-instability diagnostic, "does control keep
switching", fires on a fixed rule too, and the claim does not yet say how
to tell the two apart, which is the second half of its defeated_if. It also
does not say whether its cycles lie within strongly connected components or
between them ([NOTE-1156](../notes.d/NOTE-1156.md)), and its title says observed coherence cannot tell
the three reliefs apart where the body says that holds for accommodation
and entrenchment only.

## Note of 2026-11-22: nonintegrability degree computed in the agenda model ([LEAD-123](../leads.d/LEAD-123.md))

The executed study [CASE-366](../cases.d/CASE-366.md), built for [CLAIM-448](CLAIM-448.md), computes this
claim's nonintegrability degree, the minimum feedback-arc fraction, on the
admitted record: it is zero exactly when the admitted record is acyclic and 1/3
on the full cycle. The study makes selective admission a further route to an
acyclic record, beside this claim's accommodation, entrenchment and periodic
coordination, and like those three it is one that observed coherence alone
cannot tell apart from genuine integration. The study does not measure felt
tension or arbitration cost; as this claim says, how the degree relates to those
is empirical. No status changes.
