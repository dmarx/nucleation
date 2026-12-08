---
status: Read
paper: LIT-3575
title: 'Autocatalysis in Reaction Networks'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-399 on 2026-12-08 from the arXiv PDF 1309.3957v4 (6
    August 2014, 29 pages, text layer extracted; v4 strengthens Theorem
    5.3.3 to all consistent networks): the abstract, sections 1-3, 5, 6,
    7 and 8 in full; section 4 (diffusive matrices and the Convex
    Rank-Nullity theorem, the lemma behind Theorem 5.3.2) read for its
    statements, its proofs skimmed. Page numbers below are that
    preprint's. The quotes were checked against the text by the filer.
date: '2026-12-08'
summary: >-
  Every minimal critical siphon is either drainable or self-replicable
  (autocatalytic); a positive network with no drainable siphon is
  persistent under mass action for every choice of rates; in a consistent
  network a set is critical iff drainable iff self-replicable, so
  weakly reversible networks without self-replicable siphons are
  persistent. Whether a self-replicable siphon that is also drainable
  survives is left open, as a "competition" the authors leave "vague".
---
<!-- inactive-ok-file: THEORY-2504 CLAIM-tmpq6a70 — Proposed; the expected reading this reading corrects, and the claim built on it -->

# NOTE-tmp20goq: Autocatalysis in Reaction Networks

## Contribution

A combinatorial account of the siphons that can threaten persistence. It
splits the critical siphons, those not protected by a conservation law,
into drainable ones (some reaction pathway lowers every member) and
self-replicable ones (some pathway raises every member, the authors'
autocatalysis), proves that a minimal critical siphon is at least one of
the two, and sharpens Angeli, De Leenheer and Sontag's sufficient
condition: no drainable siphon suffices for persistence, conservative or
not.

## Key insight

Extinction needs a siphon that the reactions can run down. In networks
where every reaction can be balanced by the others (consistent networks),
any siphon that can be run down can also be run up, so the obstacle to
proving persistence is a set that is at once drainable and autocatalytic,
and which side wins is a matter of rates the combinatorics does not see.

## Assumptions

- Positive reaction networks (Def. 2.3, p. 4), real stoichiometric
  coefficients allowed.
- Persistence (Def. 6.1, p. 18) is defined for mass-action kinetics and
  quantified over all rates: "for every choice k : R → R>0 of specific
  rates", no positive trajectory's limit set meets the boundary.
- Reaction pathways allow dilution: a reaction may fire in the presence of
  extra material that it returns (Def. 2.12, p. 7), so catalysts may be
  supplied for the purpose.

## Key results

- **Definitions** (Def. 3.1, p. 8): a siphon, as in [LIT-3567](../literature.d/LIT-3567.md); critical, no
  positive conservation law supported in the set; self-replicable, a
  pathway y →* y′ raising every member; drainable, one lowering every
  member.
- **Theorem 5.3** (p. 16): (1) a drainable or self-replicable set is
  critical; (2) "If T is a minimal critical siphon then it is either
  drainable or self-replicable"; (3) in a consistent network, critical,
  drainable and self-replicable coincide. The abstract: "every minimal
  critical siphon is either drainable or self-replicable; reaction
  networks without drainable siphons are persistent; and
  non-autocatalytic weakly-reversible networks are persistent".
- **Theorem 6.2** (p. 18): "If G has no drainable siphons then G is
  persistent." Its proof uses Angeli, De Leenheer and Sontag's boundary
  result ("[5, Proposition 1]") to find a siphon at an extinction point and
  shows it drainable.
- **Remark 6.4** (p. 20): "Many reaction networks with drainable siphons
  are nevertheless persistent"; when a minimal drainable siphon is also
  self-replicable "there is a competition between extinction and
  autocatalytic growth", and "We will leave this notion of “domination”
  vague at the moment".
- **Section 7** (pp. 20-23): a self-replicable siphon is a strictly
  catalytic set (Cor. 7.11), giving an elementary proof that weakly
  reversible networks with critical siphons are catalytic (Theorem 7.14,
  first proved by Gopalkrishnan in 2011).
- **Section 8** (p. 25): "The notion of self-replicable siphons ... appears
  to be cognate with the idea of autocatalytic sets", citing Hordijk and
  Steel (2004) among others; no theorem connects them.

## Concepts

- **Self-replicable set**: autocatalysis as a property of a set of
  species: the network can increase all of them at once.
- **Drainable set**: the network can decrease all of them at once.
- **Critical set**: no positive conservation law lives inside it.
- **Strictly catalytic set**: a set whose presence enables a conversion
  that no multiple of the bare reactants can make without it.

## Bearing on the record

- **[CLAIM-516](../claims.d/CLAIM-516.md).** In [CLAIM-516](../claims.d/CLAIM-516.md)'s model written as a reaction network
  (catalytic production per edge, decay per capacity), every nonempty set is
  critical and drainable, since decay can lower anything and nothing is
  conserved. So Theorem 6.2 never applies, and the network is never
  persistent in the paper's all-rates sense: some choice of rates
  extinguishes any of them, which is [CLAIM-516](../claims.d/CLAIM-516.md)'s "a cycle is necessary and
  not sufficient" in the paper's terms. A minimal siphon is
  self-replicable exactly when it contains a production cycle, a self-loop
  included ([CLAIM-tmpq6a70](../claims.d/CLAIM-tmpq6a70.md), checked in [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md)). So [CLAIM-516](../claims.d/CLAIM-516.md)'s
  necessary cycle is the paper's self-replicability, and its acyclic
  extinction is the case of a drainable siphon that is not self-replicable.
  The paper proves no extinction theorem for that case; [CLAIM-516](../claims.d/CLAIM-516.md) does,
  for its class. Theorem 5.3.3 does not apply to acyclic networks, which
  are not consistent (a capacity with no producer has decay and no
  production). The "competition" of Remark 6.4, left open, is the
  question [CLAIM-516](../claims.d/CLAIM-516.md) leaves to the rates and [CASE-189](../cases.d/CASE-189.md) illustrates.
- **[THEORY-2504](../theory.d/THEORY-2504.md)**, the expected reading, needs correction. Its title, that
  the sets which can go extinct together are autocatalytic, holds for
  consistent networks only (Theorem 5.3.3 with the proof of Theorem 6.2);
  in general the paper shows them drainable, which is weaker. Its
  persistence statement should read "no drainable siphon", not "no
  autocatalytic siphon". And its bearing on [CLAIM-516](../claims.d/CLAIM-516.md), that the structure
  by which a set sustains itself is the one by which it is lost together,
  does not fit [CLAIM-516](../claims.d/CLAIM-516.md)'s acyclic case, whose extinction sets are drained
  and not self-replicable.
- **[QUESTION-580](../questions.d/QUESTION-580.md).** Background: the paper's autocatalysis is a property of
  species sets under consumption and production, and its catalysis (Section
  7) is enablement of a conversion, neither of which separates a catalyst
  conserved at the time scale of its reaction from a reactant. It gives no
  purchase on organizational closure.

## Limitations

- The persistence conjecture (weakly reversible implies persistent)
  remains open; the paper reduces it, it does not settle it.
- All dynamics are mass-action; the combinatorial results hold for any
  network, but the persistence theorem is proved for mass action.
- The connection to autocatalytic sets in the RAF sense is asserted as a
  cognate notion, not proved.

## Open questions

When does self-replication "dominate" draining (Remark 6.4)? For
[CLAIM-516](../claims.d/CLAIM-516.md)'s class the answer is a rate threshold, as in [CASE-189](../cases.d/CASE-189.md) and the
two-cycle of [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md) (persisting at production rate 1.1 against decay
1, dying at 0.9).
