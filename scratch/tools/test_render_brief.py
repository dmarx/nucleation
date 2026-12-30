# scratch/tools/test_render_brief.py: tests for rendering one brief for a run
# run, from the repository root: python3 -m pytest scratch/tools/test_render_brief.py
"""Renders a real brief from the tree, so it runs against luria.yaml and
the templates as they stand on the branch."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import render_brief as rb  # noqa: E402


def test_every_stub_reaches_the_publication(tmp_path):
    rb._copy_stubs(tmp_path)
    copied = {p.relative_to(tmp_path) for p in tmp_path.rglob("*.stub")}
    assert copied == {p.relative_to(rb.ROOT) for p in (rb.ROOT / "record").rglob("*.stub")}
    assert copied


def test_renders_with_its_standing_instructions():
    text = rb.render("promotion-look")
    assert "# A promotion review, one shard" in text
    assert "## Standing instructions" in text
    assert "Workers that read and report" in text      # the reader class
    assert "{{" not in text and "{%" not in text


def test_writer_gets_the_writer_class():
    text = rb.render("exchange-filing")
    assert "Workers that create or edit record entries" in text
    assert "Workers that read and report" not in text


def test_unknown_brief_is_refused():
    with pytest.raises(SystemExit):
        rb.render("no-such-brief")


def test_writes_the_file(tmp_path):
    out = tmp_path / "b.md"
    rb.main("owner-choice-lean", str(out))
    assert out.read_text().startswith("<!-- GENERATED")
