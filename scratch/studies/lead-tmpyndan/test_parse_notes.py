# scratch/studies/lead-tmpyndan/test_parse_notes.py: tests for the note parser
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from parse_notes import rows  # noqa: E402


def test_rows(tmp_path):
    d = tmp_path / "claims.d"
    d.mkdir()
    (d / "CLAIM-1.md").write_text(
        "---\nstatus: Proposed\ndate: '2026-01-01'\n---\n\n# CLAIM-1: t\n\nbody words here\n\n"
        "## Note of 2026-02-01: A (2020), read\n\none two\n\n## Other\n\nx\n\n"
        "## Note of 2026-03-01\n\nthree\n"
    )
    rs = list(rows(tmp_path))
    assert [r["note_date"] for r in rs] == ["2026-02-01", "2026-03-01"]
    assert rs[0]["heading"] == "A (2020), read" and rs[1]["heading"] == ""
    assert rs[0]["body_words"] == 2 and rs[0]["n_notes"] == 2
    assert rs[0]["status"] == "Proposed" and rs[0]["created"] == "2026-01-01"
