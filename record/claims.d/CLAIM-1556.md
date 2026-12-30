---
number: 1556
status: Proposed
formerly:
- CLAIM-tmp2bm64
title: "An interpretation's evidential, motivational, governance and reproductive fitness can diverge"
short_label: "Fit beliefs can be false"
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that, in organizations whose interpretations' persistence can
  be measured against independent evidence, the interpretations that
  persist are those best supported once their compatibility with
  prevailing authority and their affective consequences for their holders
  are held fixed, so that governance and motivational compatibility add
  nothing to evidential support in explaining which survive; or that the
  four fitnesses cannot be measured apart.
tags:
- epistemology
- cultural-evolution
- society-and-governance
date: '2026-11-28'
line:
- self-correction
- distributed-agency
rests_on:
- CLAIM-1559
complements:
- CLAIM-276
- CLAIM-277
- CLAIM-443
grounds:
- LIT-3351
statement: >-
  An interpretation within an organization has several fitnesses that
  need not coincide: epistemic fitness, its capacity to withstand
  evidential scrutiny; motivational fitness, its capacity to recruit
  affective and behavioural responses; governance fitness, its
  compatibility with prevailing authority; and reproductive fitness, its
  capacity to persist and recruit the resources for its enactment; so
  organizational selection can sustain an adaptive falsehood, poorly
  supported and rewarded, and lose an inconvenient truth, and an
  interpretation's persistence is then explained without assuming it is
  accurate, which gives a mechanism for coherence, fidelity and plurality
  coming apart and for a composite's bias without any member's motivated
  reasoning
summary: >-
  A18 §7, §10 and §11 of the exchange "Hyper Palatable Foods Explained"
  (ChatGPT, 2026-11-28), on the owner's U11. A offers it as "a possible
  mechanism explaining why those properties diverge" in [CLAIM-276](CLAIM-276.md)
  (coherence, fidelity and plurality are separate quantities), and sets it
  against Kunda's individual motivated reasoning ([LIT-3351](../literature.d/LIT-3351.md), unread).
  Its replicator model is an existence demonstration A calls such; the
  reflexive form, authority acquired by compatibility used to reproduce
  that compatibility, is held ([CLAIM-277](CLAIM-277.md), [CLAIM-443](CLAIM-443.md)). The wording is A's
  (ChatGPT, in the exchange "Hyper Palatable Foods Explained"); adopting
  it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-276 — Proposed or Deferred; filed from the same exchange, and the held claim it gives a mechanism for -->

# CLAIM-1556: An interpretation's evidential, motivational, governance and reproductive fitness can diverge

## The claim

A18 §7: "An interpretation might possess: Epistemic fitness … Motivational
fitness … Governance fitness … Reproductive fitness … These need not
coincide." Its quadrant of epistemic fitness against governance
compatibility has four cells: inconvenient truth, aligned inquiry,
uncompetitive error and adaptive falsehood. "An interpretation can be
adaptive relative to the survival or reproduction of a particular
organizational perspective while remaining epistemically defective. … a
department's interpretation of declining performance might protect its
budget, preserve its authority and reinforce its internal cohesion, despite
being poorly supported by the evidence. The interpretation's persistence is
then explicable without assuming that it is accurate."

§11 widens it to meaning: semantic, epistemic, affective and
organizational viability, "Can a perspective sustain it given its
consequences for maintained concerns?" being the third. "The composite
organization need not exhibit an individual-like psychological bias. Its
bias can be realized through the selective organization of otherwise
heterogeneous processes", against Kunda's accuracy and directional goals.

## A18's model, and what it shows

§10: ẋ_i = x_i(f_i − f̄), with f_i = αE_i + βA_i + γG_i, "only a special
cardinal model, not a commitment to their general commensurability". Its
widget scores an evidence-oriented orientation (0.9, 0.2, 0.25) and a
conformity-oriented one (0.35, 0.9, 0.85) on epistemic merit, affective
reward and governance compatibility, and lets the reader set the weights.
The assistant's check, with python3 -I: at the default weights (0.6, 0.8,
0.6) the fitnesses are 0.85 and 1.44, and after the widget's 30 steps the
evidence-oriented share is 0.0001; with weights (1, 0.1, 0.1) they are
0.945 and 0.525, and the share is 0.998. For two types with constant
fitness the replicator equation gives a logistic in (f_E − f_C)t, which is
what the widget draws, so the numbers are right. What it shows is only
that the type with the larger weighted sum wins, which is true by
construction; A calls it "a minimal existence demonstration rather than an
empirical explanation". The interesting model, governance fitness
depending on prevalence and authority, G_i(x_t, W_t), is named and not
built; its loop is [CLAIM-277](CLAIM-277.md)'s trust that entrenches what gained influence
early, and [CLAIM-443](CLAIM-443.md)'s learned prior over who governs.

## On the record

[CLAIM-276](CLAIM-276.md) says the three quantities can move apart; this claim says why
selection would move them apart: it acts on fitnesses other than the
evidential one. It rests on [CLAIM-1559](CLAIM-1559.md)'s selection.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A13 §6

<!-- pattern-ok-file: retired-citations CLAIM-1436 — Proposed; the entries this note of 2026-12-06 names -->

A13 §6 (A's voice, on the owner's U10) sets investigation against
propaganda as two optimization problems: "An investigator must accommodate
the constraints imposed by the object of inquiry. A propagandist can
prioritize the effect of a communication upon its recipients. ... It can
be a battle between production constrained by truth-seeking and
production selected for motivational efficacy." That is this claim's
divergence of epistemic and motivational fitness, applied to whole
productions in an attention market. It is held here and not refiled.

A13 does not cite this claim. It cites [CLAIM-1530](CLAIM-1530.md) for the verification
burden. [CLAIM-1530](CLAIM-1530.md) concerns language models moving the work of showing a
problem solved from producer to reviewer, so A's use is an analogy beyond
its scope. The nearer held claim is [CLAIM-1436](CLAIM-1436.md): "producing a claim costs
less than checking it", flooding and firehose propaganda among its cases.
The claim is unchanged.
