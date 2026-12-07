# scratch/sweeps/2026-12-07-history/classify.py — sort history items into kinds by explicit rules; first match wins
import json, re, sys, collections
RULES = [
  # status-only: a status moved, nothing else (ADR-191: writes nothing)
  ("status", r"^(Active|Promoted|Retired|Rejected|Superseded|Deferred|Open|Answered|Done|Closed)\b.*\b(at the owner's word|status review|promotion review|adoption review|ruling|sweep)\b(?!.*\b(title|narrow|restat|reword|split|merg)\w*)"),
  ("status", r"^Status \w+ (→|->|to) \w+"),
  ("status", r"^(Promoted|Moved|Set) (to|from) (Active|Proposed|Deferred|Unavailable|Unfetched|Done|Answered|Superseded|Rejected)\b(?!.*\b(title|narrow|restat|reword)\w*)"),
  # a pointer to a dated note the body already carries
  ("note-pointer", r"^(A dated note|Dated note|Note of \d{4}-\d\d-\d\d)\b"),
  # metadata only: tags, lines, works, flags
  ("metadata", r"^(Tagged|Retagged|Joins the work|Leaves the work|Gains the line|Loses the line|Line [\w-]+ (replaced|added|dropped)|Flagged in|Unflagged|Carries [\w-]+ as)\b"),
  ("metadata", r"^At the line[ -]hygiene\b.*\bcarries\b"),
  ("metadata", r"^Moves from [\w-]+ to [\w-]+\b"),
  ("metadata", r"^Flagged at the\b.*\bNo other change"),
  ("status", r"^Set Current at\b.*\b(text|content) is unchanged"),
]
NOCHANGE = re.compile(r"(No other change|no other change|is unchanged|are unchanged|content is unchanged|No change of status or title)")
# An item that also records a revision of the text is never frivolous,
# whatever it opens with.
EDIT = re.compile(r"title is revised|title was|\brevis|\breword|\brewr[io]t|\bnarrow|now reads|\bcorrect|One sentence|sentence (was |is )?(added|changed|removed|dropped)|body now|summary now|\bstruck|\bamended|\bedited", re.I)
def kind(note):
    n = " ".join(note.split())
    if EDIT.search(n): return "keep"
    for k, rx in RULES:
        if re.search(rx, n): return k
    return "keep"
if __name__ == "__main__":
    it = [json.loads(l) for l in open(sys.argv[1])]
    c = collections.Counter(); last = collections.Counter(); nochg = collections.Counter()
    for i in it:
        k = kind(i["note"]); i["kind"] = k; c[k] += 1
        if i["i"] == i["n"] - 1 and (i["doc_version"] or 1) > 1: last[k] += 1
        if k == "keep" and NOCHANGE.search(i["note"]): nochg[" ".join(i["note"].split()[:3])] += 1
    print("by kind", dict(c)); print("of which last item on version>1 (lint keeps)", dict(last))
    print("kept items that say 'no other change', by opening:"); [print("  ", n, k) for k, n in nochg.most_common(25)]
    json.dump(it, open(sys.argv[2], "w"))
