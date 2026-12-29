# scratch/tools/short_labels.py
"""Give documents the short label a graph node shows (`short_label`).

    python3 scratch/tools/short_labels.py missing [SCHEME ...]
    python3 scratch/tools/short_labels.py sheet CODES_FILE > sheet.md
    python3 scratch/tools/short_labels.py check LABELS.tsv
    python3 scratch/tools/short_labels.py apply LABELS.tsv

A labels file has one `CODE<tab>label` per line. `sheet` prints what a worker
needs to name each document, `check` changes nothing, and `apply` writes the
labels into the frontmatter once `check` finds no problem. `--replace` lets a
file change labels already there. Run it from the repository root.

Carried over from the anthology (its src/scripts/labels/), where the links of a
document are a fixed list of fields. Here they are any field that holds codes.
"""
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import fire
import yaml

MOST = 24  # mantle cuts a longer one (`graph.label_length`)
DERIVED = "NOTE"  # takes its paper's label (luria.yaml)
UNLABELLED = (DERIVED, "LINE", "WORK")  # no `short_label` of their own to write
# This record's own kinds only: `EAGLE-2` is a model.
KINDS = ("LIT", "NOTE", "THEORY", "ADR", "DP", "QUESTION", "CLAIM", "CASE", "TERM", "ARG", "LEAD",
         "DISTINCTION", "POSTMORTEM", "RETRO", "SYNTHESIS", "LINE", "WORK", "EXEC", "SEC", "BRIEF")
CODE = re.compile(rf"(?<![\w-])(?:{'|'.join(KINDS)})-(?:tmp\w+|\d+)\b")
NOT_LINKS = ("line", "works", "formerly")  # views.yaml `graph.hide_relations`
STATEMENT, SUMMARY = 600, 250  # characters: beside a statement, a summary is mostly provenance
WORK = 350  # and of a work's summary: its title and author say most of it
NEIGHBOUR = 110  # characters of a linked document's title
MOST_LINKS = 10  # what the graph draws (`graph.max_nodes`)


@dataclass(frozen=True)
class Doc:
    code: str
    path: Path
    meta: dict

    @property
    def scheme(self) -> str:
        return self.code.split("-")[0]

    @property
    def label(self) -> str:
        return str(self.meta.get("short_label") or "")

    @property
    def shown(self) -> str:
        return f"{self.code} [{self.label}]" if self.label else self.code


def load(root: Path) -> dict[str, Doc]:
    docs = {}
    for path in sorted(root.glob("record/*.d/*.md")):
        if CODE.fullmatch(path.stem):
            head = path.read_text(encoding="utf-8").split("\n---\n", 1)[0].removeprefix("---\n")
            docs[path.stem] = Doc(path.stem, path, yaml.load(head, yaml.CSafeLoader) or {})
    return docs


def problems(rows: list[tuple[str, str]], docs: dict[str, Doc], replace: bool = False) -> list[tuple[str, str]]:
    """(code, what is wrong) for each row that can't be written; one per row."""
    named = {code for code, _ in rows}
    taken = {(d.scheme, d.label.casefold()): d.code for d in docs.values() if d.label and d.code not in named}
    found, seen = [], set()
    for code, label in rows:
        doc = docs.get(code)
        key = (code.split("-")[0], label.casefold())
        if doc is None:
            wrong = "no such document"
        elif code in seen:
            wrong = "listed twice"
        elif doc.scheme == DERIVED:
            wrong = "a close reading takes its paper's label"
        elif doc.label and doc.label != label and not replace:
            wrong = f"already labelled {doc.label!r}"
        elif not label.strip():
            wrong = "empty"
        elif len(label) > MOST:
            wrong = f"{len(label)} characters, {MOST} at most: {label!r}"
        elif CODE.search(label):
            wrong = f"names a code: {label!r}"
        elif label.endswith("."):
            wrong = f"ends in a full stop: {label!r}"
        elif key in taken:
            wrong = f"{label!r} is {taken[key]}'s"
        else:
            wrong = ""
        seen.add(code)
        if wrong:
            found.append((code, wrong))
        else:
            taken[key] = code
    return found


def write(rows: list[tuple[str, str]], docs: dict[str, Doc]) -> None:
    """Put each label on the line after its document's title."""
    for code, label in rows:
        path = docs[code].path
        head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
        lines = [line for line in head.split("\n") if not line.startswith("short_label:")]
        at = next(i for i, line in enumerate(lines) if line.startswith("title:")) + 1
        while at < len(lines) and lines[at].startswith(" "):
            at += 1
        # A JSON string is a YAML one, so no label needs its own quoting.
        lines.insert(at, f"short_label: {json.dumps(label, ensure_ascii=False)}")
        path.write_text("\n".join(lines) + "\n---\n" + body, encoding="utf-8")


def _links(doc: Doc):
    for relation, value in doc.meta.items():
        if relation not in NOT_LINKS:
            for code in value if isinstance(value, list) else [value]:
                if isinstance(code, str) and CODE.fullmatch(code) and code != doc.code:
                    yield relation, code


def _short(text, most: int) -> str:
    text = " ".join(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", str(text or "")).split())
    return text if len(text) <= most else text[:most].rsplit(" ", 1)[0] + " ..."


def _body(doc: Doc) -> list[str]:
    statement, summary = doc.meta.get("statement"), doc.meta.get("summary")
    if not statement:
        return [f"summary: {_short(summary, WORK if doc.code.startswith('LIT-') else STATEMENT)}"] if summary else []
    return [f"statement: {_short(statement, STATEMENT)}"] + (
        [f"summary: {_short(summary, SUMMARY)}"] if summary else [])


def worksheet(codes: list[str], docs: dict[str, Doc]) -> str:
    """Title, summary and links of each document, links read from both ends."""
    into: dict[str, list[tuple[str, Doc]]] = {}
    for doc in docs.values():
        for relation, target in _links(doc):
            into.setdefault(target, []).append((relation, doc))
    out = []
    for code in codes:
        doc = docs[code]
        about = [f"{k}: {doc.meta[k]}" for k in ("first_author", "published", "status", "role", "kind", "line") if doc.meta.get(k)]
        if words := doc.meta.get("keywords"):
            about.append("keywords: " + ", ".join(map(str, words)))
        out += [f"## {doc.shown}", str(doc.meta.get("title", "")), "; ".join(about),
                ""]
        out += _body(doc)
        # One line per linked document: most are linked from both ends.
        linked: dict[str, list[str]] = {}
        for relation, target in _links(doc):
            if target in docs:
                linked.setdefault(target, []).append(relation)
        for relation, other in into.get(code, []):
            if other.code.startswith(f"{DERIVED}-") and relation == "paper":
                continue  # a reading says its work's title again
            linked.setdefault(other.code, []).append(f"its {relation}")
        out += [f"- {docs[c].shown}: {_short(docs[c].meta.get('title'), NEIGHBOUR)} ({', '.join(how)})" for c, how in list(linked.items())[:MOST_LINKS]]
        if len(linked) > MOST_LINKS:
            out.append(f"- and {len(linked) - MOST_LINKS} more")
        out.append("")
    return "\n".join(out)


def _rows(file: str) -> list[tuple[str, str]]:
    lines = Path(file).read_text(encoding="utf-8").splitlines()
    return [(c.strip(), l.strip()) for c, _, l in (line.partition("\t") for line in lines if line.strip())]


class Cli:
    def missing(self, *schemes: str) -> None:
        """The codes with no label where one is required, of these kinds or of all."""
        for doc in load(Path.cwd()).values():
            if not doc.label and doc.scheme not in UNLABELLED and (not schemes or doc.scheme in schemes):
                print(doc.code)

    def sheet(self, codes_file: str) -> None:
        print(worksheet(Path(codes_file).read_text().split(), load(Path.cwd())))

    def check(self, labels_file: str, replace: bool = False) -> None:
        rows = _rows(labels_file)
        found = problems(rows, load(Path.cwd()), replace)
        for code, wrong in found:
            print(f"{code}: {wrong}", file=sys.stderr)
        print(f"{len(rows)} label(s), {len(found)} problem(s)")
        if found:
            sys.exit(1)

    def apply(self, labels_file: str, replace: bool = False) -> None:
        self.check(labels_file, replace)
        write(_rows(labels_file), load(Path.cwd()))


if __name__ == "__main__":
    fire.Fire(Cli)
