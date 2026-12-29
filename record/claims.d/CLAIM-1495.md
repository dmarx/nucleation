---
number: 1495
status: Proposed
formerly:
- CLAIM-tmp6pbsb
title: "In a network, confirmation feedback loses its unbiased state when the influence matrix's spectral radius times ak exceeds the decay, and weakly coupled communities can lock into opposite readings"
short_label: "Networks lock in bias"
statement: >-
  If each node's log odds ℓ_i decay at rate δ and take evidence a·y whose
  sampling is tilted by its neighbours' readings, q(y) ∝ p(y)exp(k(Aℓ)_i)
  with balanced binary y and a nonnegative influence matrix A, the
  expected update ℓ' = (1 − δ)ℓ + a·tanh(kAℓ) loses its unbiased state
  exactly when ak·ρ(A) > δ, which is CLAIM-1324's single-agent threshold
  when A's rows sum to one, so distribution neither raises nor lowers it
  then, and amplifying influence above row sum one lowers it; and where
  communities are weakly coupled, states in which they hold opposite
  readings are stable, so distributed confirmation can polarize a network
  where a single agent can only drift
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the linearization or the simulation; or a showing that the
  network model misstates how neighbours' curation tilts a node's sample
  in a way that changes the Jacobian at the unbiased state.
tags:
- probabilistic-modeling
- network-science
- epistemology
date: '2026-11-28'
line:
- formal-apparatus
- distributed-agency
rests_on:
- CLAIM-1324
complements:
- CLAIM-1519
summary: >-
  Gap fill on A28 §8 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28), which leaves the network threshold open: "The
  threshold from [CLAIM-1324](CLAIM-1324.md) does not automatically carry over. A
  distributed model would need its own stability analysis, potentially
  involving the eigenstructure of the influence network and the local
  response functions." Derived and checked with python3 -I. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1519 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1495: In a network, confirmation feedback loses its unbiased state when the influence matrix's spectral radius times ak exceeds the decay, and weakly coupled communities can lock into opposite readings

## The model

[CLAIM-1324](CLAIM-1324.md)'s agent adds a·y to its log odds ℓ while its reading tilts what it
samples. In the network form of [CLAIM-1519](CLAIM-1519.md) a node's sample is tilted not
by its own reading but by what its neighbours' curation passes on, summarized
as (Aℓ)_i with A ≥ 0 the influence of j's reading on i's feed. With y = ±1
balanced, E[y] = tanh(k(Aℓ)_i), so the expected update is

  ℓ_{t+1} = (1 − δ)ℓ_t + a·tanh(kAℓ_t).

## The threshold

At ℓ = 0 the Jacobian is (1 − δ)I + akA. For A ≥ 0 its largest eigenvalue is
1 − δ + ak·ρ(A) (Perron), so the unbiased state is unstable exactly when
ak·ρ(A) > δ (an oscillatory loss would need an eigenvalue of A below −(2 −
δ)/ak, which a row-stochastic A cannot have while ak < 2 − δ). When every row
of A sums to one, ρ(A) = 1 and the threshold is [CLAIM-1324](CLAIM-1324.md)'s, ak > δ. If
influence is amplified, rows summing to 2 say, it halves. Check (python3 -I):
two triangles of three nodes, rows summing to one, δ = 0.2, a = 1: the
Jacobian's spectral radius is 0.95 at k = 0.15 and 1.05 at k = 0.25.

## Polarization

With the two triangles disconnected, runs from small random starts settle
with both communities at ±4.29, sometimes with opposite signs. With coupling
ε between them (A = (1 − ε)B within, ε/3 across) and starts of opposite sign,
k = 0.3: at ε = 0.02 and 0.1 the opposite readings stay (±4.17, ±3.29); at
ε = 0.3 both go to one sign. A single agent's loss of the unbiased state
makes it drift to one side; the network adds stable disagreement between
communities, which needs only weak coupling across them.

## What it does not say

That real feeds are linear in neighbours' log odds, or that the tilt is the
same k for all. It answers A28's open item for the model A28 states.
