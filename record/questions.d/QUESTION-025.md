---
number: 25
status: Answered
formerly:
- QUESTION-tmpynu0z
title: 'Do correlated or hierarchical attributes in co-occurrence statistics still give linear attribute directions in an embedding, and with them a concept lattice that is not Boolean?'
version: 3
history:
- version: 2
  date: '2026-11-23'
  note: >-
    Answered by CLAIM-902 at the status review's ruling (the owner
    delegated these rulings; ADR-057): the derivation its "What would
    count" names, which it says settles the question. The measurement limb
    (CASE-344) is not needed for the answer.
- version: 3
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-tmprvith, after the pilot of
    #918): carries learned-structure as well, as proposed in the black-
    sheep sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
tags:
- representation-learning
- mathematics
date: '2026-10-09'
line:
- pragmatic-transport
- learned-structure
summary: >-
  [THEORY-185](../theory.d/THEORY-185.md) derives linear directions for binary attributes from
  co-occurrence, but only for independent attributes, which make every
  combination possible and the concept lattice Boolean. The Lattice
  Representation Hypothesis ([LIT-267](../literature.d/LIT-267.md)) and [CLAIM-119](../claims.d/CLAIM-119.md) need the opposite:
  attributes that imply or exclude each other. Whether the linear
  directions survive that structure is not answered by anything the
  record holds.
---
<!-- inactive-ok-file: CASE-344 — new, filed today by LEAD-147 -->
<!-- inactive-ok-file: THEORY-201 — Proposed; cited as partial evidence, not as settled -->
<!-- inactive-ok-file: THEORY-186 THEORY-196 THEORY-188 — Proposed; cited as partial evidence toward an answer, not as settled -->
<!-- inactive-ok-file: THEORY-183 CLAIM-119 LIT-267 — Proposed; cited as the open accounts this question joins -->
<!-- inactive-ok-file: THEORY-292 — Proposed; filed today, cited as partial evidence toward an answer, not as settled -->

# QUESTION-025: Do correlated or hierarchical attributes in co-occurrence statistics still give linear attribute directions in an embedding, and with them a concept lattice that is not Boolean?

## Why it is a question

Two accounts in the record meet at one premise and pull apart on the next
step.

- **[THEORY-185](../theory.d/THEORY-185.md)** (Korchinski, Karkada, Bahri & Wyart, [LIT-863](../literature.d/LIT-863.md)) derives the
  premise. If each binary attribute multiplies co-occurrence independently,
  the PMI is additive across attributes, and a spectral embedding is an
  affine image of each word's ±1 attribute vector. Each attribute is then a
  linear direction, and thresholding it recovers the object–attribute
  incidence exactly.
- **The Lattice Representation Hypothesis** ([LIT-267](../literature.d/LIT-267.md), read in [NOTE-240](../notes.d/NOTE-240.md))
  *assumes* that premise, after Park et al., and reads the thresholded
  incidence as a formal context whose concept lattice the model is said to
  carry. [CLAIM-119](../claims.d/CLAIM-119.md) holds that communicative categories form such a
  lattice: they share attributes and differ in a few constraints.

The derivation's assumption is what the lattice needs to be false. With
independent attributes every combination is possible, so the formal
context is the full hypercube and its concept lattice is Boolean: no
attribute implies another, and there is no hierarchy. Korchinski et al.'s
relaxation to a random subset of words (their §8) adds no structured
implications, and they leave hierarchical attributes as future work, naming
the random hierarchy model of Cagnetta et al. Their sequel ([LIT-860](../literature.d/LIT-860.md),
[THEORY-183](../theory.d/THEORY-183.md)) does the same for continuous attributes, and its Appendix D
finds the binary and continuous subspaces orthogonal: separate, not
nested.

So nothing the record holds says whether the linear directions survive
the structure that makes a concept lattice worth having: attributes that
imply each other (every *poodle* is a *dog*), exclude each other, or
interact in co-occurrence rather than multiplying independently. If they do
not, [LIT-267](../literature.d/LIT-267.md)'s first step fails exactly where its lattice becomes
non-trivial.

## What would count as an answer

- **A derivation.** A generative model of co-occurrence with a stated
  implication structure among binary attributes (a tree, or a general
  formal context), with the spectrum of its PMI worked out: whether each
  attribute still has a direction, how far thresholding recovers the
  incidence, and whether the concept lattice of the recovered incidence
  equals the generating one.
- **A measurement.** In real co-occurrence data, a test of whether the PMI
  is additive across the attributes of a known hierarchy (WordNet
  hypernymy, say), and of how a probe's errors concentrate on attributes
  that imply one another. It would need attributes not annotated by another
  language model, which was [NOTE-240](../notes.d/NOTE-240.md)'s first objection to [LIT-267](../literature.d/LIT-267.md).

Either kind settles the question. A further demonstration that
independent attributes give parallelograms does not.

## What the record holds toward an answer

None of these answers it; together they narrow it.

- **A linear model with hierarchical features already gives tree-shaped
  directions.** Saxe, McClelland & Ganguli 2019 ([LIT-862](../literature.d/LIT-862.md), read in
  [NOTE-666](../notes.d/NOTE-666.md); [THEORY-186](../theory.d/THEORY-186.md)) generate features by diffusion down a tree, which
  makes them imply one another. The item-similarity eigenvectors then
  respect the tree, as tree wavelets: one direction per branching, splitting
  one subtree from its sibling, with eigenvalues falling with depth. So in
  a linear network, implication among features yields linear directions,
  but they are directions for branch contrasts, not one per attribute. That
  is items against features in a supervised model, not word co-occurrence
  and PMI; whether the same holds for a co-occurrence embedding is still the
  question.
- **The hierarchy may live in distances rather than directions.** Sala et
  al. ([LIT-874](../literature.d/LIT-874.md), [THEORY-196](../theory.d/THEORY-196.md)) embed trees in hyperbolic space so
  that every ancestor is nearer than any non-ancestor; Krioukov et al.
  ([LIT-865](../literature.d/LIT-865.md), [THEORY-188](../theory.d/THEORY-188.md)) put hierarchy in a radial coordinate.
  So a failure of linear directions would not show the hierarchy is absent
  from an embedding. But a space that can hold a hierarchy does not show
  that a trained one does: Yang et al. ([LIT-871](../literature.d/LIT-871.md)) find trained
  hyperbolic models order tree levels only 69–75% of the time.
- **A generative model with part–whole implication.** Cagnetta et al.'s
  random hierarchy model ([LIT-877](../literature.d/LIT-877.md), [THEORY-195](../theory.d/THEORY-195.md)) has symbols that
  imply their parents, with the hierarchy visible in simple patch–class
  co-occurrence counts. It has no word attributes and no PMI, so a
  derivation built on it would first have to define attributes as
  ancestors.
- **Implication as containment.** Ganea, Bécigneul & Hofmann's hyperbolic
  entailment cones ([LIT-866](../literature.d/LIT-866.md), [THEORY-189](../theory.d/THEORY-189.md)) encode implication as
  nested regions, a third option beside half-spaces and distances. Cones can
  share descendants, so a partial order fits, but the overlap of two cones
  is not a cone: there are no geometric meets or joins, and so no lattice.
  Trained on the transitive reduction alone, the cones did not recover the
  closure.
- **Hyperbolic curvature is not by itself evidence of hierarchy.** Bianconi
  & Rahmede ([LIT-867](../literature.d/LIT-867.md), [THEORY-193](../theory.d/THEORY-193.md)) concede the same grown complex
  fits a sphere with unequal link lengths. Zhou, Smith & Sharpee's olfactory
  space ([LIT-872](../literature.d/LIT-872.md), [THEORY-191](../theory.d/THEORY-191.md)) and Zhang et al.'s hippocampus
  ([LIT-876](../literature.d/LIT-876.md)) reject only flat cubes, which leaves a sphere or an
  exponential spread of scales open, and neither recovers a hierarchy from
  the data. Zhou et al. do read linear axes for continuous attributes out of
  co-occurrence correlations in the fitted space.
- **What a coarse-graining keeps depends on what it must stay informative
  about.** Koch-Janusz & Ringel ([LIT-873](../literature.d/LIT-873.md), [THEORY-194](../theory.d/THEORY-194.md)) and Larsson,
  Maity & Tsiotras ([LIT-868](../literature.d/LIT-868.md)) choose levels of a given hierarchy by
  mutual information; the second shows a level can carry nothing while the
  levels below it carry much, so a measurement should score every level.
- **In token co-occurrence, a hierarchy shows as partitions and fades with
  depth.** Cagnetta & Wyart ([LIT-883](../literature.d/LIT-883.md), [THEORY-201](../theory.d/THEORY-201.md)) generate
  sequences from a random hierarchy and measure their token–token
  correlations, which fall by about a factor m per level of the common
  ancestor; so a finite corpus shows only the shallow levels. Tuples with
  one parent have identical co-occurrence rows, so the hierarchy shows as
  nested partitions rather than one direction per ancestor, and the paper
  notes that a parent is not a linear feature of its input tuple until
  after a nonlinear layer. That is the nearest the record comes to the
  derivation this question asks for, on part–whole rather than attribute
  hierarchies.
- **Hyperbolic half-spaces as a probe.** Ganea, Bécigneul & Hofmann's
  hyperbolic neural networks ([LIT-879](../literature.d/LIT-879.md)) separate WordNet subtrees with
  geodesic hyperplanes better than Euclidean ones do, in embeddings trained
  on hypernym edges. Probing a co-occurrence embedding with both kinds of
  half-space is one way to make the measurement asked for above.
- **A measuring tool.** Lin et al.'s hyperbolic diffusion embedding
  ([LIT-870](../literature.d/LIT-870.md)) recovers a tree distance from multiscale densities, where
  a single Euclidean view on the same features loses most of it. Run on a
  word co-occurrence graph and scored against WordNet hypernymy, it is one
  way to make the measurement asked for above.
- **On the correlated branch, a joint fit separates what single fits
  entangle.** Erogullari et al. ([LIT-937](../literature.d/LIT-937.md), [THEORY-292](../theory.d/THEORY-292.md)) find that
  concept directions fitted one at a time in CNN classifiers align for
  co-occurring attributes, while a joint fit finds orthogonal directions
  that still separate each. So correlated attributes still have linear
  separating directions there. The setting is labelled image attributes,
  not a co-occurrence embedding, and implications among the labels are
  not analysed.
- **Linearity is graded by exposure.** Merullo et al. ([LIT-972](../literature.d/LIT-972.md),
  [THEORY-269](../theory.d/THEORY-269.md)) find that whether a factual relation is computed by an
  affine map tracks how often its subjects and objects co-occur in
  pretraining. The maps are per-relation maps between hidden states, not
  attribute directions, and the result is a correlation. A probe that
  finds no direction for a rare attribute may be finding low counts.
- **A rival premise: attributes that add, not multiply.** Torii, Maeda and
  Hidaka ([LIT-977](../literature.d/LIT-977.md), [THEORY-271](../theory.d/THEORY-271.md)) get an exact parallelepiped in
  raw counts when aspects combine as a mixture over sentences, and show
  that any non-uniform sentence distribution breaks it. The incidence is
  the full hypercube, so its lattice is Boolean; it touches only the case
  of attributes that interact in co-occurrence.

## Note of 2026-10-11: partial answers linked

[THEORY-183](../theory.d/THEORY-183.md), [THEORY-185](../theory.d/THEORY-185.md), [THEORY-186](../theory.d/THEORY-186.md), [THEORY-195](../theory.d/THEORY-195.md) and [THEORY-201](../theory.d/THEORY-201.md) were cited
above as partial evidence toward an answer, with no typed link. They are
now linked as partial answers (`answered_by`): two derive linear attribute
directions, and three show hierarchical structure learned level by level.
The question stays Open.

## Note of 2026-10-12: a typed partial answer

[THEORY-117](../theory.d/THEORY-117.md) now carries an `answered_by` edge. In supervised models, features go from spurious, to decodable but entangled, to linearly factored as coverage of combinations grows. So correlated attributes at low coverage do not give factored directions.

## Note of 2026-10-12: two prose citations typed

[THEORY-196](../theory.d/THEORY-196.md) and [THEORY-189](../theory.d/THEORY-189.md), which this question's body already cites, now carry `answered_by` edges. [THEORY-196](../theory.d/THEORY-196.md) answers the branch on which hierarchy may live in distances rather than directions: a hyperbolic tree embedding is cheap for shallow, bushy trees and costs bits linear in depth. [THEORY-189](../theory.d/THEORY-189.md) answers the lattice half. Entailment cones encode a partial order, but the overlap of two cones is not a cone, so there are no meets or joins. Neither bears on linear directions.

## Note of 2026-11-22: a derivation, and a first measurement

[LEAD-147](../leads.d/LEAD-147.md) filed both limbs. The derivation, [CLAIM-902](../claims.d/CLAIM-902.md), keeps
multiplicative co-occurrence and allows any implication order among the
attributes. Every attribute is then still an exact affine readout of the
full-rank PMI embedding, and the recovered incidence and its concept
lattice equal the generating ones. So the first step of [LIT-267](../literature.d/LIT-267.md) survives
implication at full rank. On a balanced tree, the PMI eigenvectors are
branch contrasts, the tree wavelets of [THEORY-186](../theory.d/THEORY-186.md). Their eigenvalues fall
strictly with depth for any positive strengths. A truncated embedding
therefore reads out exactly the attributes above a depth cut and merges
siblings below it, so the lattice it carries is the hierarchy cut at that
depth. Along a tree, additivity says no more than that words in the same
finest group share a PMI row; it constrains the PMI only where attributes
cross-cut.

The measurement is [CASE-344](../cases.d/CASE-344.md), on text8 with WordNet 3.0 hypernymy.
Its hierarchy results are in that case. It uses no annotation by a
language model, which answers [NOTE-240](../notes.d/NOTE-240.md)'s first objection for this test.
