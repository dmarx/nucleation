# scratch/formal/test_adr085.py
"""Tests for adr085.py: `python3 -I -m pytest scratch/formal/test_adr085.py`.
Moved from test_line_view.py when line_view.py was retired."""
import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "adr085", pathlib.Path(__file__).with_name("adr085.py"))
adr085 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(adr085)


def _adr085_entries():
    return {
        "QUESTION-1": {"status": "Open", "line": ["a", "b"]},
        "QUESTION-2": {"status": "Open", "line": ["c"], "refines": ["QUESTION-1"]},
        "CLAIM-1": {"status": "Proposed", "line": ["b"], "answers": ["QUESTION-1"]},
        "CLAIM-2": {"status": "Proposed", "line": ["c"], "objects_to": ["CLAIM-1"],
                    "rests_on": ["CLAIM-1"]},
        "CLAIM-3": {"status": "Proposed", "line": ["c"], "complements": ["CLAIM-1"],
                    "uses": ["CLAIM-1"]},
        "TERM-1": {"status": "Active", "line": ["c"]},
        "TERM-2": {"status": "Active", "line": ["d"], "refines": ["TERM-1"]},
        "CLAIM-534": {"status": "Proposed", "line": ["x"], "bears_on": ["QUESTION-1"]},
    }


def test_adr085_takes_the_targets_first_line_in_one_step():
    e = _adr085_entries()
    assert adr085.adr085_lines(e, "CLAIM-1") == {"a"}        # answers Q1, first line a
    assert adr085.adr085_lines(e, "QUESTION-2") == {"a"}     # refines a question
    assert adr085.adr085_lines(e, "CLAIM-2") == {"b"}        # objects to CLAIM-1 (first b)


def test_adr085_ignores_dependency_complements_term_refines_and_the_exception():
    e = _adr085_entries()
    assert adr085.adr085_lines(e, "CLAIM-3") == set()        # complements, uses
    assert adr085.adr085_lines(e, "TERM-2") == set()         # refines between terms
    assert adr085.adr085_lines(e, "CLAIM-534") == set()      # recorded exception


def test_adr085_protects_a_line_from_being_dropped():
    e = _adr085_entries()
    assert adr085.protected(e, "CLAIM-1", "a")
    assert not adr085.protected(e, "CLAIM-1", "b")
