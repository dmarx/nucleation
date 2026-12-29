---
number: 2404
status: Active
formerly:
- THEORY-tmpkxi78
promote_when: >-
  A reading of the work confirms that Greenblatt et al. state that safety
  can be sought from protocols around a possibly subversive model,
  evaluated against a red team, and that some such protocols beat simple
  baselines in a code-backdooring setting. Whether the account is right is
  not asserted.
title: 'Safety can be sought from protocols around a model that may be subverting them'
short_label: "Protocols for unsafe AI"
statement: >-
  Greenblatt, Shlegeris, Sachan and Roger propose that safety can be
  sought from protocols around a capable model treated as possibly
  subverting them on purpose, using a weaker trusted model and a scarce
  budget of trusted human auditing, and evaluated by a red team that plays
  the untrusted model; in a setting where the model writes code and may
  insert backdoors, they find that protocols such as trusted editing and
  untrusted monitoring with safeguards against collusion improve on simple
  baselines in the trade between safety and usefulness
version: 2
history:
- version: 2
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2528), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- philosophy-of-technology
- game-theory
date: '2026-12-02'
source:
- LIT-3355
corroborates:
- CLAIM-1630
- CLAIM-1390
bears_on:
- QUESTION-568
summary: >-
  Greenblatt, Shlegeris, Sachan and Roger, AI Control (2024). The account
  the record expected to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("and yes, go ahead and write expected readings
  where they're still needed"). It was first stated from the assistant's
  prior knowledge, before the work was read; the reading of 2026-12-08
  ([NOTE-2528](../notes.d/NOTE-2528.md)) confirms it. The wording is the assistant's (Claude, in this
  session).
---

# THEORY-2404: Safety can be sought from protocols around a model that may be subverting them

Ryan Greenblatt, Buck Shlegeris, Kshitij Sachan and Fabien Roger (2024), AI
Control: Improving Safety Despite Intentional Subversion, ICML 2024, arXiv
2312.06942, [LIT-3355](../literature.d/LIT-3355.md).

## The account, as expected

Greenblatt, Shlegeris, Sachan and Roger propose that safety can be sought
from protocols around a capable model treated as possibly subverting them on
purpose, using a weaker trusted model and a scarce budget of trusted human
auditing, and evaluated by a red team that plays the untrusted model; in a
setting where the model writes code and may insert backdoors, they find that
protocols such as trusted editing and untrusted monitoring with safeguards
against collusion improve on simple baselines in the trade between safety
and usefulness.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2528](../notes.d/NOTE-2528.md).

## Bearing on the record

It is one of the three works [CLAIM-1630](../claims.d/CLAIM-1630.md) names for the institutional turn
("the allocation of trusted oversight"), and corroborates it: the protocol,
not the model, is the object of the safety case. It corroborates [CLAIM-1390](../claims.d/CLAIM-1390.md)
for one of the functions that claim distributes, oversight kept outside the
model. It bears on [QUESTION-568](../questions.d/QUESTION-568.md): it meets strategic behaviour, one of
the families [CLAIM-1635](../claims.d/CLAIM-1635.md) calls new in kind, with an organizational
remedy, which [CLAIM-1701](../claims.d/CLAIM-1701.md), filed beside it, rests on. [CLAIM-1630](../claims.d/CLAIM-1630.md) has
no `grounds`; this reading is a candidate for them
(lead's call, at [LEAD-343](../leads.d/LEAD-343.md)).

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The authors are known to present control as a
stopgap for models not much more capable than their overseers, and their
setting is a single toy task with stipulated budgets. That safety then rests
on the protocol does not show it can rest there for much stronger models.

## Note of 2026-12-05: Krier (2026), read

A parallel, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), endorses the control agenda by name, citing the GDM roadmap (Phuong et al. 2026) rather than this paper: agents performing tasks separated from "monitoring or adversarial auditor agents", "a corporate separation of duties" (p.22). His CAIS ground differs from this paper's: it does not assume a model subverting its overseers, but "an inability to read minds" (p.8). He cites a result bearing on untrusted monitoring: "monitoring can degrade sharply when a monitor recognizes its own model's outputs" (p.22). The promote_when is untouched.

## Note of 2026-12-08: Greenblatt et al. (2024), read

Confirmation of the expected reading, with one precision. Read in [NOTE-2528](../notes.d/NOTE-2528.md), from arXiv 2312.06942v5, for [LEAD-343](../leads.d/LEAD-343.md). The paper develops "pipelines of safety techniques ('protocols') that are robust to intentional subversion" (abstract, p.1), built from an untrusted GPT-4, a trusted GPT-3.5 and "limited access to trusted high-quality labor" (p.4), and evaluated by a red team whose attack policy replaces the untrusted model (§2). In the APPS backdooring setting, trusted editing and untrusted monitoring "improve substantially on simple baselines" (abstract; Table 2, p.7). The precision: the scarce trusted labour is not human in the experiment; it is an unmodified GPT-4 on up to 2% of problems, chosen "because GPT-4 is cheaper" (pp.4–5). The promote_when is met, by a reading independent of the prior knowledge that filed this account; promotion is the owner's. The statement's "What it does not show" is borne out in the authors' words: control "will become a decreasingly effective approach" as untrusted models outgrow trusted labour (p.18). The wording is the assistant's (Claude, in this session).
