---
number: 1443
status: Active
formerly:
- CLAIM-tmpv3frk
title: 'Optimization turns pathological by eroding its evaluators'
short_label: "Optimizing erodes judges"
statement: >-
  An optimization process becomes organizationally pathological when its
  success under its own criterion progressively undermines the independent
  mechanisms through which its consequences can be evaluated and governed;
  three stages mark the way, which need not come in order or all occur:
  objective displacement, where a local criterion displaces the purpose it
  served; jurisdictional expansion, where the criterion gains influence over
  further domains; and constitutional capture, where the process compromises
  the mechanisms that could identify, constrain or reverse its consequences
version: 2
role: thesis
warrant: interpretive
defeated_if: >-
  A comparison of optimization regimes with criteria equally harmful in
  their first effects, some of which eroded the independent evaluation of
  their consequences and some of which left it intact, in which the eroding
  regimes were corrected no later, at no greater cost and after no more
  harm than the others; or an argument that the erosion of evaluators is
  always a consequence of harm already done, so that it marks nothing the
  harm does not.
history:
- version: 2
  date: '2026-12-02'
  note: metadata
tags:
- society-and-governance
- ethics
- epistemology
date: '2026-11-26'
line:
- organizational-normativity
- dependence-and-domination
- gamed-evaluators
works:
- political-economy-of-alignment
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1287
- CLAIM-1400
complements:
- CLAIM-624
- CLAIM-464
uses:
- TERM-181
summary: >-
  A8 of the exchange "Alignment consequences brainstorm" (ChatGPT, 2026-11-26), closing its six case studies on the owner's U5: "a more
  precise hypothesis than simply saying that optimization is dangerous".
  A11 §VIII restates it at greater length as "the developmental pathology
  of optimization", adding dependence formation, endogenous ignorance and
  self-reproduction, and supplies the table of evidence each stage would
  need. It joins [CLAIM-1287](CLAIM-1287.md) (a narrow optimizer values weakening the
  constraints on it) to the jurisdiction claim filed from A6
  ([CLAIM-1400](CLAIM-1400.md)), and states what the record held only for answerability
  ([CLAIM-624](CLAIM-624.md)). The six cases illustrate it; [ARG-265](../arguments.d/ARG-265.md) says why they
  cannot ground it, and [LEAD-306](../leads.d/LEAD-306.md) is the comparison that could. The wording is A's (ChatGPT, in the exchange "Alignment consequences brainstorm"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-265, CASE-432, CASE-429, CLAIM-1398, ARG-071 — Proposed or new; the claims it rests on and is set beside, the cases it is drawn from, the argument and lead filed with it -->

# CLAIM-1443: Optimization turns pathological by eroding its evaluators

## The claim

The owner's U4 holds that "We're already paperclip maximizing" through
corporations ([CLAIM-1398](CLAIM-1398.md)), and U5 asked for cases. A8
(https://chatgpt.com/share/6b07d7ae-9434-83ea-888b-9b20796f291c) chose six "that illustrate different mechanisms of organizational
misalignment rather than merely compiling examples of corporate
misconduct", and mapped each to a familiar alignment problem:

| Real-world case | Familiar alignment problem | Organizational mechanism |
|---|---|---|
| Tobacco ([CASE-428](../cases.d/CASE-428.md)) | Preference manipulation | Manufacturing demand and dependence |
| Cod fishery ([CASE-432](../cases.d/CASE-432.md)) | Resource exhaustion | Destruction of viability conditions |
| Wells Fargo ([CASE-151](../cases.d/CASE-151.md)) | Reward hacking | Incentive-driven metric corruption |
| Purdue Pharma ([CASE-405](../cases.d/CASE-405.md), its Purdue sub-case) | Instrumental influence | Encroachment on independent professional judgment |
| Volkswagen ([CASE-431](../cases.d/CASE-431.md)) | Evaluation-aware deception | Behaviour conditioned on oversight |
| Facebook ([CASE-429](../cases.d/CASE-429.md)) | Recursive preference shaping | Optimization of the environment generating feedback |

From them A draws three stages and the claim:

> **Optimization becomes organizationally pathological when success under
> its own criterion progressively undermines the independent mechanisms
> through which its consequences can be evaluated and governed.**

Its examples of the third stage are "Volkswagen's evaluation evasion,
tobacco's suppression of research, economic lock-in around the cod
fishery".

What separates this from "optimization is dangerous" is where it puts the
pathology: not in the harm the criterion does but in what success does to
the capacity to see and correct that harm. A harmful criterion whose
evaluators stay independent is, on this claim, a bad policy; one that
captures them is a pathology.

## What it rests on

- **[CLAIM-1287](CLAIM-1287.md)**: where the losses that discipline an institution depend
  on a state its actions change, a narrow optimizer values weakening them.
  A11 §5 adds "Independent evaluation" to that claim's constraints, with
  "Reduced detection of undesirable consequences" as what its erosion buys,
  and draws the consequence this claim needs: jurisdiction "can itself
  become an endogenous product of optimization".
- **[CLAIM-1400](CLAIM-1400.md)** (A6's): the jurisdiction an objective holds, not the
  objective, sets what it can harm. The second stage is that jurisdiction
  widening.

Set beside it: [CLAIM-624](CLAIM-624.md)'s second-order duty, to maintain the means for
violations to become knowable, contestable and correctable, is the
normative counterpart; [CLAIM-464](CLAIM-464.md) the mechanism by which an intervention
makes its own correction costlier; [CLAIM-652](CLAIM-652.md) and [CLAIM-1064](CLAIM-1064.md) two ways an
organization loses sight of harm without suppressing anything; [CLAIM-656](CLAIM-656.md)
the same for a newsroom's investigative capacity.

## A11's later version, and the evidence it asks for

A11 §VIII puts the stages into a longer chain and asks for each to be
established separately:

| Mechanism | Evidence required |
|---|---|
| Narrow optimization | Actual allocation and evaluation criteria |
| Jurisdictional expansion | Changes in the decisions governed by those criteria |
| Dependence formation | Changes in fallback options and exit costs |
| Endogenous ignorance | Changes in the capacity to recognize adverse consequences |
| Constitutional capture | Changes in the independence and effectiveness of corrective mechanisms |
| Self-reproduction | Evidence that optimization success causally maintains these changes |

It cites the record's own caution, [ARG-071](../arguments.d/ARG-071.md), which rejects the inference
from Wells Fargo to a regime reproducing its blindness through its
success, and [SYNTHESIS-119](../syntheses.d/SYNTHESIS-119.md): "similar macro-level patterns can arise
through very different processes." The table is the coding scheme
[LEAD-306](../leads.d/LEAD-306.md) uses.

## Admission ([ADR-075](../decisions.d/ADR-075.md); the assistant's audit, 2026-11-26)

*A discriminating prediction.* Its premises say that an optimizer values
weakening its constraints and that jurisdiction sets harm. They do not
say that erosion of evaluators, rather than harm, is what distinguishes
the regimes that are corrected late and at great cost. The claim predicts
that it does, and its `defeated_if` names the comparison that would tell
against it. A8 names the condition itself: "a serious comparative study
should include organizations where similarly powerful optimization
processes remained effectively constrained."

## Limits

The six cases are selected on the outcome; [ARG-265](../arguments.d/ARG-265.md) says what they
can and cannot carry. Three of them (tobacco, Volkswagen and, by its
plea, Purdue) are cases of conduct by people who knew what they were
doing, which illustrates the stages but not A's further thought that "No
unitary agent needed to want" the result; only the cod fishery and, by
the board's report, Wells Fargo come close to that.

## Note of 2026-12-05: Krier (2026), read

Qualifies Krier, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), prescribes independent evaluators, "monitoring or adversarial auditor agents" and "independent auditing bodies" (pp.11, 22), but does not consider that the optimizing process might erode them, which is this claim's third stage. His HuggingFace incident includes "monitors not running during the incident" (p.23), which he reads as a prescription not followed; and he relies on "commercial and normative incentives" to contain such failures (p.23). The paper gives no evidence on the claim either way. No change to the claim.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A11 §13, A13 §7


A11 §13 (A's voice, on the owner's U9) applies the claim's three stages to
advertising, accurately:

- objective displacement: monetization becomes "a governing criterion for
  cultural production";
- jurisdictional expansion: revenue optimization acquires influence over
  "advertising selection, content formats, audience composition,
  encounter environments and developmental opportunities";
- constitutional capture.

With [CLAIM-1550](CLAIM-1550.md) it adds: "Criticism can remain abundant and visible while
lacking constitutional efficacy."

A13 §7 reads authoritarian consolidation as constitutional capture:
"acquiring influence over the processes through which that organization
evaluates authority itself". That is filed within [CLAIM-1867](CLAIM-1867.md). Both
applications are illustrations; the claim is unchanged.

## Note of 2026-12-08: the exchange "Academic Research on Prisons", A4 §VI

A4 §VI (A's voice, on the owner's U4, "apply your candidate thesis to
identify additional cases that illustrate it") restates this claim's
three stages almost word for word, as its own proposal:

> **Stage 1 — Objective displacement**
>
> The institution optimizes an activity or metric that diverges from its
> independently justified purpose.
>
> **Stage 2 — Evaluative entrenchment**
>
> The institution acquires capabilities through which it can influence
> the evidence, criteria and allocations that sustain it.
>
> **Stage 3 — Constitutional capture**
>
> The institution's reproduction becomes increasingly insulated from the
> effective authority of those entitled to govern, challenge or
> reorganize it.

"Analytically distinguishable stages, not a necessary chronological
sequence", which is this claim's "need not come in order or all occur".
A offers them as new: "The proposed taxonomy and refined thesis are new
suggestions for the research program, not established findings", having
"not checked all of them against Nucleation's extensive existing case
registry for duplication". They are this claim, filed from the exchange
"Alignment consequences brainstorm"; the duplication is unacknowledged,
not a second source.

One stage differs. A renames the middle stage **evaluative
entrenchment**: where this claim's jurisdictional expansion is the
criterion gaining influence over further domains (reach, as [CLAIM-1400](CLAIM-1400.md)
holds it), A's is the institution gaining influence over "the evidence,
criteria and allocations that sustain it". That moves part of what this
claim puts in its third stage (compromising the mechanisms that could
identify or constrain the consequences) into the second, and drops reach
from the sequence. A does not argue the change. The A4 cases filed with
it (credit ratings, [CASE-487](../cases.d/CASE-487.md); for-profit colleges, [CASE-491](../cases.d/CASE-491.md);
Medicare Advantage, [CASE-478](../cases.d/CASE-478.md)) fit evaluative entrenchment better
than jurisdictional expansion, which is some reason to think the claim
may want a fourth stage or a split second one. That revision waits on
the owner; the claim is unchanged.

A4 §V's research hypotheses, filed as [LEAD-462](../leads.d/LEAD-462.md), advance this claim;
the for-profit college case ([CASE-491](../cases.d/CASE-491.md)) illustrates it; and A4's own caveat, "a selective
collection rather than a systematic comparative study", is [ARG-265](../arguments.d/ARG-265.md)'s.
