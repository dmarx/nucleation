---
number: 362
status: Open
formerly:
- QUESTION-tmp6e1nh
title: 'Which predictive and causal query capabilities are implied by competence across specified goal families, which are available to the agent under its actual resource constraints, and which require distinct internal modeling mechanisms; and under what conditions can those mechanisms and capabilities be maintained, revised or reconstructed endogenously?'
short_label: "World model from skill?"
version: 1
tags:
- agency
- cognition
- philosophy-of-science
date: '2026-10-31'
line: distributed-agency
summary: >-
  The owner's question at the second review of the filing of the exchange
  "Analyze nucleation concepts" (2026-10-31). The record's world-model
  thesis ([CLAIM-519](../claims.d/CLAIM-519.md)) and its counter from Richens et al.
  ([CLAIM-513](../claims.d/CLAIM-513.md)) disagree less than they seem, because "world model"
  names several things. This question separates them so that the record
  can investigate each without presupposing that one is fundamental.
---

<!-- pattern-ok-file: retired-citations CASE-384 — Proposed; cited as the study A names, nothing here rests on its result -->
<!-- pattern-ok-file: retired-citations CLAIM-1776, CLAIM-1710 — Proposed or new; entries filed on 2026-12-03 and 2026-12-04 -->
<!-- pattern-ok-file: retired-citations ARG-284, THEORY-2469 — Proposed, Rejected or new; the entries of the filing of 2026-12-03 cited in its dated note -->
<!-- pattern-ok-file: retired-citations CLAIM-991, CLAIM-990 — new or Proposed; the LEAD-160 study and claims cited in the note of 2026-11-22 -->
<!-- pattern-ok-file: retired-citations CLAIM-519, TERM-086 — Proposed; the thesis and the term this question sorts, cited as open -->

# QUESTION-362: Which predictive and causal query capabilities are implied by competence across specified goal families, which are available to the agent under its actual resource constraints, and which require distinct internal modeling mechanisms; and under what conditions can those mechanisms and capabilities be maintained, revised or reconstructed endogenously?

## Why it is a question

"Does competent agency entail a world model?" changes meaning with what
"world model" and "having" mean. [NOTE-136](../notes.d/NOTE-136.md), on Safron et al., already
separates three senses: information about the world, representation of
causal structure, and causal prediction serving agency. The Richens et al.
result adds a sense that fits none of the three. The owner's review
distinguished five:

| notion | what is attributed | what would establish it |
|---|---|---|
| explanatory world model | a model an observer uses to explain the behaviour | its predictive usefulness to the observer |
| behaviourally encoded world model | dynamics recoverable from the agent's full policy | an identification theorem over a stated family of behavioural queries ([CLAIM-513](../claims.d/CLAIM-513.md)) |
| world-modeling competence | the organization's ability to answer predictive or causal questions with its actual resources | accurate answers to held-out queries within budget and deadline |
| realized world-model mechanism | an internal arrangement implementing predictive dynamics | architectural and causal evidence, ideally interventions that discriminate implementations ([CLAIM-519](../claims.d/CLAIM-519.md)) |
| self-maintaining world-modeling organization | machinery that maintains and revises predictive competence and its own diagnostics | recovery and revision after changes to the world and to the machinery |

Four things are kept apart:

  behavioural recoverability ≠ internally accessible predictive capability
  ≠ mechanistically realized representation ≠ self-maintained and
  revisable modeling capacity.

**Recoverable is not available.** Richens et al.'s result is a map from
the whole goal-conditioned policy to the transition function, run by an
external algorithm over counterfactual goal queries. It does not show
three things:
- that the agent can produce the model on demand;
- that the agent simulates with it;
- that the agent can update it when wrong.

What an investigator can recover from an agent is not what the agent can
recover from itself. That is the record's legibility distinction
([TERM-064](../terms.d/TERM-064.md)), turned on agency.

**Four counterexamples** show the notions come apart. They are not levels
of one scale:
- **A reactive controller.** It avoids obstacles from immediate feedback
  and cannot say where obstacles would have been on other paths, so it has
  control without the query competence. Brooks's robots are the standing
  case ([THEORY-689](../theory.d/THEORY-689.md)).
- **A full goal-conditioned lookup policy.** It encodes the dynamics in
  Richens et al.'s sense, but has no affordable procedure to extract them
  for arbitrary queries.
- **An unused simulator.** It is an explicit model that the operative
  controller never consults: a mechanism without a contribution to
  present agency.
- **A distributed predictive controller.** It answers many
  action-conditioned queries through specialized processes, with no
  central latent-state simulator: competence without a unitary model.

**As an organizational achievement** ([TERM-086](../terms.d/TERM-086.md)), world-modeling has three
forms:
- **episodic:** predicting an outcome correctly once;
- **dispositional:** reliably answering a declared family of queries;
- **reproductive:** maintaining and rebuilding the machinery that makes
  those answers possible.

Revising the modeling repertoire is a fourth thing, distinct from
reproduction. An organization can reproduce a mistaken model indefinitely.
Another can revise its model accurately using computation supplied from
outside. So model maintenance and model corrigibility can come apart. A
system can also be corrigible about its task policy without a rich world
model, swapping one local control rule for another. This is the
partially ordered space of achievements in [CLAIM-474](../claims.d/CLAIM-474.md).

Four achievements are distinct:
- having a predictive repertoire;
- recognizing that it is inadequate;
- reconstructing its realization;
- revising the questions it can answer.

The last ties world-modeling to the record's frontier of inquiry
([QUESTION-285](QUESTION-285.md)).

## What would count as an answer

For stated goal and query families:
- which query capabilities competence implies, as theorems or
  counterexamples;
- which of those an agent of stated resources can exercise;
- which require a distinct internal mechanism, shown by interventions that
  discriminate implementations matched in behaviour;
- for each, whether the organization can maintain, revise or rebuild it
  after damage.

The proposed study [CASE-187](../cases.d/CASE-187.md) is one route.

## Note of 2026-11-22: a toy run of the proposed study

[CASE-384](../cases.d/CASE-384.md) ran [CASE-187](../cases.d/CASE-187.md) at toy scale. It bears on four rows of the
table.

- **Recoverable is not available.** With goal competence matched exactly,
  next states, distances, occupancies and post-intervention answers could
  be read out of all three agents equally well. Within its own
  per-decision computation, each answered a different family
  ([CLAIM-991](../claims.d/CLAIM-991.md)).
- **Realized mechanism.** A targeted intervention separated two agents
  with identical behaviour. It did so relative to its declared scope: a
  content-level edit made the distributed predictor respond as the planner
  does, with no table ([CLAIM-990](../claims.d/CLAIM-990.md)).
- **Maintenance and revision.** The explicit table recovered fastest from
  change and damage. Its prediction error flagged exactly the damaged
  units. The TD errors of the other two flagged most undamaged units as
  well.
- **Fragility.** The same table was more fragile to the same damage at
  first.

It does not answer the question. It is one tabular, deterministic
instance of each row.

## Note of 2026-12-03: Richens and Everitt 2024, read, and a developmental counterpart

The earlier, causal instance of the Richens line ([LIT-3467](../literature.d/LIT-3467.md),
[NOTE-2448](../notes.d/NOTE-2448.md)) adds causal structure to the "behaviourally encoded" row:
robustness to every mixture of local interventions fixes the graph and
joint over the utility's ancestors from the policy ([THEORY-2469](../theory.d/THEORY-2469.md)). As
with the 2025 paper, the reconstructor is outside, so recoverable is still
not available. A synthesis pasted the same day proposes the developmental
counterpart of this question, filed as [QUESTION-575](QUESTION-575.md); the support it
claims from these results is rejected as an analogy in [ARG-284](../arguments.d/ARG-284.md).

## Note of 2026-12-04: four readings of "has a causal model"

The exchange's second turn (§9) separates four readings of a learner's
having a causal model of its development. In predictive sufficiency, its
predictions of acquisitions are accurate. In the recoverable reading, a
causal model can be read off those predictions. In the internal reading,
the model is realized inside the learner. In endogenous cultivation, the
learner chooses its acquisitions by that model. The first two are
[CLAIM-1776](../claims.d/CLAIM-1776.md)'s. The step from them to the third is [QUESTION-577](QUESTION-577.md),
and the fourth is [CLAIM-1710](../claims.d/CLAIM-1710.md)'s hypothesis.

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A8 §8

A8 §8 of the exchange "Paper Neighborhood Overview" (ChatGPT, 2026-12-09)
takes this question up. On "The bounded-memory language-generation
papers" (not named or cited further): "They provide additional examples of
capabilities that can be realized without complete identification of
their targets", so the inference from competent performance to
comprehensive internal identification "does not hold generally". A
proposes characterizing internal models "by their **query-relative
operational capabilities**, rather than by whether they contain a
particular kind of representation", says [CASE-384](../cases.d/CASE-384.md) "has already begun to
operationalize this distinction", and lists six competences (constructive,
discriminative, predictive, causal, inquiry, developmental) that "need
not share the same sufficient representation or scale similarly with
resources".

What it adds. The question's first two parts already separate what
competence implies from what is available under resources; A adds
generation without identification as a further instance of the gap, from
a literature the record does not hold. A's table is headed "Associated
resource requirement" but its right column names competences, not
resources, so it states no scaling. Its works should be named and read
before they ground anything. The question stays Open; no change
proposed. The note is the assistant's (Claude, in this session),
reporting A's (ChatGPT's) text.
