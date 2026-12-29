# scratch/tools/test_short_labels.py
"""The short labels a graph node shows: proposing, checking and writing them."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import short_labels as sl  # noqa: E402

LIT = """---
number: {n}
status: 'Active'
title: '{title}'
version: 1
{extra}---

# {code}: {title}
"""


@pytest.fixture
def root(tmp_path):
    def doc(folder, code, title, extra=""):
        path = tmp_path / "record" / folder / f"{code}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LIT.format(n=int(code[-3:]), title=title, code=code, extra=extra))
    doc("literature.d", "LIT-001", "Adam: A Method", "short_label: 'Adam'\n")
    doc("literature.d", "LIT-002", "Decoupled Weight Decay",
        "summary: >-\n  Decouples decay.\nextends:\n- LIT-001\n")
    doc("claims.d", "CLAIM-001", "Use AdamW", "grounds:\n- LIT-002\nworks:\n- LIT-001\n")
    doc("notes.d", "NOTE-001", "Adam, read", "paper: LIT-001\n")
    return tmp_path


def problems(root, *rows):
    return [p for _, p in sl.problems(list(rows), sl.load(root))]


def test_a_good_label_has_no_problem(root):
    assert problems(root, ("LIT-002", "AdamW")) == []


def test_a_model_name_shaped_like_a_code_is_a_name(root):
    assert problems(root, ("LIT-002", "EAGLE-2 dynamic tree")) == []


@pytest.mark.parametrize("code, label, says", [
    ("LIT-002", "x" * 25, "25 characters"),
    ("LIT-002", "", "empty"),
    ("LIT-002", "Extends LIT-001", "names a code"),
    ("LIT-002", "Decay, decoupled.", "full stop"),
    ("LIT-002", "adam", "LIT-001"),            # taken, whatever its case
    ("LIT-999", "Nothing", "no such document"),
    ("NOTE-001", "Adam read", "its paper's"),
    ("LIT-001", "Adam optimizer", "already"),
])
def test_what_is_refused(root, code, label, says):
    found = problems(root, (code, label))
    assert len(found) == 1 and says in found[0]


def test_two_rows_may_not_share_a_label_within_a_kind(root):
    assert len(problems(root, ("LIT-002", "W"), ("LIT-002", "W"))) == 1   # one code twice
    assert problems(root, ("LIT-002", "AdamW"), ("CLAIM-001", "AdamW")) == []


def test_apply_writes_after_the_title_and_changes_nothing_else(root):
    path = root / "record/literature.d/LIT-002.md"
    before = path.read_text()
    sl.write([("LIT-002", "Decay: it's #1")], sl.load(root))
    after = path.read_text()
    assert sl.load(root)["LIT-002"].label == "Decay: it's #1"
    assert [l for l in after.splitlines() if "short_label" not in l] == before.splitlines()
    assert after.index("title:") < after.index("short_label:") < after.index("version:")


def test_apply_replaces_a_label(root):
    sl.write([("LIT-001", "Adam optimizer")], sl.load(root))
    text = (root / "record/literature.d/LIT-001.md").read_text()
    assert text.count("short_label:") == 1 and "Adam optimizer" in text


def test_a_title_over_several_lines_is_kept_whole(root):
    path = root / "record/literature.d/LIT-002.md"
    path.write_text(path.read_text().replace("title: 'Decoupled Weight Decay'",
                                             "title: >-\n  Decoupled\n  Weight Decay"))
    sl.write([("LIT-002", "AdamW")], sl.load(root))
    doc = sl.load(root)["LIT-002"]
    assert (doc.meta["title"], doc.label) == ("Decoupled Weight Decay", "AdamW")


def test_the_worksheet_shows_links_from_both_ends(root):
    sheet = sl.worksheet(["LIT-002"], sl.load(root))
    assert "Decoupled Weight Decay" in sheet and "Decouples decay." in sheet
    assert "- LIT-001 [Adam]: Adam: A Method (extends)" in sheet
    assert "- CLAIM-001: Use AdamW (its grounds)" in sheet


def test_the_worksheet_lists_a_document_linked_twice_once(root):
    docs = sl.load(root)
    docs["CLAIM-001"].meta["rests_on"] = ["LIT-002"]
    assert "- CLAIM-001: Use AdamW (its grounds, its rests_on)" in sl.worksheet(["LIT-002"], docs)


def test_a_field_the_graph_hides_is_not_a_link(root):
    assert "works" not in sl.worksheet(["CLAIM-001"], sl.load(root))


def test_a_long_summary_is_cut_and_its_links_flattened(root):
    docs = sl.load(root)
    docs["LIT-002"].meta["summary"] = "See [NOTE-001](../notes.d/NOTE-001.md). " + "word " * 300
    sheet = sl.worksheet(["LIT-002"], docs)
    assert "See NOTE-001. word" in sheet and "../notes.d" not in sheet and len(sheet) < 900


def test_the_most_linked_document_does_not_fill_the_sheet(root):
    docs = sl.load(root)
    for n in range(100, 130):
        docs[f"CLAIM-{n}"] = sl.Doc(f"CLAIM-{n}", None, {"title": "c", "grounds": ["LIT-002"]})
    sheet = sl.worksheet(["LIT-002"], docs)
    assert sheet.count("- CLAIM-") <= sl.MOST_LINKS and "more" in sheet


def test_a_works_sheet_leaves_out_its_own_reading(root):
    assert "NOTE-001" not in sl.worksheet(["LIT-001"], sl.load(root))


def test_missing_skips_the_kinds_that_take_no_label(root, monkeypatch, capsys):
    path = root / "record/lines.d/LINE-001.md"
    path.parent.mkdir(parents=True)
    path.write_text("---\nnumber: 1\ntitle: A line\n---\n")
    monkeypatch.chdir(root)
    sl.Cli().missing()
    out = capsys.readouterr().out.split()
    assert "LIT-002" in out and "LINE-001" not in out
