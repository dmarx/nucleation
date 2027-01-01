---
number: 1290
status: Active
formerly:
- THEORY-tmpakm3a
title: 'Fit alone can''t choose among dynamical models'
short_label: "Fit can't choose models"
statement: >-
  A dynamical model whose variables are properties of parts and operations
  already identified by experiment explores the dynamics of that mechanism,
  while one that posits its parts de novo and is checked only by fit to
  behaviour shows at most how a mechanism of that kind could produce the
  behaviour; fit can rule such models out but usually cannot decide between
  competing architectures that each fit, and what decides is independent
  evidence about the parts
version: 2
history:
- version: 1
  date: '2026-11-01'
  note: >-
    Filed Active from NOTE-1492, the reading of Bechtel and
    Abrahamsen in full. Their argument is from cases, not a theorem. But
    its core, that matched behaviour leaves architecture open, is
    demonstrated in the record by the construction of CLAIM-519, and
    nothing in the record contradicts it.
- version: 2
  date: '2026-11-11'
  note: >-
    Reading review of 2026-11-11, by topic (mind and philosophy part;
    ADR-091, ADR-093): corroborates CLAIM-515 and CLAIM-519.
    CLAIM-515's note of 2026-11-01 says what decides between
    architectures "is this claim's 'interventions that discriminate
    implementations', with a field's history behind it"; CLAIM-519's
    note of the same day, "a precedent in cognitive modelling", says
    Bechtel and Abrahamsen "make this claim's methodological point
    about cognitive models in general". Each is evidence the claim
    does not need (ADR-058). No other change.
tags:
- philosophy-of-science
- cognition
date: '2026-11-01'
source:
- LIT-1936
summary: >-
  Bechtel and Abrahamsen (2010), [LIT-1936](../literature.d/LIT-1936.md), read in [NOTE-1492](../notes.d/NOTE-1492.md).
  Circadian models came after the clock's parts were found in the
  laboratory, and they explore those parts' dynamics. Cognitive models
  posit their parts. "Empirical evidence can rule out specific models, but
  usually cannot decide between competing architectures" (p. 332). It does
  not say de novo models are worthless: they make the same six kinds of
  contribution, at weaker standing. Nor does it say that anchoring makes a
  model right.
corroborates:
- CLAIM-515
- CLAIM-519
---
<!-- pattern-ok-file: retired-citations THEORY-2423 — Proposed; the reading filed on 2026-12-04 -->
<!-- pattern-ok-file: retired-citations CLAIM-519 — Proposed; the record's world-model claim and its four-question principle, cited as the claims this reading bears on -->

# THEORY-1290: Fit alone can't choose among dynamical models

## Source

Bechtel and Abrahamsen (2010), [LIT-1936](../literature.d/LIT-1936.md), §§2, 4–5, pp. 322–323 and
328–332; read in [NOTE-1492](../notes.d/NOTE-1492.md).

## What was actually shown

- **The definition (p. 323).** A dynamic mechanistic explanation takes
  "properties of certain parts or operations of the mechanism" into the
  model "as variables or parameters, thereby anchoring that model to the
  mechanistic account".
- **The contrast (p. 329).** "Circadian modelers begin with an existing
  mechanistic account ... The characterization of the whole mechanism, in
  detail, is a prior task achieved by other methods." For cognitive
  scientists, "the computational model, with its hypothesized
  representations and operations, is the only available account of the
  mechanism", and "the only empirical check on this is the extent to which
  the model as a whole approximates the behavior of humans".
- **The consequence, in a case (p. 330).** Rumelhart and McClelland's
  single network and Pinker and Prince's dual mechanism each answered the
  other's new phenomena by modification. "In the absence of this source of
  constraint ... the ensuing conflicts are often irresolvable. The relevant
  models are underdetermined."
- **The same limit, four more times (pp. 330–332).**
  - Beer's walking controllers, the "less hypothetical" one, being
    partly grounded in neural research.
  - McClelland et al.'s consolidation model.
  - Hinton and Shallice's deep dyslexia network.
  - van Leeuwen's lattice.

  For each the paper says the inference to the actual mechanism is
  supported "only indirectly", or holds only "if it in fact employs"
  the model's organization.
- **What could have failed.** A de novo model's fit could have singled out
  its architecture, as when no rival fits at all. In the past-tense case
  rivals did fit, after modification.

## What this does not say

- **That anchored models are right.** Anchoring makes the variables refer
  to something. The equations can still "misrepresent or leave out
  critical components" (p. 325).
- **That de novo models contribute nothing.** They demonstrate adequacy
  (C1) and explore parameters (C2), and Hinton and Shallice's offered a
  new explanation of a disorder. Their standing is how-possibly.
- **That fit can never decide.** "Usually" is the paper's word. A model
  can be ruled out, and a set of rivals can be pruned to one if the
  phenomena are rich enough. The paper gives no measure of when.
- **A general theorem of underdetermination.** That comes from the
  record's own construction ([CLAIM-519](../claims.d/CLAIM-519.md)): over a fixed interface and
  horizon, a lookup table reproduces any agent's interaction law exactly.

## Connections

- **[CLAIM-519](../claims.d/CLAIM-519.md).** The same thesis for world models: competence does not
  establish an internal model, and "establishing an internal mechanism
  needs evidence that discriminates candidate implementations". This paper
  supplies the methodological precedent, and its name for the
  discriminating evidence: identification of parts and operations by
  experiment.
- **[CLAIM-515](../claims.d/CLAIM-515.md).** Its third question, which mechanisms realize a
  capability, is what this paper says fit alone does not answer.
- **[CASE-189](../cases.d/CASE-189.md) and [CASE-190](../cases.d/CASE-190.md).** The record's constructions are de novo in
  this sense. Their capacities and connectors are posited, and "Which
  terms are internal is stipulated". They show how a maintained
  organization could behave, not that any actual system is one.
- **[CLAIM-522](../claims.d/CLAIM-522.md).** Different mechanisms, internal producer and outside
  controller, with identical dynamics. This paper's remedy, find the parts
  and intervene on them, is the one [CLAIM-522](../claims.d/CLAIM-522.md) gives.

## Note of 2026-12-04: Shmueli's statistical counterpart

Shmueli (2010, [THEORY-2423](THEORY-2423.md)) reaches part of this point from
statistical method. A misspecified regression can predict new
observations better than the true one, so higher predictive accuracy does
not show a model truer. Her reason is bias and variance, not
underdetermination, and it fades with more data.
