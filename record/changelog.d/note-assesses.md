### Added

- NOTE has a relation, `assesses`, to the entries its "Bearing on the record" leads a bullet with. Its converse, `assessed_in`, gives each entry the readings that assess it ([ADR-tmpassmt](record/decisions.d/ADR-tmpassmt.md)). 1,857 NOTEs were backfilled with 7,533 edges. [CLAIM-478](record/claims.d/CLAIM-478.md) is now assessed in 51 readings; its own notes named about 30. docs-check keeps the field in step with the bearing section (`scratch/tools/note_assesses.py`).

### Changed

- The file-reading brief (v5) and the read-and-file skill list the field. They no longer write a dated note on each assessed entry; the entry lists the reading through `assessed_in`. A note is written only where the reading shows the entry's text should change.
