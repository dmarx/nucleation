# scratch/tools/test_note_bearings.py: tests for deriving a NOTE's `bears_on` from its bearing section
# run, from the repository root: python3 -m pytest scratch/tools/test_note_bearings.py
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import note_bearings as na  # noqa: E402

NOTE = """---
status: Read
paper: LIT-0001
summary: >-
  A reading.
---
# NOTE-0009: A reading

## Bearing on the record

- **[CLAIM-478](../claims.d/CLAIM-478.md): supports.** Text naming CLAIM-999 in passing.
  - **QUESTION-111** a sub-bullet, not a bearing of its own.
- **[LIT-0002](../literature.d/LIT-0002.md) and [THEORY-282](../theory.d/THEORY-282.md).** Context and a reading.
- **CLAIM-581, CLAIM-591: none.**
- **NOTE-0009 itself.** Never bears on itself.

## Open questions

- **CLAIM-777** is outside the section.
"""


def test_codes_lead_each_bullet_of_the_bearing_section():
    assert na.bearings(NOTE, "NOTE-0009") == ["CLAIM-478", "THEORY-282", "CLAIM-581", "CLAIM-591"]


def test_missing_field_is_written_once_at_the_end_of_the_frontmatter():
    out = na.with_field(NOTE, ["CLAIM-478", "THEORY-282"])
    assert "  A reading.\nbears_on:\n- CLAIM-478\n- THEORY-282\n---\n" in out
    assert na.with_field(out, ["CLAIM-478"]) == out


def test_field_read_back():
    out = na.with_field(NOTE, ["CLAIM-478"])
    assert na.field(out) == ["CLAIM-478"]
    assert na.field(NOTE) == []


def test_check_names_a_bearing_the_field_lacks(tmp_path):
    d = tmp_path / "record" / "notes.d"
    d.mkdir(parents=True)
    (tmp_path / "record" / "claims.d").mkdir()
    for c in ("CLAIM-478", "CLAIM-581", "CLAIM-591"):
        (tmp_path / "record" / "claims.d" / f"{c}.md").write_text("x")
    (d / "NOTE-0009.md").write_text(na.with_field(NOTE, ["CLAIM-478"]))
    missing = na.check(tmp_path)
    assert missing == {"NOTE-0009": ["CLAIM-581", "CLAIM-591"]}


WRAPPED = """---
status: Read
bears_on:
- THEORY-214
---
# NOTE-0010: A reading whose bearings were partly backfilled

## Bearing on the record

- **[CLAIM-478](../claims.d/CLAIM-478.md): rate-induced tipping is the failure of the separation
  the claim relies on.** Text naming CLAIM-999 in passing.
- [THEORY-857](../theory.d/THEORY-857.md) and [CASE-111](../cases.d/CASE-111.md) hold C2; [CLAIM-888](../claims.d/CLAIM-888.md) is only mentioned.
- [LIT-0002](../literature.d/LIT-0002.md)'s summary is fair.
- **[THEORY-214](../theory.d/THEORY-214.md).** Already in the field.
- Plain prose naming CLAIM-777 leads with no code.
"""


def test_a_bold_lead_that_wraps_onto_a_second_line_counts():
    assert "CLAIM-478" in na.bearings(WRAPPED, "NOTE-0010")
    assert "CLAIM-999" not in na.bearings(WRAPPED, "NOTE-0010")


def test_a_lead_of_plain_links_counts_up_to_the_first_text():
    codes = na.bearings(WRAPPED, "NOTE-0010")
    assert codes == ["CLAIM-478", "THEORY-857", "CASE-111", "THEORY-214"]


def test_write_adds_missing_codes_to_an_existing_field():
    out = na.with_field(WRAPPED, na.bearings(WRAPPED, "NOTE-0010"))
    assert na.field(out) == ["THEORY-214", "CLAIM-478", "THEORY-857", "CASE-111"]
    assert "bears_on:\n- THEORY-214\n- CLAIM-478\n- THEORY-857\n- CASE-111\n---\n" in out
    assert na.with_field(out, na.bearings(out, "NOTE-0010")) == out
