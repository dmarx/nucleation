### Added

- A reading's bearings are a relation. `bears_on`, which reached only questions, now reaches from NOTE to every entry its "Bearing on the record" leads a bullet with. Its converse, `bearing`, gives each entry the readings that bear on it ([ADR-tmpassmt](record/decisions.d/ADR-tmpassmt.md)). 1,857 NOTEs were backfilled with 7,533 edges. [CLAIM-478](record/claims.d/CLAIM-478.md) now has 51 readings bearing on it; its own notes named about 30. docs-check keeps the field in step with the bearing section (`scratch/tools/note_bearings.py`).

### Changed

- The file-reading brief (v7) and the read-and-file skill list the field. They no longer write a dated note on an entry a reading bears on. Where the reading shows the entry's text should change, the filer makes the change, or files a LEAD where it is the owner's call. A bearing of "none" gets no bullet.
