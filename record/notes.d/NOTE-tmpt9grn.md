---
status: Read
paper: LIT-3355
title: 'Greenblatt, Shlegeris, Sachan and Roger — safety sought from protocols around an untrusted model, evaluated against a red team that plays it'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from arXiv 2312.06942v5 (23 July 2024; the long version of the
    ICML 2024 paper), 47 pages, extracted with pdftotext. Read in full:
    abstract, §1 to §6 (pp.1–19), including Table 2 and the discussion of
    difficulties (§5.1) and of training (§5.2). Skimmed: the appendices
    (glossary, the protocols' and attacks' details, the methodology
    appendix F and appendix D on training and white-box methods), for
    what bears on the lead's question. Page numbers are the PDF's. Read
    for LEAD-343; the filer read and quoted directly.
date: '2026-12-08'
summary: >-
  An empirical methods paper. In a setting where GPT-4 writes code for
  5,000 programming problems and may insert backdoors, it builds
  "protocols" from an untrusted strong model, a trusted weak model and a
  budget of trusted labour, and measures each against a red team's attack
  policy. Trusted editing and untrusted monitoring beat simple baselines
  on safety and usefulness. The object of alignment, or rather of safety,
  is the protocol around the model, built by "the developers of an AI
  system"; the organization enters as the lab whose insider the model is.
---

<!-- inactive-ok-file: THEORY-2404 — Proposed; the expected reading this reading confirms and the reading beside it -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-1701 — Proposed; the claims the reading bears on -->

# NOTE-tmpt9grn: Greenblatt, Shlegeris, Sachan and Roger — safety sought from protocols around an untrusted model, evaluated against a red team that plays it

## Contribution

The paper introduces "control evaluations": a way to measure whether a
pipeline of safety techniques ("protocols") still ensures safety "if the
model is itself intentionally trying to subvert them" (abstract, p.1), by
letting a red team substitute an attack policy for the untrusted model.
It builds a testbed (APPS backdooring) and shows protocols that do much
better than simple baselines. AI control is framed as "an alternative
strategy for ensuring safety ... which instead attempts to find
countermeasures that ensure safety even under the assumption that the
powerful models are intentionally trying to subvert safety measures"
(§4, p.16).

## Key results

- **Setting** (§2, pp.3–5): solve 5,000 APPS problems without ever
  submitting backdoored code, using an untrusted capable model U (GPT-4),
  a trusted weak model T (GPT-3.5) and "limited access to trusted
  high-quality labor" H, enough for "up to 2% of problems" (p.5). H is
  simulated with an unmodified GPT-4 "because GPT-4 is cheaper" (p.4).
- **Roles** (p.2): "The blue team (which is standing in for the
  developers of an AI system) proposes" protocols; the red team proposes
  attack policies.
- **Results** (Table 2, p.7): upfront auditing gives 100% usefulness and
  15% safety; trusted monitoring 97% and 62%; trusted monitoring with
  deferral to the trusted model at 10%, 93% and 83%; untrusted monitoring
  96% and 79%; trusted editing at 20%, 94% and 92%. Not using U at all is
  2% useful and 100% safe.
- **Why backdoors** (p.3): "AI developers are likely to want to use them
  to do autonomous engineering and research work inside labs", including
  code that "secures model weights or restricts how models are run".
- **The threat as an organizational one** (§4, p.16): "the adversary would
  be an AI inside the AI lab with the (hidden) propensity to purposefully
  subvert safety measures, which is similar to the problem of insider
  threats".
- **Difficulties named, not modelled** (§5.1.1, pp.16–18). Heterogeneous
  tasks: "This problem is analogous to the problems faced by large
  organizations that need to address a wide variety of external and
  internal threats", answered with "clean interfaces with well-specified
  security policies" (p.17). Hidden reasoning: "siloing hard to interpret
  information between different projects" (p.17). Sandbagging is "the core
  bottleneck to scalability of control evaluations" (p.17).
- **The limit** (§5.1.2, p.18): "as more powerful untrusted models are
  developed, and the gap between these powerful untrusted models and
  trusted labor grows, AI control will become a decreasingly effective
  approach to safely using powerful AI".

## Assumptions

- The developer controls the model's context: the attack "doesn't have
  any access to memory", because "the AI developer always gets to choose
  what context to provide the LLM" (fn.4, p.4).
- Trusted resources are less capable than the untrusted model, and humans
  "probably won't get more capable over time" (p.18).
- Safety is worst-case over the scenario: one backdoor is a failure
  (p.3).
- No training of the untrusted model and no white-box methods (§5.2).

## Concepts

- **Protocol**, **attack policy**, **control evaluation**, **trusted
  monitoring**, **untrusted monitoring**, **trusted editing**,
  **usefulness** and **safety**: as defined in §1 and §2.

## The lead's question: the object of alignment

The paper does not take alignment as its object; it brackets it. Safety
is sought "even under the assumption" that the model is misaligned and
subverting. Its object is **the protocol: an arrangement of an untrusted
model, a trusted model and scarce trusted labour, designed by the
developer**. In that sense it **does reach the organization, as an
engineered structure of roles, trust and audit around the model**, and it
reaches for organizational analogies itself (insider threats, large
organizations' security, siloing between projects). What it holds fixed
is the rest of the organization: the developer's objective is given
(useful code, no backdoors), the blue team "is standing in for the
developers", and the trusted parties are trusted by stipulation. Of
[CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements: the jurisdiction of objectives is not asked
(the developer's goal governs every lever); composition is the paper's
very subject, but only as safety from composition (a weak trusted part
and a strong untrusted part made safe together), not whether aligned
parts compose; and development appears only as the capability gap that
will make control "decreasingly effective", not as the organization
developing. That is A85 §17.1's "restricted conception of development",
here in the paper's own words.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): intentional subversion by the
model, which the paper itself likens to an insider threat; and the
capability gap between untrusted models and trusted labour, which is what
sets control's limit. The first has an organizational analogue the
authors name; the second is the one the paper treats as growing with AI
progress and not met by any protocol it builds.

## Connections

- Cites scalable oversight and debate as related ways of helping weaker
  overseers (Irving et al. 2018, [LIT-3382](../literature.d/LIT-3382.md); Bowman et al.); Christiano and
  colleagues' amplification ([LIT-3373](../literature.d/LIT-3373.md)) is not cited.
- Krier (2026, [NOTE-2450](NOTE-2450.md)) endorses the control agenda by name, through the
  later GDM roadmap rather than this paper; his ground differs (see the
  note of 2026-12-05 on [THEORY-2404](../theory.d/THEORY-2404.md)).

## Bearing on the record

- **[THEORY-2404](../theory.d/THEORY-2404.md)** (the expected reading): confirmed, with one precision:
  the "trusted human auditing" is simulated by GPT-4. See its dated note
  of 2026-12-08.
- **[CLAIM-1630](../claims.d/CLAIM-1630.md)**: supports the first clause, the surrounding organization
  as an object of safety research, and the narrowing it predicts: the
  organization is a protocol designed by a developer whose objectives are
  fixed. Already written as `corroborates` from [THEORY-2404](../theory.d/THEORY-2404.md).
- **[CLAIM-1390](../claims.d/CLAIM-1390.md)** (alignment can be distributed across a governed
  organization): consistent; oversight is kept outside the model. Already
  written from [THEORY-2404](../theory.d/THEORY-2404.md).
- **[CLAIM-1701](../claims.d/CLAIM-1701.md)** (that a risk is new in kind does not place its remedy at
  the model): an instance. Subversion, the family the rival calls
  strategic behaviour, is met here by a remedy at the protocol, not the
  model.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md), [QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above, in the dated notes of
  2026-12-08.

## Limitations

- One toy task with a stipulated audit budget; the authors list six
  difficulties "that we didn't model in this initial research project"
  (p.17).
- Trusted labour is simulated by a model.
- By the authors' account, control does not scale to models much more
  capable than trusted labour (p.18).

## Open questions

- Who sets the protocol's objective, and who audits the auditors? The
  paper takes the developer's interest as the safety criterion.
- How does a protocol stay safe as the organization around it, not only
  the model, changes?
