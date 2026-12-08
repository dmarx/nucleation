# Reader's notes: sepulveda-mojica-2024 (LIT-tmpuvl1m)

Sepúlveda-Pedro & Mojica (2024), "Enactive behaviour settings: situating
agency, normativity and transformation", Phil. Trans. R. Soc. B 379(1910),
20230286, doi:10.1098/rstb.2023.0286, PMC11338577, PMID 39114990.

## Copies (checked 2026-12-08)

- Europe PMC REST fullTextXML,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11338577/fullTextXML
  (repository's documented interface, ADR-101): HTTP 500 twice. Europe
  PMC's search API gives `isOpenAccess: "N"`, so the article is not in the
  open-access subset the route serves. Not a bot check; Unavailable by this route.
- PMC, https://pmc.ncbi.nlm.nih.gov/articles/PMC11338577/ (repository,
  published version; OpenAlex's only open location): "Checking your
  browser - reCAPTCHA". Stopped; not retried.
- Europe PMC website PDF render,
  https://europepmc.org/articles/PMC11338577?pdf=render: Cloudflare "Just a
  moment..." (403). Stopped; not retried.
- Publisher, https://royalsocietypublishing.org/doi/full/10.1098/rstb.2023.0286:
  Cloudflare "Just a moment..." (403). Stopped; not retried.
- NCBI E-utilities efetch, db=pmc id=11338577 (PMC's documented
  interface): HTTP 200, front matter only, with the comment "The publisher
  of this article does not allow downloading of the full text in XML
  form." Abstract and keywords read from it.
- Semantic Scholar API (2026-12-08): its `openAccessPdf` is the PMC page
  above, nothing else.
- CORE API search by DOI: empty response. Not a copy.
- PhilArchive search, https://philarchive.org/s/Enactive%20behaviour%20settings:
  HTTP 403. Not retried.
- ResearchGate author page,
  https://www.researchgate.net/scientific-contributions/Miguel-A-Sepulveda-Pedro-2179075012:
  HTTP 403, "ResearchGate - Temporarily Unavailable". Stopped; not retried.
  Whether an author's upload sits there is unknown.
- Web search (two queries, 2026-12-08): no author, lab, course or
  institutional copy (UNAM, UPV/EHU) surfaced.

So: **Unfetched**, not Unavailable. An open copy exists (PMC, published
version), but every route to it showed a bot check on 2026-12-08, and the
open-access REST route does not serve it because the article is outside
the PMC open-access subset (`isOpenAccess: "N"`). A later attempt at the
PMC page from a browser, or by the owner, may succeed.

## Provenance

The work itself was **not reached**. What was read: the article's front
matter (title, authors, affiliations, abstract, keywords) from NCBI
E-utilities efetch, db=pmc, id=11338577, XML, 2026-12-08, the PMC
repository's documented interface (ADR-101 names the route class; this
endpoint is NCBI's, not Europe PMC's). Nothing of the body. Everything
below on the work comes from the abstract and is marked so. Two
neighbours were read for what they say of it (reports below).

## Summary (from the abstract only)

Behaviour settings, in the ecological tradition (Barker), are
"sociocultural places defined by three main ecological aspects: the
affordances of material structures, typical patterns of skilful action and
socially situated norms." The authors say ecological theories focus on
"how individual agents attune their actions to the pre-established order
of behaviour settings" and so neglect "the agents' active role in
sustaining or motivating transformations in this order." They propose an
"enactive approach to behaviour settings" built on "the enactive concepts
of agency, normativity and dialectics".

## Contribution (from the abstract only)

Agents in a setting answer to several normative dimensions at once, and
the setting's order is kept up at a cost to some of them; transformation
comes from the tensions among those dimensions, resolved collectively and
never finally.

## Key results (abstract; section and page not reachable)

1. Plural normativity of participants: "agents, as participants of
   behaviour settings, simultaneously respond to multiple normative
   dimensions (e.g. biological, sensorimotor and interactive)."
2. Sustaining has a cost: "To sustain the order of behaviour settings,
   agents sometimes need to inhibit other normative responses of their
   bodies, which sometimes is detrimental to one or many aspects of their
   lives."
3. Agents sustain and transform: the account "accounts for the role of
   agents as active supporters and transformers of behaviour settings."
4. Transformation is collective and dialectical, and open-ended: "agents
   can collectively trigger the transformation of behaviour settings. This
   transformation can occur dialectically as tensions between two or more
   norms to which human bodies respond are resolved, even if new tensions
   arise and the process of changing behaviour setting continues."

How the authors argue for any of these, what cases they use, and what
"dialectics" names in detail are not known from the abstract.

## Assumptions (visible in the abstract)

- The enactive notion of normativity at several levels (biological,
  sensorimotor, interactive), as in Di Paolo and colleagues; the keywords
  "situated agency", "situated normativity", "enactive dialectics" point
  there. Not verified in the text.
- That a setting's "order" is something participants can be said to
  sustain, i.e. that the setting is not self-maintaining apart from them.

## Concepts

behaviour setting (Barker's sense, three aspects); situated agency;
situated normativity; normative dimensions (biological, sensorimotor,
interactive); inhibition of normative responses; enactive dialectics
(transformation through tension between norms).

## Verdict on the source's characterization (LIT summary, from A4 §3)

Partly right, at the abstract's level.
- "how participants sustain, experience and transform environments
  structured by competing norms": sustain and transform, right (result 3);
  "competing norms" is fair for "tensions between two or more norms"
  (result 4), though in the abstract the tension is among the norms
  *bodies respond to*, not norms that structure the environment;
  "experience" does not appear in the abstract and is unverified.
- "taking part in an institution can require suppressing responses tied to
  other dimensions of a person's normativity": right in substance (result
  2: "inhibit other normative responses of their bodies"), but the object
  is a behaviour setting, "sociocultural places", not an institution. A4
  widens it. The abstract adds what A4 drops: the inhibition is
  "sometimes" needed and "sometimes" detrimental.
- Offered "for the relation between constituent and collective
  interests": a stretch. The abstract sets a participant's bodily norms
  against a setting's order, not a member's interest against a collective
  agent's. The theme issue's editors read it as "a balancing of tensions
  between the demands of the setting and the needs of the participants"
  (McGann et al. 2024, below), which is closer to A4 but still about a
  setting, not a collective agent.

## Bearing on each named code (abstract-level; to be re-checked when read)

- **CLAIM-tmp5xjyh** (available, salient, authorized and realizable
  possibilities need not coincide): **background**, weak. The work's three
  aspects of a setting (affordances, typical patterns of action, situated
  norms) are a neighbouring split of what a place makes possible, but the
  abstract concerns persons in places, not an organization's four sets.
  Result 2 is a case shape the claim could use: an action available and
  significant to a participant's body that the setting's norms lead the
  participant to inhibit. Nothing in the abstract documents such a case.
- **DISTINCTION-014** (genesis, validity, realization of a norm):
  **parallel**, on realization. Results 3 and 4 say a setting's norms are
  realized only by participants sustaining them and change when tensions
  are resolved, which is realization and genesis; the abstract says
  nothing on validity, so it neither supports nor tests the three-way
  split. A useful contrast: the "norms" here include biological and
  sensorimotor norms, not only maintained expectations, which is wider
  than the distinction's "maintained expectation, commitment or rule".
- **QUESTION-264** (when the organizations of significance, effectiveness
  and persistence coincide, diverge and reorganize one another):
  **parallel, bearing on the reorganize clause**. Result 4 is a proposed
  mechanism of reorganization, tension between norms resolved
  collectively and continuing; result 2 is a divergence between what is
  significant to a participant's body and what the setting's order makes
  effective. It does not answer the question: the abstract states the
  mechanism and gives no conditions.
- **TERM-237** (attentional autonomy): **background / contrast**. Result 2,
  inhibiting one's bodily normative responses to sustain a setting,
  "sometimes detrimental", is near the term's concern with what becomes
  salient and gains practical authority, and with not equating autonomy
  with suppression ("it requires neither suppressing automatic
  attention..."). The abstract does not mention attention.
- **TERM-072** (perspective, three senses): **background**. The work's
  agents are enactive agents with plural normativity; sense 1 (an
  organizational perspective in which significance and efficacy are
  mutually conditioned) fits a participant's position in a setting, but
  the abstract uses no perspective vocabulary. No bearing beyond that
  can be stated without the text.

## Limitations

- Of this report: abstract only; every bearing above is provisional.
- Of the work, as far as the abstract shows: it asserts that agents
  "sometimes need to inhibit" and that this is "sometimes detrimental"
  without saying when; "collectively trigger" leaves open what makes the
  trigger collective rather than many individual deviations; and the
  claim that ecological theories "neglect" agents' active role is a
  reading of a tradition whose support is not visible.

## Candidate THEORY sentence

"Sepúlveda-Pedro and Mojica (2024) argue that behaviour settings are
sustained and transformed by participants who answer to several normative
dimensions at once." promote_when: the full text is read and shows the
authors argue that participants' responsiveness to plural normative
dimensions both sustains and transforms behaviour settings. (Filing from
the abstract alone would be the filer's call; the sentence asserts only
what the abstract states.)

## Recheck (record searched 2026-12-08 in claims.d, theory.d, questions.d, cases.d, terms.d, distinctions.d, leads.d)

Searched: "behaviour/behavior setting" (none), "Barker" (hits are Wilson
and Barker on biological individuality, unrelated), "participatory
sense-making", "dialectic", "normative dimension / plural normativity",
"Di Paolo", "inhibit", "competing/conflicting norms", "suppress",
"Skilled Intentionality / Rietveld". Held entries the first search
missed, opened:

- **CLAIM-349**, "Access, authority and action on a signal separate":
  "adaptive regulation keeps the first while making the second conditional
  on evidence; overcontrol, which buys freedom from harmful acts by
  cutting access or making inhibition unconditional, is a maladaptive
  regime". The nearest held entry to result 2: the work's inhibition of
  bodily normative responses to keep a setting's order, "sometimes
  detrimental", is a candidate instance of the line CLAIM-349 draws, if
  the text shows the inhibition unconditional. Parallel.
- **CLAIM-418**, "A perspective does not make an agent":
  "perspectival, agential and institutional boundaries need not
  coincide"; it cites participatory sense-making (De Jaegher and Di
  Paolo). The work's participant-in-a-setting is a case of agential and
  setting boundaries apart. Background.
- **CLAIM-430**, "Taking part can precede reinterpretation": "An
  interaction can make available a way of relating that its participants'
  operative perspectives did not hold, by giving each a role to enact in
  it". Parallel to result 3: participation that sustains a setting's
  order. The work stresses the reverse direction too (participants
  transforming the setting).
- **CLAIM-1156**, "Same answers, different effects of answering": an
  organization "that learns from disagreement and one that suppresses it".
  Distant parallel to result 4 (tension resolved into transformation vs
  suppressed). Weak.
- CLAIM-416, CLAIM-030 and QUESTION-260, named in the LIT summary, opened
  for their titles and statements: CLAIM-416 concerns competition over
  evaluative tests, which the abstract does not touch; CLAIM-030 concerns a
  whole's operative intention against its members', which the abstract
  does not touch (a behaviour setting is not presented as having an
  intention); QUESTION-260 asks when an organizational perspective is
  constitutive of an agent rather than influencing it, and result 2
  (a setting's order shaping which of a body's norms are acted on) is a
  case of influence the question could use. All abstract-level.

No held entry on behaviour settings, Barker's ecological psychology or
enactive dialectics was found.

## Neighbours (the work was not reached)

Neither record holding was found for these (searched record/ for DOI,
title and author: only LIT-tmpuvl1m and the curation entry of 2026-12-08
mention Mojica).

### N1. McGann, Lucas, McHugh & Barrett (2024), "People, places, things and communities: expanding behaviour settings theory in the twenty-first century", Phil. Trans. R. Soc. B 379(1910), 20230282, doi:10.1098/rstb.2023.0282, PMC11338565

- Provenance: Europe PMC REST fullTextXML,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11338565/fullTextXML,
  HTTP 200, 2026-12-08 (ADR-101 route). Licence in the XML: "Published by
  the Royal Society under the terms of the Creative Commons Attribution
  License". Read: only the paragraph citing the work (ref B93) was
  extracted; the rest of the theme-issue introduction was not read.
- Summary of what it says of the work: "Sepúlveda-Pedro and Mojica [93]
  draw on the particular concepts of enactive cognitive science in order
  to examine the difficulty of conceiving the relationship between
  behaviour settings and the actions of individual participants.
  Articulating a common theme in enactive accounts they note how the
  successful enactment of behaviour settings depends on a balancing of
  tensions between the demands of the setting and the needs of the
  participants. In some circumstances, those tensions can result in a
  disruption or transformation of the setting."
- How far it stands in: an independent one-paragraph summary by the
  issue's editors; agrees with abstract results 2 and 4 and adds the
  framing "demands of the setting" against "needs of the participants".
  It does not stand in for the argument.

### N2. Mojica (2025), "The concrete life of artifacts: normative sensorimotor environments beyond immediate action", Synthese 206:226, doi:10.1007/s11229-025-05308-9

- Provenance: publisher's open-access PDF (CC BY per OpenAlex),
  https://link.springer.com/content/pdf/10.1007/s11229-025-05308-9.pdf,
  HTTP 200, 2026-12-08, 25 pp. Read: abstract (p. 1) and the passages
  citing the work (p. 8 of 25, Sect. 3; the "13" in the extracted text is not a page number); searched the whole text for
  "tension", "inhibit", "dialectic", "transform".
- What it says of the work, by the second author: Sect. 3, p. 8, "Behavior
  settings are actively sustained and potentially transformed by
  individuals' activities (Sepúlveda-Pedro & Mojica, 2024), but they do not
  depend on a particular individual's use. If one person stops using these
  tools, others can continue to use them, thus keeping the behavior
  setting functioning. A behavior setting is sustained by skilled
  participants' ongoing responsiveness to its normative constraints. This
  responsiveness allows for their continued participation in the setting
  ... (Sepúlveda-Pedro & Mojica, 2024)."
- Own contribution (abstract): "a mutual dependency between human
  sensorimotor agents and artifacts that cannot be analyzed in terms of
  individual skillful use", unfolding through skill transmission,
  Simondonian concretization, and integration into socio-material
  networks.
- How far it stands in: for result 3 only (sustaining, and that a setting
  survives any one participant's leaving, which bears on QUESTION-264's
  persistence clause and DISTINCTION-014's realization). It does not
  restate result 2 (inhibition) or result 4 (dialectical transformation):
  the search found "tension", "inhibit" and "dialectic" nowhere in the
  text.
- Its own bearing: CLAIM-030 and QUESTION-264's organization of
  persistence, as a parallel: a setting's norms are maintained by an
  interchangeable population of skilled participants. Not followed further.

### Not reached

- Sepúlveda-Pedro (2024), "Sense-Making in the Wild", Adaptive Behavior
  32(2), 117–136, doi:10.1177/10597123231190153 (OpenAlex: hybrid OA,
  https://journals.sagepub.com/doi/pdf/10.1177/10597123231190153):
  Cloudflare "Just a moment..." (403), 2026-12-08. Not retried.
- Pérez-Verdugo, thesis "Personal Autonomy Through Technology" (UPV/EHU,
  cites the work; OpenAlex location
  https://addi.ehu.eus/bitstream/10810/79520/1/TESIS%20DE%20MARTA%20P%c3%89REZ%20VERDUGO.pdf):
  HTTP 404; handle http://hdl.handle.net/10810/79520 gave 403 "Request
  forbidden by administrative rules". Not retried. Possibly relevant to
  TERM-237 (autonomy and designed environments).

## Other works read or quoted

N1 and N2 above, each with its provenance. No other.

## For the retro

- Went right: Europe PMC's search API said why the REST route failed
  (`isOpenAccess: "N"`), which turns a bare 500 into a diagnosis; NCBI
  efetch gave the abstract lawfully when every web route was challenged;
  OpenAlex's `cites:` filter found the second author's open restatement
  and the editors' summary quickly.
- Went wrong: every route to the one open copy was behind a bot check
  (PMC reCAPTCHA, europepmc.org and royalsocietypublishing.org
  Cloudflare). The brief's known route (Europe PMC fullTextXML) only
  serves the open-access subset, which this article is not in although
  it is free to read on PMC; the lead's parameter said the route was
  allowed, not that it would work.
- Theory that turned out wrong: that "free on PMC" means "in the PMC
  open-access subset" and so fetchable by the REST route. A brief could
  say to check `isOpenAccess` first.
