### Fixed

- **Temporary codes left in view templates and briefs** after promotion
  are replaced by their permanent codes (ADR-172, ADR-175, ADR-176,
  ADR-168, ADR-178 and others in eleven briefs), and promotion now
  rewrites codes in `record/views.d` and `.claude/briefs` as it does in the
  skills (`luria.yaml`'s `code.globs`).
