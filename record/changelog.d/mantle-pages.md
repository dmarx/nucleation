### Changed

- The record's site is built by mantle and deployed by the Pages workflow; Quartz is retired ([ADR-tmpfs3qv](record/decisions.d/ADR-tmpfs3qv.md)). The site keeps its address and its two-hour cadence ([ADR-081](record/decisions.d/ADR-081.md)).

### Removed

- The demonstration workflow `mantle-site.yml`, and `site.social_cards`, which only Quartz read.
