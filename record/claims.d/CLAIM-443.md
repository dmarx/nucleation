---
number: 443
status: Active
formerly:
- CLAIM-tmp0qupq
title: 'A learned prior over who governs'
statement: >-
  A learned prior over which processes govern, P(g | z, H) ∝ exp(βQ(g, z) +
  b_H(g, z)), its bias b_H trained by reward-modulated Hebbian updates to
  the relations by which one process recruits another or grants it
  influence, is a candidate mechanism for durable authority and for
  amortized governance; but persistence is not amortization, which is shown
  only when earlier work replaces later computation, communication or
  recruitment, and a prior over authority differs from a prior over actions
  only when what is appropriate changes
version: 5
history:
- version: 2
  date: '2026-10-29'
  note: >-
    Relations corrected by the tenth status review (ADR-057, ADR-058).
    THEORY-913, THEORY-904, THEORY-918, THEORY-908, THEORY-922,
    THEORY-923 and THEORY-909 move from grounds to corroborated_by: all
    seven were filed on 2026-10-24, after the claim, and enter only in
    "What the readings of 2026-10-24 add", as evidence or as narrowings;
    the claim's argument does not stand on any of them. The claim is
    unchanged.
- version: 3
  date: '2026-10-29'
  note: >-
    Relations corrected and promoted by the fourteenth status review
    (ADR-057, ADR-058), at the status review's ruling (the owner
    delegated these rulings). CLAIM-358 moves from rests_on to
    complements: the claim takes from it only the reuse inequality,
    which is cost accounting that holds whatever the costs (checked at
    this review), and the learned prior it describes is what CLAIM-358's
    note of 2026-10-23 calls a learned endorsement, which saves
    negotiation over authority, not the local accommodation, which saves
    escalation, that CLAIM-358 claims. LIT-1492 leaves grounds: it is
    Unavailable and the record holds no reading of it. LIT-1476,
    LIT-1488, LIT-1494 and LIT-1497 leave grounds for version 2's
    reason: filed after the claim, they enter only in "What the readings
    of 2026-10-24 add", and the readings filed from them already
    corroborate it. Its premise CLAIM-277 is Active, no objection is
    filed, and nothing meets its defeated_if. Version 2's sentence read:
    "CLAIM-358's cost argument says when it pays." The inequality now
    says its maintenance and error terms are totals over the N
    encounters. The claim is unchanged.
- version: 4
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: "endorse" in TERM-053's sense now
    reads conferral (TERM-103) or grant (TERM-101). The
    content is unchanged.
- version: 5
  date: '2026-11-28'
  note: >-
    Dated note of 2026-11-28 from the exchange "Hyper Palatable Foods Explained" (ChatGPT, 2026-11-28), U10–A16. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A matched comparison in which a fixed switching cost or a cached action
  policy reproduces every response to intervention that the learned
  authority prior predicts, including the response when the appropriate
  action changes and a recruited process could choose another; or
  regulation that becomes cheaper with practice where intervening on the
  learned recruitment relations, with the action policy held fixed, changes
  nothing.
tags:
- self-governance
- learning-and-conditioning
- motivation
date: '2026-10-23'
line:
- will-organization
- distributed-agency
works:
- governance-of-becoming
- organizational-origins-of-misalignment
rests_on:
- CLAIM-277
complements:
- CLAIM-349
- CLAIM-344
- CLAIM-364
- CLAIM-444
- CLAIM-358
summary: >-
  The owner's, 2026-10-23, on whether practice could reconstruct relations
  of practical authority: "what if we just treat this as a kind of momentum
  term? or like a hebbian prior?" Worked through the same day (workbench
  entry of 2026-10-24, U9–U12). Momentum is read as switching cost, the
  Hebbian prior as a learned bias over allocations of authority, and two
  limits are kept: persistence is not amortization, and a prior over
  authority must be told from a prior over actions.
---
<!-- inactive-ok-file: CLAIM-358 CLAIM-364 CLAIM-1770 LIT-1492 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-924 — new; filed by LEAD-076 on 2026-11-22 and cited in its note of that date -->
<!-- inactive-ok-file: TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->

# CLAIM-443: A learned prior over who governs

## The claim

The owner, 2026-10-23: "what if we just treat this as a kind of momentum
term? or like a hebbian prior?"

The two suggestions are different mechanisms on different timescales.

**Momentum, read as switching cost.** g_t = argmax_g [Q(g, z_t) −
κ·1(g ≠ g_{t−1})]. A governing allocation resists small transient changes
of salience. This is inertia or hysteresis rather than momentum in the
optimization sense.

**A Hebbian prior.** Let g be an allocation of authority among the
processes and z the context. Governance is selected as

    P(g | z, H) ∝ exp(β Q(g, z) + b_H(g, z)),

with Q the current evaluation of the allocation and b_H a learned,
history-dependent bias toward allocations used before. The bias is
trained on the relations by which a process j recruits a process i or
grants it influence:

    ΔE_ji = η x_j y_i (R_t − R̂_t) − λ E_ji,

co-activation gated by an outcome signal, with forgetting. This is a
schematic three-factor rule, not a claim about any neural implementation.
In a familiar context the prior already puts a process in a position to
govern, so the case for it need not be rebuilt. [CLAIM-277](CLAIM-277.md)'s durable
authority from repeated conferral becomes this prior; [CLAIM-358](CLAIM-358.md)'s note
of 2026-10-23 gives the accounting for when it pays.

**Worked example (DBT).** An avoidance process A, a relationship process
B and a pause-and-assess procedure R. At first B has influence only if R is
recruited deliberately and at cost. After practice, A's own activation
recruits R. Neither A nor B changes what it values. What changes is the
conditional probability that one process's activation recruits another
with a regulatory role ([CLAIM-349](CLAIM-349.md)'s note of 2026-10-23).

## Two limits

**Persistence is not amortization.** A strong prior can change which
allocation wins while every process still does all the same costly
evaluation and negotiation. Amortization is shown only when earlier work
replaces later computation, communication or supervisory recruitment. In
[CLAIM-358](CLAIM-358.md)'s terms, reuse pays under a declared cost measure and comparable
outcomes when N(c_d − c_π) > F + C_maintenance + C_error, with
C_maintenance and C_error totalled over the N encounters, and the
inequality has to be measured, not inferred from stable behaviour.

**A prior over authority is not a prior over actions.** "When distressed,
pause" is an action policy. "When distressed, make this other process's
evaluation available before acting" is a relation of influence. They look
the same in familiar situations and come apart when the appropriate action
changes: a recruited process with the information and capacity can choose
a different response, and a cached action cannot.

**Naive Hebbian learning entrenches.** Whatever is recruited often gets
more chances to succeed and is reinforced whether or not it deserved
authority, and a routine that controls which alternatives are considered
reinforces its own use. The prior encodes a history of reinforcement under
a sampling regime, not competence. This is [CLAIM-277](CLAIM-277.md)'s warning and
[CLAIM-364](CLAIM-364.md)'s, and it is where the same exchange found a candidate account of
anxiety ([CLAIM-446](CLAIM-446.md)).

## The test

Train two systems to the same action. In one, reinforce the cue-to-action
mapping; in the other, reinforce recruitment of a process that chooses
among actions. Then change which action is appropriate. Separately,
compare recurrent cost before and after training: responses that become
more persistent with no computation or supervision saved are not evidence
for amortization. Learned local accommodation and a compiled supervisor
should also fail differently when lower-level interactions and
higher-level deliberation are disrupted selectively.


**What the readings of 2026-10-24 add.** Friston et al. ([NOTE-1138](../notes.d/NOTE-1138.md), [THEORY-923](../theory.d/THEORY-923.md)) is a published analogue of the selection rule, π = σ(Ê − F − γG), but over action policies, not over who governs. Its learned prior grows by counting the policies pursued, with no reward gate. That is closer to the entrenchment warned of below than to the rule above. Its devaluation simulation runs this claim's test on the cached arm: once formed, the habit persists. Every policy is still scored on every trial, so the paper shows persistence, not amortization. Gerstner et al. ([NOTE-1130](../notes.d/NOTE-1130.md), [THEORY-909](../theory.d/THEORY-909.md)) narrow "three-factor rule". Only the hour-scale tag of synaptic consolidation is well established. Eligibility traces on the scale of seconds have recent support, mostly from brain slices, and the rule above lacks the decaying trace that learning from delayed outcomes needs. With reward minus expected reward as the third factor, frequency alone is not reinforced, which answers part of the entrenchment point below; what is never recruited is still never credited. Implementation intentions ([NOTE-1124](../notes.d/NOTE-1124.md), [NOTE-1131](../notes.d/NOTE-1131.md); [THEORY-913](../theory.d/THEORY-913.md), [THEORY-904](../theory.d/THEORY-904.md), [THEORY-918](../theory.d/THEORY-918.md), [THEORY-908](../theory.d/THEORY-908.md)) are the nearest studied case. An if–then plan "delegat[es] the control of goal-directed behavior to specified situational cues", which is a prior over actions, not over who governs. It works only while the goal is active, a third arrangement this claim had not named. The effect is reliable but small: d = .65 in the 2006 meta-analysis, uncorrected for publication bias, and about .15 after the 2024 review's robust Bayesian correction. The 2006 tests of efficiency and conserved capability measure later effort saved, not only persistence, though for a cached action. What happens when the planned response proves wrong is the authors' open question ("We do not know yet what happens"), and it is this claim's test. Edwards et al. ([NOTE-1121](../notes.d/NOTE-1121.md), [THEORY-922](../theory.d/THEORY-922.md)) associate DBT homework with falling urges, not with less frequent behaviour, and phone coaching did not significantly predict outcome. They measure neither skill use nor its cost. Linehan's manual and Amestoy et al.'s mediation study were sought and are Unavailable.

## What it does not say

- That this is how DBT works. The DBT example is a functional
  interpretation, and the record holds no reading of Linehan.
- Which learning law is right: Hebbian updates, Bayesian policy priors and
  learned arbitration can produce the same behaviour from different
  dynamics.
- That a learned governance arrangement that is cheap and stable is
  appropriate ([QUESTION-087](../questions.d/QUESTION-087.md)).

## Note of 2026-10-29: promoted

The fourteenth status review promoted the claim, at the status review's
ruling (the owner delegated these rulings), after moving [CLAIM-358](CLAIM-358.md) to
complements and the LITs out of grounds. Its test, a change of the
appropriate action after training a cached and a recruited arm, is still
unrun; Friston et al.'s devaluation run is the cached arm alone.

## Note of 2026-11-05: the constraint-architecture readings

Stern et al.'s creased sheet ([NOTE-1615](../notes.d/NOTE-1615.md)), from the pasted synthesis on constraint architectures, is an analogy in form: crease stiffnesses change by a local update whose sign an external supervisor sets by whether the response was right, and the trained sheet generalizes to inputs it never saw. That resembles the claim's reward-modulated Hebbian bias, in a physical substrate and in simulation only. It leaves the claim's subject untouched: nothing in it is governance among processes, and it says nothing of whether earlier training replaces later computation, which is what amortization needs. No status changes.

## Note of 2026-11-22: a matched habit in the sentry, from [LEAD-076](../leads.d/LEAD-076.md)

In [CASE-346](../cases.d/CASE-346.md) ([LEAD-076](../leads.d/LEAD-076.md)), a learned authority over protection and
evidence, reinforced by the apparent success of protection, is compared
with a cached habit of matched memory. They agree under every intervention
the habit can receive, including the change in what is appropriate: the
switch from danger to safety. They part only under interventions on the
evaluation. This bears on this claim's defeater, "a cached action policy
reproduces every response to intervention that the learned authority
prior predicts". The two readings are set out in [CLAIM-924](CLAIM-924.md). It also
illustrates "Naive Hebbian learning entrenches": under success feedback
the trained authority is self-confirming above a sentry strength of about
1.25–1.5.

No status change.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', A12 and A13

<!-- inactive-ok-file: CLAIM-1303 — Proposed; filed from the exchange of 2026-11-24 -->

A12 §9 and A13 §VI read this claim's prior as a kind of heuristic, a
governance heuristic that settles "Which perspective or procedure should
determine what to do", and propose that intuitive expertise and entrenched
bias are one learned allocation, in and out of the conditions it was
learned under ([CLAIM-1303](CLAIM-1303.md), A's, Proposed, resting on this claim). They
cite this claim correctly, with its limit: "persistence alone does not
demonstrate amortization". Bearing: an extension. The claim is unchanged.

## Note of 2026-11-28: the exchange "Hyper Palatable Foods Explained", U3–A5

<!-- inactive-ok-file: CASE-434 — filed from the exchange "Hyper Palatable Foods Explained" on 2026-11-28, Proposed or Open -->

A5 §8's third candidate (ChatGPT, 2026-11-28), "**Standing authority in reflexive regulation**: Reflexive regulation may be implemented through maintained relations of authority that make repeated negotiation or conscious deliberation unnecessary", is this claim's amortized governance applied to the owner's reflex example (U3; [CASE-434](../cases.d/CASE-434.md)), and is not filed separately. It meets this claim's own test, "earlier work replaces later computation, communication or recruitment", with one difference: the earlier work is evolutionary and developmental, not the reward-modulated learning of the prior b_H. Whether an innate arc is a grant at all is the note of the same date on [TERM-101](../terms.d/TERM-101.md). A9 §12 also cites this claim, correctly, for learned priors over who governs. No change.

## Note of 2026-11-28: the exchange "Hyper Palatable Foods Explained", U10–A16

<!-- inactive-ok-file: CASE-437 CLAIM-1549 — Proposed, Deferred, Unfetched or new; cited in this note from the exchange "Hyper Palatable Foods Explained" -->

A16 §7 (ChatGPT) cites this claim's learned prior over governing relations as the analogue of what constituents learn about speaking up: "Psychological safety might similarly involve learned expectations about the future consequences of communicative acts", so that "Organizational history can be preserved in the dispositions of constituents long after the institutional arrangements responsible for those dispositions have been formally altered." An analogy, not an application of this claim's mechanism: the learned quantity in A16's model ([CASE-437](../cases.d/CASE-437.md)) is a constituent's expected risk and impact, not a prior over which process governs. Run, that model's memory of a punitive history is transient ([CLAIM-1549](CLAIM-1549.md)). The reading is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-04: the synthesis on the governance of becoming, and its two turns on configuration and inductive priors

A reads the learned prior over which processes govern as a higher-order
inductive bias, a route from reflective endorsement to amortized
governance, and keeps this claim's qualification that persistence is not
evidence of amortization ([CLAIM-1770](CLAIM-1770.md)).
