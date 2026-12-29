---
number: 568
status: Open
formerly:
- QUESTION-tmpmv6tk
title: 'What reply can the record give to the rival that some alignment risks are distinctively artificial, new in kind and separable from the organizational problem?'
short_label: "Is AI risk new in kind?"
version: 1
tags:
- philosophy-of-technology
- society-and-governance
- agency
date: '2026-12-02'
line:
- distributed-agency
- gamed-evaluators
works:
- organizational-origins-of-misalignment
summary: >-
  The gap the manuscript outline marks at its Chapter 1 (outline v3, step
  7, "no entry answers the rival"), for the work
  organizational-origins-of-misalignment. The rival ([CLAIM-1635](../claims.d/CLAIM-1635.md)) is
  stated at A71 §13.21.7 of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01). It denies the
  ground of the thesis, [CLAIM-1398](../claims.d/CLAIM-1398.md). The drafts checked do not answer it,
  and the held material that comes nearest ([CLAIM-1452](../claims.d/CLAIM-1452.md), [CLAIM-1463](../claims.d/CLAIM-1463.md),
  [CLAIM-1357](../claims.d/CLAIM-1357.md)) does not pass [ADR-075](../decisions.d/ADR-075.md) as a reply. So no answer candidate is
  filed. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1398, CLAIM-1452, CLAIM-1463, CLAIM-367 — Proposed; the thesis's ground and the material checked for a reply -->

# QUESTION-568: What reply can the record give to the rival that some alignment risks are distinctively artificial, new in kind and separable from the organizational problem?

## Why it is a question

The manuscript's thesis is that the problem "alignment" names is an
organizational problem older than AI, in which a model is one participant.
Its ground, the owner's [CLAIM-1398](../claims.d/CLAIM-1398.md), says that problem "is orthogonal to AI
alignment". The rival ([CLAIM-1635](../claims.d/CLAIM-1635.md)) grants that organizations have such
problems. It says that failures of generalization, learned objectives,
strategic behaviour, unfamiliar capabilities and rapid scalable execution
are new in kind and separable, so the hard part is the model.

A reply has to show more than distinctness. The drafts already grant
distinctness: A46 §1.12 ("remain distinguishable"), A71 §13.21.7 ("does
not establish that they reduce to ordinary institutional failures") and
A73 F6 (fidelity is not sufficient). The rival grants all three. What a
reply needs is that the AI-specific and the organizational failures are
**not separable in the way the rival supposes**.

## What would count as an answer

- **Inseparability by origin.** For a family of the listed risks, a
  showing that it arises from the organization in which the model is
  trained or deployed, so that a model-level remedy applied while that
  organization is left as it is does not remove it.
- **Inseparability by mechanism.** A showing that the family's mechanism
  occurs in organizations without AI, so it is not new in kind, together
  with a reason the shared mechanism needs a shared remedy.
- **A concession, bounded.** A showing that some families (rapid scalable
  execution, perhaps) are new in degree only. They would then be the
  organizational problem with a faster optimizer, which is [CLAIM-1400](../claims.d/CLAIM-1400.md)'s
  "a weak optimizer with wide jurisdiction" read in reverse. Any family
  that survives both tests would be conceded as distinctively artificial,
  and the thesis narrowed to say so.

## What has been checked, and why no reply is filed

This is the assistant's assessment against [ADR-075](../decisions.d/ADR-075.md), for the owner to
check.

- **[CLAIM-1452](../claims.d/CLAIM-1452.md) and [CLAIM-1463](../claims.d/CLAIM-1463.md)** [P] say that the path from sycophancy to
  reward tampering in a model trained on approval runs through the stages
  of the record's pathology of optimization in institutions, and "the two
  are one endpoint seen at two scales". That is inseparability by mechanism
  for one family, the gaming of an evaluator, among the "learned
  objectives" and "strategic behavior" the rival lists. Filed as a reply,
  it would fail [ADR-075](../decisions.d/ADR-075.md) two ways:
  - as narrowed to that family and to "not new in kind", it is a recap of
    [CLAIM-1463](../claims.d/CLAIM-1463.md);
  - as widened to "inseparable", it does not follow. A shared mechanism
    leaves open that the remedy for the model's instance is model-level
    alone.

  [CLAIM-1363](../claims.d/CLAIM-1363.md) [P, counter] also contests the reading: what generalizes may
  be specification gaming, with nothing special about acting on the
  evaluator.
- **[CLAIM-1357](../claims.d/CLAIM-1357.md)** [P] says a more faithful component can make the whole
  worse. It shows the organizational problem is not solved at the model.
  It does not show the model's problem is not solved at the model.
- **The training organization.** [CLAIM-367](../claims.d/CLAIM-367.md) [P, the owner] says that in
  conventional training most of the governance of updates falls to the
  optimizer, model and data system. [CLAIM-1452](../claims.d/CLAIM-1452.md) makes approval displacing
  correctness the first stage. Joined, they suggest an inseparability by
  origin: the criterion the training organization lets steer the learner
  is a jurisdiction decision of [CLAIM-1400](../claims.d/CLAIM-1400.md)'s kind. The rival can answer
  that choosing a training signal is itself model-level alignment, so the
  join turns on a definition. It would need a discriminating case before
  it is filed.
- **Constitutive indeterminacy**, [CLAIM-1615](../claims.d/CLAIM-1615.md), filed in the same batch
  (the outline's F49): where no relationship yet fixes the act, preference
  inference has no target, and prediction cannot stand in for forming the
  relationship. It bears on the "learned objectives" family. Where the
  objective is indeterminate until a relationship forms, a failure to learn
  it is not a model-level failure alone. It does not reach generalization,
  strategic behaviour, unfamiliar capabilities or scalable execution.

The reply the outline asks for should go to [ADR-075](../decisions.d/ADR-075.md) before it is drafted
as held. [LEAD-343](../leads.d/LEAD-343.md)'s survey bears on the concession: the technical
literature's own account of these risks says which are new in kind.

## Note of 2026-12-05: Krier (2026), read

<!-- pattern-ok-file: retired-citations THEORY-2549 — Proposed; the readings filed from Krier (2026) and the entries this note sets beside it -->

Evidence, written as `bears_on` from [THEORY-2549](../theory.d/THEORY-2549.md). Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), offers a reply of the second kind the question lists, inseparability by mechanism, for two of the rival's families. Reward hacking and misgeneralization are "a standard statistical robustness and specification failure" (p.18); bureaucracies reward-hack too, which the Government Accountability Office exists to discourage (p.11) and Jensen and Meckling's monitoring and bonding mitigate (pp.20–21); and the remedy is shared, "better RL … (on the model side) and better scaffolds and sandboxes (on the deployment side)" (p.18). It meets the question's "reason the shared mechanism needs a shared remedy" only in part, since it keeps a model-side remedy. It says nothing on unfamiliar capabilities or rapid scalable execution beyond the general claim that harness boundaries hold. The reply is argued, not shown. If the owner wants it filed as an answer candidate, it would be a claim in Krier's voice tested against [ADR-075](../decisions.d/ADR-075.md); this note does not file one.

## Note of 2026-12-08: what seven works of A85's map hold new in kind

<!-- pattern-ok-file: retired-citations THEORY-2407, THEORY-2577 — Proposed or new; the readings named as evidence -->

[LEAD-343](../leads.d/LEAD-343.md) read seven works of A85's map and asked each which risks it holds
new in kind. Most of the technical works give an organizational analogue
for their own mechanism. Bostrom (2012, [THEORY-2407](../theory.d/THEORY-2407.md)) applies instrumental
convergence to humans throughout and says its countervailing reasons
"often" come into play for them (p.10); Hadfield-Menell et al. (2016) call
the AI case the principal-agent problem without the agent's own desires;
Soares et al. (2015, [THEORY-2409](../theory.d/THEORY-2409.md)) present resistance to correction as a
default of goal-directed rationality, not of artificial agents; Greenblatt
et al. (2024, [THEORY-2404](../theory.d/THEORY-2404.md)) liken intentional subversion to an insider
threat; and Hadfield-Menell and Hadfield (2018, [THEORY-2403](../theory.d/THEORY-2403.md)) read even
strongly strategic AI through hold-up and renegotiation. What the works
leave as artificial is of degree and setting: capability beyond what
trusted labour can check, which AI control says no protocol it builds
meets (p.18); a superintelligent singleton without the competitors that
condition the human case (Bostrom, pp.11, 13); and the scale and
substitution of AI agents in a society's decentralized enforcement
(Hadfield, Trivedi and Hadfield-Menell 2026, [THEORY-2577](../theory.d/THEORY-2577.md), §4). These
are the material for a bounded concession: the mechanisms are
organizational, the residue is the capability gap and the scale. No reply
is filed; the question stays Open.
