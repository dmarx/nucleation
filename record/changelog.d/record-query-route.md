### Added

- The repository registers mantle's record server for Claude Code, and [QUERYING.md](QUERYING.md) says which tool answers which question. It also covers agents that can't reach the site: they can download the Pages build and query that ([ADR-tmpq7m2k](record/decisions.d/ADR-tmpq7m2k.md)).

### Changed

- Checking whether an idea is already held uses the site's search and links, not grep alone, in the `read-and-file` and `run-lead` skills, [BRIEF-004](record/briefs.d/BRIEF-004.md) and [BRIEF-017](record/briefs.d/BRIEF-017.md).
- The Pages build stays downloadable for seven days instead of one.
