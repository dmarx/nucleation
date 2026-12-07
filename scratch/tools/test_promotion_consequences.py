# scratch/tools/test_promotion_consequences.py: tests for the promotion lint-consequence check
# run: python3 -m pytest scratch/tools/test_promotion_consequences.py
"""Builds a tiny record in a temporary directory and checks which of lint's
failing patterns a proposed promotion would trip."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import promotion_consequences as pc  # noqa: E402


def entry(root: Path, code: str, status: str, **fields) -> None:
    d = {"CLAIM": "claims", "THEORY": "theory", "QUESTION": "questions",
         "CASE": "cases"}[code.split("-")[0]]
    lines = ["---", f"status: {status}", f"title: '{code}'"]
    for k, v in fields.items():
        lines.append(f"{k}:")
        lines += [f"- {x}" for x in v]
    lines += ["---", "", f"# {code}: {code}", ""]
    p = root / "record" / f"{d}.d" / f"{code}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines))


def test_clean_promotion_reports_nothing(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", rests_on=["CLAIM-2"])
    entry(tmp_path, "CLAIM-2", "Active")
    assert pc.consequences(tmp_path, ["CLAIM-1"]) == []


def test_premise_left_proposed_is_inverted(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", rests_on=["CLAIM-2"])
    entry(tmp_path, "CLAIM-2", "Proposed")
    assert pc.consequences(tmp_path, ["CLAIM-1"]) == [
        ("inverted_premise", "CLAIM-1", "CLAIM-2")]


def test_premise_promoted_in_the_same_batch_is_fine(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", rests_on=["CLAIM-2"])
    entry(tmp_path, "CLAIM-2", "Proposed")
    assert pc.consequences(tmp_path, ["CLAIM-1", "CLAIM-2"]) == []


def test_ground_left_proposed_is_inverted(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", grounds=["THEORY-5", "CASE-3"])
    entry(tmp_path, "THEORY-5", "Proposed")
    entry(tmp_path, "CASE-3", "Proposed")
    assert pc.consequences(tmp_path, ["CLAIM-1"]) == [
        ("inverted_ground", "CLAIM-1", "THEORY-5")]


def test_answer_to_open_question(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", answers=["QUESTION-9"])
    entry(tmp_path, "THEORY-4", "Proposed", answers=["QUESTION-9"])
    entry(tmp_path, "QUESTION-9", "Open")
    assert pc.consequences(tmp_path, ["CLAIM-1", "THEORY-4"]) == [
        ("answered_but_open", "CLAIM-1", "QUESTION-9"),
        ("answered_but_open_reading", "THEORY-4", "QUESTION-9")]


def test_answered_question_is_fine(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", answers=["QUESTION-9"])
    entry(tmp_path, "QUESTION-9", "Answered")
    assert pc.consequences(tmp_path, ["CLAIM-1"]) == []


def test_formerly_alias_resolves(tmp_path):
    entry(tmp_path, "CLAIM-1", "Proposed", rests_on=["CLAIM-tmpabcde"])
    entry(tmp_path, "CLAIM-2", "Proposed", formerly=["CLAIM-tmpabcde"])
    assert pc.consequences(tmp_path, ["CLAIM-1"]) == [
        ("inverted_premise", "CLAIM-1", "CLAIM-2")]
