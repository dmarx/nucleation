---
status: Read
paper: LIT-tmp87u4s
title: 'Welty and Guarino — Supporting ontological analysis of taxonomic relationships'
version: 1
history:
- version: 1
  date: '2026-12-14'
  note: >-
    Read in full by a delegated reader, 2026-12-14, from the publisher's
    PDF (Data & Knowledge Engineering 39 (2001) 51-74) on the site of the
    authors' lab, the Laboratory for Applied Ontology (ISTC-CNR),
    http://www.loa.istc.cnr.it/old/Papers/dke2001.pdf (a research group's
    page, ADR-074), fetched with curl, HTTP 200, no challenge. The text
    conversion dropped the modal operators and the meta-property signs;
    Definitions 1-3 (p. 57), constraints (6)-(11) (p. 61), Table 2 (p. 62)
    and Table 3 (p. 69) were read from page images. Figures 1-8 (diagrams
    and screenshots of the checker) were not read. A file named `dke.pdf`
    in the same listing was another paper and was not used.
date: '2026-12-14'
summary: >-
  The fullest formal statement of the four meta-properties: rigidity in a
  temporal modal logic, identity criteria as sameness formulas, unity as
  being a whole under a single relation (with anti-unity), and external
  dependence; five subsumption constraints and the disjointness of
  properties with incompatible identity or unity criteria; a stratified
  ontology of entities constituted by one another; and a CLASSIC-based
  checker, shown on the cleaning of an example taxonomy.
---

<!-- inactive-ok-file: THEORY-589 — Proposed; the reading that classical mereology is contested, which bears on the unity formalization -->

# NOTE-tmp85hhg: Welty and Guarino — Supporting ontological analysis of taxonomic relationships

## Contribution

Extends the authors' ER-2000 paper (a mention): updates the formal
definitions "in light of" criticisms by Kaplan and by Gangemi and
colleagues (p. 52), adds unity and anti-unity formally, states the
constraints for all four meta-properties, sets out a four-layer
methodology (meta-properties, kinds of property, backbone and
stratification, top-level ontology), and describes a description-logic
system that checks the constraints.

## Key insight

Incompatible identity or unity criteria mean two entities where one was
conceived: "the recognition of multiple entities, based on incompatible
identity or unity criteria, where usually only one entity is conceived"
(p. 64), the higher constituted by and co-located with the lower.

## Assumptions

- First-order logic with identity, with a temporal argument where needed;
  "the identity relation will be assumed as time invariant: if two things
  are identical, they are identical forever" (p. 56).
- S5 with the Barcan formula over possibilia; "Worlds will be considered
  'histories' rather than 'snapshots'"; E(x,t) for actual existence
  (p. 56).
- Properties restricted to "discriminating properties" (pp. 56-57).
- Simons's part axioms, with weak supplementation (Table 1, p. 59).

## Key results

- **Rigidity** (p. 57, from the image): "Definition 1. A rigid property is
  a property that is essential to all its instances, i.e., a property φ
  such that: □(∀xt φ(x,t) → □∀t' φ(x,t'))"; non-rigid, "◇(∃x,t φ(x,t) ∧
  ◇∃t' ¬φ(x,t'))"; anti-rigid, "□(∀xt φ(x,t) → ◇∃t' ¬φ(x,t'))". "An
  anti-rigid property must possibly change, however there is no requirement
  that for each individual it does actually change" (p. 57); "we can show
  that anti-rigidity is inherited" (p. 58).
- **Existence set aside** (p. 58): "Rigidity is also intuitively tied to
  existence, however we leave this philosophical discussion for future
  work."
- **Identity** (pp. 58-59): an IC is "a sameness formula Σ" satisfying a
  necessary clause (3) or a sufficient clause (4), "excluding trivial
  cases"; these formulae "may only be heuristics for identity". "Definition
  5. Any property carries an IC iff it is subsumed by a property supplying
  this IC (including the case where it supplies the IC itself)."
- **Unity** (pp. 59-60): "something is a whole if there exists a division
  such that all its members are connected to each other and to nothing
  else"; "Definition 9. A property φ carries a unity condition iff there
  exists a single relation ω such that each instance of φ is necessarily a
  whole under ω"; "Definition 10. A property has anti-unity if every
  instance of the property is not necessarily a whole." Unity is
  topological, morphological or functional.
- **Dependence** (p. 60): Definition 11, Simons's notional dependence, "only
  an approximation of the more general notion of extrinsic (or relational)
  property"; constitution "refers to the substance of which an entity is
  made" and "is commonly confused with subsumption" (pp. 60-61).
- **Constraints** (p. 61, from the image): "φ~R must subsume ψ~R" (6); "φ+I
  must subsume ψ+I" (7); "φ+U must subsume ψ+U" (8); "φ~U must subsume ψ~U"
  (9); "φ+D must subsume ψ+D" (10); "Properties with incompatible ICs/UCs
  are disjoint" (11).
- **Kinds of property** (p. 62): Table 2 reproduces the eight kinds of
  [LIT-tmpomwny](../literature.d/LIT-tmpomwny.md), on rigidity, identity, own identity and dependence, with no
  unity column.
- **Stratification** (pp. 64-65): levels marked +ME (mereologically
  extensional identity), +UT, +UM and +UF (topological, morphological,
  functional unity); "other types of identity and unity conditions can be
  conceived that would define e.g., the biological level (living things),
  the social level (organizations), etc. Entities at the higher levels are
  constituted (and co-located with) entities at the lower levels.
  Properties at each level are disjoint from properties at other levels."
- **Table 3** (p. 69, from the image): Organization "+O+U-D+R", Type,
  "Groups of people together for some reason, with roles that define some
  structure. IC: same-mission (necessary), and functional UC"; Social
  entity "-I+U-D+R", Category, "No common IC. UC: social connection"; Group
  of people "+I-O~U-D+R", Quasi-type, "IC is ME, when the people change it
  is a different group"; Legal agent "+I-U+D~R", Material role, "dependent
  on the legal body that recognizes them".
- **What a verdict means** (p. 72): "We do not, for example, mean to claim
  that 'Person is-a Legal-Agent' is wrong ... in a particular
  conceptualization where LEGAL-AGENT has certain meta-properties ... it is
  inconsistent to have person subsumed by legal-agent."

## Concepts

- **sameness formula** (an IC); **whole under ω**; **unity condition**;
  **anti-unity**; **external dependence**; **constitution**;
- **countable** (+CO), "an important specialization of sortals" (p. 63);
- **stratification** and its levels (+ME, +UT, +UM, +UF);
- **backbone taxonomy**; the four layers of the methodology (p. 62).

## Connections

Extends the ER-2000 paper; takes the kinds of property from [LIT-tmpomwny](../literature.d/LIT-tmpomwny.md)
and unity from the ECAI-2000 paper (mentions). [LIT-tmph1bqh](../literature.d/LIT-tmph1bqh.md) later restates
its example.

## Bearing on the record

Its constraints and stratification are the formal core of [THEORY-tmpjkc97](../theory.d/THEORY-tmpjkc97.md).
Its unity formalization assumes classical part axioms (Table 1), which
[THEORY-589](../theory.d/THEORY-589.md) holds are contested; the bearing is filed separately.

**Disagreements with the other texts** (see [NOTE-tmp662d9](NOTE-tmp662d9.md) for the table):
Entity is "-I+U-D+R" here and "-I-U+R" in [LIT-tmph1bqh](../literature.d/LIT-tmph1bqh.md) (p. 158); Country
is "+I+U-D~R", a phased sortal, before cleaning; Red apple is a Mixin here
and a phased sortal in [LIT-tmpomwny](../literature.d/LIT-tmpomwny.md) (§5.1.7).

## Limitations

- Unity is formalized for wholes under one relation at a time; nothing is
  said of a whole whose unifying relation lapses and returns.
- The checker's evaluation is informal: scaling on random hierarchies and
  reports of use (pp. 67-68).
- The authors say the updated formalizations need "Further work and
  discussion ... to fully address these changes and their implications"
  (p. 52); phased sortals "remain an open issue" (p. 72).
