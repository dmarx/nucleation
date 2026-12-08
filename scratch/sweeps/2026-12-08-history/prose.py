# scratch/sweeps/2026-12-08-history/prose.py — drop citations of the superseded ADR-047, 104, 077
# and 076 from summaries, other prose fields and bodies, by strip.py's rules plus three for prose.
# Usage: prose.py <root> <sites.json> <left.jsonl> [--write]
import json, re, sys, collections, textwrap
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
import strip as S
C = S.C
LINK = re.compile(rf"\[({C})\]\([^)\s]*\)")
FIELDS = ("summary", "status_note", "promote_when", "defeated_if")
PROSE = [
  (rf"\bthe {C} kind-\d sweep\b", "the narrowing sweep"),
]
FLEX = [(re.compile(rx.replace(" ", r"\s+")), rep) for rx, rep in PROSE + S.RULES]
# a sentence opening "Under ADR-047 v4, it ..." opens "It ..."; its look-behind keeps its own spaces
FLEX.insert(1, (re.compile(rf"(?:^|(?<=[.!?])(?=\s))(\s*)Under\s+{S.TOK.replace(' ', r'\s+')},?\s+(\w)", re.M),
                lambda m: m.group(1) + m.group(2).upper()))

def strip_flex(text):
    n = LINK.sub(r"\1", text)
    for _ in range(3):
        for rx, rep in FLEX: n = rx.sub(rep, n)
    if n != text:
        n = re.sub(r" ?\(\s*\)", "", n)
    return n

def field_span(lines, key):
    k = next((i for i, l in enumerate(lines) if l.startswith(key + ":")), None)
    if k is None: return None
    e = next((j for j in range(k + 1, len(lines)) if lines[j] and not lines[j].startswith((" ", "\t"))), len(lines))
    return k, e

def rewrap_field(lines, key, text):
    k, e = field_span(lines, key)
    body = lines[k + 1:e]
    width = max([len(l) for l in body] + [80])
    out = textwrap.wrap(text, width=width, initial_indent="  ", subsequent_indent="  ",
                        break_on_hyphens=False, break_long_words=False)
    return lines[:k] + [key + ": >-"] + out + lines[e:]

def fences(text):
    spans, open_at = [], None
    for m in re.finditer(r"^(```|~~~)", text, re.M):
        if open_at is None: open_at = m.start()
        else: spans.append((open_at, m.end())); open_at = None
    return spans

root = Path(sys.argv[1]); sites = json.load(open(sys.argv[2])); left = open(sys.argv[3], "w")
write = "--write" in sys.argv
KEEP = ("theory.d", "questions.d", "claims.d", "syntheses.d", "cases.d", "notes.d")
paths = sorted({s["path"] for s in sites if s["path"].startswith("record/") and s["path"].split("/")[1] in KEEP})
stats = collections.Counter()
for path in paths:
    p = root / path; t = p.read_text(encoding="utf-8")
    end = t.find("\n---\n", 4); fm, body = t[4:end], t[end + 5:]
    meta = yaml.safe_load(fm); lines = fm.split("\n"); want = dict(meta); ack = set()
    for key in FIELDS:
        v = meta.get(key)
        if not isinstance(v, str) or not re.search(C, v): continue
        flat = " ".join(v.split()) if "\n" not in v.strip() else None
        new = S.strip(strip_flex(flat)) if flat is not None else None
        if new is None:
            ack |= set(re.findall(C, v)); stats["left:" + key] += 1
            left.write(json.dumps({"path": path, "where": key, "text": " ".join(v.split())}) + "\n"); continue
        lines = rewrap_field(lines, key, new); want[key] = new; stats["stripped:" + key] += 1
    new_fm = "\n".join(lines)
    assert yaml.safe_load(new_fm) == want, path
    # body: paragraph by paragraph, outside fenced blocks
    fs = fences(body); parts = re.split(r"(\n\s*\n)", body); pos = 0; out = []
    for part in parts:
        a, b = pos, pos + len(part); pos = b
        if not re.search(C, part) or any(x <= a < y for x, y in fs):
            if re.search(C, part): ack |= set(re.findall(C, part)); stats["left:fenced"] += 1
            out.append(part); continue
        new = strip_flex(part)
        if re.search(C, new):
            ack |= set(re.findall(C, LINK.sub(r"\1", part))); stats["left:body"] += 1
            left.write(json.dumps({"path": path, "where": "body", "text": " ".join(part.split())[:600]}) + "\n")
            out.append(part); continue
        out.append(new); stats["stripped:body"] += 1
    new_body = "".join(out)
    if ack:
        new_body = (f"<!-- inactive-ok-file: {' '.join(sorted(ack))} — Superseded; the rule this entry's "
                    "standing was decided under, cited as its ground -->\n") + new_body
        stats["acknowledged files"] += 1
    new_t = "---\n" + new_fm + "\n---\n" + new_body
    if new_t != t:
        stats["files"] += 1
        if write: p.write_text(new_t, encoding="utf-8")
print(dict(stats))
