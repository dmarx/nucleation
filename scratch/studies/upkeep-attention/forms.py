# scratch/studies/upkeep-attention/forms.py
import os
"""Occasion (from the commit subject) and form (from the diff) of each
substantive revision CASE-307's classifier counts."""
import json, re, sys
sys.path.insert(0, '.')
from difftool import change

OCC = [
 ("sweep", r"sweep|rename|migration|split the claims adr|fix docs-check|a synthesis is an account|backfill|vocabulary"),
 ("review", r"status review|status pass|promot|title sample for review|as batch|batch \d+ of the|audit of|review of \d{4}|accept adr"),
 ("defect-review", r"defect|synthesis review|review of #|a's review|owner's review|replies to the \d+ objections|lead's audit|counterpoint|revise after review|corrections from|fixes from"),
 ("ruling", r"ruling|owner's|at the owner|narrow|restate|rewrite|correct|withdraw|define|ground the"),
 ("reading", r"\bread\b|readings|register|wave|connections from|bibliograph|literature"),
 ("exchange", r"exchange|reconstruct|\bu\d+|draft of|wip|branch of|owner turns|session"),
]
def occasion(s):
    s = s.lower()
    for k, p in OCC:
        if re.search(p, s): return k
    return "other"

VOCAB = re.compile(r"endors|conferral|ascendan|dominance|potential|scale separation|dear", re.I)
READST = re.compile(r"deferred|registered|not read|unread|read in full|read on|read 20|skimmed|unfetched|unavailable", re.I)
STAT = re.compile(r"proposed|active|\bheld\b|offered|adopt|superseded|rejected|owner's call|promot|candidate", re.I)
REL = re.compile(r"answers|bears on|supports|grounds|rests on|corroborat|objects|cites|uses|parallel|instance of", re.I)

def form(ch):
    if not ch: return "none"
    keys = list(ch)
    pairs = [p for k in keys for p in ch[k]]
    txt = " ".join(a + " " + b for a, b in pairs)
    small = sum(len(a.split()) + len(b.split()) for a, b in pairs) <= 30
    if all(k.startswith("+sec:") for k in keys):
        h = keys[0][5:].lower()
        if "admission" in h: return "section:admission"
        if "reframing" in h: return "section:reframing"
        return "section:added"
    if keys == ["field:warrant"] or keys == ["field:role"]: return "field:warrant-or-role"
    if small and VOCAB.search(txt): return "vocabulary"
    if small and READST.search(txt): return "cited-reading-state"
    if small and STAT.search(txt): return "status-wording"
    if small and REL.search(txt): return "relation-wording"
    if small and "@CODE" in txt: return "pointer"
    if small: return "small-edit"
    return "content"

if __name__ == "__main__":
    R = json.load(open(os.path.join(os.environ.get("DATA", "data"), "revisions.json")))
    out = {}
    for i, r in enumerate(R):
        if r["kind"] != "substantive": continue
        out[i] = {"occasion": occasion(r["s"]), "form": form(change(r))}
    json.dump(out, open(os.path.join(os.environ.get("DATA", "data"), "forms.json"), "w"))
    from collections import Counter
    print(Counter(v["occasion"] for v in out.values()))
    print(Counter(v["form"] for v in out.values()))
