### Fixed

- **Supersession reads both ways on every scheme.** `superseded_by` now
  declares its converse on all sixteen schemes. Before, only five did. An
  entry's page now lists what it supersedes on LIT, NOTE, THEORY, ADR, DP,
  QUESTION, CASE, ARG, LEAD, POSTMORTEM and RETRO as well. Nothing stored
  changes: the new `supersedes` fields are derived.
- **A question lists the accounts and summaries that bear on it.**
  SYNTHESIS and EXEC now declare `bears_on` with its converse `bearing`, as
  CLAIM, THEORY, CASE and DISTINCTION do.

### Added

- `lint.divergent_relations` is on, with `supports` acknowledged: it is one
  derived field read off two primary relations. The check reports a field
  declared as different relations on different schemes (luria #424). It
  takes effect when the record's pinned luria includes it, and is ignored
  until then.
