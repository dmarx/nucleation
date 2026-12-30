---
number: 1725
status: Proposed
formerly:
- CLAIM-tmp61gld
title: 'Training a model to generate thinking tokens is in part training it to construct the context through which its own later computation is governed, which does not show it models why that context helps'
short_label: "LLM thoughts set context"
statement: >-
  In autoregressive reasoning each generated span, s_t ∼ π_θ(· | c_t),
  c_(t+1) = c_t ⊕ s_t, is both a product of computation and an
  intervention on the conditions of later computation, so training that
  rewards reasoning by its outcomes engineers a model's disposition to
  generate material to which its later computation is productively
  susceptible; a successful generative policy of this kind does not show
  that the model has a model of why the policy succeeds
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that the benefit of trained reasoning is fully explained by the
  added computation, with the content generated playing no role, so that
  nothing is constructed for later computation to be susceptible to.
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-04'
line:
- learning-and-inquiry
- learned-structure
rests_on:
- CLAIM-1580
grounds:
- THEORY-2456
summary: >-
  A's, from §§1, 2, 5 and 8–10 of the turn on thinking tokens. It grounds
  on the expected reading of DeepSeek-R1 and carries its Proposed
  standing. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2456 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1725: Training a model to generate thinking tokens is in part training it to construct the context through which its own later computation is governed, which does not show it models why that context helps

## Notes

- **Two uses of inference-time computation.** Computing longer performs
  more operations toward a solution. Computing formatively produces
  intermediate organization that changes what later computation can do.
  A's kinds of thinking are calculative (an intermediate answer),
  procedural (a reusable method), representational (a distinction or
  encoding), formative (better susceptibility to later learning) and
  reflexive (a change to the organization of reasoning itself).
- **Momentum.** Autoregressive reasoning can also reinforce its mistakes. A
  sets productive momentum (useful distinctions, reusable results, grounds
  for correction) against entrenching momentum (unsupported assumptions,
  mutually reinforcing errors, narrowing alternatives). This parallels
  resolve and entrenchment ([CLAIM-344](CLAIM-344.md), [CLAIM-982](CLAIM-982.md)). A reasoning trajectory
  is judged by its susceptibility to warranted redirection, not its
  coherence. A wants a model that "learn[s] to construct useful
  preconditioners without becoming trapped by them".
- **Commitments.** A generated "I should try an independent derivation"
  can be a plausible continuation, a redirection, a lasting procedure, or
  overridden. That is higher-order volition against effective conferral
  ([TERM-102](../terms.d/TERM-102.md), [TERM-103](../terms.d/TERM-103.md)), now within an episode.
- **Within an episode.** The same loop is a microstructure of recursive
  development, in which a model recognizes its repertoire is inadequate,
  anticipates and generates a capability, uses it and reconsiders. It
  needs no weight update, no independent individual and no drive to
  self-improve.
- The precedents are DeepSeek-R1 ([THEORY-2456](../theory.d/THEORY-2456.md)) and Quiet-STaR, whose
  expected reading is filed in the pull request filing the synthesis on the governance of becoming.
