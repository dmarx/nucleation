---
number: 2549
status: Proposed
formerly:
- THEORY-tmpgsklh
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
- LIT-3580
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
- THEORY-2559
- THEORY-2555
- THEORY-2561
summary: >-
  Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)). The account is the author's;
  the wording is the reader's and the assistant's (Claude, in this
  session). This reading meets the promote_when; whether the record holds
  it is the owner's call ([ADR-161](../decisions.d/ADR-161.md)). Its warrant is argument and citation,
  with no data: it corroborates five of the record's claims on the
  organization of alignment as an independent author's argument, and gives
  the record's open [QUESTION-568](../questions.d/QUESTION-568.md) a reply in kind. It does not show that the
  harness boundaries it relies on survive competition.
---
<!-- pattern-ok-file: retired-citations CLAIM-1420, CLAIM-1643, THEORY-137, THEORY-1747, THEORY-1782, THEORY-2269, THEORY-2270, THEORY-2395, THEORY-2397, THEORY-402, THEORY-841 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

<!-- pattern-ok-file: retired-citations CLAIM-1664, CLAIM-1630, CLAIM-1701, CLAIM-1635, CLAIM-1621, THEORY-2398, THEORY-2419, THEORY-2548, THEORY-2550 — Proposed; the claims it corroborates or opposes, the readings it denies the premises of, and its sibling readings -->

<!-- pattern-ok-file: retired-citations THEORY-1735, THEORY-1793, THEORY-1938, THEORY-1978 — not in force; entries this reading runs parallel to, added in the review of the upkeep sweep of 2026-12-21 -->
# THEORY-2549: Advanced AI is better understood as a resource harnessed into ecosystems of task-bounded services than as a creature or a unitary rational agent

## Source

Sébastien Krier, "Intelligence as a Resource: How exactly should we think
about artificial intelligence?", arXiv 2612.04545 (2026), [LIT-3580](../literature.d/LIT-3580.md), read
in full in [NOTE-2450](../notes.d/NOTE-2450.md) from the author's PDF dated 2026-12-04.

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
  sibling readings ([THEORY-2548](THEORY-2548.md), [THEORY-2550](THEORY-2550.md)) carry those parts.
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
account predicts, but the case does not test it ([NOTE-2450](../notes.d/NOTE-2450.md),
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

## Parallels

- [CLAIM-1641](../claims.d/CLAIM-1641.md): "system safety should not have to depend on the benevolence of individual agents" (p.8) is near the claim's point that a model's disposition does not settle the organization's correctability. Krier locates correction in harness, monitors and institutional checks, without the claim's separate stages. A parallel, no edge.
- [THEORY-835](THEORY-835.md): Krier cites Bommasani et al. on monoculture's "correlated blind spots and biases" (p.12). That reading's result, that each party can prefer a shared ranking which leaves all worse off, cuts against his reliance on clients to "multi-home, diversify model providers" (p.13). A parallel, no edge.
- [CLAIM-1443](../claims.d/CLAIM-1443.md): Krier prescribes independent evaluators, "monitoring or adversarial auditor agents" and "independent auditing bodies" (pp. 11, 22), without considering that the optimizing process might erode them, the claim's third stage; his HuggingFace incident includes "monitors not running during the incident" (p. 23), read as a prescription not followed, and he relies on "commercial and normative incentives" (p. 23). No evidence on the claim either way.
- [THEORY-1782](THEORY-1782.md): Krier takes division of labour among agents to be "important features of intelligence, not bugs" (p. 11); the account's finding that multi-agent success depends mainly on the model, and falls as agents are added beyond a few, qualifies his descriptive claim that systems gain capability from multiplicity, though not his case for decomposition, which is about safety and control.
- [THEORY-1747](THEORY-1747.md): Krier prescribes differentiated agents with isolated contexts and separation of duties (pp. 4, 22); the account's finding that LLM groups fail to surface unshared facts is a cost of that partition he does not weigh: isolating contexts limits collusion and also pooling.
- [THEORY-1350](THEORY-1350.md): consistent: Krier grants that treating a model instance as a persona "can be very useful for predicting how it will respond" but calls a persona "a convenient surface label covering very different underlying mechanisms" (p. 7), which fits the account's disowning of a single coherent persona; his "framing-sensitive persona completion" (p. 16) is what its runtime conditioning of the persona posterior would explain.
- [CLAIM-1533](../claims.d/CLAIM-1533.md): Krier relies on "verifying observable behaviours" and on separating producers from "monitoring or adversarial auditor agents" (pp. 8, 22), and names "verification bottlenecks" (pp. 10, 12), without asking who bears verification's cost; the claim's externality is a reason his verification layer may be under-supplied with no one at fault.
- [CLAIM-1453](../claims.d/CLAIM-1453.md): An analogy: governance as "a version of 'scaffold engineering' for human societies", and centralized command as "an exception argued for at a specific layer of the stack" (p. 24; Figure 1, p. 5), are near the claim's refusal of a single objective or infallible authority. Krier derives no platform requirements and says nothing of constituents governing the conditions of development.
- [THEORY-863](THEORY-863.md): Krier argues against a winner-takes-all race from commoditization, weak appropriability and multi-homing (p. 13) and from Drexler's prediction of diminishing returns (p. 5); his case needs diminishing returns and does not consider increasing returns, under which this account locks adoption to one winner, not necessarily the better.
- [THEORY-402](THEORY-402.md): Krier credits firms with "complementary specialization ('mosaic intelligence') and coordination" (p. 11) and decomposition with localizing failure (p. 12), and names coordination costs (p. 10) without weighing them, the trade-off by which this account predicts groups sometimes do worse than their members.
- [THEORY-2269](THEORY-2269.md): An analogy: Krier separates "Thin cognitive scaffolds", absorbed by the next training run, from harnesses and permission boundaries, which are not, "since they're not trying to substitute for learning or capabilities" (fn 4, p. 10; p. 13); his harnesses are scaffolds not meant to be endogenized, and the analogy asks what in training would internalize them.
- [THEORY-2270](THEORY-2270.md): An analogy: Krier holds harness boundaries "by definition extrinsic and not meant to be absorbed" (p. 13); on this account their internalization is the condition under which a bounded service would stay bounded with its harness removed, which he neither asks for nor expects.
- [THEORY-137](THEORY-137.md): an analogy. "Ontological metaphors … end up significantly shaping our perceptions, and as a result, our actions" (p. 2), so creature and singleton frames push policy toward centralization (p. 3); both make a description's effect on what is built part of its assessment, but Krier's concerns the describers' policies, the account's the described institution.
- [CLAIM-1420](../claims.d/CLAIM-1420.md): a parallel in another domain. A "monoculture … of base models will share correlated blind spots" (p. 12), and several lineages can "cross-examine outputs" (p. 13); the claim's mechanism supports the argument, which gives no evidence on rankings.
- [THEORY-2404](THEORY-2404.md): a parallel. Endorses the control agenda by name, citing the GDM roadmap (Phuong et al. 2026) rather than this paper, agents separated from "monitoring or adversarial auditor agents" (p. 22), on a CAIS ground, "an inability to read minds" (p. 8), not a subverting model; cites that "monitoring can degrade sharply when a monitor recognizes its own model's outputs" (p. 22).
- [THEORY-2397](THEORY-2397.md): a parallel. Works in the many-to-many case without naming it: "system safety should not have to depend on the benevolence of individual agents" (p. 8); no account of delegation's comprehension, instruction and control, and the remedy is protocol and attestation (p. 24).
- [THEORY-841](THEORY-841.md): background Krier leans on. "Hayekian local knowledge" among the limits on centralizing information (p. 12), agoric systems "partly inspired by Hayek" (p. 3); he cites Hayek 1944 and 1948, not the 1945 essay, and his use agrees with it.
- [CLAIM-1643](../claims.d/CLAIM-1643.md): a parallel: the Principle of Least Authority, permissions "narrowly attenuated ... for the exact set of tasks at hand" (p. 18) whatever the agent can do, is the claim's point that competence does not carry jurisdiction, as an engineering rule rather than a claim about justification.
- [THEORY-661](THEORY-661.md): background Krier leans on: he quotes Simon on near-decomposability as "a major facilitating factor enabling us to understand ... such systems" (p. 9), as [THEORY-661](THEORY-661.md) reads him, and paraphrases subassemblies as adapting faster "because failures stay localized" (p. 11), which [THEORY-661](THEORY-661.md)'s separation of fast and slow dynamics supports only loosely.
- [THEORY-2395](THEORY-2395.md): a mixed parallel: it criticizes cooperative-AI and dealmaking scenarios for treating AI as "an 'other'" (p. 2), citing that literature and not [THEORY-2395](THEORY-2395.md), shares the multi-agent emphasis (Leibo, p. 20; market design, p. 24), and treats cooperation among AI systems as protocol and harness design, not the systems' own capability.
- [THEORY-1978](THEORY-1978.md): background Krier leans on, in agreement: he cites the paper for "imperfect specification of complex objectives generally cannot be solved outright through clever incentive contracts", so a safety property is to "restrict the agent's allowable action space and partition tasks across specialized roles" (p. 18), the account's limits on activities and job design applied to AI agents. A second-hand use, not the independent confirmation its promote_when asks for.
- [THEORY-1793](THEORY-1793.md): background Krier sets aside: he contrasts his ecosystem account with Yampolskiy's "Recursive Source-Code Improvement" in a single self-modifying agent (p. 19); the account's agent rewriting its own code, improvement routine included, is a small instance of that agent-internal loop, and bears not at all on whether such loops close at scale, which Krier doubts.
- [THEORY-1735](THEORY-1735.md): Krier cites CooperBench only as one bottleneck of recursive improvement, "coordination (Khatua et al., 2026)" (p. 20). Its result, two coding agents doing worse than one, is a cost of the multi-agent division of labour he prescribes, and he lists "coordination costs" (p. 10) as a reason for multiplicity without weighing them against its safety benefits. Qualifies Krier, no edge.
- [THEORY-1938](THEORY-1938.md): Krier holds that as implementation is automated humans "climb the ladder of abstraction upwards, just as CEOs do in companies" (p. 21), keeping guidance and monitoring, and treats this as preserving human agency. The account finds that when routine decisions are automated, discretion passes to the system designers, and the problems become controlling the designers and rigidity in hard cases, which his ladder leaves open. Qualifies Krier, no edge.
- [QUESTION-487](../questions.d/QUESTION-487.md): background, not an answer. Krier recasts AI risk as "principal-agent problems" (p. 18) but runs the analysis downward only, how principals bound agents' discretion; the one gesture upward, incentives "aimed at the human principals" (p. 17), concerns principals' accountability to law and markets, not to their agents, so the question's inverse direction is not taken up.

## Note of 2026-12-05: the owner's direction

<!-- pattern-ok-file: retired-citations THEORY-2427, THEORY-2407, CLAIM-1359 — Proposed entries this note names -->

The owner, 2026-12-05: "file it as a rival to bostrom (if not as an outright counter. the krier paper is extremely close  to the position we are taking.)"

This account now `rivals` [THEORY-2398](THEORY-2398.md) (the control problem must be solved in advance, and its lasting part is loading values) and [THEORY-2427](THEORY-2427.md) (a superintelligence as one agent whose top goal governs what it does). Its sibling [THEORY-2548](THEORY-2548.md) rivals [THEORY-2407](THEORY-2407.md) and [THEORY-2419](THEORY-2419.md) (convergent instrumental goals and power for almost any final goal). The owner's remark that the paper is extremely close to the position the record takes is what its `corroborates` edges to [CLAIM-1664](../claims.d/CLAIM-1664.md), [CLAIM-1630](../claims.d/CLAIM-1630.md), [CLAIM-1636](../claims.d/CLAIM-1636.md), [CLAIM-1640](../claims.d/CLAIM-1640.md) and [CLAIM-1701](../claims.d/CLAIM-1701.md) already record.

Not filed: a counter. A counter is a claim of the record's own, in the opposing voice, that `objects_to` another claim. Bostrom's accounts are readings (THEORY), not claims of the record, and no claim of the record states the unitary-agent position (only [CLAIM-1359](../claims.d/CLAIM-1359.md) cites these readings, for selection). A counter would first need that position filed as a claim, in Bostrom's voice, for the record's own claim to object to; that is the owner's call. The wording is the assistant's (Claude, in this session).

## Note of 2026-12-05: Drexler (2025), "The Resource Frame", read

Carries further [THEORY-2561](THEORY-2561.md), the resource frame Krier cites (Drexler 2025c), now read. Krier's account adds the economics (Coase, general-purpose technologies) and the ecosystem; the selection argument and the conditional reading of instrumental convergence are already Drexler's. The wording is the assistant's (Claude, in this session).

<!-- pattern-ok-file: retired-citations THEORY-2561 — Proposed or Deferred; the Drexler reading and the entries this note names -->
