# .github/scripts/brief_classes.py: check that each current brief names its standing-instruction classes
"""Every current brief names its classes and points its worker at them
(ADR-tmp8hac8). A brief that drops the pointer, or names a class the
README does not define, would leave its worker without the standing
instructions.

Run from the repository root:

    python3 .github/scripts/brief_classes.py
"""
import re
import sys
from pathlib import Path

import yaml

BRIEFS = Path(".claude/briefs")
ROLES = {"reader", "writer", "committer"}


def defined_classes(readme: str) -> set[str]:
    """The classes the README's "Standing instructions" section defines."""
    return set(re.findall(r"^### (\w+)$", readme, flags=re.M))


def problems(name: str, text: str, defined: set[str]) -> list[str]:
    meta = yaml.safe_load(text[4:text.index("\n---\n", 4)]) or {}
    if meta.get("status") != "current":
        return []
    classes = meta.get("classes") or []
    out = []
    if "all" not in classes:
        out.append(f"{name}: classes lacks `all`")
    if len(ROLES.intersection(classes)) != 1:
        out.append(f"{name}: classes names no single role of {sorted(ROLES)}")
    out += [f"{name}: class `{c}` is not defined in the README" for c in classes if c not in defined]
    if "Standing instructions bind this brief" not in text:
        out.append(f"{name}: no pointer to the standing instructions")
    return out


def main() -> None:
    defined = defined_classes((BRIEFS / "README.md").read_text())
    found = [x for p in sorted(BRIEFS.glob("*.md")) if p.name != "README.md"
             for x in problems(p.stem, p.read_text(), defined)]
    for line in found:
        print(line)
    if found:
        sys.exit(1)
    print("brief classes: every current brief names its classes")


if __name__ == "__main__":
    main()
