---
status: Skimmed
paper: LIT-tmpuoxsv
title: 'Segura — Autopoiesis as viability-localized self-production in a topos'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read from the text of the publisher's article preview page, pasted by
    the owner into the session on 2026-12-04 and kept verbatim in the
    session's scratchpad. What was read: the highlights, the abstract, the
    whole introduction, and the section snippets the page shows:
    Definitions 2, 3 and 7 (Definition 7 cut off within AP2, so AP3 and
    AP4 are known only from the abstract), Lemma 1 with the start of its
    proof, Propositions 1 to 3 (Proposition 2 cut off in its conditions,
    Proposition 3 in its statement), the boundary extractor for sheaf
    models, and the beginnings of the worked examples and the conclusion.
    Not read: the preliminaries, Lemma 2, the glossary box's table, both
    worked examples in full, the discussion of borderline systems, and
    nine of the seventeen references. Hence Skimmed.
date: '2026-12-04'
summary: >-
  Segura defines autopoiesis in a topos: production and repair as a monad,
  viability as a Lawvere–Tierney modality fixing the scale at which closure
  is asserted, and boundary production and admissibility as explicit data;
  four axioms say when a system is autopoietic, and on finite tissues
  closure becomes an equalizer or kernel test. Skimmed from the preview;
  the worked examples and most proofs were not available.
---
<!-- inactive-ok-file: THEORY-tmpglv7r TERM-tmpziy7v DISTINCTION-tmpamkfw THEORY-666 LIT-1030 LIT-1656 — new, Proposed, Unfetched or Unavailable; this filing's entries and the readings it is set beside -->

# NOTE-tmp9s5pu: Segura — Autopoiesis as viability-localized self-production in a topos

## Contribution

A definition of autopoiesis precise enough to test. Production and repair
are a monad with a realization map; viability is an internal modality, so
closure is asserted at a declared operational scale rather than with a
tolerance added afterwards; and the boundary is part of the data, produced
by the organization and constraining it. On finite tissues the axioms give
computable closure tests and obstruction signals.

## Key insight

Whether a system closes on itself depends on the scale of viability at
which one asks. The paper makes that scale part of the logic: a
Lawvere–Tierney topology j and its localization a_j. A system can fail
closure in the ambient model and pass it after localization, because
repair branches that make no difference to viability are discarded there
("Why j is not optional").

## Assumptions

- A topos ℰ, a viability topology j with left-exact localization
  a_j: ℰ → Sh_j(ℰ), a monad (T, η, μ) for production and repair, and a
  boundary extractor (∂, r).
- Viability is supplied from outside: the semantics tests "closure
  relative to an externally calibrated notion of viability" (introduction).
  The paper does not say how j is chosen, and "does not claim that j or T
  are directly observable objects".
- The finite-tissue examples assume a chosen boundary sub-tissue B ⊂ X.

## Key results

- **Definition 7 (autopoietic system).** A quadruple (A, α, β, m): A the
  organization, α: T(A) → A a T-algebra ("realization"), β: T(A) → ∂(A)
  boundary production, m: C ↪ ∂(A) a boundary admissibility predicate,
  such that (AP1) "Organizational closure (viability-local): a_j(α) is an
  isomorphism in Sh_j(ℰ)"; (AP2) the boundary is produced in the viability
  semantics; and, from the abstract, (AP3) "constraint-respecting
  production via admissibility" and (AP4) "existence of at least one
  viable global regime". The snippet stops inside AP2.
- **Lemma 1.** Localization preserves the admissible subsystem: with A_C
  the pullback of m along r_A, a_j(A_C) ≅ a_j(A) ×_{a_j(∂A)} a_j(C). The
  proof shown is that a_j is left exact and so preserves pullbacks, which
  is correct as far as it goes.
- **(AP3) is j-density of admissibility under (AP1)** (abstract;
  Lemma 2, not shown).
- **Proposition 1.** An autopoietic system has a_j(α) an isomorphism and a
  global section of a_j(A_C): "exactly (AP1) and (AP4)".
- **Proposition 2 (invariance under viability-equivalent rewiring).** A
  morphism f: A → A′ that is an isomorphism after localization, with T
  preserving j-equivalences and compatible α′, β′, m′, carries
  autopoiesis across. The statement is cut off; the conclusion is
  inferred from the title.
- **Proposition 3.** On the 1-simplex, global sections are an equalizer,
  and a kernel in the linear case: "On the simplest tissue, closure
  reduces to an equalizer/kernel computation."
- **Worked example (conclusion).** With j ≠ id, T ≠ id and proper
  admissibility, the admissible pullback becomes equivalent to A after
  localization, a_j(A_C) ≅ a_j(A). Not read.

## Concepts

- **autopoiesis** — "a network of processes that produces the components
  that regenerate the network and, in doing so, produces a boundary that
  constitutes the system as a unity" (after Varela et al. 1974; Maturana
  and Varela 1980). Fixed for the record as [TERM-tmpziy7v](../terms.d/TERM-tmpziy7v.md).
- **viability-local closure** — closure asserted after localization at the
  viability modality, not in the ambient model.
- **boundary admissibility** — a predicate on boundary states that
  production must respect, so the boundary constrains what produces it.
- **obstruction signal** — on a loopy tissue, the failure of local closure
  data to glue into a global section.

## Connections

- **Varela, Maturana and Uribe 1974; Maturana and Varela 1980** (the latter
  [LIT-1656](../literature.d/LIT-1656.md), Unavailable) are the sources of the classic sense it
  formalizes.
- **Montévil and Mossio 2015** ([LIT-582](../literature.d/LIT-582.md), read in [NOTE-468](NOTE-468.md)) is the
  closure-of-constraints program, which the paper names as related and
  distinct: closure of constraints on processes, where this paper closes
  production with a produced boundary.
- **Nomura 2001** gave an earlier category-theoretic description in
  Rosen's frame; not held.
- **[LIT-1030](../literature.d/LIT-1030.md)**, the same author's "Experimental probes of autopoietic
  self-maintenance", cites this paper; with "Viability-localized
  autopoiesis II", not held, it is the empirical side the introduction
  defers to a companion manuscript.

## Bearing on the record

- **[TERM-tmpziy7v](../terms.d/TERM-tmpziy7v.md) (autopoiesis).** The term's sense, filed with this
  reading. The paper is drawn on for the boundary's place in the
  definition and for closure at a declared scale of viability.
- **[DISTINCTION-tmpamkfw](../distinctions.d/DISTINCTION-tmpamkfw.md) (autopoiesis against self-formation).** The
  paper's invariance under viability-equivalent rewiring (Proposition 2)
  is the formal form of the point the distinction relies on: autopoiesis
  survives change to the system that leaves its viability-relevant
  organization the same. Nothing in the four axioms asks for a new
  capacity, which [TERM-099](../terms.d/TERM-099.md) requires.
- **[TERM-070](../terms.d/TERM-070.md) (organizational closure).** A parallel, not evidence: AP1 is
  called organizational closure, but it is closure of production up to
  viability, while [TERM-070](../terms.d/TERM-070.md) is closure of constraints. A dated note on
  [TERM-070](../terms.d/TERM-070.md) says how they differ.
- **[THEORY-1166](../theory.d/THEORY-1166.md) (graded norms need adaptivity, not autopoiesis).** The
  paper's axioms are all-or-nothing: a system is autopoietic at j or not.
  That fits Di Paolo's reading of autopoiesis as conservation. The
  viability modality is not adaptivity; it is the analyst's scale, not a
  capacity of the system to detect and reverse tendencies toward its
  boundary. A contrast that supports the theory's premise; no edge.
- **[THEORY-666](../theory.d/THEORY-666.md) (autopoiesis gives organisms intrinsic purpose).** No
  bearing on whether autopoiesis grounds purpose; the paper is silent on
  teleology.
- **[QUESTION-086](../questions.d/QUESTION-086.md) (telling two matching systems apart by whether their own
  processes generate their constraints).** Evidence on how the question
  could be operationalized: a closure test on a model at a declared
  viability scale distinguishes a system whose realization is invertible
  from one whose repair comes from outside, without a behavioural
  difference. It does not answer the question, since it tests a model, and
  j is supplied by the modeller. Hence `bears_on` from [THEORY-tmpglv7r](../theory.d/THEORY-tmpglv7r.md) and
  a dated note on the question.

## Limitations

- **Read in part.** The proofs, the worked examples and the borderline
  cases were not read, and AP2 to AP4 are known only from the abstract.
- **The scale is the modeller's.** Closure is relative to j, and the paper
  gives no principle for choosing it. A choice of j that discards every
  repair branch that fails could make closure hold by construction; the
  worked example would have to be read to see how it guards against
  this.
- **Boundary chosen by hand.** In the sheaf models the boundary
  sub-tissue is chosen, so whether the system produces *its own* boundary
  is fixed partly by that choice.
- **No account of change.** The definition says when an organization
  closes, not how it becomes one or changes into another. That is outside
  its aim, and it is why it cannot stand in for self-formation
  ([DISTINCTION-tmpamkfw](../distinctions.d/DISTINCTION-tmpamkfw.md)).
