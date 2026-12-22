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
