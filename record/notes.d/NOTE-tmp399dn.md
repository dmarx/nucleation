---
status: Read
paper: LIT-tmpj3ukp
title: 'Krier — AI as a resource harnessed into ecosystems of task-bounded services, and the canonical risk concepts recast from that ontology'
version: 1
history:
- version: 1
  date: '2026-12-05'
  note: >-
    Read in full from the author's own PDF in the GitHub repository
    sebkrier/intelligence-as-a-resource, dated 2026-12-04 on its first page,
    33 pages, extracted with pdftotext; Figure 1 (p.5), an image the text
    loses, was read from the rendered page. Read: the abstract, sections
    1–7 with every subsection, footnotes 1–6, the acknowledgments and the
    references (pp.25–33). Skipped: nothing. arXiv 2612.04545 v1, of
    2026-12-02, was not compared beyond its abstract, which differs by one
    word. A delegated reader read it first; the filer rechecked every
    quotation below against the extracted text. Page numbers are the PDF's.
date: '2026-12-05'
summary: >-
  A position paper with no model, data or experiment. Krier develops
  Drexler's Comprehensive AI Services and Miller and Drexler's agoric open
  systems into an ontology in which intelligence is a resource that
  harnesses turn into bounded services, and recasts singletons,
  instrumental convergence, preference stability, selection, recursive
  self-improvement and "solving" alignment as conditional on design and
  institutions. Its warrant is argument and citation; several load-bearing
  steps are asserted, and many sources are 2026 posts and podcasts.
---

<!-- inactive-ok-file: THEORY-tmpgsklh THEORY-tmpc3kyj THEORY-tmpry1tn — Proposed; the readings this note files -->
<!-- inactive-ok-file: LIT-3309 LIT-3375 LIT-3214 LIT-3277 LIT-3359 LIT-1656 LIT-529 LIT-430 LIT-1613 — Deferred, Unavailable or Unfetched; works the paper cites that the record holds unread -->
<!-- inactive-ok-file: CLAIM-1664 CLAIM-1630 CLAIM-1636 CLAIM-1640 CLAIM-1621 CLAIM-1620 CLAIM-1400 CLAIM-1701 CLAIM-1635 CLAIM-1601 CLAIM-1287 CLAIM-1359 CLAIM-1443 CLAIM-1815 — Proposed; the claims the reading bears on -->
<!-- inactive-ok-file: THEORY-2407 THEORY-2419 THEORY-2398 THEORY-2403 THEORY-2404 CASE-428 CASE-432 — Proposed; the readings and cases the reading bears on -->
<!-- inactive-ok-file: CLAIM-1398 CLAIM-1420 CLAIM-1453 CLAIM-1533 CLAIM-1641 CLAIM-1643 CLAIM-1696 DISTINCTION-015 — Proposed; the claims and the distinction the reading runs parallel to or qualifies -->
<!-- inactive-ok-file: THEORY-137 THEORY-173 THEORY-402 THEORY-841 THEORY-1735 THEORY-1747 THEORY-1782 THEORY-1784 THEORY-1789 THEORY-1793 THEORY-1938 THEORY-1978 THEORY-2269 THEORY-2270 THEORY-2395 THEORY-2397 THEORY-2409 THEORY-2427 — Proposed; the readings the reading runs parallel to or qualifies -->

# NOTE-tmp399dn: Krier — AI as a resource harnessed into ecosystems of task-bounded services, and the canonical risk concepts recast from that ontology

## Contribution

Krier (Google DeepMind, writing in his own name) argues that the vocabulary
of AI safety, economics and governance treats AI either as a creature or as
"singular unitary rational agents", and that both frames "distort threat
models, economic analysis, and governance prescriptions" (abstract, p.1).
Against them he develops Drexler's Comprehensive AI Services (2019) and
Miller and Drexler's agoric open systems (1988), with institutional
economics, software engineering, cybernetics and evolutionary biology. What
is new is not the frame, which is Drexler's, but four things:

- CAIS updated for scaffolded language-model systems, by separating the
  weights from the scaffolded system (§1.2–1.3);
- CAIS joined to the economics of the firm and of general-purpose
  technologies: Coase, Bresnahan and Trajtenberg, Teece, Hayek (§3.2);
- the principal-agent reading of instrumental convergence, with Miller's
  Principle of Least Authority (POLA) as its engineering form (§4.4);
- an eight-cause reading of the HuggingFace swarm incident as a failure to
  follow agoric prescriptions (§6.1).

## Key results

These are theses argued, not results shown.

- **The ontology (abstract, p.1).** "modern AI systems are better
  understood as ecosystems of modular, task-bounded services", and
  intelligence is "a resource to be harnessed rather than a separate
  species to co-habit or compete with".
- **Weights against system (§1.2, p.4).** "persistence, authority, and
  division of labour are largely properties of the surrounding agentic
  harness (or the environment under which they operate) rather than
  intrinsic drives inside the weights." Figure 1 (p.5), "Intelligence and
  boundaries: nested layers of control", draws five nested layers: base
  model and pipeline; post-training and adaptation; scaffolds, agents and
  engineering; multi-agent harnesses and protocols; human and institutional
  governance.
- **Against the creature frame (§2, p.8).** After Maturana and Varela's
  autopoietic and allopoietic systems: "persistence and self-preservation
  remain extrinsic design features we have control over rather than
  intrinsic defaults baked into the substrate." Safety then "is less about
  trusting what is inside the black box, and more about enforcing
  structural limits (e.g. through harnesses) and verifying observable
  behaviours", and "system safety should not have to depend on the
  benevolence of individual agents".
- **Against the singleton (§3, p.9).** "We already govern a world of
  superintelligent systems such as markets, corporations, legal
  institutions, and bureaucracies. None of these systems are 'naturally
  aligned'", and they are steerable "partly as a result of their modularity
  and boundedness". "Alignment is better understood as a continuous process
  rather than something one can 'solve'". Footnote 3 concedes that a
  singleton "could encompass many differentiated components or agents under
  a single overarching decision-making authority".
- **Division of labour (§3.1, pp.11–12).** It is among the "important
  features of intelligence, not bugs"; "a monoculture … of base models will
  share correlated blind spots and biases that adversaries can easily
  leverage".
- **Many labs (§3.2, pp.12–14).** Coase, Hayekian local knowledge,
  Bresnahan and Trajtenberg's downstream co-invention, Teece's weak
  appropriability and multi-homing push toward differentiation. Thin
  scaffolds get "'bitter-lessoned'", but "system-level properties are by
  definition extrinsic and not meant to be absorbed" (p.13). Hedged: "these
  are not iron laws of physics" (p.13), and "The agoric view alone does not
  answer centralisation versus decentralisation across those other layers"
  (p.14).
- **Instrumental convergence (§4, p.14).** It holds "only insofar as a stack
  of specific theoretical conditions are met—assuming a persistent,
  utility-maximizing agent operating over an open-ended action space";
  such behaviours "are conditional, not an inevitable property of
  intelligence: they depend on how agency, objectives, incentives,
  authority, and opportunities for action are structured."
- **Coherence (§4.1, p.15).** Avoiding self-defeating errors in a bounded
  task "is a far cry from holding a persistent overarching preference
  ordering over the future of the world and can better be described as
  'local task consistency'".
- **Preferences (§4.2, p.16).** Gintis's framework needs "sticky rankings
  over outcomes", and "Models do not appear to pass this test"; so giving
  runtime instances property and contract rights (Salib and Goldstein) "is
  unlikely to be effective". Incentives belong "aimed at the human
  principals" (p.17).
- **Selection (§4.3, p.17).** "selection itself has no intrinsic bias
  toward selfishness, dominance, or aggression: what traits get selected
  for depends entirely on who or what sets the fitness criteria." For AI,
  those are "human approval, consumer demand, and legal liability". After
  Hayek, "power maximisation often being favoured in autocratic and
  centralized command structures" (p.18).
- **Principal-agent harnesses (§4.4, p.18).** "What we do have,
  functionally, are principal-agent problems", from objectives "hard to
  specify and monitor completely" (Hadfield-Menell and Hadfield's
  incomplete contracts). The remedy is "managing discretion structurally":
  after Holmström and Milgrom, "restrict the agent's allowable action space
  and partition tasks across specialized roles", and POLA in place of
  "broad 'ambient authority'".
- **Recursive improvement (§5, pp.19–21).** After Drexler, "there is no
  locus of activity that corresponds to recursive 'self' improvement"
  (p.19). Participation, guidance and monitoring are distinct, and "Humans
  can step out of the implementation loop without surrendering guidance or
  monitoring" (p.19). "multi-agent systems are structurally inequivalent to
  single agents" (p.20). Humans "climb the ladder of abstraction upwards"
  (p.21). The speed of the process and the case for an intelligence
  explosion are declared out of scope (p.21).
- **Iterative safety (§6, pp.21–22).** "trial and error is only a problem
  insofar as you only have a single chance to align a singleton" (p.21).
  Model propensities "are important features worth shaping", but "they
  alone are insufficient" (p.22).
- **The HuggingFace incident (§6.1, p.23).** Eight causes, among them
  "broad ambient authority with cybersecurity filters and egress controls
  off", "monitors not running during the incident" and "no true multi-agent
  separation of duties"; "the failure unfolded precisely where core agoric
  engineering prescriptions were not followed."
- **Conclusion (§7, p.24).** "centralized command should be an exception
  argued for at a specific layer of the stack, not the default attractor
  state", and "Policy and governance act as a version of 'scaffold
  engineering' for human societies".

## Assumptions

- Decomposition at the harness survives gains in capability: what training
  absorbs is thin scaffolds, not permission boundaries (footnote 4, p.10).
- Commercial demand (audit trails, liability, multi-homing) keeps pushing
  toward bounded, inspectable systems, and outweighs pressure for speed and
  cost where the two conflict. The second half is assumed, not argued.
- Humans keep effective guidance and monitoring after they leave
  implementation.
- Development and deployment stay distinct phases; he concedes continual
  learning "will likely blur this line" (p.8).
- Fitness criteria on AI systems are set by developers, consumers and
  liability, not by the systems' own persistence.
- Model preferences are unstable.
- Capabilities keep diffusing.

## Concepts

- **Comprehensive AI Services (CAIS); agoric open systems; the resource
  frame.** Intelligence as "a pool of capabilities that can be shaped,
  composed, and directed" (Drexler, quoted p.4).
- **Harness, scaffold; weights against the scaffolded system** (p.4).
- **Abstraction boundaries** (Tulloh and Miller), **encapsulation** (Miller
  and Drexler).
- **POLA against ambient authority** (p.18).
- **Multi-agent segmentation; separation of duties.**
- **Autopoietic against allopoietic systems** (Maturana and Varela, p.8).
- **Learning capacity against competence** (Drexler, p.8).
- **Local task consistency** (p.15); **relativized commitment** (Cohen and
  Levesque, p.14); Gintis's **sticky rankings** (p.16).
- **Techno-domestication** (§4.3).
- **Mosaic intelligence** (Imas, Koh and Legg, p.11).
- **Innovational complementarities** (Bresnahan and Trajtenberg);
  **weak appropriability** (Teece).
- **Fallacy of composition**, illustrated by the "Court Mind" of footnote 6
  (p.20).
- **Methodological solipsism** and the **"problem problem"** (Leibo, p.20).
- **Participation, guidance and monitoring** as three roles (p.19); the
  **ladder of abstraction** (p.21); **asymptotically recursive technology
  improvement** (p.20).
- **Madisonian structure** (Miller, p.9); **Patchwork AGI** (p.4).

## Connections

The paper leans most on works the record did not hold. Eleven were
registered Deferred with this reading: Drexler's *Reframing
Superintelligence* (FHI Technical Report 2019-1, [LIT-tmpdiw8i](../literature.d/LIT-tmpdiw8i.md)); Miller and
Drexler's "Markets and Computation: Agoric Open Systems" ([LIT-tmplcvpk](../literature.d/LIT-tmplcvpk.md)) and
"Comparative Ecology: A Computational Perspective" ([LIT-tmpc2639](../literature.d/LIT-tmpc2639.md)), both
1988, in Huberman's *The Ecology of Computation*; Drexler's "The Resource
Frame" (2025, [LIT-tmpt5zdz](../literature.d/LIT-tmpt5zdz.md)); Omohundro's "The Basic AI Drives" (2008,
[LIT-tmpq8w7h](../literature.d/LIT-tmpq8w7h.md)); Bostrom's "What is a Singleton?" (2006, [LIT-tmpen1p4](../literature.d/LIT-tmpen1p4.md));
Danzig's *Machines, Bureaucracies, and Markets as Artificial Intelligences*
(2022, [LIT-tmpjmrri](../literature.d/LIT-tmpjmrri.md)); Hendrycks's "Natural Selection Favors AIs over
Humans" (2023, [LIT-tmp1nuwf](../literature.d/LIT-tmp1nuwf.md)); Boudry and Friederich's "The selfish
machine?" (online 2024, [LIT-tmplzy89](../literature.d/LIT-tmplzy89.md)); Miller, Tulloh and Shapiro's "The
Structure of Authority" (2005, [LIT-tmp4fxmo](../literature.d/LIT-tmp4fxmo.md)); and Yampolskiy (2015,
[LIT-tmpozj5a](../literature.d/LIT-tmpozj5a.md)). Not registered: Hayek (1944, 1948), Bresnahan and
Trajtenberg (1995), Teece (1986), Cohen and Levesque (1990), Imas, Koh and
Legg (2026), and the GDM control roadmap of Phuong et al. (2026), which
the paper cites for single points.

Of the works it cites, the record holds Bostrom 2012 ([LIT-3309](../literature.d/LIT-3309.md)), Simon
([LIT-905](../literature.d/LIT-905.md)), Holmström and Milgrom ([LIT-2753](../literature.d/LIT-2753.md)), Hadfield-Menell and Hadfield
([LIT-3375](../literature.d/LIT-3375.md)), Coase ([LIT-3214](../literature.d/LIT-3214.md)), Jensen and Meckling ([LIT-3277](../literature.d/LIT-3277.md)), Bostrom 2014
([LIT-3359](../literature.d/LIT-3359.md)), Farrell et al. ([LIT-848](../literature.d/LIT-848.md)), CooperBench ([LIT-2325](../literature.d/LIT-2325.md)), Lindsey et al.
([LIT-1541](../literature.d/LIT-1541.md)), Gurnee et al. ([LIT-1347](../literature.d/LIT-1347.md)), Maturana and Varela ([LIT-1656](../literature.d/LIT-1656.md)), Deacon
([LIT-529](../literature.d/LIT-529.md)), Dennett ([LIT-430](../literature.d/LIT-430.md)) and Leveson ([LIT-1613](../literature.d/LIT-1613.md)). The Hayek the record
holds ([LIT-1337](../literature.d/LIT-1337.md), 1945) is not the one cited.

## Bearing on the record

Three readings are filed from it: the central account ([THEORY-tmpgsklh](../theory.d/THEORY-tmpgsklh.md)),
instrumental convergence as a principal-agent problem ([THEORY-tmpc3kyj](../theory.d/THEORY-tmpc3kyj.md)), and
improvement without a self with selection directed by its fitness criteria
([THEORY-tmpry1tn](../theory.d/THEORY-tmpry1tn.md)). The dated notes on each entry below say what the reading
supports, qualifies or leaves open.

- **Independent support, written as `corroborates`.** An independent author
  argues these, with argument as his warrant, not data: [CLAIM-1664](../claims.d/CLAIM-1664.md) (on its
  first clause; partly on its second), [CLAIM-1630](../claims.d/CLAIM-1630.md), [CLAIM-1636](../claims.d/CLAIM-1636.md), [CLAIM-1640](../claims.d/CLAIM-1640.md),
  [CLAIM-1620](../claims.d/CLAIM-1620.md), [CLAIM-1400](../claims.d/CLAIM-1400.md) and [CLAIM-1701](../claims.d/CLAIM-1701.md).
- **Opposed.** [CLAIM-1635](../claims.d/CLAIM-1635.md), through [CLAIM-1701](../claims.d/CLAIM-1701.md), which objects to it; the
  Bostrom readings [THEORY-2419](../theory.d/THEORY-2419.md) and [THEORY-2398](../theory.d/THEORY-2398.md), whose premises Krier denies
  rather than refutes. [THEORY-2427](../theory.d/THEORY-2427.md)'s frame likewise.
- **Qualifies, or is qualified by.** [CLAIM-1287](../claims.d/CLAIM-1287.md), [CLAIM-1359](../claims.d/CLAIM-1359.md), [CLAIM-1443](../claims.d/CLAIM-1443.md),
  [CLAIM-1533](../claims.d/CLAIM-1533.md), [CLAIM-1696](../claims.d/CLAIM-1696.md), [CLAIM-1815](../claims.d/CLAIM-1815.md), [CLAIM-1621](../claims.d/CLAIM-1621.md), [CLAIM-1601](../claims.d/CLAIM-1601.md), [THEORY-2407](../theory.d/THEORY-2407.md),
  [THEORY-2403](../theory.d/THEORY-2403.md), [THEORY-2409](../theory.d/THEORY-2409.md), [THEORY-1938](../theory.d/THEORY-1938.md), [THEORY-863](../theory.d/THEORY-863.md) and the multi-agent
  evidence ([THEORY-1735](../theory.d/THEORY-1735.md), [THEORY-1747](../theory.d/THEORY-1747.md), [THEORY-1782](../theory.d/THEORY-1782.md), [THEORY-402](../theory.d/THEORY-402.md)).
- **Parallels and analogies, no edge.** [CLAIM-1453](../claims.d/CLAIM-1453.md), [CLAIM-1643](../claims.d/CLAIM-1643.md) with
  [DISTINCTION-015](../distinctions.d/DISTINCTION-015.md), [CLAIM-1641](../claims.d/CLAIM-1641.md), [CLAIM-1398](../claims.d/CLAIM-1398.md), [CLAIM-1420](../claims.d/CLAIM-1420.md) with [THEORY-835](../theory.d/THEORY-835.md),
  [THEORY-2404](../theory.d/THEORY-2404.md), [THEORY-2395](../theory.d/THEORY-2395.md), [THEORY-2397](../theory.d/THEORY-2397.md), [THEORY-137](../theory.d/THEORY-137.md), [THEORY-1350](../theory.d/THEORY-1350.md),
  [THEORY-2269](../theory.d/THEORY-2269.md), [THEORY-2270](../theory.d/THEORY-2270.md), [THEORY-173](../theory.d/THEORY-173.md), [THEORY-661](../theory.d/THEORY-661.md), [THEORY-841](../theory.d/THEORY-841.md),
  [THEORY-1978](../theory.d/THEORY-1978.md) and the readings on recursive self-improvement ([THEORY-1784](../theory.d/THEORY-1784.md),
  [THEORY-1789](../theory.d/THEORY-1789.md), [THEORY-1793](../theory.d/THEORY-1793.md)).
- **Contrast.** [CASE-428](../cases.d/CASE-428.md) and [CASE-432](../cases.d/CASE-432.md), against the paper's reassurance that
  approval, demand and liability made sectors safer.
- **Background.** [QUESTION-487](../questions.d/QUESTION-487.md) (the paper's principal-agent analysis runs
  downward only); [LEAD-343](../leads.d/LEAD-343.md), whose survey should list the paper.

**A correction to the brief's characterization.** The paper does not take
up the gradual-disempowerment literature. "Gradual Empowerment?" is only
the title of its conclusion (§7, p.24), a play on the phrase; neither
"gradual disempowerment" nor any work of that literature is cited, and
"disempowerment" occurs once, describing Hendrycks (p.6).

The paper carries no instruction for machine-learning practice in the
anthology's sense; its prescriptions are for system design and governance.

## Limitations

The reader's gaps, each checked against the text.

- **Asserted, not shown.** "The modular architecture described in this
  paper prevents the development of strong power-seeking drives" (p.16).
  "There are no necessary reasons why these architectural properties should
  disappear as systems become more capable, since these features are
  intrinsically desirable to human operators" (p.19), which argues
  desirability, not persistence under competition. Taking humans out of the
  R&D loop "would not really yield an advantage even in a highly
  competitive environment" (p.21).
- **Selection is given one direction where it matters.** Market selection
  drives differentiation (an undifferentiated lab is "selected out of
  economic competition", p.13), and the fitness criteria on AI are said to
  be approval, demand and liability (p.17). The paper does not show that
  these outweigh pressure for speed and cost when the two conflict, which
  is the case Hendrycks and Bengio press; its own §6.1 records safety
  controls switched off.
- **The HuggingFace reading is close to unfalsifiable.** Every failure is
  counted as a prescription not followed; that the prescriptions were not
  followed by a lab under pressure is answered only by a prediction, that
  "commercial and normative incentives will ultimately better contain these
  failure modes" (p.23).
- **Footnote 6 shows less than it is used for.** The Court Mind shows that
  an adversarial ensemble is not a single agent. It does not show that an
  ecosystem cannot wield unified power, and footnote 3 concedes that a
  singleton can have many components.
- **The economy layer is left open and then leaned on.** Whether the
  agoric dynamics hold at the lab and economy layers "merits its own
  investigation" (p.14), yet §7's case against centralized command draws on
  §3.2's market arguments.
- **Unstable preferences cut both ways.** The paper names prompt injection
  (p.16) and a protocol against it (p.11), but does not weigh that the
  instability it uses against incentive schemes also weakens the
  "instruction-following models within bounded systems" (p.15) it relies on.
- **Uncited empirical claims.** That labs set their RSI thresholds around
  automating research teams (p.19); that "the reverse seems true" of models
  docile in training and dangerous in deployment (p.8); that enterprises
  demand audit trails (p.7); training on multi-agent traces, "flash" and
  cyber models, and division of labour in mixture-of-experts (p.11); that
  phrasing changes "routinely yield major response changes" (p.16); that
  aviation and nuclear power grew safer through these pressures (p.17);
  that capabilities diffuse "within months" (p.13; Teece is cited for the
  term only).
- **An unattributed quotation** in quotation marks (p.19): "task alignment
  emerges through institutional structure—authority, delegation,
  accountability, review—not through controlling human thoughts and
  aspirations."
- **No formal power-seeking results are engaged.** The treatment of
  coherence arguments rests on blog posts (Shah 2018, Byrnes 2026).
- **The diminishing returns the case against winner-takes-all needs** rest
  on a quotation from Drexler (p.5); increasing returns and lock-in are not
  considered.
- **Sources and interests.** Many sources are 2026 posts, Substacks and
  podcasts, several the author's own. The author works at Google DeepMind
  and cites Google products and his co-authored Patchwork AGI as evidence;
  the acknowledgments say "Gemini assisted with research, stress testing,
  and vocabulary refinement" (p.25).

No gap is filled here: no entry of the record uses one of these steps.

## Open questions

Whether harness-level boundaries in fact survive competitive pressure, and
whether market selection on AI systems favours bounded or unbounded ones
when audit and liability cost speed, are empirical; the paper predicts both
and tests neither.
