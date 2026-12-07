# .github/scripts/retired_citations.py: fail on a retired entry cited from a brief, skill or view
"""The working documents' gate on retired citations (ADR-183: a rule cited by
code must stay findable by its code; the retrospective of 2026-12-07,
recommendation 5, at the owner's word: "make it so").

luria's `retired-citations` warning already scans briefs, skills and views,
since they are in `code.globs`. But it counts every citation of an entry not
in force, Proposed ones included, across the whole record: a brief citing a
Superseded decision as its rule is one line among thousands. This gate fails
only on what a worker would act on wrongly: an entry that is Superseded,
Rejected, Retracted or Dissolved, cited without an `inactive-ok` from a
brief, a skill or a view template. A citation that is history, naming the
rule a decision replaced, is acknowledged at the site with
`<!-- inactive-ok-file: CODE — reason -->`.

Run from the repository root, after luria is installed:

    python3 .github/scripts/retired_citations.py
"""
import sys
from pathlib import PurePath

RETIRED = {"Superseded", "Rejected", "Retracted", "Dissolved"}
GATED = (".claude/briefs/", ".claude/skills/", "record/views.d/")


def failures(rows) -> list[str]:
    """One line per unacknowledged site of a retired entry in a gated file.
    `rows` is luria's `ref_status.flagged()`: (doc, unexcused sites, count)."""
    out = []
    for doc, sites, _ in rows:
        if doc.status not in RETIRED:
            continue
        for site in sites:
            if PurePath(site.path).as_posix().startswith(GATED):
                out.append(f"{doc.code} ({doc.status}) {site}")
    return sorted(out)


def main() -> None:
    from luria import ref_status

    found = failures(ref_status.flagged())
    for line in found:
        print(f"retired citation in a working document: {line}")
    if found:
        print(f"{len(found)} retired citation(s) in briefs, skills or views. "
              "Cite the rule in force, or acknowledge a historical mention "
              "with an inactive-ok directive.", file=sys.stderr)
        sys.exit(1)
    print("retired citations: none in briefs, skills or views")


if __name__ == "__main__":
    main()
