---
status: Read
paper: LIT-tmpomwny
title: 'Guarino and Welty — A Formal Ontology of Properties'
version: 1
history:
- version: 1
  date: '2026-12-14'
  note: >-
    Read in full by a delegated reader, 2026-12-14, from the authors'
    camera-ready ("To appear in Rose Dieng (ed.), Proceedings of 12th Int.
    Conf. on Knowledge Engineering and Knowledge Management, Lecture Notes
    on Computer Science, © Springer Verlag 2000", 16 pp.) on the site of
    the authors' lab, the Laboratory for Applied Ontology (ISTC-CNR),
    http://www.loa.istc.cnr.it/old/Papers/EKAW-2000.pdf (a research
    group's page, ADR-074), fetched with curl, HTTP 200, no challenge. The
    camera-ready's pages are its own (1-16); the LNCS range is 97-112, so
    PDF page p is probably LNCS p. 96+p, unverified, and quotes are located
    by section with the PDF page. The text conversion dropped the modal
    operators and the meta-property signs; the definitions (PDF pp. 5, 7),
    the constraints (p. 8) and Table 1 (p. 9) were read from page images.
    Figures 1 and 2 are diagrams of the kinds of property and of the ideal
    taxonomy, read as images. A guessed address,
    http://www.loa.istc.cnr.it/old/Papers/EKAW2000.pdf, answered 404.
date: '2026-12-14'
summary: >-
  The formal definitions of rigidity (rigid, non-rigid, anti-rigid,
  semi-rigid), identity criteria (carried and supplied, necessary or
  sufficient, synchronic or diachronic) and external dependence; four
  subsumption constraints; and a combinatorial analysis in which rigidity,
  identity, own identity and dependence give 24 combinations, cut to 14 by
  two entailments, falling into 8 kinds of property: types, quasi-types,
  material roles, phased sortals, mixins, categories, formal roles and
  attributions. Unity is named but not formalized, and the kinds do not
  use it.
---

# NOTE-tmpl08oi: Guarino and Welty — A Formal Ontology of Properties

## Contribution

The first formal statement of OntoClean's meta-properties and the first
systematic map of what their combinations make: "a complete combinatorial
analysis of the space of property kinds" (§2.1, PDF p. 2), as a "radical
extension and refinement" of Guarino, Carrara and Giaretta 1994 (a
mention).

## Key insight

Kinds of property are cells of the product of the meta-properties, and the
product shrinks by entailment: since supplying identity requires carrying
it and being rigid, some cells are incoherent; the remaining cells group
into classes, each with an intended place in a taxonomy.

## Assumptions

- Identity judgements "ultimately depend on our conceptualization of the
  world" (§2.2, PDF p. 3); the examples "will not be the point of this
  paper".
- The authors' notion of identity is "based mainly on intrinsic
  properties" (§2.3.3, PDF p. 4).
- Lowe's sortal principles (§4, PDF pp. 8-9).

## Key results

- **Rigidity** (§3.1, PDF p. 5, read from the image): "Definition 1 A rigid
  property is a property that is essential to all its instances, i.e. ∀x
  φ(x) → □φ(x)"; non-rigid, "∃x φ(x) ∧ ¬□φ(x)"; anti-rigid, "not essential
  to all its instances, i.e. ∀x φ(x) → ¬□φ(x)"; "A semi-rigid property is
  a property that is non-rigid but not anti-rigid." Rigidity "is not
  'inherited' by sub-properties".
- **Identity** (§3.2, PDF p. 6): an IC in the usual form, "φ(x) ∧ φ(y) →
  (ρ(x,y) ↔ x = y)", and "Since identity is an equivalence relation, it
  follows that ρ restricted to φ must also be an equivalence relation." The
  authors' ICs "can only be supplied by rigid properties", take "two
  different times into account, allowing the distinction between
  synchronic (same time) and diachronic (different times) identity", and
  "can be only sufficient or only necessary" (Definitions 5 and 6, with E
  for "actual existence at time t").
- **Carrying and supplying** (PDF p. 7): "Definition 7 A non-rigid property
  carries an IC Γ iff it is subsumed by a rigid property carrying Γ";
  "Definition 8 A property φ supplies an IC Γ iff i) it is rigid; ii) it
  carries Γ; and iii) Γ is not carried by all the properties subsuming φ";
  "+O implies +I and +R"; "Definition 9 Any property carrying an IC (+I) is
  called a sortal".
- **Dependence** (§3.3, PDF pp. 7-8): "Definition 10 A property φ is
  externally dependent on a property ψ if, for all its instances x,
  necessarily some instance of ψ must exist, which is not a part nor a
  constituent of x"; "PARENT is externally dependent on CHILD", but
  "PERSON is not externally dependent on heart nor on body".
- **Constraints** (§4, PDF p. 8): "φ~R can't subsume ψ+R" (8); "φ+I can't
  subsume ψ-I" (9); "Properties with incompatible ICs are disjoint" (10);
  "φ+D can't subsume ψ-D" (11).
- **The combinatorics** (§5.1, PDF p. 9): "Analyzing properties based
  exclusively on the meta-properties ... gives us 24 potential categories
  (I, O, D are boolean, R partitions into three cases, +R, ~R, ¬R). Since
  +O→+I and +O→+R we reduce the number to 14, shown in Table 1, that
  collapse into the 8 relevant classes of properties". Table 1 (from the
  image): Type +O+I+R (±D); Quasi-type -O+I+R (±D); Material role
  -O+I~R+D; Phased sortal -O+I~R-D; Mixin -O+I¬R (±D); Category -O-I+R
  (±D); Formal role -O-I~R+D; Attribution -O-I~R-D or -O-I¬R (±D);
  incoherent, +O with -I or with ~R or -R. Sortals are the +I kinds,
  non-sortals the -I. "In some cases (for the non-rigid properties), these
  labels may not be precise".
- **Roles** (§5.1, PDF p. 9): "Roles group together anti-rigid,
  dependent properties (~R+D), and split into formal roles (-I) and
  material roles (+I)."
- **Types** (§5.1.2): "the only ones that supply identity (+O) ... every
  domain element must instantiate at least one type."
- **Phased sortals** (§5.1.7): they "supply a local IC, corresponding to a
  certain temporal phase of their instances"; "must be subsumed by a type";
  "should never appear alone ... but note that this does not make it
  dependent"; "True phased sortals seem rare outside of biology".

## Concepts

- **meta-property**, written φ^M; **sortal** (+I); **type**, **quasi-type**,
  **category**, **material role**, **formal role**, **phased sortal**,
  **mixin**, **attribution**; **backbone** (categories, types and
  quasi-types, §5.1.4); **top-type** (§5.1.2).
- **membership condition**, as against identity: "'Is that a dog?' but not,
  'Is that my dog?'" (§2.3.1).

## Connections

The formal basis cited by [LIT-tmph1bqh](../literature.d/LIT-tmph1bqh.md) and [LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md); the latter
reproduces Table 1 as its Table 2 and adds unity and temporally indexed
definitions. Unity is deferred to the authors' ECAI-2000 paper and a
workshop paper (mentions).

## Bearing on the record

Filed with [THEORY-tmpw4iqv](../theory.d/THEORY-tmpw4iqv.md) (the combinatorics). The count is prior art for
the form of the count in [CLAIM-tmptxj4f](../claims.d/CLAIM-tmptxj4f.md), with entailments cutting the
product; the bearing is filed separately.

**Correction to the registration.** The LIT was registered as giving "the
formal definitions of rigidity, identity, unity and dependence". Unity is
not formalized here: it is introduced informally (§2.2) and its
meta-properties are deferred to the authors' ECAI-2000 and ECOOP-2000
papers (§2.2, "further development of meta-properties based on unity ...
can be found in [8]"). No unity constraint is stated, and the kinds of
property do not use unity.

**Disagreement with the other texts.** Red apple is a phased sortal here
("RED APPLE is ~R +I -D, being therefore a phased sortal", §5.1.7), a Mixin
in [LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md) (Table 3, p. 69), and "+I+U~R" in [LIT-tmph1bqh](../literature.d/LIT-tmph1bqh.md) (p. 162);
see [NOTE-tmp662d9](NOTE-tmp662d9.md).

## Limitations

- Definition 1 as printed in this copy lacks the outer necessity operator
  that [LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md) restores.
- The classes are kinds of *property*, not of individual, and several are
  "prototypical" labels pending "further investigation" (§5.1).
- Dependence is admitted to need more: "a more rigorous definition must
  exclude qualities ..., things which necessarily exist ..., and cases
  where ψ is subsumed by φ" (§3.3).
