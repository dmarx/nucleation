### Changed

- On luria 2.3.0. The status keys luria now refuses (`active`, `also_citable`, `retires_on`, 37 in all) are gone from luria.yaml. The record already declared what they meant, as status groups and successor rules, when it moved to 2.2.0. Findings, reports and views read those declarations, not the keys.
- The `lines` vocabulary declares only its `source` and `alert`. The LINE scheme's title and blurb describe it, so a line's description lives in one place ([ADR-tmpwpxez](record/decisions.d/ADR-tmpwpxez.md)).
