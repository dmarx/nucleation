# Reader's notes: LIT-3755, Nissan-Rozen, "Libertarian Paternalism and Susan Hurley's political philosophy"

Key: nissan-rozen-2021-3755. Read on 2026-12-08 under reader-brief-2 (ADR-068, ADR-074, ADR-101, ADR-102, ADR-113).

**Outcome: NOT REACHED.** No lawful full text was reached. The only open copy, PhilArchive, is behind a Cloudflare challenge. No neighbour carrying the same ideas was found. What follows comes from the abstract alone, served by Semantic Scholar's documented API. That abstract matches what the search engines show. Following the brief ("If neither the work nor a neighbour is reached, say so and stop"), I report no results, bearings or THEORY from the text. What I give is labelled abstract-only, so the filer can file the work as Unfetched.

## Provenance

- Read: the abstract, from the Semantic Scholar Graph API,
  `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1080/0020174X.2021.1950286?fields=title,openAccessPdf,externalIds,abstract`
  (JSON, HTTP 200, 2026-12-08). I also read the OpenAlex metadata,
  `https://api.openalex.org/works/doi:10.1080/0020174X.2021.1950286`
  (JSON, HTTP 200): it reports oa_status green, and its only open location is PhilArchive (submittedVersion). The publisher's version is not open.
- Skipped: the whole body of the paper (pp. 1570-1596), because it was not reached.
- No email address was sent to any service (ADR-008). The Semantic Scholar response quotes Unpaywall's `email=` template. I did not use it.

## Copies

| Address | Kind | Result (2026-12-08) |
|---|---|---|
| https://philpapers.org/archive/NISLPA-3.pdf | repository (PhilArchive), submitted version; the LIT's listed open copy | **HTTP 403, Cloudflare "Just a moment..." challenge.** I stopped and did not retry. |
| https://philarchive.org/rec/NISLPA-3, https://philarchive.org/archive/NISLPA-3, https://philpapers.org/rec/NISLPA-3, philpeople.org profile | the same service (PhilPapers Foundation) | Not tried: they are the same host family as the challenged copy (brief: "A mirror of a challenged service is the same host"). |
| https://www.researchgate.net/publication/353311256_Libertarian_Paternalism_And_Susan_Hurley's_political_philosophy | author's upload site (ADR-074), if a file is posted | **HTTP 403, "ResearchGate - Temporarily Unavailable"** (challenge). I stopped and did not retry. A search engine's summary said the full text is not posted there. That is unverified. |
| https://cris.huji.ac.il/en/publications/libertarian-paternalism-and-susan-hurleys-political-philosophy/ | institution's research portal (Hebrew University Pure) | HTTP 200. Record only: it links to the DOI and PlumX and holds **no file**. |
| https://doi.org/10.1080/0020174X.2021.1950286 (Taylor & Francis, Inquiry) | publisher | Not open (OpenAlex: publishedVersion, is_oa false). Not tried, because tandfonline is a known challenge host and paywalled. |

The work is Unfetched, not Unavailable: a lawful open copy exists at PhilArchive and was blocked by a bot check.

## Summary (abstract only)

From the abstract (Semantic Scholar API): "As the use of nudges by governmental agencies becomes more common, the need for normative guidelines regarding the processes by which decisions about the implementation of specific nudges are taken becomes more acute. In order to find a justified set of such guidelines one must meet several theoretical challenges to Libertarian Paternalism that arise at the foundational level. In this paper, I identify three central challenges to Libertarian Paternalism, and suggest that Susan Hurley's political philosophy as presented in her Natural Reasons (1989) can be viewed as offering powerful responses to them."

## Contribution (abstract only)

The paper is a foundational, normative defence of libertarian paternalism (LP). It makes Hurley's 1989 political philosophy LP's normative platform, and it aims at guidelines for the *processes* by which nudges are chosen.

## Key results

None from the text. The abstract does not name the three challenges.

Unverified search-engine snippets, which presumably come from the indexed PhilArchive text, are **not** results and must not be filed as such:
- that Hurley's conception of liberal democracy can serve as "an especially attractive normative platform for LP", giving autonomy the role Dworkin gives equality;
- that her account of personal autonomy has "a flexibility" that Ekstrom's coherentist account lacks;
- that one's autonomy must be "social in nature".

These could guide a later reader but were not read here.

## Assumptions / Concepts

Not reachable from the abstract beyond its terms: nudge, libertarian paternalism, foundational challenges, Hurley's *Natural Reasons* (1989) political philosophy.

## Verdict on the source's characterization (LIT summary)

**Partly confirmed, mostly unverified.**
- Confirmed by the abstract: the paper draws on Hurley's *Natural Reasons* to answer foundational problems of nudging. More exactly, it answers "three central challenges to Libertarian Paternalism". The abstract frames these as problems of LP, not of "nudging and personal autonomy" in general. Autonomy appears only in the unverified snippets.
- Unverified: ChatGPT's reading that the paper distinguishes "governing someone's actions" from "governing the perspective through which they decide what actions are appropriate". Neither the abstract nor any snippet shows this. It may be ChatGPT's gloss.
- A difference of direction: the abstract presents the paper as a *defence* of LP, offering "powerful responses" to its challenges. The exchange reads it as raising "when that shaping becomes objectionable" (QUESTION-562's note of 2026-12-08). That reading may reverse the paper's lean. A reader should check it.

## Bearing on each named code

All four entries were opened. No bearing can be stated from the text. From the abstract alone:
- **CLAIM-416** (Active; perspectives compete over the tests that measure them): background at most. Nothing in the abstract concerns contests or tests.
- **CLAIM-424** (Active; reflexive governance of perspectival arrangements is a capacity some organizations have): a possible parallel, if Hurley's autonomy turns out to be a reflexive, coherence-seeking capacity. Unverified.
- **CLAIM-1527** (Proposed; curation may be constitutive of a collective's identity): no bearing visible. The paper concerns states nudging individuals.
- **QUESTION-562** (Open; when governing what a collective selects becomes governing the perspective it is): the LIT's suggested link rests entirely on ChatGPT's unverified "actions vs perspective" reading. The abstract supports only that the paper concerns guidelines for deciding which nudges to implement. The existing note of 2026-12-08 in QUESTION-562 already says "A parallel, not evidence; no relation is written until the work is read". That stands.

## Limitations

The abstract alone cannot show the three challenges, Hurley's responses, or whether the actions/perspective distinction appears at all.

## Candidate THEORY sentence

None. A THEORY would rest on an abstract, and the brief forbids results not read in the text. If the filer must have one, an abstract-level placeholder: "Nissan-Rozen: Hurley's *Natural Reasons* answers the foundational challenges to libertarian paternalism". promote_when: a reading of the full text identifies the three challenges and shows Hurley's view answering each.

## Recheck

I searched `record/` (claims.d, theory.d, questions.d, cases.d, terms.d, distinctions.d, leads.d) for nudg*, "libertarian paternalis*" and "choice architect*", and opened each match's statement. Held entries the first framing missed that a full reading would check:
- **CLAIM-404** (Active), "Governing an organization through its evidence": an organization "can be governed from outside without any of its decisions being made for it, through the evidence its own procedures receive or through the criteria by which they weigh evidence". This is the organizational form of the actions/perspective distinction ChatGPT attributed to the paper. It is the closest held neighbour, nearer than CLAIM-1527.
- **CLAIM-680** (Proposed), "Judged worth licenses cultivation, not coercion": that worth can be fallibly judged "licenses institutions to cultivate the conditions ... not to impose". It is a likely parallel to a perfectionist-liberal grounding of LP, if that is what the paper offers. Unverified.
- **THEORY-627** (Proposed), "Learned nudges need cognitive inspection": a reading of nudges by learning systems. It is related through process guidelines for implementing nudges.
- **QUESTION-070** (Open), on manipulation by an organized whole with no manipulating member: background for nudging by institutions.

Other matches (CLAIM-708, THEORY-1939 "choice architect" via Kamm; TERM-125 "not a nudge"; THEORY-1599; THEORY-258) are incidental uses of the word.

## Other works read or quoted

None. The search-engine summaries surfaced Parmer (2023, Ergo) and a Warwick WRAP article on choice architecture and autonomy. They were not read and are not neighbours of this paper's Hurley argument.

## Neighbours

None reached:
- the author's Hebrew University portal lists no working paper or preprint;
- no open restatement by Nissan-Rozen turned up in two searches;
- Hurley's *Natural Reasons* (OUP 1989) is an in-copyright book, and no course-hosted copy was found (one search).

I stopped there, as the brief says.

## For the retro (ADR-115)

- **Went right:** the OpenAlex and Semantic Scholar APIs gave the copy list and the abstract without touching a challenged host. Searching the record surfaced CLAIM-404, which fits better than the LIT's suggested codes.
- **Went wrong:** the LIT's only open copy is on PhilArchive, a known challenge host listed in the brief's traps. A work whose sole open copy is PhilArchive is predictably unreachable. Choosing to read it could weigh that.
- **Wrong theory:** none held. I expected the HUJI Pure portal to host a file, and it did not.
