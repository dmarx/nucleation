---
number: 414
status: Active
formerly:
- CLAIM-tmpn2xr4
title: 'Matched trajectories can hide efficacy'
statement: >-
  Matched ordinary trajectories can conceal differences in an
  interpretation's efficacy, in the allocation of that efficacy, and in the
  maintenance of its enabling constraints: in two finite constructions,
  systems that agree under ordinary operation differ in each, and a
  specified intervention exposes the difference that passive observation of
  the matched trajectories does not
version: 6
history:
- version: 2
  date: '2026-10-22'
  note: >-
    Narrowed after the owner relayed a review of 2026-10-22. The
    constructions show that matched ordinary trajectories can conceal
    differences in efficacy, allocation and maintenance, and that the
    specified interventions expose them. They are not a general independence
    theorem for the four properties. Nor is intervention the only way to tell
    the systems apart: knowing their mechanisms would. What fails is the
    matched passive observation. Status and warrant are unchanged.
- version: 3
  date: '2026-10-22'
  note: >-
    Note of 2026-10-22 added, from the readings of that day: an empirical
    parallel in a language model, and two criteria the claim bears on. The
    claim is unchanged.
- version: 4
  date: '2026-10-26'
  note: >-
    A dated note added: the maintenance separation carried to a
    32-member population under a different production law (CASE-161), and mechanisms identified from probes within a known
    catalog (CASE-163). The claim is unchanged.
- version: 5
  date: '2026-11-23'
  note: >-
    Joins the work governance-of-possibility (ADR-144) at its
    membership pass of 2026-11-23, under ADR-104's rule: the revised
    manuscript in scratch/manuscripts/governance-of-possibility/ states
    its proposition or uses it as a step, in §1.1, §9.3, §10.2, §11.5. No
    other change.
- version: 6
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, version 5, which
    applies a summary's proposals to held entries as to Proposed ones):
    carries distributed-agency as well; and bears on QUESTION-254, as
    proposed in the black-sheep sections of the line summaries,
    rechecked and checked against ADR-085. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in either construction of CASE-126: a pair of its systems
  that differ under ordinary operation, or that respond alike to the
  stated intervention. The claim says only that matched passive
  observation can fail to identify these differences in the systems
  constructed. It is not a general independence theorem, is not defeated
  by a model class in which some of the properties coincide, and it does not say any of them bears on experience.
tags:
- mathematics
- individuation
- consciousness
date: '2026-10-22'
line:
- evidence-for-experience
- formal-apparatus
- distributed-agency
grounds:
- CASE-126
complements:
- CLAIM-407
- CLAIM-194
- CLAIM-456
- CLAIM-515
- CLAIM-521
- CLAIM-522
- CLAIM-528
- CLAIM-530
uses:
- TERM-070
- TERM-073
bears_on:
- QUESTION-254
summary: >-
  A10 of the exchange on experience and interpretation, re-run here.
  Three one-bit systems behave alike when the interpretation is 0. Under
  an intervention that sets it to 1, the first never acts on it, the
  second acts at once, and the third acts one step late, because its own
  interpretation opens the gate. Two two-constraint systems have the same
  trajectory, (1,1) throughout. A single perturbation runs one into (0,0)
  and leaves the other restored to (1,1): one maintains its constraints
  by [CLAIM-395](CLAIM-395.md)'s minimal slow–fast closure, the other is reset from
  outside. These are [CLAIM-407](CLAIM-407.md)'s lesson about governance and [CLAIM-194](CLAIM-194.md)'s
  about boundaries, applied to interpretation.
works:
- governance-of-possibility
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: SYNTHESIS-023 — Proposed; cited in the note of 2026-11-13 with its standing -->
<!-- inactive-ok-file: CASE-210 — Proposed or new; A's proposals of 2026-11-04 on emergency readiness, cited as open -->

# CLAIM-414: Matched trajectories can hide efficacy

## The claim

A10 proposed "four progressively stronger properties": representation,
efficacy, endogenous allocation and constitutive maintenance. "These are
not four degrees of consciousness. They are different organizational
facts, each requiring different evidence." It built two constructions to
show that they come apart. "Interpretation" here is [TERM-073](../terms.d/TERM-073.md)'s, and
maintenance is closure of constraints in [TERM-070](../terms.d/TERM-070.md)'s sense. Both
constructions are [CASE-126](../cases.d/CASE-126.md), re-run here by script.
Its tables are reproduced exactly.

1. **Efficacy and allocation.** Systems R (Y = 0), X (Y = J) and E
   (Y = A·J, A' = J, A₀ = 0) give Y = 0, 0 when J = 0. Under do(J₀ = J₁ = 1)
   they give 0, 0; 1, 1; and 0, 1. "Ordinary behavioral equivalence does not
   determine whether an interpretation is causally effective, nor whether
   its efficacy is allocated endogenously."
2. **Maintenance.** In the closed system each constraint takes part in
   producing the other, C₁ on even steps from C₂ and C₂ every step from C₁.
   The second system is reset to (1, 1) from outside. Both stay at (1, 1).
   After C₂ is set to 0 at t = 0, the first goes (0, 1), then (0, 0) for
   good, and the second returns to (1, 1). "The causal organization of
   maintenance can differ even when the maintained states and ordinary
   behavior are identical."

The second system pair is the smallest closure [CLAIM-395](CLAIM-395.md) allows: two
constraints, one slow dependence (C₁ is conserved for two steps and made
from C₂, which acts for one) and one fast. A10 did not cite [CLAIM-395](CLAIM-395.md), but
its construction meets that claim's conditions (A) and (B).

## Where it sits in the record

- [CLAIM-407](CLAIM-407.md) shows that a description exactly closed under ordinary dynamics
  can lose a system's response to an intervention on its mechanism, as in
  the hidden governance bit ([CASE-125](../cases.d/CASE-125.md)). Part 1 is the same lesson for an
  interpretation's authority, and part 2 for its maintenance.
- [CLAIM-194](CLAIM-194.md) holds that a gap or coupling criterion cannot tell a boundary
  a system produces from one imposed on it. Part 2 shows that a
  perturbation can tell produced maintenance from imposed maintenance where
  the ordinary trajectory cannot. It complements [CLAIM-194](CLAIM-194.md) and does not
  answer it in general. [CLAIM-194](CLAIM-194.md) is about boundaries read from
  observational statistics, and part 2 needs the intervention.
- [TERM-067](../terms.d/TERM-067.md)'s governance-response profile is the tool for describing part
  1. A9 kept [TERM-067](../terms.d/TERM-067.md)'s own warning, that a response profile "would not
  automatically be a judgment about self-governance".

## What it does not say

- Not that the four properties are logically independent pairwise or in
  general. Two constructions exhibit specific separations: efficacy and
  allocation in construction 1, maintenance in construction 2. They are
  existence results for those cases, not an independence theorem.
- Not that only an intervention can tell the systems apart. Knowing their
  mechanisms tells them apart at once. The point is that the matched
  passive observations do not, and that a specified intervention does.

- Not that any of the four facts is a mark of experience, or of a
  perspective. A10: "It does not establish agency, perspectival unity, or
  consciousness." A11 then denied that maintenance (part 2) is necessary
  for a perspective at all ([TERM-072](../terms.d/TERM-072.md)).
- Not that Boolean update rules are constraints in Montévil and Mossio's
  sense. A10: "Boolean transition equations by themselves do not
  demonstrate that a biological or organizational system possesses genuine
  constraint-producing mechanisms." The production relation is stipulated.
- Not that the four are ordered by implication. A10: "These arrows indicate
  increasingly demanding explanatory claims, not logical implications."
  Maintenance without rich representation is possible.

## Note of 2026-10-22: an empirical parallel, and two criteria

- **A parallel in a trained model.** In Gurnee et al. ([NOTE-1069](../notes.d/NOTE-1069.md)) the
  language of a passage is represented in all four tasks but is effective
  in only two, and only an activation swap tells them apart. That is the
  claim's first separation, efficacy against representation, found in a
  real system and not constructed. It is an intervention result, not
  passive observation.
- **Criteria that behaviour cannot settle.** Whyte et al.'s criterion of
  consciousness ([THEORY-883](../theory.d/THEORY-883.md)) is a capacity to affect choice, and
  Laukkonen et al.'s "epistemic depth" ([THEORY-882](../theory.d/THEORY-882.md)) is precision
  allocated from within. By this claim, matched behaviour can hide both,
  so behavioural tests for them, as Laukkonen et al. propose for AI, need
  an intervention.
- Bo et al. ([NOTE-1061](../notes.d/NOTE-1061.md)) show where an appraisal is represented and
  where it changes affect, but by correlational imaging. It is a loose
  parallel, not an instance.

## Note of 2026-10-26: the maintenance separation in a population

<!-- inactive-ok-file: CASE-163 — Proposed; the lab's runs filed 2026-10-26, cited as illustrations, nothing here rests on them -->

[CASE-161](../cases.d/CASE-161.md) carries the claim's second construction to a stochastic
population of 32 members (dmarx/PerspectiveLab@7e2edc2): external reset,
reciprocal production by two producer teams, and feedback only, with
ordinary trajectories required by test to be identical. Loss of one rule,
loss of both and producer outages separate them, and after the same audit
pulse the next audit integrity is 1.00, 0.18 and 0.00. The production law
differs from [CASE-126](../cases.d/CASE-126.md)'s. There one perturbation runs the closed pair into
(0, 0). Here reciprocal production repairs a single loss in 48 of 48 runs
and fails only on double loss or a long producer outage. The claim's
point holds under both laws.

[CASE-163](../cases.d/CASE-163.md) bears on the claim's second limit, that knowing the
mechanisms tells the systems apart. Within a catalog of four known
mechanisms, an audit pulse with a short producer interruption identifies
which one applies in every reference run and predicts interventions
never probed (dmarx/PerspectiveLab@9f82bfd). Decay and threshold are
recovered only approximately. Both are stipulated constructions, not an
independence theorem. The claim is unchanged.

## Note of 2026-11-01: the separating intervention in the mechanism literature

<!-- inactive-ok-file: THEORY-1292 — Proposed; the claim and reading filed from the mechanism literature, and a lab run, cited as open -->
<!-- inactive-ok-file: CASE-203 — Proposed or new; entries of 2026-11-04 from the emergency-readiness readings, cited as open -->

- **The intervention is the mechanists' "lesion".** The claim's second
  construction separates the pair by a perturbation of the maintained
  constraints. The record's later cases ([CASE-161](../cases.d/CASE-161.md), [CASE-163](../cases.d/CASE-163.md)) separate
  theirs by knocking out production pathways. In Craver and Bechtel's
  terms ([LIT-1928](../literature.d/LIT-1928.md), pp. 553–554) these are interlevel experiments, and
  in Bechtel and Abrahamsen's ([LIT-1936](../literature.d/LIT-1936.md), p. 326) they are C3: clamp a
  part and see whether the phenomenon survives ([THEORY-1289](../theory.d/THEORY-1289.md)). Both
  readings agree with the claim's second limit, that knowing the
  mechanisms tells the systems apart. Both also say such experiments show
  componency only relative to a boundary drawn beforehand
  ([THEORY-1287](../theory.d/THEORY-1287.md), [CLAIM-530](CLAIM-530.md)).
- **A biological parallel to construction 2.** Bechtel and Abrahamsen
  report the open question whether peripheral clocks keep their own
  rhythm or are damped oscillators reset by the SCN, and a model in which
  the two respond differently to a phase shift (p. 328; [THEORY-1292](../theory.d/THEORY-1292.md)).
  Same structure, not shown same mechanism: there the perturbation
  separates them because the two arrangements obey different equations.

No status, title or warrant changes.

## Note of 2026-11-04: Tatel, "A Meta-Analytic Investigation of Procedural Skill Retention and Decay", read

Tatel's dissertation ([LIT-2079](../literature.d/LIT-2079.md)) supports the claim weakly, as an empirical instance. Skill decay shows only under a retention test, the specified intervention, and not in ordinary operation. The dissertation also warns that later retention trials measure relearning, so even the test can hide the difference. The claim's constructions concern interpretation and enabling constraints, which are not studied here. No status changes.

## Note of 2026-11-04: Oskar et al., "Procedural Skills Decay in Emergency Medicine", read

Oskar and colleagues' review ([LIT-2019](../literature.d/LIT-2019.md)) supports the claim by analogy. Physicians in the same ordinary practice may differ in maintained procedural skill, and the difference appears only under deliberate retention testing, which the literature rarely does: "Very few studies attempted to track performance until observable decay emerged". It does not test the claim's mechanism. No status changes.

## Note of 2026-11-04: U.S. Fire Administration, "Dispatched and Canceled en Route", read

A call cancelled en route ([LIT-2084](../literature.d/LIT-2084.md)) is an ordinary trajectory in which the dispatched rescue capability was never exercised, so such records cannot show whether that capability was maintained. That qualifies the claim with an operational case. The page itself claims nothing about capability. No status changes.

## Note of 2026-11-04: a capability concealed by matched routine output

A's [CASE-210](../cases.d/CASE-210.md) (fictional) has two departments with the same incident history and zero extrications, of which only one can meet an imposed time-critical extrication. It is this claim's pattern carried from interpretation to a maintained capability, and it illustrates the claim without bearing its weight. The claim is unchanged.

## Note of 2026-11-04: an intervention the reporting system cannot see

Under the NFIRS guidance ([CASE-203](../cases.d/CASE-203.md)), a call the department could not answer for lack of resources is not an incident at all. That is the failure that would expose a difference in readiness. The ordinary records of two departments can therefore match even where a demand that only one of them could meet would separate them. The guidance recommends a separate record of such calls but does not require one. No status changes.

## Note of 2026-11-05: the constraint-architecture readings

Hopkins's Freedom and Constraint Topologies, from the pasted synthesis on constraint architectures, supply a mechanical analogue. In the doctoral thesis ([NOTE-1596](../notes.d/NOTE-1596.md), §§2.2.4 and 4.2, skimmed) and the 2013 paper ([NOTE-1580](../notes.d/NOTE-1580.md), §3.2), flexures with the same freedom space differ in stiffness, dynamics and where actuation must act, and the matched nominal motion hides those differences until the stage is loaded or driven. That is the claim's pattern, a difference concealed in ordinary operation and exposed by a specified intervention, carried to mechanism design. It is an analogy only: the works concern kinematic equivalence, not interpretation or enabling constraints. No status changes.

## Note of 2026-11-07: two services matched in behaviour, one unable to rebuild itself, from "Individuation, Possibility, and Disposition"

A, at A32 §5 of the exchange "Individuation, Possibility, and Disposition" (2026-11-06 to 07), gives a software instance of this claim: two deployed services with "healthy running instances, matching databases, the same API responses, and equivalent measured reliability", one with working source, reproducible builds, deployment pipelines, migrations and backups, the other with "no viable path to deploying a repaired version". "The second product has lost some of its **reproductive capacity** without yet losing its current behavior." A32 §11 proposes the test: "A particularly telling result would be two services with nearly identical present behavior and recovery times, but different probabilities of successfully deploying a necessary repair six months later." The separating intervention is the attempt to rebuild and redeploy. It adds a domain where the hidden difference can be inspected directly; the claim is already demonstrated. A attributes the point to the record without a code (it is this claim and [CLAIM-521](CLAIM-521.md)). Not filed as a case. The wording is A's. No status changes.

## Note of 2026-11-12: the silent detector, from "Meaning Transmission Explained"

<!-- inactive-ok-block: CASE-240 CASE-242 CLAIM-649 ARG-085 — filed from the same exchange, Proposed -->
The owner's debugging case ([CASE-240](../cases.d/CASE-240.md); U3 of the exchange "Meaning Transmission Explained",
https://chatgpt.com/share/6af517f7-cb48-83ea-8395-df7d52333dc7, 2026-11-07) is this claim's simplest instance: a healthy and a
broken detector are both silent in clean air, and only test smoke tells
them apart. A8 §2's table makes the mapping, through [CASE-125](../cases.d/CASE-125.md) and
[CLAIM-407](CLAIM-407.md). The owner reads the outcome semantically ([CLAIM-649](CLAIM-649.md)),
and the inference from the case rests on this claim ([ARG-085](../arguments.d/ARG-085.md)). A10
§4 calls its two-failure toy "a concrete illustration" of the claim:
mutual maintenance and an outside service both repair the second fault
with probability 0.91 and come apart when the service is withdrawn
([CASE-242](../cases.d/CASE-242.md)). The match is set by the chosen rates (an availability
of 0.7 against a channel survival of 1 − 0.3), so it illustrates and
adds no evidence. The claim is demonstrated already. No status changes.

## Note of 2026-11-13: the exchange "Analyze technological civilization trap"

A20 §XI of the exchange "Analyze technological civilization trap"
(https://chatgpt.com/share/6af6b47c-8b0c-83ea-ae04-3e3eb2649597) made this claim a method for political theory: two organizations
with the same good working conditions, one where employees can
effectively challenge decisions and one where management "voluntarily
maintains good conditions but can revoke them", told apart only by how
each responds to a challenge. That is an instance of this claim and of
[SYNTHESIS-023](../syntheses.d/SYNTHESIS-023.md)'s point that non-domination can be read only under
intervention or dissent. A23 §8's "collective feasibility" against
"constituent accessibility" is the same distinction. Not filed. No change.

## Note of 2026-11-22: the matched ordinary trajectories of a damaged organization

[CASE-332](../cases.d/CASE-332.md), a reduced run of [CASE-186](../cases.d/CASE-186.md), illustrates this claim in a
larger system. Under a sham injury, reciprocal, external and absent
maintenance all corrected two regime changes in 63 or 64 of 64 matched
worlds in-family, and differed only out of family. Under injury they came
apart. Lesions of single operations and partial losses of either capacity
separated production from none, and the double lesion separated reciprocal
from external maintenance. The claim is unchanged.
