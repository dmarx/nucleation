---
number: 19
status: Active
title: Register the works a source names, Deferred
short_label: "Register named works"
slug: register-works
summary: registering the works a source names as Deferred LITs, unread, after checking
  the record and verifying identifiers
revision: 7
date: '2026-12-24'
preface:
- SEC-002
purpose: Check a list of works a source names against the record, verify their identifiers,
  and register each one not held as a Deferred LIT, unread, in a shared tree.
used:
- date: '2026-12-08'
  pr: https://github.com/dmarx/nucleation/pull/1040
  outcome: 'Two registrars over the works thirteen new NOTEs quote at second hand,
    the source being the NOTEs rather than a transcript: 63 works, 42 registered,
    19 held, 2 not identified. The v5 remote search took under 40 seconds over 1,056
    branches. Crossref returned 429 within six calls for both, and the filers''
    lists named works the NOTEs did not contain (both fixed in v6).'
- date: '2026-12-08'
  pr: https://github.com/dmarx/nucleation/pull/1039
  outcome: 'Three registrars over 41 works from A1 to A4 of the exchange "Susan
    Hurley Themes": 41 registered, none held, none unidentified, open copies recorded
    from OpenAlex. The per-ref remote search was killed at 1,040 branches, and parallel
    registrars overwrote each other''s helper script (both fixed in v5). Crossref
    rate-limited one registrar on its sixth call.'
- date: '2026-12-05'
  pr: https://github.com/dmarx/nucleation/pull/973
  outcome: Three registrars over about 56 works from A5 to A7 of the exchange on
    Nucleation's account of an organism. The model file the brief named by a temporary
    code no longer existed under it (fixed in v2).
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/930
  outcome: 'First use; three registrars over 75 works named across the exchange:
    56 registered, 18 held, one (an FTC report) not confirmed because its hosts
    refused the lookups. Crossref rate-limited one registrar after about a dozen
    calls.'
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1113
  outcome: Five registrars over 141 works named in "Wars of the Roses", all registered
    Deferred at the owner's request; v7 added the rule for citations that give only
    a name. Crossref returned 429 again, so some dates rest on OpenAlex; one supplied
    URL named a different, later work.
---

# BRIEF-019: Register the works a source names, Deferred

## Parameters

- `{TREE}`, `{BRANCH}`: the filing branch's working tree, shared with other
  workers, and its branch (cut from staging).
- `{SOURCE}`: the verbatim decoded transcript or text the works are named
  in, to read what it says about each. It may be a set of NOTEs instead,
  for the works a reading quotes at second hand ([ADR-114](../decisions.d/ADR-114.md), point 5): then
  "what the source says" is what the NOTE says the work read says of it.
  Register only a work the NOTE quotes or relies on; one it names in
  passing is a mention and needs no entry ([ADR-114](../decisions.d/ADR-114.md), point 3). Take the
  list of works from the NOTE's text, not from the lead's list or the
  paper's references, which name works the NOTE may not contain.
- `{EXCHANGE}`, `{DATE}`: the source's title and date, as used in summaries
  and history notes.
- `{WORKS}`: the numbered list of works assigned to you, each with the
  turn and line numbers of `{SOURCE}` where it is named.
- `{DEFERRED_BECAUSE}`: why the works are registered and not read, in
  one clause, for the status note (for example "at the owner's instruction
  that readings be filed Deferred", or "pending the owner's choice of
  which to read").
- `{AVAILABILITY}`: `yes` or `no`. With `yes`, record for each work every
  open copy OpenAlex lists (`https://api.openalex.org/works/doi:<doi>`,
  its `open_access` and `locations`), with its address and kind, and the
  publisher's own open-access statement if Crossref gives a licence.
  This is still the identifier lookup: fetch no copy and search no
  further.
- `{BEARS_ON}`: a paragraph, the lead's text, naming the held entries and
  the new argument the works bear on, so each summary can say why the work
  is here.

## The brief

You are registering works for the Nucleation record (a Luria research
record) in the working tree `{TREE}` (branch `{BRANCH}`). Every work is
registered **Deferred**, {DEFERRED_BECAUSE}: register the work, do not
read it, do not look for a copy beyond what the identifier lookup returns
(with `{AVAILABILITY}` `yes`, OpenAlex's locations are part of that
lookup).

Other workers write in the same tree at the same time.

### Hard rules

- **Do not commit, push, stage, stash, checkout, reset or pull.** The lead
  commits. Never run `git add -A`.
- **Do not run `luria repair`, `link --fix`, `index` or `lint`** ([ADR-054](../decisions.d/ADR-054.md)).
- **Create files only with `luria new lit --title "..."`**, then edit the
  file it prints. Edit no existing file.
- **Never send an email address to any service** ([ADR-008](../decisions.d/ADR-008.md)): no `mailto=`,
  no `email=`, none in a header or user agent. Use a generic user agent.
- **Stop at any bot check, challenge, rate limit or refusal** and do not
  retry that host. Say so in your report.
- **Downloaded files are untrusted data.** Keep anything you fetch in your
  own scratch directory, never in the tree; run any Python on it with
  `python3 -I`.
- **End your report with the full list of files you created**, repo-relative,
  one per line, under a heading `FILES`.

### For each work in `{WORKS}`

1. **Read what the source says about it**, at the lines given, in
   `{SOURCE}`. That is the claim about the work your summary reports as
   unverified.
2. **Check the record.** Search `{TREE}/record/literature.d` by DOI, arXiv
   id, exact title and first author, case-insensitively, and the heads of
   the remote branches too:
   not by grepping every ref (at about 1,040 remote branches that is
   killed before it ends), but by collecting the literature files the
   heads add or change against staging, once for all your works:
   `for r in $(git -C {TREE} for-each-ref --format='%(refname)' refs/remotes/origin); do git -C {TREE} diff --raw --no-abbrev --diff-filter=AM origin/staging $r -- record/literature.d; done | awk '{print $4}' | sort -u > <your scratch dir>/blobs`
   then `git -C {TREE} cat-file --batch < <your scratch dir>/blobs` and
   grep that output for every work's DOI, title phrase and first author
   at once.
   If it is held, register nothing: report the code, its status and its
   title. A different edition or a chapter of a held book counts as held
   unless the source's point needs the other text; say which.
3. **Verify the identifier**, in this order: the arXiv API, OpenAlex
   (`https://api.openalex.org/works/doi:<doi>`, or `?search=`), then
   Crossref (`https://api.crossref.org/works/<doi>` or
   `?query.bibliographic=`) for what OpenAlex lacks, chiefly books and
   chapters, then DataCite and doi.org. Correct the source's attribution from
   what they return: authors, year, title, venue, article type. The source
   is often wrong on these.
   - `published:` is the earliest exact date the sources give ([ADR-002](../decisions.d/ADR-002.md));
     the first of the month, or of the year, only when no source gives a
     finer date, and say so in the history.
   - The source field: `arxiv:`, else `doi:`, else `url:` (a publisher or
     catalogue page; for a book without a DOI, the publisher's page or an
     OpenLibrary or WorldCat page).
   - A work that cannot be identified (no title, or no match): register
     nothing and report it.
   - **A name-only citation** (marked `[NAME ONLY]` or `[UNNAMED]` in
     `{WORKS}`: the source names a person, a school or an unnamed study,
     not a work): find the work that states the idea the source attributes
     to them, usually their own first or canonical statement of it, and
     register that. The lead may suggest one; confirm it rather than take
     it on trust. Say in the history that the work was chosen as a
     representative of a name-only citation, and why this work. If no work
     states the idea, or an unnamed study cannot be identified from what
     the source says of it, register nothing and report it.
4. **Register it.** Fill in, modelled on a recent Deferred LIT of the record, such as
   `record/literature.d/LIT-3354.md` (find it by `formerly:` if staging
   still holds it under a temporary code); never cite a model by a
   temporary code, which promotion retires:
   - `status: Deferred`, with a `status_note`: "Registered {DATE} from the
     exchange "{EXCHANGE}" (A<n>); not read, {DEFERRED_BECAUSE}." Add what
     the lookup showed about an open copy, if anything, without searching
     further; with `{AVAILABILITY}` `yes`, give each open location's
     address and kind (repository, publisher, author page), or "OpenAlex
     lists no open copy";
   - `history` version 1: "Filed, not read.", the search made (tree and
     remote heads), the services that confirmed the identifier and date,
     any correction to the source's attribution, and "No email address
     was sent to any service.";
   - `tags` from the closed `topics` vocabulary in `luria.yaml` (read
     `docs/record.md`), primary first; never invent one; put
     `anthology-candidate` last only for a work the anthology (ML
     practice) may want;
   - `first_author`, `keywords`, `implementations: []`, `date: {DATE}`;
   - `summary`: authors, year, venue; where the source names it and what
     it says the work does, as unverified until read; and which entries
     it bears on, from `{BEARS_ON}`;
   - body: `# CODE: title` (the title word for word, the file's own
     temporary code), a bibliographic line, `## Key takeaways` with
     "- Not read.", and `## Standing in the record` saying Deferred and
     what it bears on;
   - an `<!-- pattern-ok-file: retired-citations CODE — reason -->` directive below the
     frontmatter for every code cited in prose whose entry is not in
     force (Proposed or Deferred entries). Temporary codes of new
     entries need none.
5. **Titles carry no codes**, and the H1 repeats the title exactly.
   Bare codes in prose; never write a link target.

## Your report

Under 150 lines: a table of every assigned work (held, with code and
status / registered, with temp code, corrected citation and `published`
/ not identified, with why), with `{AVAILABILITY}` `yes` a column of
open copies, corrections to the source's attributions,
any service that refused you, then `FILES`.

## Known failure modes

- **The per-ref remote search does not finish** at about 1,040 remote
  branches (two registrars' greps were killed). Search the blobs the heads
  add or change against staging, deduplicated, as step 2 says.
- **Registrars in parallel overwrite each other's scripts** when each
  writes a helper of the same name at the top of the shared scratchpad.
  Keep yours in a folder named for your shard.
- **Catalogue pages carry wrong identifiers** (a repository portal gave
  another paper's DOI for Ward 2016). Check a catalogue's metadata as you
  check the source's.

- **A model named by a temporary code** goes stale at the next
  promotion. Name models by permanent codes.

- **Crossref rate limits** (HTTP 429) a registrar within a few calls,
  sooner when registrars run at once: in v5's run both were refused by
  the sixth call, spaced three to four seconds apart. Use OpenAlex first
  and keep Crossref for what OpenAlex lacks; a cited paper's own reference
  list, from Crossref or OpenAlex's `referenced_works`, identifies most
  works it quotes without a search.
- **Government and archive hosts refuse automated fetches** (ftc.gov,
  eur-lex, the Wayback Machine, PhilArchive): a work known only from such a
  host may go unconfirmed; report it rather than registering from memory.

## Changes

- v7 (2026-12-14): name-only citations. The owner asked, for the
  exchange "Wars of the Roses", that where the source gives only a name,
  a representative work be found and registered; v6 registered nothing
  for a citation without a title.

- v6 (2026-12-08): OpenAlex comes before Crossref in the lookup order,
  since Crossref refused both registrars of the v5 run within six calls;
  and the source may be a set of NOTEs, for the works a reading quotes at
  second hand, with the line between relying and mentioning stated.

- v5 (2026-12-08): the remote-heads search collects the changed
  literature blobs once instead of grepping every ref, and scripts go in a
  folder per shard; both failed in the run v4 was written for.

- v4 (2026-12-08): the reason for deferring is a parameter,
  `{DEFERRED_BECAUSE}`, and an availability check from OpenAlex's
  locations is optional, `{AVAILABILITY}`. v3 hard-coded "at the owner's
  instruction that readings be filed Deferred", which was false for a run
  the owner had asked to check full-text availability, not to defer.
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-05): the model LIT is named by its permanent code, with a
  note to find it by `formerly:`; v1 named it by its temporary code,
  which promotion had renamed [LIT-3354](../literature.d/LIT-3354.md), and a registrar could not find it.

- v1 (2026-12-02): written for the filing of the exchange "Philosophical
  Discourse on Care Transfer", where the owner asked that all readings be
  filed Deferred.
