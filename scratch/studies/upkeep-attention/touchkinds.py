# scratch/studies/upkeep-attention/touchkinds.py
import os
"""Kind of every touch of a claim file (a non-mechanical change), for the
upkeep taxonomy: what the commit changed in the file."""
import json, sys, re
sys.path.insert(0, '.')
from difftool import get
from classify import split
CM = re.compile(r"<!--.*?-->", re.S); LK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
MEMBER = {"works", "line", "tags"}
REL = {"supports", "complements", "objected_by", "illustrated_by", "corroborated_by", "answers", "bears_on",
       "rests_on", "grounds", "uses", "objects_to", "illustrates", "corroborates", "presupposes", "qualifies",
       "extends", "rivals", "narrows", "instance_of", "applies", "answered_by", "supported_by"}
def kind(r):
    if r["kind"] == "substantive": return "substantive revision"
    if r["status_old"] != r["status_new"]: return "status change"
    if r["note_added"]: return "dated note added"
    a, b = get(r["old"]), get(r["new"]); fo, bo = split(a); fn, bn = split(b)
    ks = {k for k in set(fo) | set(fn) if fo.get(k) != fn.get(k) and k != "version"}
    if r["hist_added"] or "history" in ks: return "history item only"
    if r["changed_heads"]: return "dated note edited"
    if ks & {"warrant", "role"}: return "warrant or role backfill"
    if ks and ks <= MEMBER: return "membership (works, line, tags)"
    if ks and ks <= REL | MEMBER: return "relation field"
    if "status_note" in ks: return "status note"
    if ks: return "other frontmatter (summary, formerly, ...)"
    if CM.sub("", bo) == CM.sub("", bn): return "directive comment"
    if " ".join(LK.sub(r"\1", bo).split()) == " ".join(LK.sub(r"\1", bn).split()): return "link markup or rewrap"
    return "masked text (codes, H1, citation parentheses)"
if __name__ == "__main__":
    R = json.load(open(os.path.join(os.environ.get("DATA", "data"), "revisions.json")))
    K = {i: kind(r) for i, r in enumerate(R) if r["kind"] in ("substantive", "nonsubstantive")}
    json.dump(K, open(os.path.join(os.environ.get("DATA", "data"), "touchkinds.json"), "w"))
    from collections import Counter
    c = Counter(K.values()); n = len(K)
    for k, v in c.most_common(): print(f"{v:6} {v/n:5.1%} {k}")
