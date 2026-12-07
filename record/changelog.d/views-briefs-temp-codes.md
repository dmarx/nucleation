### Fixed

- **Temporary codes left in view templates and briefs** after promotion
  are replaced by their permanent codes ([ADR-172](record/decisions.d/ADR-172.md), [ADR-175](record/decisions.d/ADR-175.md), [ADR-176](record/decisions.d/ADR-176.md),
  [ADR-168](record/decisions.d/ADR-168.md), [ADR-178](record/decisions.d/ADR-178.md) and others in eleven briefs), and promotion now
  rewrites codes in `record/views.d` and `.claude/briefs` as it does in the
  skills (`luria.yaml`'s `code.globs`).
