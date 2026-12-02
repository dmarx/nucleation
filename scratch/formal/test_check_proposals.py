# scratch/formal/test_check_proposals.py
"""Tests for check_proposals.py: `python3 -I -m pytest scratch/formal/test_check_proposals.py`."""
import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "check_proposals", pathlib.Path(__file__).with_name("check_proposals.py"))
cp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cp)

ENTRIES = {
    "QUESTION-1": {"status": "Open", "line": ["a"]},
    "CLAIM-1": {"status": "Proposed", "line": ["a", "b"], "answers": ["QUESTION-1"]},
    "CLAIM-2": {"status": "Proposed", "line": ["a", "b"]},
    "CLAIM-3": {"status": "Proposed", "line": ["b"]},
}


def test_parse_reads_drop_move_and_add(tmp_path):
    (tmp_path / "a.txt").write_text(
        "drop: CLAIM-1 CLAIM-2 | off topic\nkeep: QUESTION-1\n")
    (tmp_path / "b.txt").write_text(
        "move c: CLAIM-2 | belongs to c\nadd a: CLAIM-3 | also a\n")
    drops, adds = cp.parse(tmp_path)
    assert ("CLAIM-1", "a", "a") in drops and ("CLAIM-2", "b", "b") in drops
    assert ("CLAIM-2", "c", "b") in adds and ("CLAIM-3", "a", "b") in adds


def test_check_forbids_adr085_drops_and_finds_orphans():
    drops = [("CLAIM-1", "a", "a"), ("CLAIM-2", "a", "a"), ("CLAIM-2", "b", "b")]
    r = cp.check(ENTRIES, drops, [])
    assert [(c, l) for c, l, _ in r["forbidden"]] == [("CLAIM-1", "a")]
    assert r["orphans"] == ["CLAIM-2"]          # both summaries dropped their line
