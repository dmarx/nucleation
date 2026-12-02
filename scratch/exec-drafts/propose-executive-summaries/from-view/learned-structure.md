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

# How training finds structure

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

Twenty-two of the line's 153 claims are Active, that is, held. Most are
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
- the definitions: learning (TERM-131, 18), hyperribbon (TERM-135, 15),
  dimension (TERM-136, 12), sloppy (TERM-140, 6) and concept
  (TERM-098, 6);
- the cases behind the account of knowing: the watermark-reading
  classifier (CASE-416, 26) and the reappointed chief executive
  (CASE-399, 26);
- CLAIM-1086 (23), CLAIM-1406 (22), CLAIM-697 (8), CLAIM-758 (8) and
  CLAIM-811 (6);
- two cases from the runs, CASE-357 (10) and CASE-404 (5).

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

## Black sheep

Rechecked under ADR-tmprvith v3: a member is a black sheep only if it is
not about why trained networks come to have the structure they have, or
about one of the line's questions (QUESTION-360, on when a learned
distinction becomes a concept, among them). Lines are many-valued. Of
the 57 members the first pass proposed to move or settle, 10 are not
about the line's subject; most of the rest are about it and also about
another line's.

- **Search engine optimization** (9): QUESTION-549, CLAIM-1381,
  CLAIM-1397, CLAIM-1410, CLAIM-1420, CLAIM-1431, CLAIM-1384,
  CLAIM-1399, CLAIM-1407. The search-and-ranking thread of
  gamed-evaluators. Proposal: **add gamed-evaluators** to each, keeping
  learned-structure (the owner's ruling of 2026-12-02: a thread entry
  takes the super-line as an additional line). CLAIM-1381, CLAIM-1410
  and CLAIM-1431 are about this line too: what a ranking trained on the
  web, or on clicks under itself, comes to read. The other six are about
  the game, not about training; see "For the owner".
- **Sycophancy** (9): QUESTION-550, CLAIM-1438, CLAIM-1446, CLAIM-1452,
  CLAIM-1363, ARG-269, LEAD-288, CLAIM-1387, CLAIM-1372. All are about
  what a model trained on approval comes to do and what generalizes from
  it, which is this line's subject. Proposal: **keep, and add
  gamed-evaluators** to each.
- **Already on gamed-evaluators** (3): CLAIM-1393, CLAIM-1589,
  DISTINCTION-001. Each is about what a learner optimized against an
  evaluator learns (DISTINCTION-001's second place). Proposal: **keep**.
- **Valuing and taste** (7):
  - CLAIM-1423 (a new value is a newly consequential distinction),
    CLAIM-1432 (axiological and constitutional frontiers), TERM-185
    (potential consequentiality), TERM-194 (evaluative capability),
    TERM-195 (taste) and CLAIM-1341 (a heuristic as a compiled
    contract) are about agents' values and evaluation, not trained
    networks. Proposal: **drop learned-structure**; each keeps two or
    three other lines. CLAIM-1432 keeps `complements CLAIM-754`, and
    CLAIM-1423 `complements CLAIM-762`.
  - LEAD-285 (separating cases for potential consequentiality).
    Proposal: **leave**: one of its cases, equally predictive
    compressions that differ in later learning cost, is about this line;
    decide when the lead is run.
- **Concepts among communities** (5):
  - CLAIM-620 and CLAIM-621 bear on QUESTION-360, a question of this
    line. Proposal: **keep**.
  - CASE-226 tells agreement in a concept from similarity in the
    organization that maintains it, QUESTION-360's last clause.
    Proposal: **link**, `CASE-226 bears_on QUESTION-360` and `bears_on
    QUESTION-439`; it has no relation at all.
  - CLAIM-1232 (memes diversify perspectives) and QUESTION-439 (rival
    communities sharing an expression) are about circulation among
    people, not learning. Proposal: **drop learned-structure**; they keep
    pragmatic-transport, and QUESTION-439 distributed-agency.
- **Personas and selves** (6):
  - CLAIM-536, CLAIM-543, QUESTION-370 and QUESTION-443 are about the
    structure of a trained language model's persona distribution and
    workspace. Proposal: **keep**; **add distributed-agency** to
    QUESTION-370 and QUESTION-443, which carry this line only.
  - CLAIM-1035 and CLAIM-1174 are about a self as an organization of
    perspectives, not about trained networks; their only tie is a
    rests_on edge into the line. Proposal: **drop learned-structure**;
    they keep distributed-agency.
- **Whose regulation training is** (8): QUESTION-122, CLAIM-367,
  CLAIM-1030, CLAIM-1138, CLAIM-1199, CASE-113, CASE-404, LEAD-105. About
  a deep network during training, so about this line; also about
  distributed-agency's question of which unit a condition belongs to.
  Proposal: **keep**; **add distributed-agency** to QUESTION-122 and
  CASE-113, the two that lack it.
- **QUESTION-466** (what objective a model trained on reward-model
  preferences maintains). About this line. Proposal: **keep, and add
  will-organization**.
- **QUESTION-153** (hyperbolic codes in odour space and the hippocampus)
  is about brains, not trained networks. Proposal: **leave**: it carries
  no other line, so dropping this one would leave it with none. It sits
  with the hyperbolic-geometry questions (QUESTION-150, QUESTION-162)
  until a line for neural codes exists.
- **Realizability first** (6): CLAIM-761, CLAIM-697, CLAIM-695,
  CLAIM-699, CLAIM-756, CASE-295. About what learning changes. Proposal:
  **keep**.
- **Belong, but lack a relation**:
  - CASE-193 (four model classes, singular or regular, frustrated or
    compatible) illustrates CLAIM-347 only. Proposal: **link**,
    `CASE-193 illustrates CLAIM-555`, whose point that singularity does
    not decide compatibility it is the case for.
  - CASE-226: the link above.
  - CLAIM-1163 is flagged as mostly off the line, but it is one of the
    measure-relativity results. Proposal: **keep**.

---

## Workshop notes

**Members gone through.** 375 of 375. Every claim, term, case and
distinction statement read (207); every question, argument and lead
from its one-line entry in the view, with summaries read for 22
questions and claims. Bodies read in part: the hold notes of TERM-131,
CLAIM-697 and CLAIM-263, and CLAIM-754's "Why it holds". First lines
checked for every member, which found the gamed-evaluators material
filed with this line first. No SYNTHESIS opened. Rechecked under
ADR-tmprvith v3: the statements of the 57 members the first pass
proposed to move or settle were read again against the line's blurb and
its questions (see "Recheck").

**Gaps for the record.**
- **The line's thesis is not filed.** That the structure training finds
  is fixed jointly by learner and data, and visible only relative to a
  stated symmetry, path family or measure, is this summary's reading.
  Fill: a CLAIM in the record's voice resting on CLAIM-524, CLAIM-633,
  CLAIM-929, CLAIM-828, CLAIM-799 and CLAIM-387, or reject it.
- **No claim answers QUESTION-039.** The acquisition-order results
  (CLAIM-929, CLAIM-828, CLAIM-774, CLAIM-883, CLAIM-882) bear on it
  and QUESTION-217, but none `answers` either. Fill: a CLAIM, the
  record's voice, that acquisition order is a partial order fixed by the
  learner's operator and the data's strengths, not a chronology.
- **QUESTION-363 is answered in part without the relation.** CLAIM-1057
  and CLAIM-1162 settle its toy case but only `bears_on` it. Fill:
  `answers` on CLAIM-1162, or a note on QUESTION-363 saying which part
  is answered.
- **CASE-193 and CASE-226 unlinked** (see Black sheep).
- **The gamed-evaluators members do not carry that line.** QUESTION-549
  and QUESTION-550 and their answers list learned-structure first.
  Fill: the `line` edits above.

**For the owner.**
- **Candidate claim (the summary's own reading):** the line's thesis,
  as above. It organizes the "Where it has got to" section; if the owner
  rejects it, the section's order still stands, but its opening sentence
  goes.
- The six pairs of alternative readings listed under "What is open".
- TERM-131's version 3.
- The SEO and sycophancy material now keeps this line and adds
  gamed-evaluators, at the ruling of 2026-12-02. Six SEO entries are
  about the game, not about training: QUESTION-549, CLAIM-1384,
  CLAIM-1397, CLAIM-1399, CLAIM-1407 and CLAIM-1420. Under the
  black-sheep test alone they would drop this line once they carry
  gamed-evaluators; the ruling keeps them on it. Whether they should
  drop it is the owner's call.
- The view counts direct dependents only, so it lists 9 promotion
  candidates. Luria's pending report, whose `load_bearing` count
  ADR-156 uses, counts all that rest on an entry and gives more
  (CASE-416, CASE-399, CLAIM-1086 and others). This summary follows
  luria. The view should too.

- Whether to split the line. The rechecked proposals drop only ten
  members, so the line stays broad (order
  of acquisition, measures of representations, what learning changes,
  what a learner knows), and the knowing-and-shortcut part touches
  gamed-evaluators through CLAIM-1406.

**Carried over** from the polished draft's workshop notes:
- Standing corrections kept: CLAIM-392 is Active and demonstrated, told
  as held; CLAIM-356 (held) and CLAIM-367 (Proposed) are told apart;
  CLAIM-629, CLAIM-1101 and CLAIM-1163 are in the standing; CLAIM-1086 is
  the assistant's lean among two alternatives and load-bearing (23).
- Attributions kept: CLAIM-697 and CLAIM-698 the owner's; TERM-131 and
  CLAIM-754 ChatGPT's; CLAIM-758 the owner's in ChatGPT's wording.
- Gaps still open, credited to the polished draft: a note on
  QUESTION-363 saying CLAIM-1057 answers it for the toy model (merged
  with this draft's gap above); a dated note on CASE-197 pointing to
  CASE-402, since its relief is now known to be the posterior's only;
  no entry links the shortcut account (CLAIM-1406: networks learn the
  cheapest reliable structure first) to the acquisition-order question
  QUESTION-039. Fill: `CLAIM-1406 bears_on QUESTION-039`, or a
  QUESTION, the record's voice.
- Not carried: the synthesis-revision gap and the recommendation to hold
  the summary until a synthesis review, both retired by ADR-tmprvith;
  CLAIM-759 and CLAIM-761 are told here without one (CLAIM-761 only in
  the standing).

**Recheck** (ADR-tmprvith v3, 2026-12-02).
- Proposals before: 57 members, of which 39 were to move, re-line or
  drop, 9 to add a line, 1 to link and 8 to leave.
- Proposals after: 57. Keep 20; add a line 23 (gamed-evaluators on 18,
  distributed-agency on 4, will-organization on 1); link 2 (CASE-193,
  CASE-226); drop this line 10; merge or retire 0; leave 2 (LEAD-285,
  QUESTION-153).
- Drops that remain, each about agents, communities or selves and not
  about trained networks, and each keeping another line: CLAIM-1423,
  CLAIM-1432, TERM-185, TERM-194, TERM-195, CLAIM-1341 (values and
  evaluation); CLAIM-1232, QUESTION-439 (circulation among people);
  CLAIM-1035, CLAIM-1174 (a self as an organization of perspectives).
- Left with no line by a drop: none. QUESTION-153 is off the subject
  and has no other line, so it is left.

### ADR-085 check (2026-12-02)

Checked by `scratch/formal/check_proposals.py` against ADR-085 and across all twenty summaries. These drops in the "Black sheep" section above are **withdrawn**, and the members keep this line:

- by ADR-085, since each answers, objects to, bears on or refines an entry whose first line is this one (1): QUESTION-439;
