# scratch/studies/owner-waits/tidy_leads.py: second pass over the filed leads, after the first lint
"""Fix what the first lint found in the filed leads (2026-12-22).

- `line` and `tags` values outside their vocabularies: keep the valid
  slugs found in the text, else take the lines of the `advances` codes;
- `presupposes` on a Done lead counts as a retired premise: dropped, the
  summary already names the Done lead;
- acknowledged codes the lint says match nothing: dropped from the directive.
"""
import collections
import re
from pathlib import Path

import fire
import yaml

ROOT = Path(__file__).parents[3]


def slugs(d: str) -> set[str]:
    out = set()
    for p in (ROOT / d).glob("*.md"):
        m = re.search(r"^slug: '?([\w-]+)'?$", p.read_text(), re.M)
        if m:
            out.add(m.group(1))
    return out


def run(lint: str) -> None:
    c = yaml.safe_load(open(ROOT / "luria.yaml"))
    lines_ok = slugs("record/lines.d")
    topics = set(c["vocabularies"]["topics"]["terms"])
    text = Path(lint).read_text()
    drop = collections.defaultdict(set)
    for m in re.finditer(r"(LEAD-tmpow\d+)\.md:\d+: `pattern-ok: retired-citations,? ?([^`]*)` (?:names ([A-Z0-9, -]+?), which is in no match|answers for no match)", text):
        drop[m.group(1)] |= set(re.findall(r"[A-Z]+-\d+", (m.group(3) or "") + " " + (m.group(2) or "")))

    def lines_of(code: str) -> list[str]:
        for p in (ROOT / "record").glob(f"*.d/{code}.md"):
            fm = yaml.safe_load(p.read_text().split("---\n")[1])
            v = fm.get("line") or []
            return [v] if isinstance(v, str) else v
        return []

    n = 0
    for p in sorted((ROOT / "record/leads.d").glob("LEAD-tmpow*.md")):
        parts = p.read_text().split("---\n")
        fm = yaml.safe_load(parts[1])
        body = "---\n".join(parts[2:])
        new = list(fm)
        found = [w for x in fm["line"] for w in re.findall(r"[a-z]+(?:-[a-z]+)*", x) if w in lines_ok]
        if not found:
            found = [w for a in fm["advances"] for w in lines_of(a) if w in lines_ok]
        fm["line"] = list(dict.fromkeys(found))
        tg = [w for x in fm["tags"] for w in re.findall(r"[a-z]+(?:-[a-z]+)*", x) if w in topics]
        fm["tags"] = list(dict.fromkeys(tg))[:3]
        fm.pop("presupposes", None)
        if p.stem in drop:
            def keep(m):
                cs = [x for x in m.group(1).split() if x not in drop[p.stem]]
                return f"<!-- pattern-ok-file: retired-citations {' '.join(cs)} —" if cs else "<!--DROP"
            body = re.sub(r"<!-- pattern-ok-file: retired-citations ([A-Z0-9 -]+?) —", keep, body, count=1)
            body = re.sub(r"^<!--DROP.*\n", "", body, flags=re.M)
        if not fm["line"]:
            print("no line:", p.stem)
        p.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=72) + "---\n" + body)
        n += 1
    print(n, "tidied")


if __name__ == "__main__":
    fire.Fire(run)
