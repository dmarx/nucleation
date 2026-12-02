---
status: Proposed
title: 'How training finds structure'
date: '2026-12-02'
tags: [learning-theory, representation-learning, loss-landscapes]
line: [learned-structure]
summarizes: [SYNTHESIS-030]
bears_on: [QUESTION-039, QUESTION-217, QUESTION-220, QUESTION-363, QUESTION-069, QUESTION-466, QUESTION-514, QUESTION-493, QUESTION-495]
---
<!-- inactive-ok-file: SYNTHESIS-030 SYNTHESIS-120 SYNTHESIS-026 SYNTHESIS-029 SYNTHESIS-028 SYNTHESIS-034 SYNTHESIS-097 SYNTHESIS-096 SYNTHESIS-105 — Proposed; the account this summarizes, its parts, and the part account it does not yet integrate -->
<!-- inactive-ok-file: CLAIM-367 CLAIM-555 CLAIM-698 CLAIM-696 CLAIM-797 CLAIM-799 CLAIM-827 CLAIM-808 CLAIM-834 CLAIM-697 CLAIM-695 CLAIM-754 CLAIM-758 CLAIM-1086 CLAIM-1406 CLAIM-1381 CLAIM-1387 CLAIM-1446 CLAIM-1397 CLAIM-1393 CLAIM-811 — Proposed; the claims the summary reports, cited where it reports them -->
<!-- inactive-ok-file: CASE-270 CASE-271 CASE-399 CASE-416 CASE-357 CASE-404 DISTINCTION-001 — Proposed; cases and a distinction the summary reports or lists as load-bearing -->
<!-- inactive-ok-file: TERM-131 TERM-135 TERM-136 TERM-140 TERM-185 — Proposed; the record's terms the summary is stated in or lists as load-bearing -->
<!-- inactive-ok-file: CASE-272 SYNTHESIS-025 SYNTHESIS-107 SYNTHESIS-108 SYNTHESIS-128 — Proposed; cited in the workshop notes -->

# How training finds structure

## The question

A trained network acquires distinctions, reusable computations and
capabilities that its training objective never names. What sets which
structures form, in what order and when, and what does forming them do
to what the network can learn next (QUESTION-039)? The line also asks
the prior question of whose learning it is: which conditions belong to
the trained network and which to the larger system of model, optimizer
and data that trains it.

The line's account (SYNTHESIS-030) is frank that this is not yet one
inquiry. It reads the line as several inquiries that barely relate:
whose a learner's demands are and whether they conflict, when structure
is acquired, whether optimal representations nest, whether trained
solutions are connected, when a learned distinction is a concept, what
modes describe, and how latent capability is elicited. They meet mostly
through the questions about acquisition, and the account names the line
a candidate to split. What follows keeps that shape: the parts in turn,
with what one gives another where an entry says so.

## Where it has got to

**Whose objective it is.** The owner argued that an objective imposed
from outside can become a goal of the training organization, through
its role in selecting, stabilizing and reproducing what it rewards; that
outside origin does not disqualify it as a goal, but does not show the
network governs or endorses it (CLAIM-356). That is held. The owner's
further correction, that whether a training condition belongs to the
network depends on which unit is individuated and whose jurisdiction
governs the updates, so that in ordinary training most of that
governance falls to the optimizer, model and data together, is Proposed
(CLAIM-367). Which objective, if any, a trained model then maintains as
its own is an open empirical question (QUESTION-466).

**Conflict between demands survives a change of description.** A learner
under several losses can face demands that pull different ways. The
record holds, by proof, that whether some direction lowers all the
losses at once survives any smooth invertible change of coordinates,
while the signs of ordinary gradient inner products do not (CLAIM-366),
and that the verdict is the same across every function-preserving
symmetry of the network, such as permuting units (CLAIM-629). The owner
proposed that this compatibility structure and the singular geometry of
the loss landscape are one object (CLAIM-555).

A constructed case tests where frustration is relieved. In a toy model
of superposition with six features squeezed into two dimensions, moving
from the five-feature to the six-feature arrangement strictly enlarges
which features can be satisfied together, for tolerances in a stated
range (CASE-197). The Bayesian posterior makes that move as data grows;
whether training does is what a later study settled. Across 1,008 runs
of plain stochastic gradient descent over wide ranges of data, batch
size, rate, initialization and length, training never reached the
six-feature arrangement (CASE-402). The record holds that for this model
the transition is inaccessible to gradient descent, not merely unreached
at one setting (CLAIM-1057), and holds the mechanism: the dropped
feature receives exactly zero gradient, so no setting revives it
(CLAIM-1098). The same study found that sampling the posterior does not
confirm the critical sample sizes the published formula gives
(CLAIM-1162). So the relief the case computes is the posterior's, and
the order in which training meets organizations need not follow the
posterior's order, which is what the record still asks in general
(QUESTION-363).

**Optimal representations need not nest.** One might expect learning to
refine a single hierarchy, coarse distinctions first and finer ones
inside them. The record holds, by proof, that optimal compressions at
two information budgets can draw incomparable partitions (CLAIM-387),
and, by an exact computed example, that the same holds when the encoders
are noisy: at two budgets the unique optima admit no chain from one to
the other (CLAIM-392). Raising the budget can reorganize what was
learned rather than add to it. What condition on the data makes optima
nest is open (QUESTION-220), and so is whether the order of refinement,
the order of relevance and the order of acquisition coincide at all
(QUESTION-217).

**Connectedness depends on the paths allowed.** The record holds a
construction in which two realizations of one function are joined by a
continuous path that preserves the function, but not by a straight path
or by any path within a small enough resource budget (CLAIM-524), and
holds that the two lie on one orbit of the network's symmetry, so up to
that symmetry the budgeted set is connected (CLAIM-633). A barrier found
by one search need not separate the computations themselves; whether
connectedness belongs to the solutions or to the search is the open
question (QUESTION-069).

**Modes need an identity of their own.** The owner hypothesized that
learning is usefully described by distributed modes and their couplings,
borrowing the mathematics of waves (CLAIM-698). The assistant proposed
an admission rule: a mode counts only if it is defined in a way that
respects the network's function-preserving symmetries (CLAIM-696). A
construction shows why: permuting hidden units can change the apparent
frequency content of an update without changing the function
(CASE-270). Both are Proposed, and the hypothesis is untested.

**How a distinction forms in high dimension.** A part account filed on
2026-11-21 (SYNTHESIS-120), which the line's account does not yet
integrate, holds this inquiry. Most of it is demonstrated and Proposed,
derived but not yet adopted. Concentration of measure produces thin
shells and nearly orthogonal directions with no learning at all, so
these are a baseline, not evidence of learned order (CLAIM-797).
Geometric separation, decodability and spectral detectability are
distinct, and a spectral threshold marks when an observer can see a
signal, not when the network acquired it (CLAIM-799). Three thresholds
on one scale follow, of which only one is a transition of the system
itself (CLAIM-827). The owner's suggestions that singularity theory
explains coarse-to-fine learning (CLAIM-834) and that the strata of
singular learning theory connect to the "hyperribbon" picture of
parameter space (CLAIM-808) are Proposed, and the thesis the dialogue
converged on, that stages of learning are transitions among singular
strata in the order of semantic refinement, is held only as a question
(QUESTION-514).

**Having a capability is not delivering it.** The owner proposed that
whether a system succeeds depends on the resources, readers and cues
under which its dispositions are realized, so that generating a correct
answer, recognizing it and delivering it are different achievements
(CLAIM-697, demonstrated and Proposed). On that view reinforcement
learning after pretraining can make an already reachable answer more
reliably available without widening what the model can do (CLAIM-695,
empirical and Proposed). The same distinction applies when a capability
seems lost: a failed query can come from changed addressing,
interference, suppression or genuine removal (CASE-271).

**Learning changes what can be learned next.** The record proposes a
definition: learning is an experience-dependent change in a system's
retained organization that alters what it can later do, at what cost and
with what reliability (TERM-131). A learner then has three frontiers,
operational, developmental and of inquiry, which can move separately
(CLAIM-754). The owner named the failure this allows overconsolidation:
stabilization that improves present competence while raising the cost
of acquiring further capabilities, a generalization of overfitting
rather than a case of it (CLAIM-758).

**What it is for a learner to know.** The newest work, filed from
2026-11-23 and not in the account, asks what it takes for a learning
system to know something rather than store or reliably output it
(QUESTION-493). Two cases set the problem: a classifier right on every
test item because it reads a watermark that always accompanies the
class (CASE-416), and a model that names a reappointed chief executive
correctly from stale data (CASE-399). The assistant's preferred reading,
one of two alternatives, is that grounding is reliability over a family
of cases closed under interventions that separate what makes an answer
true from what accompanies it (CLAIM-1086). On that footing the record
proposes that a shortcut is the earliest-learnable correlate that is
reliable over the training family (CLAIM-1406), and applies that to
search-engine optimization, publishers manufacturing the correlates a
ranking reads (CLAIM-1381). A related claim traces language-model
sycophancy to imitation in pretraining and selection in post-training
(CLAIM-1387).

## Its standing

The account (SYNTHESIS-030) is Proposed: drafted and offered, its
mapping not yet reviewed. It was last revised on 2026-11-23 and covers
about a hundred entries, most through nine part accounts. The line has grown
since to about three hundred entries in force. The account does not
integrate the high-dimension part account (SYNTHESIS-120), nor the
knowing-and-shortcuts cluster, nor several held results that arrived
later: the superposition study (CASE-402, CLAIM-1057, CLAIM-1098,
CLAIM-1162), and two results on linear tests of representations, that
they see a distribution only through its mean (CLAIM-1163) and are not
closed under pointwise minimum and maximum (CLAIM-1101). Its verdict
that the line is loose and may split was reached before these.

What is held: the owner's account of whose objective it is (CLAIM-356,
interpretive); the invariance results (CLAIM-366, CLAIM-629), the
non-nesting results (CLAIM-387, CLAIM-392) and the connectivity results
(CLAIM-524, CLAIM-633), all demonstrated; and the superposition study,
whose findings are empirical (CLAIM-1057, CLAIM-1162) or derived
(CLAIM-1098). Everything else reported above is Proposed: offered on
evidence that is suggestive rather than settling. Several Proposed
entries are demonstrated, derived but not yet adopted, and their
mathematics is one thing and their application to trained networks
another.

Twenty Proposed entries of the line are load-bearing, five or more
entries resting on each. They are functionally held and the first
candidates for promotion at the next status review. Most belong to the
knowing-and-shortcuts work: the watermark and reappointed-executive
cases (CASE-416, CASE-399; 26 each), grounding as reliability
(CLAIM-1086; 23), shortcuts (CLAIM-1406; 22), search-engine optimization
(CLAIM-1381; 16, and CLAIM-1397; 9), sycophancy (CLAIM-1387; 13, and
CLAIM-1446; 11), bounded evaluators (CLAIM-1393; 7) and the distinction
between gaming an evaluator from inside or outside (DISTINCTION-001; 8).
The rest are the definition of learning (TERM-131; 18), the hyperribbon
(TERM-135; 15), the dimension of a representation (TERM-136; 12), the
suppressed-trigger case (CASE-357; 10), resource-conditional success
(CLAIM-697; 8), overconsolidation (CLAIM-758; 8), relaxation without
the relaxation rate a learning coefficient does not fix (CLAIM-811; 6), sloppiness (TERM-140; 6), the crossed
intervention (CASE-404; 5) and potential consequentiality (TERM-185; 5).

## What is open

- **What sets the order and moment of acquisition** (QUESTION-039), and
  whether training's order follows the posterior's (QUESTION-363): for
  the toy model, the record now holds that it does not.
- **Whether refinement, relevance and acquisition share an order**
  (QUESTION-217), and **what makes optimal representations nest**
  (QUESTION-220).
- **Whether connectedness belongs to solutions or to the search**
  (QUESTION-069).
- **Whether stages of learning are transitions among singular strata**
  ordered as the semantic refinements (QUESTION-514).
- **Which objective a trained model maintains** (QUESTION-466).
- **What it is for a learning system to know something** (QUESTION-493),
  and **what would make learning optimal** when its most valuable
  consequences are changes in what can later be learned (QUESTION-495).

## What would move it next

- **Longitudinal studies of representation, not final scores.** Track
  a fixed probe set across checkpoints against geometric nulls
  (LEAD-210); date each distinction's onset in a network trained on a
  known synthetic hierarchy (LEAD-207, LEAD-052); separate what sets
  acquisition order by training the same skills under gradient descent
  and under sign descent (LEAD-045).
- **The modes hypothesis tested prospectively**: fit the coupled
  description on early checkpoints of modular-addition transformers and
  predict circuit formation (LEAD-172).
- **Capability loss told apart**: the forgetting study in small
  transformers (LEAD-043) and the suppressed-against-removed study
  (LEAD-082).
- **Overconsolidation measured**: whether the cost of acquiring held-out
  tasks rises across Pythia checkpoints while pretraining improves
  (LEAD-012).
- **The crossed intervention**: change the optimizer with the network
  fixed, to test whose a training condition is (LEAD-105).
- **The nesting condition** (LEAD-039), **the knowing cases** (LEAD-001)
  and **shortcuts as earliest-learnable correlates** (LEAD-286).
- **A synthesis review of the line**, which would integrate the newer
  work and decide whether it splits.

## Where to read more

The line's account is SYNTHESIS-030, with its parts SYNTHESIS-026
(demands and their bearer), SYNTHESIS-034 (acquisition), SYNTHESIS-029
(nesting), SYNTHESIS-028 (connectivity), SYNTHESIS-097 (modes),
SYNTHESIS-096 (latent capability) and SYNTHESIS-105 (learning and
further learning). SYNTHESIS-120, how a distinction forms in high
dimension, is a part account not yet integrated. The superposition study
is CASE-402. The open questions are those listed above, and the leads
LEAD-210, LEAD-207, LEAD-172, LEAD-043, LEAD-082, LEAD-012 and LEAD-105.

---

## Workshop notes

### Changes from A's draft

- CLAIM-367 (Proposed, the owner's correction) was told in a "the record
  holds" passage, and attributed CLAIM-367's content to CLAIM-356 (audit
  D14 (a)). CLAIM-356 is now told by its own statement, as held and the
  owner's; CLAIM-367 as Proposed.
- CLAIM-392 is Active and demonstrated (an exact computed example, re-run
  on the record); A called it "evidence" with a caveated "computational
  certificate" (audit D14 (a)). Now told as held.
- Added CLAIM-1057 and CASE-402 (audit D14 (b)), with CLAIM-1098 and
  CLAIM-1162 from the same study: SGD never reaches the 6-gon, so
  CASE-197's relief is the posterior's, and QUESTION-363 is answered for
  that model. A told CASE-197 without this.
- Added CLAIM-629 (Active, demonstrated) beside CLAIM-366, and CLAIM-1101
  and CLAIM-1163 (Active, demonstrated) in the standing (audit D14 (b)).
  CLAIM-759 (Active, demonstrated: data symmetry partitions units only by
  permutation) and CLAIM-761 (Active, the owner's: stabilized constraints
  as stored work) are left out of the prose: they sit in SYNTHESIS-107
  and SYNTHESIS-108, cross-line accounts, and would need a join to the
  line's story that the account does not state. Listed as gaps.
- SYNTHESIS-120 is told as a part account the line's account does not
  integrate (audit D14 (c)), and its demonstrated claims as derived but
  not yet adopted. The owner's two suggestions there (CLAIM-834,
  CLAIM-808) are added, with QUESTION-514.
- The account's verdict ("loose inquiries, may split") is reported as
  the account's, dated, with what it predates.
- A's load-bearing list named entries without saying what they are. The
  knowing-and-shortcuts cluster they mostly belong to is now told
  (QUESTION-493, CLAIM-1086 as the assistant's lean among alternatives,
  CASE-416, CASE-399, CLAIM-1406), and the full list of twenty is given.
- Attributions: CLAIM-698 and CLAIM-697 are the owner's; CLAIM-696 the
  assistant's; TERM-131 and CLAIM-754 A's (ChatGPT's); CLAIM-758 the
  owner's, in A's wording.
- A's open items "whether modal descriptions predict beyond feature and
  circuit accounts" and "how to distinguish loss of a capability from
  changed access" had no code. Both are tested by leads (LEAD-172;
  LEAD-043, LEAD-082) and moved to "What would move it next". QUESTION-360
  (concepts) is left to the reader of SYNTHESIS-025, which the summary
  does not otherwise tell.
- "What would move it next" now cites a lead for each item. A's CASE-272,
  274, 275 and 294 are proposed studies; their leads are LEAD-172,
  LEAD-043, LEAD-082 and LEAD-012.
- The "editorial" sentences A added (the line "needs longitudinal
  studies"; an objective "can explain why an organization forms without
  establishing that it maintains that objective") are cut or tied to
  entries (CLAIM-356's statement; leads).

### Gaps for the record

- **Synthesis revision.** SYNTHESIS-030 integrates about a third of the
  line's in-force entries: not SYNTHESIS-120 (which its own text says),
  not the superposition study (CASE-402, CLAIM-1057, 1098, 1162), not
  the linear-test results (CLAIM-1101, 1163), not the knowing and
  shortcut cluster (QUESTION-493 and the load-bearing entries above).
  Fill: a version 5 of SYNTHESIS-030, or new part accounts (knowing and
  grounding; the superposition study under SYNTHESIS-026 or
  SYNTHESIS-034), at a synthesis review of the line; it should re-decide
  the split. This summary should be rewritten with it.
- **A note on QUESTION-363** saying CLAIM-1057 answers it for the toy
  model, if it does not already; and a dated note on CASE-197 pointing
  to CASE-402, since the case's relief is now known to be the
  posterior's only.
- **CLAIM-759 and CLAIM-761 in the line's story.** No entry joins them to
  the line's parts as this summary would tell them. Fill: integration in
  the synthesis revision, which decides whether a join is needed.
- **No question asks whether the line's knowing-and-shortcut work and its
  acquisition work are one inquiry** (CLAIM-1406 says networks learn
  low-order structure first, which bears on QUESTION-039, but no entry
  states that link). Fill: a QUESTION, or a link tested at the synthesis
  review.

### For the owner

- The account lags the line by about two hundred and fifty in-force
  entries (about two hundred even counting SYNTHESIS-120), and
  its "may split" verdict predates most of them. The summary is honest
  about this, but it would be better written after a synthesis review of
  learned-structure. Recommendation: hold this EXEC until that review.
- Whether to split the line is the owner's decision about the lines
  vocabulary (SYNTHESIS-030 says so). The knowing-and-shortcuts cluster
  overlaps gamed-evaluators (SYNTHESIS-128 integrates CLAIM-1406 and
  CLAIM-1446), which bears on where a split would fall.
- CLAIM-1086 is one of two alternatives, the assistant's lean; it is
  load-bearing (23), so choosing between them is ripe.
