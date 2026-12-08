---
status: Unfetched
status_note: >-
  A lawful free copy is located and was not fetched ([ADR-053](../decisions.d/ADR-053.md)): the
  published version in PubMed Central,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11338577/ (repository; the
  only open location OpenAlex and Semantic Scholar list), which showed
  "Checking your browser - reCAPTCHA" on 2026-12-08. Other routes tried
  the same day: Europe PMC's REST route,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11338577/fullTextXML
  (documented interface, [ADR-101](../decisions.d/ADR-101.md)), HTTP 500 twice, the article being
  outside the open-access subset that route serves (Europe PMC's search
  API: `isOpenAccess: "N"`); NCBI E-utilities efetch, db=pmc,
  id=11338577 (documented interface), HTTP 200 with front matter only and
  the comment "The publisher of this article does not allow downloading
  of the full text in XML form", from which the abstract was read; Europe
  PMC's PDF render, https://europepmc.org/articles/PMC11338577?pdf=render,
  Cloudflare challenge (403); the publisher,
  https://royalsocietypublishing.org/doi/full/10.1098/rstb.2023.0286,
  Cloudflare challenge (403); ResearchGate's author page,
  https://www.researchgate.net/scientific-contributions/Miguel-A-Sepulveda-Pedro-2179075012,
  403 "Temporarily Unavailable"; PhilArchive's search, 403. None was
  retried. Web search found no author, institutional or course copy.
title: 'Enactive behaviour settings: situating agency, normativity and transformation'
version: 2
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Filed, not read, from the exchange "Susan Hurley Themes" (A4, and
    U5, which asks for it). Searched record/literature.d on this branch
    (cut from staging) by DOI, exact title and first author, and the
    heads of every remote branch (the literature files each adds or
    changes against staging) by DOI, title phrase and first author; not
    held. Identifier and date confirmed by Crossref (journal article,
    Philosophical Transactions of the Royal Society B 379(1910), article
    20230286; online 2024-08-07, in print 2024-09-23; so `published` is
    2024-08-07) and OpenAlex (W4401428087; PMID 39114990). Correction to
    the source: A4 and U5 give the title without its subtitle,
    "situating agency, normativity and transformation"; the first author
    is Miguel A. Sepúlveda-Pedro. No email address was sent to any
    service.
- version: 2
  date: '2026-12-08'
  note: >-
    Deferred to Unfetched (ADR-053): the PMC copy is located and was
    behind a reCAPTCHA; every other route is in the status note. Only the
    abstract and keywords were read, from NCBI E-utilities front matter;
    summary and standing rewritten from the abstract, marked as such, with
    a verdict on A4's description. No NOTE or THEORY: an abstract grounds
    nothing. Two neighbours were registered Deferred, each seen only in
    its passages on this paper: McGann et al. 2024 (LIT-tmplaqsc) and
    Mojica 2025 (LIT-tmpzuuvb) (ADR-114). No email address was sent to
    any service.
tags:
- embodied-cognition
- social-ontology
- agency
date: '2026-12-08'
published: '2024-08-07'
doi: '10.1098/rstb.2023.0286'
first_author: 'Sepúlveda-Pedro'
keywords:
- 'behaviour settings'
- 'enactivism'
- 'normativity'
- 'agency'
- 'transformation'
implementations: []
summary: >-
  Miguel A. Sepúlveda-Pedro and Laura Mojica (2024), Philosophical
  Transactions of the Royal Society B 379(1910), 20230286,
  doi:10.1098/rstb.2023.0286. Unfetched; from the abstract only: an
  "enactive approach to behaviour settings" (Barker's "sociocultural
  places") in which participants "simultaneously respond to multiple
  normative dimensions (e.g. biological, sensorimotor and interactive)",
  "sometimes need to inhibit other normative responses of their bodies"
  to sustain a setting's order, and can "collectively trigger" its
  transformation "dialectically as tensions between two or more norms
  ... are resolved". A4 (§3) of the exchange "Susan Hurley Themes"
  described it as about institutions and offered it for constituent and
  collective interests; the abstract is about behaviour settings, and A4
  drops its "sometimes". It may bear on [CLAIM-030](../claims.d/CLAIM-030.md), [CLAIM-416](../claims.d/CLAIM-416.md),
  [QUESTION-260](../questions.d/QUESTION-260.md) and [QUESTION-264](../questions.d/QUESTION-264.md); unread, it grounds nothing.
---

# LIT-tmpuvl1m: Enactive behaviour settings: situating agency, normativity and transformation

Miguel A. Sepúlveda-Pedro and Laura Mojica (2024), Philosophical Transactions of the Royal Society B 379(1910), 20230286, doi:10.1098/rstb.2023.0286.

## Key takeaways

- Not read. The abstract, read from PMC's front matter, is summarized
  under "Standing in the record"; it grounds nothing.

## Standing in the record

Unfetched: the open copy in PubMed Central was behind a reCAPTCHA on
2026-12-08, and no other route served the text (the status note lists
each). Unread, it grounds nothing. What follows is from the abstract only.

Behaviour settings are "sociocultural places defined by three main
ecological aspects: the affordances of material structures, typical
patterns of skilful action and socially situated norms." The authors say
ecological theories attend to "how individual agents attune their actions
to the pre-established order of behaviour settings" and neglect "the
agents' active role in sustaining or motivating transformations in this
order", and propose an enactive account "based on the enactive concepts of
agency, normativity and dialectics". Its claims, as the abstract states
them:

- participants "simultaneously respond to multiple normative dimensions
  (e.g. biological, sensorimotor and interactive)";
- "To sustain the order of behaviour settings, agents sometimes need to
  inhibit other normative responses of their bodies, which sometimes is
  detrimental to one or many aspects of their lives";
- "agents can collectively trigger the transformation of behaviour
  settings. This transformation can occur dialectically as tensions
  between two or more norms to which human bodies respond are resolved,
  even if new tensions arise and the process of changing behaviour
  setting continues."

How it argues these, and with what cases, is not known.

**A4's description, checked against the abstract.** A4 (§3 of the exchange
"Susan Hurley Themes") said it examines how participants sustain,
experience and transform environments structured by competing norms, and
that taking part in an institution can require suppressing responses tied
to other dimensions of a person's normativity. Partly right. Sustaining
and transforming are the abstract's; "competing norms" is fair for
"tensions between two or more norms", though these are the norms bodies
respond to rather than norms structuring the environment; "experience" is
not in the abstract. The object is a behaviour setting, a place, not an
institution, and A4 drops the abstract's "sometimes", twice: the
inhibition is sometimes needed and sometimes detrimental. A4 offered it
for the relation between constituent and collective interests; the
abstract sets a participant's bodily norms against a setting's order, not
a member's interest against a collective agent's. The theme issue's
editors read it as "a balancing of tensions between the demands of the
setting and the needs of the participants" (McGann et al. 2024,
[LIT-tmplaqsc](LIT-tmplaqsc.md)), nearer A4 but still about a setting.

A4 offered it for [CLAIM-030](../claims.d/CLAIM-030.md), that a whole's intention is not its members'
expectation; [CLAIM-416](../claims.d/CLAIM-416.md), that perspectives compete over their tests;
[QUESTION-260](../questions.d/QUESTION-260.md), on when an organizational perspective is constitutive of an
agent rather than one that influences it; and [QUESTION-264](../questions.d/QUESTION-264.md). From the
abstract it touches neither [CLAIM-030](../claims.d/CLAIM-030.md) (a setting is not presented as
having an intention) nor [CLAIM-416](../claims.d/CLAIM-416.md) (no evaluative tests); a participant's
inhibited responses are a case shape [QUESTION-260](../questions.d/QUESTION-260.md) and [QUESTION-264](../questions.d/QUESTION-264.md)'s
divergence of significance and effectiveness could use. These bearings
wait on a reading.
