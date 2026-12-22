# scratch/studies/owner-waits/file_leads.py: file the drafted leads and blocked_on lines from the workers' reports
"""File the owner-waits study's leads (2026-12-22).

Reads the workers' reports (out-*.md, in this directory's reports/) and the
manifest (manifest.tsv), and writes:
- one LEAD-tmpowNNN per drafted block, Open, stage specified;
- the `blocked_on` lines the reports give for existing leads.
Run once; it refuses to overwrite a lead it already wrote.
"""
import csv
import re
from pathlib import Path

import fire
import yaml

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
LEADS = ROOT / "record/leads.d"
CODE = re.compile(r"\b[A-Z]+-(?:\d{3,4}|tmp[a-z0-9]{5,6})\b")
ADVANCES = {"CLAIM", "QUESTION", "TERM", "THEORY", "DISTINCTION"}
# Lines applied by hand: LEAD-126 replaces its line, LEAD-488 appends to one.
HAND = {"LEAD-126", "LEAD-488"}
CITABLE = {"Active", "Open", "Done", "Answered", "Read", "Skimmed", "Accepted"}


def blocks(text: str) -> list[dict]:
    out = []
    for ids, body in re.findall(
        r"^LEAD for ([^\n]*)\n(.*?)(?=^```|^LEAD for|^## |\Z)", text, re.M | re.S
    ):
        d = {"ids": list(dict.fromkeys(re.findall(r"W\d{3}", ids)))}
        for line in body.splitlines():
            m = re.match(r"^(\w+): (.*)$", line)
            if m:
                d[m.group(1)] = m.group(2).strip()
        out.append(d)
    return out


def status_of(code: str) -> str | None:
    for p in (ROOT / "record").glob(f"*.d/{code}.md"):
        m = re.search(r"^status: '?(\w+)'?$", p.read_text(), re.M)
        return m.group(1) if m else None
    return None


def as_list(v: str) -> list[str]:
    return [x.strip() for x in re.split(r",\s*", v) if x.strip()]


def render(n: int, d: dict, notes: dict) -> str:
    code = f"LEAD-tmpow{n:03d}"
    fm = {
        "status": "Open",
        "title": d["title"],
        "stage": "specified",
        "delegation": d.get("delegation", "human"),
        "method": as_list(d.get("method", "conceptual")),
        "tags": as_list(d["tags"])[:3],
        "date": "2026-12-22",
        "line": as_list(d["line"]),
        "advances": [c for c in CODE.findall(d["advances"]) if c.split("-")[0] in ADVANCES],
    }
    if d.get("presupposes"):
        fm["presupposes"] = CODE.findall(d["presupposes"])
    if d.get("blocked_on") and fm["delegation"] == "human":
        fm["blocked_on"] = [d["blocked_on"]]
    fm["summary"] = d["summary"]
    where = "\n".join(
        f"- {notes[w]['host']}, its section \"{notes[w]['heading']}\" ({w} in "
        "scratch/studies/owner-waits/manifest.tsv)."
        for w in d["ids"]
    )
    body_text = d["summary"] + where
    cited = sorted({c for c in CODE.findall(body_text) if c != code})
    uncitable = [c for c in cited if (status_of(c) or "Active") not in CITABLE]
    ack = (
        f"<!-- pattern-ok-file: retired-citations {' '.join(uncitable)} — "
        "named as the entries the choice is about -->\n"
        if uncitable
        else ""
    )
    head = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=72)
    return (
        f"---\n{head}---\n{ack}\n# {code}: {d['title']}\n\n"
        f"## Why\n\n{d['summary']}\n\n"
        "## What it would do\n\n"
        + (
            "The owner rules, and the ruling is written on the entries it "
            "concerns as a revision, with a history item. The lead is then Done.\n\n"
            if fm["delegation"] == "human"
            else "A worker does the filing the summary names, under the rule it "
            "cites, and the lead is then Done.\n\n"
        )
        + "## Where it came from\n\n"
        "A dated note that left the choice to the owner, found by the "
        "owner-waits study of 2026-12-22 (the owner: \"we should push these up "
        "into LEADs\"):\n\n" + where + "\n"
    )


def add_blocked(lines: list[tuple[str, str]]) -> int:
    done = 0
    for code, text in lines:
        text = text.removeprefix("blocked_on: ").strip()
        p = LEADS / f"{code}.md"
        s = p.read_text()
        if text.startswith("append") or code in HAND or status_of(code) != "Open":
            continue
        fm_end = s.index("\n---", 4)
        head = s[:fm_end]
        item = "- " + yaml.safe_dump(text, width=10_000, allow_unicode=True).strip().removesuffix("\n...")
        if text in head:
            continue
        if re.search(r"^blocked_on:\n", head, re.M):
            head = re.sub(r"^(blocked_on:\n(?:- .*\n)*)", lambda m: m.group(1) + item + "\n", head + "\n", count=1, flags=re.M).rstrip("\n")
        else:
            head = re.sub(r"^(method:)", lambda m: "blocked_on:\n" + item + "\n" + m.group(1), head, count=1, flags=re.M)
        p.write_text(head + s[fm_end:])
        done += 1
    return done


def run(reports: str = str(HERE / "reports"), leads_only: bool = False) -> None:
    notes = {r["id"]: r for r in csv.DictReader(open(HERE / "manifest.tsv"), delimiter="\t")}
    drafts, lines = [], []
    for f in sorted(Path(reports).glob("out-*.md")):
        t = f.read_text()
        drafts += blocks(t)
        sec = re.search(r"^## 3\..*?$(.*?)(?=^## 4|\Z)", t, re.M | re.S)
        if sec:
            lines += re.findall(r"^`?(LEAD-\d{3})`? \| (.+?)`?$", sec.group(1), re.M)
    for n, d in enumerate(drafts, 1):
        p = LEADS / f"LEAD-tmpow{n:03d}.md"
        if p.exists():
            raise SystemExit(f"{p.name} exists; not overwriting")
        p.write_text(render(n, d, notes))
    added = 0 if leads_only else add_blocked(lines)
    print(f"{len(drafts)} leads; {added} blocked_on lines of {len(lines)}")


if __name__ == "__main__":
    fire.Fire(run)
