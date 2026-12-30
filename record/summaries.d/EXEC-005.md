---
number: 5
status: Current
formerly:
- EXEC-tmp42nwl
title: 'How training finds structure'
short_label: "Structure from training"
version: 3
date: '2026-12-02'
history:
- version: 2
  date: '2026-12-02'
  note: status
- version: 3
  date: '2026-12-21'
  note: >-
    "Its standing" became "Where it is weak" (the decision making the
    summary say where its line is weak); wording the promotion review of
    2026-12-07 had made false is corrected. The synthetic-tree and
    superposition re-run leads are Done, and "What would move it next" no
    longer offers them; dmarx/nucleation#920 is merged.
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
<!-- pattern-ok-file: retired-citations CLAIM-263, CLAIM-993, CLAIM-994, CLAIM-992, CLAIM-696, CLAIM-972, CLAIM-929, CLAIM-930, CLAIM-774, CLAIM-883, CLAIM-882, CLAIM-844, CLAIM-843, CLAIM-802, CLAIM-823, CLAIM-820, CLAIM-798, CLAIM-939, CLAIM-940, CLAIM-941, CLAIM-1043, CLAIM-1013, CLAIM-1089, CLAIM-1197, CLAIM-1130, CLAIM-1036, CLAIM-966, CLAIM-967, CLAIM-1142, CLAIM-1100, CLAIM-1109, CLAIM-1028, CLAIM-1086, CLAIM-1092, CLAIM-1059, TERM-184, CLAIM-1406, CLAIM-1457, CLAIM-367, CLAIM-1030, CLAIM-1011, CLAIM-1138, CLAIM-1199, CASE-399, CLAIM-1387, CLAIM-1446, CLAIM-1966, CLAIM-1381, CLAIM-1397, CASE-371, CASE-351, CASE-385, CASE-407, CLAIM-1393, CASE-404, TERM-194, TERM-242, CLAIM-938, CLAIM-854, CLAIM-855, CLAIM-856, CASE-226, CASE-193, CLAIM-1423, TERM-195, CLAIM-1035, CLAIM-1174, CLAIM-1384, CLAIM-1399, CLAIM-1407, CLAIM-1420 — not in force; the entries the summary cites where it reports them, its weak points among them, and the members its Membership section names -->

# EXEC-005: How training finds structure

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
  ([QUESTION-039](../questions.d/QUESTION-039.md)), and whether "coarse to fine" names one order or
  several ([QUESTION-217](../questions.d/QUESTION-217.md));
- whether equally good trained solutions are connected, and whether
  that is a fact about the solutions or about the paths searched
  ([QUESTION-069](../questions.d/QUESTION-069.md));
- how much of a learned symmetry comes from the task, the architecture,
  the data and the update rule ([QUESTION-058](../questions.d/QUESTION-058.md)), and which variables a
  network trained on a structured system comes to represent
  ([QUESTION-060](../questions.d/QUESTION-060.md));
- what training for one task leaves in a network's last layers
  ([QUESTION-051](../questions.d/QUESTION-051.md)).

Two later questions widen it. They ask what learning changes in what a
learner can later learn ([QUESTION-495](../questions.d/QUESTION-495.md)), and what it is for a learning
system to know something ([QUESTION-493](../questions.d/QUESTION-493.md)). Both are the owner's, from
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
([CLAIM-524](../claims.d/CLAIM-524.md)). The two disconnected pieces lie on one orbit of the
symmetry that swaps the paths, so once that symmetry is quotiented the
disconnection goes ([CLAIM-633](../claims.d/CLAIM-633.md)). This gives a test of whether two networks
compute the same way: align them over the architecture's full symmetry
group and see what barrier remains ([CLAIM-263](../claims.d/CLAIM-263.md)). But small trained
networks show the remaining barrier set by width, by the group quotiented
and by the path family, not by the cue each network relies on
([CLAIM-993](../claims.d/CLAIM-993.md)). Whether that defeats the test or only narrows it is filed
both ways ([CLAIM-994](../claims.d/CLAIM-994.md), [CLAIM-992](../claims.d/CLAIM-992.md)). The same discipline governs diagnoses
of conflict among a learner's demands. Whether several objectives share
a descent direction is unchanged by any smooth change of coordinates and
by every function-preserving symmetry, while the sign of a gradient
inner product is not ([CLAIM-366](../claims.d/CLAIM-366.md), [CLAIM-629](../claims.d/CLAIM-629.md)). A mode can bear explanatory
weight only if it is defined invariantly under those symmetries
([CLAIM-696](../claims.d/CLAIM-696.md)). A symmetry of the data gives a network a balanced partition
of its units only where it permutes them ([CLAIM-759](../claims.d/CLAIM-759.md)). A group a network
has learned can be recovered from what the network computes, without
supplying the group, exactly when the network has learned it
([CLAIM-972](../claims.d/CLAIM-972.md)).

**The order of acquisition belongs to the learner as well as the
data.** The deep-against-shallow results conflate three effects: a
larger set of realizable functions, a larger set reachable within a
budget, and a different internal organization with the same outcomes
([CLAIM-360](../claims.d/CLAIM-360.md)). On data built from a tree whose levels carry set strengths,
every kernel learner acquires the levels in order of input strength
alone, while a deep linear network orders them by input strength times
target strength ([CLAIM-929](../claims.d/CLAIM-929.md)). Small ReLU networks go the linear network's
way, with the spread of times compressed ([CLAIM-930](../claims.d/CLAIM-930.md)). The optimizer
matters too. Steepest descent in the spectral norm learns the weakest
modes first, where gradient descent learns the strongest first
([CLAIM-774](../claims.d/CLAIM-774.md)). Sign descent is gradient descent on a new clock
([CLAIM-883](../claims.d/CLAIM-883.md)), and changing only the optimizer moves when weaker skills
rise ([CLAIM-882](../claims.d/CLAIM-882.md)). A single feature's birth, in a minimal model, is a
sharp threshold at which it switches on, relaxes algebraically, and
stays invisible to PCA for a while after ([CLAIM-807](../claims.d/CLAIM-807.md), [CLAIM-837](../claims.d/CLAIM-837.md)). When a
fine feature is gated by a coarse one, acquisition follows a partial
order of dependencies, not a fixed coarse-to-fine chronology
([CLAIM-828](../claims.d/CLAIM-828.md)). How slowly training settles into a degenerate minimum is
not fixed by singular learning theory's learning coefficient
([CLAIM-811](../claims.d/CLAIM-811.md)). So some slow, power-law training may be the relaxation of
singular modes rather than critical slowing ([CLAIM-844](../claims.d/CLAIM-844.md), [CLAIM-843](../claims.d/CLAIM-843.md)).

**Training and the Bayesian posterior can disagree.** Singular learning
theory describes stages as the posterior moving between regions of
parameter space as the sample grows. The owner's suggestion that phase
transitions in learning are resolutions of singularities is filed in two
readings, as a blow-up carried out by training ([CLAIM-802](../claims.d/CLAIM-802.md)) and as a
change in which singular region dominates ([CLAIM-823](../claims.d/CLAIM-823.md)). In the toy model
of superposition the record ran the comparison ([CASE-402](../cases.d/CASE-402.md)). Plain SGD
never reached the transition the posterior makes from a five-sided to a
six-sided arrangement, across 1,008 runs ([CLAIM-1057](../claims.d/CLAIM-1057.md)). A feature silenced
at the five-sided point gets an exactly zero gradient, so no setting of
training revives it ([CLAIM-1098](../claims.d/CLAIM-1098.md)). Sampling the posterior did not confirm
the critical sample sizes the free-energy formula predicts
([CLAIM-1162](../claims.d/CLAIM-1162.md)). So the order in which SGD reaches organizations need not
follow the order in which they come to dominate the posterior
([QUESTION-363](../questions.d/QUESTION-363.md)).

**What a representation shows depends on the measure.** In high
dimension, thin shells, near-orthogonal directions and equal distances
arise with no learning at all, so they are a null baseline
([CLAIM-797](../claims.d/CLAIM-797.md)). Evidence of a learned distinction certifies it only
against such a null ([CLAIM-821](../claims.d/CLAIM-821.md)). Geometric separation, decodability and
spectral detectability come apart: a direction can be decodable while
related points are near orthogonal, and PCA finds a spike only above a
threshold set by the sample ([CLAIM-799](../claims.d/CLAIM-799.md), [CLAIM-827](../claims.d/CLAIM-827.md)). Whether a direction
is small depends on the metric, and metrics can rank directions in
opposite orders ([CLAIM-835](../claims.d/CLAIM-835.md)). Linear tests see a distribution only
through its mean ([CLAIM-1163](../claims.d/CLAIM-1163.md)). A model has no single dimension: the
number of directions data resolves grows with the data ([CLAIM-825](../claims.d/CLAIM-825.md)),
which the record names with four senses of dimension ([TERM-136](../terms.d/TERM-136.md)). Sloppy
models, whose predictions depend on a few stiff parameter combinations
([TERM-140](../terms.d/TERM-140.md)) and whose prediction sets are long, thin hyperribbons
([TERM-135](../terms.d/TERM-135.md)), are a different thing from singular ones ([CLAIM-813](../claims.d/CLAIM-813.md)),
though the two meet near a singular stratum ([CLAIM-812](../claims.d/CLAIM-812.md)). A model can be
hard to fit and still predictive ([CLAIM-820](../claims.d/CLAIM-820.md)). Reading representations
as active matter splits into a weak analogy and a strong model; under
gradient flow the shared-kernel coupling alone does not make the
dynamics active ([CLAIM-798](../claims.d/CLAIM-798.md), [CLAIM-818](../claims.d/CLAIM-818.md)).

**Optimal compressions need not nest.** Information-bottleneck optima at
two budgets need not be nested, deterministic or stochastic: a larger
budget can reorganize the best partition rather than refine it
([CLAIM-387](../claims.d/CLAIM-387.md), [CLAIM-392](../claims.d/CLAIM-392.md)). They do nest whenever the target's conditional
law takes at most two values ([CLAIM-939](../claims.d/CLAIM-939.md)). Nesting is preserved under
independent products ([CLAIM-940](../claims.d/CLAIM-940.md)), and forcing it costs at most a stated
gap ([CLAIM-941](../claims.d/CLAIM-941.md)). So a coarse-to-fine order of optimal representations is
a special case, not a law.

**What learning changes.** The record defines learning as a change in
retained organization that alters what a system can later do, at what
cost and with what reliability, against a counterfactual without the
experience ([TERM-131](../terms.d/TERM-131.md), ChatGPT's wording, from an exchange of
2026-11-19). A learned system's success is resource-conditional, and
coverage is not delivery ([CLAIM-697](../claims.d/CLAIM-697.md), the owner's idea). Its organization fixes three
frontiers that move separately: what it can do now, what it can come to
do, and what it can ask ([CLAIM-754](../claims.d/CLAIM-754.md)). One consequence is that an
acquisition can be worth making for what it does to later ones
([CLAIM-756](../claims.d/CLAIM-756.md)). Another is that continued training can improve the present
objective while raising the cost of learning what comes next, a
generalization of overfitting the record calls overconsolidation
([CLAIM-758](../claims.d/CLAIM-758.md), the owner's thesis in ChatGPT's wording). Two networks computing the same function can differ in what
fine-tuning makes them learn, because of how their weights are scaled
([CLAIM-1043](../claims.d/CLAIM-1043.md), [CLAIM-1013](../claims.d/CLAIM-1013.md)). The record also holds the objection that this
is a change of procedure, not of learner ([CLAIM-1089](../claims.d/CLAIM-1089.md)). Where learning
changes what can later be learned, a single best learning policy exists
only under stated conditions ([CLAIM-1197](../claims.d/CLAIM-1197.md)), and fails when learnability
grows without bound ([CLAIM-1130](../claims.d/CLAIM-1130.md)) or when learning changes what the
learner values ([CLAIM-1036](../claims.d/CLAIM-1036.md)). Apparent forgetting in a small transformer
was mostly readdressing ([CLAIM-966](../claims.d/CLAIM-966.md)), once each reader of a supposedly
lost fact was scored against a matched null ([CLAIM-967](../claims.d/CLAIM-967.md)).

**What a learner knows.** Stored information, belief, correct output,
knowledge and understanding come apart in coherent constructions
([CLAIM-1142](../claims.d/CLAIM-1142.md)). Information a probe decodes is stored, not thereby known
([CLAIM-1100](../claims.d/CLAIM-1100.md)); knowledge can belong to a generator and verifier together
and to neither alone ([CLAIM-1109](../claims.d/CLAIM-1109.md)). Whether grounding is a further
condition on knowledge or part of reliability over a well-declared family
is filed as two readings, the assistant's lean being the second
([CLAIM-1028](../claims.d/CLAIM-1028.md), [CLAIM-1086](../claims.d/CLAIM-1086.md)). Two readings of understanding are filed
likewise ([CLAIM-1092](../claims.d/CLAIM-1092.md), [CLAIM-1059](../claims.d/CLAIM-1059.md)). From the second reading of grounding
the record derives an account of shortcut learning
([TERM-184](../terms.d/TERM-184.md)): when a truthmaker and a correlate of it are both reliable
over the training family, the learner takes whichever is cheaper to learn
first, and once the correlate makes the answers reliable, nothing drives
it further ([CLAIM-1406](../claims.d/CLAIM-1406.md)). A shortcut's harm is then set by the decisions
it is deployed to make ([CLAIM-1457](../claims.d/CLAIM-1457.md)).

Two smaller threads remain. One asks when a learned distinction becomes
a concept ([QUESTION-360](../questions.d/QUESTION-360.md), [TERM-098](../terms.d/TERM-098.md), [CLAIM-762](../claims.d/CLAIM-762.md)). The other asks to which
unit the regulation of training belongs, the network or the optimizer
with it ([CLAIM-367](../claims.d/CLAIM-367.md), [CLAIM-1030](../claims.d/CLAIM-1030.md)). There the two arms of the record's
crossed intervention turn out to be the same operation on a ReLU network
([CLAIM-1011](../claims.d/CLAIM-1011.md)), and two readings of the result are filed ([CLAIM-1138](../claims.d/CLAIM-1138.md),
[CLAIM-1199](../claims.d/CLAIM-1199.md)).

## Where it is weak

- **Its most relied-on claims are interpretive.** That a stabilized
  constraint can be stored work ([CLAIM-761](../claims.d/CLAIM-761.md), 28 entries resting on it),
  overconsolidation ([CLAIM-758](../claims.d/CLAIM-758.md), ten) and the three learner frontiers
  ([CLAIM-754](../claims.d/CLAIM-754.md), five) are argued, settled neither way by proof or by data,
  and the account of what learning changes rests on them. The Pythia
  studies ([LEAD-010](../leads.d/LEAD-010.md), [LEAD-012](../leads.d/LEAD-012.md)) are [CLAIM-758](../claims.d/CLAIM-758.md)'s test; a bounded write-up
  of stored work with its precursors ([LEAD-380](../leads.d/LEAD-380.md)) would expose [CLAIM-761](../claims.d/CLAIM-761.md)
  to a demonstration or a counterexample.
- **The account of knowing and of shortcuts rests on constructed
  cases.** The shortcut account ([CLAIM-1406](../claims.d/CLAIM-1406.md), interpretive, 23 resting on
  it) joins a reading of grounding ([CLAIM-1086](../claims.d/CLAIM-1086.md)) that is under objection
  from its alternative ([CLAIM-1028](../claims.d/CLAIM-1028.md)); both are interpretive and both are
  grounded on fictional cases, the watermark-reading classifier
  ([CASE-416](../cases.d/CASE-416.md)) and the reappointed chief executive ([CASE-399](../cases.d/CASE-399.md)), which show
  what is coherent, not what is common. Reading Geirhos and colleagues
  and testing whether shortcuts are the earliest-learnable reliable
  correlates ([LEAD-286](../leads.d/LEAD-286.md)) would give it evidence, and a case that
  separates the two readings would let the owner choose.
- **The sycophancy and search-ranking material rests on sources not
  read, and is under objection.** The two-source account of sycophancy
  ([CLAIM-1387](../claims.d/CLAIM-1387.md), empirical, thirteen resting on it) is grounded on studies
  found in search results and unread, and the feelings account
  ([CLAIM-1446](../claims.d/CLAIM-1446.md), interpretive, ten) on separable kinds from the same
  search. Both are objected to by [CLAIM-1966](../claims.d/CLAIM-1966.md): post-training stages with
  no rater in them also raise sycophancy. The search-ranking claims
  ([CLAIM-1381](../claims.d/CLAIM-1381.md), sixteen; [CLAIM-1397](../claims.d/CLAIM-1397.md), nine) are interpretive, and
  [CLAIM-1397](../claims.d/CLAIM-1397.md)'s division of Goodhart's law is from memory, unregistered
  ([LEAD-311](../leads.d/LEAD-311.md)). Reading the sources and an answer to [CLAIM-1966](../claims.d/CLAIM-1966.md) would
  strengthen it.
- **Its empirical results are each from one small model.** The
  superposition results ([CLAIM-1057](../claims.d/CLAIM-1057.md), [CLAIM-1162](../claims.d/CLAIM-1162.md)) rest on one numpy run
  of one toy model ([CASE-402](../cases.d/CASE-402.md)); readdressing as forgetting ([CLAIM-966](../claims.d/CLAIM-966.md),
  [CLAIM-967](../claims.d/CLAIM-967.md)) on one two-layer transformer ([CASE-371](../cases.d/CASE-371.md)); the ReLU
  acquisition order ([CLAIM-930](../claims.d/CLAIM-930.md)) on one small sweep ([CASE-351](../cases.d/CASE-351.md)); the
  barrier result ([CLAIM-993](../claims.d/CLAIM-993.md)) on small MLPs ([CASE-385](../cases.d/CASE-385.md)). The leads that
  ran the first and third ([LEAD-175](../leads.d/LEAD-175.md), [LEAD-052](../leads.d/LEAD-052.md)) were closed as work done,
  promoting nothing. A second model or a larger one, run under a stated
  decision rule, would widen each; the forgetting study in small
  transformers ([LEAD-043](../leads.d/LEAD-043.md)) is the next for [CLAIM-966](../claims.d/CLAIM-966.md).
- **The test of whether two networks compute the same way is under
  objection from the record's own toy.** The alignment test ([CLAIM-263](../claims.d/CLAIM-263.md),
  interpretive) reads a barrier that survives alignment as a different
  mechanism, a direction no held source tests on deep networks; in small
  MLPs the barrier is set by width, group and path family instead
  ([CLAIM-993](../claims.d/CLAIM-993.md)), which one reading takes to meet its defeater ([CLAIM-994](../claims.d/CLAIM-994.md)).
  The barrier over several path families and the barrier against depth
  at fixed width ([LEAD-157](../leads.d/LEAD-157.md), [LEAD-143](../leads.d/LEAD-143.md)) would decide it.
- **What fixes learnability is two readings, unchosen.** That current
  function does not fix what a network can come to learn ([CLAIM-1013](../claims.d/CLAIM-1013.md),
  interpretive, four resting on it) is objected to by the reading that
  the rescaling changes the procedure, not the learner ([CLAIM-1089](../claims.d/CLAIM-1089.md)). The
  demonstrated result under both ([CLAIM-1043](../claims.d/CLAIM-1043.md)) and its run ([CASE-407](../cases.d/CASE-407.md)) do
  not separate them; a case where the two readings predict differently
  would. The other pairs in "What is open" are of the same kind.
- **It leans on what the record does not yet hold.** Eleven Proposed
  entries have five or more entries resting on them: the shortcut
  account ([CLAIM-1406](../claims.d/CLAIM-1406.md), 23), the search-ranking claims ([CLAIM-1381](../claims.d/CLAIM-1381.md),
  sixteen; [CLAIM-1397](../claims.d/CLAIM-1397.md), nine), the sycophancy claims ([CLAIM-1387](../claims.d/CLAIM-1387.md),
  thirteen; [CLAIM-1446](../claims.d/CLAIM-1446.md), ten), the bounded evaluator ([CLAIM-1393](../claims.d/CLAIM-1393.md), seven),
  the rescaling result and its run ([CLAIM-1043](../claims.d/CLAIM-1043.md), six; [CASE-407](../cases.d/CASE-407.md), seven),
  the crossed intervention ([CASE-404](../cases.d/CASE-404.md), five), evaluative capability
  ([TERM-194](../terms.d/TERM-194.md), six) and developmental preconditioning ([TERM-242](../terms.d/TERM-242.md), five). A
  status review would settle whether the record holds them.

## What is open

- **The root questions** ([QUESTION-039](../questions.d/QUESTION-039.md), [QUESTION-069](../questions.d/QUESTION-069.md), [QUESTION-058](../questions.d/QUESTION-058.md),
  [QUESTION-060](../questions.d/QUESTION-060.md), [QUESTION-051](../questions.d/QUESTION-051.md)) have no answer offered. The line holds
  partial answers, mostly in small models.
- **Whether coarse-to-fine is one order** ([QUESTION-217](../questions.d/QUESTION-217.md)). The line has
  answers for two learners ([CLAIM-929](../claims.d/CLAIM-929.md)) and a bound off symmetry
  ([CLAIM-938](../claims.d/CLAIM-938.md)), and evidence that the orders of refinement, relevance and
  acquisition differ.
- **When training follows the posterior** ([QUESTION-363](../questions.d/QUESTION-363.md)), and what local
  learning-coefficient drops correspond to ([QUESTION-518](../questions.d/QUESTION-518.md)).
- **What optimal learning is** ([QUESTION-495](../questions.d/QUESTION-495.md)) and **what knowing is**
  ([QUESTION-493](../questions.d/QUESTION-493.md)). Both have demonstrated parts and unresolved pairs of
  readings.
- **Pairs for the owner**: [CLAIM-802](../claims.d/CLAIM-802.md) against [CLAIM-823](../claims.d/CLAIM-823.md); [CLAIM-1086](../claims.d/CLAIM-1086.md)
  against [CLAIM-1028](../claims.d/CLAIM-1028.md); [CLAIM-1092](../claims.d/CLAIM-1092.md) against [CLAIM-1059](../claims.d/CLAIM-1059.md); [CLAIM-1013](../claims.d/CLAIM-1013.md) against
  [CLAIM-1089](../claims.d/CLAIM-1089.md); [CLAIM-1138](../claims.d/CLAIM-1138.md) against [CLAIM-1199](../claims.d/CLAIM-1199.md); and the owner's
  truncated-band picture ([CLAIM-854](../claims.d/CLAIM-854.md)) against two alternatives
  ([CLAIM-855](../claims.d/CLAIM-855.md), [CLAIM-856](../claims.d/CLAIM-856.md)).
- **Dozens of replication questions** on the readings the line argues
  from, such as whether neural collapse holds outside its first protocol
  ([QUESTION-202](../questions.d/QUESTION-202.md)), whether the law of balance holds in deep networks
  ([QUESTION-164](../questions.d/QUESTION-164.md)), and whether linear mode connectivity emerges in
  language models ([QUESTION-312](../questions.d/QUESTION-312.md)).

## What would move it next

- **The acquisition-order studies.** The synthetic tree has been run
  ([LEAD-052](../leads.d/LEAD-052.md)); the same skills under two optimizers
  ([LEAD-045](../leads.d/LEAD-045.md)) and dating each distinction's onset by decodability,
  stability, fit and learning coefficient in one small network
  ([LEAD-207](../leads.d/LEAD-207.md)) would test the feature-birth and partial-order results
  together.
- **The superposition results on a second model**, now that the re-run
  is done ([LEAD-175](../leads.d/LEAD-175.md); see "Where it is weak").
- **The Pythia studies** ([LEAD-010](../leads.d/LEAD-010.md), [LEAD-012](../leads.d/LEAD-012.md)), [CLAIM-758](../claims.d/CLAIM-758.md)'s test (see
  "Where it is weak").
- **Representations across checkpoints against nulls** ([LEAD-210](../leads.d/LEAD-210.md)), to
  separate concentration, detectability and collective organization.
- **Mode connectivity beyond toys** ([LEAD-143](../leads.d/LEAD-143.md), [LEAD-157](../leads.d/LEAD-157.md); see "Where it is
  weak").
- **A status review** of the load-bearing Proposed entries "Where it is
  weak" names.

## Where to read more

The root questions are [QUESTION-039](../questions.d/QUESTION-039.md), [QUESTION-069](../questions.d/QUESTION-069.md), [QUESTION-058](../questions.d/QUESTION-058.md),
[QUESTION-060](../questions.d/QUESTION-060.md) and [QUESTION-051](../questions.d/QUESTION-051.md); the later ones [QUESTION-217](../questions.d/QUESTION-217.md),
[QUESTION-363](../questions.d/QUESTION-363.md), [QUESTION-495](../questions.d/QUESTION-495.md) and [QUESTION-493](../questions.d/QUESTION-493.md). The terms are [TERM-131](../terms.d/TERM-131.md),
[TERM-135](../terms.d/TERM-135.md), [TERM-136](../terms.d/TERM-136.md), [TERM-140](../terms.d/TERM-140.md), [TERM-184](../terms.d/TERM-184.md) and [TERM-098](../terms.d/TERM-098.md). The cases most
relied on are [CASE-402](../cases.d/CASE-402.md), [CASE-416](../cases.d/CASE-416.md), [CASE-399](../cases.d/CASE-399.md) and [CASE-302](../cases.d/CASE-302.md). The leads are
[LEAD-052](../leads.d/LEAD-052.md), [LEAD-045](../leads.d/LEAD-045.md), [LEAD-207](../leads.d/LEAD-207.md), [LEAD-175](../leads.d/LEAD-175.md), [LEAD-012](../leads.d/LEAD-012.md), [LEAD-210](../leads.d/LEAD-210.md), [LEAD-143](../leads.d/LEAD-143.md) and
[LEAD-157](../leads.d/LEAD-157.md).

## Membership

Every one of the line's members was gone through, and a member was
judged out of place only if it is not about why trained networks come to
have the structure they have, or about one of the line's questions.

**What was applied.** The line additions and links went into
dmarx/nucleation#920, merged on 2026-12-02:
- gamed-evaluators was added to the eighteen search-ranking and
  sycophancy members filed with this line first, which keep it;
- distributed-agency was added to [QUESTION-122](../questions.d/QUESTION-122.md), [QUESTION-370](../questions.d/QUESTION-370.md),
  [QUESTION-443](../questions.d/QUESTION-443.md) and [CASE-113](../cases.d/CASE-113.md), which ask which unit a trained network's
  conditions and personas belong to, and will-organization to
  [QUESTION-466](../questions.d/QUESTION-466.md), on what objective a model trained on preferences
  maintains;
- four links: [CASE-226](../cases.d/CASE-226.md) bears on [QUESTION-360](../questions.d/QUESTION-360.md) and [QUESTION-439](../questions.d/QUESTION-439.md), [CASE-193](../cases.d/CASE-193.md)
  illustrates [CLAIM-555](../claims.d/CLAIM-555.md), and [CLAIM-1406](../claims.d/CLAIM-1406.md) bears on [QUESTION-039](../questions.d/QUESTION-039.md).

**What waits on the owner.** Nine members are proposed to drop this
line, each keeping another:
- values and evaluation ([CLAIM-1423](../claims.d/CLAIM-1423.md), [CLAIM-1432](../claims.d/CLAIM-1432.md), [TERM-185](../terms.d/TERM-185.md), [TERM-194](../terms.d/TERM-194.md),
  [TERM-195](../terms.d/TERM-195.md), [CLAIM-1341](../claims.d/CLAIM-1341.md)): about agents' values, not trained networks;
- circulation among people ([CLAIM-1232](../claims.d/CLAIM-1232.md));
- a self as an organization of perspectives ([CLAIM-1035](../claims.d/CLAIM-1035.md), [CLAIM-1174](../claims.d/CLAIM-1174.md)).

A tenth drop, [QUESTION-439](../questions.d/QUESTION-439.md), was withdrawn because [ADR-085](../decisions.d/ADR-085.md) keeps it here.
Six search-ranking entries are about the game rather than about training
([QUESTION-549](../questions.d/QUESTION-549.md), [CLAIM-1384](../claims.d/CLAIM-1384.md), [CLAIM-1397](../claims.d/CLAIM-1397.md), [CLAIM-1399](../claims.d/CLAIM-1399.md), [CLAIM-1407](../claims.d/CLAIM-1407.md),
[CLAIM-1420](../claims.d/CLAIM-1420.md)); whether they drop this line now that they carry
gamed-evaluators is the owner's call. One judgement of support is left
for the owner: whether [CLAIM-1162](../claims.d/CLAIM-1162.md) answers [QUESTION-363](../questions.d/QUESTION-363.md) for its toy case,
or a note on the question says so. [LEAD-285](../leads.d/LEAD-285.md) and [QUESTION-153](../questions.d/QUESTION-153.md) are left.

**Members for a line that does not yet exist.** Three questions on
hyperbolic neural codes ([QUESTION-150](../questions.d/QUESTION-150.md), [QUESTION-153](../questions.d/QUESTION-153.md), [QUESTION-162](../questions.d/QUESTION-162.md)) would
belong to a line for neural codes; none is proposed.
