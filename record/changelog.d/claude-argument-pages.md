### Changed

- The argument pages — each line's and each work's map, the works index,
  readings by line, the current account, and objections and replies — are
  written by mantle from passages and SQL, at the same paths, and shown on
  the site as pages (`#/page/line/<line>` and so on). luria renders no view
  of this record any more ([ADR-tmp0zbab](record/decisions.d/ADR-tmp0zbab.md)).

### Fixed

- The maps' reliance counts are real: luria's render said "0 rest on it"
  of every entry, because the record declares no `reliance:`.
