### Changed

- The record runs on luria 3.0.0 and on mantle at its main after dmarx/mantle#94, in the Docs, Promote and Pages workflows (they were on luria 2.5.1 and mantle 38a5a7f0).
- `luria upgrade publication` moved the 24 pages luria 2.x wrote into `views.yaml`: 17 scheme indexes, the briefs index, the passages index, the argument outline, and the curation, devlog and workbench books. mantle writes them now, and luria.yaml no longer asks luria for them.
- The README's `site` line is plain prose, no longer a region luria filled.

### Removed

- The three 2.x status reports in `docs/reports/`. Pending decisions is lint's line and the backlog's queries; the other two reports are lint's rows.
- Sixteen value pages under `docs/leads/priority/` and `docs/syntheses/{admission,role,route,warrant}/`. They described fields LEAD and SYNTHESIS no longer have, and nothing had written them or linked to them since 2026-12-19.
