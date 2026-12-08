---
status: Read
paper: LIT-3368
title: 'Gabriel — the goal of alignment distinguished from instructions to values, and the choice of principles made a political question of fairness under pluralism'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from arXiv 2001.09768, which is the published Minds and
    Machines article (DOI header, CC BY 4.0 licence), 27 pages,
    extracted with pdftotext: abstract, §1 to §5, all 21 footnotes and the
    acknowledgments. The extracted text carries no journal page numbers,
    so citations are by section and footnote. Read for LEAD-343; the filer
    read and quoted directly.
date: '2026-12-08'
summary: >-
  A philosophical paper. Gabriel argues that the technical and normative
  sides of alignment are not independent; distinguishes six goals of
  alignment (instructions, expressed intentions, revealed preferences,
  informed preferences, interest or well-being, and values) and favours a
  principle-based approach; and holds that the central task is to find
  fair principles that people with different moral views could endorse,
  by overlapping consensus, a veil of ignorance or democratic choice: "The
  problem of alignment is, in this sense, political not metaphysical."
---

<!-- inactive-ok-file: THEORY-2418 THEORY-2389 — Proposed; the expected reading this reading confirms and the expected reading of the later paper -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-1398 — Proposed; the claims the reading bears on -->

# NOTE-tmpxr1um: Gabriel — the goal of alignment distinguished from instructions to values, and the choice of principles made a political question of fairness under pluralism

## Contribution

The paper gives the normative half of alignment its first systematic map.
It defends three propositions (abstract): that "normative and technical
aspects of the AI alignment problem are interrelated"; that "There are
significant differences between AI that aligns with instructions,
intentions, revealed preferences, ideal preferences, interests and
values", so a principle-based approach that combines them is preferable;
and that "the central challenge for theorists is not to identify 'true'
moral principles for AI; rather, it is to identify fair principles for
alignment that receive reflective endorsement despite widespread
variation in people's moral beliefs".

## Key results

- **Against the "simple thesis"** (§2): that the technical problem can be
  solved so that "we can 'load' whatever system of principles or values
  that we like later on". RL makes consequentialist targets easier than
  rights and contractualist ones, so "the methods we use to build
  artificial agents may influence the kind of values or principles we are
  able encode". Indirect methods (IRL, imitation, evolution) do not avoid
  the normative question: "the fundamental normative question of what AI
  ought to be aligned with simply returns in different guises".
- **Six goals** (§3), each with its objection: instructions (literalism,
  Midas); expressed intentions (faulty or harmful intentions, and agents
  too fast for continuous direction); revealed preferences (degeneracy,
  harmful, other-regarding and adaptive preferences); informed preferences
  (still compatible with harmful ends); interest or well-being (needs
  trade-offs, a scope of who counts, and values beyond interest); and
  values, "the agent does what it morally ought to do, as defined by the
  individual or society". The section focuses "primarily on
  one-person-one-agent scenarios".
- **The two difficulties of a values approach** (end of §3): what
  principles, and "the individual or body of people who select the
  principles with which AI aligns. Given the range of possible principles,
  who has the right to make decisions about AI alignment and on what
  basis?"
- **Fair principles, not true ones** (§4): encoding a single moral
  doctrine "would ... involve imposing a set of values and judgments on
  other people who did not agree with them", and "For powerful
  technologies, this quest to encode the true morality could ultimately
  lead to forms of domination". Three routes: a global overlapping
  consensus, perhaps on human rights (§4.2); principles chosen behind a
  veil of ignorance (§4.3); and social choice, aggregative or democratic
  (§4.4).
- **Conclusion** (§5): "The problem of alignment is, in this sense,
  political not metaphysical." The process should be procedurally fair,
  concrete, "stable and robust", comprehensive and inclusive, and able to
  deal with "the possibility of widespread moral error", so "it would be a
  mistake to tether AI too closely to the morality of the present
  moment".

## Assumptions

- The aligned entity is "an artificial agent"; the paper mostly treats
  one person and one agent (§3), and the group case as the choice of
  principles for "AI" in general (§4).
- Political liberalism's starting point: people are "free and equal" and
  will continue to disagree reasonably (§4.1).

## Concepts

- **Minimalist and maximalist** value alignment (§1): tethering AI "to
  some plausible schema of human value and avoiding unsafe outcomes"
  against aligning it "with the correct or best scheme of human values on
  a society-wide or global basis".
- **The six goals**, as above; **overlapping consensus**, **veil of
  ignorance**, **aggregationist** and **democratic** approaches.

## The lead's question: the object of alignment

The paper's object is **the goal or principles an artificial agent is to
follow, and the legitimacy of choosing them**. It moves the question from
a principal's intent (instructions, intentions, preferences) to values,
and then from which values to **who has the right to choose them**. That
is the legitimacy of the objective in A85 §1's terms, made central.
**The organization is reached only in passing.** Three places: among the
archetypes behind the veil, "AI as a technology owned and operated by
corporations as a consumer service" (§4.3), with the remark that "just as
we would choose different principles to govern the behaviour of
individuals, corporations, states, and supranational entities, so too
would we choose different principles to govern the behaviour of different
forms of AI"; footnote 21, "Parallels can be drawn between this view of AI
and the structure of a corporation ... there may be lessons from this
domain that carry over to questions about the internal governance of AI";
and the observation that most AI ethics codes "came from corporations and
private industry" (§4.2), a problem for consensus. None makes the
organization that deploys AI an object of alignment.

Of [CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements: **the jurisdiction of objectives is
central**, in the form "who has the right to make decisions about AI
alignment and on what basis", though for AI as a whole, not for which
objectives may govern which levers inside an organization. Composition is
not treated. Development is touched: principles should be "stable over
time" and not tethered "to the morality of the present moment", and the
paper ends that "the development of different forms of AI is not
inevitable". So the paper holds the choice of principles open to
revision; it does not treat how an organization maintains them.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): the paper names reward hacking
and the evaluation of agents "whose cognitive abilities potentially
significantly exceed our own" (§1) as particular to powerful agents, and
"forms of domination" if one group's morality is encoded in a powerful
technology (§4). The last is an organizational and political risk the
paper itself places outside the model.

## Connections

- Gabriel and Keeling (2025, [LIT-3371](../literature.d/LIT-3371.md), unread) develops the third
  proposition into alignment as the fair treatment of claims; its expected
  reading is [THEORY-2389](../theory.d/THEORY-2389.md). This paper is the nearest read neighbour: it
  carries the move from fidelity to one party to fair principles chosen
  among parties, but not the paper's account of claims.
- Cites Hadfield-Menell and Hadfield (2018, [NOTE-tmp1rot6](NOTE-tmp1rot6.md)) for the point
  that grasping an intention may need "an understanding of the culture,
  institutions, and practices" behind it (§3), and Hadfield-Menell et al.
  (2016, [NOTE-tmpzpzs5](NOTE-tmpzpzs5.md)) as the revealed-preference approach.

## Bearing on the record

- **[THEORY-2418](../theory.d/THEORY-2418.md)** (the expected reading): confirmed; see its dated note
  of 2026-12-08.
- **[CLAIM-1630](../claims.d/CLAIM-1630.md)**: supports the clause on "the justification owed to
  affected parties", as [THEORY-2418](../theory.d/THEORY-2418.md)'s `corroborates` already says; the
  paper's legitimacy is that of principles for AI in general, chosen by
  political procedures, not of an organization's arrangements.
- **[CLAIM-1398](../claims.d/CLAIM-1398.md)** (which objectives may steer which levers): a parallel, no
  edge. Gabriel asks who may choose AI's principles; the owner's thesis
  asks which objectives may govern which levers. The first is a question
  about AI as a technology; the second about the organization.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md), [QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above, in the dated notes of
  2026-12-08.

## Limitations

- The three routes are sketched, not worked out; the paper says
  "talk about an overlapping consensus of opinion, in the space of AI
  alignment, may be premature" (§4.2).
- The group case is treated for AI in general, not for any deployment.

## Open questions

- Who holds and revises the chosen principles once chosen, inside the
  organizations that build and deploy AI? Footnote 21 points at corporate
  governance and stops.
