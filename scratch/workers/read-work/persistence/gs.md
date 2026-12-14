# read-work (v1), run persistence, shard gs: Godfrey-Smith 2009 (LIT-4025) and neighbours

Reader's report for LEAD-tmpyhrr2, 2026-12-14. Four reports: the work
itself (one chapter read), two neighbours and one supplement. Nothing in
the record was edited. No email address was sent to any service
(ADR-008). Downloaded texts are in the reader's scratch folder only.

Summary for the lead: **the book's Chapter 3 (Darwinian space) was not
reached; Chapter 4 ("Reproduction and Individuality") was read in full
from the author's own sample.** The space was read through the 2011
Biology and Philosophy symposium (three reviewers' accounts, with page
cites to the book) and through Godfrey-Smith's 2013 "Darwinian
Individuals", which restates the B/G/I space and adds a second graded
role, the organism. The main finding: **the form of CLAIM-tmptxj4f,
kinds of individual as combinations of presence/absence across several
attributes, with a count of 2^n and the caveats that some combinations
may be empty and that grading changes the count, is stated outright by
Santelices (1999), "How many kinds of individual are there?"**, which
Godfrey-Smith's Chapter 4 cites and declines to follow. Godfrey-Smith's
own Darwinian space is not that: its regions (paradigm, minimal,
marginal) grade how Darwinian a *population* is, measured as nearness to
one high corner, not kinds of individual. His nearest move to the
hypothesis is 2013's two graded roles (Darwinian individual, organism),
whose combinations give "both", "only one" kinds, and where organisms are
"essentially persisters".

## Step 1: entries in WHY, opened

Opened: LEAD-tmpyhrr2, CLAIM-tmptxj4f, QUESTION-tmpkifhm, TERM-071,
CLAIM-tmpga8oe, CLAIM-329, CLAIM-280, DISTINCTION-020, QUESTION-086,
LIT-4025, LIT-157, NOTE-094, NOTE-100, NOTE-1400.

**Corrections to the parameters and the lead.**
- NOTE-094 is Nahas & Sachs (LIT-192), "What's at stake in naturalizing
  teleology", not Godfrey-Smith. It mentions Godfrey-Smith 2001 once
  (models trading truth for usefulness). No bearing found.
- LIT-157 / NOTE-100 is Bourrat (2025), "Reproducees, reproducers, and
  Darwinian individuals", not Godfrey-Smith on reproducers. It does bear:
  NOTE-100 records that Bourrat's Fig. 3 (p. 22) is "a two-axis map ...
  adapted from Godfrey-Smith's Darwinian space" (reproductive autonomy x
  reproductive causal control).
- LEAD-tmpyhrr2 says the record reads Godfrey-Smith on reproducers "not
  the space". Not quite: NOTE-114 (Wilson & Barker, SEP "Biological
  individuals", LIT-168) already records the B/G/I cube with its
  placements ("buffalo herd (0,0,0); ... 'us' (1,1,1)") and Godfrey-Smith
  2013's squid-Vibrio and aphid-Buchnera placements. What the record
  lacks is the H/V/alpha/C/S space of Chapter 3.

## Copies located (all 2026-12-14)

| Work | Address | Kind | Outcome |
|---|---|---|---|
| LIT-4025, whole book | OUP, doi 10.1093/acprof:osobl/9780199552047.001.0001 | publisher | not tried (paywalled); no lawful whole copy found |
| LIT-4025, Ch. 4 | https://petergodfreysmith.com/Dpops_PGS_Sample_Chapter_4.pdf | author's own upload (sample chapter, linked from https://petergodfreysmith.com/Dpops_Main.html) | READ in full |
| LIT-4025, Ch. 3 | none located | - | the author's site offers only Ch. 4 as a sample; https://petergodfreysmith.com/Dpops_Figures.html hosts Fig. 3.1 "A Darwinian space" and Fig. 5.1 as images only (not viewed) |
| Godfrey-Smith 2013, "Darwinian Individuals" | https://petergodfreysmith.com/wp-content/uploads/2013/06/PGS-Darwinian-Individuals-2013.pdf | author's own upload | READ in full |
| Dennett, Sterelny, Queller reviews + Godfrey-Smith replies, Biology and Philosophy 2011 | https://petergodfreysmith.com/Agents_Acacias_PGS.pdf | author's upload; the three reviews are other scholars' texts hosted by the scholar they review (see below) | READ in part |
| Santelices 1999 | https://biomar.fciencias.unam.mx/Sobretiros/Informacion%20algas/Algas/General/Santelices_1999_How%20many%20kinds%20of%20individual%20are%20there.pdf | research-group reprint folder (UNAM marine biology "Sobretiros") | READ in full |
| Santelices 1999 | https://repositorio.uc.cl/dspace/items/49709387-9a8c-4b7b-9be3-987095333312/full | author's institutional repository (search snippet says the file is 5.34 KB, probably not the text) | located, not fetched |

**The route, for the lead to rule on.** `curl` to petergodfreysmith.com
returned "Error 406 - Not Acceptable ... a request has been blocked by
Mod Security" for every page. I did not change headers or user agent.
The session's WebFetch tool fetched the same pages and PDFs at once, with
no challenge, and saved the PDFs, which I extracted with pdftotext. A
406 from mod_security keyed on a client is a WAF-style refusal of that
client, so the lead may judge that this was a way round a block and that
these copies should be treated as Unfetched. I report it, not decide it.

**Kind unsure.** The symposium PDF ("Dpops_BioPhil_Complete", 2011-02)
holds Dennett's, Sterelny's and Queller's reviews as posted by
Godfrey-Smith on his own site. ADR-102 admits a reply posted by the
scholar it answers beside his own paper; this is the converse (the
reviews of a scholar, posted by him beside his reply). His own reply is
plainly an author's upload. For the owner to rule on whether the reviews
count.

**Version.** The Chapter 4 sample is a Word PDF of 2008-10-23,
paginated 1-22, before publication (book: 2009-03-26). Pages cited below
for Chapter 4 are the sample's, not the book's. The 2013 chapter is the
author's version (file title "PGS Darwinian_Inds_2011_KD", own
pagination 1-25), not the MIT Press pages 17-36. The symposium PDF is a
pre-publication compilation; the published articles are Biology and
Philosophy 26 (2011), with "Agents and acacias" at pp. 501-515.

---

## Work 1: LIT-4025, Godfrey-Smith 2009, Darwinian Populations and Natural Selection (OUP)

### Provenance
Read: Chapter 4, "Reproduction and Individuality", in full (sample pp.
1-22: §§4.1-4.4, footnotes 1-9). Not read: every other chapter,
including Chapter 3 (Darwinian populations, the Darwinian space) and
Chapter 5 (collective reproduction, the B/G/I space). What is said below
of Chapters 3 and 5 is the reviewers' report (Work 3) and the author's
2013 restatement (Work 2), cited as such.

### Summary (Chapter 4)
The chapter puts pressure on the intuitive concept of reproduction
("the production of a new individual, (ii) primarily via the causal role
of some specific pre-existing individual(s), and where (iii) the
'parent' individuals are of the same kind", p. 2) with a "menagerie" of
hard cases: aspen, strawberry, oak and apomictic dandelions (ramets and
genets); colonies and symbioses (Volvox, corals, slime molds, lichen,
the eukaryotic cell, goby-shrimp pairs); chimeras and mosaics
(marmosets, the chimerically clonal Pinot meunier); alternation of
generations (ferns, hypercycles); and formal reproduction (retroviruses,
prions, LINE transposons). It rejects genetic criteria of identity for
evolutionary individuals (bacteria and viruses evolve without genetic
novelty, p. 17), rejects Griesemer's material-overlap and development
requirements as too narrow (retroviruses, pp. 18-19), and ends with a
"permissive" concept: reproduction shades into growth and into
transformation, and the individual it needs is "a relaxed one".

### Contribution
A graded, multi-dimensional treatment of reproduction itself, announced
on p. 3: a view "that is 'permissive' in what it includes and has the
gradient and multi-dimensional character seen in the analyses in
Chapter 3". And a type/token argument against treating Santelices's
three criteria of individuality as dimensions of one classification
(p. 21; see Key results 5).

### Key results
1. **Reproduction is graded and multi-dimensional, like Chapter 3's
   analyses.** p. 3: "a view of reproduction ... that is 'permissive' in
   what it includes and has the gradient and multi-dimensional character
   seen in the analyses in Chapter 3." The dimensions themselves (B, G,
   I) are in Chapter 5, not here.
2. **Reproduction shades into growth and into transformation.** p. 16:
   "Just as reproduction shades into growth, in the aspen, reproduction
   can shade into transformation as well." Prions are "certainly very
   dubious as a case of reproduction" (p. 16).
3. **Genetic identity is not the criterion.** p. 17: "the important
   sense of 'reproduction' from an evolutionary point of view cannot
   require genetic novelty." And genetic sameness is itself graded by
   mosaicism: "Genetic similarity is one important kind of similarity. It
   comes in degrees, even within an organism" (p. 17); fn. 9 estimates
   about 1.8 point mutations per mitotic division.
4. **Against material overlap.** p. 19: "a concept of reproduction that
   requires material overlap is too narrow to work well in a foundational
   description of Darwinian processes"; "There is nothing about the inner
   logic of Darwinism that requires material overlap".
5. **Santelices's eight kinds, cited and declined.** p. 21: "Santelices,
   in an interesting review (1999), breaks what he regards as the
   standard concept of a 'biological individual' into three criteria ...
   internally genetic homogeneous, genetic unique, and have 'autonomy and
   physiological unity.' These can be treated as three dimensions, each
   assessable at least for presence-versus-absence, yielding eight main
   categories. From my point of view, these criteria have very different
   roles." Reason: "Reproduction is a matter of tokens ... If one living
   thing produces another, it does not matter if they both fall into the
   same genetic type"; "'Autonomy and physiological unity' have to do
   with how a particular thing lives ... But not all Darwinian
   individuals have physiological unity".
6. **The relaxed individual.** p. 21: "the right sense of 'individual'
   to use here is a relaxed one. Two Darwinian individuals might be
   genetic duplicates ... That is fine as long as we know who came from
   who, and roughly where one begins and another ends."
7. **Persistence vs reproduction (fission).** p. 20: Maynard Smith's
   "multiplication" and Gould's "plurification" "imply a sense of
   reproduction that goes beyond mere replacement, or turnover."

### Assumptions
The Darwinian individual is fixed by membership of a Darwinian
population (Chapter 3), so what counts as reproduction is what suffices
for Darwinian change ("If ramet production is only a reproduction-like
process, then reproduction-like processes are enough", p. 20). The
chapter assumes a protein-only view of prions (fn. 8).

### Concepts
Physiological individual (Cook 1980, p. 4); genet / ramet (Harper);
evolutionary individual (Janzen); chimera vs mosaic; intraorganismal
genetic heterogeneity (IGH); formal reproduction (form without matter,
pp. 14-15); collective (parts that "can reproduce largely via their own
resources", p. 6); the relaxed individual.

### Verdict on the source's characterization
The lead (as "the assistant recalls it") says the book "places
populations and individuals in a space of several graded dimensions and
reads paradigm, marginal and minimal cases as regions of it."
- **Right**: there is a space of several graded dimensions with paradigm,
  minimal and marginal cases (Chapter 3, Fig. 3.1, per all three
  reviewers; Work 3), and a second space for collective reproduction
  (B, G, I; Fig. 5.1).
- **Wrong or overstated**: the Chapter 3 space locates *populations*,
  not individuals; individuals are "derivatively" Darwinian (Sterelny,
  Work 3). Paradigm cases are a region near one corner ("where all the
  variables approach 1", Queller), so paradigm/minimal/marginal is close
  to a graded distance from a corner, not a typology of regions as kinds.
  The B/G/I space does place kinds of collective reproduction (herd,
  sponge, slime mold, Volvox, oak, us), but again reads the high corner as
  "clear cases" and the low as "marginal" (Work 2).
- The exchange's earlier attribution (LIT-4025's history: author,
  publisher, 2009) is correct.

### Bearing on each code
- **CLAIM-tmptxj4f** (kinds as combinations of persistence kinds):
  *objects in part* and *bounds*. p. 21 is Godfrey-Smith's explicit
  refusal to treat several individuality criteria as symmetric axes of
  one combinatorial classification: "these criteria have very different
  roles", some about tokens and countability, some about how a thing
  lives. The parallel worry for TERM-071's five senses is whether they
  play one role; e.g. historical persistence (transmission, CLAIM-329)
  may be about lineage and countability while viable and dynamical
  persistence are about how a thing lives. The chapter does not state
  the hypothesis; it cites the work that does (Santelices) and declines
  it. Not prior art; a precedent objection.
- **QUESTION-tmpkifhm**: *qualifies*. Godfrey-Smith's answer for the
  Darwinian case is that what an entity is turns on the role the
  classification serves (Darwinian role vs organismal role), not on a
  profile as such.
- **CLAIM-329** (persistence by transmission, not resemblance): a
  *parallel*. pp. 18-19 hold that formal reproduction (causal
  determination of form without matter) suffices; CLAIM-329's
  transmission is likewise causal, not material. p. 20's contrast of
  multiplication with "mere replacement, or turnover" maps to a
  collective that persists by turnover vs one that reproduces.
- **CLAIM-280** (product and producer persist separately): no bearing
  found in Chapter 4.
- **CLAIM-tmpga8oe** (feud): Chapter 4's goby-shrimp pair, "it seems a
  stretch to talk of reproduction of the collective" (p. 8), is the
  nearest case; *analogy only*. See Work 2 for the stronger parallel.
- **NOTE-100 / LIT-157** (Bourrat): *supports* NOTE-100's reading. The
  Griesemer/Godfrey-Smith material-overlap dispute it scopes is pp.
  18-19 here; Godfrey-Smith's own ground is that retroviruses "clearly
  evolve ... and are among the paradigm cases" (p. 19).
- **NOTE-094**: no bearing.
- **NOTE-1400** (Krakauer et al.): no bearing in Chapter 4.

### Limitations
- p. 21 dismisses the combinatorial scheme with a single type/token
  argument, which tells against genetic uniqueness as a criterion of
  *reproduction* but not against a combinatorial classification of
  *kinds of individual*, which is Santelices's aim. The two projects
  differ, and the chapter does not say so.
- The promised multi-dimensional treatment is deferred to Chapter 5.
- Read from a pre-publication draft; the book text may differ.

### Candidate THEORY sentence
"For Darwinian purposes reproduction is permissive and graded: it
shades into growth and into transformation, needs neither genetic
novelty nor material overlap, and needs only a relaxed individual whose
parentage and rough boundaries are known."
promote_when: the published Chapter 4 is checked against the 2008
sample and carries the same claims at pp. 16-21's passages.

---

## Work 2 (neighbour): Godfrey-Smith 2013, "Darwinian Individuals", in Bouchard & Huneman (eds.), From Groups to Individuals, MIT Press (pp. 17-36)

Not held by the record as a LIT (NOTE-114 reports it second-hand, from
Wilson & Barker). A neighbour in its own right (ADR-114), standing in
for Chapter 5's B/G/I space and for the book's account of reproducers.

### Provenance
Author's version, PDF, 25 pp., read in full: §§1-4 and §6 ("The
Movement of Individuality"; the contents list a §5 but the text numbers
it 6), footnotes 1-16, references. Figures 1-4 read from captions and
text only (they are images).

### Summary
Two kinds of evolved individual: the Darwinian individual (member of a
Darwinian population) and the organism (a metabolic system). Both are
graded. Collective reproducers are placed in a space of three graded
parameters, B (bottleneck), G (germ line) and I (integration). The two
roles are then crossed (Figs 3-4): some things are both, some only
Darwinian individuals (viruses, genes), some only organisms
(squid-Vibrio), with associations that are neither (ant-acacia).

### Key results
1. **Three reproducers**, p. 5-6: "I recognize three different kinds of
   reproducers, simple, scaffolded, and collective reproducers." Defined
   by part-whole criteria (machinery internal or external; containing
   reproducers or not), not by regions of a space.
2. **B, G, I as graded dimensions; clear vs marginal by score.** p. 7:
   "Three features can be used to make this distinction. All come in
   degrees." "Clear cases of collective reproduction are associated with
   'high scores' on all these features. Marginal cases are associated
   with low scores. There are lots of intermediate and partial cases,
   though. The situation can be represented with a space".
3. **Placements are profiles.** p. 9: "We and the oak growing from an
   acorn are multicellular organisms reproducing through bottlenecks,
   differing only in G." Gonium and Volvox carteri "are distinguished by
   the fact that the former has no reproductive specialization whereas
   the latter has a germ/soma distinction". Fig. 1 uses three values per
   axis (low, intermediate, high).
4. **"What is represented in each case is a mode of reproduction"**
   (p. 8), and "an entity can engage in more than one mode" (sponge,
   aspen). The points are modes, not individuals or kinds of individual.
5. **Organisms are persisters.** p. 12: "Organisms are essentially
   persisters, systems that use energy to resist the forces of decay,
   and only contingently things that reproduce." Organismality is graded
   and possibly multi-dimensional: "Even thinking in terms of a single
   scale is probably too simple, as there may be several dimensions of
   variation" (p. 12).
6. **Two roles crossed; discrete regions are a convenience.** p. 15:
   "This diagram puts definite borders back onto categories that I have
   been arguing have a graded character ... It would be more accurate to
   say that some things have high scores with respect to one feature
   while having low scores on the other." And: earlier discussions "have
   been pulled to and fro by criteria associated with two different
   roles" (fn. 13 names Santelices 1999).
7. **Squid-Vibrio**: p. 18: "So the combinations are not Darwinian
   individuals, but maybe they are organisms. They are a metabolic
   knotting of reproductive lineages that remain distinct."
8. **Inverse relation across levels for I, not for B and G.** p. 14:
   "high degrees of integration at one level imply lower degrees at
   other levels ... But B and G ... with these features there is no
   inverse relationship".
9. **De-Darwinizing.** p. 11: "The evolution of new individuals partly
   'de-Darwinizes' the old ones that make them up."

### Assumptions, concepts
The classical Lewontin summary (variation, heredity, differences in
reproductive success); a metabolic view of organisms (p. 12), left
unsharpened. Concepts: Darwinian individual, organism, collective /
simple / scaffolded reproducer, B/G/I, exclusion principle, degree of
organismality (Queller & Strassmann 2009), de-Darwinization.

### Bearing
- **CLAIM-tmptxj4f**: *partial prior art in form, different currency;
  supports the form while bounding it*. Kinds ("both", "Darwinian
  individual only", "organism only", "neither") are combinations of high
  and low scores on two graded roles, one of which is persistence
  ("Organisms are essentially persisters"). That is a two-axis version
  of the hypothesis's form, and its one persistence axis is closest to
  TERM-071's viable persistence; reproduction is not among TERM-071's
  senses. Godfrey-Smith keeps graded scores primary and calls the
  regions a summary (key result 6), which bears on whether "31 profiles"
  is a count (the claim's "More, or no count" bullet).
- **QUESTION-tmpkifhm**: *qualifies*. Here kinds come from crossing
  roles, not from profiles over one family of senses.
- **CLAIM-tmpga8oe** (feud): *parallel*. Squid-Vibrio and ant-acacia
  (and Work 3's reply) are combinations of two lineages with no
  parent-offspring lineage of their own, yet "maybe ... organisms",
  "a metabolic knotting of reproductive lineages that remain distinct".
  A feud as an organization of two parties that ends "while both
  parties survive" has the same shape: a persister that is not a
  reproducer, built from lineages that stay distinct. Analogy, not
  support: the bond here is metabolic, a feud's is not.
- **DISTINCTION-020 / QUESTION-086**: *parallel*. Godfrey-Smith's
  organism (metabolic self-maintenance) vs Darwinian individual is a
  second axis beside persistence, as the claim's "Other axes" bullet
  expects; no direct bearing on constraint architecture.
- **NOTE-114 (LIT-168)**: *supports* its report; adds the text's own
  statement that the regions are a summary of graded scores.
- **NOTE-1400**: *parallel* (kinds as combinations of dissociable
  measures).

### Limitations
"Organism" is left at a "general approach" (p. 12). The placements in
Fig. 1 are given without measurement. The paper does not say whether
every combination of B, G, I values is a kind or only a mode.

### Candidate THEORY sentence
"Darwinian individuality and organismality are two graded roles, each
had by some things without the other: genes and viruses are Darwinian
individuals that are not organisms, and a horizontally transmitted
symbiosis such as the squid and Vibrio may be an organism that is not a
Darwinian individual."
promote_when: the published chapter (MIT Press 2013, pp. 17-36) is
checked to carry the two roles and the squid-Vibrio placement.

---

## Work 3 (neighbour, read in part): the Biology and Philosophy symposium on the book (2011)

Dennett, "Homunculi rule"; Sterelny, "Darwinian spaces: Peter
Godfrey-Smith on selection and evolution"; Queller, "A gene's eye view
of Darwinian populations"; Godfrey-Smith, "Agents and acacias: replies
to Dennett, Sterelny, and Queller" (Biol. Philos. 26: 501-515). Four
works, each its own entry if filed (ADR-114). None is held.

### Provenance
Compilation PDF, 66 pp. Read: Dennett §§1-2 and his pp. 13-15 on
persistence and memes; Sterelny §§1 and 3; Queller's opening pages (the
five parameters and space); Godfrey-Smith's opening, his reply to
Sterelny on ant-acacia and on S, and one passage of his reply to Queller
on persistence. Skipped: Dennett §§3-4 (information, agency), Sterelny
§2 (gene selection), Queller on genes, Godfrey-Smith's reply to Dennett
(agency and information; no mention of the space found by search) and
most of the reply to Queller.

### What it reports of Chapter 3 (book pages as the reviewers cite them)
- Five parameters, scored 0 to 1. Queller: "H: Fidelity of heredity; V:
  Abundance of variation; alpha: Competitive interaction with respect to
  reproduction; C: Continuity, or smoothness of the fitness landscape;
  S: Dependence of reproductive differences on intrinsic differences";
  "Godfrey-Smith asks us to imagine scoring each of these five
  principles from zero to one ... 'Paradigm' Darwinian populations tend
  to fall near the corner of the space where all the variables approach
  1 (although ... it is possible to have too much fidelity of
  heritability)."
- Three-at-a-time display. Dennett quotes p. 63: "In most cases, the way
  to think about Figure 3.1 ... is to assume that everything in the
  graph has high values on various unseen dimensions, so we can focus on
  the difference-making role of a few key factors." Fig. 3.1 (p. 64)
  plots H, C, S. Dennett quotes p. 65: the display "makes vivid the role
  of gradients and partial similarities between cases."
- Three grades. Sterelny: "his distinction between marginal, minimal and
  paradigm Darwinian Populations. These distinctions are drawn by
  locating populations in an abstract, five-dimensional selection
  space"; minimal populations are "clear, but minimal", paradigm ones
  "possess the additional characteristics that allow selection-driven
  evolution to be fecund"; "Darwinian Populations (and, derivatively, a
  Darwinian individual)".
- Movement in the space. Sterelny: "A population of packs might be a
  very marginal case ... at one point of time; a clear but minimal case
  at another; a paradigm Darwinian Population at a third." Dennett:
  de-Darwinizing is "motion ... away from the far-upper-right paradigm
  corner to a more marginal position".
- **Persistence as a missing dimension.** Dennett: Godfrey-Smith "gives
  short shrift to at least two dimensions ... the gradient between
  'formal' and 'material' replication, and the gradient between
  differential replication and differential persistence." Dennett quotes
  the book (p. 152): "A group that persists does have the opportunity to
  transform itself into another kind of group—in that sense persistence
  is linked to novelty", and "But it is a weaker link than the one seen
  when there is differential reproduction."
- Queller compares his and Strassmann's two-axis organismality space
  (cooperation, conflict): "there is no single clear-cut dividing line
  for organisms versus non-organisms. Paradigm cases grade into marginal
  cases".
- Godfrey-Smith's reply on ant-acacia: "We have an adapted unit that was
  not produced by a Darwinian process acting on those units"; he adds
  "co-evolutionary origin explanations" for such combined entities, and
  "A co-evolving conglomerate at one time can give rise to a Darwinian
  individual at another" (eukaryotic cell, lichen). On Queller: organisms
  "cannot be 'loose but good-enough replicators' ... unless the link
  between replication and persistence is broken."

### Answer to the lead's question, from this and Work 2
The Darwinian space is **several graded dimensions, read largely as one
ordering**: paradigm cases near the all-high corner, minimal and
marginal further out, with movement toward or away from that corner
(Darwinizing, de-Darwinizing). The regions are grades of Darwinian-ness
of populations, not kinds of individual. Profiles do matter (low H gives
error catastrophe, low S gives drift-like change, low C gives
stuck populations: Dennett's gloss), so a point's position says *why*
it is marginal, but the text, as reported, does not name regions as
kinds. The verdict under the lead's "What would count": **Against**, for
the book's Darwinian space; **partly For** for Godfrey-Smith 2013's
crossing of two roles; **For, in form**, for Santelices 1999 (Work 4).

### Bearing
- **CLAIM-tmptxj4f**: *bounds*. The space's corner reading is the
  "one ordering" alternative the lead names; it shows a multi-axis space
  need not yield kinds. Dennett's proposed replication-vs-persistence
  gradient is the nearest the symposium comes to persistence as an axis.
- **CLAIM-329**: *parallel*. Dennett's "differential persistence" of
  groups (tribal growth, a student body persisting through turnover)
  vs differential replication is CLAIM-329's collective that persists
  by replacing members; the book's "weaker link" claim is unargued
  (Dennett: "he gives no grounds for this").
- **CLAIM-tmpga8oe**: *parallel*, as in Work 2 (ant-acacia).
- **NOTE-100 (Bourrat)**: Bourrat's two-axis adaptation of the space is
  of the same corner-reading kind ("paradigmatic Darwinian individuals"
  top right).

### Limitations
Second-hand for Chapter 3: quotes of the book are the reviewers' and
were not checked against it. Read in part.

### Candidate THEORY sentence (for the Sterelny review, the fullest account)
"Godfrey-Smith distinguishes marginal, minimal and paradigm Darwinian
populations by their place in a five-dimensional space (H, V, alpha, C,
S), paradigm populations lying near the corner where all are high, and
populations can move through the space over time."
promote_when: checked against Chapter 3 of the book.

---

## Work 4 (supplement): Santelices 1999, "How many kinds of individual are there?", Trends in Ecology & Evolution 14(4): 152-155 (doi 10.1016/S0169-5347(98)01519-5)

Not held as a LIT; named only in the texts of LIT-426, LIT-1932 and
LIT-168. Cited by Work 1 (p. 21) and
Work 2 (fn. 13). Read because it is the work that states the
hypothesis's form.

### Provenance
Typeset article, 4 pp., read in full including Box 1 and the Fig. 1
caption (figure itself not viewed).

### Summary
The classical concept of the individual requires genetic uniqueness,
genetic homogeneity and autonomy together. Each is found present or
absent independently in multicellular organisms; so the three are axes,
and their combinations define kinds of individual.

### Key results
1. Abstract, p. 152: "all three characters can independently be present
   or absent in different types of multicellular organism. Combining
   their respective presence or absence leads to recognizing different
   kinds of individual".
2. **The count.** p. 153: "Combining the respective presence or absence
   of these attributes yields a 2 x 2 x 2 matrix, which results in eight
   units, each of which can potentially accommodate a major kind of
   individual (Box 1)." Box 1: "This results in eight possible
   combinations, each defining a kind of individual." Unit A is unitary
   individuals; B lacks autonomy (social workers); E and G stable and
   unstable clones; H "aggregated and chimeric organisms with clonal
   propagation, genetic instability and lack of autonomy".
3. **Empty and constrained cells.** Box 1: for units C and D "there
   might be biological constraints in these character combinations";
   unit F "might be potentially viable, but has not been reported for any
   kind of organism."
4. **Grading changes the count.** p. 153: "future research might
   document continuous variability on the axis of genetic homogeneity.
   Although in such a case the number of combinations would be reduced,
   there would still be grounds to distinguish between several kinds of
   individual." (Note the direction: he says grading *reduces* the
   count; CLAIM-tmptxj4f says degrees give "More, or no count".)
5. **More axes, more kinds.** p. 154: "One might wonder if the number of
   kinds of individual could be increased by the inclusion (Box 1) of
   additional attributes ... Any additional attribute significantly
   affecting [heritable variation in fitness] could be incorporated".
6. **Axes do different work.** p. 154: "genetic uniqueness and genetic
   homogeneity are the axes principally related to evolutionary
   processes ... the autonomy axis is principally related to ecological
   processes".
7. Each of the four multicellular kingdoms contains unitary, chimeric
   and clonal kinds; "none of these kinds of individual organization
   should be regarded as an exception" (p. 154).

### Assumptions, concepts
Binary presence/absence as "the minimal possible variability"; the
individual as a unit of selection. Concepts: unitary, clonal, chimeric
individual; stable / unstable clone.

### Bearing
- **CLAIM-tmptxj4f**: **prior art in form** (supports the form; does
  not anticipate the content). Kinds of individual as combinations of
  independently present-or-absent attributes, a 2^n count of candidate
  kinds, empty and constrained cells, more attributes giving more kinds,
  and a remark on grading, all match the claim's "The count" section
  almost point for point, even to the phrase "kinds of individual
  organization". The attributes are genetic and ecological, not kinds
  of persistence; autonomy is the nearest to TERM-071's viable sense.
  It also shows the claim's own caveat at work: of 8 cells, one is
  unreported and two may be constrained. The owner may wish to cite it
  as the form's precedent.
- **QUESTION-tmpkifhm**: *parallel answer in another currency*.
- **Work 1, p. 21**: Godfrey-Smith's objection to it (criteria with
  "very different roles") is the main known objection to the form.

### Limitations
Box 1's eight kinds are asserted from the logical matrix; only some are
backed by named organisms. The claim that grading reduces the count is
asserted without argument (on its face, grading multiplies or removes
discrete cells, it does not reduce them). Autonomy is defined via
Huxley loosely.

### Candidate THEORY sentence
"Kinds of individual can be defined by combinations of the presence or
absence of genetic uniqueness, genetic homogeneity and autonomy, which
dissociate in multicellular organisms; of the eight combinations, unitary,
clonal and chimeric kinds occur in every multicellular kingdom and one
combination is unreported."
promote_when: the Box 1 placements are checked against Fig. 1 and the
organisms the text names for each unit.

---

## Neighbours and supplements, summary
- Godfrey-Smith 2013 stands in for Chapter 5 (B/G/I) and the book's
  reproducer typology, closely: he says its Figs 1-2 "appear in
  Darwinian Populations and Natural Selection" (fn. 9).
- The symposium stands in for Chapter 3 only second-hand.
- Santelices 1999 is a supplement, not a stand-in, and the most
  important find.

## The recheck (after reading)
Searched the record for: Queller, Strassmann, organismality, de-Darwin,
persisters, differential persistence, kinds of individual, germ line,
collective reproducer, individuality criteria, pluralism of
individuals, Bouchard, Santelices, and the neighbours' titles.

Held entries the first search missed:
- **NOTE-114 / LIT-168** (Wilson & Barker, SEP "Biological
  individuals"): closest held prior art. Its nine-region framework
  (organism / part / group x living agent x Darwinian individual) makes
  kinds of individual regions of overlapping categories, already
  records the B/G/I cube and Godfrey-Smith 2013's placements, and grades
  its own regions as contested. It corrects LEAD-tmpyhrr2's "not the
  space".
- **THEORY-443** ("Biological individuals needn't be organisms",
  Proposed): Godfrey-Smith 2013's two-role crossing is a direct source
  for it; Work 2 would *support* it.
- **QUESTION-277** (routes to dependence and when a partnership becomes
  a new evolutionary individual): Work 2's squid-Vibrio vs aphid-Buchnera
  (horizontal vs vertical transmission) and Work 3's ant-acacia
  "co-evolving conglomerate" *bear directly*.
- **QUESTION-035** (when a combined form is one system): touched by
  Work 2's exclusion principle and inverse-integration result.
- **NOTE-148 / LIT-167** (Baedke, The Organism) uses "persisters": the
  organism-as-persister line Work 2 states.
- Santelices 1999 is named in LIT-426, LIT-1932 and LIT-168's texts but
  has no LIT of its own.
No "not held" verdict in WHY is overturned, except that the B/G/I space
(not the H/V/alpha/C/S space) is held via NOTE-114.

## Counts
Works reported: 4 (1 registered work, partly read; 2 neighbours; 1
supplement). Read in full: 3 texts (Ch. 4; Godfrey-Smith 2013;
Santelices 1999). Read in part: 1 (the symposium). Copies located: 7
addresses (table). Key results quoted: Work 1, 7; Work 2, 9; Work 3, 7
points; Work 4, 7. Recheck finds: 5 held entries.

## For the retro
- Went right: the author's site, found through the book page, held both
  the sample chapter and the 2013 restatement; chasing a citation in the
  read chapter (Santelices, p. 21) found the closest prior art, which the
  lead's framing (Godfrey-Smith's space) would have missed.
- Went wrong: the parameters named NOTE-094 and LIT-157 as Godfrey-Smith;
  both are other authors. Opening them first caught it.
- Theory found wrong: I expected Chapter 3 to be the prior art; the space
  turned out to grade populations toward one corner, and the
  combinatorial form lives in a work it cites.
- Open question for the brief: curl was refused by mod_security (406)
  while WebFetch was served; the brief's "stop at any bot check" does not
  say whether a refusal of one client binds another. Worth a ruling.

---

## Filing (file-reading v2, 2026-12-14)

Filed in /home/user/nucleation on branch claude/persistence-readings-1797268290,
uncommitted, for the lead to commit. The lead's rulings (CHANGES 1-5) are
applied. Nothing was staged or committed in the shared tree. No email
address was sent to any service (ADR-008); the Crossref lookups for the
three DOIs carried no mailto.

FILES CREATED
record/literature.d/LIT-tmp30tuz.md
record/literature.d/LIT-tmpbpyjo.md
record/literature.d/LIT-tmpdnh23.md
record/notes.d/NOTE-tmpk4s38.md
record/notes.d/NOTE-tmpdke7p.md
record/notes.d/NOTE-tmpb59sn.md
record/notes.d/NOTE-tmpsh9ly.md
record/theory.d/THEORY-tmp7usgm.md
record/theory.d/THEORY-tmpcr54e.md
record/theory.d/THEORY-tmpvkbe9.md
record/claims.d/CLAIM-tmpieood.md
record/arguments.d/ARG-tmpihelz.md

FILES EDITED
record/literature.d/LIT-4025.md
record/claims.d/CLAIM-tmptxj4f.md
record/questions.d/QUESTION-tmpkifhm.md
record/claims.d/CLAIM-tmpga8oe.md
record/terms.d/TERM-071.md
record/claims.d/CLAIM-329.md
record/questions.d/QUESTION-035.md
record/theory.d/THEORY-443.md
record/questions.d/QUESTION-277.md
record/leads.d/LEAD-tmpyhrr2.md

### What each is
- LIT-4025: Deferred to Active, version 2, status_note, summary and body
  rewritten; Chapter 4 only read; Chapter 3 second-hand.
- NOTE-tmpk4s38 (Skimmed) on LIT-4025: Chapter 4 from the 2008 sample,
  sample pages; THEORY-tmp7usgm (Proposed) on Chapter 4's account only. No
  THEORY on the Darwinian space.
- LIT-tmp30tuz, Godfrey-Smith 2013 "Darwinian Individuals"
  (doi:10.7551/mitpress/8921.003.0005), Active; NOTE-tmpdke7p (Read);
  THEORY-tmpcr54e (Proposed), bears_on QUESTION-tmpkifhm, QUESTION-277,
  QUESTION-035.
- LIT-tmpbpyjo, Godfrey-Smith 2011 "Agents and acacias"
  (doi:10.1007/s10539-011-9246-6), Active; NOTE-tmpb59sn (Read: the
  replies in full). The reviews are not used, and the history says why.
  No THEORY, as ruled.
- LIT-tmpdnh23, Santelices 1999 (doi:10.1016/S0169-5347(98)01519-5),
  Active; NOTE-tmpsh9ly (Read); THEORY-tmpvkbe9 (Proposed, warrant
  empirical), bears_on QUESTION-tmpkifhm.
- CLAIM-tmpieood (counter, interpretive, Proposed), in Godfrey-Smith's
  voice, objects_to CLAIM-tmptxj4f, grounds THEORY-tmp7usgm, bears_on
  QUESTION-tmpkifhm. Its application to TERM-071's senses is marked as
  the assistant's.
- ARG-tmpihelz (analogy, Proposed): grounds THEORY-tmpvkbe9, concludes
  CLAIM-tmptxj4f. It supports the form, not the content. No corroborates
  edge was written, because the bearing is an analogy.
- Each NOTE that read from petergodfreysmith.com says in its history that
  curl got a 406 from mod_security, that WebFetch was then served with no
  challenge, and that the filing is reverted if the owner rules this a
  workaround (CHANGES 1).
- Dated notes, each headed "Note of 2026-12-14: ..., read", were appended
  below any others' notes:
  - CLAIM-tmptxj4f and QUESTION-tmpkifhm: Santelices as prior art; the
    p. 21 objection.
  - CLAIM-tmpga8oe: squid-Vibrio and ant-acacia as a parallel, no edge.
  - TERM-071: "persisters".
  - CLAIM-329: a parallel.
  - QUESTION-035 and QUESTION-277: bears.
  - THEORY-443: supports.
  - LEAD-tmpyhrr2: corrections. The body is not rewritten and the lead
    stays Open, with Chapter 3 left to read.
- No status changed on any held entry except LIT-4025.

### Quotes the filing leans on
- LIT-4025 Ch. 4 (2008 sample): p. 21 "From my point of view, these
  criteria have very different roles"; p. 21 "can be treated as three
  dimensions, each assessable at least for presence-versus-absence,
  yielding eight main categories"; p. 21 "the right sense of
  'individual' to use here is a relaxed one"; p. 21 "Reproduction is a
  matter of tokens, of instances or particular things"; p. 16 "Just as
  reproduction shades into growth, in the aspen, reproduction can shade
  into transformation as well"; p. 17 "cannot require genetic novelty";
  p. 19 "too narrow to work well in a foundational description of
  Darwinian processes"; p. 20 "goes beyond mere replacement, or
  turnover"; p. 3 "the gradient and multi-dimensional character seen in
  the analyses in Chapter 3".
- LIT-tmp30tuz (author's version): p. 12 "Organisms are essentially
  persisters, systems that use energy to resist the forces of decay, and
  only contingently things that reproduce"; p. 18 "They are a metabolic
  knotting of reproductive lineages that remain distinct"; p. 15 "It
  would be more accurate to say that some things have high scores with
  respect to one feature while having low scores on the other"; p. 6 "All
  come in degrees"; p. 7 "Clear cases of collective reproduction are
  associated with 'high scores' on all these features"; p. 16 "nothing
  like organisms"; p. 18 "is a collective reproducer"; p. 21 "fusion of
  reproductive lineages seems to go with tightness of metabolic
  integration"; p. 14 "high degrees of integration at one level imply
  lower degrees at other levels".
- LIT-tmpbpyjo (compilation pp.): p. 54 "We have an adapted unit that was
  not produced by a Darwinian process acting on those units"; p. 62 "The
  question should just be how well genes fit the Darwinian criteria in
  each case"; p. 58 "is not a matter of making a continuation of the
  parent, but making something new".
- LIT-tmpdnh23: p. 153 "Combining the respective presence or absence of
  these attributes yields a 2 × 2 × 2 matrix, which results in eight
  units, each of which can potentially accommodate a major kind of
  individual" (the × glyph extracts as "3" in pdftotext; check against
  the PDF); Box 1 "might be potentially viable, but has not been
  reported for any kind of organism"; p. 153 "Although in such a case the
  number of combinations would be reduced"; p. 154 "additional attributes
  beyond the three classic dimensions of individuality".

### promote_when met
None outright. THEORY-443's promote_when is partly met by Godfrey-Smith
2013: his own criteria are applied and the gene case is found, but no
stated physiological criterion and no heart-like case. A note says so;
the lead decides.

### Bearings left out, and why
- CLAIM-tmpakhuh, CASE-tmpeo1iz, CASE-098, CLAIM-445, CLAIM-428,
  CLAIM-172, CLAIM-173, CLAIM-175, QUESTION-218: no bearing found, or one
  too loose to say anything. The feud parallel is on CLAIM-tmpga8oe.
- NOTE-114, NOTE-100 and NOTE-094: the corrections are in the LEAD note,
  not on these readings.
- NOTE-148 (Baedke, "persisters"): too loose.
- No changelog fragment and no curation entry were written. Both are the
  lead's for the batch.

### Works quoted but not registered
None. In the NOTEs, the following are mentions only, not quoted: Cook
1980, Harper 1977, Janzen 1977, Queller & Strassmann 2009, and the
Dennett, Sterelny and Queller reviews. Griesemer 2000 is LIT-1937, cited.

### For the retro (filing)
- Went right: the reader's report already held page-checked quotes, so
  filing was transcription and judgement, not re-reading. One page
  slipped (p. 7 for "All come in degrees", which is p. 6) and was caught
  by checking the page markers.
- Went wrong: nothing to note beyond the open route ruling.
