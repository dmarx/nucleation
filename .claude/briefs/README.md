# Briefs

The prompts that delegated workers receive (readers, filers, writers,
checkers), kept so that they can be reused and improved, not written
afresh each time (ADR-tmphui0u). A skill says *how* a kind of work is
done. A brief is the message a worker gets for one part of that work.

## How a brief is used

- **Point the worker at the file.** The invoking message names the
  brief's path and gives only its parameters: the line, the segment, the
  working tree, the paths. Do not paste a paraphrase of a brief into a
  message. A paraphrase is a new, unreviewed version.
- **Parameters are named in the brief**, in a "Parameters" section, as
  `{NAME}`. Anything a run needs that the brief does not name is either a
  parameter to add or a sign that the brief is wrong.
- **Cite each rule by its code** where the brief carries it (ADR-tmpqtcdk),
  so that a search by code finds the brief when the rule changes.
- **Record each use** in the brief's `used:` list: the date, the pull
  request, and one line on how it went.

## How a brief changes

- **When a run shows a flaw, fix the brief in that run's pull request.**
  Bump its `version`, say under "Changes" what changed and why, and add
  the failure to "Known failure modes". Fixing the brief is the point.
  The next run should not repeat what this one got wrong (DP-003).
- **Retire a brief by status, never by deletion.** A retired brief keeps
  its text and says what replaced it.
- **A brief that worked well is reused as it stands.** Prefer it to a new
  one, and say in the invoking message which version is used.

## The frontmatter

```yaml
name: <the file's stem>
version: <n>
status: current | retired
purpose: <one line>
used:
- date: 'YYYY-MM-DD'
  pr: <link or description>
  outcome: <one line>
```

## The briefs

| Brief | Status | For |
|---|---|---|
| `exchange-ledger.md` | current | reading one segment of a long exchange into an idea ledger |
| `exchange-filing.md` | current | filing one segment's entries, by the worker who read it |
| `summary-from-view.md` | current | writing a line's executive summary from its line view |
| `black-sheep-recheck.md` | current | re-checking a summary's black-sheep section under the corrected test |
| `cross-line-compile.md` | current | compiling a set of summaries' membership and link proposals into one table for the owner |
| `exec-promote.md` | current | promoting a workshop summary to an EXEC entry, refreshed against the current view |
| `manuscript-outline.md` | current | drafting a manuscript's outline for the owner to workshop before any prose (write-manuscript step 2a) |
| `motivating-draft-audit.md` | current | auditing one chunk of a manuscript's motivating draft against the record and the outline (write-manuscript step 2) |
| `register-works.md` | current | registering the works a source names as Deferred LITs, unread, after checking the record and verifying identifiers |
| `expected-readings.md` | current | filing, from prior knowledge and unread, the accounts the record expects from registered works, marked as expected |
| `provenance-repair.md` | current | adding missing `grounds` and `corroborates` edges so claims credit their prior literature |
| `membership-sweep.md` | current | applying ADR-tmpwc5v5 (a citation is membership) to one work's manuscript: members added (claims filed for it included), mispairings noted, a curation entry |
| `promotion-look.md` | current | reading one shard of a promotion review (ADR-tmp0ao99): a verdict, promote or leave, on each Proposed entry a manuscript cites |
| `restatement-proposals.md` | current | drafting rewordings, for the owner to choose, of entries a note found overstated |
| `owner-choice-lean.md` | current | inferring from the record's neighbourhood which of a set of alternatives the owner's views favour |
| `summary-polish.md` | retired | polishing summary drafts against their synthesis (replaced by `summary-from-view.md`) |

The reader's brief for a single work stays in the read-and-file skill,
under "The reader's brief". It is part of that skill's steps.
