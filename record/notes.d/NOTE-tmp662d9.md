---
status: Read
paper: LIT-tmph1bqh
title: 'Guarino and Welty — An Overview of OntoClean'
version: 1
history:
- version: 1
  date: '2026-12-14'
  note: >-
    Read in full by a delegated reader, 2026-12-14, from the authors'
    Word manuscript of the 2004 chapter (created February 2004, 20 pp.) on
    the site of the authors' lab, the Laboratory for Applied Ontology
    (ISTC-CNR), http://www.loa.istc.cnr.it/old/Papers/GuarinoWeltyOntoCleanv3.pdf
    (a research group's page, ADR-074), fetched with curl, HTTP 200, no
    challenge. Paged from a scan of the published chapter (Springer, pp.
    151-171, "© Springer-Verlag Berlin Heidelberg 2004") on the same lab's
    site, https://www.loa.istc.cnr.it/wp-content/uploads/2020/03/OverviewOntoClean-compresso.pdf,
    whose OCR text was collated word by word against the manuscript: they
    differ only by OCR noise, running heads and figure labels, so quotes
    are from the manuscript and pages from the published chapter (scan
    page n is p. 150+n). Figures 1, 2, 4 and 5 are images and were not
    read; Figures 3 and 6 were read as text. Two empty cross-references
    ("shown in , and", p. 166; "shown in .", p. 168) are in both copies.
    The LOA's older domain, http://www.loa-cnr.it/Papers/GuarinoWeltyOntoCleanv3.pdf,
    answered 403 and was not retried; a copy on the Leipzig database
    group's server, https://pubs.dbs.uni-leipzig.de/dc/files/GuarinoWeltyOntoCleanv3.pdf,
    was located by search and not fetched. The 2009 revision in the
    second edition (doi 10.1007/978-3-540-92673-3_9) was not located in an
    open copy and was not read; this note is of the 2004 text.
date: '2026-12-14'
summary: >-
  OntoClean marks each property of a taxonomy with meta-properties
  (rigidity, carrying or supplying an identity criterion, unity or
  anti-unity, and, informally, dependence) and derives constraints on what
  may subsume what; with Lowe's sortal principles, every entity
  instantiates a unique most general property carrying its identity
  criterion. Violations expose constitution, roles, type restrictions and
  polysemy written as subsumption, as in the worked example: a club is
  constituted of a group of people, not a kind of one.
---

<!-- inactive-ok-file: THEORY-549 — Proposed; the record's claim that groups with the same members can be two, which the bridge-club passage parallels -->

# NOTE-tmp662d9: Guarino and Welty — An Overview of OntoClean

## Contribution

An informal, worked statement of the OntoClean method for validating the
subsumption links of a taxonomy: the notions of essence and rigidity,
identity and unity; the four subsumption constraints they impose; two
assumptions about identity adapted from Lowe; the classes of non-rigid
property (phased sortals, roles, attributions); and a walk-through cleaning
one example taxonomy taken in part from WordNet, Pangloss and the 1993 CYC.

## Key insight

The meta-properties are properties *of properties*, and they constrain the
taxonomy: what a property's instances can stop being, how they are told
apart, and what makes them wholes decide what may subsume what. When a
natural-language "is a" breaks a constraint, it usually means constitution
("a club is constituted of a group of people", p. 164), a type restriction
("animals can be agents", p. 167) or two senses lumped together (Country,
pp. 165-166), not subsumption.

## Assumptions

- Properties are intensions; subsumption is modal: "A property p subsumes
  q if and only if, for every possible state of affairs, all instances of q
  are also instances of p" (p. 152).
- Every assignment is a choice in a conceptualization, not a discovery:
  "the point of OntoClean is not to help people decide about the
  ontological nature of a certain property, but rather to help them explore
  the logical consequences of making certain choices" (p. 153); the
  example's assignments "represent prima facie decisions" (p. 158).
- Lowe's sortal principles (pp. 156-157), below.

## Key results

- **Rigidity** (p. 153): "a property is rigid if it is essential to all
  its possible instances; an instance of a rigid property cannot stop being
  an instance of that property in a different world." Anti-rigid:
  "properties that are not essential to all their instances"; semi-rigid:
  "essential to some entities and not essential to others".
- **Identity and unity** (p. 154): "identity refers to the problem of being
  able to recognize individual entities in the world as being the same (or
  different), and unity refers to being able to recognize all the parts
  that form an individual entity." Identity criteria "are conditions used
  to determine equality (sufficient conditions) and that are entailed by
  equality (necessary conditions)", diachronic ("over time") or synchronic
  ("at a single point in time").
- **Carrying and supplying** (pp. 154-155): +I marks properties carrying an
  identity criterion; since these "are inherited along property subsumption
  hierarchies", +O marks "those properties that supply (rather just
  carrying) their 'own' identity criteria".
- **The weakest criterion** (p. 155): "'sharing the essential property P'
  ... is the weakest form of an identity criterion carried by Q. Such
  criterion can be used to make conclusions about non-identity, if not
  about identity" (the statue and the clay).
- **Unity** (p. 155): "the problem of describing the parts and boundaries
  of objects, such that we know in general what is part of the object, what
  is not, and under what conditions the object is whole." Unity criteria
  "are usually expressed in terms of a suitable unifying relation, whose
  ontological nature determines different kinds of wholes": topological,
  morphological, functional. Values (p. 156): "ocean carries unity (+U),
  legal agent carries no unity (-U), and amount of water carries anti-unity
  (~U)".
- **Constraints** (p. 156), when q subsumes p: "1. If q is anti-rigid, then
  p must be anti-rigid 2. If q carries an identity criterion, then p must
  carry the same criterion 3. If q carries a unity criterion, then p must
  carry the same criterion 4. If q has anti-unity, then p must also have
  anti-unity".
- **Sortal principles** (pp. 156-157): Sortal Individuation, "Every domain
  element must instantiate some property carrying an IC (+I)"; Sortal
  Expandability, something that is an instance of different properties
  "must be also instance of a more general property carrying a criterion
  for its identity". "Together, the two assumptions imply that every entity
  must instantiate a unique most general property carrying a criterion for
  its identity."
- **The backbone** (p. 162): the rigid properties, "the invariant aspects of
  the domain"; every element "must instantiate at least one of the backbone
  properties, that supplies an identity criterion for it".
- **Social and organizational properties**: Legal Agent "exists only
  because of a legal recognition", ~R (p. 161); Social Entity, "A group of
  people together for social reasons, such as the 'Bridge Club'", "-I+U+R"
  (p. 162); Organization, "made up of people who play specific roles
  according to some structure ... organizations seem to carry their own
  identity criterion, and are wholes with a functional notion of unity, so
  we assign +O+U+R" (p. 162).
- **Clubs are not groups of people** (p. 164): "a bridge club and a poker
  club. These are clearly two separate entities, even though precisely the
  same people may participate in both ... if a club changes its members it
  is still the same club, but a different group of people. The solution ...
  is, once again, a constitution relationship: a club is constituted of a
  group of people."
- **Animals are not physical objects** (p. 164): no meta-property
  constraint is broken, but "it is not the metaproperties, but the
  methodology requiring identity criteria in terms of essential properties
  that reveals the error."
- **Phased sortals** (p. 165): "a property whose instances are allowed to
  change certain of their identity criteria during their existence, while
  remaining the same entity ... recognized in our methodology by the fact
  that they are independent, anti-rigid, and supply identity criteria";
  they come "in clusters of at least two properties" under "a common
  subsuming property providing an identity criterion across phases"
  (Caterpillar and Butterfly under Lepidopteran, p. 166).
- **Country** (pp. 165-166): "So there are two entities: the Country Prussia
  and the Geographical Region Prussia"; "we replaced an anti-rigid property
  with two rigid properties" (p. 166).
- **Roles** (p. 167): "properties that characterize the way something
  participates in a contingent event or state of affairs. It is because of
  such contingency that these properties are anti-rigid. Differently from
  phase sortals, roles do not supply identity criteria." **Attributions**
  (p. 168): "there is nothing we can necessarily say of red-things,
  besides their color."

## Concepts

- **essential property**: one that "must be true of it in every possible
  world" (p. 153).
- **rigid, anti-rigid, semi-rigid** (+R, ~R, ¬R; -R non-rigid): as above.
- **identity criterion (IC)**, synchronic or diachronic; **carrying** (+I)
  against **supplying** (+O).
- **unity criterion (UC)**, a unifying relation; **anti-unity** (~U).
- **dependence** (+D): used in the figures, "a metaproperty not discussed
  here" (p. 165).
- **backbone taxonomy**; **constitution** (as against subsumption);
  **phased sortal**, **role**, **attribution**; **covering** (p. 168).

## Connections

Builds on the authors' 2000 papers ([LIT-tmpomwny](../literature.d/LIT-tmpomwny.md) for the formal
definitions and property kinds) and on Welty and Guarino 2001
([LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md)), cited for the taxonomy of property kinds (p. 165). Draws
the sortal principles from Lowe, *Kinds of Being* (1989), phased sortals
from Wiggins, *Sameness and Substance* (1980), both mentions.

## Bearing on the record

Filed with [THEORY-tmpjkc97](../theory.d/THEORY-tmpjkc97.md). The bridge-club passage is a parallel to
[THEORY-549](../theory.d/THEORY-549.md) (groups with the same members can be two). The bearings on the
persistence-profile hypothesis ([CLAIM-tmptxj4f](../claims.d/CLAIM-tmptxj4f.md)), Godfrey-Smith's objection
([CLAIM-tmpieood](../claims.d/CLAIM-tmpieood.md)) and the feud ([CLAIM-tmpga8oe](../claims.d/CLAIM-tmpga8oe.md)) are in the reader's report
and are filed separately.

**Which text each mark comes from.** The four texts disagree on some
assignments to the same example properties; cite the text with the mark:

| Property | This chapter (2004) | DKE 2001, Table 3, p. 69 ([LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md)) | EKAW 2000 ([LIT-tmpomwny](../literature.d/LIT-tmpomwny.md)) |
|---|---|---|---|
| Entity | "-I-U+R" (p. 158); "-I-U-D+R" (Figures 3, 6) | "-I+U-D+R" | — |
| Location | "+O~U+R" (p. 158); "+O-U-D+R" (Figures 3, 6) | "+O~U-D+R" | — |
| Country | "~R" at first (p. 163); "+O+U+R" after the split (p. 166); "+O+U+D+R" (Figures 3, 6) | "+I+U-D~R", Phased sortal (before cleaning) | discussed as a mistaken ~R (§5.1.7) |
| Red apple | "+I+U~R" (p. 162); "+I-O+U-D~R" (Figure 6) | "+I-O-D~R", Mixin | "~R +I -D, being therefore a phased sortal" (§5.1.7) |

## Limitations

- Dependence enters the figures and the final taxonomy but is never defined
  in the chapter, and its list of constraints has none for it (pp. 156,
  165).
- Its assignments disagree with its companion papers (table above) and once
  with its own figures (Location).
- Two clubs with "precisely the same people" are "clearly two separate
  entities" (p. 164) by intuition; the identity criterion of a social
  entity is not given (Social Entity is "-I", p. 162).
- Rigidity is modal and de re; whether losing a property ends an entity's
  existence is settled case by case in the assignments (Physical Object,
  Living Being, p. 160), not by the method.

## Open questions

What the identity criterion of a social entity or an organization is,
which the chapter assumes exists (+O for Organization) without stating;
how dependence is to be formalized (deferred to [LIT-tmpomwny](../literature.d/LIT-tmpomwny.md) and
[LIT-tmp87u4s](../literature.d/LIT-tmp87u4s.md)); what changed in the 2009 revision, not read.
