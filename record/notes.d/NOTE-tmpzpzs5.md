---
status: Read
paper: LIT-3361
title: 'Hadfield-Menell, Dragan, Abbeel and Russell — value alignment formalized as a cooperative game between one human and one robot over a static reward parameter'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from arXiv 1606.03137v4 (17 February 2024; the NIPS 2016 paper
    with its supplementary proofs appended), 13 pages, extracted with
    pdftotext. Read in full: abstract, §1 to §5 and the acknowledgments.
    The appendix (§6, proofs of Theorems 1 to 3 and the experiment's
    details) was skimmed for its statements, not checked proof by proof.
    Page numbers are the PDF's. Read for LEAD-343; the filer read and
    quoted directly.
date: '2026-12-08'
summary: >-
  A formal paper. It defines cooperative inverse reinforcement learning
  (CIRL) as a two-player Markov game with identical payoffs in which only
  the human observes a static reward parameter, reduces computing an
  optimal policy pair to a single-agent POMDP, and shows that
  demonstrating as if alone is not in general the human's best response.
  Its object of alignment is one human principal's reward; it names the
  principal-agent problem and holds that in AI misalignment "arises
  entirely from the information asymmetry".
---

<!-- inactive-ok-file: THEORY-2399 THEORY-2387 THEORY-2400 — Proposed; the expected reading this reading confirms and the readings beside it -->
<!-- inactive-ok-file: CLAIM-1601 CLAIM-1630 CLAIM-1626 CLAIM-1664 CLAIM-1398 — Proposed; the claims the reading bears on -->

# NOTE-tmpzpzs5: Hadfield-Menell, Dragan, Abbeel and Russell — value alignment formalized as a cooperative game between one human and one robot over a static reward parameter

## Contribution

The paper proposes "a formal definition of the value alignment problem as
cooperative inverse reinforcement learning (CIRL)" (abstract, p.1): "a
cooperative, partial-information game with two agents, human and robot;
both are rewarded according to the human's reward function, but the robot
does not initially know what this is". Its formal results make teaching
and learning fall out of the game rather than being written into either
player's objective.

## Key results

- **Definition 1** (p.4): a CIRL game is "a two-player Markov game with
  identical payoffs between a human or principal, H, and a robot or agent,
  R", with "Θ a set of possible static reward parameters, only observed by
  H". The parameter is sampled once at the start.
- **Theorem 1 and Corollary 1** (p.5): an optimal policy pair can be
  computed by a single-actor POMDP whose hidden state space has size
  |S|·|Θ|, and "R's belief about θ is a sufficient statistic for optimal
  behavior".
- **Theorem 2** (p.6): in the deployment phase of apprenticeship CIRL, the
  robot's optimal policy maximizes reward for the mean θ of its belief.
- **Theorem 3** (p.6): "There exist ACIRL games where the best-response
  for H to π^R violates the expert demonstrator assumption". IRL is the
  robot's best response to an expert demonstrator, but expert
  demonstration is not the human's best response to it.
- **The fixed objective** (p.2): the robot is to have "the fixed objective
  of optimizing reward for the human, and becomes better able to do so as
  it learns what the human reward function is", not to adopt the human's
  reward as its own ("we don’t want the robot to want coffee!", p.1).
- **The principal-agent comparison** (p.4): "Value alignment problems are
  not intrinsic to artificial agents", citing Kerr's "On the folly of
  rewarding A, while hoping for B" and Jensen and Meckling. But "In
  economics ... misalignment arises because the agents that economists
  model are people and intrinsically have their own desires. In AI,
  misalignment arises entirely from the information asymmetry between the
  principal and the agent; if we could characterize the correct reward
  function, we could program it into an artificial agent."
- **The conclusion** (p.8): "the best solution is not to put a specific
  purpose into the machine at all, but instead to design machines that
  provably converge to the right purpose as they go along". The
  centralized reduction "assumes that we can effectively program both
  actors to follow a set coordination policy. This is clearly infeasible
  in reality".

## Assumptions

- One human and one robot. A group of humans with competing objectives is
  named as future work, "akin to mechanism design" (p.3).
- The reward parameter is static and known to the human; the human is
  modelled as knowing what they want.
- Identical payoffs: the robot has no interests of its own.
- The optimal policy pair assumes the two can coordinate before θ is
  observed; the coordination problem is deferred (fn.2, p.2; p.8).

## Concepts

- **CIRL**, **ACIRL** (apprenticeship CIRL, a learning phase and a
  deployment phase), **demonstration by expert (DBE)**: as defined above.
- **Principal** and **agent** are the paper's own words for H and R
  (Definition 1).

## The lead's question: the object of alignment

The object is **a single principal's reward function, and the robot's
policy relative to it**. It is a principal's intent in the narrow sense of
a fixed preference parameter, not instructions or values. **The
organization is not reached.** The paper names the organizational analogue
(the principal-agent problem in firms, Kerr's folly) and sets it aside:
in people, misalignment comes from their own desires; in AI, "entirely"
from information asymmetry. That is the opposite of the record's thesis
([CLAIM-1664](../claims.d/CLAIM-1664.md), [CLAIM-1398](../claims.d/CLAIM-1398.md)), which holds the problem organizational and
prior to AI; here it is a gap in what one machine knows about one
person's reward. Of [CLAIM-1601](../claims.d/CLAIM-1601.md)'s three elements: jurisdiction is not
asked (whose reward counts is the human's by definition); composition is
the two-player team and, as future work, many humans; development is
excluded by the static θ, which is what [CLAIM-1626](../claims.d/CLAIM-1626.md) says.

**Risks held new in kind** ([QUESTION-568](../questions.d/QUESTION-568.md)): none. The paper's examples
(Midas, the vacuum robot that dumps and re-cleans dirt, p.1) are
misspecification, and its claim is that the AI case is the principal-agent
case minus the agent's own desires. That is a reason the paper gives for
calling the AI case easier in kind, not harder.

## Connections

- Its successors, registered and unread: The Off-Switch Game ([LIT-3377](../literature.d/LIT-3377.md),
  expected reading [THEORY-2400](../theory.d/THEORY-2400.md)) and multi-principal assistance games
  ([LIT-3372](../literature.d/LIT-3372.md)), the "group of Hs" this paper defers.
- [THEORY-2387](../theory.d/THEORY-2387.md), the same group's later treatment of changing and
  influenceable rewards, relaxes the static θ.
- Hadfield-Menell and Hadfield (2018, [NOTE-tmp1rot6](NOTE-tmp1rot6.md)), by the same first
  author two years later, takes the principal-agent analogy the other way:
  misspecification is routine, and the agent's reward, once set, gives it
  interests of its own ("the potential for a conflict of interest and
  thus strategic behavior arises").

## Bearing on the record

- **[THEORY-2399](../theory.d/THEORY-2399.md)** (the expected reading): confirmed, every clause; see the
  dated note of 2026-12-08 on it.
- **[CLAIM-1626](../claims.d/CLAIM-1626.md)**: its first clause is confirmed. "Θ a set of possible
  static reward parameters" (p.4) is the fixed parameter the claim names,
  and the paper's conclusion asks for machines that "converge to the right
  purpose", one already there. The reading is already in its `grounds`;
  a dated note says it is now confirmed.
- **[CLAIM-1664](../claims.d/CLAIM-1664.md) and [CLAIM-1398](../claims.d/CLAIM-1398.md)**: a contrast, no edge. The paper grants the
  organizational analogue and denies it carries over.
- **[CLAIM-1601](../claims.d/CLAIM-1601.md), [CLAIM-1630](../claims.d/CLAIM-1630.md), [QUESTION-568](../questions.d/QUESTION-568.md)**: as answered above, in the
  dated notes of 2026-12-08.

## Limitations

- The experiment is a small grid navigation task (§4); the formal results
  are existence and reduction results, not algorithms for real settings.
- The paper says itself that optimal policy pairs "are only part of the
  story" (p.8).

## Open questions

- What happens to the formalism when θ is not static, or not the human's
  to know? Later work ([THEORY-2387](../theory.d/THEORY-2387.md)) takes up the first.
- Who is H when the robot serves an organization? The paper does not ask.
