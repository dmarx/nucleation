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
    # through the chain, as luria's pending report counts: CLAIM-2 and
    # CLAIM-3 rest on CLAIM-1, and CLAIM-5 rests on CLAIM-3
    assert r["CLAIM-1"] == 3 and r["CLAIM-3"] == 1
    assert lv.reliance(_entries(), direct=True)["CLAIM-1"] == 2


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
    assert "## Clusters" not in out


def test_render_lists_every_member_with_relations_inside_the_line():
    out = lv.render(_entries(), "l", generated="2026-12-02")
    assert "## All members" in out
    assert "- CLAIM-2, Proposed, 0 rest on it:  [rests_on CLAIM-1]" in out
    assert "CLAIM-5" not in out.split("## All members")[1]


def test_render_shows_a_members_other_lines():
    e = _entries()
    e["CLAIM-2"]["line"] = ["l", "other"]
    out = lv.render(e, "l", generated="2026-12-02")
    assert "(also: other)" in out


def test_readings_attach_members_and_questions():
    e = _entries()
    e["THEORY-1"] = {"status": "Active", "bears_on": ["QUESTION-1"]}
    e["CLAIM-3"]["grounds"] = ["THEORY-1"]
    r = lv.readings(e, "l")
    assert r["THEORY-1"] == ["CLAIM-3", "QUESTION-1"]
    assert lv.attachment(e, "l")["QUESTION-1"] == (1, 0)


def test_attachment_flags_members_pointing_off_the_line():
    att = lv.attachment(_entries(), "l")
    assert att["CLAIM-3"] == (1, 1)      # rests on CLAIM-1; CLAIM-5 rests on it
    assert att["QUESTION-1"] == (0, 0)
    assert att["CLAIM-1"] == (2, 0)      # CLAIM-2 and CLAIM-3 rest on it


def test_promotion_candidates_and_derived_members():
    e = _entries()
    e["CLAIM-2"]["warrant"] = "demonstrated"
    for i in range(10, 15):
        e[f"CLAIM-{i}"] = {"status": "Active", "line": ["x"],
                           "rests_on": ["CLAIM-2"]}
    out = lv.render(e, "l", generated="2026-12-02")
    assert "Promotion candidates (Proposed, 5 or more rest on it): CLAIM-2." in out
    assert "## Derived but not yet adopted" in out
    assert "- CLAIM-2 (5 rest on it)" in out


def test_open_questions_show_bearing_claims_beside_answers():
    e = _entries()
    e["CLAIM-2"]["bears_on"] = ["QUESTION-1"]
    out = lv.render(e, "l", generated="2026-12-02")
    assert "QUESTION-1" in out and "bearing on it: CLAIM-2" in out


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
    assert lv.adr085_lines(e, "CLAIM-1") == {"a"}        # answers Q1, first line a
    assert lv.adr085_lines(e, "QUESTION-2") == {"a"}     # refines a question
    assert lv.adr085_lines(e, "CLAIM-2") == {"b"}        # objects to CLAIM-1 (first b)


def test_adr085_ignores_dependency_complements_term_refines_and_the_exception():
    e = _adr085_entries()
    assert lv.adr085_lines(e, "CLAIM-3") == set()        # complements, uses
    assert lv.adr085_lines(e, "TERM-2") == set()         # refines between terms
    assert lv.adr085_lines(e, "CLAIM-534") == set()      # recorded exception


def test_adr085_protects_a_line_from_being_dropped():
    e = _adr085_entries()
    assert lv.protected(e, "CLAIM-1", "a")
    assert not lv.protected(e, "CLAIM-1", "b")


def test_render_reports_missing_and_implied_lines():
    e = _adr085_entries()
    out = lv.render(e, "a", generated="2026-12-02")
    assert "## Lines implied by ADR-085" in out
    assert "CLAIM-1" in out.split("## Lines implied by ADR-085")[1]
