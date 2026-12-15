---
status: Read
paper: LIT-tmpwgdsm
title: 'Guizzardi — Ontological Foundations for Structural Conceptual Models, chapter 4 and parts of chapters 5 and 6'
version: 1
history:
- version: 1
  date: '2026-12-14'
  note: >-
    Read by a delegated reader (worker gz) for the OntoClean gap, and filed
    by the same worker. Copy: the University of Twente repository's PDF,
    https://ris.utwente.nl/ws/files/6042428/thesis_Guizzardi.pdf (an
    institution's repository, the copy OpenAlex lists; the thesis is
    "Copyright © 2005, G. Guizzardi"), fetched with curl on 2026-12-14:
    HTTP 200, 441 pages, text layer, no challenge. Title page: Enschede
    2005, CTIT PhD Thesis Series No. 05-74, Telematica Instituut Fundamental
    Research Series No. 015, ISBN 90-75176-81-3. Converted with pdftotext;
    prose intact, figures and formulas scrambled and not quoted. Page
    schemes: quotes give the thesis's printed page numbers; the PDF page is
    the printed page plus 23 (printed p. 95 is PDF p. 118). Read in full:
    chapter 4, "Universals and Taxonomic Structures", pp. 95-140 (4.1-4.6;
    in 4.4, pp. 118-134, the prose and definitions of the logics L1 and L2
    were read and the proofs not checked). Read in part: 5.3 Integral
    Wholes (pp. 156-160); 5.4.2 Essential and Mandatory Parts (pp.
    164-171); 5.5 Part-Whole Theories, with 5.5.1 Quantities and 5.5.2
    Collections and Functional Complexes (pp. 171-183); the start of 5.6,
    member-collection and subcollection-collection parthood (pp. 183-187);
    6.2.2 Individuals (pp. 210-212); 6.2.3 Moments (pp. 212-215); 6.2.7
    Relations and Relators (pp. 236-243); 9.13 Future Work (pp. 382-383).
    Not read: chapters 1-3; 5.1, 5.2, 5.4.1, the rest of 5.6, 5.7, 5.8;
    6.1, 6.2.1, 6.2.4-6.2.6, 6.3-6.5; chapter 7 (Roles); chapter 8;
    9.1-9.12. "Read" is for chapter 4; the other chapters are read only
    in the sections named. No copy was stopped. The repository's record
    page (the LIT's url) was not fetched. No email address was sent to any
    service.
date: '2026-12-14'
summary: >-
  Chapter 4 builds a typology of universals on OntoClean's rigidity and
  identity: only a kind, a rigid sortal, supplies a principle of identity;
  each individual has exactly one kind; anti-rigid sortals are phases
  (intrinsic condition) or roles (relational condition); mixins span kinds
  and identify nothing. Chapters 5 and 6 add integral wholes, collectives
  (members playing one role) and relators, individual relational properties
  that depend on what they relate. The thesis does not name OntoUML.
---

<!-- inactive-ok-file: THEORY-549 THEORY-575 CLAIM-136 — Proposed; entries the reading bears on, given dated notes, nothing here rests on them -->

# NOTE-tmp5vbar: Guizzardi — Ontological Foundations for Structural Conceptual Models, chapter 4 and parts of chapters 5 and 6

## Contribution

A foundational ontology of endurants for conceptual modeling, later UFO-A:
"UFO-A: essentially the foundational ontology proposed here" (p. 382). Its
chapter 4 types classifiers by meta-property: sortal or not, rigid,
anti-rigid or semi-rigid, and for anti-rigid sortals whether the condition
is intrinsic (phase) or relational (role). It gives rules for how they may
specialize one another (Table 4-1, pp. 113-114). It takes rigidity and the
sortal line from OntoClean and Wiggins's phased sortals, and departs from
OntoClean on four points (pp. 134-135).

## Key insight

A count noun carries two principles, an adjective one: sortals "supply
both a principle of application and a principle of identity", while
characterizing universals "supply only a principle of application" (p. 98).
So which thing a thing is, and what it is like, are fixed by different
classifiers, and only one kind may fix the first.

## Assumptions

- Classes stand for universals of endurants; events and processes are out
  of scope (pp. 95, 211).
- Possible-worlds modality, worlds readable as time intervals of branching
  time (p. 168); Leibniz's law for identity (p. 127).
- The kind is the modeler's choice: "The choice itself, however, is always
  left to the model designer" (p. 108).
- Developmental psychology (pp. 114-118) is taken as evidence that human
  individuation is sortal-based.

## Key results

1. **Two principles** (p. 98), as above. Counting needs a sortal: "count the
   red in this room" has no definite answer (p. 97).
2. **One kind each.** Postulate 4.1: every individual "must be an instance
   of a conceptual modeling type (CM-Type) representing a sortal" (p. 99);
   Postulate 4.2: "exactly one CM-Type representing an ultimate Substance
   Sortal" (p. 100), since "two incompatible principles of identity" would
   leave x not "a viable entity" (p. 99).
3. **Rigidity is modal.** "A rigid universal is one that applies to its
   instances necessarily, i.e., in every possible world" (p. 101); for a
   kind, "instances of Person cannot cease to be so without ceasing to
   exist" (p. 100).
4. **Phased sortals.** "Sortals that possibly apply to an individual only
   during a certain phase of its existence are named phased-sortals ...
   Contrary to substance sortals, phased-sortals are anti-rigid universals"
   (p. 102). Postulate 4.3: a rigid type "cannot specialize (restrict)" an
   anti-rigid one (p. 103).
5. **Phases.** "possible stages in the history of a substance sortal", e.g.
   "Town and Metropolis of a City" (p. 103); they partition the kind, every
   phase is reachable by every instance (p. 104), and the condition
   "depends solely on intrinsic properties" (p. 104).
6. **Roles.** "For a role R, conversely, ϕ depends on extrinsic
   (relational) properties ... an entity plays a role in a certain context,
   demarcated by its relation with other entities" (p. 104); the relation
   is part of the role (minimum cardinality 1, p. 112), stronger than
   OntoClean's notional dependence (p. 135).
7. **Mixins.** Dispersive universals "cover many concepts with different
   principles of identity" and "cannot have direct instances" (p. 105);
   Postulate 4.4: they cannot specialize a sortal. «category» is "a rigid
   mixin that subsumes different kinds"; role mixins "represent dependent
   anti-rigid non-sortals"; «mixin» is non-rigid, like Seatable, essential
   to a chair and accidental to a crate (pp. 112-113).
8. **The Beatles.** A Group with "an extensional principle of identity" is
   "generally incompatible with a principle supplied by Social Being: we
   can change the members of a company, football team or music band and
   still have the same social being"; the band and its group of members are
   modeled as "distinct individuals" (p. 108).
9. **No splitting.** The separation requirement, which he takes from Gupta,
   "prevents unlawful conceptualizations in which a substantial individual
   splits or in which two individuals can become one while maintaining the
   same identity" (p. 124).
10. **Sortals carry persistence:** their "exclusive ability to supply a
    principle of persistence and transworld identity" (p. 140).
11. **Integral wholes** need "a further unifying condition among the
    constituent parts" (p. 156): a closure system under a "characteristic
    relation or unifying condition" (p. 158).
12. **Collectives.** "In a collection, all member parts play the same role
    type"; collections are "limit cases of ... functional complex, in which
    parts play one single role forming a uniform structure"; they "do not
    necessarily obey an extensional principle of identity" (p. 183).
    Membership is intransitive (p. 185).
13. **Dependence.** Existential: "y must exist whenever x exists" (p. 164);
    generic, on any instance of a universal (p. 167); essential, mandatory
    and inseparable parts (pp. 164-170).
14. **Perdurants**, e.g. "a conversation ... the Second World War and a
    business process", "cannot exhibit change in time in a genuine sense"
    (pp. 210-211). The ontology is of endurants only (p. 211).
15. **Relators.** Relational moments include "a kiss, a handshake, a
    covalent bond, but also social objects such as a flight connection, a
    purchase order and a commitment or claim"; "relational moments depend
    on a plurality of individuals" (p. 213). A relator is "an aggregate of
    all qua individuals that share the same foundation", mediates at least
    two individuals, and has as bearer "the mereological sum of the
    individuals that r mediates" (p. 240). Foundation "can be seen as a
    type of historical dependence", and "founding individuals are typically
    perdurants" (p. 239). "Relators are genuine integral wholes" (p. 240,
    n. 55).

## Concepts

- **sortal / characterizing universal**: with or without a principle of
  identity (p. 98).
- **kind**: the substance sortal, rigid, unique to each instance; **subkind**
  a rigid restriction of it (p. 108).
- **phase / role**: anti-rigid sortals restricting a kind by an intrinsic or
  a relational condition (p. 104).
- **category, role mixin, mixin**: rigid, anti-rigid, semi-rigid
  non-sortals spanning kinds (pp. 112-113).
- **collective / functional complex**: an integral whole whose members play
  one role / many roles (p. 183).
- **relator**: a relational moment mediating two or more individuals,
  individuated by its foundation (p. 240).

## Bearing on the record

- [THEORY-tmptzjwd](../theory.d/THEORY-tmptzjwd.md) (chapter 4's typology) and [THEORY-tmpy0ael](../theory.d/THEORY-tmpy0ael.md) (relators)
  are filed from this reading.
- [CLAIM-tmpieood](../claims.d/CLAIM-tmpieood.md): corroborated, by analogy, [ARG-tmphsiui](../arguments.d/ARG-tmphsiui.md).
- [CLAIM-tmptxj4f](../claims.d/CLAIM-tmptxj4f.md) and [QUESTION-tmpkifhm](../questions.d/QUESTION-tmpkifhm.md): two alternative readings of the
  hypothesis's "kind", [CLAIM-tmpuuwxk](../claims.d/CLAIM-tmpuuwxk.md) and [CLAIM-tmpfehmw](../claims.d/CLAIM-tmpfehmw.md).
- [CLAIM-tmpga8oe](../claims.d/CLAIM-tmpga8oe.md): three alternative placements of a feud, [CLAIM-tmppy3iw](../claims.d/CLAIM-tmppy3iw.md)
  (relator), [CLAIM-tmph8s62](../claims.d/CLAIM-tmph8s62.md) (collective), [CLAIM-tmpwz4gm](../claims.d/CLAIM-tmpwz4gm.md) (perdurant).
- [TERM-071](../terms.d/TERM-071.md), [CLAIM-tmpakhuh](../claims.d/CLAIM-tmpakhuh.md), [THEORY-549](../theory.d/THEORY-549.md), [QUESTION-035](../questions.d/QUESTION-035.md), [QUESTION-118](../questions.d/QUESTION-118.md),
  [QUESTION-086](../questions.d/QUESTION-086.md), [CLAIM-287](../claims.d/CLAIM-287.md), [CLAIM-329](../claims.d/CLAIM-329.md), [THEORY-575](../theory.d/THEORY-575.md), [CLAIM-136](../claims.d/CLAIM-136.md): dated notes.

## Limitations

- A modeling theory: its examples are persons, students, customers, clubs.
  "Social Being" is named and not theorized (p. 108); no self-maintaining
  organization is analyzed.
- Kinds are given, not found (p. 108): the thesis says what follows from a
  choice of kind and offers no test for which universal is the kind.
- Endurants only (p. 211); how a relator persists through change is not
  discussed in the sections read.
- The step from infant cognition to ontology is asserted by analogy with
  Chomsky's grammar (p. 114), not argued.
- Postulate 4.2's proof (p. 100) assumes that what applies contingently
  cannot supply identity, the point a defender of phase-borne identity
  would dispute.
- OntoClean's unity meta-property is not treated in chapter 4; unity
  appears only as integral wholes (chapter 5). Footnote 55 (p. 240) cites
  section 5.4 for integral wholes, which are in 5.3.
- "OntoUML" does not occur in the thesis; it speaks of "an ontologically
  well-founded version of UML".
