# scratch/studies/lead-tmpyndan/git_attribution.py: attribute every dated note to the commit and pull request that first wrote its heading
"""One pass over `git log -p` of the record, keeping only added `## Note of`
heading lines, then each note in notes.csv (parse_notes.py) is matched to the
earliest commit that added its heading in its entry (identity through renames
and `formerly:`), and that commit to its pull request.

    python3 -I scratch/studies/lead-tmpyndan/git_attribution.py notes.csv record out.csv [rev]
"""
import csv
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import yaml

CODE = re.compile(r"\b([A-Z]+-(?:\d+|tmp[a-z0-9]{5}))\b")
LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")
HEAD = re.compile(r"^\+## Note of (\d{4}-\d{2}-\d{2})(.*)$")
PR_SQUASH = re.compile(r"\(#(\d+)\)\s*$")
PR_MERGE = re.compile(r"^Merge pull request #(\d+)")


def alias_map(record: Path) -> dict[str, str]:
    """Every code an entry was ever known by (`formerly:`) to its code now."""
    out = {}
    for p in record.glob("*.d/**/*.md"):
        t = p.read_text(encoding="utf-8", errors="ignore")
        if not t.startswith("---\n"):
            continue
        try:
            fm = yaml.safe_load(t[4:t.find("\n---\n", 4)]) or {}
        except yaml.YAMLError:
            continue
        for old in fm.get("formerly") or []:
            out[str(old)] = p.stem
    return out


def norm(heading: str, alias: dict[str, str]) -> str:
    h = LINK.sub(r"\1", heading).lstrip(" :,—-")
    h = CODE.sub(lambda m: alias.get(m.group(1), m.group(1)), h)
    return " ".join(h.lower().split())


def parse_log(lines, alias):
    """Yield (sha, iso_date, subject, entry, note_date, heading_norm) for each added heading."""
    sha = date = subj = path = None
    for line in lines:
        if line.startswith("@@@"):
            sha, date, subj = line[3:].rstrip("\n").split("\t", 2)
        elif line.startswith("+++ "):
            path = line[4:].strip()
            path = None if path == "/dev/null" else path[2:] if path.startswith("b/") else path
        elif path and line.startswith("+## Note of"):
            m = HEAD.match(line.rstrip("\n"))
            if m:
                stem = Path(path).stem
                yield sha, date, subj, alias.get(stem, stem), m.group(1), norm(m.group(2), alias)


def pr_of_commits(rev: str) -> dict[str, str]:
    """Commit -> PR number, from squash subjects and from merge commits' second parents."""
    out = {}
    log = subprocess.run(["git", "log", rev, "--merges", "--format=%H %P\t%s"],
                         capture_output=True, text=True, check=True).stdout
    for line in log.splitlines():
        shas, subj = line.split("\t", 1)
        m = PR_MERGE.match(subj)
        parts = shas.split()
        if m and len(parts) >= 3:
            inner = subprocess.run(["git", "rev-list", f"{parts[1]}..{parts[2]}"],
                                   capture_output=True, text=True).stdout.split()
            for c in inner:
                out.setdefault(c, m.group(1))
    return out


def main(notes_csv: str, record: str, out: str, rev: str = "origin/staging") -> None:
    alias = alias_map(Path(record))
    proc = subprocess.Popen(
        ["git", "log", rev, "--no-merges", "-M", "--reverse", "--unified=0",
         "--format=@@@%H\t%aI\t%s", "-p", "--", "record"],
        stdout=subprocess.PIPE, text=True, errors="replace")
    first = {}
    adds = 0
    for sha, date, subj, entry, nd, hn in parse_log(proc.stdout, alias):
        adds += 1
        first.setdefault((entry, nd, hn), (sha, date, subj))
    proc.wait()
    prs = pr_of_commits(rev)
    rows = list(csv.DictReader(open(notes_csv, encoding="utf-8")))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["entry", "note_date", "heading", "sha", "commit_date", "pr", "subject"])
        for r in rows:
            hit = first.get((r["entry"], r["note_date"], norm(r["heading"], alias)))
            if hit:
                sha, date, subj = hit
                m = PR_SQUASH.search(subj)
                pr = m.group(1) if m else prs.get(sha, "")
                w.writerow([r["entry"], r["note_date"], r["heading"], sha, date, pr, subj[:120]])
            else:
                w.writerow([r["entry"], r["note_date"], r["heading"], "", "", "", ""])
    print(f"{adds} heading additions in history; {len(first)} distinct; wrote {out}")


if __name__ == "__main__":
    main(*sys.argv[1:])
