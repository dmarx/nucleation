### Changed

- Before a sweep takes a note off an entry, the note's content is checked against the whole entry. What the entry's prose should state is folded into that prose. The reading's bullet keeps the note's caution. Prose elsewhere that points at the note is repointed ([ADR-tmpupk01](record/decisions.d/ADR-tmpupk01.md), point 5; `upkeep-notes-sweep` brief v2).

### Fixed

- The 515 notes the first upkeep sweep took off were reviewed one by one:
  - 8 were folded into their entries' prose;
  - 2 were restored;
  - 28 bullets or reading sections were amended;
  - 2 copied status reasons were corrected.

  Prose that pointed at the removed notes was repointed at where their content is now.

### Added

- [LEAD-tmpcsplt](record/leads.d/LEAD-tmpcsplt.md): split the CASE scheme, with observations of the world as a scheme of their own (dmarx/nucleation#1138).
