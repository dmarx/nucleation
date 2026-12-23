# scratch/tools/note_bearings.py: write or check each NOTE's `bears_on` from its bearing section
"""A reading records its bearings once, in the bullets of its "Bearing on the
record" section, and its `bears_on` field names the entry each bullet leads
with (ADR-tmpassmt). The field is what a page derives "Bearing on it"
from; the bullet's text is what the reading found.

    python3 scratch/tools/note_bearings.py write   # add to the field what it lacks
    python3 scratch/tools/note_bearings.py check   # exit 1 naming bearings the field lacks

Run it from the repository root. Only codes in the lead of a top-level
bullet count: its bold lead, which may wrap onto the bullet's next lines, or,
in a bullet with no bold lead, the run of links it opens with. Only codes of
the schemes `bears_on` reaches from a NOTE count, and only codes that name a
document. LIT and NOTE codes in a lead are the works a bearing is read
through, not what it bears on. `write` adds what a field lacks, to an
existing field as to a missing one.
"""
import re
import sys
from pathlib import Path

import fire

HEADS = ("## Bearing on the record", "## How it bears on the record")
TARGETS = {"CLAIM", "QUESTION", "THEORY", "TERM", "CASE", "ARG", "SYNTHESIS", "DISTINCTION", "LEAD", "ADR"}
CODE = re.compile(r"\b([A-Z]+-(?:\d{3,4}|tmp[a-z0-9]{5}))\b")
# a top-level bullet with its continuation lines, not its sub-bullets
BULLET = re.compile(r"^- (.*(?:\n  (?!\s*- ).*)*)", re.M)
BOLD = re.compile(r"\*\*(.*?)\*\*", re.S)
LINKS = re.compile(r"(?:\[[^\]\n]+\]\([^)\n]*\)(?:\s*(?:,|and|/|&)\s*)?)+")


def _lead(bullet: str) -> str:
    """A bullet's lead: its bold lead, or else the run of links it opens with."""
    if bullet.startswith("**"):
        m = BOLD.match(bullet)
        return m.group(1) if m else ""
    m = LINKS.match(bullet)
    return m.group(0) if m else ""


def bearings(text: str, me: str) -> list[str]:
    """The codes leading the bullets of the bearing section, in order, once each."""
    codes: list[str] = []
    for h in HEADS:
        for m in re.finditer(re.escape(h) + r"[^\n]*\n(.*?)(?=\n## |\Z)", text, re.S):
            for b in BULLET.finditer(m.group(1)):
                for c in CODE.findall(_lead(b.group(1))):
                    if c != me and c.split("-")[0] in TARGETS and c not in codes:
                        codes.append(c)
    return codes


def _split(text: str) -> tuple[str, str]:
    end = text.index("\n---\n", 4)
    return text[4:end], text[end:]


def field(text: str) -> list[str]:
    """The codes the frontmatter's `bears_on` already names."""
    fm, _ = _split(text)
    m = re.search(r"^bears_on:\n((?:- .*\n?)*)", fm + "\n", re.M)
    return re.findall(r"^- (\S+)", m.group(1), re.M) if m else []


def with_field(text: str, codes: list[str]) -> str:
    """The text with the codes `bears_on` lacks added: to the end of the field, or
    as a new field at the end of the frontmatter."""
    fm, rest = _split(text)
    lack = [c for c in codes if c not in field(text)]
    if not lack:
        return text
    items = "".join(f"- {c}\n" for c in lack)
    m = re.search(r"^bears_on:\n((?:- .*\n?)*)", fm + "\n", re.M)
    if m:
        fm = ((fm + "\n")[: m.end(1)] + items + (fm + "\n")[m.end(1):]).rstrip("\n")
        return "---\n" + fm + rest
    return "---\n" + fm.rstrip("\n") + "\nbears_on:\n" + items.rstrip("\n") + rest


def _notes(root: Path):
    exists = {p.stem for p in (root / "record").rglob("*.md")}
    for p in sorted((root / "record" / "notes.d").glob("NOTE-*.md")):
        text = p.read_text()
        yield p, text, [c for c in bearings(text, p.stem) if c in exists]


def check(root: Path = Path(".")) -> dict[str, list[str]]:
    """Each NOTE whose bearing section leads with a code its `bears_on` lacks."""
    out = {}
    for p, text, codes in _notes(Path(root)):
        have = set(field(text))
        lack = [c for c in codes if c not in have]
        if lack:
            out[p.stem] = lack
    return out


def write(root: Path = Path(".")) -> int:
    """Add to every NOTE's `bears_on` the bearings it lacks; return how many NOTEs changed."""
    n = 0
    for p, text, codes in _notes(Path(root)):
        new = with_field(text, codes)
        if new != text:
            p.write_text(new)
            n += 1
    return n


class CLI:
    def write(self, root: str = "."):
        print(f"{write(Path(root))} notes given the `bears_on` they lacked")

    def check(self, root: str = "."):
        missing = check(Path(root))
        for note, codes in missing.items():
            print(f"{note}: bearing section names {', '.join(codes)}, which `bears_on` lacks")
        if missing:
            sys.exit(1)


if __name__ == "__main__":
    fire.Fire(CLI)
