# scratch/manuscripts/character-that-changed-parties/analysis/rollcalls.py
"""Votes of Colmer, Lott, Whitten, Mitchell and Dawson on the roll calls in selection.csv.

python -I rollcalls.py --data DIR --out DIR
DIR holds Voteview's H075..H100 votes and rollcalls files and HSall_members.csv.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

import fire
from loguru import logger

HERE = Path(__file__).resolve().parent
WHO = {"Colmer": ("COLMER", "MS"), "Lott": ("LOTT, C", "MS"), "Whitten": ("WHITTEN", "MS"),
       "Mitchell": ("MITCHELL, Arthur", "IL"), "Dawson": ("DAWSON, William L", "IL")}
# Voteview cast codes; lower case marks a paired or announced position, which is not a vote.
CODE = {1: "Y", 2: "pY", 3: "aY", 4: "aN", 5: "pN", 6: "N", 7: "present", 8: "present", 9: "nv"}
SOUTH = {"VA", "NC", "SC", "GA", "FL", "AL", "MS", "LA", "TX", "AR", "TN"}  # the ex-Confederate states
# Rules for the totals: name -> test on a row of selection.csv.
RULES = {
    "strict: every approving roll call, core list": lambda s: s["tier"] == "core",
    "one vote per measure: the last, core list": lambda s: s["tier"] == "core" and s["last"] == "1",
    "narrow: bills only, one per measure": lambda s: s["tier"] == "core" and s["last"] == "1" and s["kind"] == "bill",
    "wide: core and broad, one per measure": lambda s: s["tier"] in ("core", "broad") and s["last"] == "1",
}


def rows(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, table):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    logger.info("wrote {} ({} rows)", path, len(table))


def compare_lott(chosen, votes, members):
    """How others voted on the measures of Lott's years: groups per roll call, then members by share opposed."""
    groups, record = [], defaultdict(list)
    for s in chosen:
        c, n = int(s["congress"]), s["roll"]
        if s["tier"] != "core" or c < 93:
            continue
        k = Counter()
        for i, x in votes[c][n].items():
            m = members[c].get(i)
            if not m or x not in (1, 6):
                continue
            side = "yes" if x == 1 else "no"
            party = {"100": "D", "200": "R"}.get(m["party_code"])
            region = "South" if m["state_abbrev"] in SOUTH else "other"
            k[f"{party}_{region}_{side}"] += 1
            if m["state_abbrev"] == "MS":
                k[f"MS_{party}_{side}"] += 1
            if s["last"] == "1":
                record[i, m["bioname"], m["state_abbrev"], party].append(side == "no")
        cols = [f"{p}_{r}_{v}" for p in "RD" for r in ("South", "other") for v in ("yes", "no")]
        cols += [f"MS_{p}_{v}" for p in "RD" for v in ("yes", "no")]
        groups.append({"congress": c, "roll": n, "date": s["date"], "bill": s["bill"], **{x: k[x] for x in cols}})
    ranked = [{"member": b, "state": st, "party": p, "south": st in SOUTH, "votes": len(v), "opposed": sum(v),
               "share_opposed": round(sum(v) / len(v), 3)} for (_, b, st, p), v in record.items() if len(v) >= 8]
    return groups, sorted(ranked, key=lambda r: -r["share_opposed"])


def main(data, out=HERE / "output", selection=HERE / "selection.csv"):
    data, out = Path(data), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    members = defaultdict(dict)
    for m in rows(data / "HSall_members.csv"):
        if m["chamber"] == "House":
            members[int(m["congress"])][m["icpsr"]] = m
    chosen = [s for s in rows(selection)]
    votes, calls = {}, {}
    for c in sorted({int(s["congress"]) for s in chosen}):
        want = {s["roll"] for s in chosen if int(s["congress"]) == c}
        votes[c] = defaultdict(dict)
        for v in rows(data / f"H{c:03d}_votes.csv"):
            n = v["rollnumber"].split(".")[0]
            if n in want:
                votes[c][n][v["icpsr"].split(".")[0]] = int(float(v["cast_code"]))
        calls[c] = {r["rollnumber"]: r for r in rows(data / f"H{c:03d}_rollcalls.csv")}

    table = []
    for s in chosen:
        c, n = int(s["congress"]), s["roll"]
        r = calls[c][n]
        if (r["date"], r["yea_count"], r["nay_count"]) != (s["date"], s["yeas"], s["nays"]):
            logger.warning("{}-{} does not match Voteview: {} {}-{}", c, n, r["date"], r["yea_count"], r["nay_count"])
        row = {k: s[k] for k in ("congress", "roll", "date", "bill", "stage", "tier", "last", "kind", "yeas", "nays")}
        for name, (start, state) in WHO.items():
            hit = [i for i, m in members[c].items()
                   if m["bioname"].startswith(start) and m["state_abbrev"] == state]
            cast = votes[c][n].get(hit[0]) if hit else None
            row[name] = CODE.get(cast, "") if cast else ""
        party = Counter()
        for i, x in votes[c][n].items():
            m = members[c].get(i)
            if m and x in CODE:
                party[m["party_code"], CODE[x]] += 1
        for code, label in (("200", "R"), ("100", "D")):
            row[f"{label}_yes"], row[f"{label}_no"] = party[code, "Y"], party[code, "N"]
            row[f"{label}_yes_with_pairs"] = sum(party[code, k] for k in ("Y", "pY", "aY"))
            row[f"{label}_no_with_pairs"] = sum(party[code, k] for k in ("N", "pN", "aN"))
        table.append(row)
    write(out / "member_votes.csv", table)

    groups, ranked = compare_lott(chosen, votes, members)
    write(out / "lott_years_groups.csv", groups)
    write(out / "lott_years_members.csv", ranked)

    totals = []
    for rule, test in RULES.items():
        picked = [t for t in table if test(t)]
        for name in WHO:
            k = Counter(t[name] for t in picked if t[name])
            totals.append({"rule": rule, "member": name, "roll_calls": sum(k.values()),
                           "yes": k["Y"], "no": k["N"], "paired_or_announced_yes": k["pY"] + k["aY"],
                           "paired_or_announced_no": k["pN"] + k["aN"], "no_position": k["nv"] + k["present"]})
    write(out / "totals.csv", totals)
    for t in totals:
        logger.info("{rule} | {member}: yes {yes}, no {no}, paired/announced yes {paired_or_announced_yes} "
                    "no {paired_or_announced_no}, none {no_position}", **t)


if __name__ == "__main__":
    fire.Fire(main)
