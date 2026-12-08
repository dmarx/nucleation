---
status: Read
paper: LIT-3375
title: 'Hadfield-Menell and Hadfield — reward misspecification as incomplete contracting, completed for humans by external normative structure'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from arXiv 1804.04268v1 (12 April 2018), 16 pages with
    references, extracted with pdftotext: §1 to §6, Table 1, Figure 1's
    caption. The AIES 2019 proceedings version (the DOI on the LIT) was
    not compared; the record's reading is of the arXiv preprint. Page
    numbers are the PDF's. Read for LEAD-343; the filer read and quoted
    directly.
date: '2026-12-08'
summary: >-
  A position paper drawing on law and economics. It maps the reasons
  contracts are incomplete onto the reasons rewards are misspecified,
  calls misspecification "routine, predictable, and largely
  unavoidable", draws lessons from property and control rights,
  multi-tasking, signalling and renegotiation, and argues that, as human
  contracts are completed by courts, culture and norms, robust alignment
  needs AI that can read and respond to "external normative structure".
  It is the reading nearest the record's thesis: alignment is "also the
  fundamental challenge of organizing human economic interaction".
---

<!-- inactive-ok-file: THEORY-2403 THEORY-2548 — Proposed; the expected reading this reading confirms and the reading beside it -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-1664 CLAIM-728 CLAIM-1398 — Proposed; the claims the reading bears on -->

# NOTE-tmp1rot6: Hadfield-Menell and Hadfield — reward misspecification as incomplete contracting, completed for humans by external normative structure

## Contribution

The paper imports the economics and law of incomplete contracting into AI
alignment. Its "principal observation": "reward misspecification is not
an accident; it is routine, predictable, and largely unavoidable" (§3,
p.5). Its "most important claim": "aligning robots with humans will
inevitably require building the technical tools to allow AI to do what
human agents do naturally: import into their assessment of rewards the
costs associated with taking actions tagged as wrongful by human
communities" (§6, p.12).

## Key results

- **The analogue** (§1, pp.1–2): "Although the AI alignment problem is
  relatively new for computer scientists, it has a clear analogue in the
  human principal-agent problem long studied by economists and legal
  scholars."
- **Alignment as economics' core problem** (§2, pp.2–3): "The challenge of
  aligning the interests of one actor with others' is at the core of
  modern economic theory"; complete competitive markets are "a form of
  alignment"; "any coherent social welfare function requires collective
  judgments to be made about what values to pursue ... and so there is
  inevitable 'misalignment' with the values of some humans". Alignment
  problems include fairness and bias, corrigibility, and preference
  aggregation over many humans, "the basic alignment problem addressed by
  the fundamental theorems of welfare economics" (p.3).
- **Table 1** (p.5): bounded rationality, costly drafting,
  non-contractibility, planned renegotiation, planned completion by a third
  party and strategic behaviour, each paired with a reason rewards are
  misspecified.
- **Weakly strategic AI** (§4, p.6): an AI and its designer "share, in
  principle, the same goal", but "once an AI has been initialized with a
  particular reward function and training ... begun, the potential for a
  conflict of interest and thus strategic behavior arises", in "any
  routine setting in which there is a divergence".
- **Property rights** (§4.1.1, p.6): "someone has to be given authority to
  decide what happens when a contract does not". "'Selling the firm to the
  agent' is the equivalent of endowing a robot with the true human utility
  function"; and "Google as a corporation (also an artificial agent) cares
  about those values through the mechanisms not only of the ethics of its
  employees and shareholders, but also through the operational impact that
  transgression has on consumers, investors, advertisers, and employees".
- **Multi-tasking** (§4.1.2, p.7): Holmström and Milgrom's lesson that
  rewarding the measurable task degrades the unmeasurable; "task
  components may not be modular, capable of optimization separately or
  sequentially".
- **Control rights** (§4.2.1, pp.7–8): Aghion and Tirole's formal against
  real authority, applied to human oversight of a strongly strategic AI.
- **External normative structure** (§5, pp.9–11): "alignment problems
  cannot be solved without support from external normative structure"
  (p.9); "We conjecture that any robust solution to the AI alignment
  problem will also require the recruitment of normative resources
  external to the reward structure designed for any particular
  application" (p.11); but "We do not mean by this embedding into the AI
  the particular norms and values of a human community. We think this is
  as impossible a task as writing a complete contract" (p.11). Learning a
  community's normative structure "is a distinct research program to
  building AI that can learn human preferences": its unit of analysis "is
  an aggregate: the equilibrium or otherwise durable patterns of behavior
  in a group" (p.12).
- **Conclusion** (§6, p.12): the alignment of AI agents "is also the
  fundamental challenge of organizing human economic interaction in an
  economy built on specialization and the division of labor".

## Assumptions

- The principal-agent frame: a designer (principal) and an AI (agent),
  with "relevant humans (the designer, the user, others affected by the
  agent's behavior)" (p.1) as those whose values the reward should
  reflect.
- A human community with an effective normative social order exists for
  the AI to read (§5).
- Strongly strategic AI is speculative: "we don't know how (or if) such
  systems will evolve" (p.7).

## Concepts

- **Incomplete contract**, **implied terms**, **relational contract**.
- **Weakly** and **strongly strategic AI** (p.6).
- **Normative social order** (Hadfield and Weingast), a community's
  classifications backed by coordinated third-party punishment (p.11).

## The lead's question: the object of alignment

The object is **the AI agent's reward as an incomplete contract with its
designer, and the agent's capacity to complete it from a community's
normative order**. Of the works read for the lead, this one **reaches the
organization furthest in its framing**: alignment is "the fundamental
challenge of organizing human economic interaction"; the firm is a
productive asset whose ownership allocates authority "when a contract does
not"; a corporation is "also an artificial agent" aligned through
employees, shareholders and markets; and control rights, multi-tasking
and renegotiation are the organization's own tools. But the organization
is a **source of analogies and of norms for the agent**, not the object
aligned. The remedy is placed in the model ("building the technical tools
to allow AI to do what human agents do naturally"), with the community's
normative order as a resource it reads. As [THEORY-2403](../theory.d/THEORY-2403.md) already says, the
account "keeps the model as the agent to be completed".

Of [CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements: **jurisdiction** is reached through
property and control rights ("someone has to be given authority to decide
what happens when a contract does not"), but as a design lever on the
agent's reward, not as which objectives may govern which levers in an
organization; **composition** appears in the multi-tasking result, that
"task components may not be modular", within one agent's reward; and
**development** in renegotiation and planned completion over time, again
for one contract. The paper treats none of the three as an organization's
problem to maintain. It names the question it leaves: "whether we will
also need to build specialized legal institutions and processes adapted to
performing the function of resolving ambiguity for robots" (p.11), which
Hadfield, Trivedi and Hadfield-Menell (2026, [NOTE-tmp5tvoh](NOTE-tmp5tvoh.md)) take up.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): none, explicitly. The paper's
thesis is that misalignment is the old principal-agent problem; even the
strategic behaviour of "strongly strategic" AI is read through hold-up,
signalling and renegotiation. What it marks as harder for AI is the lack
of the "cognitive architecture" by which humans read and internalize
normative judgment (pp.11–12), and that the external penalties of human
contracting "seem difficult to transpose to the AI context" (p.12).

## Connections

- Hadfield-Menell et al. (2016, [NOTE-tmpzpzs5](NOTE-tmpzpzs5.md)), by the first author,
  called the AI case the principal-agent problem without the agent's own
  desires; this paper says the conflict of interest arises as soon as the
  reward is set.
- Krier (2026, [THEORY-2548](../theory.d/THEORY-2548.md)) cites it for the diagnosis and places the
  remedy in limiting authority around the model; see the note of
  2026-12-05 on [THEORY-2403](../theory.d/THEORY-2403.md).
- Its law-and-economics sources are the record's: Grossman and Hart
  ([LIT-2745](../literature.d/LIT-2745.md)), Hart ([LIT-2776](../literature.d/LIT-2776.md)), Hart and Moore.

## Bearing on the record

- **[THEORY-2403](../theory.d/THEORY-2403.md)** (the expected reading): confirmed; see its dated note
  of 2026-12-08.
- **[CLAIM-1664](../claims.d/CLAIM-1664.md)** (so-called alignment is an organizational problem that
  precedes AI): convergence, not provenance (the lead's step 4). The
  paper's conclusion states the first clause in its own words; the
  `corroborates` edge from [THEORY-2403](../theory.d/THEORY-2403.md) stands, and a dated note records
  the quote. The second clause, that locating alignment in the model
  misframes it, the paper does not hold: its remedy is in the model.
- **[CLAIM-728](../claims.d/CLAIM-728.md)** (residual control leaves terms at discretion): a parallel
  from the same sources, no edge. §4.1.1 states the residual-control
  premise ("someone has to be given authority to decide what happens when
  a contract does not") and uses it to design rewards, not to say where
  discretion falls.
- **[CLAIM-1398](../claims.d/CLAIM-1398.md)** (which objectives may steer which levers): close. The
  property-rights section asks which party's reward should govern an
  asset's uncontracted decisions; the paper applies it to how widely to
  reward an AI ("should the AI also be rewarded for the size of the
  network, ad revenues ...?", p.6), the reverse direction of the owner's
  concern. A parallel, no edge.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md), [CLAIM-1630](../claims.d/CLAIM-1630.md), [QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above, in the
  dated notes of 2026-12-08.

## Limitations

- A programme, not a result: no model is built, and the section on
  strongly strategic AI is "more speculative" (p.7).
- The read text is the 2018 preprint; the 2019 proceedings version may
  differ.

## Open questions

- Who builds and governs the institutions that would complete an AI's
  contract? The paper leaves it "for another day" (p.11).
