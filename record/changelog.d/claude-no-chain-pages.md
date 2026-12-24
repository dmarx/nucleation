### Removed

- The markdown copies of the five chains and of the arguments-by-conclusion
  outline are gone from `docs/`. They had not changed since 2026-12-23
  ([ADR-207](record/decisions.d/ADR-207.md)). The site's views of them are unchanged: mantle builds them from
  luria.yaml's chain and pattern declarations, which stay ([ADR-tmpqpazl](record/decisions.d/ADR-tmpqpazl.md)).

### Changed

- CI runs luria 2.5.0. A chain may now name no `output:`, and none of the
  record's does.
- The map template and the executive summaries point to the site's argument
  view for a line's chains of support.
