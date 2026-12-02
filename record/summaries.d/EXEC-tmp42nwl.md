---
status: Proposed
title: 'How training finds structure'
date: '2026-12-02'
tags:
- learning-theory
- representation-learning
- loss-landscapes
- information-geometry
- information-theory
line:
- learned-structure
bears_on:
- QUESTION-039
- QUESTION-217
- QUESTION-363
- QUESTION-069
- QUESTION-058
- QUESTION-051
- QUESTION-060
- QUESTION-515
- QUESTION-517
- QUESTION-220
- QUESTION-495
- QUESTION-493
- QUESTION-360
---
<!-- inactive-ok-file: CLAIM-263 CLAIM-993 CLAIM-994 CLAIM-992 CLAIM-696 CLAIM-972 CLAIM-929 CLAIM-930 CLAIM-774 CLAIM-883 CLAIM-882 CLAIM-807 CLAIM-837 CLAIM-828 CLAIM-811 CLAIM-844 CLAIM-843 CLAIM-802 CLAIM-823 CLAIM-797 CLAIM-821 CLAIM-799 CLAIM-827 CLAIM-835 CLAIM-825 TERM-136 TERM-140 TERM-135 CLAIM-813 CLAIM-812 CLAIM-820 CLAIM-798 CLAIM-818 CLAIM-939 CLAIM-940 CLAIM-941 TERM-131 CLAIM-697 CLAIM-754 CLAIM-756 CLAIM-758 CLAIM-1043 CLAIM-1013 CLAIM-1089 CLAIM-1197 CLAIM-1130 CLAIM-1036 CLAIM-966 CLAIM-967 CLAIM-1142 CLAIM-1100 CLAIM-1109 CLAIM-1028 CLAIM-1086 CLAIM-1092 CLAIM-1059 TERM-184 CLAIM-1406 CLAIM-1457 TERM-098 CLAIM-762 CLAIM-367 CLAIM-1030 CLAIM-1011 CLAIM-1138 CLAIM-1199 — Proposed; the line's results, readings and terms the summary reports, cited with their standing -->
<!-- inactive-ok-file: CASE-416 CASE-399 CASE-357 CASE-404 CLAIM-1381 CLAIM-1397 CLAIM-1387 CLAIM-1446 CLAIM-1393 DISTINCTION-001 TERM-185 CLAIM-765 TERM-118 CLAIM-938 CLAIM-854 CLAIM-855 CLAIM-856 CASE-302 — Proposed; the promotion candidates, holds and open pairs the summary reports -->
<!-- inactive-ok-file: CASE-226 CASE-193 CLAIM-555 CLAIM-1423 CLAIM-1432 TERM-194 TERM-195 CLAIM-1341 CLAIM-1232 CLAIM-1035 CLAIM-1174 CLAIM-1384 CLAIM-1399 CLAIM-1407 CLAIM-1420 — Proposed; members linked, or proposed to leave the line, in Membership -->

# EXEC-tmp42nwl: How training finds structure

## The question

Why do trained networks come to have the structure they have? Which
features, symmetries and sets of equally good solutions does training
reach, and why those? The line asks for understanding, not for advice on
how to train. Advice for practice belongs to the record's companion, the
Anthology of the SOTA.

The question breaks into a few root questions, each refined by many
narrower ones:
- what sets the order and the moment at which a network acquires a
  structure, and whether acquisition is one kind of event or several
  (QUESTION-039), and whether "coarse to fine" names one order or
  several (QUESTION-217);
- whether equally good trained solutions are connected, and whether
  that is a fact about the solutions or about the paths searched
  (QUESTION-069);
- how much of a learned symmetry comes from the task, the architecture,
  the data and the update rule (QUESTION-058), and which variables a
  network trained on a structured system comes to represent
  (QUESTION-060);
- what training for one task leaves in a network's last layers
  (QUESTION-051).

Two later questions widen it. They ask what learning changes in what a
learner can later learn (QUESTION-495), and what it is for a learning
system to know something (QUESTION-493). Both are the owner's, from
2026-11-19.

The line is large: 375 entries, 80 of them questions, many of them
asking whether a published result replicates or extends.
About a third of its members tell other lines' stories (see "Black
sheep").

## Where it has got to

The line's answer, as far as it goes, is that **the structure training
finds is fixed jointly by the learner and its data, and is visible only
relative to a stated symmetry, a stated path family or a stated
measure.** Each part below adds one such relativity. That sentence is
this summary's reading of how the parts relate; no single claim states
it.

**Sameness is relative to symmetry and to paths.** Whether two
functionally equivalent sets of weights are connected depends on which
paths are allowed. In a two-path construction a curve joins them while
the straight line between them leaves the solution set, and under a
resource budget below a threshold they are not connected at all
(CLAIM-524). The two disconnected pieces lie on one orbit of the
symmetry that swaps the paths, so once that symmetry is quotiented the
disconnection goes (CLAIM-633). This gives a test of whether two networks
compute the same way: align them over the architecture's full symmetry
group and see what barrier remains (CLAIM-263). But small trained
networks show the remaining barrier set by width, by the group quotiented
and by the path family, not by the cue each network relies on
(CLAIM-993). Whether that defeats the test or only narrows it is filed
both ways (CLAIM-994, CLAIM-992). The same discipline governs diagnoses
of conflict among a learner's demands. Whether several objectives share
a descent direction is unchanged by any smooth change of coordinates and
by every function-preserving symmetry, while the sign of a gradient
inner product is not (CLAIM-366, CLAIM-629). A mode can bear explanatory
weight only if it is defined invariantly under those symmetries
(CLAIM-696). A symmetry of the data gives a network a balanced partition
of its units only where it permutes them (CLAIM-759). A group a network
has learned can be recovered from what the network computes, without
supplying the group, exactly when the network has learned it
(CLAIM-972).

**The order of acquisition belongs to the learner as well as the
data.** The deep-against-shallow results conflate three effects: a
larger set of realizable functions, a larger set reachable within a
budget, and a different internal organization with the same outcomes
(CLAIM-360). On data built from a tree whose levels carry set strengths,
every kernel learner acquires the levels in order of input strength
alone, while a deep linear network orders them by input strength times
target strength (CLAIM-929). Small ReLU networks go the linear network's
way, with the spread of times compressed (CLAIM-930). The optimizer
matters too. Steepest descent in the spectral norm learns the weakest
modes first, where gradient descent learns the strongest first
(CLAIM-774). Sign descent is gradient descent on a new clock
(CLAIM-883), and changing only the optimizer moves when weaker skills
rise (CLAIM-882). A single feature's birth, in a minimal model, is a
sharp threshold at which it switches on, relaxes algebraically, and
stays invisible to PCA for a while after (CLAIM-807, CLAIM-837). When a
fine feature is gated by a coarse one, acquisition follows a partial
order of dependencies, not a fixed coarse-to-fine chronology
(CLAIM-828). How slowly training settles into a degenerate minimum is
not fixed by singular learning theory's learning coefficient
(CLAIM-811). So some slow, power-law training may be the relaxation of
singular modes rather than critical slowing (CLAIM-844, CLAIM-843).

**Training and the Bayesian posterior can disagree.** Singular learning
theory describes stages as the posterior moving between regions of
parameter space as the sample grows. The owner's suggestion that phase
transitions in learning are resolutions of singularities is filed in two
readings, as a blow-up carried out by training (CLAIM-802) and as a
change in which singular region dominates (CLAIM-823). In the toy model
of superposition the record ran the comparison (CASE-402). Plain SGD
never reached the transition the posterior makes from a five-sided to a
six-sided arrangement, across 1,008 runs (CLAIM-1057). A feature silenced
at the five-sided point gets an exactly zero gradient, so no setting of
training revives it (CLAIM-1098). Sampling the posterior did not confirm
the critical sample sizes the free-energy formula predicts
(CLAIM-1162). So the order in which SGD reaches organizations need not
follow the order in which they come to dominate the posterior
(QUESTION-363).

**What a representation shows depends on the measure.** In high
dimension, thin shells, near-orthogonal directions and equal distances
arise with no learning at all, so they are a null baseline
(CLAIM-797). Evidence of a learned distinction certifies it only
against such a null (CLAIM-821). Geometric separation, decodability and
spectral detectability come apart: a direction can be decodable while
related points are near orthogonal, and PCA finds a spike only above a
threshold set by the sample (CLAIM-799, CLAIM-827). Whether a direction
is small depends on the metric, and metrics can rank directions in
opposite orders (CLAIM-835). Linear tests see a distribution only
through its mean (CLAIM-1163). A model has no single dimension: the
number of directions data resolves grows with the data (CLAIM-825),
which the record names with four senses of dimension (TERM-136). Sloppy
models, whose predictions depend on a few stiff parameter combinations
(TERM-140) and whose prediction sets are long, thin hyperribbons
(TERM-135), are a different thing from singular ones (CLAIM-813),
though the two meet near a singular stratum (CLAIM-812). A model can be
hard to fit and still predictive (CLAIM-820). Reading representations
as active matter splits into a weak analogy and a strong model; under
gradient flow the shared-kernel coupling alone does not make the
dynamics active (CLAIM-798, CLAIM-818).

**Optimal compressions need not nest.** Information-bottleneck optima at
two budgets need not be nested, deterministic or stochastic: a larger
budget can reorganize the best partition rather than refine it
(CLAIM-387, CLAIM-392). They do nest whenever the target's conditional
law takes at most two values (CLAIM-939). Nesting is preserved under
independent products (CLAIM-940), and forcing it costs at most a stated
gap (CLAIM-941). So a coarse-to-fine order of optimal representations is
a special case, not a law.

**What learning changes.** The record defines learning as a change in
retained organization that alters what a system can later do, at what
cost and with what reliability, against a counterfactual without the
experience (TERM-131, ChatGPT's wording, from an exchange of
2026-11-19). A learned system's success is resource-conditional, and
coverage is not delivery (CLAIM-697, the owner's idea). Its organization fixes three
frontiers that move separately: what it can do now, what it can come to
do, and what it can ask (CLAIM-754). One consequence is that an
acquisition can be worth making for what it does to later ones
(CLAIM-756). Another is that continued training can improve the present
objective while raising the cost of learning what comes next, a
generalization of overfitting the record calls overconsolidation
(CLAIM-758, the owner's thesis in ChatGPT's wording). Two networks computing the same function can differ in what
fine-tuning makes them learn, because of how their weights are scaled
(CLAIM-1043, CLAIM-1013). The record also holds the objection that this
is a change of procedure, not of learner (CLAIM-1089). Where learning
changes what can later be learned, a single best learning policy exists
only under stated conditions (CLAIM-1197), and fails when learnability
grows without bound (CLAIM-1130) or when learning changes what the
learner values (CLAIM-1036). Apparent forgetting in a small transformer
was mostly readdressing (CLAIM-966), once each reader of a supposedly
lost fact was scored against a matched null (CLAIM-967).

**What a learner knows.** Stored information, belief, correct output,
knowledge and understanding come apart in coherent constructions
(CLAIM-1142). Information a probe decodes is stored, not thereby known
(CLAIM-1100); knowledge can belong to a generator and verifier together
and to neither alone (CLAIM-1109). Whether grounding is a further
condition on knowledge or part of reliability over a well-declared family
is filed as two readings, the assistant's lean being the second
(CLAIM-1028, CLAIM-1086). Two readings of understanding are filed
likewise (CLAIM-1092, CLAIM-1059). From the second reading of grounding
the record derives an account of shortcut learning
(TERM-184): when a truthmaker and a correlate of it are both reliable
over the training family, the learner takes whichever is cheaper to learn
first, and once the correlate makes the answers reliable, nothing drives
it further (CLAIM-1406). A shortcut's harm is then set by the decisions
it is deployed to make (CLAIM-1457).

Two smaller threads remain. One asks when a learned distinction becomes
a concept (QUESTION-360, TERM-098, CLAIM-762). The other asks to which
unit the regulation of training belongs, the network or the optimizer
with it (CLAIM-367, CLAIM-1030). There the two arms of the record's
crossed intervention turn out to be the same operation on a ReLU network
(CLAIM-1011), and two readings of the result are filed (CLAIM-1138,
CLAIM-1199).

## Its standing

Twenty-two of the line's 157 claims are Active, that is, held. Most are
the line's oldest formal results, derived and checked:
- the path-relative connectedness and symmetry results (CLAIM-524,
  CLAIM-633, CLAIM-366, CLAIM-629, CLAIM-759, CLAIM-382);
- the information-bottleneck counterexamples (CLAIM-387, CLAIM-392) and
  slow features (CLAIM-394);
- the linear-test and lattice results (CLAIM-1163, CLAIM-1096,
  CLAIM-1101) and two kernel identities (CLAIM-290, CLAIM-291);
- the superposition runs: CLAIM-1057 and CLAIM-1162 empirical,
  CLAIM-1098 demonstrated, with CASE-402.

CLAIM-360, CLAIM-356, CLAIM-543 and CLAIM-761 are held as interpretive.

Almost everything filed since mid-November is Proposed, that is,
offered on evidence that is suggestive rather than settling; the
superposition runs and the linear-test results of 2026-11-22 are the
exceptions. Much of it is derived but not yet adopted: forty-three
Proposed claims are demonstrated. They include
the acquisition-order and feature-birth results (CLAIM-929, CLAIM-807,
CLAIM-828, CLAIM-811, CLAIM-774, CLAIM-883), the representation results
(CLAIM-799, CLAIM-797, CLAIM-813, CLAIM-825), the nesting conditions
(CLAIM-939 to CLAIM-941), the learning-policy results (CLAIM-756,
CLAIM-1197, CLAIM-1130, CLAIM-1036, CLAIM-1043) and the separation table
(CLAIM-1142). Each waits on the owner. The line's interpretive extensions
were mostly filed in the exchanges of 2026-11-19 to 2026-11-23, and
several stand as unresolved pairs of readings.

Many Proposed entries are load-bearing, counting everything that rests
on them as the record does. They are functionally held, and the first
candidates for promotion at the next status review:
- the definitions: learning (TERM-131, 19), hyperribbon (TERM-135, 15),
  dimension (TERM-136, 12), sloppy (TERM-140, 6) and concept
  (TERM-098, 6);
- the cases behind the account of knowing: the watermark-reading
  classifier (CASE-416, 26) and the reappointed chief executive
  (CASE-399, 26);
- CLAIM-1086 (23), CLAIM-1406 (22), CLAIM-697 (8), CLAIM-758 (8) and
  CLAIM-811 (6);
- two cases from the runs, CASE-357 (10) and CASE-404 (5);
- the search-ranking and sycophancy material the line shares with
  gamed-evaluators, filed on 2026-11-27 in the assistant's (Claude's)
  wording: search engine optimization as a population breaking the
  correlates a ranking reads (CLAIM-1381, 16) and as adversarial and
  causal Goodhart (CLAIM-1397, 9); sycophancy imitated in pretraining
  and selected for in post-training (CLAIM-1387, 13, empirical, from
  studies found in search results and not yet read) and as optimization
  of the feelings by which raters approve (CLAIM-1446, 11); a bounded
  evaluator's cheap signals (CLAIM-1393, 7); and the three positions
  from which an evaluator is gamed (DISTINCTION-001, 8);
- potential consequentiality (TERM-185, 5), which is proposed to leave
  this line (see Membership).

Some are held back by name. TERM-131 waits on the owner's ruling on a
third version, which would ask each claim using it whether the
retention it means is localized or only identifiable (CLAIM-765). That
holds CLAIM-758 with it. CLAIM-697 uses a term, TERM-118, not yet
adopted. CLAIM-263's alignment test rests on a reading no held source
tests on deep networks. Many of the newer entries say nothing about what
holds them back; they await a status review.

## What is open

- **The root questions** (QUESTION-039, QUESTION-069, QUESTION-058,
  QUESTION-060, QUESTION-051) have no answer offered. The line holds
  partial answers, mostly in small models.
- **Whether coarse-to-fine is one order** (QUESTION-217). The line has
  answers for two learners (CLAIM-929) and a bound off symmetry
  (CLAIM-938), and evidence that the orders of refinement, relevance and
  acquisition differ.
- **When training follows the posterior** (QUESTION-363), and what local
  learning-coefficient drops correspond to (QUESTION-518).
- **What optimal learning is** (QUESTION-495) and **what knowing is**
  (QUESTION-493). Both have demonstrated parts and unresolved pairs of
  readings.
- **Pairs for the owner**: CLAIM-802 against CLAIM-823; CLAIM-1086
  against CLAIM-1028; CLAIM-1092 against CLAIM-1059; CLAIM-1013 against
  CLAIM-1089; CLAIM-1138 against CLAIM-1199; and the owner's
  truncated-band picture (CLAIM-854) against two alternatives
  (CLAIM-855, CLAIM-856).
- **Dozens of replication questions** on the readings the line argues
  from, such as whether neural collapse holds outside its first protocol
  (QUESTION-202), whether the law of balance holds in deep networks
  (QUESTION-164), and whether linear mode connectivity emerges in
  language models (QUESTION-312).

## What would move it next

- **The acquisition-order studies.** A synthetic tree with level
  strengths varied (LEAD-052), the same skills under two optimizers
  (LEAD-045), and dating each distinction's onset by decodability,
  stability, fit and learning coefficient in one small network
  (LEAD-207) would test the feature-birth and partial-order results
  together.
- **The superposition re-run** (LEAD-175) on both sides of the
  predicted critical size.
- **The Pythia studies** (LEAD-010, LEAD-012): whether later checkpoints
  are better now but costlier to teach, which is CLAIM-758's test.
- **Representations across checkpoints against nulls** (LEAD-210), to
  separate concentration, detectability and collective organization.
- **Mode connectivity beyond toys** (LEAD-143, LEAD-157).
- **A status review** of the load-bearing definitions and cases, and of
  the demonstrated Proposed claims, with the owner's ruling on TERM-131.

## Where to read more

The root questions are QUESTION-039, QUESTION-069, QUESTION-058,
QUESTION-060 and QUESTION-051; the later ones QUESTION-217,
QUESTION-363, QUESTION-495 and QUESTION-493. The terms are TERM-131,
TERM-135, TERM-136, TERM-140, TERM-184 and TERM-098. The cases most
relied on are CASE-402, CASE-416, CASE-399 and CASE-302. The leads are
LEAD-052, LEAD-045, LEAD-207, LEAD-175, LEAD-012, LEAD-210, LEAD-143 and
LEAD-157.

## Membership

Every one of the line's members was gone through, and a member was
judged out of place only if it is not about why trained networks come to
have the structure they have, or about one of the line's questions.

**What was applied.** The line additions and links went into
dmarx/nucleation#920, not yet merged:
- gamed-evaluators was added to the eighteen search-ranking and
  sycophancy members filed with this line first, which keep it;
- distributed-agency was added to QUESTION-122, QUESTION-370,
  QUESTION-443 and CASE-113, which ask which unit a trained network's
  conditions and personas belong to, and will-organization to
  QUESTION-466, on what objective a model trained on preferences
  maintains;
- four links: CASE-226 bears on QUESTION-360 and QUESTION-439, CASE-193
  illustrates CLAIM-555, and CLAIM-1406 bears on QUESTION-039.

**What waits on the owner.** Nine members are proposed to drop this
line, each keeping another:
- values and evaluation (CLAIM-1423, CLAIM-1432, TERM-185, TERM-194,
  TERM-195, CLAIM-1341): about agents' values, not trained networks;
- circulation among people (CLAIM-1232);
- a self as an organization of perspectives (CLAIM-1035, CLAIM-1174).

A tenth drop, QUESTION-439, was withdrawn because ADR-085 keeps it here.
Six search-ranking entries are about the game rather than about training
(QUESTION-549, CLAIM-1384, CLAIM-1397, CLAIM-1399, CLAIM-1407,
CLAIM-1420); whether they drop this line now that they carry
gamed-evaluators is the owner's call. One judgement of support is left
for the owner: whether CLAIM-1162 answers QUESTION-363 for its toy case,
or a note on the question says so. LEAD-285 and QUESTION-153 are left.

**Members for a line that does not yet exist.** Three questions on
hyperbolic neural codes (QUESTION-150, QUESTION-153, QUESTION-162) would
belong to a line for neural codes; none is proposed.
