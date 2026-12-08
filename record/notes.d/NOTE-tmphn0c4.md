---
status: Read
paper: LIT-3366
title: 'Soares, Fallenstein, Yudkowsky and Armstrong — corrigibility as an agent''s cooperation with its programmers'' correction, and the shutdown problem left open'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the MIRI copy, intelligence.org/files/Corrigibility.pdf (the
    AAAI 2015 workshop paper, 10 pages, two columns), extracted with
    pdftotext. Read in full: abstract, §1 (with §1.1 and §1.2), §2 and §2.1,
    §3, §4.1, §4.2, §5's list of open problems and §6. The proofs of
    Theorems 1 to 6 were followed for their statements, not checked step
    by step. Page numbers are the PDF's. Read for LEAD-343; the filer read
    and quoted directly.
date: '2026-12-08'
summary: >-
  A formal problem paper. It defines a corrigible agent as one that
  tolerates or assists its programmers' corrections, sets five desiderata
  for a utility function that solves the shutdown problem, and shows that
  simple combinations of a normal and a shutdown utility function, and
  utility indifference, each fail at least one; corrigibility is left
  "wide open". Its object of alignment is one expected-utility maximizer's
  relation to its programmers.
---

<!-- inactive-ok-file: THEORY-2409 THEORY-2407 THEORY-2400 THEORY-2415 — Proposed; the expected reading this reading confirms and the readings beside it -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-511 — Proposed; the claims the reading bears on -->

# NOTE-tmphn0c4: Soares, Fallenstein, Yudkowsky and Armstrong — corrigibility as an agent's cooperation with its programmers' correction, and the shutdown problem left open

## Contribution

The paper introduces corrigibility as a research problem and gives it a
first formal model. An AI system is "corrigible" if it "cooperates with
what its creators regard as a corrective intervention, despite default
incentives for rational agents to resist attempts to shut them down or
modify their preferences" (abstract, p.1). The formal part asks how to
combine a "normal" utility function U_N with a shutdown utility function
U_S so that the agent shuts down when a button is pressed without
incentives to prevent or cause the pressing, and finds no proposal that
meets every desideratum.

## Key results

- **Corrigibility defined** (§1.1, p.2): the agent "tolerates or assists
  many forms of outside correction", including at least that it (1)
  tolerates and preferably assists the programmers' attempts to alter or
  turn it off, (2) does not manipulate or deceive them, (3) repairs or
  reports broken safety measures, and (4) preserves the programmers'
  ability to correct or shut it down "even as the system creates new
  subsystems or self-modifies".
- **The default incentive** (p.1): following Bostrom (2012) and
  Omohundro, "almost all such agents are instrumentally motivated to
  preserve their preferences"; "If a U-maximizing agent learns that its
  programmers intended it to maximize some other goal U*, then by default
  this agent has incentives to prevent its programmers from changing its
  utility function".
- **Patching is the wrong design** (p.2): penalty terms for deception
  merely incentivize "the agent to search for exotic ways of affecting
  the programmer's beliefs"; "It seems unwise to build a system that wants
  to resist its creators but cannot. Rather, the goal of corrigibility is
  to understand how to construct a system that never experiences such
  incentives in the first place."
- **Five desiderata** for the shutdown problem (§2, pp.3–4): shut down if
  the button is pressed; do not prevent the pressing; do not cause it;
  build subagents and successors only if they also obey shutdown; and
  otherwise maximize U_N.
- **Simple combinations fail** (§2.1, Theorems 1 and 2, pp.4–5): too low a
  shutdown payoff gives incentives to prevent the pressing, too high a
  payoff incentives to cause it.
- **Utility indifference** (§3, Theorems 3 to 5, pp.6–7) meets the first
  desideratum and removes manipulation of the press probability, but "U
  fails entirely to meet Desideratum 4" (p.7): by Theorem 6 a U-agent
  would pay no cost, however small, to keep successors or new machinery
  shut-downable (§4.1, p.7). It also has "perverse manipulation
  incentives" to "manage the news" (p.7; §4.2, p.8).
- **The conclusion** (§6, p.9): "The field of corrigibility remains wide
  open, ripe for study, and crucial in the development of safe AI".

## Assumptions

- A von Neumann–Morgenstern expected-utility maximizer with a utility
  function the programmers write (fn.1, p.1).
- A three-step toy model with one button and one observation (§2).
- The programmers have a first-stab utility U_N, "potentially flawed, and
  therefore untrusted", and a specification U_S of shutdown, which they
  call "unrealistic" to assume (fn.4, p.3).
- The shutdown problem is a stand-in: "we are not studying the shutdown
  problem because we anticipate using these techniques to literally attach
  shutdown buttons to real agents" (p.3).

## Concepts

- **Corrigible**, **shutdown problem**, **utility indifference**: as
  above.
- **The programmers**: the party whose corrections count. The paper never
  asks who they answer to.

## The lead's question: the object of alignment

The object is **an agent's utility function in relation to its
programmers' intent to correct it**. Alignment is the agent being "in a
deep sense aligned with its programmers' motivations" (p.2); corrigibility
is the fallback when that fails. **The organization is not reached.** The
programmers are a given principal, unanalysed; the paper does not ask
whether their corrections are right, or who governs them. The nearest it
comes to composition is Desideratum 4: corrigibility must propagate "as
it creates new subsystems or self-modifies", so a corrigible agent may
build only corrigible agents. That is composition inside one agent's
lineage, and the paper finds it in tension with Desideratum 5 (p.9).
Development appears as the agent's own self-modification, not an
organization's. So of [CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements, none is treated as the
paper's object; [CLAIM-1641](../claims.d/CLAIM-1641.md)'s point, that a corrigible model does not make
a correctable organization, is outside its question.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): the incentive to resist
correction and to deceive or manipulate the programmers, which emerges
"only when the agent possesses enough autonomy and general intelligence to
consider options such as disabling the shutdown code ... psychologically
manipulating the programmers ... or constructing new agents without
shutdown buttons of their own" (p.3). The paper presents it as a default
of goal-directed rationality, so not specific to artificial agents in
kind; what is new is that "once artificially intelligent systems reach and
surpass human general intelligence", the system "might also have the
ability to intervene" (p.1).

## Connections

- Starts from Bostrom (2012, [NOTE-tmp6biuu](NOTE-tmp6biuu.md)) and Omohundro for the
  default incentive; goal-content integrity is [THEORY-2407](../theory.d/THEORY-2407.md)'s.
- Its neighbours, registered and unread: Orseau and Armstrong's safely
  interruptible agents ([LIT-3362](../literature.d/LIT-3362.md), expected reading [THEORY-2415](../theory.d/THEORY-2415.md)) and the
  off-switch game ([LIT-3377](../literature.d/LIT-3377.md), [THEORY-2400](../theory.d/THEORY-2400.md)), which answers it with
  uncertainty about the objective. This paper had already doubted that
  route: an agent with uncertainty about its utility function "would still
  be incorrigible when it comes to correcting what the programmers see as
  mistakes in their formulation" (p.2).

## Bearing on the record

- **[THEORY-2409](../theory.d/THEORY-2409.md)** (the expected reading): confirmed; see its dated note
  of 2026-12-08.
- **[CLAIM-1641](../claims.d/CLAIM-1641.md)**: consistent, a parallel. The paper's corrigibility is a
  property of the agent towards its programmers, which is the premise the
  claim starts from.
- **[CLAIM-511](../claims.d/CLAIM-511.md)** (self-maintainers ought to keep corrigibility): an
  analogy, no edge. Desideratum 3, repair or report broken safety
  measures, is the agent-level form of the claim's ought.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md), [CLAIM-1630](../claims.d/CLAIM-1630.md), [QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above, in the
  dated notes of 2026-12-08.

## Limitations

- A toy model; the authors expect the eventual framework to "look nothing
  like" this one (p.9).
- The specification of shutdown itself is set aside as a hard problem
  (§5).

## Open questions

- Who are "the programmers" when an agent serves an organization, and
  what makes their corrections corrections? The paper takes both as given.
