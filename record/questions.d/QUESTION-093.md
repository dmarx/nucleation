---
number: 93
status: Open
formerly:
- QUESTION-tmpuz3py
title: 'Which of predictive autonomy, interventional autonomy, organizational closure and self-individuation must a coalition of processes have before it is a higher-level agent and not a convenient aggregate, and, beyond an effective-information advantage without closure or self-individuation, which of them can it have without the others?'
short_label: "Agent or mere aggregate?"
version: 4
history:
- version: 2
  date: '2026-10-21'
  note: >-
    Split under ADR-049. Whether a macro description can have
    interventional autonomy, an effective-information advantage, without
    organizational closure or self-individuation is QUESTION-250,
    Answered by THEORY-222. This question is reworded to what is left:
    which criteria are necessary, and which other pairs come apart.
    Version 1's title was 'Which of predictive autonomy, interventional
    autonomy, organizational closure and self-individuation must a
    coalition of processes have before it is a higher-level agent and not
    a convenient aggregate, and can it have the first without the
    others?'
- version: 4
  date: '2026-11-22'
  note: note
tags:
- individuation
- agency
date: '2026-10-13'
line: distributed-agency
refines:
- QUESTION-009
summary: >-
  A11's Q3 with A10 §4.1's three criteria, sharpening [QUESTION-009](QUESTION-009.md)
  (Deferred) into separable conditions. The record's reification rule
  ([CLAIM-154](../claims.d/CLAIM-154.md)) prices the first. [CLAIM-170](../claims.d/CLAIM-170.md) makes agents a factorization
  relative to a level. An effective-information advantage without closure
  or self-individuation is QUESTION-250, Answered. Which criteria are
  necessary, and whether the others come apart, is open, and r/place
  ([CASE-079](../cases.d/CASE-079.md)) offers coalitions on which to test it.
---
<!-- pattern-ok-file: retired-citations THEORY-2273, THEORY-2275 — Proposed; LEAD-176's readings of 2026-11-22, cited in its dated note -->
<!-- pattern-ok-file: retired-citations CLAIM-174 — Proposed; cited in the note of 2026-10-21, nothing here rests on them -->

<!-- pattern-ok-file: retired-citations CLAIM-170, QUESTION-009, THEORY-071 — Proposed or Deferred; open claims, unread works and readings cited as open, nothing here rests on their being settled -->

# QUESTION-093: Which of predictive autonomy, interventional autonomy, organizational closure and self-individuation must a coalition of processes have before it is a higher-level agent and not a convenient aggregate, and, beyond an effective-information advantage without closure or self-individuation, which of them can it have without the others?

## Why it is a question

A11 §6: "**Q3. Under what conditions does a recursively organized
population become a higher-level agent?** Which combinations of predictive
autonomy, intervention autonomy, organizational closure, and
self-individuation distinguish an effective macro-agent from a merely
convenient aggregate?" A10 §4.1 defined three: "**Predictive autonomy:** Does
the higher-level model predict future behavior efficiently and robustly?
**Intervention autonomy:** Do higher-level variables support stable
predictions about the effects of interventions? **Constitutive autonomy:**
Does the higher-level organization maintain the constraints that enable its
own functioning? A system might satisfy the first while failing the other
two."

It refines [QUESTION-009](QUESTION-009.md), "When does a pattern of coordination constitute an
additional agent?", which is Deferred, by breaking the answer into criteria
that can be checked separately. What the record holds on each:

- **Predictive autonomy.** The reification rule, [CLAIM-154](../claims.d/CLAIM-154.md), prices it as
  effect-to-noise against Occam cost. Hoel et al. 2013 ([LIT-1038](../literature.d/LIT-1038.md)) is
  the causal-emergence version. It is read, and [THEORY-222](../theory.d/THEORY-222.md) places it
  under interventional autonomy (note of 2026-10-16).
- **Being an agent relative to a level and a target.** [CLAIM-170](../claims.d/CLAIM-170.md) and
  [QUESTION-032](QUESTION-032.md).
- **Closure and self-individuation.** [THEORY-071](../theory.d/THEORY-071.md)'s individuality condition,
  and [CLAIM-194](../claims.d/CLAIM-194.md)'s objection that coupling criteria cannot tell a made
  boundary from an imposed one.

A8 §5 proposed the test on r/place: whether a model with latent coalitions
predicts held-out behaviour, "especially after leadership changes, territorial
attacks, or alliance shifts", better than a flat model with complexity
controlled. An answer says which criteria are necessary and whether any is
sufficient, with a case where they come apart.

## Note of 2026-10-16: Hoel et al. 2013 is read

The list above calls [LIT-1038](../literature.d/LIT-1038.md) unread. It was read on 2026-10-13
([NOTE-726](../notes.d/NOTE-726.md)) and has a reading, [THEORY-222](../theory.d/THEORY-222.md). Its status note places it
here as an interventional criterion met with no closure and no
self-individuation. [QUESTION-115](QUESTION-115.md) asks the parallel question for
individuation rather than agency.

**Split, 2026-10-21 ([ADR-049](../decisions.d/ADR-049.md)).** [THEORY-222](../theory.d/THEORY-222.md) answers half the question,
as its Connections says, and that half is [QUESTION-250](QUESTION-250.md), Answered. A
coarse-grained macro of a known mechanism can have more effective
information than its micro, under uniform interventions at each level, in
systems that maintain nothing and with a grouping an analyst chose. This
question keeps what that leaves: which criteria a higher-level agent
needs, whether any is sufficient, and whether predictive autonomy from
data, closure or self-individuation can be had without the others.

## Note of 2026-10-21: the leave-one-out, and the ladder again

**The leave-one-out.** The owner's leave-one-out design of 2026-10-20
(U3, filed as [QUESTION-252](QUESTION-252.md)) asks this question's "which come apart" systematically, of five
conditions on an effective description; the half that version 1's title
put as "can it have the first without the others?" is now [QUESTION-250](QUESTION-250.md). The exchange did not cite this question.

**The ladder again.** A8 §11 and A9 §1 and §10 of the exchange of
2026-10-20 restated this question as "Distinguishable pattern ⇏
Autonomous dynamics ⇏ Organized individual ⇏ Agent", with four tests
(predictive, dynamical, interventional, organizational). They added a
fifth step: "A system is an agent, therefore its perspective is
normatively authoritative", which is [CLAIM-075](../claims.d/CLAIM-075.md) and [CLAIM-348](../claims.d/CLAIM-348.md). Neither
reply cites this question, [CLAIM-174](../claims.d/CLAIM-174.md) or [THEORY-071](../theory.d/THEORY-071.md), which hold the same
structure. What is new is that the first step's failure is now
demonstrated twice: noise is closed, and closure does not compose
([THEORY-820](../theory.d/THEORY-820.md), [CLAIM-409](../claims.d/CLAIM-409.md)).

## Note of 2026-11-01: top-down influence without top-down causes

<!-- pattern-ok-file: retired-citations THEORY-1291 — Proposed; the readings and claim filed from the mechanism literature, cited as open -->

Craver and Bechtel ([LIT-1928](../literature.d/LIT-1928.md), [THEORY-1291](../theory.d/THEORY-1291.md)) read the influence of
a whole on its members as a mechanistically mediated effect. Members are
"enlisted in the ride" by intralevel causation, and the whole's condition
is constituted by theirs. On that reading none of this question's four
criteria needs top-down causation in a stronger sense. A coalition can
have interventional autonomy without causing anything "downward". Their
framework does not help choose among the criteria. Its experiments find
a mechanism's components only relative to a boundary drawn beforehand
([CLAIM-530](../claims.d/CLAIM-530.md)), so they cannot supply self-individuation.

No status, title or warrant changes.

## Note of 2026-11-22: entrenchment and reproducers, read

Read for [LEAD-176](../leads.d/LEAD-176.md). Wimsatt and Schank 2004 ([LIT-3138](../literature.d/LIT-3138.md),
[THEORY-2273](../theory.d/THEORY-2273.md)) define generative entrenchment as downstream reach in a
causal graph that may contain cycles, so entrenchment can hold without
organizational closure, which supports [CLAIM-531](../claims.d/CLAIM-531.md)'s answer to the closure
part of this question. Wilkins and Bourrat's SEP entry ([LIT-3140](../literature.d/LIT-3140.md),
[THEORY-2275](../theory.d/THEORY-2275.md)) reports Griesemer's reproducer as fixing no level in
advance, a unit picked out by development and material overlap rather
than by individuality, which bears on whether a coalition can be
identified as a candidate before it is an individual. Both are written
as `bears_on`. No status change.

## Note of 2026-12-08: Lewis-Martin (2023), read

Evidence on one side of the question. [LIT-3789](../literature.d/LIT-3789.md) ([NOTE-2453](../notes.d/NOTE-2453.md); [THEORY-2567](../theory.d/THEORY-2567.md)) argues, from the enactive side, that a group is a candidate agent only if it is self-individuating. Its test is operational closure: "its constitutive processes must collectively actively produce and sustain those self-same processes" (p. 44). The test also takes in precariousness, which the chapter treats as secondary (p. 46). It applies the test to cases. Tuomela's painting dyad fails, and a firm with interdependent roles, a chain of rescuers and a university pass (pp. 56–61). It does not consider predictive or interventional autonomy, so it does not say which of the four a coalition can have without the others. Its closure is mutual production among processes, after Di Paolo and Thompson, not [TERM-070](../terms.d/TERM-070.md)'s closure of constraints. Relation: [THEORY-2567](../theory.d/THEORY-2567.md) `bears_on`. No status change.

## Note of 2026-12-08: Hurley (2003), read

Background. [LIT-3763](../literature.d/LIT-3763.md) ([NOTE-2484](../notes.d/NOTE-2484.md)) treats units of agency as forming at
several levels, "persons-at-times" within a person and "collective agents
as composed of persons" (p. 164), and offers slime mold, whose cells
"coalesce into a single larger organism" by "simple local rules"
(p. 165), as a unit formed without central coordination. It gives no
criterion for when a coalition is a higher-level agent. No relation; no
status change.
