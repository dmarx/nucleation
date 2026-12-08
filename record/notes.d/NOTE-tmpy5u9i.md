---
status: Read
paper: LIT-3567
title: 'A Petri net approach to the study of persistence in chemical reaction networks'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full for LEAD-399 on 2026-12-08 from the arXiv PDF
    q-bio/0608019v2 (10 August 2006, 21 pages, text layer extracted):
    every section, the three worked examples and the references. Page
    numbers below are that preprint's; the journal version (Mathematical
    Biosciences 210, 2007) was not seen and may number its results
    differently (Deshpande and Gopalkrishnan cite the boundary result as
    "[5, Proposition 1]"). The quotes were checked against the text by the
    filer.
date: '2026-12-08'
summary: >-
  Persistence, no species tending to zero from a positive start, is
  checked on the network's Petri net. The species that vanish at any
  limit point form a siphon (Prop. 5.4), a set whose zero face is
  forward-invariant (Prop. 5.5: "once emptied a siphon will never be full
  again"); so a conservative network whose every siphon contains the
  support of a conservation law is persistent (Theorem 2), and a
  conservative persistent network is consistent (Theorem 1). Kinetics are
  general, not mass-action.
---
<!-- inactive-ok-file: THEORY-2507 CLAIM-tmpq6a70 — Proposed; the expected reading this reading checks, and the claim built on it -->

# NOTE-tmpy5u9i: A Petri net approach to the study of persistence in chemical reaction networks

## Contribution

Structural tests for persistence of reaction networks under a broad class
of kinetics, phrased in Petri net terms (siphons, P- and T-semiflows), with
one necessary condition, one sufficient condition, and a characterization
of the boundary faces a trajectory can approach. Applied to enzymatic
futile cycles and a two-stage MAPK cascade, each shown persistent.

## Key insight

A set of species whose producing reactions all need one of its own members
cannot be refilled once empty, and these sets, the siphons, are the only
places a trajectory's limit can touch the boundary. Persistence then
reduces to showing that no siphon can be drained, which a conservation law
supported inside it guarantees.

## Assumptions

- Ṡ = ΓR(S) (eq. 6, p. 7), each rate Ri real-analytic, depending only on
  its reactants, nondecreasing in each (eq. 5, p. 6), zero when a reactant
  is zero and positive when all are positive (p. 6). Mass action is a
  special case: "The results in this paper do not require this
  assumption" (p. 7).
- Autonomous dynamics: rates do not depend on time.
- Theorem 1 and Theorem 2 assume a conservative net (a positive linear
  conserved quantity, Def. 3.1, p. 9), hence bounded solutions.
  Propositions 5.4 and 5.5 assume neither conservation nor boundedness.

## Key results

- **Persistence** (Def. 2.1, p. 8): "A chemical reaction network (6) is
  persistent if ω(S0) ∩ ∂O+ = ∅ for each S0 ∈ int(O+)."
- **Siphon** (Def. 3.3, p. 10): "A nonempty set Σ ⊂ VS is called a siphon
  if each input reaction associated to Σ is also an output reaction
  associated to Σ", that is, every reaction producing a member of Σ
  consumes a member of Σ.
- **Theorem 1** (p. 10), necessary: for a conservative and persistent
  network, "Then, the associated Petri net is consistent": some strictly
  positive flux vector v has Γv = 0.
- **Proposition 5.4** (p. 13): if the limit set of a trajectory meets the
  face LZ where exactly the species of Z are zero, "Then Z is a siphon."
- **Proposition 5.5** (p. 14): "Z is a siphon if and only if cl(LZ) is
  forward invariant for (6)"; the authors gloss it: "once emptied a siphon
  will never be full again" (p. 14).
- **Theorem 2** (p. 11), sufficient: a network is persistent if "1. its
  associated Petri net is conservative; 2. each siphon contains the support
  of a P-semiflow." The proof (p. 15) is by Proposition 5.4: a limit point
  on the boundary would empty a siphon, and the conserved sum supported in
  it cannot reach zero.
- **Examples** (Section 6, pp. 15-18): the two-step futile cycle (three
  minimal siphons, each the support of a conservation law), a two-stage
  cascade (five), and an ordered dual phosphorylation (three); all
  persistent by Theorem 2.

## Concepts

- **Siphon (locking set)**: as above. Its zero face is invariant.
- **P-semiflow**: c ≻ 0 with cΓ = 0, a nonnegative linear conserved
  quantity; conservative when one is strictly positive.
- **T-semiflow, consistent**: v ≻ 0 with Γv = 0; consistent when one is
  strictly positive. Weakly reversible networks are consistent (p. 9).

## Bearing on the record

- **[CLAIM-516](../claims.d/CLAIM-516.md)** (persistent capacities need a production cycle). Written as
  a reaction network, with one catalytic reaction per production edge and a
  decay reaction per capacity, [CLAIM-516](../claims.d/CLAIM-516.md)'s model has no P-semiflow at all:
  each decay column forces the conserved weight of its species to zero. So
  Theorem 2 never applies to it, as [LEAD-399](../leads.d/LEAD-399.md) expected, and Theorem 1 says
  nothing either. What does apply is Proposition 5.4, which holds without
  conservation: the capacities that vanish at a limit point form a siphon.
  With production that vanishes only when every producer does, the siphons
  are exactly the ancestor-closed sets ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md), checked in
  [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md)), so the paper proves that whatever vanishes takes its
  producers with it. That is the converse direction to [CLAIM-516](../claims.d/CLAIM-516.md), which
  proves that whatever has no cycle among its ancestors vanishes. Neither
  result implies the other. The paper also does not cover [CLAIM-516](../claims.d/CLAIM-516.md)'s
  time-varying turnover rates dᵢ(t), and it asks real-analytic rates where
  [CLAIM-516](../claims.d/CLAIM-516.md) asks continuous ones.
- **"No basal production" is a siphon condition.** In the same translation,
  the set of all capacities is a siphon exactly when nothing is produced
  from outside, which is [CLAIM-516](../claims.d/CLAIM-516.md)'s hypothesis. Proposition 5.5 is then the
  statement that the all-zero state cannot be left, the externally
  maintained case being the one where it can.
- **[CLAIM-604](../claims.d/CLAIM-604.md)** (an outage after which restoring the supply does not
  relight). A parallel, no edge: in a structure whose repair needs its own
  intact share, the intact parts form a siphon that does not contain the
  supply, and Proposition 5.5 is the reaction-network form of "restoring
  the supply does not relight it".
- **[THEORY-2507](../theory.d/THEORY-2507.md)**, the expected reading of this work, is confirmed in
  substance, and its `promote_when` is met: Theorem 2 is a structural
  sufficient condition, independent of the rate constants within the
  paper's class of kinetics. Two corrections: the paper's kinetics are
  general monotone ones, not only "positive kinetics in a broad class" of
  mass-action type; and its claim that extinction runs along a siphon
  (Prop. 5.4) needs no boundedness.
- **[QUESTION-580](../questions.d/QUESTION-580.md)**: background only. The paper does not mention
  catalysis or autocatalysis.

## Limitations

- Sufficient and necessary conditions, not a characterization: a network
  with an unprotected siphon may still be persistent (the authors' later
  work and Deshpande and Gopalkrishnan treat these).
- Persistence here is non-extinction of species amounts in a deterministic
  model; the authors note that a species tending to zero "would completely
  disappear in finite time" in the stochastic system (p. 3).
- All examples are conservative signalling motifs; nothing is open,
  driven or with turnover.

## Open questions

What decides persistence when a siphon carries no conservation law, as
every siphon of a network with turnover does. Deshpande and Gopalkrishnan
([LIT-3575](../literature.d/LIT-3575.md)) take this up.
