# scratch/sweeps/2026-12-08-history/strip.py — drop citations of the superseded decisions the
# lint warns about from a history note, keeping the rest of the note. Returns None when a
# citation is left that no rule takes (that item is left for a hand edit).
import re
C = r"ADR-(?:047|104|077|076)"
SUF = r"(?:,? (?:v\d+(?: and v\d+)?|kind \d+|§\d+(?:\.\d+)*))?"
TOK = C + SUF
RULES = [
  # a whole parenthetical that is only the citation: " (ADR-047 v3)", " (ADR-047, kind 3)"
  (rf" \({TOK}(?:, [\w-]+ sweep)?\)", ""),
  # an element of a parenthetical list, last or not: "(batch 022, ADR-047 v3)", "(ADR-057; ADR-047)"
  (rf"(?:, |; ){TOK}(?=[);])", ""),
  # the last element of a ruling's list, before its colon or full stop: "; ADR-065; ADR-047, kind 3."
  (rf"(?:, |; ){TOK}(?: kinds? \d+(?: and \d+)?(?: for the narrowing)?)?(?=[.:)])", ""),
  (rf"(?<=\(){TOK}(?: kinds? \d+(?: and \d+)?)?, (?=ADR-)", ""),
  (rf"(?:, |; )(?:and )?{TOK}(?=\))", ""),
  (rf"(?<=\(){TOK}(?:; |, )", ""),
  (rf"(?<=\()(?:{TOK} and |{TOK}, ){C}{SUF}(?:; |, )?", ""),
  # "(ADR-047's kind 2)": the kind alone says nothing once the code is gone
  (rf" \({C}'s kind \d+\)", ""),
  # "; ADR-047's kind 2, the record's own ..." -> "; the record's own ..."
  (rf"\b{C}'s kind \d+, ", ""),
  # ", under ADR-047 v3." -> "." (the comma goes with the clause)
  (rf", (?:under|per|by) {TOK}(?=[.;:)])", ""),
  # possessives: "ADR-047's evidence ruling" -> "the evidence ruling"
  (rf"\b{C}'s\b", "the"),
  # "under ADR-047 v3", "as ADR-076's demonstration" handled above; "under ADR-047 and ADR-065"
  (rf" under {TOK} and (?=ADR-)", " under "),
  (rf" (?:under|per|by) {TOK}(?=[.,;:)])", ""),
  (rf" (?:under|per|by) {TOK} ", " "),
  (rf"\b{TOK} and (?=ADR-)", ""),
  (rf" and {TOK}(?=[),.;])", ""),
]
def strip(note: str) -> str | None:
    n = note
    for _ in range(3):
        for rx, rep in RULES:
            n = re.sub(rx, rep, n)
    # tidy only what a removal can leave: an empty pair, a doubled space
    if n != note:
        n = re.sub(r" ?\(\s*\)", "", n)
        n = re.sub(r"(?<=\S)  (?=\S)", " ", n) if "  " not in note else n
    return None if re.search(C, n) else n
