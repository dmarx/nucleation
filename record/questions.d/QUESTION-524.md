---
number: 524
status: Open
formerly:
- QUESTION-tmpn4we1
title: "What are the query side's payoff and the equilibrium concept of a query–target game in its diagnostic and developmental forms, where the two sides are not opponents, and in coevolving dynamics where neither side's update is a best response?"
short_label: "Query game equilibrium?"
version: 1
tags:
- game-theory
- society-and-governance
- epistemology
date: '2026-11-23'
line:
- readiness
- learning-and-inquiry
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md)) for A50 §§3–4 of the exchange "Explain First Contact
  RL" (2026-11-23). A50 gives a loss only for the adversarial form of its
  game; the diagnostic and developmental forms' objectives are named in a
  table, and its coupled dynamics S_{t+1} = F(S_t, q_t, a_t),
  ρ_{t+1} = G(ρ_t, a_t, S_{t+1}) carry no payoff for either side. Without
  them the owner's game ([CLAIM-1031](../claims.d/CLAIM-1031.md)) has players but no solution
  concept outside the zero-sum case ([CLAIM-1032](../claims.d/CLAIM-1032.md)). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1059 — Proposed; cited as a neighbouring reading of developmental value, nothing here rests on it -->


# QUESTION-524: What are the query side's payoff and the equilibrium concept of a query–target game in its diagnostic and developmental forms, where the two sides are not opponents, and in coevolving dynamics where neither side's update is a best response?

## Why it is open

[CLAIM-1012](../claims.d/CLAIM-1012.md)'s table gives the diagnostic query side the objective
"Reveal actual capabilities and limitations" and the developmental one
"Generate informative challenges that extend capabilities". Neither is a
loss to the target, so the zero-sum minimax that [CLAIM-1032](../claims.d/CLAIM-1032.md) analyses
does not apply. A50's §4 dynamics are adaptation rules, not best
responses, and its toy model ([CLAIM-1087](../claims.d/CLAIM-1087.md)) is a consensus dynamic with
no payoff at all.

## Candidate answers

- **Diagnostic:** the query side's payoff is information about the target's
  response law, as in optimal experimental design or adaptive testing; the
  target is a responder, not a player, unless it can shape what it shows,
  which is the adversarial form again.
- **Developmental:** a leader–follower (Stackelberg) or teaching game, where
  the query side commits to a curriculum and is paid in the capability the
  target gains, which A50's ℓ does not measure.
- **Coevolving:** an evolutionary or learning-dynamics solution concept, a
  rest point or attractor of F and G, which need not be an equilibrium of
  any game; the toy model's rest points are set by initial conditions.

An answer says, for each form, whose payoff, over what, and which solution
concept; or shows that the game frame adds nothing beyond a one-sided model
of demands and realizations, which would bear against [CLAIM-1031](../claims.d/CLAIM-1031.md).

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A8 §6 and A10 §5

A8 §6 of the exchange "Paper Neighborhood Overview" (ChatGPT, 2026-12-09)
offers a payoff for the diagnostic form. A query's answer has value when
it "eliminates hypotheses, increases an inference region, or lowers the
resources required for future decisions", and A writes

  V(q | S) = E[μ(I(S′)) − μ(I(S))] / C(q | S),

"expected inferential expansion per unit query cost", with S′ the state
after the answer. It then splits a query's value in two: "**First-order
value:** what the answer establishes" and "**Developmental value:** what
the answer makes possible to investigate", since "A query might have
little immediate informational benefit while introducing a distinction
that makes an entire subsequent inquiry economically feasible." The second
is the developmental form's payoff that this question asks for; the
record's nearest entries are [CLAIM-754](../claims.d/CLAIM-754.md)'s three learner frontiers and
[CLAIM-1059](../claims.d/CLAIM-1059.md)'s reading of understanding as developmental value.

A10 §5 places the game in a two-by-two: fixed or adaptive query family
against passive or adaptive target. "Classical learning and streaming",
"Robust streaming" and "Active learning" fill three cells; the fourth,
"Reciprocal learning and query–target games", is [CLAIM-1031](../claims.d/CLAIM-1031.md)'s game, and A
says the literature "offers substantial machinery for the first three
cells" only.

What it leaves open. The formula is schematic: μ and I are named but not
defined past "inference region", the ratio is not argued for against a
constrained maximum, and it is one-step, which A itself says
("considerably more machinery for the former than the latter"). It gives
no equilibrium concept, the other half of this question, and no payoff
for the target side. The question stays Open; no change proposed. The
note is the assistant's (Claude, in this session), reporting A's
(ChatGPT's) text.
