# scratch/tools/promotion_consequences.py: what a proposed promotion would trip in lint
"""Which of lint's failing patterns a set of promotions would trip, checked
before a push rather than by CI (the promotion-review skill, steps 3 and 4;
the retrospective of 2026-12-07, recommendation 1).

Give it the repository root and a file of the codes to promote, one per
line (blank lines and `#` comments ignored):

    python3 -I scratch/tools/promotion_consequences.py . promote.txt

It prints one line per finding and exits 1 if there is any:

- `inverted_premise`: a CLAIM to promote rests on a CLAIM that stays Proposed;
- `inverted_ground`: a CLAIM to promote is grounded on a THEORY that stays
  Proposed;
- `answered_but_open` / `answered_but_open_reading`: a CLAIM or THEORY to
  promote answers a QUESTION that is Open (ADR-049: set it Answered, or
  split it, in the same change).

Run it on every compile of a review, and again before each push that
changes statuses. It mirrors the patterns in `luria.yaml` and decides
nothing about whether an entry should be promoted.
"""
import sys
from pathlib import Path

import fire
import yaml


def _as_list(v) -> list[str]:
    if v is None:
        return []
    return [str(x) for x in (v if isinstance(v, list) else [v])]


def _load(root: Path) -> tuple[dict[str, dict], dict[str, str]]:
    meta, alias = {}, {}
    for p in root.glob("record/*.d/**/*.md"):
        t = p.read_text(errors="ignore")
        if not t.startswith("---"):
            continue
        try:
            m = yaml.safe_load(t[4:t.index("\n---\n", 4)]) or {}
        except (ValueError, yaml.YAMLError):
            continue
        meta[p.stem] = m
        for old in _as_list(m.get("formerly")):
            alias[old] = p.stem
    return meta, alias


def consequences(root: Path, codes: list[str]) -> list[tuple[str, str, str]]:
    """(pattern, entry to promote, the entry it trips on), in input order."""
    meta, alias = _load(Path(root))
    norm = lambda c: alias.get(c, c)  # noqa: E731
    promoted = {norm(c) for c in codes}

    def status(c: str) -> str:
        return "Active" if c in promoted else str(meta.get(c, {}).get("status", ""))

    out = []
    for c in (norm(x) for x in codes):
        m, kind = meta.get(c, {}), c.split("-")[0]
        if kind == "CLAIM":
            out += [("inverted_premise", c, x) for x in map(norm, _as_list(m.get("rests_on")))
                    if x.startswith("CLAIM-") and status(x) == "Proposed"]
            out += [("inverted_ground", c, x) for x in map(norm, _as_list(m.get("grounds")))
                    if x.startswith("THEORY-") and status(x) == "Proposed"]
        if kind in ("CLAIM", "THEORY"):
            name = "answered_but_open" if kind == "CLAIM" else "answered_but_open_reading"
            out += [(name, c, q) for q in map(norm, _as_list(m.get("answers")))
                    if status(q) == "Open"]
    return out


def main(root: str, codes_file: str) -> None:
    codes = [ln.split("#")[0].strip() for ln in Path(codes_file).read_text().splitlines()]
    found = consequences(Path(root), [c for c in codes if c])
    for pattern, entry, target in found:
        print(f"{pattern}: {entry} -> {target}")
    print(f"{len(found)} finding(s)", file=sys.stderr)
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    fire.Fire(main)
