### Added

- Lines of inquiry are documents: one LINE per line, in `record/lines.d`,
  saying what the line asks, what it leaves to its neighbours, where it
  stands, and where to read more ([ADR-tmpwpxez](record/decisions.d/ADR-tmpwpxez.md)). The `lines` vocabulary is
  read off them; entries keep their `line` values unchanged.

### Changed

- The briefs `black-sheep-recheck`, `exec-promote`, `summary-from-view`
  and `exchange-ledger`, and the skills `synthesis-review` and `run-lead`,
  find a line's label and blurb in its LINE document, not luria.yaml.
