<!-- inactive-ok-file: CLAIM-671 — Proposed; a black sheep the transient-support test found -->
### Added

- **A generated line view as the map of a line**, proposed in
  [ADR-tmprvith](record/decisions.d/ADR-tmprvith.md). For one line it shows:
  - members and their standing;
  - open questions and the answers offered;
  - load-bearing members and promotion candidates;
  - members derived but not yet adopted;
  - the readings the line argues from;
  - possible black sheep;
  - every member, with its relations and other lines.

  Under the proposal, an executive summary is written from the view and
  carries a "Black sheep" section, whose proposals become line and
  relation fixes. A line no longer needs a synthesis.

  Two tests are in `scratch/line-views/`: summaries of readiness (a dense
  line) and of transient-support (a sparse one), each written from the
  view alone. Both reconstructed the line's argument. On readiness, about
  70 of the line's 155 members turned out to tell other lines' stories.
  On transient-support, most unlinked members belonged and one did not
  ([CLAIM-671](record/claims.d/CLAIM-671.md)).

### Changed

- **[ADR-tmprvith](record/decisions.d/ADR-tmprvith.md) adopted** (the owner, 2026-12-02). EXEC's `summarizes`
  is now optional. [ADR-156](record/decisions.d/ADR-156.md), [ADR-083](record/decisions.d/ADR-083.md), [ADR-078](record/decisions.d/ADR-078.md) and [ADR-151](record/decisions.d/ADR-151.md) carry history
  notes saying where it amends them. The read-and-file and
  synthesis-review skills no longer ask for a line account.
