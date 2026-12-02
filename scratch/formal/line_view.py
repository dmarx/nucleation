# scratch/formal/line_view.py
"""A generated view of one line of inquiry: what can be derived, so that a
SYNTHESIS need hold only its argument (ADR-tmprvith).

Derives, from the entries' frontmatter alone:

- the line's accounts (SYNTHESIS on the line) and which is the line account
  (the one no other account on the line integrates), when each was last
  revised, and the EXEC that summarizes it;
- the line's members by scheme and status;
- coverage: in-force members an account integrates, and those none does;
- staleness: in-force members filed after the line account's last revision
  that no account integrates, and integrated components since retired;
- load-bearing members: how many entries rest on each (stored premises);
- open questions, and whether any entry answers them.

It decides nothing and writes no entry. Usage, from the repository root:

    python3 -I scratch/formal/line_view.py <line> [--generated YYYY-MM-DD]
"""
import collections
import datetime
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(".")
IN_FORCE = {"LIT": "Active", "NOTE": "Read", "THEORY": "Active",
            "CLAIM": "Active", "QUESTION": "Open", "LEAD": "Open",
            "SYNTHESIS": "Current", "DISTINCTION": "Active", "TERM": "Active",
            "CASE": "Active", "ARG": "Active", "EXEC": "Current"}
ACCOUNTS = ("SYNTHESIS", "EXEC")
RETIRED = ("Superseded", "Rejected")
PREMISES = ("rests_on", "grounds", "uses", "premises")
RELATIONS = ("rests_on", "grounds", "uses", "answers", "bears_on",
             "complements", "corroborates", "objects_to", "undercuts",
             "illustrates", "counterexample_to", "concludes", "advances",
             "between", "draws_on", "refines")
ORDER = ("CLAIM", "QUESTION", "TERM", "CASE", "ARG", "DISTINCTION", "LEAD",
         "THEORY")


def scheme(code: str) -> str:
    return code.split("-")[0]


def sort_key(code: str) -> tuple:
    s, _, n = code.partition("-")
    rank = ORDER.index(s) if s in ORDER else len(ORDER)
    return (rank, s, int(n) if n.isdigit() else 10**9, n)


def as_list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def in_force(code: str, fm: dict) -> bool:
    return fm.get("status") == IN_FORCE.get(scheme(code))


def load_entries(root: pathlib.Path = ROOT) -> dict[str, dict]:
    """Every entry's frontmatter, by code."""
    entries = {}
    for path in (root / "record").glob("*.d/*.md"):
        if not re.fullmatch(r"[A-Z]+-(\d+|tmp[a-z0-9]+)", path.stem):
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm = yaml.safe_load(text.split("---", 2)[1]) or {}
        entries[path.stem] = fm
    return entries


def on_line(fm: dict, line: str) -> bool:
    return line in as_list(fm.get("line"))


def members(entries: dict, line: str) -> list[str]:
    """Entries on the line, accounts and summaries excluded."""
    return sorted((c for c, fm in entries.items()
                   if scheme(c) not in ACCOUNTS and on_line(fm, line)),
                  key=sort_key)


def accounts(entries: dict, line: str, retired: bool = False) -> list[str]:
    """Accounts on the line; the retired ones only when asked for."""
    return sorted((c for c, fm in entries.items()
                   if scheme(c) == "SYNTHESIS" and on_line(fm, line)
                   and (fm.get("status") in RETIRED) == retired),
                  key=sort_key)


def integrated(entries: dict, account_codes: list[str]) -> set[str]:
    """Everything the accounts integrate, through part accounts."""
    seen, todo = set(), list(account_codes)
    while todo:
        for c in as_list(entries.get(todo.pop(), {}).get("integrates")):
            if c not in seen:
                seen.add(c)
                if scheme(c) == "SYNTHESIS":
                    todo.append(c)
    return seen


def line_accounts(entries: dict, line: str) -> list[str]:
    """The line's own accounts: those filed first under this line that no
    other account on the line integrates. More than one means no account
    unites the line. Accounts filed first under another line (cross-line and
    exchange accounts) are the line's neighbours, not its account."""
    accs = accounts(entries, line)
    inner = set()
    for a in accs:
        inner |= integrated(entries, [a]) - {a}
    return [a for a in accs if a not in inner
            and as_list(entries[a].get("line"))[:1] == [line]]


def last_revised(fm: dict) -> str:
    dates = [str(fm.get("date", ""))]
    dates += [str(h.get("date", "")) for h in as_list(fm.get("history"))
              if isinstance(h, dict)]
    return max(dates)


def reliance(entries: dict) -> collections.Counter:
    """How many entries name each code among their stored premises."""
    count = collections.Counter()
    for fm in entries.values():
        for field in PREMISES:
            for c in set(as_list(fm.get(field))):
                count[c] += 1
    return count


def coverage(entries: dict, line: str) -> dict:
    mem = members(entries, line)
    heads = line_accounts(entries, line)
    covered = integrated(entries, heads)
    elsewhere = integrated(entries, accounts(entries, line)) - covered
    force = [c for c in mem if in_force(c, entries[c])]
    rel = reliance(entries)
    since = max((last_revised(entries[a]) for a in heads), default="")
    uncovered = sorted((c for c in force if c not in covered),
                       key=lambda c: (-rel[c], sort_key(c)))
    return {
        "members": len(mem),
        "in_force": len(force),
        "in_force_covered": len(force) - len(uncovered),
        "uncovered_in_force": uncovered,
        "filed_since": sorted((c for c in uncovered
                               if str(entries[c].get("date", "")) > since),
                              key=sort_key),
        "retired_integrated": sorted(
            (c for c in covered if c in entries
             and entries[c].get("status") in RETIRED), key=sort_key),
        "elsewhere": sorted((c for c in uncovered if c in elsewhere),
                            key=sort_key),
        "since": since,
    }


def clusters(entries: dict, line: str) -> list[list[str]]:
    """Connected groups of the line's members, joined by stored relations
    between members (either direction); largest first, then isolates."""
    mem = members(entries, line)
    ms = set(mem)
    adj = {c: set() for c in mem}
    for c in mem:
        for field in RELATIONS:
            for x in as_list(entries[c].get(field)):
                if x in ms and x != c:
                    adj[c].add(x)
                    adj[x].add(c)
    seen, groups = set(), []
    for c in mem:
        if c in seen:
            continue
        group, todo = [], [c]
        seen.add(c)
        while todo:
            x = todo.pop()
            group.append(x)
            for y in adj[x] - seen:
                seen.add(y)
                todo.append(y)
        groups.append(sorted(group, key=sort_key))
    return sorted(groups, key=lambda g: (-len(g), sort_key(g[0])))


def title(entries: dict, code: str) -> str:
    return str(entries.get(code, {}).get("title", "")).strip()


def render(entries: dict, line: str, generated: str) -> str:
    mem = members(entries, line)
    cov = coverage(entries, line)
    rel = reliance(entries)
    heads = line_accounts(entries, line)
    covered = integrated(entries, heads)
    out = [f"# Line view: {line}", "",
           f"*Generated {generated} by `scratch/formal/line_view.py` from the "
           "entries' frontmatter. It decides nothing; the line's argument is "
           "its account's.*", ""]

    out += ["## Accounts", ""]
    for a in accounts(entries, line):
        fm = entries[a]
        role = ("line account" if a in heads else
                "part account" if a in integrated(entries, heads) else
                "neighbouring account, filed under "
                + as_list(fm.get("line"))[0] if as_list(fm.get("line"))[:1] != [line]
                else "account no line account integrates")
        execs = [c for c, e in entries.items() if scheme(c) == "EXEC"
                 and a in as_list(e.get("summarizes"))]
        n = len(integrated(entries, [a]))
        out.append(f"- {a}, {role}, {fm.get('status')}, version "
                   f"{fm.get('version', 1)}, last revised {last_revised(fm)}: "
                   f"{title(entries, a)} ({n} components"
                   + (f"; summarized by {', '.join(execs)}" if execs else "")
                   + ")")
    if not heads:
        out.append("- The line has no account of its own.")
    elif len(heads) > 1:
        out.append(f"- **{len(heads)} accounts of the line, and none unites "
                   f"them**: {', '.join(heads)}.")
    gone = accounts(entries, line, retired=True)
    if gone:
        out.append(f"- Retired: {', '.join(gone)}.")
    out.append("")

    out += ["## Members", "", "| scheme | " + " | ".join(
        ["in force", "Proposed", "retired", "other", "total"]) + " |",
        "|---|---|---|---|---|---|"]
    by = collections.defaultdict(collections.Counter)
    for c in mem:
        st = entries[c].get("status")
        key = ("in force" if in_force(c, entries[c]) else
               "Proposed" if st == "Proposed" else
               "retired" if st in RETIRED else "other")
        by[scheme(c)][key] += 1
    for s in sorted(by, key=lambda s: sort_key(s + "-0")):
        k = by[s]
        out.append(f"| {s} | {k['in force']} | {k['Proposed']} | "
                   f"{k['retired']} | {k['other']} | {sum(k.values())} |")
    out.append("")

    out += ["## Coverage", "",
            "Coverage is by the line's own account(s) and their parts.", "",
            f"- Members: {cov['members']}; in force: {cov['in_force']}; "
            f"in force and integrated by the line's account: "
            f"{cov['in_force_covered']}.",
            f"- In force and not integrated by the line's account: "
            f"{len(cov['uncovered_in_force'])}, of which "
            f"{len(cov['elsewhere'])} are integrated by a neighbouring account "
            f"and "
            f"{len(cov['filed_since'])} were filed after the line account's "
            f"last revision ({cov['since'] or 'none'}).",
            f"- Integrated components since retired: "
            f"{', '.join(cov['retired_integrated']) or 'none'}.", ""]
    if cov["uncovered_in_force"]:
        out += ["### In force, not integrated by the line's account", "",
                "Most relied on first.", ""]
        for c in cov["uncovered_in_force"]:
            mark = (" (filed since)" if c in cov["filed_since"] else "") + (
                " (in a neighbouring account)" if c in cov["elsewhere"] else "")
            out.append(f"- {c} ({rel[c]} rest on it){mark}: {title(entries, c)}")
        out.append("")

    out += ["## Load-bearing members", "",
            "Members on which three or more entries rest, with their standing.",
            ""]
    heavy = sorted((c for c in mem if rel[c] >= 3),
                   key=lambda c: (-rel[c], sort_key(c)))
    for c in heavy:
        flag = "" if c in covered else ", not in the line's account"
        out.append(f"- {c} ({rel[c]}), {entries[c].get('status')}{flag}: "
                   f"{title(entries, c)}")
    if not heavy:
        out.append("- None.")
    out.append("")

    answered = collections.defaultdict(list)
    for c, fm in entries.items():
        for q in as_list(fm.get("answers")):
            answered[q].append(c)
    qs = [c for c in mem if scheme(c) == "QUESTION"
          and entries[c].get("status") == "Open"]
    out += ["## Open questions", ""]
    for q in qs:
        a = answered.get(q, [])
        out.append(f"- {q}: {title(entries, q)}"
                   + (f" (answers offered: {', '.join(sorted(a, key=sort_key))})"
                      if a else " (no answer offered)"))
    if not qs:
        out.append("- None.")
    groups = clusters(entries, line)
    big = [g for g in groups if len(g) > 1]
    alone = [g[0] for g in groups if len(g) == 1]
    out += ["", "## Clusters", "",
            f"Members joined by stored relations inside the line: {len(big)} "
            f"connected group(s) and {len(alone)} member(s) linked to no other "
            "member. Each group is named by its most relied-on member, and its "
            "members' other lines are counted: a group whose members mostly "
            "carry another line may belong to it.", ""]
    for i, g in enumerate(big, 1):
        head = max(g, key=lambda c: (rel[c], -sort_key(c)[2]))
        others = collections.Counter(
            x for c in g for x in as_list(entries[c].get("line")) if x != line)
        tops = ", ".join(f"{k} {v}" for k, v in others.most_common(3))
        out.append(f"- Group {i}, {len(g)} members, around {head} "
                   f"({title(entries, head)})"
                   + (f"; other lines: {tops}" if tops else "")
                   + f": {', '.join(g)}")
    if alone:
        out.append(f"- Linked to no other member: {', '.join(alone)}")
    out += ["", "## All members", "",
            "Every member, by scheme; in force first, most relied on first. "
            "Each line gives the standing, how many entries rest on it, and "
            "its stored relations to other members of the line.", ""]
    for s in sorted({scheme(c) for c in mem}, key=lambda s: sort_key(s + "-0")):
        out += [f"### {s}", ""]
        rows = sorted((c for c in mem if scheme(c) == s),
                      key=lambda c: (not in_force(c, entries[c]), -rel[c],
                                     sort_key(c)))
        for c in rows:
            links = []
            for field in RELATIONS:
                inside = [x for x in as_list(entries[c].get(field)) if x in mem]
                if inside:
                    links.append(f"{field} {', '.join(inside)}")
            other = [x for x in as_list(entries[c].get("line")) if x != line]
            out.append(f"- {c}, {entries[c].get('status')}, {rel[c]} rest on "
                       f"it: {title(entries, c)}"
                       + (f" [{'; '.join(links)}]" if links else "")
                       + (f" (also: {', '.join(other)})" if other else ""))
        out.append("")
    out += ["The line's chains of support are in `docs/argument-lines.md`; "
            "its parts' relations, by `scratch/formal/line_parts.py`.", ""]
    return "\n".join(out)


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    line = argv[0]
    generated = datetime.date.today().isoformat()
    if "--generated" in argv:
        generated = argv[argv.index("--generated") + 1]
    print(render(load_entries(), line, generated))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
