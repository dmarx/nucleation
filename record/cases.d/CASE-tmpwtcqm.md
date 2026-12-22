---
status: Proposed
status_note: >-
  A design only, which no one has reviewed. The record has no validated
  manipulation of the epistemic agent model: the search of 2026-11-22
  found none. So the first stage below validates the manipulation, and the
  main study waits on that stage. The thresholds and sample sizes are the
  assistant's proposals, for the owner's review.
title: "Proposed study: blocking or restoring the agent's model of its own control, with competing thoughts measured and episode onset and end recorded apart from the probe"
version: 1
standing: stipulated
kind: proposed-study
tags:
- agency
- self-governance
date: '2026-12-22'
line:
- will-organization
bears_on:
- QUESTION-367
draws_on:
- THEORY-1300
- THEORY-2265
- THEORY-2266
summary: >-
  The test LEAD-141's note of 2026-11-22 found that the literature does not
  supply: an intervention on the agent's model of its own control over its
  thinking, with a check that the intervention reached that model, the
  competing thoughts measured, and the onset or end of mind-wandering
  episodes recorded apart from the probe that reports them. These are
  Metzinger's H1 and H3 (LIT-1945, p. 14), run as CLAIM-027's defeated_if
  and QUESTION-367 ask. Filed as a proposed study under the run-lead
  skill's step 3 (ADR-195), and not run. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-1300, THEORY-2265, THEORY-1298, ARG-051, ARG-215, ADR-195 — Proposed or Rejected; the readings the design draws on, the analogy it would decide, the verdict that left the test owed, and the decision it applies -->

# CASE-tmpwtcqm: Proposed study: blocking or restoring the agent's model of its own control, with competing thoughts measured and episode onset and end recorded apart from the probe

## Why this study

ARG-051 reads mind-wandering, after Metzinger, as a case of CLAIM-027: a
capacity the agent keeps, the veto over its own train of thought, loses
and regains its efficacy through a change in a condition of efficacy, not
through a change in the competing thoughts. It leaves the case undecided
because the intervention that would decide it has not been run. LEAD-141
read the study Metzinger cites as an early test of H1, Axelrod and
colleagues' frontal tDCS (LIT-3135), together with both of its
replications. ARG-215 records the verdict, Rejected. The stimulation is not
shown to reach the agent model: rated meta-awareness was unchanged
(THEORY-2265). The competing thoughts are not measured. The effect failed a
pre-registered replication (THEORY-2266). And every probe interrupts the
episode it asks about.

LEAD-141's note of 2026-11-22 names what remains: "an intervention on the
agent model, checked, with the competing thoughts measured and episode
onset or end recorded apart from the probe." This entry designs that
intervention. It has not been run, and no one has reviewed it.

## Claim tested

CLAIM-027, at the scale of one mind's thinking. The part of its
defeated_if that the study can meet: "Interventions on the proposed
relations that, holding the competing regimes fixed, fail to change which
regime becomes effective". The relation tested is the agent's
representation of its capacity to stop its own thinking. Whether that
representation is one of the relations CLAIM-027 names is QUESTION-367's
first answer, "condition of efficacy" (THEORY-1300).

## Competing account

The competing account is accompaniment, with episodes driven by content.
QUESTION-367's second answer is that the representation tracks control
without governing it. Metzinger traces the onset of an episode to cued,
unconscious goal states (LIT-1942, p. 13), which is a content route and
CLAIM-122's defeater. On this account, onsets follow the supply of
goal-related cues and not the agent model, and an intervention that
changes the agent model alone changes neither onsets nor ends.

## Design

The study has two stages.

**Stage 1: validate the manipulation.** No published manipulation of the
epistemic agent model was found. Stage 1 asks whether a candidate
manipulation changes a direct check of that model without changing two
other things:
- meta-awareness of where attention is, which is CLAIM-523's legibility
  and not this variable (QUESTION-367, "What it is not");
- the ability to stop one's thinking when told to.

The check is a rating, taken after a block, of how far the person could
have stopped their train of thought at will. It is a different item from
THEORY-2265's probe, "To what extent have you been aware of where your
attention was focused?", which is about attention's location.

The candidate manipulations are left to review. The assistant proposes one
kind for each direction:
- for H1, blocking: a belief manipulation, such as instruction with false
  feedback that the person cannot stop their thoughts during the coming
  block;
- for H3, restoring: an unannounced cue, during an episode, that returns
  the representation of control without asking a question about attention.

Each has a sham of equal salience and demand that is not about control.
Stage 2 runs only if Stage 1 shows a change in the check with
meta-awareness and cued stopping unchanged.

**Stage 2: the test.** The task is a sustained-attention task, as in the
replications. Four measures are held apart:
- **Onset (H1)** is read from a behavioural marker fixed before the run,
  without a probe: the start of a run of response-time variability
  followed by an error. Thought probes are sparse and come only after the
  marker window has closed, to confirm the marker.
- **End (H3)** is read from self-caught reports: the person presses a key
  on noticing that they are off task. This marks a return of control that
  no experimenter cue caused. Probe-caught ends are counted separately and
  do not count as ends.
- **Competing thoughts** are measured, not only reported by amount. Goal-
  related cues (Metzinger's onset route) are presented at a fixed rate in
  every arm. Each confirmation probe records the content of the thought,
  so that its goal-relatedness can be compared across arms.
- **The ability** is measured by a route that does not pass through the
  representation: on an external cue the person stops and reports, and
  the latency is recorded (QUESTION-367's externally cued stopping).

The arms are blocking or sham, and restoring cue or sham cue, crossed
within subjects in counterbalanced blocks.

## Prediction under each

| Measure | Condition of efficacy (CLAIM-027, THEORY-1300) | Accompaniment, content-driven |
|---|---|---|
| Agent-model check | lower under blocking, higher after restoring | same as the left column (Stage 1 requires it) |
| Onset rate under blocking | higher than sham | equal to sham |
| Self-caught ends after restoring cue | sooner than after sham cue | no sooner than after sham cue |
| Cued stopping latency | unchanged | unchanged |
| Goal-relatedness of thought content | unchanged | unchanged; onsets track the goal-cue rate |

The two accounts differ on onsets and on self-caught ends, with the check,
the ability and the content held equal.

## Decision rule

This is the assistant's proposal, for review.
- Bayes factors are computed on the two primary contrasts: onset rate,
  blocking against sham, and time to self-caught end, restoring cue
  against sham cue.
- Sampling is sequential, as in the pre-registered replication
  (THEORY-2266), with a cap fixed in advance.
- Support for the condition-of-efficacy account requires three things:
  BF10 above 6 on at least one primary contrast in the predicted
  direction; the manipulation check passed; and equivalence, BF01 above 3,
  on cued stopping latency and on goal-relatedness of content.
- Support for accompaniment requires two things: BF01 above 6 on both
  primary contrasts, and the manipulation check passed.
- Anything else is inconclusive. That includes a primary effect together
  with a change in cued stopping or in content, because then the
  intervention changed the capacity or the competing thoughts and not the
  representation alone.

## Positive control

The goal-cue rate is raised in one block with no manipulation of the agent
model. On Metzinger's onset account this should raise onsets, and it shows
that the behavioural marker detects a change in onset. An experimenter
probe should end an episode, which shows that the end measure tells
probe-caught ends from self-caught ones. If either control fails, the run
is inconclusive for CLAIM-027 (ADR-195, rule 4).

## Negative control

The sham manipulation and the sham cue match the real ones in salience
and demand and say nothing about control. They should move neither the
agent-model check nor onsets or ends. If they move onsets or ends, the
effect comes from demand or interruption and not from the representation.

## Fixed in advance

These are fixed before any data are collected: the task, the marker
definition and its window, the probe schedule, the goal-cue rate, the
check item, the arms and their order, the exclusion rules, the sequential
plan and its cap, and the contrasts above. Brain stimulation is not used.
The montage the record read failed replication (THEORY-2266), and it was
never shown to reach the agent model (THEORY-2265).

## Exploratory

These are exploratory: whether the return of control is reported as
self-caused when the restoring cue caused it (THEORY-1298), and any
relation between the agent-model check and meta-awareness within arms.
Neither can meet or miss CLAIM-027's defeat condition.

## What is not decided here

- Whether any manipulation can reach the epistemic agent model selectively.
  If Stage 1 finds none, the test cannot be run, and that is a finding
  about QUESTION-367's "what intervention would tell the two apart".
- The marker, the thresholds and the cap. These are proposals.
- Who runs it. LEAD-141 is delegated to a person: the study needs
  participants, which an agent cannot recruit.
