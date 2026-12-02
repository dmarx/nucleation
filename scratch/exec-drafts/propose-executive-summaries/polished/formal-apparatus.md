---
status: Proposed
title: 'Formal apparatus'
date: '2026-12-02'
tags: [mathematics, philosophy-of-science, complex-systems]
line: [formal-apparatus]
summarizes: [SYNTHESIS-088]
bears_on: [QUESTION-252, QUESTION-232, QUESTION-505, QUESTION-508, QUESTION-516, QUESTION-517]
---
<!-- inactive-ok-file: SYNTHESIS-088 SYNTHESIS-119 SYNTHESIS-075 SYNTHESIS-079 SYNTHESIS-076 SYNTHESIS-074 SYNTHESIS-082 SYNTHESIS-077 SYNTHESIS-081 SYNTHESIS-071 SYNTHESIS-108 SYNTHESIS-107 — Proposed; the account this summarizes, its parts, and the part account it does not yet integrate -->
<!-- inactive-ok-file: CLAIM-762 CLAIM-803 CLAIM-841 CLAIM-817 CLAIM-850 CLAIM-840 CLAIM-845 CLAIM-829 CLAIM-954 CLAIM-955 CLAIM-779 CLAIM-773 CLAIM-783 CLAIM-1227 CLAIM-612 CLAIM-811 CLAIM-1087 CLAIM-1285 — Proposed; the claims the summary reports or lists as load-bearing -->
<!-- inactive-ok-file: LEAD-030 — Done; the lead that ran the genres laboratory, cited in the workshop notes -->
<!-- inactive-ok-file: TERM-142 TERM-151 TERM-135 TERM-136 TERM-140 TERM-139 TERM-153 TERM-154 CASE-296 CASE-367 CASE-231 CASE-240 CASE-303 — Proposed; terms and cases the summary is stated in or lists as load-bearing -->

# Formal apparatus

## The question

Which mathematical structures characterize the kinds of organization the
record studies, what does each keep and what does each forget? The line
draws on information theory, dynamical systems, sheaves and category
theory, statistical inference, representation theory and the mathematics
of constraint satisfaction. It does not assume these give
interchangeable descriptions of organization. It asks, case by case,
which structure captures which achievement, what its invariants
preserve, and what distinctions using it can hide.

The record keeps such results in a line of their own, held as a second
line by the general results that a substantive line borrows, so that a
theorem survives whatever happens to the interpretation it was first
used for (ADR-040).

## Where it has got to

The line's account (SYNTHESIS-088) reads it as eighteen part accounts,
and a nineteenth added later, sparsely linked. It is a collection of
general results more than one argument. Its parts meet in two places:
where an effective description's adequacy meets its response to
intervention, and where resource budgets meet the joint satisfiability of
demands. What the results share is a method: each separates two
achievements that a looser account would run together. No link between
the parts passed the record's test for being filed as a claim of its
own.

**How much information is not how it is organized.** The record holds
that equal entropy does not imply equal relational structure, and that a
collection of local entropies need not settle whether the local
descriptions fit together globally (CLAIM-043). Scalar measures of
uncertainty are therefore not measures of organization.

**A description is adequate only to a stated regime.** Whether a
simplified description is good enough can be settled only once one says
for what: the system, the queries put to it, the interventions allowed,
the resource bounds, the tolerance and the horizon (the
effective-description regime, TERM-065). The record holds that two
objects can agree on every probe in a restricted family without being
the same (CLAIM-264), and that a factorization fixes a latent structure
only up to a change of coordinates, a gauge (CLAIM-148). What the
observations cannot fix is then known, and one can ask what further
observation would fix it.

**Refinement improves some things and not others.** For a fixed
distribution of states, of interventions and of outcomes, the record
holds that refining a description cannot increase how much it falls
short of sufficiency for that outcome, while informational closure, a
description's autonomy as a dynamics of its own, is monotone in neither
direction: a closed description can have an unclosed refinement whose
own refinement is closed again (CLAIM-409).

**Ordinary behaviour does not fix the response to intervention.** This is
the line's central result. The record holds that a coarse-graining can
be exactly closed under the system's ordinary dynamics and still lose
information about the response to an intervention on those dynamics
(CLAIM-407); that the standard notions of causal abstraction all accept
such a coarse-graining (CLAIM-399); and that recovery after
perturbations of state cannot show where the mechanism that maintains
the recovery is realized, since an outside controller can reproduce it
under every such perturbation (CLAIM-522). Only interventions on the
mechanisms of production separate the two. Together these give
mathematical content to the difference between describing what an
organization does and identifying the organization that does it.

**Local fit and global realization need different tests.** The record
holds that compatible local sections of the event sheaf always glue, so
where a body of local descriptions has no global realization the
obstruction lies in its supports or distributions (CLAIM-131). Whether
several demands can be met together is decided against a declared
structure of comparison: they are compatible exactly when no cycle of
them exceeds its tolerance (CLAIM-538), and failure can be certified by
a set of multipliers (CLAIM-365). None of this says which demands
deserve to be met.

**Symmetry does not give conservation for free.** The record holds that
not every invariance yields a Noether-style conservation law (CLAIM-093),
and that under Markov reconstruction kernels an observable keeps its
expectation exactly when it is harmonic, with drift bounded under
approximate harmonicity; on a finite irreducible chain only constants are
harmonic (CLAIM-107).

**A budget changes the geometry of what is reachable.** Reaching a
configuration can cost more than holding it: the threshold of a
transition is the least peak requirement over admissible paths
(CLAIM-571). Under peak costs on reversible moves, those thresholds nest
the configurations reachable within each budget into one tree, while
under additive costs they need not (CLAIM-581). How costs compose
decides what can be treated as equivalent.

**When a pattern earns a name.** The record holds a criterion: a
candidate structure is worth naming as a unit when its effect-to-noise
ratio outruns the cost of keeping it, provided the model stays regular
where the candidate is switched off (CLAIM-154), and holds that the same
rule overcharges singular models (CLAIM-188). A spectral gap makes a
subspace definite, not a direction within it (CLAIM-164). The owner
proposed that collapsing differences that do not matter is how classes
come to be new distinctions, substantively so only where the classes are
closed under the system's own operations and reused (CLAIM-762). The
owner's example, genres and audiences found by engagement data, came with a
proposed laboratory (CASE-296). It has since been run as a simulation
(CASE-367): in it, classes reshaped preferences only when a platform
used them, and only engagement under randomized exposure told inferred,
used and preference-shaping classes apart (CLAIM-954), while fit and
stability favoured clusters that exposure itself had made (CLAIM-955).
Both findings are empirical and Proposed, and neither is yet in the
line's account.

**A power law does not identify its mechanism.** A part account filed on
2026-11-21 (SYNTHESIS-119), which the line's account does not yet
integrate, holds the newer work on scaling. Its thesis is that a
power-law distribution does not name the process that produced it, and a
shared power law does not show a shared mechanism (CLAIM-803). Many
routes produce one: cumulative advantage, but only with attachment
linear in size and continual entry of new units (CLAIM-817); critical
branching; first passage; mixtures of rates; geometry. Nor does a power
law indicate criticality: symmetry, flux, growth, coarsening and broad
relaxation spectra remove a characteristic scale with no tuned
transition (CLAIM-841). "Scale-free" itself has three senses that
come apart, a heavy-tailed distribution, a scale-covariant law and a
power-law spectrum (TERM-142). Answering the owner's question whether
scale-free behaviour at transitions is chaos or self-similarity
(QUESTION-516), the assistant showed that chaos, criticality and a
cascade through scales are distinct, each occurring without the others
(CLAIM-850).

The owner conjectured that criticality and power laws often appear as a
bulk separated from a low-mass long tail below the transition
(CLAIM-840). The record holds it in two readings, as alternatives for
the owner to choose between. Read as a gap in support, a continuous
transition does not show it (CLAIM-845); read as a separation of scales,
in which the bulk keeps a fixed scale while the tail's cutoff grows
without bound, it does (CLAIM-829). Most of this part is demonstrated
and Proposed: derived, but not yet adopted.

## Its standing

The account (SYNTHESIS-088) is Proposed: drafted and offered, its
mapping not yet reviewed. It was written on 2026-11-11 and last revised
on 2026-11-23, when it integrated about 240 entries. The line now has
about 490 in force, and the account does not reach about 300 of them.
Some of those are in SYNTHESIS-119; most were filed later and argue first
in another line. They include about thirty Active, demonstrated results
filed since, for example on budgets that follow use (CLAIM-921) and on
what linear tests of a representation can see (CLAIM-1163).

The core told above is held. Every claim in the sections on
information, adequacy, refinement, intervention, gluing, conservation,
budgets and naming is Active, and demonstrated by proof or construction.
The owner's reification hypothesis (CLAIM-762), the genres laboratory
and its findings, and the scaling part are Proposed: offered on evidence
that is suggestive rather than settling.

Eighteen Proposed entries of the line are load-bearing, with five or
more entries resting on each. They are functionally held and the first
candidates for promotion at the next status review. Most are outside the
account. They are: how much a feature keeps of its start under repeated
restatement (CLAIM-779; 19 relying entries) and how drift splits by how
each feature is copied (CLAIM-773; 14), both demonstrated; drift bounded
by enforced predicates (CLAIM-783; 8); memes as characteristic values of
perspectives (CLAIM-1227; 8); survivor statistics that settle while
failure is certain (CLAIM-612; 7); the relaxation rate a learning
coefficient does not fix (CLAIM-811; 6); a co-adapting standard that
converges to no target (CLAIM-1087; 5); memetic fidelity as preserved
relations (CLAIM-1285; 5); the terms direction of fit (TERM-151; 16),
hyperribbon (TERM-135; 15), dimension of a representation (TERM-136;
12), sloppy (TERM-140; 6), relevant, irrelevant and marginal (TERM-139;
5), certificate (TERM-153; 5) and witness (TERM-154; 5); and three
constructions, two viable regimes with an absorbing failure (CASE-231;
9), the debugger's test (CASE-240; 9) and a branching-process cascade
(CASE-303; 9).

## What is open

- **Which conditions on an effective description can fail while the
  others hold**: predictive sufficiency, independence of what is left
  out, closure, fidelity and tractability (QUESTION-252). This is where
  a description good for prediction may still miss what governs
  intervention.
- **Whether information-based coarse-graining finds the
  renormalization-group variables** where they were not known
  beforehand (QUESTION-232).
- **What fixes a mechanism's exponent** (QUESTION-505), and **why some
  systems reach scale invariance untuned** while others need tuning
  (QUESTION-508).
- **Whether a system's effective dimensions agree**: its stiff Fisher
  directions, its predictive states, its relevant renormalization
  directions and its fractal dimension (QUESTION-517).
- **Which reading of the bulk-and-tail conjecture** is the owner's
  (CLAIM-840).
- **Whether reification is a general mechanism** of how organizations
  develop (CLAIM-762), beyond the simulation.

## What would move it next

- **Separating constructions** for the conditions on an effective
  description: for each, a case that meets the other four and fails it,
  or a proof that the others entail it (LEAD-173).
- **A protocol for reading a power law's mechanism** from its cutoff,
  rescaled distributions, dynamics and response to a symmetry-breaking
  field (LEAD-209), and **tracking the cutoff rather than the exponent**
  as a sign of an approaching transition (LEAD-211).
- **Computing the effective dimensions of the two-dimensional Ising
  model** at and away from its critical point (LEAD-208).
- **A synthesis review of the line**, to integrate SYNTHESIS-119, the
  genres laboratory and the entries filed since 2026-11-11, and to test
  whether the load-bearing drift results form a part of their own.

## Where to read more

The line's account is SYNTHESIS-088. Its larger parts are SYNTHESIS-075
(effective descriptions), SYNTHESIS-079 (intervention and closure),
SYNTHESIS-076 (reaching under a budget), SYNTHESIS-074 (joint
satisfiability), SYNTHESIS-082 (gluing), SYNTHESIS-077 (invariants),
SYNTHESIS-081 (when a structure is worth naming), SYNTHESIS-071
(conservation) and SYNTHESIS-108 (how an equivalence becomes a unit).
SYNTHESIS-119, power laws and scaling, is a part account not yet
integrated. The genres laboratory is CASE-367. The leads are LEAD-173,
LEAD-209, LEAD-211 and LEAD-208.

---

## Workshop notes

### Changes from A's draft

- SYNTHESIS-119 is now told as a part account SYNTHESIS-088 does not
  integrate (audit D15 (c)), and its content is told more fully: the
  routes to a power law (CLAIM-817, CLAIM-841), the senses of
  "scale-free" (TERM-142), chaos against criticality (CLAIM-850, the
  assistant's, answering the owner's QUESTION-516) and the owner's
  bulk-and-tail conjecture (CLAIM-840) with its two readings (CLAIM-845,
  CLAIM-829), the owner's choice. A had only CLAIM-803 and TERM-142.
- TERM-065 is the effective-description regime, not "an effective
  description"; the sentence now says so.
- CASE-296's laboratory has been run (LEAD-030, Done; CASE-367,
  CLAIM-954, CLAIM-955, Proposed, empirical). A proposed it as a next
  step. It is now reported as done, and outside the account.
- The account's lag is stated: about 300 of the line's roughly 490
  in-force entries are outside it, including the load-bearing drift
  results (CLAIM-779, 773, 783) and terms (TERM-151, 153, 154), which no
  account integrates. A's "newer work ... needs integration" now names
  this.
- A's CLAIM-131 gloss ("distinguishes compatibility, global extension and
  distributions") is replaced by the claim's statement; CLAIM-538 is told
  by its statement (holonomy within tolerance).
- Open items now each cite an entry: QUESTION-252 (for A's "when a
  description sufficient for prediction preserves what intervention
  needs"), QUESTION-232 (A's coarse-graining item), and SYNTHESIS-119's
  questions QUESTION-505, 508, 517. A's items on invariants, on
  transport, and on SYNTHESIS-107's chain have no QUESTION, CLAIM or
  LEAD and go to the gaps. A's "when a relational structure supplies a
  meaningful unit" is carried by CLAIM-762's open standing.
- "What would move it next" cites LEAD-173, 209, 211 and 208. A's
  methodological advice ("develop through separating results"; "make
  invariances explicit"; "do not present a conjunction as a theorem") is
  cut: no lead holds it, and it restates ADR-040 and the account's
  "what it does not say".
- A's description of the load-bearing entries is kept, with each glossed
  from its title and the count checked against
  docs/reports/pending-decisions.md.

### Gaps for the record

- **Synthesis revision.** SYNTHESIS-088 lacks SYNTHESIS-119 (and
  SYNTHESIS-107, a proposed chain across formal-apparatus, realizability
  and learned-structure), CASE-367 and its claims, and about 270 further
  in-force entries filed since 2026-11-11, including about thirty Active,
  demonstrated results and the load-bearing drift cluster (CLAIM-779,
  773, 783) and specification terms (TERM-151, 153, 154), which no
  account integrates. Fill: a version 4 of SYNTHESIS-088, likely with
  new part accounts (drift under restatement; specification and
  certificates), at a synthesis review.
- **A note on SYNTHESIS-108 or CLAIM-762** recording CASE-367's result,
  if none exists.
- **Which invariants suit which senses of organization** (A's open
  item). No question holds it. Fill: a QUESTION, A's wording, offered;
  or drop it as too broad to answer.
- **What transport preserves distinctions across contexts,
  representations or budgets** (A's open item). It is pragmatic-transport's
  subject; no question on this line holds it. Fill: none here, unless the
  owner wants a formal-apparatus question.
- **Whether SYNTHESIS-107's chain from equivalence to capability is one
  mechanism** (A's open item). SYNTHESIS-107 says the record does not
  assert the chain. Fill: a QUESTION, offered.

### For the owner

- The account integrates under half of the line's in-force entries. The
  summary says so; a synthesis review of formal-apparatus before filing
  this EXEC would make it a faithful reading of the line and not only of
  its 2026-11-23 account.
- CLAIM-840's two readings (CLAIM-845, CLAIM-829) wait on the owner's
  choice.
