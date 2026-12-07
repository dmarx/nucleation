### Added

- **A claim of the record's own can deny a reading** ([ADR-175](record/decisions.d/ADR-175.md)): a new
  relation `denies`, CLAIM to THEORY, with converse `denied_by`, and two
  patterns that put a denying claim in the `dialectic` thread of claims
  grounded in or corroborated by the denied reading. First application:
  [CLAIM-1860](record/claims.d/CLAIM-1860.md), alignment's lasting part is not loading values into one
  system before it exists, denies [THEORY-2398](record/theory.d/THEORY-2398.md) (Bostrom's control problem).
