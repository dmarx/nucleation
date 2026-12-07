# scratch/tools/promotion_signals.py
# Evidence for a promotion review of the Proposed entries a manuscript cites,
# derived from the tree on each pass and kept nowhere (the promotion-review
# skill, step 1). It gathers and pre-sorts; it decides nothing.
# Usage: python3 -I scratch/tools/promotion_signals.py <repo root> <out.json>
import re, sys, json, pathlib, collections
import yaml

root = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
MS = root / "scratch/manuscripts"
# The manuscript text a membership sweep reads (ADR-178's {SOURCES}): the
# numbered sections, the README, OUTLINE and METHOD, and the apparatus.
DURABLE = re.compile(r"^(\d\d-.*|README|OUTLINE|METHOD)\.md$")
KINDS = ["CLAIM", "CASE", "TERM", "THEORY", "SYNTHESIS", "DISTINCTION", "ARG"]
IN_FORCE = {"Active", "Open", "Answered", "Current", "Accepted"}
RETIRED = {"Superseded", "Rejected", "Dissolved", "Retracted"}
RELIANCE = ["rests_on", "grounds", "uses", "presupposes"]
AGAINST = ["objects_to", "counterexample_to", "undercuts", "denies", "rivals"]
CODE = re.compile(r"\b(?:" + "|".join(KINDS) + r")-(?:\d+|tmp[0-9a-z]{5})\b")
VOICE_OTHER = re.compile(r"wording is (?:A|the reader|the assistant)|is A's|A's wording|"
                         r"adopting it is the owner|the reader's wording", re.I)
VOICE_OWNER = re.compile(r"the owner's (?:claim|wording|idea|own)|owner's voice", re.I)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


docs, alias = {}, {}
for p in root.glob("record/*.d/**/*.md"):
    t = p.read_text(errors="ignore")
    if not t.startswith("---"):
        continue
    try:
        m = yaml.safe_load(t[4:t.index("\n---\n", 4)]) or {}
    except Exception:
        continue
    docs[p.stem] = dict(meta=m, text=t, path=str(p.relative_to(root)))
    for old in as_list(m.get("formerly")):
        alias[str(old)] = p.stem

status = {c: str(d["meta"].get("status", "")) for c, d in docs.items()}
against = collections.defaultdict(list)  # target -> [(code, relation, status)]
for c, d in docs.items():
    for rel in AGAINST:
        for tgt in as_list(d["meta"].get(rel)):
            tgt = alias.get(str(tgt), str(tgt))
            against[tgt].append((c, rel, status.get(c, "")))

cites = collections.defaultdict(lambda: collections.defaultdict(set))
for p in MS.glob("*/**/*.md"):
    if not (DURABLE.match(p.name) or "apparatus" in p.parts):
        continue
    work = p.relative_to(MS).parts[0]
    for c in CODE.findall(p.read_text(errors="ignore")):
        cites[alias.get(c, c)][work].add(str(p.relative_to(MS)))

rows = {}
for c, works in cites.items():
    d = docs.get(c)
    if not d or status[c] != "Proposed":
        continue
    m, t = d["meta"], d["text"]
    kind = c.split("-")[0]
    deps = []
    for rel in RELIANCE:
        for x in as_list(m.get(rel)):
            x = alias.get(str(x), str(x))
            if CODE.fullmatch(x):
                deps.append((x, rel, status.get(x, "")))
    rows[c] = dict(
        code=c, kind=kind, title=str(m.get("title", "")), path=d["path"],
        works=sorted(works), files=sorted(set().union(*works.values())),
        n_files=len(set().union(*works.values())),
        voice="other" if VOICE_OTHER.search(t) else ("owner" if VOICE_OWNER.search(t) else "unmarked"),
        role=str(as_list(m.get("role"))[0]) if m.get("role") else "",
        warrant=str(m.get("warrant", "")),
        premises=deps,
        premises_proposed=[x for x, _, s in deps if s == "Proposed"],
        premises_retired=[x for x, _, s in deps if s in RETIRED],
        against_in_force=[a for a in against[c] if a[2] in IN_FORCE],
        against_proposed=[a for a in against[c] if a[2] == "Proposed"],
        notes=re.findall(r"^## (Note of .*)$", t, re.M),
        has_promote_when=bool(m.get("promote_when")),
        has_defeated_if=bool(m.get("defeated_if")),
        status_note=str(m.get("status_note", ""))[:300],
    )

# Pre-sort. "promote" is a proposal, never a verdict: the look reads it too.
promote_set = set()
changed = True
def clean(r):
    return (r["kind"] in ("CLAIM", "CASE", "TERM", "DISTINCTION", "THEORY")
            and (r["kind"] != "CLAIM" or r["role"] in ("thesis", ""))
            and not r["against_in_force"] and not r["premises_retired"])
while changed:  # premises promoted in this pass count as in force
    changed = False
    for c, r in rows.items():
        if c in promote_set or not clean(r):
            continue
        if all(x in promote_set or status.get(x) in IN_FORCE for x, _, _ in r["premises"]):
            promote_set.add(c); changed = True
for c, r in rows.items():
    if c in promote_set:
        r["sort"] = "promote"
    elif r["premises_retired"] or r["against_in_force"] or r["kind"] in ("ARG", "SYNTHESIS") or not clean(r):
        r["sort"] = "look"
    else:
        r["sort"] = "blocked"  # rests on a Proposed entry outside the pass

# Premises outside the pass that block a cited entry.
blockers = collections.Counter()
for r in rows.values():
    if r["sort"] == "blocked":
        for x in r["premises_proposed"]:
            if x not in rows:
                blockers[x] += 1

out.write_text(json.dumps(dict(
    rows=rows,
    blockers={c: dict(n=n, title=str(docs[c]["meta"].get("title", "")), kind=c.split("-")[0])
              for c, n in blockers.most_common() if c in docs},
    counts=collections.Counter(r["sort"] for r in rows.values()),
), indent=1, default=list))
print(json.dumps(collections.Counter((r["sort"], r["kind"]) for r in rows.values()).most_common(), default=str))
print("blocking premises outside the pass:", len(blockers))
