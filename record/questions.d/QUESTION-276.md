---
number: 276
status: Open
formerly:
- QUESTION-tmpixgs8
title: 'How can overlapping higher-level perspectives be identified from the activity of the members who realize them, without being inserted into the model and without their number being fixed in advance, and told apart from coactivity that a common cause produces; and does a structure so inferred, such as a feature allocation under an Indian buffet prior or a nested topic hierarchy, predict an organization''s responses to interventions on its records, membership and authority better than its communication and authorization relations alone?'
version: 1
history:
- version: 1
  date: '2026-10-26'
  note: >-
    Filed from T18–T22 of the exchange "Experimental Infrastructure
    Review": the methodological question T18–T20 raised about the Northstar
    simulation, merged with the owner's two proposals for answering it,
    hLDA (T21) and the Indian buffet process (T22).
tags:
- social-ontology
- probabilistic-modeling
- causality
- individuation
date: '2026-10-26'
line: distributed-agency
refines:
- QUESTION-259
summary: >-
  The owner's T18 made employees the population from which an
  organization's perspectives form, and [QUESTION-259](QUESTION-259.md) asks how such
  populations generate perspectives. This asks the prior, methodological
  question: how one would know that they had. The Northstar simulation's
  analyzer ([CASE-166](../cases.d/CASE-166.md)) found "candidate organizational modes" with the
  number of factors fixed, and its reply said they "could reflect shared
  environmental disturbances". The owner's answer, at T21 ("i wonder if
  something like hLDA might fit here") and T22 ("maybe we could benefit
  from a restaurant process model, like an indian buffet model"), is a
  Bayesian nonparametric latent structure. Those are this question's
  candidate methods, not its answer. It does not ask whether perspectives
  exist in firms.
---
<!-- inactive-ok-file: CLAIM-327 CLAIM-427 — Proposed; the claims and terms the question is framed by, cited as open, nothing here rests on their being settled -->

# QUESTION-276: How can overlapping higher-level perspectives be identified from the activity of the members who realize them, without being inserted into the model and without their number being fixed in advance, and told apart from coactivity that a common cause produces; and does a structure so inferred, such as a feature allocation under an Indian buffet prior or a nested topic hierarchy, predict an organization's responses to interventions on its records, membership and authority better than its communication and authorization relations alone?

## Why it is a question

Four conditions pull against each other, and each turn of the exchange
added one.

1. **Not inserted.** "Organizational perspectives are patterns we attempt
   to identify in that machinery—not additional agents we insert above it"
   (T19), so "there is no PerspectiveState inside CorporateState". This is
   [CLAIM-418](../claims.d/CLAIM-418.md)'s first part as a constraint on method.
2. **Overlapping.** Participation is not exclusive ("there is no
   requirement that ∑_p w_ep,t = 1", T19). T22: "perspectives need not be
   mutually exclusive, and we shouldn't have to decide in advance how many
   there are." A partition into clusters cannot express this, and T21 noted
   that classical hLDA gives each document one path through its tree,
   which the nested HDP relaxes ([LIT-002](../literature.d/LIT-002.md), [NOTE-023](../notes.d/NOTE-023.md)). The reading confirms it:
   in hLDA two documents share a topic only by sharing the whole path
   above it ([THEORY-969](../theory.d/THEORY-969.md)).
3. **Not common cause.** T18 §5: "a dynamical mode is not automatically a
   perspective. A high-variance activity pattern might merely reflect a
   shared reporting schedule." T22: "correlated activity may be caused by
   common external events. Employees responding to the same incident don't
   necessarily constitute one emergent perspective." That is [CASE-101](../cases.d/CASE-101.md)'s
   first population, whose members "respond alike to a common input", and
   [QUESTION-063](QUESTION-063.md)'s shared drive against coupling. A check filed with
   [CASE-166](../cases.d/CASE-166.md) finds three cross-departmental modes among employees who
   never interact.
4. **More than the graph.** T22 §6: "Can inferred participation predict
   the effect of changing an authorization pathway, beyond what the
   authorization graph already tells us? … If an IBP detects an
   organizational mode but that mode adds nothing once communication and
   authority are modeled, we should be reluctant to identify it as a
   causally important perspective." And: "We'd also need to allow the
   inference procedure to find no persuasive organizational perspectives
   at all."

The record holds the parts. [TERM-072](../terms.d/TERM-072.md) says its organizational sense "would
be shown wanting … if sense 1 could not be told from coordinated feedback
in general". [CLAIM-327](../claims.d/CLAIM-327.md) gives a candidate criterion: a collective variable
is in the dynamics when members read it, condition on it and regenerate
it. [CLAIM-135](../claims.d/CLAIM-135.md) says recovery is reconstruction, identification and
constitution, and identifiability reaches the second at most. [CLAIM-154](../claims.d/CLAIM-154.md) and
[CLAIM-188](../claims.d/CLAIM-188.md) price naming a recovered unit, which an inferred number of
features is. [CLAIM-427](../claims.d/CLAIM-427.md) says that recovering modes in the framework's own
terms counts for nothing. What no entry asks is the combined question for
a population of members whose higher-level organization is to be
inferred.

## The candidate methods

- **hLDA and the nested HDP** (T21): a topic hierarchy over the content of
  members' messages ([LIT-1542](../literature.d/LIT-1542.md), [NOTE-1176](../notes.d/NOTE-1176.md)). T21 said not to "identify its topics directly with
  perspectives", and to "allow the hierarchy to lose if it doesn't provide
  useful explanatory compression". The record already holds a
  nonparametric topic model fitted jointly with an author network
  ([LIT-013](../literature.d/LIT-013.md)'s Twitter-Network Topic Model, [NOTE-008](../notes.d/NOTE-008.md)), which is the
  topics-and-relations combination T21 proposed. T21 also named the
  author–topic model ([LIT-1546](../literature.d/LIT-1546.md)) and the mixed membership stochastic
  blockmodel ([LIT-1553](../literature.d/LIT-1553.md)).
- **A feature allocation under an Indian buffet prior** (T22, developed at
  T23): which members hold which latent features, with their number left
  open (the review T22 cites, [LIT-1556](../literature.d/LIT-1556.md), [NOTE-1172](../notes.d/NOTE-1172.md)). T23's dynamic beta–Bernoulli form is [CASE-165](../cases.d/CASE-165.md), with its checks.
  T23 recommends fitting it to a mechanistic simulator that does not itself
  assume the prior ("Option A"), so that "feature discovery can be tested
  against a world that did not itself assume IBP-distributed employees".

Either way, [CLAIM-454](../claims.d/CLAIM-454.md) says what a recovered feature could amount to:
at most a constituent of a perspective, whose organization lies in
relations the allocation leaves open.

## What the readings of the candidate methods show

All seven works T21–T23 cite were read on 2026-10-26.

- **Only the feature allocation overlaps as condition 2 asks.** hLDA's
  overlap is nested: a member shares a theme with another only by sharing
  everything above it ([THEORY-969](../theory.d/THEORY-969.md)). In the author–topic model and the
  blockmodel a member's participation is a vector on the simplex, so more
  of one theme is less of another ([NOTE-1180](../notes.d/NOTE-1180.md), [NOTE-1179](../notes.d/NOTE-1179.md)). The
  beta-process family is the one whose participation has no sum-to-one
  constraint.
- **Inferred memberships are not identified.** The author–topic model and
  the blockmodel each leave a continuum of changes of basis free, beyond
  the permutations their papers name ([THEORY-972](../theory.d/THEORY-972.md), [THEORY-993](../theory.d/THEORY-993.md);
  [CLAIM-148](../claims.d/CLAIM-148.md)'s note of 2026-10-26). So a comparison under condition 4 has
  to be made on predicted edges and intervention outcomes, never on the
  memberships themselves.
- **Condition 4 needs extending the relational baseline.** The blockmodel
  is the natural model "given the communication and authorization
  relations", but as published it models only one static graph's edges,
  with no dynamics or interventions; it would have to be extended to the
  intervention outcome. The topic models cannot pass T21's own
  falsification test (identical messages, different authorization
  pathways), as T21 expected of "a content-only hLDA model": their
  likelihoods see only words and authorship.
- **Time and groups have established forms, with gaps.** The dependent IBP
  lets features appear and fade over a covariate such as time without
  fixing their number, with each feature's prevalence held fixed
  ([THEORY-1006](../theory.d/THEORY-1006.md)). The hierarchical beta process shares a feature
  library across groups with group-specific prevalences, but each member
  belongs to one fixed group ([THEORY-1015](../theory.d/THEORY-1015.md)). A beta-process hierarchy
  over overlapping and changing groups is not in the literature read, and
  is an open part of this question.
- **An intermediate layer is still co-occurrence.** Correlated
  latent-feature models put a layer of categories over the features
  ([THEORY-1012](../theory.d/THEORY-1012.md)), a candidate for something between a feature and a
  perspective. A category is a pattern of co-occurrence, so by
  [CLAIM-454](../claims.d/CLAIM-454.md)'s standard it is not a perspective either; and in those
  models a category can switch features on, never off.

## What would count as an answer

A procedure that (i) recovers overlapping modes with their number
inferred, (ii) separates them from modes a shared exogenous driver
produces in a model with no interaction, and (iii) predicts the effect of
intervening on the coupling (team records, delegation, membership,
authorization pathways) better than an equally flexible model given the
communication and authorization relations and no modes, on held-out
interventions. A showing that no such procedure adds anything beyond the
relational graph would answer it too, in the negative.

## What would not answer it

- A factorization that fits trajectories, however flexible.
- Recovering the prior's structure from data generated under that prior,
  which tests the inference, not the structure ([CLAIM-203](../claims.d/CLAIM-203.md)'s note of
  2026-10-26). hLDA's paper has the published example: eight of ten trees
  recovered from corpora simulated under its own prior ([THEORY-1010](../theory.d/THEORY-1010.md)).
- A mode named after the departments or roles that make it up.

## Note of 2026-11-04: the individuation of motivating perspectives, from "Organizational Nucleation and SLT"

A28 asked this question for one agent's perspectives: "What makes two
different motivational responses enactments of the same motivating
perspective, rather than distinct motivations that merely share a cue or a
goal?" ([TERM-104](../terms.d/TERM-104.md)). It restates two conditions at the scale of an
individual. On overlap (condition 2): "A perspective might involve several
dynamically coupled processes, and one process might participate in several
perspectives." On counting: "we shouldn't automatically infer the number of
perspectives from the number of measured activation modes" ([CLAIM-454](../claims.d/CLAIM-454.md)).

It adds a candidate test of identity. A28's counterfactual signature asks
which change of interpretation moves readiness with the opportunity held
fixed, and two responses would be one perspective's if they share one.
[CLAIM-405](../claims.d/CLAIM-405.md) and [CLAIM-152](../claims.d/CLAIM-152.md) say such a test is well defined only once its
criterion is fixed, so an answer should state what the signature is
sufficient for. A28 ran no model. The wording is A's, sharpened by the
reader; adopting it is the owner's call. No status changes.

## Note of 2026-11-04: Kemp, Perfors and Tenenbaum, "Learning overhypotheses", read

[LIT-2017](../literature.d/LIT-2017.md), read in [NOTE-1544](../notes.d/NOTE-1544.md), qualifies this question weakly. Its
ontological-kinds model puts a Chinese-restaurant prior over categories and
infers how many kinds there are, objects and substances, from the
categories' features and their variability, so a higher-level grouping is
found without its number being fixed. But it is a partition: each category
belongs to one kind, so it is no precedent for overlap, which remains the
Indian-buffet line of [LIT-1623](../literature.d/LIT-1623.md) and [LIT-1556](../literature.d/LIT-1556.md). It says nothing about telling
such groupings from a common cause, or about interventions. No status
changes.

## Note of 2026-11-04: Kemp, Goodman and Tenenbaum, "Learning to Learn Causal Models", read

[LIT-2008](../literature.d/LIT-2008.md), read in [NOTE-1551](../notes.d/NOTE-1551.md), qualifies this question. Its
Experiment 4 and model infer categories of objects from pairwise
interactions alone, with no distinguishing features and their number not
fixed: a precedent for inferring higher-level structure from how members
act together. The interaction trials are interventions, a block placed in
the machine, which bears on the worry about coactivity from a common
cause. It leaves open the rest: the categories partition and do not
overlap, and the evidence is adults' predictions and sorts in one
paradigm, not an organization's responses to interventions on its
records, membership and authority. No status changes.

## Note of 2026-11-04: Gershman, Blei & Niv, "Context, learning, and extinction", read

Gershman, Blei & Niv (2010), [LIT-2011](../literature.d/LIT-2011.md), read in [NOTE-1547](../notes.d/NOTE-1547.md), give a worked case of inferring latent causes from observations without fixing their number in advance: a Chinese restaurant process mixture. Each observation belongs to exactly one cause, so it cannot represent overlapping perspectives. The authors defend that choice against product-style models (pp. 204–205), and a product-style model is what this question needs. It leaves open the feature-allocation counterpart. No status changes.

## Note of 2026-11-04: Körding, Beierholm, Ma, Quartz, Tenenbaum and Shams, "Causal Inference in Multisensory Perception", read

Körding et al. (2007), [LIT-2010](../literature.d/LIT-2010.md), read in [NOTE-1541](../notes.d/NOTE-1541.md), is a minimal case of telling a common cause from independent sources by inference from behaviour. Their observer computes the posterior probability that a visual and an auditory cue share a cause, which the paper says "amounts to a Bayesian model selection problem", and the model fits localization responses better than forced fusion or forced segregation. It qualifies the question rather than answering it: there are two candidate structures, one cause or two, fixed in advance, and their prior is a constant fitted per dataset, so nothing is learned about how many structures there are. It leaves open how the structures, and how many, would be inferred. No status changes.

## Note of 2026-11-04: Collins and Frank, "Cognitive control over learning", read

[LIT-2012](../literature.d/LIT-2012.md), read in [NOTE-1545](../notes.d/NOTE-1545.md), qualifies this question. Its context–task-set model infers a growing number of latent rules from behaviour alone, under a Chinese-restaurant-process prior, with the number not fixed in advance; the clusters are identified only by the stimulus–action–outcome contingencies they condition, not by how the contexts look. The paper's own validation is that the model, fitted to a neural network's choices, recovers the number of prefrontal "stripes" the network used without access to them: a precedent for checking an inferred latent structure against a known one. It leaves the rest open: the structure is a partition, not an overlapping feature allocation; which input dimension is the context is given to the model, or read from a reaction-time proxy; and nothing separates the inferred structure from coactivity that a common cause produces. No status changes.

## Note of 2026-11-04: Collins, Cavanagh and Frank, "Human EEG Uncovers Latent Generalizable Rule Structure", read

[LIT-2007](../literature.d/LIT-2007.md), read in [NOTE-1550](../notes.d/NOTE-1550.md), qualifies this question. It corroborates a latent structure, the task-set organization each participant built incidentally, through several observables at once: behavioural transfer, lateral-prefrontal switch potentials stratified by the structure, and a classifier trained on a separate task, two of which covary with later generalization. It also shows the limit. The latent assignment itself comes from a behavioural switch-cost proxy, the indices agree with each other only marginally (ρ = 0.33, p = 0.068), and the sample is Collins and Frank's (2013) Experiment 2, so the corroboration is within one dataset. It leaves open whether observables that are independent in this sense can tell a constructed structure from a common cause. No status changes.

## Note of 2026-11-22: the feature prior against a matched shared-driver null, run

<!-- inactive-ok-block: CASE-337 CLAIM-910 — new; this date's study and its finding -->
[LEAD-144](../leads.d/LEAD-144.md) ran conditions (ii) and (iii) in one linear family
([CASE-337](../cases.d/CASE-337.md)), with the communication relations and without the
authorization ones. With a shared driver tuned to give the same
within-group correlation as members' coupling, the feature allocation
under [CASE-165](../cases.d/CASE-165.md)'s prior found the groups under both, more readily under
the driver, and did not add to the communication graph in predicting
held-out cuts and pulses. It also found a difficulty the question does not
state: the "equally flexible model given the communication and
authorization relations and no modes" is itself confounded by a persistent
driver, and invents coupling where there is none (a predicted cut effect
of −0.18 where the truth is 0). Adding the features left that error;
observing the driver removed it. So beating the relational baseline is not
sufficient for (iii) where a common cause may be present
([CLAIM-910](../claims.d/CLAIM-910.md), Proposed). It is a negative answer for this family
only; a joint state-space fit, nonlinear coupling and team records remain.
No status changes.

## Note of 2026-12-09: the joint fit, run

<!-- inactive-ok-block: CASE-tmpp4s8z CLAIM-tmpkngzj — new; the run of this date and its finding -->
[LEAD-144](../leads.d/LEAD-144.md)'s joint state-space arm ([CASE-tmpp4s8z](../cases.d/CASE-tmpp4s8z.md), [CLAIM-tmpkngzj](../claims.d/CLAIM-tmpkngzj.md)):
features fitted together with the communication graph, as persistent
latent drivers, meet condition (ii) in a linear family, but as a detector
of the common cause, since they are what the shared-driver world has and
the coupled world lacks. Condition (iii) is met in that family with 2,400
days of observation (pulses, and cuts nearly), not with 600. So a structure
under an Indian buffet prior can improve on the relations alone at
predicting interventions when fitted with them, by absorbing what is not
interaction. No status change.
