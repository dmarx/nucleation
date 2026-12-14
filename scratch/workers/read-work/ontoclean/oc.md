# Reading report: OntoClean (Guarino and Welty), four works

Reader: read-work v1, run ontoclean, shard oc. Date 2026-12-14. All four
works were read in full, from copies on the authors' own lab site. Counts at
the end.

All quotes were checked against the PDFs. Modal symbols and the +, -, ~
marks were lost in the text conversion of EKAW 2000 and DKE 2001, so every
formula and every meta-property mark quoted below was read from page images
(EKAW PDF pp. 5, 7, 9; DKE pp. 57, 61, 62, 69). OntoClean's notation: +R
rigid, -R non-rigid, ~R anti-rigid, ¬R semi-rigid; +I carries an identity
criterion (IC); +O supplies its own IC; +U carries a unity criterion (UC),
-U carries no common UC, ~U anti-unity; +D externally dependent.

## Copies located (all 2026-12-14, curl, no challenge unless stated)

Host: the Laboratory for Applied Ontology (LOA, ISTC-CNR), Guarino's lab.
Its directory http://www.loa.istc.cnr.it/old/Papers/ is an open listing.
Kind: the authors' research-group page (ADR-074).

| Work | Address | What it is | Result |
|---|---|---|---|
| LIT-tmph1bqh | http://www.loa.istc.cnr.it/old/Papers/GuarinoWeltyOntoCleanv3.pdf | Authors' Word manuscript of the 2004 chapter (created Feb 2004), 20 pp. | 200, read in full |
| LIT-tmph1bqh | https://www.loa.istc.cnr.it/wp-content/uploads/2020/03/OverviewOntoClean-compresso.pdf | Scan of the published 2004 chapter, Springer pp. 151-171 ("© Springer-Verlag Berlin Heidelberg 2004"), OCR'd, 21 pp. | 200. Used for page numbers; collated word by word against the manuscript (below) |
| LIT-tmph1bqh | http://www.loa-cnr.it/Papers/GuarinoWeltyOntoCleanv3.pdf | The LOA's older domain | 403, not retried |
| LIT-tmph1bqh | https://pubs.dbs.uni-leipzig.de/dc/files/GuarinoWeltyOntoCleanv3.pdf | Leipzig database group's publication server; same file name as the LOA manuscript. Kind: a research group's page, but not the authors' group. Unsure of kind | Located by web search, not fetched (not needed) |
| LIT-tmph1bqh (2009 ed.) | none | The second-edition revision, doi 10.1007/978-3-540-92673-3_9 | No open copy found (one web search; LOA listing). Not read |
| LIT-tmpn20zk | http://www.loa.istc.cnr.it/old/Papers/CACM2002.pdf | The published CACM layout, pp. 61-65, with ACM's personal-use notice | 200, read in full |
| LIT-tmpomwny | http://www.loa.istc.cnr.it/old/Papers/EKAW-2000.pdf | Camera-ready ("To appear in ... Lecture Notes on Computer Science, © Springer Verlag 2000"), 16 pp. | 200, read in full |
| LIT-tmpomwny | http://www.loa.istc.cnr.it/old/Papers/EKAW2000.pdf | (guessed name) | 404 |
| LIT-tmp87u4s | http://www.loa.istc.cnr.it/old/Papers/dke2001.pdf | The publisher's PDF, DKE 39 (2001) 51-74 | 200, read in full |

Two files with near names in the listing (`dke.pdf`, `ekaw00.pdf`) turned out
to be other authors' papers (ONIONS; clinical guidelines). They were deleted
unread.

**Version checks.**
- *Overview.* The manuscript's text matches the published 2004 scan
  word for word. A difflib collation of the two, after normalizing, shows only
  OCR noise (c/e, "rn"/"m"), running heads and figure labels. Pages below are
  Springer 2004 pages, from the scan; scan page n is p. 150+n. The 2009
  revision is not read. This report is of the 2004 text the LIT's DOI names.
- *EKAW.* A camera-ready, so its page numbers are its own (1-16). The
  LNCS range is 97-112, so PDF page p is probably LNCS p. 96+p, but that is
  not verified. Quotes below carry the section and the PDF page.
- *DKE and CACM.* The publishers' own layouts, cited by journal page.

---

## 1. LIT-tmph1bqh: Guarino and Welty, "An Overview of OntoClean" (2004)

**Provenance.** I read the manuscript in full and paged it from the
published scan. Figures 1, 2, 4 and 5 are images and were not read; Figures 3
and 6, the final taxonomies, came through as text. The manuscript has two
empty cross-references ("shown in , and", "shown in ."; pp. 166, 168), and
the scan has them too.

**Summary.** OntoClean is a method for checking whether the subsumption
(is-a) links of a taxonomy are ontologically adequate. Each property is
labelled with meta-properties: rigidity, identity, unity and, briefly,
dependence. Those labels impose constraints on what may subsume what. A
violated constraint shows a misunderstanding: usually constitution, a role
or a type restriction, or polysemy, written as subsumption. The chapter
walks through cleaning one example taxonomy (Entity, Amount of Matter,
Living Being, Group, Social Entity, Organization, Country, Caterpillar and
others).

**Contribution.** An informal, worked statement of the method: the basic
notions, the four subsumption constraints, the two assumptions about
identity (from Lowe), and the classes of non-rigid property (phased sortals,
roles, attributions).

**Key results.**
- Subsumption is modal: "A property p subsumes q if and only if, for every
  possible state of affairs, all instances of q are also instances of p"
  (p. 152).
- Rigidity: "a property is rigid if it is essential to all its possible
  instances; an instance of a rigid property cannot stop being an instance
  of that property in a different world" (p. 153). Anti-rigid: "properties
  that are not essential to all their instances"; semi-rigid: "essential to
  some entities and not essential to others" (p. 153).
- The method does not settle what a property is: "the point of OntoClean is
  not to help people decide about the ontological nature of a certain
  property, but rather to help them explore the logical consequences of
  making certain choices" (p. 153).
- Identity against unity: "identity refers to the problem of being able to
  recognize individual entities in the world as being the same (or
  different), and unity refers to being able to recognize all the parts that
  form an individual entity" (p. 154).
- Identity criteria "are conditions used to determine equality (sufficient
  conditions) and that are entailed by equality (necessary conditions)". The
  chapter separates "identity criteria over time (diachronic identity
  criteria)" from those "at a single point in time (synchronic identity
  criteria)" (p. 154).
- Carrying and supplying: +I marks properties that carry an IC. Because ICs
  "are inherited along property subsumption hierarchies", +O marks "those
  properties that supply (rather just carrying) their 'own' identity
  criteria" (pp. 154-155).
- A weakest IC from essential properties: "'sharing the essential property
  P' ... is the weakest form of an identity criterion carried by Q. Such
  criterion can be used to make conclusions about non-identity, if not
  about identity" (p. 155). Example: the statue and the clay.
- Unity: "the problem of describing the parts and boundaries of objects,
  such that we know in general what is part of the object, what is not, and
  under what conditions the object is whole" (p. 155). UCs "are usually
  expressed in terms of a suitable unifying relation, whose ontological
  nature determines different kinds of wholes": topological (coal),
  morphological (a constellation), functional (a hammer, a bikini)
  (p. 155).
- Three unity values: "ocean carries unity (+U), legal agent carries no
  unity (-U), and amount of water carries anti-unity (~U)" (p. 156). Legal
  agent is -U because its instances are all wholes, but under different UCs
  (people, companies).
- **The constraints**, when q subsumes p (p. 156): "1. If q is anti-rigid,
  then p must be anti-rigid. 2. If q carries an identity criterion, then p
  must carry the same criterion. 3. If q carries a unity criterion, then p
  must carry the same criterion. 4. If q has anti-unity, then p must also
  have anti-unity".
- **Assumptions** (adapted from Lowe): Sortal Individuation, "Every domain
  element must instantiate some property carrying an IC (+I)"; and Sortal
  Expandability, under which something that instantiates different
  properties "must be also instance of a more general property carrying a
  criterion for its identity". "Together, the two assumptions imply that
  every entity must instantiate a unique most general property carrying a
  criterion for its identity" (pp. 156-157).
- Assignments are tentative: "these represent prima facie decisions
  reflecting our intuitions about the meaning ascribed to the terms used"
  (p. 158).
- Group: "an unstructured finite collection of wholes", +O (mereologically
  extensional, "defined by their members"), ~U ("no group is per se a
  whole"), +R (p. 160).
- Legal Agent, ~R: "It exists only because of a legal recognition. Legal
  agents are entities belonging to the so-called social reality, insofar as
  their existence is the result of social interaction" (p. 161).
- Social Entity: "A group of people together for social reasons, such as
  the 'Bridge Club' ... We can't imagine a common identity criteria for
  this property, however we assume it is rigid and carries unity. -I+U+R"
  (p. 162).
- **Organization**: "things like companies, departments, governments ...
  made up of people who play specific roles according to some structure.
  Like people, organizations seem to carry their own identity criterion, and
  are wholes with a functional notion of unity, so we assign +O+U+R"
  (p. 162).
- Country, at first: "some countries, like Prussia, still exist but are no
  longer countries, so we must assign ~R" (p. 163).
- The backbone: "the rigid properties in the ontology ... the invariant
  aspects of the domain". Every element "must instantiate at least one of
  the backbone properties, that supplies an identity criterion for it"
  (p. 162).
- **Social entities are not groups of people** (p. 164): "Social entities
  are constituted of people, but ... they are not merely groups of people,
  they are more than that. A group of people does not require a unifying
  relation ... On the contrary, a social entity must be somehow unified."
  And: "a bridge club and a poker club. These are clearly two separate
  entities, even though precisely the same people may participate in both
  ... Note also that if a club changes its members it is still the same
  club, but a different group of people. The solution ... is ... a
  constitution relationship: a club is constituted of a group of people."
- Animals are not physical objects. No meta-property constraint is
  violated, but the identity criteria are inconsistent: "it is not the
  metaproperties, but the methodology requiring identity criteria in terms
  of essential properties that reveals the error" (p. 164).
- Dependence is "a metaproperty not discussed here ... we shall rely on
  intuitive examples only" (p. 165).
- **Phased sortals**: "a property whose instances are allowed to change
  certain of their identity criteria during their existence, while
  remaining the same entity ... recognized in our methodology by the fact
  that they are independent, anti-rigid, and supply identity criteria". They
  come "in clusters of at least two properties", with "a common subsuming
  property providing an identity criterion across phases" (p. 165).
  Caterpillar and Butterfly need Lepidopteran, +O+U+R.
- Country, resolved: it is "lumping together multiple meanings of a term".
  "So there are two entities: the Country Prussia and the Geographical
  Region Prussia" (pp. 165-166). Country becomes +O+U+R (+D in Figures 3
  and 6) and Geographical Region +I-U+R: "we replaced an anti-rigid
  property with two rigid properties" (p. 166).
- **Roles**: "properties that characterize the way something participates
  in a contingent event or state of affairs. It is because of such
  contingency that these properties are anti-rigid. Differently from phase
  sortals, roles do not supply identity criteria" (p. 166). Agent subsuming
  Animal is a type restriction; it is fixed "with a covering" (p. 167).
- **Attributions** (Red): "there is nothing we can necessarily say of
  red-things, besides their color", which is a "very good reason [to]
  eliminate attributions from the backbone" (p. 168).

**Assumptions.** Properties are intensions, independent of states of
affairs. Modal necessity is quantified over possible worlds. Lowe's sortal
principles hold. Identity criteria may be only necessary or only
sufficient. Every assignment depends on a chosen conceptualization.

**Concepts.** Essence; rigidity, anti-rigidity, semi-rigidity; identity
criterion, synchronic and diachronic; carrying against supplying; unity
criterion, unifying relation; anti-unity; dependence; sortal individuation
and expandability; backbone taxonomy; constitution (as against subsumption);
phased sortal, role, attribution; covering.

**Limitations (the reader's).**
- Dependence is used in the figures but never defined in the chapter
  (p. 165). The chapter's own list of constraints has no dependence
  constraint.
- Its assignments disagree with DKE 2001 Table 3 on the same example. Entity
  is -U here and +U in DKE. Country is ~R at first in both, then +O+U+D+R
  here. Red Apple is "+I+U~R" here, a Mixin in DKE, and a phased sortal in
  EKAW (§5.1.7). Location is "+O~U+R" in the text (p. 158) but "+O-U-D+R" in
  Figures 3 and 6. The authors call the assignments prima facie, but a reader
  quoting a property's marks should say which text gives them.
- The step "two clubs with the same people are two" is asserted from
  intuition. The identity criterion of a social entity is never stated:
  Social Entity is "-I" (p. 162).
- Rigidity is de re modal. The chapter never says how it bears on lapses or
  on existence over time: a property's instances "can cease to be such", but
  whether something "ceases to exist" is left to each assignment (Physical
  Object, p. 160; Living Being, p. 160).

---

## 2. LIT-tmpomwny: Guarino and Welty, "A Formal Ontology of Properties" (EKAW 2000)

**Provenance.** The camera-ready PDF, read in full. Formulas, Figure 1 and
Table 1 were read from page images. Figures 1 and 2 are diagrams of the
taxonomy of property kinds and of the ideal structure.

**Summary.** The paper gives the formal definitions of rigidity, identity
(carrying and supplying) and external dependence, three constraints on
subsumption, and a systematic combination of the meta-properties into
classes of property.

**Key results.**
- Definitions 1-4 (§3.1, PDF p. 5), from the page image. Rigid: "∀x φ(x) →
  □φ(x)". Non-rigid: "∃x φ(x) ∧ ¬□φ(x)". Anti-rigid: "∀x φ(x) → ¬□φ(x)".
  "A semi-rigid property is a property that is non-rigid but not
  anti-rigid." Rigidity "is not 'inherited' by sub-properties".
- An IC in the usual form: "φ(x) ∧ φ(y) → (ρ(x,y) ↔ x = y)", and "Since
  identity is an equivalence relation, it follows that ρ restricted to φ
  must also be an equivalence relation" (§3.2, PDF p. 6).
- The authors' ICs: "i) they can only be supplied by rigid properties; ii)
  they reformulate the ρ relation ... in terms of a formula that explicitly
  takes two different times into account, allowing the distinction between
  synchronic (same time) and diachronic (different times) identity; iii)
  they can be only sufficient or only necessary" (§3.2, PDF p. 6).
  - Definition 5: a necessary IC Γ(x,y,t,t'), "E(x,t) ∧ φ(x,t) ∧ E(y,t') ∧
    φ(y,t') ∧ x=y → Γ(x,y,t,t')".
  - Definition 6: a sufficient IC, the converse.
  - E is "actual existence at time t" (PDF pp. 6-7).
- "Definition 7 A non-rigid property carries an IC Γ iff it is subsumed by a
  rigid property carrying Γ." "Definition 8 A property φ supplies an IC Γ
  iff i) it is rigid; ii) it carries Γ; and iii) Γ is not carried by all the
  properties subsuming φ." "+O implies +I and +R." "Definition 9 Any
  property carrying an IC (+I) is called a sortal" (PDF p. 7).
- "Definition 10 A property φ is externally dependent on a property ψ if,
  for all its instances x, necessarily some instance of ψ must exist, which
  is not a part nor a constituent of x". Formula (7) is "∀x □(φ(x) → ∃y
  ψ(y) ∧ ¬P(y,x) ∧ ¬C(y,x))". Examples: "PARENT is externally dependent on
  CHILD", but "PERSON is not externally dependent on heart nor on body"
  (PDF p. 7-8).
- The constraints (§4, PDF p. 8): "φ~R can't subsume ψ+R" (8); "φ+I can't
  subsume ψ-I" (9); "Properties with incompatible ICs are disjoint" (10);
  "φ+D can't subsume ψ-D" (11).
- **The combinatorics** (§5.1, PDF p. 9): "Analyzing properties based
  exclusively on the meta-properties ... gives us 24 potential categories
  (I, O, D are boolean, R partitions into three cases, +R, ~R, ¬R). Since
  +O→+I and +O→+R we reduce the number to 14, shown in Table 1, that
  collapse into the 8 relevant classes of properties". From the Table 1
  image:
  - Type: +O+I+R, ±D.
  - Quasi-type: -O+I+R, ±D.
  - Material role: -O+I~R+D.
  - Phased sortal: -O+I~R-D.
  - Mixin: -O+I¬R, ±D.
  - Category: -O-I+R, ±D.
  - Formal role: -O-I~R+D.
  - Attribution: -O-I, ~R-D or ¬R±D.
  - Incoherent: +O with -I, or +O with ~R or -R.

  Sortal is +I and non-sortal is -I. **Unity is not among the axes.**
- "Roles group together anti-rigid, dependent properties (~R+D), and split
  into formal roles (-I) and material roles (+I)" (PDF p. 9).
- Types "are the most important properties in an ontology, being the only
  ones that supply identity (+O) ... every domain element must instantiate
  at least one type" (§5.1.2).
- Phased sortals "do not supply a global IC, they supply a local IC,
  corresponding to a certain temporal phase of their instances". They "must
  be subsumed by a type". "Phased sortal properties should never appear
  alone", but "this does not make it dependent". "True phased sortals seem
  rare outside of biology" (§5.1.7).
- Material roles: "when a property is recognized to be a role, there should
  be some event that the role corresponds to" (§5.1.6).

**Assumptions.** As in the Overview. Identity judgements "ultimately depend
on our conceptualization of the world" (§2.2). The authors' identity is
"based mainly on intrinsic properties" (§2.3.3).

**Limitations (the reader's).**
- Unity is named in the abstract and §2.2 but not formalized. The paper
  defers it to its references [6] and [8], so the classes ignore it. The
  LIT's summary says the paper gives "the formal definitions of rigidity,
  identity, unity and dependence": unity is not among them.
- The classes are kinds of *property*, not kinds of individual. Several cells
  are labelled only "prototypical": "further investigation is needed to
  understand the nature of non-prototypical properties belonging to a
  certain class" (§5.1).
- Definition 1's outer necessity operator is missing in this copy. DKE
  restores it (□ around the whole).

---

## 3. LIT-tmp87u4s: Welty and Guarino, "Supporting ontological analysis of taxonomic relationships" (DKE 2001)

**Provenance.** The publisher's PDF, read in full. The formulas,
constraints (6)-(11), Table 2 and Table 3 were read from page images.
Figures 1-8, the diagrams and screenshots, were not read.

**Summary.** An extended version of the ER-2000 paper. It restates the
meta-properties with temporally indexed definitions, adds unity formally,
lists the constraints including unity and dependence, sets out a four-layer
methodology (meta-properties, property kinds, backbone and stratification,
top-level ontology), and describes a CLASSIC-based checker, with a worked
example.

**Key results.**
- Temporal and modal setting: S5 with the Barcan formula over possibilia;
  "Worlds will be considered 'histories' rather than 'snapshots'". Identity
  is "time invariant: if two things are identical, they are identical
  forever" (p. 56).
- Definitions 1-3 (p. 57, image):
  - Rigid: "□(∀xt φ(x,t) → □∀t' φ(x,t'))".
  - Non-rigid: "◇(∃x,t φ(x,t) ∧ ◇∃t' ¬φ(x,t'))".
  - Anti-rigid: "□(∀xt φ(x,t) → ◇∃t' ¬φ(x,t'))".
- Modality is not permanence: "an anti-rigid property must possibly change,
  however there is no requirement that for each individual it does actually
  change" (p. 57). "We can show that anti-rigidity is inherited" (p. 58).
- "Rigidity is also intuitively tied to existence, however we leave this
  philosophical discussion for future work" (p. 58).
- Definition 4: an IC is "a sameness formula Σ" satisfying a necessary
  clause (3) or a sufficient clause (4), "excluding trivial cases". These
  "may only be heuristics for identity" (pp. 58-59). Definitions 5-7 cover
  carrying, supplying and sortal (p. 59).
- Unity (pp. 59-60):
  - The intuition: "something is a whole if there exists a division such
    that all its members are connected to each other and to nothing else".
  - Definition 8: "An object x is a whole under ω iff ω is a relation such
    that all the members of a certain division of x are linked by ω, and
    nothing else is linked by ω".
  - Definition 9: "A property φ carries a unity condition iff there exists
    a single relation ω such that each instance of φ is necessarily a
    whole under ω".
  - Definition 10: "A property has anti-unity if every instance of the
    property is not necessarily a whole".
  - The kinds of unity: topological, morphological and functional.
- Dependence, Definition 11 (p. 60). It is "only an approximation of the
  more general notion of extrinsic (or relational) property". Constitution
  "refers to the substance of which an entity is made" and "is commonly
  confused with subsumption" (pp. 60-61).
- **Constraints** (p. 61, image): "φ~R must subsume ψ~R" (6); "φ+I must
  subsume ψ+I" (7); "φ+U must subsume ψ+U" (8); "φ~U must subsume ψ~U" (9);
  "φ+D must subsume ψ+D" (10); "Properties with incompatible ICs/UCs are
  disjoint" (11).
- Table 2 (p. 62) repeats EKAW's Table 1, with no unity column: "eight
  different kinds of properties based on the valid and most useful
  combinations".
- Countability: "+CO, designates a countable property ... In many cases,
  besides carrying identity (+I), countable properties also carry unity
  (+U)" (p. 63).
- **Stratification** (p. 64): "the recognition of multiple entities, based
  on incompatible identity or unity criteria, where usually only one entity
  is conceived". The levels are +ME, +UT, +UM and +UF, and "other types of
  identity and unity conditions can be conceived that would define e.g.,
  the biological level (living things), the social level (organizations)"
  (pp. 64-65). "Entities at the higher levels are constituted (and
  co-located with) entities at the lower levels. Properties at each level
  are disjoint from properties at other levels" (p. 65).
- **Table 3** (p. 69, image):
  - Organization: "+O+U-D+R, Type, Groups of people together for some
    reason, with roles that define some structure. IC: same-mission
    (necessary), and functional UC".
  - Social entity: "-I+U-D+R, Category ... No common IC. UC: social
    connection".
  - Group of people: "+I-O~U-D+R, Quasi-type ... IC is ME, when the people
    change it is a different group".
  - Legal agent: "+I-U+D~R, Material role ... dependent on the legal body
    that recognizes them".
  - Country: "+I+U-D~R, Phased sortal" (before cleaning).
- Agent and Animal are a type restriction, fixed by a covering (p. 71).
  "Phased sortals ... further analysis and clarification is needed. This
  remains an open issue" (p. 72).
- What the analysis claims: "We do not, for example, mean to claim that
  'Person is-a Legal-Agent' is wrong ... in a particular conceptualization
  where LEGAL-AGENT has certain meta-properties ... it is inconsistent"
  (p. 72).

**Limitations (the reader's).**
- Unity is formalized for wholes under a single relation. The paper gives no
  account of wholes that persist through a lapse in the unifying relation.
- The formalizations were "updated in light of" criticisms by Kaplan and by
  Gangemi et al. (p. 52), and "further work and discussion are needed".
- The checker's evaluation is informal (p. 67).

---

## 4. LIT-tmpn20zk: Guarino and Welty, "Evaluating ontological decisions with OntoClean" (CACM 2002)

**Provenance.** The published layout, read in full. The two-column text
was interleaved by the conversion but read in order.

**Summary.** A short popular statement covering essence and rigidity,
identity and unity, the backbone, and six misuses of subsumption:
instantiation (Species and Human), meta-level (a "rigid class"), part-whole
(Car and Engine), disjunction or type restriction (car part), polysemy (book)
and constitution (ocean and water; "company and group-of-people").

**Key results.**
- Essence is "a stronger notion than one of permanence". A sponge hard all
  its life is not essentially hard (pp. 61-62).
- Anti-rigid, glossed as "properties that are never essential" (p. 62).
- The backbone "consists of all the rigid properties ... because we assume
  every entity must have identity criteria and must have a rigid property
  that describes those criteria" (p. 63).
- Constitution: "between the class human and living-matter, or between
  company and group-of-people. In each case, one class of entities is
  constituted of entities in the other class, but not subsumed by it;
  subsumption is not constitution" (p. 65).

**Verdict on the LIT summary.** It says the meta-properties are "rigidity,
identity, unity, dependence". **Dependence is not in the CACM article**: no
dependence meta-property appears, and "depend" occurs only in
"domain-independent" and "independent". The rest is accurate.

---

## Verdict on the source's characterization (the lead's text, from WHY and the LIT entries)

- **Authors, venues, years, pages.** All four are correct. The Overview is
  chapter 8 of the 2004 Handbook, pp. 151-171, as the LIT says.
- **"meta-properties (rigidity, identity, unity, dependence) play different
  roles in constraining a taxonomy".** Partly right, with corrections:
  - Each meta-property gives its own subsumption constraint, and they are
    used differently. Rigidity, identity (+I, +O) and dependence define the
    property *kinds*. **Unity defines none**: it appears in neither Table 1
    nor Table 2. Unity enters only through constraints (8), (9) and (11) and
    through stratification.
  - None of the four texts says "different roles". They combine the
    meta-properties into one combinatorial classification (24 → 14 → 8).
- **LIT-tmpomwny's summary**: "formal definitions of rigidity, identity,
  unity and dependence". Wrong on unity, which EKAW does not formalize.
  "Sortals, categories, roles, phases and the like" is right.
- **LIT-tmpn20zk's summary**: wrong on dependence (see §4).
- **LIT-tmp87u4s's summary**: right. "An anti-rigid property cannot
  subsume a rigid one" is (6) read contrapositively, and (11) is stated.
- **WHY's list** "types, quasi-types, roles, phases, categories,
  attributions": right. Mixins are also among the eight. Roles are two kinds
  (formal, material). Phases are "phased sortals".

## Bearing on each code (proposals; the reader's)

**TERM-071, the five senses, which bear on identity and which on unity.**
In OntoClean, identity is reidentification ("Is that my dog?") and unity
is which parts make one whole ("is the collar part of my dog?"; EKAW §2.2,
DKE pp. 53-54). On that division:
- **Sense 3, historical: identity.** It answers a diachronic identity
  question. Through CLAIM-329 ("persists ... by causal transmission ... not
  by resemblance") and CLAIM-615 ("identity over time is carried by the
  causal transmission"), the record already uses it as a necessary
  diachronic IC, in the form of DKE Definition 4(3): if x at t and y at t'
  are the same, Σ(x,y,t,t') holds. **Parallel, structural.**
- **Sense 5, reinstatable: not an IC on OntoClean's terms.** An IC must be
  an equivalence relation (EKAW §3.2: "ρ restricted to φ must also be an
  equivalence relation"), and TERM-071 says sense 5 "can branch, and so is
  not identity". OntoClean thus **supports** TERM-071's own exclusion: a
  branching relation fails transitivity. Sense 5 can still be evidence (a
  "only-necessary" or heuristic condition, DKE p. 59), never the
  criterion.
- **Sense 2, dynamical: nearest to unity.** Unity is a unifying relation
  binding parts "and only the parts together" (DKE p. 53). Characteristic
  responses kept up between the parties are the nearest of the five to a
  functional unifying relation. But OntoClean's unity is synchronic: a
  property carries a UC if each instance "is necessarily a whole under ω"
  (Def. 9). Sense 2 is about continuation over time, so it bears on unity
  only if the responses are what bind the parts at each time.
  **Analogy.**
- **Sense 1, state:** neither identity nor unity. A slow collective
  variable is a property an instance has: in OntoClean terms an
  attribution-like, likely anti-rigid property of the organization.
- **Sense 4, viable:** neither identity nor unity. It concerns the
  conditions under which the thing goes on existing, which OntoClean sets
  aside: "Rigidity is also intuitively tied to existence, however we leave
  this philosophical discussion for future work" (DKE p. 58).

**CLAIM-tmptxj4f (the persistence-profile hypothesis). Qualifies, with a
parallel for its form.**
- *Parallel (form).* EKAW §5.1 is a combinatorial classification with the
  same arithmetic as the claim's section "The count":
  - "24 potential categories ... Since +O→+I and +O→+R we reduce the number
    to 14 ... that collapse into the 8 relevant classes";
  - incoherent cells are greyed out;
  - some cells are only "prototypical".

  That is the claim's "Fewer, if some profiles cannot occur: if a sense
  entails another", realized. It is closer to the claim than Santelices
  (THEORY-tmpvkbe9) in one respect: the cells are cut by stated entailments,
  not by what is unreported.
- *Qualification (level).*
  - OntoClean classifies **properties**, not individuals. What kind of
    individual a thing is, on OntoClean, is fixed by one property: "every
    entity must instantiate a unique most general property carrying a
    criterion for its identity" (Overview p. 157), a rigid type supplying
    its IC.
  - Having or lacking a TERM-071 sense is itself a property of an
    organization. It gets meta-properties, and most senses look non-rigid
    or anti-rigid: a feud can lose sense 2 in dormancy and, if sense 5
    holds, still exist. A conjunction of anti-rigid properties is, by
    Table 1, a phased sortal, a role, a mixin or an attribution, never a
    type.
  - So on OntoClean a persistence profile classifies the *phases or states*
    an organization is in, not the *kind* of individual it is, unless a
    profile is rigid for its bearers.
  - The claim survives in a narrower form: the profile classifies kinds
    only where its senses are essential to their bearers. The rigid type
    that supplies identity across the profile's changes (Sortal
    Expandability; phased sortals "must be subsumed by a type", EKAW
    §5.1.7) is a further, separate item.
- This bears on the claim's defeated_if clause "one kind of individual
  realized by organizations whose profiles differ": on OntoClean that is the
  normal case, since a rigid type's instances pass through anti-rigid
  phases.

**CLAIM-tmpieood (Godfrey-Smith's objection: criteria with different roles
do not combine into kinds). Supports in part, qualifies in part.**
- *Supports.* The four meta-properties do different work:
  - rigidity constrains downward inheritance of anti-rigidity (DKE (6));
  - identity is inherited and must be supplied by a rigid property (Defs
    7-8);
  - unity is left out of the kinds altogether (Table 1, Table 2);
  - dependence separates roles from phased sortals.

  And on OntoClean the work of saying *which individual* belongs to the
  identity-supplying type alone (+O). Godfrey-Smith's "tokens ...
  counting" criterion corresponds to it. Criteria of "how a particular
  thing lives" would be non-rigid properties hanging off the backbone. That
  is close to the objection's split. **Supports, by analogy.**
- *Qualifies.* OntoClean does combine differently-roled criteria into one
  classification. Its cells mark a real difference: which subsumptions each
  class may enter ("Types can only be subsumed by categories, other types,
  quasi-types, and attributions", EKAW §5.1.2). That counters the
  objection's general statement, that combining criteria of different roles
  does not by itself classify. But it is not a counterexample of the kind
  its defeated_if asks for: the cells are kinds of *property* and predict
  taxonomic permissions, not "how the things in it behave, evolve or
  persist". **Qualifies; not a defeater.**

**QUESTION-tmpkifhm.** OntoClean supplies a fourth architecture for an
answer: identity fixed by one rigid type; persistence senses as non-rigid
properties that mark phases within it; unity as a separate axis that the
kinds do not use. This is near the question's "one axis" answer.
**Bears on it (an answer's form).**

**CLAIM-tmpga8oe (a sustained feud as an organization). What OntoClean
would say, as the reader's application, all conditional on a
conceptualization, as the authors insist (DKE p. 72):**
- **Not the families, nor a group of their members: supports** the claim's
  "distinct from either party". The bridge-club passage (Overview p. 164):
  two clubs with "precisely the same people" are "two separate entities",
  and "if a club changes its members it is still the same club, but a
  different group of people". A group of people has a mereologically
  extensional IC (DKE Table 3). A feud whose carriers die and are replaced
  (the claim: "it can outlast the deaths of some of its carriers") has an
  incompatible IC, so by DKE (11) Feud and Group of People are disjoint.
  The relation is constitution, not subsumption. **Supports, by close
  analogy.**
- **Rigidity: +R if the feud ends, not merely changes, at peace.** The
  claim says a feud "can end while both parties survive". If the feud
  ceases to exist then, Feud is rigid. If instead one thing (the relation
  between the families) "still exists but [is] no longer" a feud, Feud is
  anti-rigid. OntoClean then demands what it did for Country (p. 166):
  - split into a rigid feud and a rigid underlying relation; or
  - find the rigid type that supplies identity across the phases.

  Dormant and active feud (sense 5 against sense 2) are naturally phased
  sortals of a rigid Feud: anti-rigid, independent, "in clusters of at
  least two", subsumed by a type (EKAW §5.1.7). Wiggins's phased sortals
  are thus the OntoClean name for the dormancy-and-revival question.
  **Analogy.**
- **Identity criterion.**
  - *Diachronic.* Per CLAIM-329, a necessary IC: transmission of the
    relation, not resemblance. A revived feud is the same only if the
    revival was caused by the earlier feud.
  - *Synchronic.* Can two feuds between the same two families run at once,
    say one over land and one over a killing? By the bridge and poker clubs,
    yes. Then "same parties" is only a necessary IC. It is like DKE's
    Organization, whose IC is "same-mission (necessary)" (Table 3, p. 69).
  - Whether Feud is +O (a type) or only +I depends on whether a broader
    rigid property (Conflict, Social entity) already carries the IC. Social
    Entity is "-I" in both texts, so it supplies none, and Feud would
    plausibly supply its own, +O.
- **Unity.** +U, with a social or functional unifying relation (Social
  entity: "UC: social connection"; Organization: "functional UC"). The
  claim's dynamical sense (retaliation answering retaliation) would be the
  candidate ω, binding the participants' acts into one whole and nothing
  else. CLAIM-2000's separation test is the record's check on "and nothing
  else" (DKE Def. 8).
- **Dependence on the families: probably +D, with a caveat.** OntoClean's
  dependence (Def. 10/11) is *generic and notional*: necessarily some
  instance of ψ exists that is "neither a part nor a constituent". If the
  families' members constitute the feud (as people constitute a club), then
  the families are excluded and Feud is not +D on them. If the families are
  outside the feud, like Parent on Child, Feud is +D on Family-in-conflict.
  - The definition cannot express dependence on *these* families: it says
    some ψ-instance exists, not that the same ones must. DKE calls it "only
    an approximation".
  - Country (+O+U+D+R, Overview Figures 3 and 6) is a precedent for a
    rigid, dependent type. So +D does not make the feud a role: roles are
    anti-rigid (~R+D).

  **Analogy; a limit of the tool.**

**THEORY-549 (groups with the same members can still be two). Supports**,
by a parallel example: the bridge and poker clubs (Overview p. 164) and the
mereologically extensional IC of Group of People (DKE Table 3). OntoClean
gives the constitution diagnosis THEORY-549's structural view also needs.

**CLAIM-329, CLAIM-615 (identity by transmission).** A parallel in form:
the record's transmission criterion is a necessary, diachronic IC in DKE
Definition 4(3). OntoClean adds a demand the record has not met: an IC is
supplied only by a rigid property (EKAW Def. 8). So "transmission" must be
the IC *of some rigid kind* (organization? feud?), not of whatever happens
to persist. **Qualifies.**

**CLAIM-287 (reinstatement, which can branch, is not identity). Supports,**
via OntoClean's IC as an equivalence relation (EKAW §3.2). Parallel.

**CLAIM-195 (sameness of a claim is stipulated).** A parallel: "our identity
judgements ultimately depend on our conceptualization of the world" (EKAW
§2.2). OntoClean makes the stipulation checkable for consistency, not
non-arbitrary. That matches CLAIM-195's "explicit without making it
non-arbitrary". **Parallel.**

**QUESTION-035 (when a combined form is one system, and where its boundary
lies).** OntoClean's name for the boundary half is a unity criterion: "what
is part of the object, what is not" (p. 155). OntoClean gives the form of
an answer (one relation linking all and only the parts), not a test.
**Parallel.**

**QUESTION-118 (a successor continuing the organization).** Sortal
Expandability requires one property supplying identity across the
different properties a successor and predecessor instantiate. Phased
sortals are OntoClean's device for changes of identity criteria within one
entity. **Parallel.**

**DISTINCTION-020 (supplied, self-maintaining, closed).** Not covered by
OntoClean. The kinds of unity (topological, morphological, functional) are
a different axis, by the binding relation, not by how constraints are
produced. **No bearing beyond that contrast.**

**QUESTION-086, QUESTION-093.** OntoClean has nothing on autonomy or
constraint production. It does supply the logical point that two things
matching in every non-rigid property can differ in type (the statue and the
clay, p. 155; Animal and Physical Object, p. 164). **Weak parallel to
QUESTION-086.**

**TERM-046 (threshold, drive and unity notation).** Its "unity" claims
(block-finding by spectral gap) answer a synchronic which-parts-belong
question, structurally OntoClean's unity. Homonym caution: OntoClean's +U
is a meta-property of a property, not a measured gap. **Analogy only.**

**THEORY-590, THEORY-531, TERM-045, CLAIM-185, CLAIM-210, CLAIM-694,
CLAIM-1165, CLAIM-158, CLAIM-331.** Each was opened (status, title,
statement). None bears beyond vocabulary. CLAIM-210's
kind-sharing-is-not-rendering and CLAIM-694's "individuates kinds, not
tokens" echo OntoClean's membership-against-identity distinction ("Is that
a dog?" against "Is that my dog?", EKAW §2.3.1). That is a parallel only.

## Candidate THEORY sentence

> Guarino and Welty hold that the properties of a taxonomy can be marked by
> meta-properties (rigidity, carrying or supplying an identity criterion,
> carrying a unity criterion or anti-unity, and external dependence); that
> these constrain subsumption (an anti-rigid property subsumes only
> anti-rigid ones, an identity or unity criterion passes to everything a
> property subsumes, and properties with incompatible identity or unity
> criteria are disjoint); and that the combinations of rigidity, identity
> and dependence sort properties into types, quasi-types, categories,
> material and formal roles, phased sortals, mixins and attributions, every
> entity instantiating a rigid type that supplies its identity.

`promote_when`: an independent formal treatment, or the record's own
check, showing that the stated constraints follow from the stated
definitions (as (6) from Definitions 1-3 of DKE 2001). Whether any
assignment in their examples is correct is not asked.

Source: LIT-tmp87u4s for the constraints and unity; LIT-tmpomwny for the
property kinds; LIT-tmph1bqh for the worked statement.

## Neighbours and supplements

- No neighbour was needed: all four works were read.
- No supplement was read or quoted. The 2004 published scan is the same
  work as the manuscript, used for pagination.
- Not read, and worth a lead:
  - Guarino and Welty 2000, "Identity, Unity, and Individuality" (ECAI-2000),
    where unity is formalized in full;
  - the 2009 revised Overview;
  - Guizzardi 2005 (LIT-tmpwgdsm, registered Deferred on the branch), which
    builds phases and roles on OntoClean.
- The LOA listing also has `Identity&Subsumption.pdf` (Guarino and Welty,
  "Identity and subsumption", 2001/2002), not fetched.

## The recheck

Searched the tree (branch claude/ontoclean-reading-1797284134) for:
rigid, sortal, phased, Wiggins, statue, constitution, "identity
criteri/condition", "criterion of identity", "unity criteri/condition",
mereolog, "same members", "persistence condition", "Ship of Theseus",
"essential propert", existential and ontological dependence, and
"transmission criterion". I opened the nearest entries.
- **CLAIM-615** ("Identity is carried by causal transmission", Active).
  Missed by WHY. It is the record's diachronic identity criterion for
  organized individuals, the IC in OntoClean's sense, and the nearest entry
  to the question of which sense bears on identity. Bearing above.
- **CLAIM-983 and CLAIM-986** (Proposed). These are alternatives within
  "the transmission criterion of identity over time", on outside
  maintainers. They are a parallel to OntoClean's constitution and
  dependence (is the maintainer a constituent, or something depended on?).
  No further bearing.
- **CLAIM-280** ("Product and producer persist separately", Active). It
  parallels the stratification: two entities where one was conceived.
- **THEORY-589** ("No mereological principle is merely definitional",
  Proposed). It bounds OntoClean's unity formalization, which assumes
  Simons's axioms (DKE Table 1, including weak supplementation) as given.
  **Bounds.**
- **LIT-tmpwgdsm** (Guizzardi 2005, Deferred, on this branch). This is the
  OntoClean descendant the record has registered.
- No "not held" verdict was overturned. The record holds no OntoClean entry
  beyond the four LITs and Guizzardi. "sortal" occurs only in NOTE-390,
  LIT-303, THEORY-549 and the new LITs.

## Counts

- Works assigned 4; read in full 4; Unfetched 0; Unavailable 0.
- The 2009 revised edition: not located openly, not read.
- Copies of the works located: 7 addresses (5 fetched and read or used, 1 refused 403, 1 not fetched); plus 1 guessed address that 404'd and 2 unrelated files fetched and deleted unread.
- Neighbours read: 0. Supplements read: 0.
- Codes given a bearing: 30 (the 18 held entries named in the context file; TERM-071, CLAIM-tmptxj4f, CLAIM-tmpieood, QUESTION-tmpkifhm, CLAIM-tmpga8oe, THEORY-tmpvkbe9 by comparison; and CLAIM-615, CLAIM-287, CLAIM-983, CLAIM-986, CLAIM-280, THEORY-589).
- Recheck finds: 6 (CLAIM-615, CLAIM-983, CLAIM-986, CLAIM-280, THEORY-589,
  LIT-tmpwgdsm).

## For the retro

- **Went right.** The lab's open directory listing gave all four works in
  one place. Checking the listing beat guessing file names: the guessed
  `EKAW2000.pdf` was a 404, and the real one was `EKAW-2000.pdf`. Lesson:
  look for a directory index on an author's lab host before guessing.
- **Went right.** A scan of the published chapter, found by one web search,
  gave publisher pagination. A word-level collation showed the manuscript
  identical, so quotes could be read from the clean manuscript and paged
  from the scan.
- **Went wrong, caught.** pdftotext silently dropped the modal operators
  (□, ◇) and the ~ and − meta-property marks in the EKAW and DKE PDFs. For
  example, DKE's constraints came out as "/R must subsume wR". Every formula
  and mark was reread from page images. The brief's conversion trap covers
  this. A routes note could add: math-heavy PDFs need images for formulas.
- **Wrong theory, found out.** I assumed from the LIT summaries that EKAW
  defines unity and that the CACM piece treats dependence. Reading showed
  neither, so the summaries of LIT-tmpomwny and LIT-tmpn20zk need
  correcting. "Unverified until read" was warranted.
- Near-name files in the listing (`dke.pdf`, `ekaw00.pdf`) were other
  papers. Check the title page of every download.

## Filing (phase 1 of 2, 2026-12-14)

Filed in /home/user/nucleation on claude/ontoclean-reading-1797284134 under
the file-reading brief v2. Nothing staged or committed; the lead commits.
Phase 1 touched only the four LITs and new files; no dated notes, claims or
ARGs yet (phase 2).

FILES CREATED
record/notes.d/NOTE-tmp662d9.md
record/notes.d/NOTE-tmp14pkf.md
record/notes.d/NOTE-tmpl08oi.md
record/notes.d/NOTE-tmp85hhg.md
record/theory.d/THEORY-tmpjkc97.md
record/theory.d/THEORY-tmpw4iqv.md

FILES EDITED
record/literature.d/LIT-tmph1bqh.md
record/literature.d/LIT-tmpn20zk.md
record/literature.d/LIT-tmpomwny.md
record/literature.d/LIT-tmp87u4s.md

What each is:
- NOTE-tmp662d9 (Read) on LIT-tmph1bqh, the Overview, 2004 text; includes
  the table of which text gives which meta-property mark (Entity,
  Location, Country, Red apple).
- NOTE-tmp14pkf (Read) on LIT-tmpn20zk, CACM; records that dependence is
  absent.
- NOTE-tmpl08oi (Read) on LIT-tmpomwny, EKAW; records that unity is not
  formalized.
- NOTE-tmp85hhg (Read) on LIT-tmp87u4s, DKE.
- THEORY-tmpjkc97 (Proposed, interpretive), "Meta-properties of rigidity,
  identity, unity and dependence constrain what may subsume what, and every
  entity instantiates a unique most general property carrying its identity
  criterion"; source LIT-tmph1bqh, LIT-tmp87u4s, LIT-tmpomwny; bears_on
  QUESTION-tmpkifhm. The lead's wording "an individual's kind is fixed by"
  is not the authors'; the title keeps their words (p. 157) and the
  summary gives the gloss.
- THEORY-tmpw4iqv (Proposed, demonstrated), "Combining rigidity, identity,
  own identity and dependence gives 24 combinations, cut to 14 by two
  entailments, that fall into 8 kinds of property"; source LIT-tmpomwny,
  LIT-tmp87u4s; bears_on QUESTION-tmpkifhm; the summary names it prior
  art for CLAIM-tmptxj4f's count. The 14 checked by hand: 2 coherent +O
  cells and 12 -O cells; Table 1 has 14 rows.
- The four LITs: status Deferred -> Active, history version 2 naming the
  copy, status_note and summary rewritten, body "Standing in the record"
  rewritten. Corrections: LIT-tmpomwny (unity not formalized),
  LIT-tmpn20zk (no dependence), LIT-tmph1bqh (2009 revision not read).

Quotes the filing leans on (titles, THEORYs, status changes):
- "Together, the two assumptions imply that every entity must instantiate
  a unique most general property carrying a criterion for its identity"
  (LIT-tmph1bqh, p. 157).
- The four constraints, "If q is anti-rigid, then p must be anti-rigid
  ..." (LIT-tmph1bqh, p. 156); "φ+D must subsume ψ+D", "Properties with
  incompatible ICs/UCs are disjoint" (LIT-tmp87u4s, p. 61, page image).
- "gives us 24 potential categories (I, O, D are boolean, R partitions into
  three cases, +R, ~R, ¬R). Since +O→+I and +O→+R we reduce the number to
  14, shown in Table 1, that collapse into the 8 relevant classes of
  properties" (LIT-tmpomwny, §5.1, PDF p. 9).
- "From the above definitions, it is obvious that +O implies +I and +R"
  (LIT-tmpomwny, PDF p. 7).
- "Rigidity is also intuitively tied to existence, however we leave this
  philosophical discussion for future work" (LIT-tmp87u4s, p. 58).
- "the point of OntoClean is not to help people decide about the
  ontological nature of a certain property ..." (LIT-tmph1bqh, p. 153).

promote_when met: none.

Checks run: luria.lint.check_title on all ten files (ok); YAML of each
frontmatter parses. Page numbers of the Overview were rechecked against
the published scan; four were corrected in the NOTE before filing (Country
"~R" p. 163, Red apple p. 162, covering p. 168, roles p. 167), and the
Country page is corrected above in this report.

Inactive-ok directives: NOTE-tmp662d9 (THEORY-549), NOTE-tmp85hhg
(THEORY-589). Temporary codes of this run need none.

Bearings left for phase 2: all dated notes (SHARED entries and the
recheck's entries), the narrower hypothesis and the feud reading, the ARGs
for CLAIM-tmpieood.

Works quoted that need their own LIT: none. Lowe 1989 and Wiggins 1980
are mentions through the authors (the sortal principles "adapted from
Lowe" are quoted as the authors' own assumptions); the ECAI-2000, ER-2000
and "Identity and subsumption" papers are mentions.

### For the retro (filing)

- Went right: rechecking every Overview page against the published scan
  before filing caught four wrong page numbers in the reader's report.
- Went wrong: the lead's requested THEORY wording ("an individual's kind
  is fixed by") overstated the text; it was kept to the authors' words, and
  that is flagged above for the lead.

## Filing (phase 2), 2026-12-14

Filed in /home/user/nucleation on claude/ontoclean-reading-1797284134, the
only filer in the tree; nothing staged or committed. Dated notes are
headed "Note of 2026-12-14: OntoClean, read" and appended below the
Guizzardi notes, referring to them by date and title rather than
repeating them. No status of any held entry changed.

FILES CREATED
record/claims.d/CLAIM-tmp7h2wc.md
record/arguments.d/ARG-tmpevun2.md
record/arguments.d/ARG-tmp22krr.md

FILES EDITED
record/theory.d/THEORY-tmpjkc97.md
record/terms.d/TERM-071.md
record/claims.d/CLAIM-tmptxj4f.md
record/claims.d/CLAIM-tmpfehmw.md
record/claims.d/CLAIM-tmpuuwxk.md
record/questions.d/QUESTION-tmpkifhm.md
record/claims.d/CLAIM-tmpieood.md
record/claims.d/CLAIM-tmpga8oe.md
record/claims.d/CLAIM-tmppy3iw.md
record/claims.d/CLAIM-tmph8s62.md
record/claims.d/CLAIM-tmpwz4gm.md
record/claims.d/CLAIM-329.md
record/claims.d/CLAIM-615.md
record/theory.d/THEORY-549.md
record/questions.d/QUESTION-035.md
record/theory.d/THEORY-589.md
record/claims.d/CLAIM-195.md
record/arguments.d/ARG-tmphsiui.md

Decisions, step by step:

1. **Narrower form of the hypothesis: a condition on Reading B, not a new
   claim.** "The profile classifies kinds only where its senses are
   essential to their bearers" is CLAIM-tmpfehmw confined to the profiles
   it can hold of. Dated note on CLAIM-tmpfehmw, adding OntoClean's
   further condition: rigidity is not enough, a rigid property carrying no
   identity criterion is a category (LIT-tmpomwny §5.1.1; Definition 8).
   A refinement went on CLAIM-tmpuuwxk as a note: a profile spanning kinds
   is a mixin, an attribution or a category by its rigidity, and its
   restriction to one kind is a phase ("RED APPLE is ~R +I -D, being
   therefore a phased sortal", §5.1.7). No new alternative, so no lines
   added to A's and B's summaries.
2. **Feud reading: a fourth alternative, CLAIM-tmp7h2wc** (Proposed,
   thesis, interpretive, grounds THEORY-tmpjkc97, bears_on QUESTION-035
   and QUESTION-tmpkifhm). It matches none of the three: unlike the
   relator it is a substantial whole, not a moment, and depends on the
   families only generically; unlike the collective its constituents are
   the people and the families are outside it; unlike the perdurant it
   endures and changes phase. It names all three; each of the three got a
   short dated note naming it.
3. **ARGs on CLAIM-tmpieood:**
   - ARG-tmpevun2 (analogy, Proposed; grounds THEORY-tmpjkc97,
     THEORY-tmpw4iqv): the meta-properties do different work and unity is
     no axis, so criteria of being one thing can differ in role. Says it
     is not independent of ARG-tmphsiui.
   - ARG-tmp22krr (analogy, Rejected; grounds THEORY-tmpw4iqv): OntoClean
     does not show that combinations of different-role criteria fail to
     classify; its eight kinds of property are such a classification. Not
     a defeater (cells predict subsumption, not behaviour); the
     objection's standing stays in CLAIM-tmpieood.
   - THEORY-tmpjkc97 now `corroborates` CLAIM-tmpieood (ADR-058, ADR-093).
   - ARG-tmphsiui got a note: OntoClean bears on it, since Guizzardi's
     identity/application split is OntoClean's +I/-I, so the two ARGs are
     one tradition, not two independent supports.
4. **Dated notes:** TERM-071 (identity against unity, sense by sense),
   CLAIM-tmptxj4f, CLAIM-tmpfehmw, CLAIM-tmpuuwxk, QUESTION-tmpkifhm,
   CLAIM-tmpieood, CLAIM-tmpga8oe, CLAIM-tmppy3iw, CLAIM-tmph8s62,
   CLAIM-tmpwz4gm, CLAIM-329, CLAIM-615, THEORY-549, QUESTION-035,
   THEORY-589, CLAIM-195, ARG-tmphsiui: 17 notes.
5. **THEORY-tmpw4iqv and CLAIM-tmptxj4f:** a parallel in form only (kinds
   of property, not of individual), so a note on the claim, no ARG.
6. No status changes.

Relations written: THEORY-tmpjkc97 `corroborates: CLAIM-tmpieood` and
`bears_on: QUESTION-035` added (the notes on those name it as evidence).

Bearings left out, and why:
- CLAIM-287: the Guizzardi note already gives the parallel (identity cannot
  branch); OntoClean's equivalence-relation point adds nothing beyond it,
  and is put on TERM-071 instead.
- QUESTION-118: the Guizzardi note's bound (identity cannot split) is the
  bearing; OntoClean's "identical forever" (LIT-tmp87u4s, p. 56) repeats it.
- CLAIM-983, CLAIM-986, CLAIM-280: parallels too loose to say anything
  (constitution against maintainer; two entities where one was conceived).
- TERM-046: a homonym ("unity" as block-finding), no bearing.
- DISTINCTION-020, QUESTION-086, QUESTION-093, THEORY-590, THEORY-531,
  CLAIM-185, CLAIM-210, CLAIM-694, CLAIM-1165, CLAIM-158, TERM-045,
  CLAIM-331, CLAIM-tmpakhuh: OntoClean says nothing about them.

Quotes the filing leans on (titles, claim, ARGs):
- "a bridge club and a poker club. These are clearly two separate
  entities, even though precisely the same people may participate in both
  ... a club is constituted of a group of people" (LIT-tmph1bqh, p. 164).
- Organization "+O+U+R"; Social Entity "-I+U+R" (LIT-tmph1bqh, p. 162).
- "a common subsuming property providing an identity criterion across
  phases" (p. 165); "So there are two entities: the Country Prussia and
  the Geographical Region Prussia" (pp. 165-166).
- "RED APPLE is ~R +I -D, being therefore a phased sortal" (LIT-tmpomwny,
  §5.1.7); "they can be only sufficient or only necessary", "they can only
  be supplied by rigid properties", "Since identity is an equivalence
  relation ... ρ restricted to φ must also be an equivalence relation"
  (§3.2); Definition 8 (PDF p. 7); categories "rigid but do not carry
  identity" (§5.1.1); mixins "carry identity and are semi-rigid"
  (§5.1.9); the 24/14/8 passage (§5.1).
- Definition 11, external dependence, "neither a part nor a constituent",
  and "only an approximation" (LIT-tmp87u4s, p. 60); "Properties with
  incompatible ICs/UCs are disjoint" (p. 61); Definition 8, unity (p. 59);
  Group of people "when the people change it is a different group" (Table
  3, p. 69); "Rigidity is also intuitively tied to existence ..." (p. 58).

promote_when met: none.

Checks: check_title on all 21 changed files, ok; frontmatter of the new
files parses. Inactive-ok directives: none needed (every non-temporary
code cited in the new prose is Active or Open).

Counts: 3 files created (1 CLAIM, 2 ARGs), 18 edited (1 own THEORY's
relations, 17 dated notes).

### For the retro (phase 2)

- Went right: reading the Guizzardi notes first kept the OntoClean notes to
  what they add (identity against unity; rigidity not sufficient; phases by
  restriction), and showed that the two traditions' ARGs are not
  independent, which the Guizzardi ARG did not say.
- Went wrong, caught: a first draft of the note on CLAIM-tmpieood named
  the wrong ARG (ARG-tmpihelz, Santelices) beside ARG-tmphsiui; fixed
  before reporting.
- Open for the lead: whether the narrower form deserved a code of its own
  (I judged it a condition on Reading B, per ADR-072's "not already
  held").
