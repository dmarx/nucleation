# scratch/formal/line_view.py
"""A generated view of one line of inquiry, the map of a line (ADR-tmprvith):
what can be derived from the entries, so that a summary can be written from it.

Derives, from the entries' frontmatter alone:

- the line's members by scheme and standing;
- open questions, with the answers offered;
- load-bearing members, promotion candidates (ADR-156's threshold), and
  members derived but not yet adopted;
- the readings the line argues from, with the members they touch;
- possible black sheep: members whose relations mostly point off the line,
  or that have none (a reading list, not a verdict);
- every member with its standing, warrant, role, reliance, relations inside
  the line and other lines;
- the existing accounts (SYNTHESIS) touching the line, kept as they are.

Voice, and why an entry is held back, are in the entries' prose and are not
shown. It decides nothing and writes no entry. Usage, from the repository
root:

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
             "between", "draws_on", "refines", "source", "paper")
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


def reliance(entries: dict, direct: bool = False) -> collections.Counter:
    """How many entries rest on each code through their stored premises.
    By default counted through the chain, as luria's pending report counts
    "relied on" (ADR-156's threshold uses that count); with direct=True,
    only the entries that name it themselves."""
    rev = collections.defaultdict(set)
    for c, fm in entries.items():
        for field in PREMISES:
            for x in set(as_list(fm.get(field))):
                if x != c:
                    rev[x].add(c)
    count = collections.Counter()
    for x in list(rev):
        if direct:
            count[x] = len(rev[x])
            continue
        seen, todo = set(), [x]
        while todo:
            for y in rev[todo.pop()] - seen:
                seen.add(y)
                todo.append(y)
        seen.discard(x)
        count[x] = len(seen)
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


PROMOTE_AT = 5      # ADR-156: a Proposed entry this many rest on is load-bearing
READING = ("THEORY", "LIT", "NOTE")


def readings(entries: dict, line: str) -> dict[str, list[str]]:
    """Readings the line argues from or asks about: THEORY, LIT and NOTE
    entries that a member names in a relation, or that bear on or answer a
    member question. Maps each reading to the members it touches."""
    mem = set(members(entries, line))
    out = collections.defaultdict(set)
    for c in mem:
        for field in RELATIONS:
            for x in as_list(entries[c].get(field)):
                if scheme(x) in READING:
                    out[x].add(c)
    for c, fm in entries.items():
        if scheme(c) in READING:
            for field in RELATIONS:
                for x in as_list(fm.get(field)):
                    if x in mem:
                        out[c].add(x)
    return {k: sorted(v, key=sort_key) for k, v in out.items()}


def attachment(entries: dict, line: str) -> dict[str, tuple[int, int]]:
    """For each member: its stored relations to other members or to the
    line's readings (inside), and to entries off the line (outside), counted
    both ways. A member with few inside and many outside may belong to
    another line; one with none at all needs reading."""
    mem = set(members(entries, line))
    reads = set(readings(entries, line))
    inside, outside = collections.Counter(), collections.Counter()

    def count(a, b):
        if b in mem or b in reads:
            inside[a] += 1
        elif scheme(b) not in ACCOUNTS:
            outside[a] += 1

    for c, fm in entries.items():
        for field in RELATIONS:
            for x in as_list(fm.get(field)):
                if x == c:
                    continue
                if c in mem:
                    count(c, x)
                if x in mem:
                    count(x, c)
    return {c: (inside[c], outside[c]) for c in mem}


def title(entries: dict, code: str) -> str:
    return str(entries.get(code, {}).get("title", "")).strip()


ADR085_FIELDS = ("answers", "objects_to", "bears_on")
ADR085_EXCEPTIONS = {"CLAIM-534"}   # ADR-085: a boundary filed as bears_on


def adr085_lines(entries: dict, code: str) -> set[str]:
    """The lines ADR-085 says an entry carries: the first line of each entry
    it answers, objects to or bears on, and of each question it refines
    (question to question only). One step; dependency (rests_on, grounds,
    uses) and complements add none."""
    if code in ADR085_EXCEPTIONS:
        return set()
    fm = entries.get(code, {})
    targets = [x for f in ADR085_FIELDS for x in as_list(fm.get(f))]
    if scheme(code) == "QUESTION":
        targets += [x for x in as_list(fm.get("refines"))
                    if scheme(x) == "QUESTION"]
    lines = set()
    for x in targets:
        first = as_list(entries.get(x, {}).get("line"))[:1]
        lines.update(first)
    return lines


def protected(entries: dict, code: str, line: str) -> bool:
    """Whether ADR-085 keeps `line` on `code`, so it may not be dropped."""
    return line in adr085_lines(entries, code)


def render(entries: dict, line: str, generated: str) -> str:
    mem = members(entries, line)
    rel = reliance(entries)
    att = attachment(entries, line)
    reads = readings(entries, line)
    out = [f"# Line view: {line}", "",
           f"*Generated {generated} by `scratch/formal/line_view.py` from the "
           "entries' frontmatter: the map of the line (ADR-tmprvith). It "
           "decides nothing. Voice, and why an entry is held back, are in the "
           "entries' prose and are not shown here.*", ""]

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

    answered = collections.defaultdict(list)
    bearing = collections.defaultdict(list)
    for c, fm in entries.items():
        for q in as_list(fm.get("answers")):
            answered[q].append(c)
        if scheme(c) == "CLAIM":
            for q in as_list(fm.get("bears_on")):
                bearing[q].append(c)
    qs = [c for c in mem if scheme(c) == "QUESTION"
          and entries[c].get("status") == "Open"]
    out += ["## Open questions", "",
            "Most relied on first; the line's roots are usually at the top.", ""]
    for q in sorted(qs, key=lambda c: (-rel[c] - len(answered.get(c, [])),
                                       sort_key(c))):
        a = answered.get(q, [])
        b = [c for c in bearing.get(q, []) if c not in a]
        note = []
        if a:
            note.append(f"answers offered: {', '.join(sorted(a, key=sort_key))}")
        if b:
            note.append(f"bearing on it: {', '.join(sorted(b, key=sort_key))}")
        out.append(f"- {q}: {title(entries, q)} ("
                   + ("; ".join(note) if note else "no answer offered, "
                      "no claim bearing on it") + ")")
    if not qs:
        out.append("- None.")
    out.append("")

    out += ["## Load-bearing members", "",
            "Members on which three or more entries rest, counted through the "
            "chain as luria's pending report counts.", ""]
    heavy = sorted((c for c in mem if rel[c] >= 3),
                   key=lambda c: (-rel[c], sort_key(c)))
    for c in heavy:
        fm = entries[c]
        out.append(f"- {c} ({rel[c]}), {fm.get('status')}"
                   + (f", {fm.get('warrant')}" if fm.get("warrant") else "")
                   + f": {title(entries, c)}")
    if not heavy:
        out.append("- None.")
    cands = [c for c in heavy if entries[c].get("status") == "Proposed"
             and rel[c] >= PROMOTE_AT]
    out += ["", f"Promotion candidates (Proposed, {PROMOTE_AT} or more rest on "
            f"it): {', '.join(cands) or 'none'}.", ""]

    derived = [c for c in mem if entries[c].get("status") == "Proposed"
               and entries[c].get("warrant") == "demonstrated"]
    out += ["## Derived but not yet adopted", "",
            "Proposed members whose warrant is demonstrated.", ""]
    out += [f"- {c} ({rel[c]} rest on it): {title(entries, c)}"
            for c in sorted(derived, key=lambda c: (-rel[c], sort_key(c)))] or [
        "- None."]
    out.append("")

    out += ["## Readings the line argues from", "",
            "THEORY, LIT and NOTE entries a member names, or that bear on a "
            "member question, with the members they touch. A member linked "
            "only through a reading is attached through it.", ""]
    for r in sorted(reads, key=lambda r: (-len(reads[r]), sort_key(r))):
        out.append(f"- {r} ({entries.get(r, {}).get('status', '?')}): "
                   f"{title(entries, r)} ← {', '.join(reads[r])}")
    if not reads:
        out.append("- None.")
    out.append("")

    missing = {c: sorted(adr085_lines(entries, c)
                         - set(as_list(entries[c].get("line"))))
               for c in mem}
    missing = {c: m for c, m in missing.items() if m}
    owed = sorted((c for c, fm in entries.items()
                   if scheme(c) not in ACCOUNTS and "line" in fm
                   and not on_line(fm, line) and protected(entries, c, line)),
                  key=sort_key)
    out += ["## Lines implied by ADR-085", "",
            "ADR-085: an entry carries the first line of each entry it "
            "answers, objects to or bears on, and of each question it "
            "refines. A line so implied is never a black-sheep drop.", "",
            f"- Entries the rule puts on this line that do not carry it: "
            f"{len(owed)}" + (": " + ", ".join(owed) if owed else "."),
            f"- Members missing a line the rule implies: {len(missing)}"
            + (":" if missing else ".")]
    for c in sorted(missing, key=sort_key):
        out.append(f"  - {c} lacks {', '.join(missing[c])}")
    out.append("")

    loose = sorted((c for c in mem if att[c][0] <= 1 and att[c][1] > att[c][0]
                    and not protected(entries, c, line)),
                   key=lambda c: (-att[c][1], sort_key(c)))
    bare = sorted((c for c in mem if att[c] == (0, 0)
                   and not protected(entries, c, line)), key=sort_key)
    out += ["## Possible black sheep", "",
            "Signals for reading, not verdicts. Relations are counted both "
            "ways; links to the line's readings count as inside. Members "
            "ADR-085 keeps on the line are not listed.", ""]
    for c in loose:
        other = [x for x in as_list(entries[c].get("line")) if x != line]
        out.append(f"- {c}: {att[c][0]} relation(s) inside the line, "
                   f"{att[c][1]} outside"
                   + (f"; also on {', '.join(other)}" if other else "")
                   + f": {title(entries, c)}")
    if bare:
        out.append(f"- No relation at all: {', '.join(bare)}")
    if not loose and not bare:
        out.append("- None.")
    out.append("")

    out += ["## All members", "",
            "By scheme; in force first, most relied on first. Each gives the "
            "standing, the warrant and role where the scheme has them, how "
            "many entries rest on it, its stored relations to other members "
            "and readings, and its other lines.", ""]
    for s in sorted({scheme(c) for c in mem}, key=lambda s: sort_key(s + "-0")):
        out += [f"### {s}", ""]
        rows = sorted((c for c in mem if scheme(c) == s),
                      key=lambda c: (not in_force(c, entries[c]), -rel[c],
                                     sort_key(c)))
        for c in rows:
            fm = entries[c]
            links = []
            for field in RELATIONS:
                inside = [x for x in as_list(fm.get(field))
                          if x in mem or x in reads]
                if inside:
                    links.append(f"{field} {', '.join(inside)}")
            other = [x for x in as_list(fm.get("line")) if x != line]
            kind = ", ".join(str(fm[k]) for k in ("warrant", "role") if fm.get(k))
            if protected(entries, c, line):
                kind = (kind + ", " if kind else "") + "ADR-085"
            out.append(f"- {c}, {fm.get('status')}"
                       + (f" ({kind})" if kind else "")
                       + f", {rel[c]} rest on it: {title(entries, c)}"
                       + (f" [{'; '.join(links)}]" if links else "")
                       + (f" (also: {', '.join(other)})" if other else ""))
        out.append("")

    cov = coverage(entries, line)
    heads = line_accounts(entries, line)
    out += ["## Existing accounts", "",
            "SYNTHESIS entries touching the line. Under ADR-tmprvith a line "
            "needs none; these are kept as they are.", ""]
    for a in accounts(entries, line):
        fm = entries[a]
        kind = ("the line's own" if a in heads else
                "a part of the line's own" if a in integrated(entries, heads)
                else "filed under " + as_list(fm.get("line"))[0])
        out.append(f"- {a}, {kind}, {fm.get('status')}, last revised "
                   f"{last_revised(fm)}: {title(entries, a)}")
    if heads:
        out.append(f"- In force members in the line's own account(s): "
                   f"{cov['in_force_covered']} of {cov['in_force']}.")
    out += ["", "The line's chains of support are in `docs/argument-lines.md`.",
            ""]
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
