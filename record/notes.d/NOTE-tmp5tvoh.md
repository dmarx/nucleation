---
status: Read
paper: LIT-3384
title: 'Hadfield, Trivedi and Hadfield-Menell — AI agents aligned by participating in a dynamic democratic normative order, with normative competence and digital classification institutions'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from the Knight First Amendment Institute's page, the
    publisher's own (the url on the LIT redirects to
    knightcolumbia.org/research/building-ai-for-the-democratic-matrix-...),
    fetched 2026-12-08 as HTML and reduced to text (about 12,900 words with
    references): §1 to §6, footnotes, and the references. The formal
    expressions of §5.2 (the BAMDP, ε-competence and sanction regret) are
    images or markup the text conversion drops; their prose definitions
    were read. The essay has no page numbers, so citations are by section.
    Read for LEAD-343; the filer read and quoted directly.
date: '2026-12-08'
summary: >-
  A research agenda. Drawing on Hadfield and Weingast's account of
  normative social order, it argues that encoding values, preferences,
  laws or norms in AI "will almost surely fail", because democracy is a
  dynamic order sustained by decentralized classification and punishment;
  AI agents must instead have "normative competence" (reading the
  normative state at inference time), be "normatively compliant", take
  part in third-party punishment, and be served by new digital
  classification institutions, chiefly democratically constituted "Model
  Specification Institutions". The object of alignment is the agent's
  participation in a society's evolving normative order.
---

<!-- inactive-ok-file: THEORY-tmp0z4r9 THEORY-2548 — Proposed or new; the reading this note files and the readings beside it -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-1398 CLAIM-1664 — Proposed; the claims the reading bears on -->

# NOTE-tmp5tvoh: Hadfield, Trivedi and Hadfield-Menell — AI agents aligned by participating in a dynamic democratic normative order, with normative competence and digital classification institutions

## Contribution

The essay turns the closing conjecture of Hadfield-Menell and Hadfield
(2018, [NOTE-tmp1rot6](NOTE-tmp1rot6.md)) into a research agenda for agentic AI. Its thesis
(§1): "Democracy is ultimately an alignment process", and "AI must be
aligned, not with individual preferences or laws and norms per se, but
equipped with the computational capacity to interpret and participate in
the complex processes that generate democracies as our shared normative
social order". It proposes two agent properties, normative competence and
normative compliance, and a class of institutions, digital classification
institutions, to support them.

## Key results

- **Against encoding** (§1): current approaches (democratic inputs,
  Constitutional AI, pluralistic aggregation, law-following AI)
  "implicitly assume that democratic values can be exhaustively elicited
  and encoded as static parameters"; "Any effort, even democratically
  inspired ones, to elicit and encode human values, preferences, laws, or
  norms in AI systems will almost surely fail—and fail not only to be
  democratic, but more fundamentally to protect the stability of
  democracy."
- **Normative social order** (§2): "an equilibrium state in which a group
  of independent actors pursuing ordinary self-interested utility ... are
  incentivized and coordinated to take costly efforts to punish members of
  the group who engage in behaviors classified as punishable ... by a
  classification institution". The framework "makes no assumptions about
  the nature of the agents in a given society".
- **Stability and adaptation** (§2): "A thriving community balances
  stability and adaptation", and the value of legal order is that "a group
  can modify its classifications without disrupting its normative social
  order"; "the core of democracy is the capacity of the people acting as a
  collective to reshape their classification institutions or build
  entirely new ones".
- **Jurisdiction among groups** (§2): "each of us belongs to many
  different groups: households, schools, workplaces, religious groups ...
  Each of these can have its own classification institution, and we have
  classification institutions that govern the jurisdiction of these
  sub-groups."
- **Normative competence** (§3, §4): "the general capacity to read a
  dynamic normative environment and predict both its current content and
  its trajectory", modelled on Adam Smith's impartial spectator. An agent
  needs "the computational ability to read the normative state, a capacity
  for assessments at inference-time ... which cannot be pre-loaded in the
  agent" (§4).
- **Incompleteness twice over** (§4): contracts are incomplete
  (Hadfield-Menell and Hadfield 2019), and "those norms and laws are
  themselves incomplete", which is why classification institutions exist.
- **Agents in the economy** (§4): an agent passing Suleyman's "Modern
  Turing Test" (make $1 million from $100,000) contracts, hires, markets
  and complies; "it is in the daily transactions of life ... that much of
  the work of enacting democracy happens". AI agents should "not displace
  the power of 'the people' to determine the norms, laws, and values of
  their communities", and must take part in third-party punishment, or
  "the widespread substitution of AI partners for human partners will
  imply reduced incentives for human actors to comply".
- **The agenda** (§5): digital classification institutions (adapted
  certificate authorities, reputation networks, hash registries) and
  **Model Specification Institutions**, "democratically grounded entities
  tasked with managing the definitions and interpretations of normative
  standards", composed of "individuals selected by processes that are
  themselves determined by democratic procedures", not "selected by AI
  developers themselves" (§5.1.4). A retailers' trade association could
  set one up (§5.1.4). Formally (§5.2), competence is near-optimal value
  across a distribution of normative equilibria in a Bayes-adaptive MDP,
  and compliance is low "sanction regret"; the capabilities include
  "Principal-agent alignment. Distinguishing between intentional normative
  deviations (to contest a classification or norm) and unintended
  misalignment" (§5.2.2).
- **Conclusion** (§6): "for democracy to continue in the presence of large
  numbers of AI agents, even if built to engage in purely economic tasks,
  it will be critical that they possess the computational equivalent of an
  'impartial spectator' ... and digital analogs of our normative
  institutions".

## Assumptions

- Agents are rational maximizers, "not because it is an empirically
  accurate account" but because "any durable set of human arrangements
  must reasonably align with the promotion of individual welfare" (fn.1).
- Agentic AI will be deployed at scale in economic roles, on the
  developers' own forecasts (§4).
- A democratic normative order exists for agents to join; the essay is
  about preserving it.

## Concepts

- **Normative social order**, **classification institution**, **legal
  attributes** (Hadfield and Weingast).
- **Normative competence**: reading and predicting classification and
  punishment. **Normative compliance**: adhering to classifications "even
  if violations are unlikely to be punished" (§5.2).
- **Democratic matrix**: "the context and structure that nurtures life and
  development" (§1), from the Latin for womb.
- **Model Specification Institution (MSI)**, as above.

## The lead's question: the object of alignment

The object is **the agent's participation in a society's dynamic
normative order**, and with it **the institutions that make that order
legible to agents**. The essay is explicit that it is not the model's
values or preferences ("not with individual preferences or laws and norms
per se"). Of the works read for the lead, it **goes furthest towards the
organization**: institutions are half its agenda; it treats jurisdiction
among groups and their classification institutions; it makes stability
under change ("balances stability and adaptation") a condition of the
order; and it sees alignment as maintained by a population of agents
together ("a population of normatively competent AI agents give these
institutions power", §5.3).

Against [CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements:
- **Jurisdiction of objectives**: reached, at the level of society. Which
  community's classifications govern which domain, and who may set an
  agent's normative standards (democratically selected MSIs, not
  developers), are central. Which objectives may govern which levers
  inside the deploying organization is not asked; the retailer's
  instructions are given, and "Principal-agent alignment" is one
  capability among five.
- **Composition**: reached, as the equilibrium of many agents' punishment
  and compliance. Whether aligned agents compose into an aligned
  organization is not asked; the composition is society-wide.
- **Maintenance as the organization develops**: reached for the
  democratic order, which must adapt without losing stability, and which
  AI agents could destabilize. Not reached for the organization that
  builds or deploys the agent, which appears as a principal (the
  retailer), a trade association that may found an MSI, and the
  "companies pouring billions" whose forecasts the essay takes as given.

So the essay treats as central the three elements, transposed from the
organization to the democratic social order. The organization in which a
model's capabilities become consequential is the setting of its examples,
not its object.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): scale and substitution.
"hundreds of millions, billions, of AI agents" (§4) acting at a speed and
scale human institutions cannot classify for; and AI partners replacing
human ones in the decentralized punishment that sustains the order. Both
are institutional risks; the essay places their remedy partly outside the
model, in new institutions.

## Connections

- Takes up the question Hadfield-Menell and Hadfield (2018,
  [NOTE-tmp1rot6](NOTE-tmp1rot6.md)) left "for another day": institutions that resolve
  ambiguity for AI. The remedy moves from the model alone to the model
  and its institutions.
- Positions itself against Constitutional AI ([LIT-3365](../literature.d/LIT-3365.md)), Collective
  Constitutional AI ([LIT-3379](../literature.d/LIT-3379.md)), pluralistic and social-choice alignment
  and law-following AI.
- Compare Krier (2026, [THEORY-2548](../theory.d/THEORY-2548.md)): both place part of the remedy in
  institutions around agents; Krier limits authority, this essay makes
  agents participants in sanctioning.

## Bearing on the record

- **[THEORY-tmp0z4r9](../theory.d/THEORY-tmp0z4r9.md)** (filed from this reading): the essay's central
  account.
- **[CLAIM-1630](../claims.d/CLAIM-1630.md)**: the strongest support of the works read for its first
  clause, "research on normative competence and normative institutions";
  `corroborates` from [THEORY-tmp0z4r9](../theory.d/THEORY-tmp0z4r9.md). It also bears on the narrowing
  clause: the essay integrates development, but of the democratic order,
  not of the deploying organization.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md)**: the nearest of the works read to meeting its first
  defeater, which the ARG of this run takes up. Read strictly ("the
  organization in which a model's capabilities are exercised"), the
  defeater is not met; read loosely, as any organization of which AI is
  part, it is met for the democratic order.
- **[CLAIM-1664](../claims.d/CLAIM-1664.md)**: a parallel. "Democracy is ultimately an alignment
  process" makes alignment a property of a human order older than AI, as
  the claim's first clause does for organizations.
- **[CLAIM-1398](../claims.d/CLAIM-1398.md)**: a parallel. The essay asks who may set agents' normative
  standards, a question of jurisdiction, at the level of communities.
- **[QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above.

## Limitations

- An agenda: no system is built or evaluated; the formal definitions are
  sketched.
- Its forecasts of agent deployment are the developers' ("If we are to
  believe the companies pouring billions into building the agentic
  era").
- The deploying organization's own governance is not examined.

## Open questions

- How does an organization that deploys many normatively competent agents
  govern their objectives, and stay just as it develops? The essay's
  institutions sit between organizations, not inside them.
