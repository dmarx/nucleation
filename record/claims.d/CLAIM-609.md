---
number: 609
status: Active
formerly:
- CLAIM-tmp5iqbr
title: 'Bond stiffness never redirects zero-mode force'
short_label: "Stiffness can't redirect"
statement: >-
  In a central-force network at a stable ground state, the external force
  that couples to a linear zero mode u is (T + λI)u, with T the prestress
  matrix and λ the regularizer, so bond stiffness never redirects it, and as
  λ goes to zero, wherever Tu is not zero, its direction tends to that of
  Tu, which is supported only on the nodes of prestressed bonds; prestress
  carried by a cluster that every zero mode moves rigidly redirects nothing
version: 3
history:
- version: 2
  date: '2026-11-06'
  note: >-
    Promoted at the status review's ruling (the owner delegated these rulings),
    under ADR-057: a demonstrated claim, proved in one line (H = CᵀKC + T, so (H
    + λI)u = (T + λI)u when Cu = 0). Its only edge is corroborated_by
    THEORY-1414, which is Active. The localization clause is hedged to Tu not
    zero under the kind 3. Read as the force's direction, the old clause was met
    by the claim's own check: on network A of
    scratch/formal/rocks_mehta_check.py, the braced strip, Tu = 0, and the force
    λu lies mostly off the prestressed nodes at every λ (a share of 0.48 to
    0.95). The body already said "whenever Tu ≠ 0". The twenty-eighth pass's
    second check, which re-ran the script, missed it. The defeated_if's third
    clause is hedged to match, and a clause for the rigid-cluster statement,
    which had none, is added. The script's own check of the identity was
    circular, since it built H as CᵀKC + T; the twenty-ninth pass added a
    finite-difference Hessian of the network's energy. Re-run: it matches CᵀKC +
    T to at most 2.3e-10 in all twelve runs, and (H_fd + λI)u = (T + λI)u for
    every u in ker C. Two wrong-T controls fail as they must in all four
    prestressed runs: omitting T, and the projector b̂b̂ᵀ in place of I − b̂b̂ᵀ.
    At the level of the force, the wrong projector breaks the identity on
    network B, where Tu ≠ 0, and cannot do so on network A, where Tu = 0. Old
    title: 'In a central-force network at a stable ground state, the external
    force that couples to a linear zero mode u is (T + λI)u, with T the
    prestress matrix and λ the regularizer, so bond stiffness never redirects
    it, and as λ goes to zero it is supported only on the nodes of prestressed
    bonds; prestress carried by a cluster that every zero mode moves rigidly
    redirects nothing'. Old third clause of the condition: "or in which, as λ
    goes to zero, it has a component on a node incident to no prestressed bond".
- version: 3
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-423, at the reading review of 2026-11-11 (by
    question; ADR-091). The question asks for an independent
    derivation, on networks other than the paper's two, that prestress
    breaking a symmetry "redirects and localizes those forces while
    leaving the linear zero modes unchanged". This claim derives it
    for any central-force network: the force is (T + λI)u, "so bond
    stiffness never redirects it", and as λ goes to zero it tends to
    Tu, "supported only on the nodes of prestressed bonds". The
    question's note of 2026-11-06 already names it. Its line,
    realizability, is the question's first line (ADR-085). No other
    change.
role: thesis
warrant: demonstrated
defeated_if: >-
  A central-force network at a stable ground state, with prestress a state
  of self-stress, in which the force mapped by the susceptibility onto a
  linear zero mode u differs from (T + λI)u; or in which, with zero
  prestress, some choice of stiffnesses makes that force not parallel to
  u; or in which, with Tu not zero, the direction of that force keeps, as
  λ goes to zero, a component on a node incident to no prestressed bond;
  or in which prestress carried by a cluster that every zero mode moves
  rigidly makes Tu nonzero on that cluster. Also defeated if it only restates a result the
  record already holds; THEORY-1414's Theorem 1 gives the bijection but
  never writes the force in terms of T.
tags:
- natural-sciences
- mathematics
date: '2026-11-06'
line:
- realizability
summary: >-
  The status review's own result, from reading Rocks and Mehta in full
  ([NOTE-1557](../notes.d/NOTE-1557.md)). It sharpens [THEORY-1414](../theory.d/THEORY-1414.md): there, prestress redirects and
  localizes the exciting force on two worked networks. Here, for any
  central-force network, the force is (T + λI)u. Stiffness drops out, and
  the localization is general in the limit. It is proved in one line and
  checked numerically in scratch/formal/rocks_mehta_check.py. The
  coordinator re-ran the script and checked the identity by hand.
  Promoted by the twenty-ninth status review, which made the script's
  check independent with a finite-difference Hessian. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
bears_on:
- QUESTION-423
---
<!-- pattern-ok-file: retired-citations CLAIM-1791 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-609: Bond stiffness never redirects zero-mode force

## The claim

Take Rocks and Mehta's setting ([NOTE-1557](../notes.d/NOTE-1557.md)). The compatibility matrix is C, with C_αi = ∂ℓ_α/∂u_i. The stiffness is K. The prestress t^ps is a state of self-stress, and its prestress matrix is T_ij = Σ_α t^ps_α ∂²ℓ_α/∂u_i∂u_j. The Hessian is H = CᵀKC + T, positive semidefinite at a stable ground state. The node susceptibility is ∂u/∂f = [H + λI]⁻¹. By their Theorem 1, the force f that produces a linear zero mode u (Cu = 0) is f = [∂u/∂f]⁻¹u.

**Derivation.** f = (H + λI)u = CᵀK(Cu) + Tu + λu = (T + λI)u.

- **Stiffness drops out.** K enters only through Cu, which is zero. With zero prestress, f = λu for every K, so the force is parallel to its mode whatever the stiffnesses.
- **Localization.** ∂²ℓ_α/∂u_i∂u_j vanishes unless i and j are endpoints of bond α. So T, and with it Tu, is supported on the nodes of bonds with t^ps_α ≠ 0. As λ goes to zero, f/|f| tends to Tu/|Tu| whenever Tu ≠ 0. For a central-force bond, ∂²ℓ/∂u² acts on the relative displacement as (I − b̂b̂ᵀ)/ℓ, so the force is the prestress times the transverse relative motion of the prestressed bonds.
- **Rigid clusters.** If every zero mode moves a self-stressed cluster rigidly, each bond's relative displacement in it is a translation or a rotation. A translation gives zero transverse motion. A rotation gives a transverse term t ω b̂⊥ per bond, and these sum to zero at each node because the tensions balance there. So Tu = 0 on that cluster, and f = λu.

**Check.** scratch/formal/rocks_mehta_check.py (python3 -I) runs two networks that are not the paper's, with heterogeneous stiffness, at λ = 1e-3 and 1e-6, with zero-prestress controls. f = (T + λI)u holds in all twelve runs. With stiffness varied and no prestress, |cos(u, f)| = 1. Prestress on a rigid braced cell leaves |cos| = 1. There Tu = 0, so the force stays λu and lies mostly off the prestressed nodes at every λ. On a pinned grid whose straight row carries tension, |cos| = 0.53, and the share of f off the row's nodes falls from 0.0012 at λ = 1e-3 to 0 at λ = 1e-6. The coordinator of the twenty-eighth status review re-ran it and checked the identity by hand. The twenty-ninth added a finite-difference Hessian of the network's energy, which matches CᵀKC + T to at most 2.3e-10 and gives (H_fd + λI)u = (T + λI)u in all twelve runs; two wrong-T controls, T omitted and the projector b̂b̂ᵀ in place of I − b̂b̂ᵀ, fail on both prestressed networks.

## What it does not say

- That stiffness does not matter to the response. It shapes everything outside the zero modes, the zero-energy modes and the energetic stiffness. Only the force that excites a linear zero mode is blind to it.
- That the limit is the physics at every λ. At finite λ the force carries the λu part as well.
- Anything beyond linear order: whether prestress stabilizes, or whether zero modes extend to finite motions.

## Bearing

It sharpens the reading of Rocks and Mehta ([THEORY-1414](../theory.d/THEORY-1414.md)). Their two worked networks show the localization, and this result says why it must happen whenever prestress acts transversely on a zero mode. It also qualifies the record's mechanical analogy for [CLAIM-345](CLAIM-345.md): which force excites a mode depends on prestress, not on stiffness.

## Note of 2026-12-04: the turns on autonomy, intention, sovereignty and the engineering of susceptibility

A takes this claim as a physical model of retained organization
redirecting susceptibility. Which force couples to a zero mode is set by
prestress, an established relation in the network, not by bond stiffness.
A's organizational analogue: a commitment or acquired regulatory
structure can make an otherwise inconsequential intervention effective,
which changing component strengths does not reproduce. The local
formalization is [CLAIM-1791](CLAIM-1791.md).
