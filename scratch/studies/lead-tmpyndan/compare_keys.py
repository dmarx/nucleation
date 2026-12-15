# scratch/studies/lead-tmpyndan/compare_keys.py: compare three ways of grouping dated notes into events (git PR, date and heading, cited source)
"""    python3 -I scratch/studies/lead-tmpyndan/compare_keys.py notes.csv attrib.csv"""
import csv
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from itertools import combinations

READING = re.compile(r"\b((?:THEORY|NOTE|LIT)-(?:\d+|tmp[a-z0-9]{5}))\b")


def pairs(groups):
    """Set of unordered index pairs that share a group."""
    out = set()
    for members in groups.values():
        out.update(combinations(sorted(members), 2))
    return out


def agree(name, a, b, idx):
    """Pair precision and recall of grouping a against reference b, over idx."""
    ga, gb = defaultdict(list), defaultdict(list)
    for i in idx:
        ga[a[i]].append(i)
        gb[b[i]].append(i)
    pa, pb = pairs(ga), pairs(gb)
    both = len(pa & pb)
    print(f"  {name}: {len(idx)} notes; pairs grouped {len(pa)}, reference {len(pb)};"
          f" precision {both / len(pa):.0%}, recall {both / len(pb):.0%}")
    merged = sum(1 for m in ga.values() if len(m) > 1 and len({b[i] for i in m}) > 1)
    multi = sum(1 for m in ga.values() if len(m) > 1)
    split = sum(1 for m in gb.values() if len(m) > 1 and len({a[i] for i in m}) > 1)
    multib = sum(1 for m in gb.values() if len(m) > 1)
    print(f"    its groups of 2+ that mix reference events: {merged} of {multi};"
          f" reference events of 2+ it splits: {split} of {multib}")


def main(notes_csv, attrib_csv):
    N = list(csv.DictReader(open(notes_csv, encoding="utf-8")))
    A = list(csv.DictReader(open(attrib_csv, encoding="utf-8")))
    assert len(N) == len(A)
    n = len(A)
    has_sha = [i for i in range(n) if A[i]["sha"]]
    has_pr = [i for i in has_sha if A[i]["pr"]]
    print(f"== coverage: {n} notes; first heading found in history {len(has_sha)} ({len(has_sha) / n:.0%});"
          f" in a pull request {len(has_pr)} ({len(has_pr) / n:.0%})")
    nopr = Counter(A[i]["subject"][:45] for i in has_sha if not A[i]["pr"])
    print("  commits without a PR, top subjects: " + "; ".join(f"{k} ({v})" for k, v in nopr.most_common(5)))
    miss = Counter(A[i]["note_date"][:7] for i in range(n) if not A[i]["sha"])
    print("  not found, by heading month: " + ", ".join(f"{k}: {v}" for k, v in sorted(miss.items())))
    lag = [(datetime.fromisoformat(A[i]["commit_date"]).date() - date.fromisoformat(A[i]["note_date"])).days
           for i in has_sha]
    lc = Counter("0" if x == 0 else "1" if x == 1 else "2-7" if 2 <= x <= 7 else ">7" if x > 7 else "<0" for x in lag)
    print("== commit date minus heading date (days): " + ", ".join(f"{k}: {lc[k]}" for k in ["<0", "0", "1", "2-7", ">7"]))
    big = Counter(A[i]["subject"][:60] for i, x in zip(has_sha, lag) if x > 7)
    print("  lag >7 days, top commits: " + "; ".join(f"{k} ({v})" for k, v in big.most_common(4)))
    # keys
    git = {i: (A[i]["pr"] or A[i]["sha"]) for i in has_sha}
    dh = {i: (N[i]["note_date"], " ".join(N[i]["heading"].lower().split())) for i in range(n)}
    src = {}
    for i in range(n):
        m = READING.search(N[i]["body"])
        if m:
            src[i] = m.group(1)
    fan = Counter()
    for i in has_sha:
        fan[git[i]] += 1
    fv = sorted(fan.values())
    print(f"== events by git: {len(fan)} PRs or commits wrote notes; notes each median {st.median(fv)},"
          f" p90 {fv[int(.9 * len(fv))]}, max {fv[-1]}")
    print("== agreement with git (pull request, else commit) as the reference")
    agree("date and heading", dh, git, has_sha)
    both = [i for i in has_sha if i in src]
    agree("cited reading code", src, git, both)
    print(f"  ({len(src)} notes cite a THEORY, NOTE or LIT code in their first 600 characters)")
    print("== date and heading against the cited reading, where both exist")
    agree("date and heading vs reading", dh, src, [i for i in range(n) if i in src])


if __name__ == "__main__":
    main(*sys.argv[1:])
