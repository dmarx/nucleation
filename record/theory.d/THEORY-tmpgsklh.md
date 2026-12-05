---
status: Proposed
promote_when: >-
  A reading of the work confirms that Krier argues that advanced AI is
  better understood as a resource organized by harnesses into ecosystems of
  modular, task-bounded services than as a creature or a unitary rational
  agent; that on this ontology a singleton, convergent drives toward power
  and recursive self-improvement located in one agent are conditional on
  design and institutional choices rather than inherent in intelligence;
  and that safety and governance are better sought through system-level
  engineering and institutional design than through solving alignment
  inside one model, with model-level alignment kept as a complement.
  Whether the account is right is not asserted.
title: 'Advanced AI is better understood as a resource harnessed into ecosystems of task-bounded services than as a creature or a unitary rational agent'
statement: >-
  Krier argues, developing Drexler's Comprehensive AI Services and Miller
  and Drexler's agoric open systems, that advanced AI is better understood
  as a resource that harnesses organize into ecosystems of modular,
  task-bounded services than as a creature or a unitary rational agent, so
  that persistence, authority and division of labour are largely
  properties of the surrounding harness rather than drives in the weights;
  that on this ontology a singleton, convergent drives toward power and
  recursive self-improvement located in one self-modifying agent are
  conditional on design and institutional choices rather than inherent in
  intelligence; and that safety and governance are therefore better
  pursued by system-level engineering (separation of duties among
  differentiated agents, boundaries enforced by harnesses, least
  authority, iterative correction) and by institutional design than by
  solving alignment inside a single model, which he keeps as a necessary
  but insufficient complement
version: 1
warrant: interpretive
defeated_if: >-
  Evidence that boundaries enforced at the harness (permissions, isolation,
  separation of duties) are absorbed or bypassed as model capability rises,
  so that what a deployed system does is again settled by the model alone;
  or that competitive selection among deployed systems favours persistent,
  unbounded agents over bounded services where audit, liability and
  bounded authority cost speed or price.
tags:
- philosophy-of-technology
- society-and-governance
- agency
date: '2026-12-05'
source:
- LIT-tmpj3ukp
corroborates:
- CLAIM-1664
- CLAIM-1630
- CLAIM-1636
- CLAIM-1640
- CLAIM-1701
bears_on:
- QUESTION-568
rivals:
- THEORY-2398
- THEORY-2427
extends:
- THEORY-tmpriib6
- THEORY-tmpk153j
- THEORY-tmpsqwgc
summary: >-
  Krier (2026), read in full ([NOTE-tmp399dn](../notes.d/NOTE-tmp399dn.md)). The account is the author's;
  the wording is the reader's and the assistant's (Claude, in this
  session). This reading meets the promote_when; whether the record holds
  it is the owner's call ([ADR-161](../decisions.d/ADR-161.md)). Its warrant is argument and citation,
  with no data: it corroborates five of the record's claims on the
  organization of alignment as an independent author's argument, and gives
  the record's open [QUESTION-568](../questions.d/QUESTION-568.md) a reply in kind. It does not show that the
  harness boundaries it relies on survive competition.
---

<!-- inactive-ok-file: CLAIM-1664 CLAIM-1630 CLAIM-1636 CLAIM-1640 CLAIM-1701 CLAIM-1635 CLAIM-1621 THEORY-2398 THEORY-2419 THEORY-tmpc3kyj THEORY-tmpry1tn — Proposed; the claims it corroborates or opposes, the readings it denies the premises of, and its sibling readings -->

# THEORY-tmpgsklh: Advanced AI is better understood as a resource harnessed into ecosystems of task-bounded services than as a creature or a unitary rational agent

## Source

Sébastien Krier, "Intelligence as a Resource: How exactly should we think
about artificial intelligence?", arXiv 2612.04545 (2026), [LIT-tmpj3ukp](../literature.d/LIT-tmpj3ukp.md), read
in full in [NOTE-tmp399dn](../notes.d/NOTE-tmp399dn.md) from the author's PDF dated 2026-12-04.

## What was argued

The paper is a position paper. Its account is assembled from Drexler's
*Reframing Superintelligence* (2019) and Miller and Drexler's agoric papers
(1988), with Simon, Coase, Hayek, Holmström and Milgrom, Bresnahan and
Trajtenberg, and Maturana and Varela.

- **The ontology.** AI systems are "better understood as ecosystems of
  modular, task-bounded services" (abstract), and intelligence is "a
  resource to be harnessed rather than a separate species" (abstract).
  Separating the weights from the scaffolded system shows that
  "persistence, authority, and division of labour are largely properties of
  the surrounding agentic harness … rather than intrinsic drives inside the
  weights" (p.4).
- **The singleton is not inevitable** (§3). Markets, corporations and
  bureaucracies are already superintelligent systems, "None of these
  systems are 'naturally aligned'", and they are steerable through
  "modularity and boundedness" (p.9). Division of labour and model
  diversity persist for economic reasons (§3.2).
- **The canonical risks are conditional.** Instrumental convergence (§4),
  selection (§4.3) and recursive self-improvement (§5) are recast as
  conditional on how authority and objectives are structured; the two
  sibling readings ([THEORY-tmpc3kyj](THEORY-tmpc3kyj.md), [THEORY-tmpry1tn](THEORY-tmpry1tn.md)) carry those parts.
- **Safety as system engineering** (§6). Safety is "less about trusting
  what is inside the black box, and more about enforcing structural limits
  (e.g. through harnesses) and verifying observable behaviours" (p.8), and
  "trial and error is only a problem insofar as you only have a single
  chance to align a singleton" (p.21). Model-level alignment stays: a
  model's propensities "are important features worth shaping", but "they
  alone are insufficient" (p.22).
- **Governance** (§7). "centralized command should be an exception argued
  for at a specific layer of the stack, not the default attractor state"
  (p.24).

What could have gone the other way is chiefly the HuggingFace case
(§6.1): it could have shown a failure that held with the agoric
prescriptions followed. Krier reads it as failure where they were not
("egress controls off", "monitors not running"), which is the reading the
account predicts, but the case does not test it ([NOTE-tmp399dn](../notes.d/NOTE-tmp399dn.md),
Limitations).

## What this does not say

- **Not that the boundaries survive competition.** That harness-level
  boundaries persist because "these features are intrinsically desirable to
  human operators" (p.19) argues desirability, not persistence when they
  cost speed.
- **Not that the economy will stay plural.** Krier concedes the agoric view
  "alone does not answer centralisation versus decentralisation" at the lab
  and economy layers (p.14).
- **Not that nothing goes wrong.** Harms remain from "failures of
  engineering, incentives, institutional design" and misuse (p.22).
- **Not that alignment research is idle.** It is kept as a complement.

## Bearing on the record

- **Corroborates** [CLAIM-1664](../claims.d/CLAIM-1664.md) (on its first clause, partly its second),
  [CLAIM-1630](../claims.d/CLAIM-1630.md) (the paper is itself an instance of the turn), [CLAIM-1636](../claims.d/CLAIM-1636.md),
  [CLAIM-1640](../claims.d/CLAIM-1640.md) and [CLAIM-1701](../claims.d/CLAIM-1701.md). Each claim's dated note of 2026-12-05 says how
  far.
- **Bears on [QUESTION-568](../questions.d/QUESTION-568.md)**: it treats reward hacking and misgeneralization
  as "a standard statistical robustness and specification failure" (p.18)
  met on the model side and the deployment side, a reply in kind to the
  rival [CLAIM-1635](../claims.d/CLAIM-1635.md), and so opposes that rival, through [CLAIM-1701](../claims.d/CLAIM-1701.md).
- **Opposed in premise** to [THEORY-2398](THEORY-2398.md) and [THEORY-2419](THEORY-2419.md): Krier denies that
  advanced AI is the unitary agent those accounts take it to be. That is
  not a refutation of either on its own premises, so no `rivals` is
  written.
- [CLAIM-1621](../claims.d/CLAIM-1621.md)'s regress, that the governing apparatus needs aligning in
  turn, it grants as a continuing process and does not answer.

## Note of 2026-12-05: the owner's direction

<!-- inactive-ok-file: THEORY-2427 THEORY-2407 CLAIM-1359 — Proposed entries this note names -->

The owner, 2026-12-05: "file it as a rival to bostrom (if not as an outright counter. the krier paper is extremely close  to the position we are taking.)"

This account now `rivals` [THEORY-2398](THEORY-2398.md) (the control problem must be solved in advance, and its lasting part is loading values) and [THEORY-2427](THEORY-2427.md) (a superintelligence as one agent whose top goal governs what it does). Its sibling [THEORY-tmpc3kyj](THEORY-tmpc3kyj.md) rivals [THEORY-2407](THEORY-2407.md) and [THEORY-2419](THEORY-2419.md) (convergent instrumental goals and power for almost any final goal). The owner's remark that the paper is extremely close to the position the record takes is what its `corroborates` edges to [CLAIM-1664](../claims.d/CLAIM-1664.md), [CLAIM-1630](../claims.d/CLAIM-1630.md), [CLAIM-1636](../claims.d/CLAIM-1636.md), [CLAIM-1640](../claims.d/CLAIM-1640.md) and [CLAIM-1701](../claims.d/CLAIM-1701.md) already record.

Not filed: a counter. A counter is a claim of the record's own, in the opposing voice, that `objects_to` another claim. Bostrom's accounts are readings (THEORY), not claims of the record, and no claim of the record states the unitary-agent position (only [CLAIM-1359](../claims.d/CLAIM-1359.md) cites these readings, for selection). A counter would first need that position filed as a claim, in Bostrom's voice, for the record's own claim to object to; that is the owner's call. The wording is the assistant's (Claude, in this session).

## Note of 2026-12-05: Drexler (2025), "The Resource Frame", read

Carries further [THEORY-tmpsqwgc](THEORY-tmpsqwgc.md), the resource frame Krier cites (Drexler 2025c), now read. Krier's account adds the economics (Coase, general-purpose technologies) and the ecosystem; the selection argument and the conditional reading of instrumental convergence are already Drexler's. The wording is the assistant's (Claude, in this session).

<!-- inactive-ok-file: THEORY-tmpsqwgc — Proposed or Deferred; the Drexler reading and the entries this note names -->
