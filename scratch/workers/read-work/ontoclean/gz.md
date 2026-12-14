# Reader gz: Guizzardi 2005, read for the OntoClean gap

Brief: read-work v1. Work: LIT-tmpwgdsm. Reader: Claude (worker gz), 2026-12-14.
All quotes are from the copy below, by the thesis's printed page numbers
(PDF page = printed page + 23). Quotes were checked against the text layer;
figures and formulas are garbled in the conversion and are not quoted.

## Provenance

- **Copy read:** https://ris.utwente.nl/ws/files/6042428/thesis_Guizzardi.pdf,
  University of Twente research repository (an institution's repository; the
  copy OpenAlex lists). Fetched with curl on 2026-12-14: HTTP 200,
  `application/pdf`, 4,738,659 bytes, 441 pages, PDF 1.6, with a text layer.
  No challenge. Not committed.
- **Is it the registered text?** Yes. Title page (PDF p. 4): "Ontological
  Foundations for Structural Conceptual Models / Giancarlo Guizzardi /
  Enschede, The Netherlands, 2005 / CTIT PhD Thesis Series, No. 05-74 /
  Telematica Instituut Fundamental Research Series, No. 015 (TI/FRS/015)";
  ISBN 90-75176-81-3; "PROEFSCHRIFT ... Universiteit Twente". Promotor
  C.A. Vissers; Wieringa and Herre on the committee.
- **Conversion:** `pdftotext -layout`. Non-empty line counts match between
  the raw and the page-marked texts (16,892 / 16,891), so nothing was cut;
  diagrams and subscripted formulas are scrambled, prose is intact.
- **Read in full:** Chapter 4, "Universals and Taxonomic Structures",
  pp. 95-140 (4.1 theory, 4.2 profile, 4.3 psychological evidence, 4.5
  related work incl. 4.5.1 OntoClean, 4.6). In 4.4 (the modal logics L1 and
  L2, pp. 118-134) I read the prose and definitions and did not check the
  proofs.
- **Read, parts of other chapters:** 5.3 Integral Wholes (pp. 156-160);
  5.4.2 Essential and Mandatory Parts (pp. 164-171); 5.5 Part-Whole Theories
  incl. 5.5.1 Quantities and 5.5.2 Collections (pp. 171-183); the start of
  5.6 on member-collection and subcollection parthood (pp. 183-187);
  6.2.2 Individuals (endurants and perdurants, pp. 210-212); 6.2.3 Moments
  (pp. 212-215); 6.2.7 Relations and Relators (pp. 236-243); 9.13 Future
  Work (pp. 382-383). 6.2.3 and 6.2.7 were read because a feud is a
  candidate relator (below); they are the same work, not a supplement.
- **Not read:** chapters 1-3, 5.1-5.2, 5.4.1, the rest of 5.6 and 5.7-5.8,
  6.1, 6.2.1, 6.2.4-6.2.6, 6.3-6.5, chapter 7 (Roles), chapter 8, and 9.1-9.12.

## Copies located

| Address | Kind | Outcome, 2026-12-14 |
|---|---|---|
| https://ris.utwente.nl/ws/files/6042428/thesis_Guizzardi.pdf | university repository | Read (HTTP 200, PDF) |
| https://research.utwente.nl/en/publications/32d47c9b-4967-48ff-911f-b88726992462 | repository record page (the LIT's `url`) | Not fetched; not needed |

Status for the filer: read (chapter 4 in full, parts of 5 and 6).

## Summary

A thesis in conceptual modeling. It builds a foundational ontology of
endurants (later called UFO-A) from formal ontology, philosophy of language
and developmental psychology, and uses it to evaluate and redesign UML.
Chapter 4 gives a theory of substantial universals. Only sortals supply a
principle of identity; each individual instantiates exactly one ultimate
substance sortal (a kind), which is rigid. Anti-rigid sortals divide into
phases, whose condition is intrinsic, and roles, whose condition is
relational. Non-sortals (mixins) span kinds, supply no identity and have no
direct instances: categories (rigid), role mixins (anti-rigid) and mixins
(semi-rigid). Chapter 5 adds integral wholes unified by a relation, with
collectives (members playing one role) and functional complexes (parts
playing many roles), and essential, mandatory and inseparable parts.
Chapter 6 adds moments and relators: individual relational properties
that depend on several bearers and mediate them.

## Contribution

A typology of classifiers by meta-property. It takes rigidity and the
sortal/non-sortal line from Guarino and Welty's OntoClean, and Wiggins's
phased sortals, and adds the phase/role split, the partition requirement
for phases, the strengthened dependence of roles, and the leaf categories
(kind, subkind, phase, role, category, role mixin, mixin) with rules for how
they may specialize one another (Table 4-1, pp. 113-114).

## Key results

1. **Two principles, two kinds of universal.** Characterizing universals
   "supply only a principle of application for the individuals they collect,
   the former [sortals] supply both a principle of application and a
   principle of identity" (p. 98). Counting needs a sortal: "a request to
   'count the red in this room' cannot receive a definite answer" (p. 97).
2. **No identity without a sortal; exactly one kind.** Postulate 4.1:
   "Every individual in a conceptual model (CM) of the domain must be an
   instance of a conceptual modeling type (CM-Type) representing a sortal"
   (p. 99). Postulate 4.2: it "must instantiate exactly one CM-Type
   representing an ultimate Substance Sortal" (p. 100). The argument:
   "It is not the case that two incompatible principles of identity could
   apply to the same individual x, otherwise x will not be a viable entity"
   (p. 99).
3. **Rigidity is modal.** "A rigid universal is one that applies to its
   instances necessarily, i.e., in every possible world" (p. 101); Person
   applies so that "instances of Person cannot cease to be so without
   ceasing to exist" (p. 100). Worlds may be read as time intervals in
   branching time (p. 168: "each world is taken as a time interval in a
   (factual or counterfactual) time branch").
4. **Phased sortals are anti-rigid.** "Sortals that possibly apply to an
   individual only during a certain phase of its existence are named
   phased-sortals ... Contrary to substance sortals, phased-sortals are
   anti-rigid universals" (p. 102). Postulate 4.3: "A CM-Type representing
   a rigid universal cannot specialize (restrict) a CM-Type representing an
   anti-rigid one" (p. 103).
5. **Phases: intrinsic, a partition, every phase reachable.** Phases
   "constitute possible stages in the history of a substance sortal",
   e.g. "Town and Metropolis of a City" (p. 103). They partition the kind,
   and "it is always possible (in the modal sense) for an instance x of S to
   become an instance of each Pi" (p. 104). "For a phase P, ϕ represents a
   condition that depends solely on intrinsic properties" (p. 104).
6. **Roles: relational.** "For a role R, conversely, ϕ depends on extrinsic
   (relational) properties ... an entity plays a role in a certain context,
   demarcated by its relation with other entities" (p. 104). The
   restriction condition is part of the role: minimum cardinality at least 1
   (p. 112). Stronger than OntoClean: "x and y must also be related via a
   relationship r, where r is the restriction condition" (p. 135).
7. **Mixins span kinds and count nothing.** Dispersive universals "cover
   many concepts with different principles of identity" and "cannot have
   direct instances" (p. 105); Postulate 4.4: they cannot specialize a
   sortal (p. 105). «category» is "a rigid mixin that subsumes different
   kinds"; «roleMixin» types "represent dependent anti-rigid non-sortals";
   «mixin» represents "non-rigid non-sortals", e.g. Seatable, essential to a
   chair and accidental to a crate (pp. 112-113).
8. **A social being is not its group of members.** A Group with "an
   extensional principle of identity, i.e. two groups are the same iff they
   have the same members", is "generally incompatible with a principle
   supplied by Social Being: we can change the members of a company,
   football team or music band and still have the same social being"; if
   The Beatles were an instance of both, the question whether it was the
   same thing after a change of drummer would be "both affirmative and
   negative!" (p. 108). The fix models the band and its group of members as
   "distinct individuals" (p. 108).
9. **The kind is the modeler's choice.** "The choice itself, however, is
   always left to the model designer" (p. 108); the same for essential parts,
   "conceptualization-dependent" (p. 168).
10. **No splitting, no merging.** Gupta's separation requirement "prevents
    unlawful conceptualizations in which a substantial individual splits or
    in which two individuals can become one while maintaining the same
    identity" (p. 124).
11. **Sortals carry persistence.** The logics' aim is "the former's
    exclusive ability to supply a principle of persistence and transworld
    identity to its instances" (p. 140).
12. **Integral wholes need a unifying relation.** For an integral whole "a
    further unifying condition among the constituent parts must be
    fulfilled" (p. 156); its atoms form a closure system under a relation R,
    "a characteristic relation or unifying condition" (p. 158, Def. 5.5).
13. **Collectives: one role, uniform.** "In a collection, all member parts
    play the same role type"; in complexes "a variety of roles can be played
    by different components"; collections are "limit cases of ...
    functional complex, in which parts play one single role forming a
    uniform structure" (p. 183). "collectives do not necessarily obey an
    extensional principle of identity", and "intentional collectives obeying
    non-extensional principles of identity" are admitted (p. 183).
    Membership is intransitive (p. 185).
14. **Dependence, specific and generic.** Existential dependence: "as a
    matter of necessity, y must exist whenever x exists" (p. 164, Def.
    5.10); generic dependence on a universal (p. 167, Def. 5.12); essential,
    mandatory and inseparable parts (pp. 164-170).
15. **Endurants and perdurants.** Endurants are "wholly present whenever
    they are present"; perdurants, e.g. "a conversation ... the Second World
    War and a business process", "cannot exhibit change in time in a genuine
    sense" (pp. 210-211). The ontology is of endurants only (p. 211).
16. **Relators.** Relational moments include "a kiss, a handshake, a
    covalent bond, but also social objects such as a flight connection, a
    purchase order and a commitment or claim"; "intrinsic moments are
    dependent of one single individual; relational moments depend on a
    plurality of individuals" (p. 213). A relator is "an aggregate of all qua
    individuals that share the same foundation", mediates at least two
    distinct individuals, and its bearer is "the mereological sum of the
    individuals that r mediates" (p. 240). Its foundation "can be seen as a
    type of historical dependence", and "founding individuals are typically
    perdurants" (p. 239). Footnote 55: "Relators are genuine integral wholes"
    (p. 240).

## Assumptions

- Classes in a model stand for universals; the theory types substantials
  (endurants), not events or processes (pp. 95, 211).
- Possible-worlds modality; Leibniz's law holds for identity (p. 127).
- Kinds are taken as given by the modeler: the thesis says how a choice of
  kind constrains a model, not how to find the kind (p. 108).
- The psychology of sortal learning (Xu, Carey, Macnamara) is taken as
  evidence that human individuation is sortal-based (pp. 114-118).

## Concepts

Sortal; characterizing universal; principle of application; principle of
identity; substance sortal (kind); subkind; rigid, non-rigid, anti-rigid,
semi-rigid; phased sortal; phase (phase partition); role (restriction
condition, allowed type); mixin, category, role mixin; dispersive universal;
separation; integral whole; unifying relation; closure system; collective;
functional complex; quantity; member-collection and subcollection-collection
parthood; existential and generic dependence; essential, mandatory,
inseparable part; endurant and perdurant; moment, mode, qua individual,
relator, foundation, mediation.

## Verdict on the source's characterization

LIT-tmpwgdsm's summary and the lead's WHY.

- **Right:** author, year, PhD thesis, University of Twente, Telematica
  Instituut Fundamental Research Series 015. It builds on OntoClean's
  rigidity and identity a typology of kinds, subkinds, phases, roles and
  mixins (pp. 105-114, 134-135). Phases are anti-rigid sortals an individual
  passes through keeping its identity (pp. 102-104). The phase is
  intrinsic and the role relational, as WHY says (p. 104). Collectives are
  wholes with uniform members (p. 183).
- **Qualify:** "the basis of the Unified Foundational Ontology": the thesis
  says UFO-A is "essentially the foundational ontology proposed here"
  (p. 382), so that holds. "OntoUML" does not occur in the thesis; it speaks
  of "an ontologically well-founded version of UML". The name is later, so
  the LIT should not attribute it to the thesis.
- **Qualify:** "refines OntoClean's" is right in kind, but Guizzardi also
  departs from OntoClean (p. 134-135): rigid sortals are always independent;
  "mixin" means a non-sortal, not OntoClean's conjunctions of properties;
  roles need a relation, not just notional dependence; phases must form
  partitions. OntoClean's unity meta-property gets no treatment in
  chapter 4; unity is taken up as integral wholes in chapter 5.
- **Missing from the source:** the relator (chapter 6), which bears on the
  feud claim more directly than the collective.

## Bearing on each code

**CLAIM-tmptxj4f** (kinds of individual organization = combinations of
TERM-071's senses). **Qualifies; the claim's "kind" is ambiguous on this
typology.** In Guizzardi's terms, a classifier gives identity and counting
only if it is a sortal (p. 98, Postulate 4.1), and each individual has
exactly one kind (Postulate 4.2). A persistence profile is shared by things
with different principles of identity: the claim's own examples are a feud,
a firm, a dormant coalition and an archived rule. A classifier that spans
kinds is dispersive, so on this typology it is a mixin with no direct
instances (pp. 105, 112-113), not a kind. And if an organization can gain or
lose a sense and stay the same organization, the profile class is
anti-rigid for it (p. 102). Then it is a phase if the sense is intrinsic, a
role if relational. Two readings of the claim, filed apart if filed:
- *Reading A, profile classes as mixins:* profiles classify organizations
  across kinds, as Seatable does (p. 113). The claim survives but does not
  individuate; "kind of individual" would have to be read as Guizzardi's
  category or mixin.
- *Reading B, profile classes as kinds:* each profile carries its own
  principle of identity. This needs each profile to be rigid, so an
  organization could not change its profile and survive (p. 100). A feud
  going dormant (CLAIM-tmpga8oe, sense 5 kept, senses 1-2 lost) would then
  be a new individual. That is a cost of Reading B, stated, not argued.

**TERM-071** (the five senses). **Parallel and a mapping; the term's "Not a
criterion of individuality" fits Guizzardi.** In his scheme the principle of
identity comes from the kind, not from any property an individual has. A
mapping, the reader's and unverified against any case:
- *A kind's mark* would need a sense the organization has necessarily and
  that tells sameness. Only sense 3, historical (transmission, CLAIM-329), is
  about which later thing is the same one. But sense 5 can branch and so "is
  not identity" (TERM-071; CLAIM-287), and Guizzardi's separation forbids
  splitting and merging for an identity (p. 124). So sense 3 could carry
  identity only where transmission does not branch (QUESTION-118's several
  successors).
- *Phases* (intrinsic, the organization passing in and out): sense 1 (a
  slowly changing collective variable) and sense 2 (characteristic responses
  continuing) when they come and go; active and dormant as a phase
  partition, with sense 5 the disposition kept across it. Guizzardi counts
  dispositions as intrinsic moments (p. 213).
- *Role-like* (relational): sense 4, viable, is "a question about a
  constraint set fixed independently of the dynamics" (TERM-071), relative
  to an environment. But a Guizzardi role needs a material relation to
  specific others (pp. 104, 135, 240), and an environment's constraint set
  is not obviously one. So sense 4 is relational without being a role in his
  sense; a mismatch, not a fit.

**QUESTION-tmpkifhm.** **Bears on it by supplying a frame for the
question's answers.** "The profile classifies" splits into Reading A and B
above. "The profile is one axis" is Guizzardi's picture: kinds carry
identity, and phases, roles and mixins classify within or across them.
"The profile says nothing of kind" is also open on his view, since kinds
are fixed "by the model designer" (p. 108).

**CLAIM-tmpieood** (criteria with different roles do not combine into one
classification). **Supports, from another tradition; the closest support
the claim has.** Godfrey-Smith's two roles, "a matter of tokens", counting
and descent, against "how a particular thing lives", map onto Guizzardi's
principle of identity against principle of application (p. 98). The
thesis gives a reason why they differ in role: a principle of identity must
apply in every world and be unique to the individual (pp. 99-100), while a
characterizing property need not. Two limits. Guizzardi's typology
classifies universals, not Santelices's or TERM-071's criteria. And he
does let classifiers combine (subkinds under a kind, phases crossed with
subkinds, Figure 4-4, p. 110), but only with one kind fixed above them.
So the support is for "a profile classifies only if the criteria serve one
role"; read as "a profile classifies within a kind fixed otherwise".

**CLAIM-tmpga8oe** (a sustained feud as an organization in its own right).
Guizzardi gives three places for a feud; **alternatives, the reader's**:
- *A relator* (best fit). A material relation mediated by an individual
  relator, existentially dependent on a plurality of bearers (pp. 213,
  240), founded on a perdurant by "historical dependence" (p. 239), which
  is CLAIM-tmpakhuh's founding injury. Bunge's bonding relations "alter the
  history of the involved relata" (p. 237). On this reading the feud is
  distinct from either party (supports the statement's first half), but
  *specifically dependent* on its parties: it cannot outlast either party.
  It can end while both survive, as an enrollment or marriage can. It can
  outlast "some of its carriers" only if the relata are the families,
  social beings whose identity survives a change of members (p. 108), not
  the individual people. That answers the WHY's dependence question: yes,
  on the families, not on the members.
- *A collective* (poor fit). A collective's members all play "the same role
  type" (p. 183) under one unifying relation (p. 158). The feud's members
  would be the two families, both playing "party to the feud". But the
  parties take opposite roles in each exchange (avenger, offender), which
  makes it a functional complex if anything (p. 183). And a collective is a
  substantial whole of members, so this reading makes the feud a group of
  two families, which is not the claim.
- *A perdurant*. Guizzardi lists "the Second World War" and "a
  conversation" as perdurants (p. 211). If a feud is a long process, it
  "cannot exhibit change in time in a genuine sense" (p. 211): it would not
  persist through change as the claim's statement says. The thesis gives no
  ontology of perdurants (UFO-B is future work, p. 382).
  On the identity criterion the WHY asks for: on the relator reading, the
  feud's identity is fixed by its relata and its foundation, "all qua
  individuals that share the same foundation" (p. 240). So a revived feud is
  the same one if it shares the foundation (the founding harm), which bears
  on CLAIM-329's line between transmission and recurrence. That is the
  reader's inference; Guizzardi says nothing of revival. Unity: the
  relator's integral-whole status, footnote 55, rests on "the relation of
  common foundation" (p. 240).

**THEORY-549** (groups with the same members can still be two). **Supports
in part; a parallel with a difference.** Guizzardi's Beatles case (p. 108)
gives Ritchie's point that a social being is not its members' group, but
his remedy is two individuals of two kinds (an organization and a group
with extensional identity), not two groups of one kind. His collectives
may have "non-extensional principles of identity" (p. 183), which leaves
room for Ritchie's Coincidence without arguing for it.

**Held entries from the context file.** QUESTION-118: bounds, by the
separation requirement (p. 124): if several successors continue a
collective in different respects, none is its identity on this view.
CLAIM-329: parallel; Guizzardi separates qualitative from numerical
sameness for moments (pp. 214-215) and quantities (p. 176, "a relation of
equivalence, not one of numerical identity"). CLAIM-287: parallel, same
point as TERM-071 sense 5. QUESTION-086: supports the "yes" in form, since
coinciding objects can share every property at a world and differ in kind
(statue and clay, pp. 127-128), but says nothing of constraint production.
CLAIM-694: parallel; a principle of application without identity
(pp. 98, 119). CLAIM-195: parallel; kinds as the modeler's choice (p. 108).
No bearing found: THEORY-590, THEORY-531, CLAIM-185, CLAIM-210, CLAIM-1165,
CLAIM-158, TERM-046, TERM-045, QUESTION-035, QUESTION-093, DISTINCTION-020,
CLAIM-331.

## Limitations

- **A modeling theory, not metaphysics of organizations.** Examples are
  persons, students, customers, clubs; no self-maintaining or social
  organization is analyzed as such. "Social Being" is named and not
  theorized (p. 108).
- **Kinds are given, not found.** The thesis says what follows from calling
  something a kind (p. 108) and offers no test for which universal is the
  kind. Applied to the record, it can say where a profile would sit, not
  which profiles are kinds.
- **Endurants only.** Processes, which a feud or a conflict may be, are
  outside its scope (p. 211); relators are endurants founded by perdurants
  (p. 239), and how they persist through change is not discussed in the
  parts read.
- **The psychological evidence** shows that infants individuate by sortals
  (pp. 114-118); it does not show that every domain's individuals have one
  kind. The step from cognition to the ontology is asserted (p. 114,
  Chomsky's analogy).
- **Postulate 4.2's proof** (p. 100) assumes that a phased sortal cannot
  supply identity because it applies contingently, which is the point at
  issue for anyone who would let a phase carry identity.
- A slip: footnote 55 (p. 240) cites section 5.4 for integral wholes, which
  are in 5.3.

## Candidate THEORY sentences

1. "In Guizzardi's typology of universals only a rigid sortal (a kind)
   supplies a principle of identity, each individual instantiates exactly
   one kind, anti-rigid sortals divide into phases, whose condition is
   intrinsic, and roles, whose condition is relational, and non-sortals
   (mixins) that span kinds supply no identity and have no direct
   instances." `promote_when`: a second reader confirms each of the four
   parts against chapter 4 (pp. 98-113: p. 98 identity; p. 100 Postulate
   4.2; p. 104 the phase/role conditions; pp. 105, 112-113 mixins).
2. "Guizzardi takes a material relation such as an enrollment or a marriage
   to be mediated by a relator, an individual relational property that
   depends existentially on at least two mediated individuals and is
   individuated by its foundation, typically an event." `promote_when`: a
   second reader confirms it against section 6.2.7 (pp. 236-243).

## Neighbours and supplements

None. The work itself was read. No other work was read or quoted; works
Guizzardi cites (Wiggins, Strawson, van Leeuwen, Gupta, Simons, Bunge,
Mulligan and Smith) are reached only through his text, and any use of them
is second-hand through this thesis. The registered OntoClean papers
(LIT-tmph1bqh, LIT-tmpn20zk, LIT-tmpomwny, LIT-tmp87u4s) were not read
here; Guizzardi's account of OntoClean (pp. 134-135) is his, not theirs.

## The recheck

Searched the record for: OntoClean, Guizzardi, sortal, rigid/anti-rigid,
Wiggins, principle/criterion of identity, relator, qua, existential
dependence, integral whole/unifying relation/closure system, Bunge, Simons,
phase, DOLCE/Masolo/UFO, extensional identity/same members, relational
property. Found and opened:

- **THEORY-575** (Proposed; Ritchie 2020: organized social groups as
  structured wholes, feature groups as social kinds). Not in the WHY.
  Parallel: Guizzardi's Social Being and Group split (p. 108) is a version
  of the organized-group side; his "collective" is closer to a group of
  members than to Ritchie's organized group.
- **CLAIM-tmpakhuh** (Proposed; the founding injury). Not in the WHY.
  Parallel, strong: a relator is founded by a perdurant (p. 239), so on the
  relator reading the injury is the feud's foundation and individuates it.
- **CLAIM-477** (Active; relata to relations as realizations to specs) and
  **CLAIM-134**, **CLAIM-136** (Proposed; structural realism and relata).
  Not in the WHY. Guizzardi's relators are dependent on their relata and
  relata are independent substantials (pp. 213, 240): his ontology puts
  relata first, against CLAIM-136 and with CLAIM-134's dilemma. Bearing:
  objects to CLAIM-136 as a rival view, no more.
- **CLAIM-tmpz9c65** (Proposed; a feud among factions competing with its
  host). Not in the WHY. No bearing beyond that of CLAIM-tmpga8oe.
- **QUESTION-298** (rival fans' reciprocation): no bearing.
- The registered OntoClean LITs above (all Deferred) are the only other
  hits for OntoClean. "Relator" hits (NOTE-315, NOTE-681, LIT-878, LIT-364)
  were checked by title only and are about other senses of the word.
- No "not held" verdict is overturned: the record holds no entry on
  sortals, rigidity, phases or relators beyond the registrations of this
  batch and Ritchie's (THEORY-549, THEORY-575, NOTE-390).

## For the retro

- **Went right:** the repository PDF was served at once with a text layer,
  and the page markers made printed pages exact (PDF = printed + 23).
  Reading beyond the assigned chapter into 6.2.7 found the relator, which
  fits the feud claim better than the collective the WHY pointed to.
- **Theory held and found wrong:** I expected chapter 4 to treat unity, as
  OntoClean does; it does not. Unity appears only as integral wholes in
  chapter 5, and OntoClean's unity and dependence meta-properties are
  narrowed or dropped (p. 134). The WHY's frame (OntoClean's four
  meta-properties) fits OntoClean's own papers better than this thesis.
- **Note for the lead:** the record's "kind of individual" (CLAIM-tmptxj4f)
  and Guizzardi's "kind" are different words; any filing should say which.

## Filing

Filed 2026-12-14 under brief file-reading v2 in /home/user/nucleation,
branch claude/ontoclean-reading-1797284134, uncommitted for the lead,
following the lead's CHANGES 1-5.

FILES CREATED
record/notes.d/NOTE-tmp5vbar.md
record/theory.d/THEORY-tmptzjwd.md
record/theory.d/THEORY-tmpy0ael.md
record/claims.d/CLAIM-tmpuuwxk.md
record/claims.d/CLAIM-tmpfehmw.md
record/claims.d/CLAIM-tmppy3iw.md
record/claims.d/CLAIM-tmph8s62.md
record/claims.d/CLAIM-tmpwz4gm.md
record/arguments.d/ARG-tmphsiui.md

FILES EDITED
record/literature.d/LIT-tmpwgdsm.md
record/terms.d/TERM-071.md
record/claims.d/CLAIM-tmptxj4f.md
record/questions.d/QUESTION-tmpkifhm.md
record/claims.d/CLAIM-tmpieood.md
record/claims.d/CLAIM-tmpga8oe.md
record/claims.d/CLAIM-tmpakhuh.md
record/theory.d/THEORY-549.md
record/questions.d/QUESTION-035.md
record/questions.d/QUESTION-118.md
record/questions.d/QUESTION-086.md
record/claims.d/CLAIM-287.md
record/claims.d/CLAIM-329.md
record/theory.d/THEORY-575.md
record/claims.d/CLAIM-136.md

What each is:
- **NOTE-tmp5vbar** (Read, 195 lines). History names the copy, what was
  read and what skipped, and both page schemes (printed; PDF = printed +
  23). "Read" is the lead's ruling and applies to chapter 4; the history
  says chapters 5 and 6 were read only in the sections named.
- **THEORY-tmptzjwd** (Proposed): chapter 4's typology. It corroborates
  CLAIM-tmpieood and bears_on QUESTION-tmpkifhm, QUESTION-086 and
  QUESTION-118.
- **THEORY-tmpy0ael** (Proposed): relators (6.2.7). This is a second
  THEORY beyond the lead's one. I filed it because the relator alternative
  claim needs a reading to rest its grounds on; drop it if unwanted, and
  CLAIM-tmppy3iw's grounds fall back to LIT-tmpwgdsm. It bears_on
  QUESTION-035.
- **LIT-tmpwgdsm**: Deferred to Active, history v2, summary rewritten.
  "OntoUML" was removed from the summary and the correction recorded in
  history; the citation was checked against the title page.
- **Alternatives** (all Proposed, thesis, interpretive, with defeated_if,
  in the assistant's voice; each summary names the others):
  - Readings A and B: CLAIM-tmpuuwxk (mixin) and CLAIM-tmpfehmw (kind; the
    cost, a dormant feud becoming a new individual, is under "Its cost").
    Both bear_on QUESTION-tmpkifhm.
  - Feud: CLAIM-tmppy3iw (relator), CLAIM-tmph8s62 (collective) and
    CLAIM-tmpwz4gm (perdurant). Each states what the feud depends on and
    what ends it, and each bears_on QUESTION-035. The relator and
    collective claims also bear_on QUESTION-218.
  - None uses objects_to: none contradicts CLAIM-tmptxj4f or
    CLAIM-tmpga8oe.
- **ARG-tmphsiui** (analogy, Proposed): grounds THEORY-tmptzjwd, concludes
  CLAIM-tmpieood.
- **Dated notes** ("Note of 2026-12-14: Guizzardi (2005), read") on all 14
  edited entries other than the LIT. Each was appended after any note
  already there, and each file was reread just before. No status changed
  on any held entry.

Quotes the filing leans on (printed pages):
- p. 98: sortals "supply both a principle of application and a principle
  of identity"; characterizing universals "only a principle of
  application" (THEORY-tmptzjwd, ARG-tmphsiui, CLAIM-tmpuuwxk).
- p. 100: Postulate 4.2, "exactly one CM-Type representing an ultimate
  Substance Sortal"; "instances of Person cannot cease to be so without
  ceasing to exist" (CLAIM-tmpfehmw).
- p. 101: "A rigid universal is one that applies to its instances
  necessarily, i.e., in every possible world".
- p. 102: phased sortals "anti-rigid universals".
- p. 104: phase condition "depends solely on intrinsic properties"; role
  condition "depends on extrinsic (relational) properties".
- p. 105: dispersive universals "cannot have direct instances".
- p. 108: the Beatles passage; "left to the model designer".
- p. 124: the separation requirement (TERM-071, QUESTION-118, CLAIM-287).
- p. 183: collectives, "all member parts play the same role type".
- pp. 210-211: perdurants "cannot exhibit change in time in a genuine
  sense" (CLAIM-tmpwz4gm).
- p. 213: "relational moments depend on a plurality of individuals".
- p. 239: foundation as "a type of historical dependence"; "founding
  individuals are typically perdurants" (CLAIM-tmpakhuh, CLAIM-tmppy3iw).
- p. 240: "an aggregate of all qua individuals that share the same
  foundation"; the bearer is "the mereological sum".
- p. 382: "UFO-A: essentially the foundational ontology proposed here".

promote_when met: none.

Bearings left out, and why:
- CLAIM-694 and CLAIM-195: parallels too general to say anything (a
  principle of application without identity; the kind as the modeler's
  choice).
- CLAIM-134 and CLAIM-477: the bearing is the same as CLAIM-136's and
  says nothing more.
- QUESTION-218: it gets bears_on from two alternative claims but no dated
  note.
- The context file's entries with no bearing (THEORY-590, THEORY-531,
  CLAIM-185, CLAIM-210, CLAIM-1165, CLAIM-158, TERM-046, TERM-045,
  QUESTION-093, DISTINCTION-020, CLAIM-331) got no note.

Works quoted that need their own LIT: none. The NOTE quotes only
Guizzardi. Gupta, Wiggins and Bunge are named as his sources, and that is
a mention under ADR-114 point 3, not a quote. Unidentified works: none.

Directive: one inactive-ok-file directive, in the NOTE, for THEORY-549,
THEORY-575 and CLAIM-136 (all Proposed). The dated notes cite only
temporary codes, Active entries and Open questions, so they need none.

Checked: `luria.lint.check_title` passes on all 10 created files and the
LIT. No luria repair, link, index or lint was run. No email address was
sent anywhere.

### For the retro (filing)

- **Went right:** the reader's report had the alternatives already
  separated, so each became a claim with no rereading. The quotes were
  rechecked against the text while drafting, and two overreaches were
  caught and fixed: an enrollment example the thesis does not give, and a
  "distinct from the pair as a group" that CLAIM-tmpga8oe does not say.
- **Went wrong:** the lead asked for one THEORY, and the relator claim
  needed a second. I filed it and flagged it, not asked first.
- **Theory found wrong:** none.
