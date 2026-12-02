# scratch/formal/test_line_view.py
"""Tests for line_view.py: run with `python3 -I -m pytest scratch/formal/test_line_view.py`."""
import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "line_view", pathlib.Path(__file__).with_name("line_view.py"))
lv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lv)


def _entries():
    return {
        "CLAIM-1": {"status": "Active", "line": ["l"], "date": "2026-11-01"},
        "CLAIM-2": {"status": "Proposed", "line": ["l"], "date": "2026-11-02",
                    "rests_on": ["CLAIM-1"]},
        "CLAIM-3": {"status": "Active", "line": ["l"], "date": "2026-11-20",
                    "rests_on": ["CLAIM-1"]},
        "CLAIM-4": {"status": "Superseded", "line": ["l"], "date": "2026-11-03"},
        "CLAIM-5": {"status": "Active", "line": ["other"], "date": "2026-11-03",
                    "rests_on": ["CLAIM-3"]},
        "QUESTION-1": {"status": "Open", "line": ["l"], "date": "2026-11-21"},
        "SYNTHESIS-2": {"status": "Proposed", "line": ["l"], "date": "2026-11-05",
                        "integrates": ["CLAIM-2", "CLAIM-4"]},
        "SYNTHESIS-3": {"status": "Proposed", "line": ["other", "l"],
                        "date": "2026-11-06", "integrates": ["QUESTION-1"]},
        "SYNTHESIS-4": {"status": "Superseded", "line": ["l"],
                        "date": "2026-10-01", "integrates": ["CLAIM-3"]},
        "SYNTHESIS-1": {"status": "Proposed", "line": ["l"], "date": "2026-11-04",
                        "history": [{"version": 2, "date": "2026-11-10"}],
                        "integrates": ["CLAIM-1", "SYNTHESIS-2"]},
    }


def test_in_force_by_scheme():
    assert lv.in_force("CLAIM-1", {"status": "Active"})
    assert not lv.in_force("CLAIM-2", {"status": "Proposed"})
    assert lv.in_force("QUESTION-1", {"status": "Open"})
    assert lv.in_force("SYNTHESIS-1", {"status": "Current"})


def test_members_excludes_accounts_and_other_lines():
    assert lv.members(_entries(), "l") == ["CLAIM-1", "CLAIM-2", "CLAIM-3",
                                           "CLAIM-4", "QUESTION-1"]


def test_integrated_closure_follows_part_accounts():
    assert lv.integrated(_entries(), ["SYNTHESIS-1"]) == {
        "CLAIM-1", "CLAIM-2", "CLAIM-4", "SYNTHESIS-2"}


def test_line_account_is_the_one_no_other_account_integrates():
    assert lv.line_accounts(_entries(), "l") == ["SYNTHESIS-1"]


def test_last_revised_reads_history():
    assert lv.last_revised(_entries()["SYNTHESIS-1"]) == "2026-11-10"


def test_reliance_counts_stored_premises():
    r = lv.reliance(_entries())
    assert r["CLAIM-1"] == 2 and r["CLAIM-3"] == 1


def test_coverage_reports_uncovered_in_force_and_filed_since():
    cov = lv.coverage(_entries(), "l")
    assert cov["in_force"] == 3            # CLAIM-1, CLAIM-3, QUESTION-1
    assert cov["in_force_covered"] == 1    # CLAIM-1
    assert cov["uncovered_in_force"] == ["CLAIM-3", "QUESTION-1"]
    assert cov["filed_since"] == ["CLAIM-3", "QUESTION-1"]
    assert cov["retired_integrated"] == ["CLAIM-4"]
    assert cov["elsewhere"] == ["QUESTION-1"]


def test_cross_line_and_retired_accounts_are_not_the_line_account():
    assert lv.accounts(_entries(), "l") == ["SYNTHESIS-1", "SYNTHESIS-2",
                                            "SYNTHESIS-3"]
    assert lv.accounts(_entries(), "l", retired=True) == ["SYNTHESIS-4"]
    assert lv.line_accounts(_entries(), "l") == ["SYNTHESIS-1"]


def test_render_names_the_line_and_its_account():
    out = lv.render(_entries(), "l", generated="2026-12-02")
    assert "# Line view: l" in out
    assert "SYNTHESIS-1" in out
    assert "CLAIM-3" in out


def test_render_lists_every_member_with_relations_inside_the_line():
    out = lv.render(_entries(), "l", generated="2026-12-02")
    assert "## All members" in out
    assert "- CLAIM-2, Proposed, 0 rest on it:  [rests_on CLAIM-1]" in out
    assert "CLAIM-5" not in out.split("## All members")[1]


def test_clusters_join_members_by_relations_inside_the_line():
    groups = lv.clusters(_entries(), "l")
    assert groups[0] == ["CLAIM-1", "CLAIM-2", "CLAIM-3"]
    assert ["QUESTION-1"] in groups and ["CLAIM-4"] in groups


def test_render_shows_a_members_other_lines():
    e = _entries()
    e["CLAIM-2"]["line"] = ["l", "other"]
    out = lv.render(e, "l", generated="2026-12-02")
    assert "(also: other)" in out
