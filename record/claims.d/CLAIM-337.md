---
number: 337
status: Proposed
status_note: >-
  On 2026-10-29: Its grounds [THEORY-662](../theory.d/THEORY-662.md) and [THEORY-564](../theory.d/THEORY-564.md) are Proposed: no
  fitted test of Brouillet and Friston's fluency inference, and Smith et
  al.'s structure learning is one simulation. It also grounds on
  [THEORY-577](../theory.d/THEORY-577.md), Proposed, but uses only that reading's first clause, that
  problem reports are behaviour.

  On 2026-11-06: Rechecked after the unread grounds of [CLAIM-162](CLAIM-162.md) and
  [CLAIM-541](CLAIM-541.md) were removed (2026-10-30, 2026-11-06), [CLAIM-358](CLAIM-358.md)'s
  vocabulary revision (2026-11-04), and the reading of Gershman, Blei
  and Niv ([LIT-2011](../literature.d/LIT-2011.md), 2026-11-04). None touches its grounds: [THEORY-662](../theory.d/THEORY-662.md)
  and [THEORY-564](../theory.d/THEORY-564.md) are still Proposed, for want of a fitted test of
  fluency inference and for resting on one simulation of structure
  learning.
formerly:
- CLAIM-tmp9cjyo
title: 'Active inference already runs an inner loop'
statement: >-
  Active inference already runs an internal loop: mental action selects
  among higher-level cognitive states and sets the precision of lower-level
  observations, structure learning reshapes the generative model without
  action, and a judgement is behaviour, so a judgement–observation loop may
  be action and perception one Markov blanket inward
version: 3
history:
- version: 2
  date: '2026-10-29'
  note: >-
    Sixteenth status review (ADR-057): its target, CLAIM-341, which the
    body argues against throughout, written into objects_to, since a
    body citation doing an objection's work goes in the field. The claim
    is unchanged.
- version: 3
  date: '2026-12-22'
  note: >-
    "What it does not say" narrows the mental-action strand to one level,
    after the reading of Sandved-Smith et al. (NOTE-958): only the
    attentional level has policies, "stay" and "switch", and
    meta-awareness is not acted on. The statement is unchanged.
role: counter
warrant: interpretive
tags:
- probabilistic-modeling
- cognition
- neuroscience
date: '2026-10-16'
line:
- distributed-agency
- pragmatic-transport
objects_to:
- CLAIM-341
grounds:
- LIT-1191
- LIT-1195
- THEORY-662
- THEORY-564
- THEORY-577
summary: >-
  The assistant's, A1 of the exchange of 2026-10-16, on active inference's
  behalf, strengthened at A4. Sandved-Smith et al. cast mental action as
  policy selection over higher-level cognitive states; Brouillet and
  Friston make felt fluency an inference about the precision of one's own
  processing; Smith et al. let a generative model grow its own structure
  by inference and learning alone. With Chalmers's point that judgements
  are behaviour, the owner's judgement is active inference's action
  relocated. What it does not reach: the diagram. A redescription with no
  action on the world concedes that action on the world is not part of
  the loop.
complements:
- CLAIM-541
---
<!-- pattern-ok-file: retired-citations CLAIM-162 — Proposed, Open, Deferred or Unavailable; cited from the exchange "Assess SDT Coverage" of 2026-11-02 as open, works registered unread among them -->

# CLAIM-337: Active inference already runs an inner loop

## The claim

The objection, at full strength. Active inference does not confine action
to the body.

- **Mental action.** Sandved-Smith et al. ([LIT-1191](../literature.d/LIT-1191.md)) "cast mental action
  as policy selection over higher-level cognitive states and add a further
  hierarchical level to model meta-awareness states that modulate the
  expected confidence (precision) in the mapping between observations and
  hidden cognitive states" (read in [NOTE-958](../notes.d/NOTE-958.md)). At the attentional
  level, mental action changes the agent's true attentional state, and so
  what it then observes of itself: action and perception one level
  inward. At the perceptual level it does not change content. The stimuli
  are "predetermined, with a deviant stimulus shown every 20th time step",
  and mental action changes only their precision. Parr and Friston
  ([LIT-1195](../literature.d/LIT-1195.md), read in [NOTE-956](../notes.d/NOTE-956.md)) separate attention, the precision
  given to data, from salience, the epistemic value of an action that
  samples them. They never call attention an action. Covert precision
  changes what is observed only by biasing "planning in favour of an
  overt saccade".
- **Judgement fixing what is observed.** Brouillet and Friston
  ([THEORY-662](../theory.d/THEORY-662.md)): the feeling of fluency is an inference about the
  precision of one's own processing, and because its cause is internal, a
  felt discrepancy is attributed to "the most salient external source", as
  familiarity, liking or a sense of error. No body is in that loop
  ([NOTE-785](../notes.d/NOTE-785.md)).
- **The observer reshaped without action.** Smith et al. ([THEORY-564](../theory.d/THEORY-564.md)):
  a bounded generative model "can learn its own structure with no
  machinery beyond inference and learning". Spare hidden-state slots fill
  when an observation fits none of the learned causes. During that
  learning, reporting policies are disabled ([NOTE-485](../notes.d/NOTE-485.md)). Active inference
  thus has [CLAIM-341](CLAIM-341.md)'s diachronic loop, in which judgement reshapes
  the observer, inside one generative model whose likelihood is learned.
- **Judgement is behaviour.** Chalmers ([THEORY-577](../theory.d/THEORY-577.md)): "Our judgments
  that consciousness poses a hard problem are behaviour." If judgements
  are behaviour, keeping judgement while cutting action relabels the
  action rather than removing it.

In a deep model, a higher level's outputs are a lower level's priors and
its inputs are the lower level's posteriors, so the lower level is,
formally, the higher level's environment. The judgement is mental action
at the upper level, and the observation is what the lower level returns.
"Cutting action out" draws the blanket around the upper level and calls
what crosses it judgement.

## What it does not say

- It does not save the diagram. Every item above runs with no action on
  the world. If the loop is redescribed as mental action, precision and
  structure learning, the redescription concedes [CLAIM-341](CLAIM-341.md)'s point
  that action on the world is not part of it, and the disagreement is
  about whether the diagram should say so.
- Where the blanket goes is a modelling choice, made before the blanket is
  found ([THEORY-073](../theory.d/THEORY-073.md); [NOTE-447](../notes.d/NOTE-447.md): an external intervention has "exactly the
  same formal properties" as an internal cause). So "one blanket inward"
  is always available, and the objection costs little to make and says
  little.
- The readings narrow the objection. In Sandved-Smith et al., mental
  action changes perceptual precision, not perceptual content, which is
  the line [CLAIM-341](CLAIM-341.md) draws. And "mental action selects among
  higher-level cognitive states" holds there for one level only: the
  attentional level has policies, two of them, "stay" and "switch", while
  meta-awareness is not acted on, its state being set by the generative
  process of the simulation ([NOTE-958](../notes.d/NOTE-958.md)). Nothing in that model is learned, so the
  structure-learning strand rests on [THEORY-564](../theory.d/THEORY-564.md) alone. Parr and
  Friston give attention no power to change content short of an overt
  saccade, which is action on the world.

## Note of 2026-10-31: the owner's "sounds close to FEP"

At U8 of the exchange "Analyze nucleation concepts" the owner said the
assistant's "Inquiry is the reflexive transformation of the apparatus of
individuation" "sounds close to FEP". A8 introduced Smith et al.'s
structure-learning paper as prior art. The record holds it ([LIT-615](../literature.d/LIT-615.md), read
in [NOTE-485](../notes.d/NOTE-485.md)), and it is one of this claim's grounds. A8's caution is the
one this claim's "What it does not say" already makes: free-energy
minimization passes "too quickly from an admissible inferential
description to the claim that the described system physically performs
inference". The owner's other comparison at U8, that the record's unit of
explanation "feels very 'wu-wei'", is not filed. The record's nearest
entries are [CLAIM-358](CLAIM-358.md) (local accommodation lowers the amortized cost of
arbitration), [CLAIM-162](CLAIM-162.md) (flow reported as effortless) and [LIT-910](../literature.d/LIT-910.md)
(*Effortless Attention*, Unavailable).

## Note of 2026-11-02: wu-wei, coded

The owner's "very wu-wei" came back in the exchange "Assess SDT Coverage" (2026-11-02), this time of Ott–Grebogi–Yorke
control of chaos (U17). This note's predecessor recorded it as appearing once
and not filed. On its second appearance it is filed as [CLAIM-541](CLAIM-541.md),
Proposed, beside [CLAIM-162](CLAIM-162.md) and [CLAIM-358](CLAIM-358.md).

## Note of 2026-11-04: Gershman, Blei & Niv, "Context, learning, and extinction", read

Gershman, Blei & Niv (2010), [LIT-2011](../literature.d/LIT-2011.md), read in [NOTE-1547](../notes.d/NOTE-1547.md), formalise the same problem, inferring that a new hidden state exists, differently. They use a Chinese restaurant process prior admitting an unbounded number of latent causes, inferred online by a particle filter, rather than a fixed pool of spare hidden-state slots. It is a rival formalisation, not a test, and it says nothing about mental action or internal loops. It leaves open whether the two differ in prediction when the states needed exceed the spare pool. No status changes.
