# Docs

- [Reading list](literature/README.md) — one note per work, with its standing in this record.
- [Readings](notes/README.md) — close readings, one per work actually read.
- [Accounts](theory/README.md) — claims about what is true, each with its evidence.
- [Questions](questions/README.md), [claims](claims/README.md), [cases](cases/README.md), [terms](terms/README.md) and [arguments](arguments/README.md) — the record's own argument as it develops: what it asks, holds, grants and disclaims, the examples it uses, the words it states them in, and the inferences worth pointing at.
- [Lines of argument](https://dmarx.github.io/nucleation/#/graph/argument), [objections and replies](dialectic.md), arguments by conclusion ([on the site](https://dmarx.github.io/nucleation/#/graph/argued_for), [as a file](arguments-by-conclusion.md)), and how the [claims](https://dmarx.github.io/nucleation/#/graph/revisions) and [terms](https://dmarx.github.io/nucleation/#/graph/term-revisions) changed — the record's own argument walked as chains, and its objections read as threads across schemes: what rests on what, each objection with its replies and each reading the record denies, every argument under the claim it concludes with its undercutters beneath it, and each revision in order. The other chains are on the site only.
- [The current account](current-account.md) — the syntheses the record has admitted, line by line: what its parts add up to, with each component's own status and voice ([ADR-083](../record/decisions.d/ADR-083.md)).
- [Readings by line](readings-by-line.md) — each line's readings, derived from the entries that use them, and the readings in force that no line uses ([ADR-090](../record/decisions.d/ADR-090.md)).
- [Style guide](style-guide.md) — the record's standing rules for how entries are written, published by mantle from the decisions tagged `style` ([ADR-157](../record/decisions.d/ADR-157.md)).
- [Backlog](https://dmarx.github.io/nucleation/#/page/backlog) — the Open leads by method, most pressing first, with a page per method, on the site only ([ADR-172](../record/decisions.d/ADR-172.md)).
- [Works](works/README.md) — the manuscripts the record's argument is gathered into, each with a page generated from its members; each line of argument has a page of the same kind in `lines/`.
- [Workbench](workbench/README.md) — the working sessions on that argument, dated: what moved, and why.
- [Lines of work](https://dmarx.github.io/nucleation/#/graph/lineage) and [lines of explanation](https://dmarx.github.io/nucleation/#/graph/theory) — the relations between works and between accounts, on the site only.
- [Curation log](curation/README.md) — why things entered this record, and why they left.
- [Decisions](decisions/README.md) — choices, with their alternatives.
- [Design principles](design-principles.md) — standing values, numbered.
- [Development log](devlog/README.md) — the narrative, one book per month.
- [The record](record.md) — what this project's record is made of and where each kind of entry is filed, generated from `luria.yaml`. Read it before assuming this record can only hold decisions: schemes, journals, fragment directories and remotes are families *this* project names.

Each page listed is **generated**: `mantle publish` writes the files
`views.yaml` binds, on `main`, and the site shows the rest. Edit the
sources, never a page here. This list is not generated: it is this
project's own, kept by hand, and luria checks the codes it cites because
`luria.yaml` names it in `code.globs`. A page bound in `views.yaml` is not
listed here until someone adds it. Filing happens in `record/`, whose
`.d`-suffixed containers hold the sources
([LU-ADR-021](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-021.md)).
