# Reader's notes: LIT-3741, Godfrey-Smith (2021), "Integration, lateralization, and animal experience"

Key: godfrey-smith-2021-3741. Read 2026-12-08 under the reader's brief
(read-and-file skill, ADR-068; copies that count, ADR-074, ADR-102,
ADR-113). Bears on: QUESTION-254, TERM-072. No email address was sent to
any service (ADR-008).

**Outcome: the work was not reached.** No lawful full text was found; its
copies stop at a challenge, an enrolment wall or nothing. What was read is
the publisher's abstract (via Crossref's API) and its reference list, and
two neighbours by the same author, one read in full. Nothing below about
the paper's argument goes beyond its abstract; everything else is the
neighbours', and is marked so.

## Provenance

- **Abstract**: Crossref REST API, `https://api.crossref.org/works/10.1111/mila.12323`
  (JSON, publisher-deposited abstract and 31-item reference list). Read in
  full. Mind & Language 36(2), 285-296.
- **Neighbour 1, read in full**: Godfrey-Smith's review of Elizabeth
  Schechter, *Self-Consciousness and 'Split' Brains: The Minds' I* (OUP
  2018), Notre Dame Philosophical Reviews 2020.01.06,
  `https://ndpr.nd.edu/reviews/self-consciousness-and-split-brains-the-minds-i/`
  (HTML, the journal's own open page; publisher's open copy). All of it,
  with its notes and references.
- **Neighbour 2, read in part**: Godfrey-Smith, "Gradualism and the
  Evolution of Experience", *Philosophical Topics* 48 (2020), 201-220;
  author's preprint "near-final version" on his own site,
  `https://petergodfreysmith.com/wp-content/uploads/2021/09/Gradualism-Exp-for-Topics-PGS-2021-N3.pdf`
  (PDF, author's own upload). Read: §1 opening, §2 (preprint pp. 7-10),
  §3 opening (pp. 10-12), and the reference list. Skipped: the rest of §1
  and §3. It cites the target as "Godfrey-Smith 2020b" (its spelling,
  "Animal eEperience", sic).
- Godfrey-Smith's "Living on Earth" online notes, ch. 6
  (`https://petergodfreysmith.com/wp-content/uploads/2024/08/LOE-Online-Notes-Chapter-6-v1.pdf`):
  fetched, searched for lateralization and split-brain; only book endnotes
  citing the human split-brain literature (Gazzaniga, Phelps). Not used.
- "Varieties of Subjectivity" (PSA 2018) preprint on his site: fetched,
  no mention of lateralization, split brain or hemispheres. Not used.

## Copies (all checked 2026-12-08)

| Address | Kind | Result |
|---|---|---|
| `https://doi.org/10.1111/mila.12323` → `https://onlinelibrary.wiley.com/doi/abs/10.1111/mila.12323` | publisher, closed (OpenAlex `oa_status: closed`, Crossref licence `termsAndConditions#vor`) | HTTP 403 with a challenge page. Stopped; not retried. |
| OpenAlex `api.openalex.org/works/doi:10.1111/mila.12323` | index | one location only, the DOI, `is_oa: false`, `any_repository_has_fulltext: false` |
| Semantic Scholar API, CorpusId 234212760 | scholarly third party | `openAccessPdf` empty, status CLOSED |
| `https://petergodfreysmith.com/publications` | author's own page | Lists the paper with the text "Preprint here." but **no link** on "here". The site's WordPress media API (`/wp-json/wp/v2/media`, both pages, 166 items) holds no file for this paper. An author-announced preprint that is not online. |
| `https://ses.library.usyd.edu.au/discover?query=...` (Sydney eScholarship, the author's institution's repository) | institutional repository | HTTP 403, Cloudflare managed challenge. Stopped; not retried. |
| `https://edisciplinas.usp.br/mod/resource/view.php?id=5270640` (Univ. of São Paulo Moodle; a search result for the title) | course page (ADR-113) | 303 to `enrol/index.php?id=116770`: an enrolment wall. Not followed. Whether the resource is this paper is not known. |
| `https://api.philpapers.org/rec/GODILA` | index | Not tried (PhilPapers challenges, brief's known traps). |

So the work is **Unfetched**, not Unavailable: copies exist (publisher;
possibly a course resource behind enrolment) but none was reachable
lawfully, and the author's announced preprint is not posted.

## Summary (abstract only)

The abstract, verbatim: "Many vertebrate animals approximate, to various
degrees, the 'split-brain' condition that results from surgery done in
humans to treat severe epilepsy, with very limited connection between the
left and right sides of the upper parts of the brain. ... Is the same true
of these animals? This article attempts to make progress on two difficult
topics—animal experience, and the consequences of the human split-brain
condition—by considering both at once."

It poses a question (do weakly connected vertebrate brains hold two minds?)
and a method (treat the animal and the human split-brain cases together).
Its answer is not in the abstract.

## Contribution (as far as the abstract and neighbours show)

Bringing comparative neuroanatomy (vertebrates whose hemispheres are
little connected) to the split-brain debate about how many subjects a body
holds. The neighbours show the options the author had on the table before
it (NDPR review, 2020.01.06): two minds, a left-hemisphere subject and a
right automaton, one disorganized mind, switching, and "partial unity".

## Key results

From the target (abstract only):

1. Comparative premise. Abstract: "Many vertebrate animals approximate ...
   the 'split-brain' condition ... with very limited connection between the
   left and right sides of the upper parts of the brain."
2. The question. Abstract: "it appears, in some circumstances, to give rise
   to two minds within one body. Is the same true of these animals?"

From neighbour 1 (NDPR review of Schechter, 2020.01.06), standing in:

3. Partly a two-minds view. "I am partly convinced -- convinced that
   sometimes there are probably two minds there", on the evidence of the
   right hemisphere writing on the back of the right hand, "smart and
   well-directed at getting information across".
4. Switching between one mind and two may be less odd than it seems. "If a
   mind is, roughly speaking, a pattern of activity, then it seems that it
   might come into being suddenly. In everyday life, a pattern of the right
   kind exists only in the activity of the whole, while in the experiment
   this pattern of activity divides into two instances."
5. Switching needs vehicle externalism. "As Bayne (2005) and Downey (2018)
   have noted, what seems to be required is a version of what Hurley (1998)
   has called 'vehicle externalism,' ... Downey has endorsed this
   combination."
6. Partial unity defined. "in split-brain patients (and perhaps others)
   there is no simple count of subjects or minds ... Perhaps a component of
   experience E1 can be present with another, E2, and also present with E3,
   but in a situation E2 and E3 are not present with each other."
7. Affect as the case for partial unity. "A distressing stimulus shown to
   the nonverbal right hemisphere seems to affect the mood of the verbal
   left hemisphere as well. Given that the split does not involve the whole
   brain but the upper part only ... this might seem a very natural
   interpretation." He also agrees "the evidence for partial unity seems
   far from clear".
8. The animal extension, stated as a possibility. "something like partial
   unity -- revealed to us in human split-brain cases -- might be present,
   though even more elusive, in many non-human animals. Animals in many
   cases (including vertebrates -- fish, birds, marsupials) have much less
   physical integration between different sides of their brain."

From neighbour 2 (Gradualism preprint):

9. Integration may be derived, not basic (§3, p. 11): "One tradition in
   comparative psychology and neuroscience has it that integration is an
   optional feature even in very complex animals, and many of them are
   rather disunified, with distinct sensory streams, extensive
   lateralization, and so on." Footnote 8: "For these phenomena involving
   disunity, see Godfrey-Smith (2020b)", the target. He leaves the
   opposition open: "Without trying to resolve this opposition, I will
   follow one track here".
10. Breadth of the experiential profile as tied to subjectivity (§3, p.
   10-11): "That breadth, the bringing-together of different elements or
   facets, is related to subjectivity itself – to having a point of view".

## Assumptions (neighbours')

- A mind is "roughly speaking, a pattern of activity" (review), so its
  count can change with the activity, not only with anatomy.
- Physical connection below the cortex counts toward unity ("much remains
  physically unified").
- Introspective description of an experiential profile is "more like an
  observation report" than an intuition, though fallible (Gradualism §2).

## Concepts

- **Partial unity** (Lockwood 1989; Schechter 2014): non-transitive
  co-presence of experiential components, no definite count of subjects.
- **Switching**: one mind in daily life, two in the experiment.
- **Vehicle externalism** (Hurley 1998): part of a mind's material basis
  outside the body; here, what keeps one mind across a cut corpus callosum.
- **Experiential profile** (Gradualism): broad, multifaceted, with an
  attentional focus within it.
- **Integration as basic or derived**: the opposition Gradualism §3 leaves
  open and refers to the target for.

## Verdict on the source's characterization (the LIT summary)

ChatGPT said the paper "develop[s] arguments related to Downey's, bringing
comparative animal cognition, and lateralized brains, into the question of
how experience is integrated."

- **Lateralized brains, animals, integration: right**, by the abstract
  ("Many vertebrate animals approximate ... the 'split-brain' condition").
- **"Related to Downey's": partly right, unverified in the text.** The
  paper's Crossref reference list includes Downey's article
  (`10.1007/s11097-017-9550-y`, LIT-3746) and Hurley's *Consciousness in
  Action* (LIT-3739), and in the NDPR review the author names Downey's
  combination of switching and vehicle externalism (result 5). Whether the
  paper develops, adopts or rejects it cannot be said without the text.
- "Comparative animal cognition": the abstract speaks of anatomy
  ("connection between the left and right sides"), not cognition.

## Bearing on each named code

- **QUESTION-254** (opened; the organizational half asks when an
  organization is an "endogenously maintained causal organization", and
  "The perspectival-target problem" asks that chosen "queries, interventions
  and timescale" be justified). **A parallel, from the neighbour, not the
  target.** Result 4 has the count of minds in one brain change with the
  information flow of an experimental setting, anatomy fixed: "in the
  experiment this pattern of activity divides into two instances." That is
  a case where the intervention chosen (lateralized presentation) changes
  the individuation, which is the problem the question names, met from the
  phenomenal side. It gives no criterion. The target's question ("Is the
  same true of these animals?") is the question's individuation issue asked
  of animals, background only.
- **TERM-072** (opened; it says "Which processes belong to which
  perspective is a separate question. A11 kept integration apart from
  individuation, and 'several overlapping, nested, or partially integrated
  regimes may exist'"). **Supports that clause, as a parallel in sense 3**
  (neighbour): partial unity (result 6) is a phenomenal perspective that is
  partially integrated with no definite count, the term's possibility named
  for experience. The LIT summary says the exchange ties a dissociation of
  "anatomical, dynamical, behavioural, agential and phenomenal unity" to
  TERM-072; **the term does not hold that dissociation** (no such passage
  in its definition or notes). The review does separate anatomical from
  mental unity ("much remains physically unified" across a split; one mind
  or two over one anatomy, result 4); that bears on the dissociation, not
  on anything the term states.

## Limitations

- The target was not read; no claim of its argument or conclusion is made.
- Neighbour 1 is a book review, and its animal extension (result 8) is a
  stated possibility ("might be present"), with no argument given there.
- The review's switching option asserts that one pattern across a split
  needs vehicle externalism (via Bayne and Downey) without showing why
  subcortical connection could not carry it, which the same review offers
  for affect (result 7). The two passages pull against each other.
- Partial unity is defined by co-presence among components, but nothing
  says how co-presence would be detected in an animal without report.
- Gradualism §2's "observation report" is the author's own introspection.

## Candidate THEORY sentence

For the target (abstract only; not recommended to file until read):
"Godfrey-Smith: lateralized vertebrates pose the split-brain question".
`promote_when`: a reading of the paper confirms it treats weakly connected
vertebrate hemispheres as raising the two-minds question of the human
split brain.

For neighbour 1, if the filer stands it in:
"Godfrey-Smith: split brains may hold partial unity, and so may animals".
`promote_when`: a reading confirms the review proposes partial unity as a
live option for split-brain patients and for vertebrates with little
interhemispheric connection.

## Recheck (record searched again after reading)

Searched `record/` (claims, theory, questions, cases, terms, distinctions,
leads, literature, notes) for split brain, partial unity, lateraliz,
Schechter, commissurotomy, corpus callosum, vehicle externalism, two
minds, unity of consciousness, interhemispheric. Held entries the first
search missed, each opened:

- **THEORY-2229** (Proposed), "Split-brain splits perception, not
  responses": de Haan et al. 2020, "Perception appears to be more split,
  while responding remains largely unified". A parallel to result 7's
  unified affect across a split; the review's switching option is a rival
  reading of the same data.
- **CLAIM-003** (Proposed), "Global workspace access is compartmented", note
  of 2026-11-22: the split brain as evidence for the access half,
  "conditional on the patient being one agent". The review's two-minds
  lean (result 3) is the reading the claim calls its own defeater.
- **CLAIM-039** (Active), "Organized systems can have affective states":
  "The nearest is the split brain ... response selection stays unified
  while perception divides ... but for action control, not affect".
  Result 7 is evidence about affect across the split, which the claim says
  no reading supplied; a candidate tie, if the review is filed.
- **QUESTION-255** (Open): whether a model that "genuinely fails to glue"
  can be "part of one unified experience". Partial unity (result 6) is a
  non-transitive co-presence, a structure the question's sheaf framing
  could test; background.
- **THEORY-875** (Proposed): gluing "fails in rivalry or split-brain
  testing". Same bearing as QUESTION-255.
- **LIT-3746** (Downey 2018) and **LIT-3739** (Hurley 1998), both Deferred:
  cited by the target and named in the review (result 5).
- **THEORY-417**, **THEORY-691** (Active): split brains raised for personal
  identity and the narrative self; no bearing beyond mention.

No record entry holds partial unity, Schechter, or any of Godfrey-Smith's
work on consciousness (literature.d holds four of his works, all on
individuality and selection).

## Other works read or quoted

- Crossref metadata for 10.1111/mila.12323 (abstract, references): API, read in full.
- NDPR review (neighbour 1), as above, read in full. Within it, Bayne
  2005, Downey 2018, Hurley 1998, Lockwood 1989, Schechter 2014 and 2018,
  Nagel 1971 are cited, not read.
- Gradualism preprint (neighbour 2), as above, in part. It quotes Lesley
  Rogers (2017, p. 2), not read: "the right hemisphere of humans has a
  broad attention used in detecting and responding to unexpected stimuli".

## Neighbours: how far they stand in

- NDPR review (2020.01.06, a year before the target's online date): same
  author, same topic, names the animal extension in one paragraph (result
  8). It stands in for the options and the vocabulary, not for the
  target's conclusion. Not held by the record (searched by title, NDPR and
  Schechter).
- Gradualism preprint: refers its reader to the target for disunity
  phenomena and leaves integration-as-basic open; it stands in only for
  the framing. Not held by the record.

## For the retro (ADR-115)

- Went right: the author's site uses WordPress, and its documented media
  API listed every upload in two calls, settling that the announced
  "Preprint here." is not posted, without guessing paths.
- Went right: Crossref's API gave the abstract and reference list when
  Wiley challenged; the reference list checked the "related to Downey"
  claim without the text.
- Went wrong: the author's institutional repository (Sydney eScholarship)
  is behind Cloudflare; add it to the known traps.
- Theory that turned out wrong: that "Preprint here." on an author's list
  means a reachable preprint.

## Filing (2026-12-08, brief file-reading v1, into claude/read-hurley-batch-2)

Done under the lead's {CHANGES} (ADR-114 neighbours). Registration
searches: record/literature.d on the filing tree, and 8165 literature
blobs on remote heads that are not on staging, by DOI, ISBN, title and
address: none of the three new works is held. Downey's thesis was not
registered (the Downey filer's); the review NOTE does not need it.

FILES CREATED
record/literature.d/LIT-tmp0aew4.md
record/literature.d/LIT-tmp5frv0.md
record/literature.d/LIT-tmp289jc.md
record/notes.d/NOTE-tmpk5in0.md
record/notes.d/NOTE-tmppcbh7.md
record/theory.d/THEORY-tmplzq1x.md

FILES EDITED
record/literature.d/LIT-3741.md
record/questions.d/QUESTION-254.md
record/terms.d/TERM-072.md
record/claims.d/CLAIM-039.md

What each is:
- LIT-3741: Deferred to Unfetched (ADR-053), history v2, status_note with
  the Wiley, Sydney eScholarship and USP addresses, summary rewritten from
  the abstract; the five-way unity split and "related to Downey's" marked
  as the exchange's, unverified.
- LIT-tmp0aew4 (NDPR review, Active) + NOTE-tmpk5in0 (Read) +
  THEORY-tmplzq1x (Proposed, interpretive): "Godfrey-Smith suggests split
  brains, and vertebrates with little interhemispheric connection, may
  have partially unified minds". No relations: every bearing is a
  parallel or background.
- LIT-tmp5frv0 ("Gradualism", Active) + NOTE-tmppcbh7 (Skimmed); no THEORY.
- LIT-tmp289jc (Schechter 2018, Deferred), quoted at second hand.
- Dated notes "Note of 2026-12-08: Godfrey-Smith (2020), review of
  Schechter, read" appended at the end of QUESTION-254 (parallel),
  TERM-072 (parallel in sense 3) and CLAIM-039 (background).

Quotes the filing leans on (NDPR review, HTML, no pages; by paragraph):
- THEORY title and statement: para. on partial unity, "there is no simple
  count of subjects or minds, even at a given time ... Perhaps a component
  of experience E1 can be present with another, E2, and also present with
  E3, but in a situation E2 and E3 are not present with each other."
- Animal extension, closing para.: "something like partial unity --
  revealed to us in human split-brain cases -- might be present, though
  even more elusive, in many non-human animals. Animals in many cases
  (including vertebrates -- fish, birds, marsupials) have much less
  physical integration between different sides of their brain."
- Hedge, same para.: "I agree that the evidence for partial unity seems
  far from clear"; two-minds para.: "I am partly convinced -- convinced
  that sometimes there are probably two minds there."
- QUESTION-254 note, switching para.: "If a mind is, roughly speaking, a
  pattern of activity ... divides into two instances."
- CLAIM-039 note, partial-unity para.: "A distressing stimulus shown to
  the nonverbal right hemisphere seems to affect the mood of the verbal
  left hemisphere as well".
- LIT-3741 summary, abstract (Crossref): "Many vertebrate animals
  approximate ... the upper parts of the brain"; "two minds within one
  body"; "considering both at once". The abstract's own characters are
  curly quotes and U+2010 hyphens ("split‐brain"); the filing writes them
  as ASCII.
- Gradualism NOTE: §2 p. 9, §3 pp. 10-11 and 11, preprint pages.

promote_when met: none. LIT-3741's status is the only status changed.

Bearings left out, with why: THEORY-2229, CLAIM-003, QUESTION-255 and
THEORY-875 (named in the NOTE's Bearing section) get no dated notes:
the lead's {CHANGES} named QUESTION-254, TERM-072 and CLAIM-039, and each
of the four is a parallel to a book review's suggestion, not evidence. The
lead may want a note on QUESTION-255 (partial unity as non-transitive
co-presence). No ARG: the filing makes no support judgement on a claim.

Works quoted not identified: none. Mentions only (no LIT): Lockwood 1989,
Bayne 2005, Schechter 2014, Nagel 1971, Marks 1981, Tye 2003, and
Lesley Rogers 2017 (quoted in Gradualism's footnote 6, not quoted in the
NOTE).

### For the retro (filing)

- Went right: the blob-level scan of remote heads (literature blobs not
  on staging, read with one `git cat-file --batch`) took seconds; a
  per-ref `git grep` over 1086 refs did not finish in two minutes and was
  stopped.
- Went wrong: I created the three LIT skeletons before the remote scan
  had finished; harmless here (no hits), but the order should be scan
  first.
- Nothing else to note.
