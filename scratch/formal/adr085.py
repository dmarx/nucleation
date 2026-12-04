# scratch/formal/adr085.py
"""The record's entries as frontmatter, and ADR-085's rule for the lines an
entry carries: the helpers check_proposals.py needs.

Kept from scratch/formal/line_view.py when that script was retired: the map
of a line is now luria's view, docs/lines/<line>.md (ADR-tmpuvwt9), which
reads relations from either side. This reads only what each file states.
"""
import pathlib
import re

import yaml

ROOT = pathlib.Path(".")
ORDER = ("CLAIM", "QUESTION", "TERM", "CASE", "ARG", "DISTINCTION", "LEAD",
         "THEORY")


def scheme(code: str) -> str:
    return code.split("-")[0]


def sort_key(code: str) -> tuple:
    s, _, n = code.partition("-")
    rank = ORDER.index(s) if s in ORDER else len(ORDER)
    return (rank, s, int(n) if n.isdigit() else 10**9, n)


def as_list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def load_entries(root: pathlib.Path = ROOT) -> dict[str, dict]:
    """Every entry's frontmatter, by code."""
    entries = {}
    for path in (root / "record").glob("*.d/*.md"):
        if not re.fullmatch(r"[A-Z]+-(\d+|tmp[a-z0-9]+)", path.stem):
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm = yaml.safe_load(text.split("---", 2)[1]) or {}
        entries[path.stem] = fm
    return entries


ADR085_FIELDS = ("answers", "objects_to", "bears_on")
ADR085_EXCEPTIONS = {"CLAIM-534"}   # ADR-085: a boundary filed as bears_on


def adr085_lines(entries: dict, code: str) -> set[str]:
    """The lines ADR-085 says an entry carries: the first line of each entry
    it answers, objects to or bears on, and of each question it refines
    (question to question only). One step; dependency (rests_on, grounds,
    uses) and complements add none."""
    if code in ADR085_EXCEPTIONS:
        return set()
    fm = entries.get(code, {})
    targets = [x for f in ADR085_FIELDS for x in as_list(fm.get(f))]
    if scheme(code) == "QUESTION":
        targets += [x for x in as_list(fm.get("refines"))
                    if scheme(x) == "QUESTION"]
    lines = set()
    for x in targets:
        first = as_list(entries.get(x, {}).get("line"))[:1]
        lines.update(first)
    return lines


def protected(entries: dict, code: str, line: str) -> bool:
    """Whether ADR-085 keeps `line` on `code`, so it may not be dropped."""
    return line in adr085_lines(entries, code)
