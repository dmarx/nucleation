### Changed

- **A lead's tier is now `urgency`** ([ADR-tmpd32ny](record/decisions.d/ADR-tmpd32ny.md)): the field formerly
  called `priority` (high, medium, low) is renamed on every lead, with its
  vocabulary `lead-urgencies`. `priority` becomes a number from 0 to 100,
  lower sooner, read as 50 when unset, and checked by the lint (luria
  1.17). The leads of A's research shortlist of 2026-12-04 are seeded from
  10 to 30.

### Added

- **The backlog** ([ADR-tmpd32ny](record/decisions.d/ADR-tmpd32ny.md)): a page per lead method, listing the Open
  leads most pressing first, and a front page with the ten most pressing of
  each method.
- **A lead's delegation** ([ADR-tmpgofzs](record/decisions.d/ADR-tmpgofzs.md)): `agent` when an LLM agent could
  carry it out alone, `human` when a step needs a person. The backlog's
  front page opens with the most pressing leads an agent could do alone.
