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

- `lint.divergent_relations` is on (luria 1.19). It reports a reference
  field declared as different relations on different schemes. `supports`
  is acknowledged for its two converses, `grounds` and `rests_on`: it is
  one derived field read off two primary relations. A third converse on
  it would still be reported.
