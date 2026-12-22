---
name: read-and-file
description: How this record takes in reading. Use it to file an exchange, a pasted synthesis, an upload or a single work; to check whether something is "already on the record"; or to read registered works and file the readings. ADR-068 holds the invariants; this file holds the steps.
---
<!-- .claude/skills/read-and-file/SKILL.md -->

# Reading and filing

ADR-068 decides what must hold. This file says how it is done, and it is
meant to change. When a step here turns out wrong or missing, edit it in the
same pull request as the work that showed it, and say so in that change's
changelog fragment. Changing an invariant, the list in ADR-068, takes a
superseding ADR.

Before filling in a field, check `docs/record.md`: what each scheme must
carry, which relations point where, and which vocabularies are closed.

Bare codes only. Never write a link target, and do not run `luria repair`,
`link --fix`, `index` or `lint` before pushing (ADR-054).

## 1. Intake: what arrived, and in whose voice

- **Name the source.** It may be an exchange (a share link, with numbered
  turns U1… and A1…), a pasted text, an uploaded file, or a single work.
- **Separate the voices.** The owner's turns are the owner's. An
  assistant's turns, and anything pasted from another assistant, are that
  assistant's. The owner did not write them and has not endorsed them
  unless the owner says so. The filing assistant's own ideas are a third
  voice, kept apart from both (step 12).
- **Fetch a share link, then decode it.** The repository's settings allow
  `curl` to `https://chatgpt.com/share/*`. A plain request may be refused,
  so send browser headers:

      curl -sS -o share.html \
        -H "User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36" \
        -H "Accept: text/html" https://chatgpt.com/share/<id>
      python3 -I scratch/tools/chatgpt_share.py share.html > exchange.txt

  The decoder imports `fire` and `loguru`; if the container lacks them,
  `pip install fire loguru` first.

  **If the page will not load**, fetch the share API instead. Since
  December 2026 cloud sessions can get an HTTP 503 page titled "Details
  could not be loaded.", whose `__WEB_MOBILE_DATA__` reads `kind:
  not_found` with `failedEntity: {kind: conversation, status: 503}`, for
  every share, while the link works in the owner's browser. Neither
  another browser fingerprint nor rendering in Chromium changes it. The
  share API serves the same conversation as JSON, and the decoder reads
  that file as it reads a page:

      curl -sS -o share.json -H "User-Agent: <as above>" \
        -H "Accept: application/json" https://chatgpt.com/backend-api/share/<id>
      python3 -I scratch/tools/chatgpt_share.py share.json > exchange.txt

  The API returns the whole snapshot in one response. It has no cursor
  and needs no paging, even when the owner's browser loads a long
  exchange lazily. Check that before filing: `mapping` has one root
  and one leaf, the leaf is `current_node`, no `parent` or `children`
  points outside `mapping`, and `linear_conversation` lists the same
  ids, ending on `current_node`. Then tell the owner the number of user
  turns and the last one, and ask them to confirm it.

  Save both files in their own new directory in the scratchpad. The
  decoder writes the shared branch only, as `===== U1 (user) <time> =====`
  and `===== A1 (assistant) … =====` blocks under a `TITLE:` line: the
  turns the share page shows. Under each assistant turn it adds what the
  page does not show, as `----- A1 · <kind> (not shown on the share
  page) -----` blocks: the assistant's reasoning summaries and recaps,
  code it ran and that code's output, tool calls with text, and hidden
  drafts with a line of their own. Duplicates, empty messages, tool calls
  without text and web results are counted in a closing `[omitted from
  this file, counted: …]` line, so every assistant message is either in
  the file or in that count. The reasoning blocks are the other
  assistant's working, not turns of the exchange: they are its voice, and
  ideas in them are filed, if at all, as that assistant's. Pass
  `--visible_only` for the visible turns alone. If the page has changed
  shape, the decoder stops with `ShareFormatError`: report that, and do
  not file from a partial transcript or reconstruct one by hand. Never
  put an email address in the request (ADR-008).
- **Keep the source whole.** Save it verbatim to the scratchpad, and point
  every reader and drafter at that file. A condensation written for a
  brief is the lead's own text. Label it so and keep it in a separate
  file. Never check a quotation against it: a phrase the lead wrote about
  the source is not a phrase the source used.

## 2. Check against the record before filing anything

- **For every work the source names**, search `record/literature.d` by DOI,
  arXiv id, exact title and first author. Note what is held, its status and
  its NOTE.
- **Search open pull requests too** (ADR-154). Fetch, then grep the
  heads of every remote branch as well as the tree:
  `git fetch origin` and
  `git grep -i -e <word> $(git for-each-ref --format='%(refname)' refs/remotes/origin) -- record/`.
  An entry found only in an open pull request is cited by name and pull
  request until it merges. Do this before telling the owner something is not
  on the record, too.
- **For every idea the source states**, search claims, theories, questions,
  cases, terms, distinctions and leads, case-insensitively, by its key words
  *and by the mechanism's words and synonyms* (for "chatbot psychosis":
  persona, drift, awakening, confirmation, hysteresis). Then open the nearest
  entries and read their statements, not just their titles or whether they
  matched (ADR-154).
- **Put what the idea search finds into the reader's brief**, by code, under
  "why it is being read", so the reader's own search starts from it.
- **List the source's own ideas, section by section.** A synthesis carries
  constructions, worked examples, distinctions, taxonomies, tables and
  proposed entries as well as references. Readers cover the references;
  nothing covers the rest unless the lead lists it. Write the list (an idea
  ledger) before briefing anyone. A drafter handed a short candidate list
  files that list and nothing else.
- **Give the ledger a gaps column** (ADR-137). For each item, note
  what the source's own argument needs and does not supply: an unstated
  premise or condition, a result asserted without its derivation, a
  number, formula or attribution that does not check, a test proposed
  without a design, a link asserted between ideas that no component
  states. Step 9a fills them.
- **Build the map**: each section or turn of the source, and each item of
  the ledger, against the codes that already hold it. Most of a synthesis is usually already held. The
  map is the main deliverable of an "is this on the record" request.
- **Check again after reading.** The first search can only use the
  source's own words. Reading surfaces more: the construction it rebuilds,
  the example it reinvents, a term it means in another sense, the entry an
  idea would contradict. Search the record a second time with those, and
  add what turns up to the map. An idea that looked new is often held
  under another name.

## 3. Verify identifiers

- **Use the services in order**: the arXiv API, Crossref, DataCite,
  doi.org, OpenAlex.
- **Never send an email address** (ADR-008). Leave out `mailto=` and
  `email=`, and don't put one in a header or user agent.
- **`published:`** is the earliest exact date the sources give (ADR-002).
  When an edition date is used instead, say why in the history.
- **Wrong attribution is common.** The source may name the wrong author,
  article type or year. Correct it from Crossref, and later from the text.

## 4. Register what is not held

`luria new lit --title "..."`, then fill in:

- **`status: Deferred`**, with a `status_note` saying where the work was
  registered from and whatever is known about a copy;
- **a history entry at version 1**: "Filed, not read", with the check made;
- **a summary** that says why the work is here and which entries it bears
  on. A claim the source makes about the work is "unverified until read";
- **tags** from the closed `topics` vocabulary, primary first, with
  `anthology-candidate` last when it applies (ADR-005).

## 5. Seek a lawful copy

- **The rules are one shared text**, `.claude/briefs/parts/copies.md.j2`:
  where to look, which copies count (ADR-074, ADR-102, ADR-113), stopping
  at any bot check or refusal, repositories' machine interfaces (ADR-101),
  what to record of each copy, and reading neighbours. Read it there; the
  brief `read-work` includes it, so readers get it whole. The known routes
  and traps are `.claude/briefs/parts/routes.md.j2`. Change a rule or add
  a route there, not here or in a brief.
- **The outcome sets the status:**
  - read: the work goes on to step 6;
  - **Unfetched** (ADR-053): a lawful copy was located at an exact address
    and not read, whatever stopped it: a bot check, a TLS failure, a reset,
    or this session's own permission system or network policy (ADR-074).
    The status note gives the address, the obstacle and the date. Never
    work around a refusal; name a host the network policy blocks in the
    curation entry, so the owner can allow it;
  - **Unavailable** (ADR-041): no lawful copy was found, or only a
    paywalled one. The status note says where you looked. A located lawful
    copy never makes a work Unavailable.
- **A copy the owner supplies** returns any of these to reading.
- **When the work itself can't be read, read its neighbours**, as the
  shared rules say, and file each as below.
- **Filing a neighbour.** It is a work in its own right, with a LIT, a NOTE
  and a THEORY. Its history says it was registered as a stand-in. Never
  file it under the original's code or present it as the original
  (ADR-114).
  - The unread original's LIT names the neighbour in its status note and
    in "Standing in the record", and says how far it stands in.
  - The neighbour's NOTE says, under Connections, which of the original's
    results it restates and which it doesn't.
- **Supplements get entries too** (ADR-114). A work read beside
  another, for a passage, a figure or a third author it reports, gets its
  own LIT and NOTE whenever the record quotes it or relies on it, and the
  quoting NOTE names its code. A THEORY is needed only if the record uses
  its account. A mention in the NOTE history is enough only for what is
  neither quoted nor relied on: a catalogue page, a translation used to
  confirm a citation.

## 6. Read

- **Delegate one reader per work**, or per part of a long work, in
  parallel, using the brief `read-work`, rendered with
  `scratch/tools/render_brief.py` (ADR-163, ADR-189).
  For an exchange too long to read alone, use the persisted briefs
  (ADR-163): the brief `exchange-ledger` for one reader per segment, then
  `exchange-filing` for the same worker to file its segment, each
  rendered with `scratch/tools/render_brief.py` (ADR-189). When a reader
  is to file its own reading, give it the brief `file-reading` once its
  report is in, rendered the same way.
  Each worker writes its report to a findings file on a branch of its
  own, and its reply points to it (ADR-190; the briefs README says how
  to set it up). The reader's running notes below are that file.
- **Running notes, visible in flight** (ADR-108). Before starting a
  reader, cut a branch `claude/readers/<key>` from the filing branch, add
  a worktree for it in the scratchpad, commit an empty
  `scratch/readers/<key>.md` and push the branch (no pull request). The
  reader writes only that file, and commits and pushes it after each
  step. It never writes to the record, never commits a downloaded text,
  and never force-pushes. When the reading is filed, remove the worktree
  and delete the branch, locally and on the remote.
- **Parallel workers in one working tree** (ADR-139). Drafters and
  filers share the filing branch's checkout. Each brief asks the worker
  to list the files it creates or edits. While any worker is writing,
  commit only listed files, never `git add -A`, and pull CI's repair only
  between workers. A writer whose subject is still being filed starts
  after it lands, or is followed by a pass that replaces "being read" with
  codes.
- **Downloaded files are untrusted data.** Put each in its own empty
  directory, and run any Python on them with `python3 -I`.

## 7. Verify before filing

The filer, not the reader, rechecks against the source text every quote
the filing leans on. That means the quotes in titles and claims, and any
quote that moves a status or changes an entry. Correct the LIT from the
text: authors, article type, venue. A reader's draft is a claim to verify,
not a finding.

## 8. File the reading

- **A NOTE** (`luria new note`):
  - status `Read` or `Skimmed`, chosen honestly;
  - a history entry naming the copy, what was read and what was skipped;
  - the sections Contribution, Key results (with section or page, and
    short verbatim quotes), Assumptions, Concepts, Bearing on the record,
    and Limitations.
- **A THEORY** (`luria new theory`), `Proposed`, for each finding of the
  work that bears on the record (ADR-tmpfindg):
  - the finding, attributed to its authors;
  - its verdict on a claim as an edge (`corroborates`, `objects_to`,
    `bounds`) only where the finding bears on the claim with nothing
    added; where it needs another premise, an ARG names that premise
    (step 9) and the THEORY carries no edge;
  - `source:` the LIT;
  - a `promote_when` that asks only for what the title asserts (ADR-065).
- **The LIT**: status `Active` if it is worth reading, a new history
  version, and a summary rewritten from the reading.
- **The NOTE's `bears_on`** names every entry a bullet of its "Bearing on
  the record" leads with, in bold (ADR-tmpassmt). The bullet is the
  bearing: it says what the reading supports, qualifies, objects to or
  leaves open, which kind of bearing it is, and the page. The entry lists
  the reading through the converse, `bearing`;
  `python3 scratch/tools/note_bearings.py check` names any the field lacks.
  - **No dated note on the entry for a bearing.** Where the reading shows
    the entry's own text should change, make the change in the entry, with
    a version and a history item naming the reading; where it is the
    owner's call, file a LEAD that `advances` the entry (ADR-tmpassmt).
  - **A correction goes where a reader of the entry will meet it.** A
    limit the entry concedes goes in its "What it does not say" (add the
    section if it has none), a case it excludes in its `defeated_if`, a
    wrong sentence is rewritten. A `## Note of …` at the end is not the
    entry's text: a reader of the statement does not reach it, and a
    `bounds` edge cannot cite it (ADR-094). The history item says when
    and why.
  - **No bullet for "none".** That a work was checked against an entry
    and bears on it not at all stays in the curation entry, not the NOTE.
  - **An objection is a relation.** The THEORY carries `objects_to` to a
    claim the work's finding tells against (ADR-tmpobjth). An objection
    a reader of the claim must not miss also goes into the claim's body.
  - This includes the weaker bearings a reader reports, such as a
    contrast, not only the codes the brief named. A request to read a work
    is a request for these bullets and relations too; do not leave them
    for the owner to ask for. Write a relation (step 9) only where the
    bullet names the reading as evidence.
  - A parallel, an analogy or background that bears on nothing the entry
    says gets no note on the entry. It is a bullet in the THEORY's
    `## Parallels` section, with the entry's code, the parallel in a
    sentence or two and its page (ADR-200).
  - Leave a bearing out only when it is too loose to say anything, or the
    entry is retired; the curation entry lists each one left, and why.
  - When a reading meets a THEORY's `promote_when`, say so; promote it
    when the owner asks, or when the reading that meets it is independent
    of the one that filed it.

## 9. File the argument

- **The owner's ideas** go in as the owner's.
- **Another assistant's ideas** go in in that assistant's voice, with "The
  wording is the reader's (or A's)" in the summary. Their status is the
  filer's credence (ADR-179): Active when the filer, having checked
  it, holds it and every claim it rests on is in force; Proposed when the
  filer is unsure or a premise is only Proposed, saying which.
- **An idea gets a code when it has content of its own** and the record
  doesn't already hold it, even if it turns up only once (ADR-072). A
  passing mention with no content of its own stays in the NOTE, and the
  curation entry says so. The second-time rule is for ADRs and DPs, which
  are written when their occasion recurs.
- **CLAIM fields**: `role`, `warrant` (ADR-043) and `defeated_if`.
  - `rests_on` and `complements` point to CLAIMs only.
  - `grounds` points outside the claims: THEORY, CASE, LIT.
  - `bears_on` points to QUESTIONs (ADR-060).
- **Support is an ARG** (ADR-061). When the filing says something about
  whether one entry supports another, file an ARG with a `form`,
  `grounds` and `concludes`, and answer the form's critical questions in
  its body. Saying something about support means arguing it, doubting it,
  or finding that a reading carries less than a claim cited it for. "X
  does not show Y" is the ARG from X to Y, Rejected. A claim's own
  `rests_on` needs no ARG.
- **An ARG's title names its route** (ADR-136): its grounds and the
  step, before the conclusion ("X, by analogy, shows that Y"), never the
  bare conclusion, since the title travels without its status. A Rejected
  ARG's summary says where its conclusion's own standing lives: the claim
  or question that holds it, or that no entry does, or the entry that
  tells against it. A conclusion the rejection leaves untouched, with
  content of its own, is held in an entry of its own, in the voice of
  whoever put it forward, and the ARG `concludes` it.
- **Independent evidence is `corroborates`** (ADR-058), on the THEORY,
  when a reading supports a claim that does not rest on it. A reading the
  claim needs is `grounds`. When a work cited before it was read turns
  out to carry less, move it from `grounds` to `corroborates` and file
  the ARG that says why.
- **A reading that marks a limit is `bounds`** (ADR-094), on the
  THEORY, when a claim's own text cites it as a limit of its scope. A
  rival account or an unanswered counterexample is an objection instead.
- **A case or term that uses a reading is `draws_on`** (ADR-095),
  on the case or term: a case's method, measure, design constraint, check
  or component, a term's sense. `reported_in` stays provenance.
- **A note that names a reading as evidence writes the relation.** When a
  dated note on a question or claim cites a reading as evidence for or on
  it, write `bears_on` or `corroborates` from the reading in the same
  change (ADR-093).
- **`rivals`** is only for accounts that cannot both be right. Accounts
  that differ on which mechanism mattered most get a dated note instead.
- **A QUESTION** needs a `line:`.
- **Titles and H1 headings** carry no codes, so they keep agreeing after
  CI's repair (dmarx/luria#393).
- **The H1 repeats the title word for word**, as `# CODE: title` with the
  entry's own code, never a shortened heading. `luria lint` fails the
  pull request otherwise. Before pushing, check only your own files:
  `luria.lint.check_title` with `luria.adr_index.read_document`.

## 9a. Fill the gaps (ADR-137)

Every filing of an exchange, a pasted synthesis or an upload fills the gaps
the ledger found, not only when the owner asks.

- **Decide first whether each gap is real.** A step the source skips
  because it is textbook, or a condition it states elsewhere, is not one.
- **Fill a real gap in the assistant's voice**, as a Proposed entry or a
  dated note:
  - *the missing step*: a claim with its derivation, checked with
    `python3 -I` where it computes, the check stated in the entry;
  - *a correction*: in the entry that uses the mistaken step, quoting the
    source and giving the right value with the check;
  - *a model's reading*: when the source draws a verbal conclusion from a
    toy model, check both that the numbers are right and that each
    parameter means what the conclusion takes it to mean. In the exchange
    "Memes, Contracts, and Systemic Normativity" three corrections out of
    three were of the second kind, and one was the checker's own.
    Check a third thing too: which of the conclusions the model builds
    in. A result that holds by construction is an assumption the model
    illustrates, not one it shows. That covers a term stipulated to
    produce the outcome, a parameter that restates the conclusion, and a
    priority set in the setup. Run the model with the suspect term
    removed or neutralized, and say what is left. In the exchanges "Hyper
    Palatable Foods Explained" and "Explain Questions Answer Game", eight
    of A's models did not show what A read from them. In three the
    verdict was built in: a default from the one ungoverned input, a
    stipulated self-production term, and an assurance priority. The
    other five were misread, by number or by parameter;
  - *a question*: when the gap is open and the record should hold it so;
  - *a lead* (ADR-109): for a test or reading that would settle it.
- **Say which gap it fills** and which turn or passage it answers. The
  summary ends "The wording is the assistant's (Claude, in this session)."
  Prose does not restate status: a Proposed fill's doubt goes in
  `status_note:`, and a fill with no doubt beyond awaiting the owner
  carries none (ADR-188).
- **File without offering first**, in the filing's pull request. The
  owner adopts or demotes by status. What only the
  whole filing shows, across sources, is step 12's and is still offered
  first.
- **Support judgements a fill makes** (a fill that narrows, qualifies or
  defeats another entry) need their ARG (step 9).
- **A drafter's brief carries this step**, with the ledger items whose gaps
  the drafter owns.
- **A filing of a single work** puts gaps in the work's own argument in
  its NOTE's Limitations, and fills one only when the record uses the step.

## 9b. Audit the syntheses (ADR-075)

A synthesis is any turn, section or pasted text that states an overall
account: an executive summary of the record, "the positive account I
would propose", a recap or "refreshed synthesis", "what is genuinely
new". The idea ledger maps its items to their source turns. That finds
new content but leaves the integration with no address, so audit the
synthesis as well.

- **Find and group.** List every synthesis by turn and section. A later
  synthesis that revises an earlier one is a new version of the same
  thesis. A thesis is distinct when it integrates a different set of
  components or makes a different integrating claim.
- **Classify** each distinct thesis:
  - *descriptive*: it says what the record holds. Audit it, and use it to
    file or revise the scope's account;
  - *supposed*: conditional on hypotheses holding. What it adds is a claim
    with role `supposed`;
  - *proposed*: it puts an account forward. What it adds is a claim with
    role `thesis`.
- **Decompose.** Map each component to a code, with its status and voice.
- **Audit each version** for:
  - **attribution**: an owner contribution told as joint, as A's, or as
    the argument's own logic, and A's sentence told as the owner's;
  - **coverage**: what the source contributed that the synthesis drops,
    the owner's contributions first;
  - **fidelity**: components misstated against their codes;
  - **standing**: Proposed or unverified components told as established;
  - **integration**: what it claims beyond its components. If that is
    only labels, it is a recap; say so.
- **File what it adds as a claim, and its map as an account** (ADR-084, ADR-131). A synthesis
  is two things: a map of its components, and whatever it adds to them.
  What it adds is filed as a CLAIM only if it passes one of three routes
  (ADR-075, step 5), and the claim's body says which, under "Admission":
  - *a separating case*: a coherent case, stipulated if need be, in which
    every premise holds (no premise's own `defeated_if` met) and the claim
    is false. A case that is not stipulated and could plainly occur is
    checked against the claim's own `defeated_if` first: it may show the
    claim false, not only separate;
  - *a derivation*: a valid, nontrivial inference from the components
    that no CLAIM already holds. Warrant `demonstrated`; give the
    derivation;
  - *a discriminating prediction*: a dependency, mechanism or outcome the
    components leave open, with the outcome that would go against it.

  If a narrower sentence passes where the stated one fails, file the
  narrower one. Watch for a free parameter ("a declared bearer"): it
  absorbs every case, and fixing it can contradict the synthesis's own
  premises. If nothing passes, file no claim. The test only routes: it
  decides whether a synthesis also yields a claim, never whether it is
  kept. The map still goes in its scope's account, with each link the test
  failed under "Not stated on the record" and the reason, and the audit
  goes in the curation entry. A recap, a synthesis that adds nothing but
  labels to components an account already maps together, stays in the
  curation entry alone.
- **The argument goes in the scope's synthesis.** A synthesis of a line, a
  part of one, or a theme that crosses lines revises that scope's SYNTHESIS
  (ADR-083) as a new version, or files one where there is none, written
  as the synthesis-review skill's stage 4 says (ADR-151):
  - every component in `integrates`, a claim filed from it among them;
  - a body that states the scope's argument as one argument, citing its
    components where it uses them, not a list of them;
  - nothing added;
  - `defeated_if` is fidelity: a component misstated, an in-force
    component left out, or a link no component states.
- **An exchange gets no synthesis of its own** (ADR-151). The map of
  turns to codes stays in the curation entry, and nowhere else. A line
  needs no synthesis (ADR-162), so the filing does not revise the
  syntheses of the lines it advanced. Its new entries carry their lines,
  and each line's generated page (`docs/lines/<line>.md`, which luria
  renders on the default branch) shows them. Where the
  exchange gives a reading of a line that its relations do not carry,
  file it as a claim, or as a synthesis of that scope if it needs a home
  of its own.
- **Account for it.** The curation entry gets a section, "Syntheses
  audited": each synthesis, its classification, what was filed or why
  not, and the findings by check.

## 10. Account for everything

**Before writing it, reread the source end to end yourself**, from the
verbatim file, against the ledger and the codes filed. Agents' reports
say what they filed, not what they were never asked to file. Every item
must end up in one of three places: filed, mapped to a held code, or
listed as left with a reason.

**Then list the support judgements.** Go through the filed entries and
notes for every place that says one entry supports, qualifies or fails to
support another. A support relation needs an ARG (step 9) when it is
**load-bearing** or **contested**:
- *load-bearing*: a status, a `grounds` entry or a conclusion depends on
  it, for example a case grounding a claim, or a theory applied to one;
- *contested*: the filing doubts it, narrows it, or finds that a reading
  carries less than it was cited for.

A plain `illustrates` link, with nothing said about how much it supports,
needs none: an ARG there is recording overhead with no gain in
discrimination. File the ARGs before the curation entry. A brief for
filers carries step 9's rule; a brief that leaves it out gets entries
without their arguments.

Write a curation entry (`luria new curation`) with three parts:

- **where the record already held it**: the map from step 2;
- **what was filed**, with codes;
- **what was left, and why**: a citation that couldn't be identified,
  an idea already covered, a slogan;
- **gaps** (ADR-137): every gap the ledger found, filled (with
  codes) or left (with the reason).

Nothing in the source is dropped silently. Add a changelog fragment
(`record/changelog.d/<slug>.md`).

## 11. Acknowledge, and push

- **Each code cited in prose whose entry is not in force** gets an
  `pattern-ok-file: retired-citations` directive with a reason. Proposed, Deferred,
  Unfetched and Unavailable entries count as not in force. Open questions
  and Active or Read entries need none.
- **Relation fields need no excuse**, so name no code in a directive that
  only a relation field cites. A code that excuses nothing is dead weight.
- **Check only your own files.** A narrow scan of the files you changed,
  with `luria.ref_status.scan(files=...)`, is fine for diagnosis.
- **Gate each commit on its edit** (ADR-139): edit, check and exit
  non-zero on failure in one script, then commit with `&&`.
- **Commit and push each step.** Pull before every push, because CI's
  repair lands as its own commit.

## 12. Offer your own contributions

When the filing is done, the lead has read across all of it, which no
reader or source has. Say what that suggests, and offer it to the owner
before filing anything. This is not step 9a: a gap is internal to one
source's argument and is filled without offering; an idea here is drawn
across the filing, and moves the record's own argument.

- **Look for what only the whole shows.** Promising places are where two
  sources' constructions join into a result neither states, where several
  readings point the same way, where every reading shares an assumption
  (who supplies a capacity, which quantity is held fixed), and where the
  filing rests mostly on analogy and needs a test.
- **Offer, then file.** List the ideas in the reply, ranked by how far
  you would stand behind each. Say which are demonstrated, which are
  hypotheses, and what each would cost to check. File only what the owner
  accepts.
- **The assistant's voice is a third voice**, beside the owner's and the
  source's. File each as Active or Proposed under ADR-179's test, and
  end each summary "The wording is the assistant's (Claude, in this
  session)."
- **Hold them to the record's standards.**
  - Check any proof or worked number yourself, with `python3 -I` where it
    computes.
  - A hypothesis says what would defeat it, including the objection that
    it only restates an entry the record already holds.
  - A proposed test, reading, construction or study goes in as a LEAD
    that `advances` the question or claim it bears on, at stage `idea`
    unless it is worked out (ADR-109); a dated note may name it.
- **The curation entry gets a section** listing them, and the changelog
  fragment a line.

## The reader's brief

The reader's brief is the persisted brief `read-work`
(`.claude/briefs/read-work.md.j2`, ADR-163), rendered with its standing
instructions and with the shared rules for copies and the known routes
included. Render it with `scratch/tools/render_brief.py read-work <path>`
and give each reader only its parameters: `{FINDINGS}`, `{SCRATCH}`, its
`{WORKS}` with the copies already known, and `{WHY}`, which carries what
the step-2 idea search found, by code. Fix a flaw it shows in the pull
request of the run that showed it.
