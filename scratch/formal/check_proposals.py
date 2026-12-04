# scratch/formal/check_proposals.py
"""Check a set of line-membership proposals against ADR-085 and against each
other (ADR-tmprvith): which drops the rule forbids, which members every
proposal together would leave with no line, and which lines the rule implies
that no proposal adds.

Proposals are read from a directory of text files, one per proposing line
(`<line>.txt`), one proposal per line of text:

    drop: CODE CODE ... | reason            drop <line> from each
    move OTHER: CODE ... | reason           add OTHER, then drop <line>
    add OTHER: CODE ... | reason            add OTHER
    keep: / link: / leave: ...              ignored here

It decides nothing. Usage, from the repository root:

    python3 -I scratch/formal/check_proposals.py <proposals-dir>
"""
import collections
import importlib.util
import pathlib
import re
import sys

_spec = importlib.util.spec_from_file_location(
    "adr085", pathlib.Path(__file__).with_name("adr085.py"))
adr085 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(adr085)

CODE = re.compile(r"\b[A-Z]+-(?:\d+|tmp[a-z0-9]+)\b")


def parse(directory: pathlib.Path) -> tuple[list, list]:
    """Return (drops, adds): drops as (code, line, proposer); adds as
    (code, line, proposer)."""
    drops, adds = [], []
    for f in sorted(directory.glob("*.txt")):
        proposer = f.stem
        for raw in f.read_text(encoding="utf-8").splitlines():
            head, _, rest = raw.partition(":")
            body = rest.split("|")[0]
            codes = CODE.findall(body)
            head = head.strip()
            if head == "drop":
                drops += [(c, proposer, proposer) for c in codes]
            elif head.startswith("move "):
                other = head.split()[1]
                adds += [(c, other, proposer) for c in codes]
                drops += [(c, proposer, proposer) for c in codes]
            elif head.startswith("add "):
                other = head.split()[1]
                adds += [(c, other, proposer) for c in codes]
    return drops, adds


def check(entries: dict, drops: list, adds: list) -> dict:
    forbidden = [(c, l, p) for c, l, p in drops
                 if c in entries and adr085.protected(entries, c, l)]
    after = {}
    touched = {c for c, _, _ in drops} | {c for c, _, _ in adds}
    for c in touched:
        if c not in entries:
            continue
        lines = set(adr085.as_list(entries[c].get("line")))
        lines |= {l for x, l, _ in adds if x == c}
        lines -= {l for x, l, _ in drops if x == c
                  and not adr085.protected(entries, x, l)}
        after[c] = lines
    orphans = sorted((c for c, ls in after.items() if not ls), key=adr085.sort_key)
    unknown = sorted({c for c in touched if c not in entries}, key=adr085.sort_key)
    implied = []
    for c in touched:
        if c in entries:
            miss = adr085.adr085_lines(entries, c) - after.get(c, set())
            if miss:
                implied.append((c, sorted(miss)))
    return {"forbidden": forbidden, "orphans": orphans, "unknown": unknown,
            "implied": sorted(implied, key=lambda x: adr085.sort_key(x[0]))}


def render(result: dict, drops: list, adds: list) -> str:
    by = collections.Counter(p for _, _, p in result["forbidden"])
    out = ["# Proposals checked against ADR-085", "",
           f"- Drops proposed: {len(drops)}; forbidden by ADR-085: "
           f"{len(result['forbidden'])}.",
           f"- Additions proposed: {len(adds)}.",
           f"- Members left with no line if every drop the rule allows is "
           f"made: {len(result['orphans'])}.",
           f"- Members touched missing a line the rule implies: "
           f"{len(result['implied'])}.",
           f"- Codes not found: {', '.join(result['unknown']) or 'none'}.", "",
           "## Drops forbidden by ADR-085, by proposing line", ""]
    for p, n in by.most_common():
        codes = [c for c, _, q in result["forbidden"] if q == p]
        out.append(f"- {p} ({n}): {', '.join(sorted(codes, key=adr085.sort_key))}")
    out += ["", "## Left with no line", ""]
    out += [f"- {c}" for c in result["orphans"]] or ["- None."]
    out += ["", "## Missing a line ADR-085 implies", ""]
    out += [f"- {c}: {', '.join(m)}" for c, m in result["implied"]] or ["- None."]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    drops, adds = parse(pathlib.Path(argv[0]))
    entries = adr085.load_entries()
    print(render(check(entries, drops, adds), drops, adds))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
