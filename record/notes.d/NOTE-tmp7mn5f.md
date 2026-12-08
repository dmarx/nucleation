---
status: Read
paper: LIT-3570
title: 'Universal motifs and the diversity of autocatalytic systems'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-399 on 2026-12-08 from the authors' deposit in HAL,
    hal-03008600v1 (hal.science/hal-03008600/document, submitted 1
    November 2021): the published version with its SI Appendix, 36 PDF
    pages. Main text read in full; SI Appendix A (terminology, including
    A.3.c on autonomy and siphons), B.1-B.3 (the derivation of the cores,
    Propositions 1-7 and Theorem 1, read for statements and the short
    proofs) and D.5 (RAF sets) read; the remaining SI (branching-process
    derivations, simulations, the formose and GARD analyses) skimmed. The
    2021 correction to the SI (doi:10.1073/pnas.2118230118) was not seen.
    Route: Europe PMC's REST fullTextXML for PMC7568248 returned HTTP 500
    on 2026-12-08 (the record is flagged not open access) and NCBI efetch
    says the publisher does not allow the full text in XML; pnas.org was
    not tried. Section names are cited, the deposit's page layout being
    two-column. The quotes were checked against the text by the filer.
date: '2026-12-08'
summary: >-
  Autocatalysis is defined on a stoichiometric submatrix: an autonomous
  motif (each reaction has a reactant and a product in it) some
  combination of whose reactions raises every member. Its minimal motifs,
  the cores, are square and invertible, strongly connected, with one
  reactant per reaction, and fall into five types; written so that no
  species is both reactant and product of one reaction, no core has a
  self-loop, so a self-catalysing species is a cycle of at least two.
  Viability depends on rates and on core type.
---
<!-- inactive-ok-file: THEORY-2498 THEORY-2480 CLAIM-tmptl3mq ARG-tmpby9ai CLAIM-956 CLAIM-958 — Proposed or new; the expected reading this reading corrects, the expected RAF reading, the claim on catalytic closure, the support judgement, and the two readings of the closing-nucleus loop -->

# NOTE-tmp7mn5f: Universal motifs and the diversity of autocatalytic systems

## Contribution

A stoichiometric definition of catalysis (allocatalysis) and autocatalysis
for any subnetwork of a reaction network, a complete classification of the
minimal autocatalytic motifs ("cores") into five types, a branching-process
analysis of their survival under degradation, and multicompartment
autocatalysis, in which a network with no core in one compartment acquires
one when coupled across compartments.

## Key insight

Autocatalysis is a property of a matrix, not of a mechanism: a motif is
autocatalytic when its submatrix is autonomous and its image contains a
strictly positive vector, and such matrices have rigid minimal forms. Whether
the autocatalysts actually amplify is a separate, kinetic question.

## Assumptions

- **Non-ambiguity** (main text, "Stoichiometric matrix and reaction
  vectors"): each catalytic process is written as steps "so that a
  participating species is either a reactant or a product" of each
  reaction; "We call this convention non-ambiguity and assume henceforth
  that it is respected." So A + B → 2B is written A + B → AB → 2B.
- **Autonomy**: every reaction of the motif has at least one reactant and
  one product in the motif. It "is similar to the siphon concept in Petri
  Nets", and for reversible networks equivalent to it (SI A.3.c).
- External species (food, waste) may be chemostatted.
- Viability analysis: first-order (dilute) autocatalysis, a branching
  process with fixed step probabilities.

## Key results

- **Criterion for autocatalysis** (main text): a submatrix ν̄ that is
  autonomous and has a reaction vector g with every coordinate of ν̄·g
  strictly positive, "or equivalently, ν̄ has no mass-like conservation
  laws" (by Gordan's theorem).
- **Cores** ("Autocatalytic cores"; SI Propositions 1-5): a core's matrix
  is square and invertible; every species is the solitary reactant of
  exactly one reaction; "a single core species may react with itself"
  (twice, as in 2X), but no reaction takes two different core species; "A
  core is strongly connected" (Prop. 4) and "every species is involved in a
  cycle" (Prop. 5). Reaction graphs are "weighted directed hypergraphs
  without self-loops" (SI B.1).
- **Five types** (Theorem 1, SI B.3): cores "belong to five categories,
  denoted as Type I to Type V"; "Type I consists of a single graph cycle
  that is weight-asymmetric", Types II-V of two or three overlapping graph
  cycles whose proper subcycles are allocatalytic (weight-symmetric). Every
  core contains a fork, a reaction with one reactant and two products.
  Known systems (formose, Calvin cycle, reverse Krebs, GARD, chemical
  amplification) contain Types I-III; no example of IV or V is known.
- **Viability**: "Stoichiometric conditions do not guarantee that
  autocatalysts within motifs amplify." For an irreversible Type I cycle
  with doubling probability p₂, the extinction probability is 1/p₂ − 1 when
  p₂ ≥ 1/2 and 1 otherwise (eq. S7, generalizing King and Bagley et al. to
  reversible steps). Among five six-species cores, the Type V core "tolerates
  the lowest specificity ζ before extinction, sustaining almost three times
  higher failure rates 1−ζ than" the Type I cycle (Fig. 3); viability "is
  notably increased by internal catalytic cycles" (abstract). "Viability
  results from a competition between reactions that produce autocatalysts
  and side-reactions such as degradation" (Discussion).
- **RAF sets** (main text and SI D.5): catalytic cycles written compactly as
  single reactions "form irreducible RAF-sets"; but "RAF-sets require a
  level of coarse-graining without intermediates to define catalysis in
  terms of single catalysts", in which "allocatalysts in the same
  allocatalytic cycle are represented by a single species", and "the level
  of description is critical in assessing whether a network is a RAF-set or
  not."
- **Multicompartment autocatalysis** (Fig. 4): a two-reaction network with
  no core gains a Type II core when duplicated in two compartments coupled
  by selective exchange; survival needs exchange to outpace degradation.

## Concepts

- **Allocatalysis**: catalysis whose catalysts end the cycle unchanged in
  number; a reaction cycle of the motif that is not a cycle of the whole
  network.
- **Autocatalytic core**: a minimal autocatalytic motif.
- **Weight-asymmetric cycle**: a graph cycle whose product coefficients
  multiply to more (or less) than its reactant coefficients.

## Bearing on the record

- **[CLAIM-516](../claims.d/CLAIM-516.md), its last clause** (a one-member cycle is not closure).
  [LEAD-399](../leads.d/LEAD-399.md) asked whether any core is a single species catalysing its own
  production. None is, under the paper's convention: a core is strongly
  connected, without self-loops, and a catalyst cannot be reactant and
  product of one reaction, so the record's self-loop (B makes more B from
  food) is written A + B → AB → 2B, a two-species Type I core {B, AB}. The
  single-species autocatalytic loop survives only in the compact notation
  the paper sets aside (it cites Bagley et al.'s loop of n = 1). So the
  minimal cores' count of species does not test [CLAIM-516](../claims.d/CLAIM-516.md)'s clause: the
  second member of a Type I core is the catalyst's own bound intermediate,
  not a second constraint. This is a correction of the expected reading
  [THEORY-2498](../theory.d/THEORY-2498.md), which had the smallest type "a single reaction that
  consumes one copy of a species and returns two".
- **[CLAIM-516](../claims.d/CLAIM-516.md), "a cycle is necessary and not sufficient".** Corroborated
  independently, in a stochastic setting: every core contains a cycle
  (Prop. 5) and is strongly connected, and a core goes extinct with
  certainty when its doubling probability is below one half (eq. S7). The
  paper's "competition" between production and degradation is [CLAIM-516](../claims.d/CLAIM-516.md)'s
  rate dependence. [ARG-tmpby9ai](../arguments.d/ARG-tmpby9ai.md) states this support.
- **[QUESTION-580](../questions.d/QUESTION-580.md).** Bears on it in two ways. The paper's warning that RAF
  status depends on the level of description means catalytic closure in
  Hordijk and Steel's sense is not invariant under writing a catalytic step
  out in full, while the stoichiometric core is. And the record's
  undecided mapping ([LEAD-399](../leads.d/LEAD-399.md): do capacities map onto species or onto
  catalysts?) has an answer on the paper's side: a catalyst is an
  allocatalytic cycle of species, so a constraint corresponds to a
  weight-symmetric cycle, not to a species. The paper does not discuss time
  scales, so it does not decide whether a core's allocatalysts are
  conserved at the time scale of the steps they enable, which [CLAIM-395](../claims.d/CLAIM-395.md)
  needs. See [CLAIM-tmptl3mq](../claims.d/CLAIM-tmptl3mq.md) for the RAF side.
- **[THEORY-2480](../theory.d/THEORY-2480.md)** (the expected RAF reading). The paper confirms, at second
  hand, the RAF definition, and adds the coarse-graining caveat.
- **[CLAIM-956](../claims.d/CLAIM-956.md) and [CLAIM-958](../claims.d/CLAIM-958.md)** (the closing-nucleus loop read as closure and
  as autocatalysis): background; autocatalysis in the paper's sense is
  checkable on a stoichiometric matrix, which those claims could be posed
  in.

## Limitations

- Stoichiometric conditions are "necessary but not sufficient" for
  catalysis, which must also accelerate the net reaction (main text).
- The viability results are for first-order, dilute regimes and fixed
  transition probabilities; no deterministic persistence theorem is
  proved.
- Types IV and V are found only in the classification, not in chemistry.

## Open questions

Whether a core's internal allocatalytic cycles, which raise its viability,
are what separates a closed organization of constraints from a mere
self-amplifying set; the paper does not ask it.
