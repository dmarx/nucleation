### Changed

- The record runs luria 3.2.0 (the docs workflow's actions and installs,
  and the luria the site is exported with).
- `luria.yaml` binds its text checks through bundles and roles
  (`luria upgrade check-bundles`, [LU-ADR-182](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-182.md)). 3.2.0 refuses
  `code.globs`. The four workflow files are now read for citations, so
  `pages.yml`'s citation of [ADR-193](record/decisions.d/ADR-193.md) joins the `retired-citations` report.
- Five `pattern-ok: retired-citations` directives in curation and devlog
  entries are removed. They never excused anything: a journal entry is
  never in the reference scan, so no match could start there. 3.2.0 reads
  them, since a role now names the record's sources, and `luria repair`
  pruned them.
