### Added

- 134 leads (`LEAD-tmpow001` to `LEAD-tmpow134`) for the owner's open choices that were sitting in dated notes. At the owner's turn of 2026-12-22: "we should push these up into LEADs. there may already be overlap". Readers went through the 515 notes that name the owner. 283 of them carry only the attribution sentence, and 42 put a choice made since. The rest went to existing leads where one held the choice, and to new leads where none did.
  - The new leads waiting on a ruling are `delegation: human` with a `blocked_on` line. Those that are filing work an agent may do are `delegation: agent`.
  - The study's manifest, reports and filing script are in `scratch/studies/owner-waits/`.
- `blocked_on` lines on 47 existing Open leads, naming the ruling their notes left to the owner.

### Changed

- The brief `owner-waits-to-leads` (v1) now forbids codes in titles.
