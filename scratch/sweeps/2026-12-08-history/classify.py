# scratch/sweeps/2026-12-08-history/classify.py — the 2026-12-07 rules, plus membership and
# relation-retarget items, with the edit guard no longer tripped by "revised manuscript"
import json, re, sys, collections, importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("c0", Path(__file__).parents[1] / "2026-12-07-history/classify.py")
c0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c0)
RULES = c0.RULES + [
  ("metadata", r"^Joins the work [\w-]+ .*\bNo other change\.?$"),
  ("metadata", r"^(Its )?`?\w+`? (now )?(points to|names) .*\b(moved into the SYNTHESIS scheme|the synthesis)\b.*\b(No other change|text is unchanged|argument is unchanged)"),
  ("metadata", r"^\S+ moved into the SYNTHESIS scheme as \S+ \(ADR-07[67]\), so `\w+` names the synthesis\. No other change\.$"),
  # lines: which it carries, and in what order
  ("metadata", r"^Carries [\w-]+ after its own line\(s\)\b.*\bNo other change\.?$"),
  ("metadata", r"^Carries the new line [\w-]+ first\b.*\bNo other change\.?$"),
  ("metadata", r"^At the completion of the [\w-]+ split\b.*\bis now its first line\b.*\bNo other change\.?$"),
  # relations retargeted when the scheme of what they name changed
  ("metadata", r"^The syntheses this pointed at returned to CLAIM\b.*\bNo other change\.?$"),
  ("metadata", r"^Concludes SYNTHESIS-\d+, the synthesis \S+ was moved into .*The argument is unchanged\.$"),
]
# "revised manuscript" is a work's text, and "-correction" ends a line's or a work's
# name (self-correction, conditions-of-correction): neither is an edit of this entry.
EDIT = re.compile(c0.EDIT.pattern.replace(r"\brevis", r"\brevis(?!ed manuscript)")
                  .replace(r"\bcorrect", r"(?<![\w-])correct"), re.I)
def kind(note):
    n = " ".join(note.split())
    if EDIT.search(n): return "keep"
    for k, rx in RULES:
        if re.search(rx, n): return k
    return "keep"
if __name__ == "__main__":
    it = json.load(open(sys.argv[1]))
    c = collections.Counter()
    for i in it: i["kind"] = kind(i["note"]); c[i["kind"]] += 1
    print("by kind", dict(c))
    json.dump(it, open(sys.argv[2], "w"))
