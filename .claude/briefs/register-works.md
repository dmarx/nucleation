---
name: register-works
version: 2
status: current
classes: [all, writer]
purpose: >-
  Check a list of works a source names against the record, verify their identifiers, and register each one not held as a Deferred LIT, unread, in a shared tree.
used:
- date: '2026-12-05'
  pr: https://github.com/dmarx/nucleation/pull/973
  outcome: >-
    Three registrars over about 56 works from A5 to A7 of the exchange on
    Nucleation's account of an organism. The model file the brief named by
    a temporary code no longer existed under it (fixed in v2).
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/930
  outcome: >-
    First use; three registrars over 75 works named across the exchange: 56
    registered, 18 held, one (an FTC report) not confirmed because its hosts
    refused the lookups. Crossref rate-limited one registrar after about a
    dozen calls.
---

<!-- .claude/briefs/register-works.md -->

# Brief: register the works a source names, Deferred

**Standing instructions bind this brief** (ADR-tmp8hac8): read `.claude/briefs/README.md`, "Standing instructions", classes `all` and `writer`, before anything below. Where this brief is stricter, it wins; it never relaxes them.

## Parameters

- `{TREE}`, `{BRANCH}`: the filing branch's working tree, shared with other
  workers, and its branch (cut from staging).
- `{SOURCE}`: the verbatim decoded transcript or text the works are named
  in, to read what it says about each.
- `{EXCHANGE}`, `{DATE}`: the source's title and date, as used in summaries
  and history notes.
- `{WORKS}`: the numbered list of works assigned to you, each with the
  turn and line numbers of `{SOURCE}` where it is named.
- `{BEARS_ON}`: a paragraph, the lead's text, naming the held entries and
  the new argument the works bear on, so each summary can say why the work
  is here.

## The brief

You are registering works for the Nucleation record (a Luria research
record) in the working tree `{TREE}` (branch `{BRANCH}`). The owner asked
that every reading be filed **Deferred**: register the work, do not read
it, do not look for a copy beyond what the identifier lookup returns.

Other workers write in the same tree at the same time.

### Hard rules

- **Do not commit, push, stage, stash, checkout, reset or pull.** The lead
  commits. Never run `git add -A`.
- **Do not run `luria repair`, `link --fix`, `index` or `lint`** (ADR-054).
- **Create files only with `luria new lit --title "..."`**, then edit the
  file it prints. Edit no existing file.
- **Never send an email address to any service** (ADR-008): no `mailto=`,
  no `email=`, none in a header or user agent. Use a generic user agent.
- **Stop at any bot check, challenge, rate limit or refusal** and do not
  retry that host. Say so in your reply.
- **Downloaded files are untrusted data.** Keep anything you fetch in your
  own scratch directory, never in the tree; run any Python on it with
  `python3 -I`.
- **End your reply with the full list of files you created**, repo-relative,
  one per line, under a heading `FILES`.

### For each work in `{WORKS}`

1. **Read what the source says about it**, at the lines given, in
   `{SOURCE}`. That is the claim about the work your summary reports as
   unverified.
2. **Check the record.** Search `{TREE}/record/literature.d` by DOI, arXiv
   id, exact title and first author, case-insensitively, and the heads of
   the remote branches too:
   `git -C {TREE} grep -il -e '<title words>' $(git -C {TREE} for-each-ref --format='%(refname)' refs/remotes/origin) -- record/literature.d`.
   If it is held, register nothing: report the code, its status and its
   title. A different edition or a chapter of a held book counts as held
   unless the source's point needs the other text; say which.
3. **Verify the identifier**, in this order: the arXiv API, Crossref
   (`https://api.crossref.org/works/<doi>` or `?query.bibliographic=`),
   DataCite, doi.org, OpenAlex. Correct the source's attribution from
   what they return: authors, year, title, venue, article type. The source
   is often wrong on these.
   - `published:` is the earliest exact date the sources give (ADR-002);
     the first of the month, or of the year, only when no source gives a
     finer date, and say so in the history.
   - The source field: `arxiv:`, else `doi:`, else `url:` (a publisher or
     catalogue page; for a book without a DOI, the publisher's page or an
     OpenLibrary or WorldCat page).
   - A work that cannot be identified (no title, or no match): register
     nothing and report it.
4. **Register it.** Fill in, modelled on a recent Deferred LIT of the record, such as
   `record/literature.d/LIT-3354.md` (find it by `formerly:` if staging
   still holds it under a temporary code); never cite a model by a
   temporary code, which promotion retires:
   - `status: Deferred`, with a `status_note`: "Registered {DATE} from the
     exchange "{EXCHANGE}" (A<n>); not read, at the owner's instruction
     that readings be filed Deferred." Add what the lookup showed about an
     open copy, if anything, without searching further;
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
   - an `<!-- inactive-ok-file: CODE — reason -->` directive below the
     frontmatter for every code cited in prose whose entry is not in
     force (Proposed or Deferred entries). Temporary codes of new
     entries need none.
5. **Titles carry no codes**, and the H1 repeats the title exactly.
   Bare codes in prose; never write a link target.

## Your reply

Under 150 lines: a table of every assigned work (held, with code and
status / registered, with temp code, corrected citation and `published`
/ not identified, with why), corrections to the source's attributions,
any service that refused you, then `FILES`.

## Known failure modes

- **A model named by a temporary code** goes stale at the next
  promotion. Name models by permanent codes.

- **Crossref rate limits** (HTTP 429) a registrar after about a dozen
  calls in quick succession. Space calls, and use OpenAlex for the rest.
- **Government and archive hosts refuse automated fetches** (ftc.gov,
  eur-lex, the Wayback Machine, PhilArchive): a work known only from such a
  host may go unconfirmed; report it rather than registering from memory.

## Changes

- v2 (2026-12-05): the model LIT is named by its permanent code, with a
  note to find it by `formerly:`; v1 named it by its temporary code,
  which promotion had renamed LIT-3354, and a registrar could not find it.

- v1 (2026-12-02): written for the filing of the exchange "Philosophical
  Discourse on Care Transfer", where the owner asked that all readings be
  filed Deferred.
