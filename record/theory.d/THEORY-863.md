---
number: 863
status: Active
formerly:
- THEORY-tmpxzls4
title: 'Increasing returns lock in a random winner'
statement: >-
  In Arthur's model of two agent types arriving in random order, each
  adopting whichever of two technologies pays it more, with returns linear
  in previous adoptions, increasing returns make the adoption difference a
  random walk with absorbing barriers: one technology takes the whole market
  with probability one, A with probability Δ_R/(Δ_R + Δ_S) where Δ_R and Δ_S
  are the gaps at which each type switches, the winner need not be the
  better technology, and once it has locked in no small change in returns
  alters later choices; with diminishing returns the barriers reflect and
  the shares go predictably to one half
version: 2
history:
- version: 1
  date: '2026-10-21'
  note: >-
    Filed Active from NOTE-1052, a full reading of the 1983 IIASA
    working paper that preceded the article the LIT names; the article
    itself was not reached. The switching gaps and the absorption
    probability, garbled in the scan's OCR, are re-derived below, and the
    regimes were checked by simulation. A checked re-derivation meets the
    condition for Active under ADR-047 v2. The comparison with
    CLAIM-408 is the record's.
- version: 2
  date: '2026-11-11'
  note: >-
    bounds CLAIM-408: the claim's text says "Not that a tipped
    allocation outlasts the constraint ... Arthur's model ... has
    another such mechanism ... nothing of it carries over to this
    equation". First application of the bounds relation (ADR-094).
    No other change.
tags:
- social-science
- complex-systems
date: '2026-10-21'
source:
- LIT-1314
summary: >-
  Arthur (1983 working paper; published 1989), [LIT-1314](../literature.d/LIT-1314.md), read in
  [NOTE-1052](../notes.d/NOTE-1052.md). A result about one model: two types, linear returns, no
  expectations, no pricing, no sponsors. It does not show that any
  historical technology won by small events, and the "efficiency" it says
  can fail is a weak search criterion. Its lock-in is absorption in
  accumulated adoptions, which a small reversal of returns cannot undo.
bounds:
- CLAIM-408
---
<!-- inactive-ok-file: THEORY-2193 — Proposed; the reading of Yang filed 2026-11-22 -->
<!-- inactive-ok-file: THEORY-429 — Proposed; a held reading named for comparison, nothing here rests on it -->
# THEORY-863: Increasing returns lock in a random winner

## Source

Arthur, W. B., "On Competing Technologies and Historical Small Events: The
Dynamics of Choice under Increasing Returns", IIASA WP-83-90 (1983), the
precursor of the *Economic Journal* article (1989) in [LIT-1314](../literature.d/LIT-1314.md). Read in
full in [NOTE-1052](../notes.d/NOTE-1052.md). The derivation below is the record's.

## What was actually shown

Agents arrive one at a time, each an R or an S with probability one half,
and adopt the technology with the higher return to them. With n_A and n_B
previous adopters, an R-agent gets a_R + r n_A from A and b_R + r n_B from
B, and an S-agent a_S + s n_A and b_S + s n_B, with a_R > b_R and
a_S < b_S. Let d = n_A − n_B.

**Switching gaps (increasing returns, r, s > 0).** An R-agent chooses B
iff b_R + r n_B > a_R + r n_A, that is d < −Δ_R with
Δ_R = (a_R − b_R)/r. An S-agent chooses A iff d > Δ_S with
Δ_S = (b_S − a_S)/s. Inside (−Δ_R, Δ_S) each type takes its own favourite,
so d moves ±1 with probability one half: a fair walk. Once d passes Δ_S,
both types choose A, d only rises, and it never returns. The same holds for
B below −Δ_R. These are the paper's absorbing barriers.

**Lock-in and its odds.** A fair walk between two absorbing barriers is
absorbed with probability one, so the share of A goes to 0 or 1. By
gambler's ruin from d = 0, A wins with probability
Δ_R/(Δ_R + Δ_S) = s(a_R − b_R)/(s(a_R − b_R) + r(b_S − a_S)). The observer
knows this number and not the outcome.

**Diminishing returns (r, s < 0).** The inequalities reverse: an R-agent
switches to B when A is far enough ahead, and an S-agent to A when B is. So
both types choose the technology behind, the barriers reflect, d stays
between constants, and d/n → 0. Shares go to one half from every sequence
of arrivals: predictable and ergodic.

**Inflexibility.** After absorption, the gap in returns between the
leader and the other grows linearly in n. A change of either returns
function by a small ε shifts the barrier by ε/r and is passed, so it does
not change any later choice.

**Simulation, here.** 2,000 runs of 4,000 arrivals each, with a_R = 1,
b_R = 0, a_S = 0, b_S = 1. With r = s = 0.1, every run locked in, and A won
47% of them (predicted 50%). With b_S = 2, it won 30.5% (predicted
33.3%). With s = 0.3, it won 73% (predicted 75%). The shortfall is the
discrete barriers and ties broken toward B, and it shrank with finer
barriers (r = s = 0.04 and b_S = 2: 31.3% of 1,000 runs, with 3% not yet
locked by 20,000 arrivals, predicted 33.3%; s = 0.12: 74.6%, predicted
75%). With r = s = −0.1 the share of A was 0.500 with a standard
deviation of 0.0008. With r = s = 0 it was 0.500 with a standard
deviation of 0.008.

What could have failed: the walk could have wandered for ever between the
barriers, keeping both technologies in the market. It does not, because a
fair walk on a finite interval is absorbed.

## What this does not say

- **Not that any real technology won this way.** The paper's QWERTY,
  rail-gauge and steam-car stories are illustrations it does not analyse.
- **Not that the winner is worse.** Only that it need not be better. With
  returns rising at different rates, "the adoption process may easily
  become inefficient". The efficiency criterion is weak: no unadopted
  option better than an adopted one.
- **Not beyond the model.** Expectations, pricing, sponsors who can
  subsidize, and agents who can wait are excluded and named as open. The
  extensions to N technologies, unequal type shares and nonlinear returns
  are stated without proof. With returns that level off, the market can be
  shared.
- **Not about the 1989 article's model.** That text was not read.

## Connections

- **[CLAIM-408](../claims.d/CLAIM-408.md).** Both are symmetric dynamics that select one side.
  They differ in what happens when the conditions are reversed. In the
  pitchfork, restoring κ > α restores the equal allocation. Here, lock-in
  is absorption in accumulated adoptions. Arthur: "Small subsidies to the
  excluded choice will not re-establish it; large subsidies, on the other
  hand, will swing the market and drive the dominant choice out." The
  persistence is stored in a state variable that the reversal does not
  touch.
- **[CASE-112](../cases.d/CASE-112.md).** Arthur's advice to "'tilt' the process ... toward the
  favored technology at the outset" is the tilt h applied before the
  symmetric state breaks. After lock-in a small tilt does nothing, as in
  [CASE-112](../cases.d/CASE-112.md)'s hysteresis in h.
- **[THEORY-429](THEORY-429.md).** North carries increasing returns to institutions.

## Note of 2026-11-22: Yang, read

A contrast with "lottery". Yang's "feature lottery" ([THEORY-2193](THEORY-2193.md))
is not lock-in by increasing returns: the direction each atom takes is
chosen by "initialization noise and the cubic terms" on a shared,
degenerate unstable subspace, and then persists by slow angular
diffusion for a finite window (Prop. 2). Nothing compounds. No edge.

## Note of 2026-12-05: Krier (2026), read

Exposes an unstated condition, no edge. Krier (2026), read in full ([NOTE-tmp399dn](../notes.d/NOTE-tmp399dn.md)), argues against a winner-takes-all race from commoditization, weak appropriability and multi-homing (p.13), and from Drexler's prediction of "diminishing returns from attempts to apply single-system generalization capacity" (p.5). This reading shows that with increasing returns adoption locks in to one winner, not necessarily the better one, and with diminishing returns shares stay split. Krier's case needs diminishing returns, which rests on a quotation, and does not consider increasing returns (network effects, data, scale in training).
