---
number: 2443
status: Proposed
formerly:
- THEORY-tmpglv7r
promote_when: >-
  A reading of the full text confirms that the four axioms are stated as
  the abstract gives them and that the worked example with j ≠ id, T ≠ id
  and proper admissibility does what the conclusion says: closure fails
  in the ambient model and holds after viability localization, with the
  boundary produced by the organization rather than fixed by the choice of
  j. A result about whether the definition is the right one for living
  systems does not settle this; the title asserts only that the definition
  can be given.
warrant: demonstrated
defeated_if: >-
  The axioms prove inconsistent, Lemma 1 or Lemma 2 fails as stated, or
  the worked example's closure after localization turns out to hold only
  because j discards the repair branches that fail, so that the modality,
  and not the system's own production, makes the system closed.
title: 'Autopoiesis can be defined as viability-localized self-production in a topos'
short_label: "Viable self-production"
version: 1
tags:
- philosophy-of-biology
- mathematics
- complex-systems
date: '2026-12-04'
source:
- LIT-3515
bears_on:
- QUESTION-086
statement: >-
  Segura defines an autopoietic system in an elementary topos as an
  organization A with a production-and-repair monad T, a realization
  α: T(A) → A, a boundary production β: T(A) → ∂(A) and a boundary
  admissibility predicate, such that, after localization at a
  Lawvere–Tierney viability topology j, realization is an isomorphism,
  the boundary is produced, production respects admissibility (equivalently,
  admissibility is j-dense) and a viable global regime exists; on cellular
  sheaves over finite tissues, closure reduces to equalizer or kernel tests
  and cyclic tissues show local-to-global obstructions
summary: >-
  Segura's account ([LIT-3515](../literature.d/LIT-3515.md)), skimmed from the article preview in
  [NOTE-2435](../notes.d/NOTE-2435.md): autopoiesis as closure of self-production, boundary
  included, at a declared scale of viability. Filed as the formal reading
  behind [TERM-249](../terms.d/TERM-249.md). Its warrant is the paper's own proofs, of which the
  preview shows Lemma 1's and Proposition 1's.
---
<!-- pattern-ok-file: retired-citations TERM-249, DISTINCTION-018 — new; this filing's work, reading and term -->

# THEORY-2443: Autopoiesis can be defined as viability-localized self-production in a topos

## Source

Juan J. Segura (2026), "Autopoiesis as viability-localized self-production
in a topos", *BioSystems* 265, 105808, [LIT-3515](../literature.d/LIT-3515.md), skimmed from the
publisher's preview in [NOTE-2435](../notes.d/NOTE-2435.md).

## The account

Autopoiesis "characterizes living organization by closure: a system
maintains itself by producing and repairing the components — and crucially
the boundary/interface conditions — that realize the network of production
that produces them." The paper turns that into four axioms (AP1–AP4) over
a topos. Its design constraints are a viability semantics in the logic
(D1), a boundary that the organization produces and that constrains it
(D2), and computable diagnostics on finite models (D3).

What could have come out otherwise: in the worked example, closure fails in
the ambient model and holds only after localization, so the modality "can
strictly change closure status". The finite-tissue reduction makes closure
a kernel computation that a given model passes or fails.

## What it does not show

- **That a living system is autopoietic.** The definition tests a model
  "relative to an externally calibrated notion of viability", and neither
  j nor T is observable. Whether an organism satisfies the axioms depends
  on a model and a choice of j the paper does not supply.
- **That autopoiesis gives the system norms of its own.** The axioms are
  all-or-nothing at a given j, as [THEORY-1166](THEORY-1166.md) says of autopoiesis
  generally; the viability modality is the analyst's scale, not the
  system's capacity to regulate itself toward it.
- **Anything about how an organization forms or changes.** Proposition 2
  shows autopoiesis survives viability-equivalent rewiring; nothing says
  how a new capacity is acquired ([DISTINCTION-018](../distinctions.d/DISTINCTION-018.md)).

## Note of 2026-12-08: the companion papers, from their abstracts, and Brown and Vittadello

[LEAD-393](../leads.d/LEAD-393.md)'s run could not read Segura's second paper ([LIT-3532](../literature.d/LIT-3532.md), Unfetched:
SSRN's Cloudflare challenge, 2026-12-08) and did not retry the probes paper
([LIT-1030](../literature.d/LIT-1030.md)). Their abstracts, read through PubMed and Europe PMC, say how the
author places this definition. The second paper takes AP1–AP4 as given and
asks a "second-stage question", whether a repair relation calibrated in one
context stays adequate in another, "deliberately stopping short of claiming
full AP1-AP4 validation". The probes paper calls its result "not an
observational redefinition of autopoiesis". Neither abstract bears on this
theory's `promote_when`, which needs the full text of [LIT-3515](../literature.d/LIT-3515.md).

Brown and Vittadello ([LIT-3538](../literature.d/LIT-3538.md), [NOTE-2465](../notes.d/NOTE-2465.md)) make closure relative to the
grain of a model, as this definition makes it relative to the viability
topology j: in both, a system can fail closure at one level of description
and meet it at another (their autocatalytic set at two grains; the worked
example here before and after localization). Parallel, no edge. The note is
the assistant's (Claude, in this session).
