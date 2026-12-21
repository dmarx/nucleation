# scratch/studies/upkeep-attention/notekinds.py
"""Kinds of the record's dated notes (LEAD-502), from heading and opening."""
import json, re, sys
from collections import Counter
L = lambda s: re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<!--.*?-->", "", s, flags=re.S))
def kind(head, body):
    h = L(head).lower(); b = L(body).strip(); bl = b.lower()[:600]; b0 = bl[:250]
    if re.search(r":\s*(answered|carried out|closed|withdrawn)\b", h) or re.search(r":\s*(done|status|promoted|accepted|reopened|active|superseded|retired|rejected)\b", h) or re.search(r"status review|promotion review", h):
        return "status-or-review"
    if re.search(r"now held|registered|split off|kept as history|filed as|moved to|now (cites|extends|bears|rests|grounds)|already held|not linked", h + " " + b0):
        return "pointer"
    if re.search(r"not reached|unavailable|unfetched|could not be (read|fetched|reached)", h + " " + b0):
        return "access-attempt"
    reading = re.search(r"\bread\b|reading|readings|\(\d{4}\)|et al", h) or re.search(r"^(from the reading|lit-\d+ is now read|read (on|in full|for))", bl)
    if reading:
        if re.search(r"no edge|no relation|\bbackground\b|a parallel|parallel, no|nothing (here|on this)|does not bear|no bearing", b0):
            return "reading:no-relation"
        return "reading:bearing"
    if re.search(r"the exchange|\bexchange\b|\ba\d+\b|\bu\d+\b", h):
        if re.search(r"cites this (claim|entry|question|reading|term|case)? ?(accurately|correctly)|cites it (accurately|correctly)", bl):
            return "exchange:citation-check"
        return "exchange:content"
    if re.search(r"\blead-\d+\b", h) or re.search(r"^(for|in) lead-\d+|^lead-\d+", bl):
        return "lead-run"
    if "the owner" in h:
        return "owner"
    if re.search(r"deriv|re-run|rerun|proof|warrant|test|check|simulat|computed|counted", h):
        return "derivation-or-test"
    return "development"
if __name__ == "__main__":
    N = json.load(open(sys.argv[1]))
    for n in N: n["kind"] = kind(n["head"], n["body"])
    json.dump(N, open(sys.argv[2], "w"))
    print(Counter(n["kind"] for n in N).most_common())
