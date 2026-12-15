# scratch/studies/lead-tmpyndan/viz/graph.py: the record's entries and stored relations at the tip, as node and edge tables
"""Nodes: every entry in a scheme directory, with scheme, status, lines and
creation date. Edges: every code listed under a front-matter relation
(`formerly` excluded), single-valued fields such as a NOTE's `paper` included, undirected for layout and community detection.

    python3 -I scratch/studies/lead-tmpyndan/viz/graph.py record OUTDIR
"""
import csv
import re
import sys
from pathlib import Path

import yaml

CODE = re.compile(r"^[A-Z]+-(?:\d+|tmp[a-z0-9]{5})$")
SKIP = {"formerly", "number", "title", "tags", "line", "status"}


def front(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    try:
        return yaml.safe_load(text[4:text.find("\n---\n", 4)]) or {}
    except yaml.YAMLError:
        return {}


def build(record: Path):
    nodes, edges = {}, set()
    for p in record.glob("*.d/**/*.md"):
        stem = p.stem
        if not CODE.match(stem):
            continue
        fm = front(p.read_text(encoding="utf-8", errors="ignore"))
        lines = fm.get("line") or []
        nodes[stem] = {
            "id": stem, "scheme": stem.split("-")[0], "status": fm.get("status", ""),
            "title": str(fm.get("title", ""))[:120],
            "line": ";".join(lines if isinstance(lines, list) else [lines]),
            "created": str(fm.get("date", ""))[:10],
        }
        for k, v in fm.items():
            if k in SKIP:
                continue
            for c in (v if isinstance(v, list) else [v]):
                if isinstance(c, str) and CODE.match(c) and c != stem:
                    edges.add((min(stem, c), max(stem, c), k))
    edges = {e for e in edges if e[0] in nodes and e[1] in nodes}
    return list(nodes.values()), sorted(edges)


def main(record: str = "record", out: str = ".") -> None:
    nodes, edges = build(Path(record))
    o = Path(out)
    with open(o / "nodes.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(nodes[0]))
        w.writeheader()
        w.writerows(nodes)
    with open(o / "edges.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["a", "b", "relation"])
        w.writerows(edges)
    print(f"{len(nodes)} nodes, {len(edges)} edges")


if __name__ == "__main__":
    main(*sys.argv[1:])
