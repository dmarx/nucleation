# Reading report: Gould 1999, Gould 2000, Gould 2003 (persistence run)

Reader under read-work v1, 2026-12-14. Works: LIT-tmppngrd, LIT-tmp790dm,
LIT-tmpa67zk. Step 1 done: opened LEAD-tmpel4ju, LEAD-tmpenow6,
CLAIM-tmpfchq0, CLAIM-tmp68202, CLAIM-tmpga8oe (with its note of
2026-12-14), CLAIM-tmpi6kh5, and the context file's neighbours.

**Outcome in one line.** No lawful full-text copy of any of the three works
was found. What was read: the two articles' published abstracts (served by
the Semantic Scholar API), Gould's own NSF award abstract for the project,
and two works that quote or paraphrase the articles with page numbers
(Mascini 2006; Operti, Lampronti and Sgourev 2019). Everything below about
the articles' bodies is at second hand and marked so. Nothing is written
from memory.

## Copies located (all 2026-12-14)

| Work | Address | Kind | What stopped it |
|---|---|---|---|
| 1999, 2000 | https://doi.org/10.1177/000312249906400303, https://doi.org/10.1177/000312240006500504 (SAGE); doi 10.2307/2657491, 10.2307/2657542 (JSTOR) | publisher | paywalled ("Restricted access"); not tried further |
| 1999, 2000 | OpenAlex `works/doi:...` | index | `oa_status: closed`, `any_repository_has_fulltext: false` for both |
| 1999, 2000 | Semantic Scholar Graph API | scholarly third party | `openAccessPdf.status: CLOSED`; the abstracts were read from it |
| 1999, 2000 | ResearchGate pages 272581505, 388411542 | author-upload host | search snippets say "No full-text available"; not fetched (expected challenge) |
| 1999 (probably) | https://edisciplinas.usp.br/mod/resource/view.php?id=2265609 | course host (USP Moodle) | redirects to a login page (`/acessar/`). Surfaced by a search for the 1999 title; what the resource is was not seen. **Filer: if the owner treats a login wall as a stop on a lawful course copy, this makes the 1999 article Unfetched, not Unavailable; I could not confirm the resource is the article.** |
| 2003 book | https://archive.org/details/collisionofwills0000goul | Internet Archive lending scan (`access-restricted-item: true`, collections `internetarchivebooks`, `printdisabled`) | not fetched. Controlled lending fits none of ADR-074's kinds; **reported for the owner to rule on** |
| (Wilson 1988, LIT-tmpeed1n, for LEAD-tmpenow6) | https://archive.org/stream/FeudingConflictAndBanditryInNineteenthCenturyCorsica/..._djvu.txt | user upload of a whole in-copyright book | excluded kind (ADR-074); not opened |

Syllabi that assign the 1999 article (Rochester IR551, Graduate Institute
Geneva SP071, TCD PO3720) list it; none links a copy that was found.
Searches: title + pdf + course words; abstract phrases; "Collision of
Wills" + chapter/excerpt; OpenAlex list of the 73 works citing the 1999
article, open-access ones scanned for a substantive treatment.

**Status proposal (for the filer):** LIT-tmppngrd Unavailable, unless the
USP resource is ruled a located lawful copy (then Unfetched); LIT-tmp790dm
Unavailable; LIT-tmpa67zk Unavailable, pending the owner's ruling on the
archive.org lending copy (ADR-041, ADR-053, ADR-074).

## What was read

1. **The two abstracts**, verbatim from the Semantic Scholar Graph API
   (`/paper/DOI:...?fields=abstract`), which carries the publisher's
   abstract. Read in full.
2. **NSF award SES-9617880**, "Individual and Collective Conflict in an
   Honor Society: Corsica", PI Roger Gould, University of Chicago,
   1997-04-01 to 1998-12-31, via the NSF awards API
   (`api.nsf.gov/services/v1/awards/9617880.json`). Gould's own project
   abstract. Read in full. (The API response carries the PI's email; it was
   not used or sent anywhere.)
3. **Supplement: Mascini, P. 2006, "Can the violent jihad do without
   sympathizers?"**, Studies in Conflict & Terrorism (doi
   10.1080/10576100600641832); copy read: Erasmus University repository,
   https://repub.eur.nl/pub/7225/SOC-2006-004.pdf (institutional
   repository, author's version, PDF). Read: introduction and the section
   on Gould (lines ~1-135 of the text), the conclusion's paragraph on Gould,
   and the notes 14-20. Skipped: the jihad case material.
4. **Supplement / neighbour: Operti, E., Lampronti, S. Y. and Sgourev, S. V.
   2019, "Hold Your Horses: Temporal Multiplexity and Conflict Moderation in
   the Palio di Siena (1743-2010)"**, Organization Science (doi
   10.1287/orsc.2019.1283); copy read: Warwick WRAP, author's accepted
   manuscript, https://wrap.warwick.ac.uk/112772/1/WRAP-hold-horses-temporal-multiplexity-moderation-Lampronti-2018.pdf.
   Read: abstract, theory section, setting (pp. 9-10), data, discussion.
   Skimmed: models and robustness tables.

Fetched and dropped as irrelevant (no substantive Gould content):
Bruggeman et al. arXiv 2112.05088 and Bruggeman arXiv 1312.6809 (do not
cite Gould); Nakao and Chai 2011, EPSJ 6(1) (cites Gould 1999 in a footnote
only); Carroll, "The Peace in the Feud" (library.fes.de) and a JSTOR review
of Wilson (storia.dh.unica.it) (no Gould); Broadstreet blog "Revenge"
(Fouka) (one-sentence paraphrase, not quoted). An Elgar chapter
("Validation strategies in historical sociology", 2022) returned a 403
"Request blocked"; stopped there.

---

## LIT-tmppngrd: Gould 1999, "Collective Violence and Group Solidarity: Evidence from a Feuding Society"

ASR 64(3): 356-380, June 1999. Read: abstract only, plus Mascini's quotes.

**Summary (from the abstract).** Sociological accounts of group conflict
assume that what breeds intergroup hostility also breeds internal
solidarity, and so treat intergroup struggle as sufficient for group
participation in violence. Corsican court records (1850-1890 per the NSF
abstract) show violent incidents were typically not collective. Collective
violence was conditional on earlier collective contention, and the
patterns fit the view that collective violence happens when group action
has failed to make an adversary back down, which puts the group's
solidarity in question.

**Key passages (abstract, verbatim):**
- The target premise: "Sociological explanations of group conflict usually
  presuppose that the various factors that breed hostility between
  collectivities also generate internal solidarity."
- "Intergroup struggle is implicitly regarded as a sufficient condition for
  group participation in violent conflict."
- "Examination of nineteenth-century court documents from Corsica, a
  society known for its tradition of collectivist feuding, shows that
  violent incidents typically did not involve groups."
- "The group character of violence—in the form of collaborative use of
  lethal force and inclusion of disputants' kin—was conditional on
  collective contention having occurred before violence began."
- "collective violence occurs when group action fails to convince an
  adversary to back down. The failure to prevent escalation calls the
  group's solidarity into question, compelling members to demonstrate that
  they are able to overcome their collective-action problem."

**From the body, at second hand (Mascini 2006, quoting with pages):**
- p. 375: "Any confrontation between collections of people – whether the
  boundary dividing them is one of class, ethnicity, neighborhood, clan,
  race, gender, or religion – involves the possibility that group action
  will not occur because behavior is dominated by individualistic motives."
- p. 376, Mascini's paraphrase (not a quote): conflicts that began in group
  contention were less often resolved violently than one-on-one ones,
  because antagonists reckoned with escalation by a group that "could be
  mobilized to strike back".

**From the project, Gould's own words (NSF abstract):** "Transcripts of
roughly five hundred violent incidents will be subjected to textual and
statistical analysis to illuminate the process by which individual
conflicts become (or do not become) collective conflicts"; "escalation is
not automatic but depends on social processes that can be specified".

**Contribution.** Turns the hostility-to-solidarity link into a
collective-action problem: hostility is not enough for a group to act as
one; group violence is the costly answer to a failed show of group
strength.

**Assumptions** (as far as the abstract shows): court records sample
violent incidents representatively; "collective" is coded as collaboration
in lethal force or inclusion of kin; prior collective contention is
observable in the dossier.

**Concepts.** Collective contention (group action short of violence);
group character of violence; solidarity in question; collective-action
problem of the kin group.

## LIT-tmp790dm: Gould 2000, "Revenge as Sanction and Solidarity Display: An Analysis of Vendettas in Nineteenth-Century Corsica"

ASR 65(5): 682-704, October 2000. Read: abstract only, plus Mascini's quotes.

**Key passages (abstract, verbatim):**
- "vengeance can also be understood as a purposeful sanction against
  collective aggression, rather than as a culturally prescribed response to
  aggression in general."
- "Vengeance was rare and typically occurred when the original incident
  involved collaboration or violence against nondisputants."
- "Vengeance rarely extended beyond the nuclear family. When it did,
  correspondingly distant kin of the original victim acted as avengers."
- "selection of vengeance targets was based on specific acts of
  solidarity, not on abstract collective responsibility."
- "acts of revenge were calibrated to demonstrate that the aggrieved
  family's cohesiveness equalled that displayed by the offender's group."
- "vendettas are highly strategic yet altruistic acts—calling into
  question the conventional notion that rational action is selfish."

**From the body, at second hand (Mascini 2006):**
- p. 692 (italics in the original, per Mascini): "avengers did not randomly
  choose from the offender's kin group, but rather targeted kin who
  declined to distance themselves from the offender or his action. Far from
  treating the solidarity of the rival groups as given, then, vendettas of
  this sort were sanctions against solidarity."
- p. 701: "When retaliation is conditional on demonstrations of solidarity,
  a potential aggressor is disciplined ex ante by the knowledge that
  drawing on allies will provoke retaliation by the victim's allies, and an
  aggressor's allies know ex post that they are not potential targets for
  retaliation as long as they have refrained from helping the others."
- Mascini (no quote; cites p. 702) says Gould neither generalizes the
  Corsican findings automatically nor rules generalization out.

**Contribution.** Revenge is a targeted, calibrated sanction on
*collective* aggression, matched in scope to the offender side's display of
solidarity, not a diffuse collective-liability norm.

**Concepts.** Sanction against solidarity; solidarity display; calibration
(matching the scope of revenge to the scope of the offence); strategic
altruism.

## LIT-tmpa67zk: Gould 2003, *Collision of Wills*

Not read. No lawful copy located (see table). The only second-hand
content: Operti et al. cite it for "a strong association between symmetry
in a dyad and the likelihood of a dispute" (Gould 2003: 86) and for
mobilizing allies backfiring "when the demonstration of group solidarity
is not deemed credible or when it encourages the other side to retaliate by
mobilizing its own allies". Whether the book has feud chapters on Corsica,
as the lead says, I could not check.

---

## Verdict on the source's characterization (A17, via CLAIM-tmp68202)

- **Right:** authors, venues, years; that the 1999 paper uses Corsican
  court records and "challenges the assumption that intergroup hostility
  automatically produces internal solidarity" (the abstract's target
  premise, nearly word for word); that collective violence followed where
  earlier collective action failed and cohesion was put in question; that
  the 2000 paper treats vengeance as demonstrating cohesiveness.
- **Over-reached:** A17's "retaliation can be organized around the
  maintenance of the group itself, rather than around restitution for the
  injury". The 2000 abstract makes revenge both a *sanction* (deterrent
  against collective aggression, "purposeful") and a *display*; it does not
  set display against redress. The display is calibrated to the
  *offender's* display, a relational matching, not group self-maintenance
  in general.
- **Missed:** the 1999 headline finding that most violence was *not*
  collective; and the 2000 findings that revenge was *rare*, mostly nuclear
  family, and spared kin who distanced themselves. Both cut against using
  Corsica as a specimen of entrenched, self-perpetuating collective feud.
- **Shift of object:** the 1999 paper is about the group character of a
  violent incident (who takes part), and only partly about retaliation;
  CLAIM-tmp68202 speaks of "collective retaliation". The 2000 paper is the
  one about retaliation.

## Bearing on each code

- **CLAIM-tmp68202 (objection) — supports, with a correction.** The
  abstract's premise and finding are the objection's core: "the various
  factors that breed hostility between collectivities also generate
  internal solidarity" is named as an unexamined presupposition, and "group
  character of violence ... was conditional on collective contention having
  occurred before". Correction: Gould's arrow runs from *failed collective
  action* (solidarity shown and found insufficient) to collective violence,
  not from low cohesion as such; and revenge is a sanction as well as a
  display. The claim's "rather than to repair the injury" is A17's, not
  Gould's, as far as the abstract shows. Kind: supports (evidential, at
  abstract level).
- **CLAIM-tmpfchq0 (two-level integration) — objects to its first path,
  and bounds the loop.** Gould's target premise is this claim's first path
  stated generally. On his evidence the rival's hostility did not of itself
  make kin act as a group; group action was a response to a failed earlier
  show. The second path (cohesion reproducing hostility) gets a qualified
  hearing: revenge was "calibrated" to the offender group's display, so a
  group's displayed cohesion does elicit matching hostile action. But p.
  701 (via Mascini) says conditional retaliation *disciplines* aggressors ex
  ante against drawing on allies: the coupling between the levels is
  dampening, not reinforcing, in equilibrium. Kind: objects (first path),
  bounds (second path). Neither abstract gives the cross-lagged data the
  claim's own section asks for; the defeat condition is not met, only
  pressed.
- **CLAIM-tmpi6kh5 (opposition for its own sake) — bounds, for Corsica.**
  "Vengeance was rare" and "a purposeful sanction against collective
  aggression" describe opposition pursued for an object (deterrence,
  parity), i.e. TERM-tmpee1tv's retaliatory conflict, not
  TERM-tmprxg15's self-perpetuating feud. Kind: bounds (Corsica, as Gould
  reads it, is not a case of the claim). It does not test long feuds
  directly.
- **CLAIM-tmpga8oe (feud as organization), and the note's questions —
  little, and a parallel only.** What passes between generations, whether
  vendettas lapse and revive, and whether a revival is the same feud: the
  abstracts say nothing; unanswered at this depth. One relational point:
  revenge calibrated so the victim family's cohesiveness "equalled that
  displayed by the offender's group" makes each act depend on the other
  side's last act, a variable of the pair, which favours sense 2
  (dynamical) being the relation's. Targets chosen "based on specific acts
  of solidarity, not on abstract collective responsibility" cuts against
  inherited *accounts between families* as the medium, so far as one
  generation goes. Kind: parallel/analogy (sense 2), weak bound (sense 3).
- **LEAD-tmpel4ju — not discharged.** Its "What would count": "collective
  violence is more likely where earlier collective action failed" is what
  the 1999 abstract reports, so the objection's side is supported at
  abstract level; the tables would decide whether cohesion "rises after
  conflict regardless". The lead needs the articles.
- **LEAD-tmpenow6** — Wilson 1988 (LIT-tmpeed1n): only an excluded
  archive.org upload located.

## Recheck (step 4)

Searched the record for Gould, Corsica, Palio/Siena/contrada, Mascini,
vengeance/revenge/retaliation/vendetta/honour culture, collective-action
problem. Found, beyond `{WHY}`:

- **CLAIM-tmpng92l** (Proposed): a conflict supplies inside each party the
  norms its continuation is judged by; cites A4's Corsican vendetta, where
  "Continuing the conflict becomes a socially enforced condition of
  belonging to one's group". **Gould 2000 qualifies it, for Corsica**:
  avengers "targeted kin who declined to distance themselves", so
  distancing from one's kinsman's act was a recognised and protective
  option (p. 692 via Mascini); and the aggressor's allies were safe "as
  long as they have refrained from helping" (p. 701). The sanction
  structure rewarded non-participation, which is the opposite of
  continuation as a condition of belonging. Kind: qualifies/objects to the
  Corsican example, not the claim's mechanism. The closest held entry the
  `{WHY}` missed.
- **DISTINCTION-tmpymxt7, TERM-tmpee1tv, TERM-tmprxg15, TERM-tmpu48aw**:
  Gould's Corsican revenge sits on the retaliatory-conflict side (revenge
  answers a specific collective aggression, and is rare). Kind: an instance
  for TERM-tmpee1tv; bears on CASE-tmpeo1iz's use of Corsica.
- **CASE-tmpeo1iz** (Active, stipulated): lists Corsica among its feuds
  from A4's report of Wilson. Gould's abstracts are a caution: at the
  level of court records, collective vendetta was the exception.
- **DISTINCTION-tmp4dum8** (hostility individual, collective, relational):
  Gould's finding that most violence was individual is evidence that, in
  Corsica, much of what passed for feud hostility was individual affect.
  Kind: parallel.
- **THEORY-1113** (rivalry raises cohesion via perceived reciprocity, in
  fandom): the within-group side CLAIM-tmpfchq0 rests on; Gould's
  population differs (kin groups facing lethal cost, a collective-action
  problem fans do not face). Kind: bounds the transfer from fandom to feud.
- **THEORY-466** (Retaliator, conventional fighting): Gould's p. 701
  equilibrium (conditional retaliation disciplines escalation ex ante) is a
  social analogue. Kind: analogy.
- **CASE-098** (a rivalry outliving its carriers): the Palio supplement
  below is a documented instance.
- No held entry for Gould, Mascini or Operti et al. as literature.

## Supplements and neighbours

**Mascini 2006** (supplement, ADR-114): quotes Gould 1999 p. 375 and 2000
pp. 692, 701 (above). Its own claim, that fear of retaliation restrains
sympathizers of jihadist violence, is not tested ("Do the findings support
Gould's thesis ...? No, but this might be true anyway"). Use for the
quotes only; stands in for the bodies of the articles not at all beyond
them.

**Operti, Lampronti and Sgourev 2019** (neighbour on lasting rivalry, and
supplement for its paraphrases of Gould). Provenance above.
- Setting, p. 9: "alliances and rivalries in the Palio are formally
  declared, requiring a vote by the members of each contrada to be both
  initiated and terminated." "Rivalries are long-standing and intense,
  involving mostly adjacent contrade. They are fundamental to the identity
  of each contrada." A jockey: "they took me to Pantera and told me – this
  is our rival, this is the first thing you should know". Fn. 3: rivalries
  dated by archival evidence to 1671 (Torre-Oca) and 1686
  (Chiocciola-Tartuca), after Dundes and Falassi 1975.
- Data, p. 10: all formally declared alliances and rivalries 1743-2010,
  480 jockeys' careers.
- Finding (abstract): "relationally-loaded organizational ties of rivalry
  or friendship increase the likelihood of incidents, while mobility along
  the same lines reduces it."
- Discussion: "The overlaying of new rivalries in the early 20th century
  over pre-existing enduring alliances led to the emergence of structural
  inconsistencies ... Some alliances were dissolved, but others survived".
- Bearing: **CLAIM-tmpga8oe sense 3 and the note's question.** In the
  Palio the rivalry is a declared relation, voted into and out of
  existence by both its parties and taught to newcomers as such: what
  passes on is a standing relation between the organizations, not each
  side's grievance. That is the relational transmission the note asks for,
  though in a ritualised contest (TERM-tmpu48aw's rivalry, not a feud).
  Kind: parallel, strong for "relation as an institutional object";
  CASE-098 instance.
- Caution: the paper says conflict emerges "'deterministically from the web
  of relationships governing social life' (Gould 1999: 358)". Gould's
  abstract argues escalation is *not* automatic; p. 358 likely states the
  view he criticises. Do not cite this as Gould's thesis without the text.

**Neighbour not found** that restates Gould's Corsican tables in the open.
The 2003 book and Wilson 1988 remain the routes to them.

## Limitations

- Abstract-level only for both articles: no effect sizes, sample sizes
  (NSF: "roughly five hundred violent incidents" planned), coding rules, or
  the conditional tables. Every "kind of bearing" above is provisional.
- Gaps visible from the abstracts: court records select incidents that
  reached the courts (feud killings may be under- or over-represented);
  "solidarity in question" is inferred from failed prior contention, not
  measured; "altruistic" is asserted of acts whose payoff to the avenger is
  not shown in the abstract.
- The two second-hand sources quote selectively for their own purposes
  (terrorism, network multiplexity).

## Candidate THEORY sentence (for the filer; from the abstracts)

> Gould's analysis of nineteenth-century Corsican court records finds that
> violence in a feuding society was usually not collective, that it became
> collective only after earlier collective contention had failed to make an
> adversary back down, and that revenge was rare, mostly by the nuclear
> family, and aimed at kin who had shown solidarity with the offender.

`promote_when`: the 1999 and 2000 articles are read in full and their
tables bear out the three findings as stated, including what counts as
"collective" and as prior "collective contention".

## Filing

Filed 2026-12-14 in /home/user/nucleation, branch
claude/persistence-readings-1797268290, uncommitted for the lead, under
file-reading v2 and the lead's rulings.

FILES CREATED
record/literature.d/LIT-tmp226nw.md
record/literature.d/LIT-tmpe1wif.md
record/literature.d/LIT-tmp30y56.md
record/notes.d/NOTE-tmp4pmcy.md
record/notes.d/NOTE-tmpihaqd.md
record/theory.d/THEORY-tmppou9f.md
record/arguments.d/ARG-tmpm75ko.md
record/arguments.d/ARG-tmp61dli.md

FILES EDITED
record/literature.d/LIT-tmppngrd.md
record/literature.d/LIT-tmp790dm.md
record/literature.d/LIT-tmpa67zk.md
record/claims.d/CLAIM-tmp68202.md
record/claims.d/CLAIM-tmpfchq0.md
record/claims.d/CLAIM-tmpng92l.md
record/claims.d/CLAIM-tmpi6kh5.md
record/claims.d/CLAIM-tmpga8oe.md
record/cases.d/CASE-tmpeo1iz.md
record/cases.d/CASE-098.md
record/questions.d/QUESTION-tmpkifhm.md
record/distinctions.d/DISTINCTION-tmpymxt7.md
record/theory.d/THEORY-1113.md
record/leads.d/LEAD-tmpel4ju.md

Counts: 8 created (3 LIT, 2 NOTE, 1 THEORY, 2 ARG), 14 edited (3 LIT
status changes, 11 dated notes appended, each below the other filers'
notes already there in CLAIM-tmpi6kh5, CLAIM-tmpga8oe, CASE-098 and
QUESTION-tmpkifhm).

**What was filed.**
- The three Gould LITs: Deferred to Unavailable, each with a status note
  of where it was looked for, a history version 2 saying what was read
  instead, and the summary and body rewritten from the abstract. The USP
  Moodle link (on LIT-tmppngrd) and the Internet Archive lending scan (on
  LIT-tmpa67zk) are named in the status notes as awaiting the owner's
  ruling under ADR-074. No NOTE or THEORY for them. Their earlier
  summaries' pointers to CASE-098, CLAIM-1503 and CLAIM-445 (A17's
  framing, at registration) were dropped: nothing read bears on them.
- Mascini 2006: LIT-tmp226nw (Active), NOTE-tmp4pmcy (Skimmed: the Gould
  pages read in full, the jihad material skimmed). No THEORY: no note
  relies on its own account.
- Operti, Lampronti and Sgourev 2019: LIT-tmpe1wif (Active), NOTE-tmpihaqd
  (Read), THEORY-tmppou9f "Palio rivalries are declared relations between
  contrade" (Proposed, empirical, bears_on QUESTION-tmpkifhm).
- Dundes and Falassi 1975: LIT-tmp30y56 (Deferred), registered because
  NOTE-tmpihaqd and THEORY-tmppou9f quote the rivalry dates Operti et al.
  take from it (ADR-114, point 5). Source `url:` is its LCCN record
  (lccn.loc.gov/73091675); it has no DOI.
- ARG-tmpm75ko (form source, Proposed): the Gould abstracts and quoted
  passages support CLAIM-tmp68202's first three clauses and not "rather
  than to repair the injury".
- ARG-tmp61dli (form evidence, Rejected): Gould's calibrated revenge does
  not show CLAIM-tmpfchq0's second path (cohesion reproducing hostility).
- Dated notes: "Gould, abstracts and quoted passages" on CLAIM-tmp68202
  (supports, and corrects the attribution of "rather than to repair the
  injury"; the statement is not rewritten), CLAIM-tmpfchq0 (objects to the
  first path, bounds the second; the Palio as a parallel), CLAIM-tmpng92l
  (qualifies the Corsican example), CLAIM-tmpi6kh5 (bounds, for Corsica),
  CLAIM-tmpga8oe (with the Palio: senses 2 and 3, parallel and weak bound;
  the generational and lapse/revival questions unanswered), CASE-tmpeo1iz
  (qualifies its Corsican example), DISTINCTION-tmpymxt7 (Corsica as
  retaliatory conflict), THEORY-1113 (bounds the transfer to feud),
  LEAD-tmpel4ju (left Open; what remains). "Operti, Lampronti and
  Sgourev (2019), read" on CASE-098 (an actual instance) and
  QUESTION-tmpkifhm (a profile datum). Every Gould note says it rests on
  abstracts and quoted passages, not the articles.
- No status change on any claim, case, question, theory or lead.

**Quotes the filing leans on** (check against the sources):
- Gould 1999 abstract (Semantic Scholar Graph API, DOI
  10.1177/000312249906400303): "the various factors that breed hostility
  between collectivities also generate internal solidarity"; "violent
  incidents typically did not involve groups"; "The group character of
  violence ... was conditional on collective contention having occurred
  before violence began"; "collective violence occurs when group action
  fails to convince an adversary to back down. The failure to prevent
  escalation calls the group's solidarity into question".
- Gould 2000 abstract (same API, DOI 10.1177/000312240006500504): "a
  purposeful sanction against collective aggression"; "Vengeance was rare
  and typically occurred when the original incident involved
  collaboration or violence against nondisputants"; "rarely extended
  beyond the nuclear family"; "based on specific acts of solidarity, not
  on abstract collective responsibility"; "calibrated to demonstrate that
  the aggrieved family's cohesiveness equalled that displayed by the
  offender's group".
- Mascini, repub.eur.nl/pub/7225/SOC-2006-004.pdf: p. 5 (Gould 1999 p.
  375, "Any confrontation ... dominated by individualistic motives"); p. 6
  (Gould 2000 p. 692, "avengers did not randomly choose ... sanctions
  against solidarity"; p. 701, "When retaliation is conditional ...
  refrained from helping the others"); p. 19 ("Do the findings support
  Gould's thesis ...? No, but this might be true anyway.").
- Operti et al., WRAP manuscript: p. 10 ("formally declared, requiring a
  vote by the members of each contrada to be both initiated and
  terminated"; "this is our rival, this is the first thing you should
  know"; fn. 3, the 1671 and 1686 dates); p. 23 (odds 2.75 per rival,
  1.26 per ally; "the reinforcement of group solidarity ... thereby
  escalating, rather than mitigating, conflict"); p. 29 ("Some alliances
  were dissolved, but others survived"); p. 20 (1743-2010 series); p. 5
  (the "deterministically" quotation of Gould 1999 p. 358, flagged as
  possibly inverting him).

**promote_when met:** none.

**Bearings left out, and why:** TERM-tmpee1tv, TERM-tmprxg15 and
TERM-tmpu48aw (covered by the note on DISTINCTION-tmpymxt7, which binds
them); DISTINCTION-tmp4dum8 (Gould's finding that most violence was
individual says too little about which affect persists); THEORY-466 (an
analogy only, too loose); CLAIM-445 and CLAIM-1503 (named at
registration from A17; nothing read bears on them); CLAIM-tmpakhuh,
CLAIM-tmptxj4f and TERM-071 (shared entries; nothing read adds to what
the notes on CLAIM-tmpga8oe and QUESTION-tmpkifhm say).

**For the lead:** CASE-098's `reported_in` could take THEORY-tmppou9f; I
left the frontmatter of shared entries untouched. Works quoted that I
could not identify: none. Collins 2012, cited inside one Operti quote, is
a mention and is not registered.

## For the retro

- **Went right:** the Semantic Scholar API's `abstract` field gave the
  publisher's abstract verbatim when every page with it was
  publisher-hosted; OpenAlex `cites:` with `is_oa:true` was a fast way to
  find open works that quote a closed paper with page numbers (Mascini).
- **Went wrong:** no route to a closed 1999-2000 ASR article exists among
  the known routes; I spent most of the budget confirming that. A brief for
  a closed journal article could start with the citing-works route and
  ask the lead for a Deferred-with-abstract outcome up front.
- **Wrong theory:** I expected the NSF and course routes (USP Moodle) to
  carry the paper; the course copy is behind a login, and whether that is
  a "stop" making a work Unfetched is not settled by ADR-074/ADR-053 as I
  read the brief: worth a ruling.
- **Second-hand quotes can invert:** Operti et al.'s quotation of Gould
  1999 p. 358 reads as Gould's thesis but likely states the view he
  rejects. A reader leaning on secondary quotes needs to flag direction.
- **Filing, went right:** the reader's report had page-mapped every quote,
  so the filing needed no second pass over the sources except to pin
  manuscript pages for the Palio paper.
- **Filing, went wrong:** a wrapping helper split codes at their hyphen
  ("LIT-" / "tmp226nw") in YAML history notes; caught on inspection and
  rewritten from the committed versions. Wrap with
  `break_on_hyphens=False`.
- **Filing, a rule unclear:** the brief exempts "temporary codes of
  entries filed in this run" from inactive-ok directives; held entries
  cite other Proposed temporary codes without directives, so I took the
  exemption to cover all temporary codes on staging. Worth stating.
