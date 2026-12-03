### Added

- **Persisted briefs** ([ADR-163](record/decisions.d/ADR-163.md), at the owner's word). The prompts
  given to delegated workers now live in `.claude/briefs/`, each with:
  - a version and a status;
  - the runs it was used in, with their outcomes;
  - its parameters;
  - its known failure modes;
  - its changes.

  There are five so far: the exchange segment ledger, the segment filing,
  the summary from a line view (version 2, with the corrected black-sheep
  test), the black-sheep recheck, and the retired summary polish.
