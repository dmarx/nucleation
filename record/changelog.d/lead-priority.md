### Changed

- **A lead's tier is now `urgency`** ([ADR-tmpd32ny](record/decisions.d/ADR-tmpd32ny.md)): the field formerly
  called `priority` (high, medium, low) is renamed on every lead, with its
  vocabulary `lead-urgencies`. `priority` becomes a number from 0 to 100,
  lower sooner, read as 50 when unset. It is declared and checked once
  luria supports typed fields.

### Added

- **The backlog** ([ADR-tmpd32ny](record/decisions.d/ADR-tmpd32ny.md)): a page per lead method, listing the Open
  leads most pressing first, and a front page with the ten most pressing of
  each method.
