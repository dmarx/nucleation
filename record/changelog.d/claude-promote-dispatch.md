### Fixed

- Promote no longer runs the follow-up to a promotion itself. GitHub runs
  a workflow as it stood when the run began, so its concretize and publish
  steps ran the pins main had before the merge, and the promotion of
  2026-12-27, which moved those pins, failed after its push. Promote now
  lints the merged tree with the luria that tree's Docs workflow pins,
  pushes, and starts Docs on main, which concretizes, publishes, lints and
  merges main back into staging with the promoted pins ([ADR-116](record/decisions.d/ADR-116.md), version 3).
  Pages listens for Docs alone.
