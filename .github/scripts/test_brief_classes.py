# .github/scripts/test_brief_classes.py: tests for the brief-classes check
# run: python3 -m pytest .github/scripts/test_brief_classes.py
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
import brief_classes as bc  # noqa: E402

DEFINED = {"all", "reader", "writer", "committer"}
POINTER = "\n# Brief: x\n\n**Standing instructions bind this brief** (...)\n"


def brief(status="current", classes="[all, reader]", body=POINTER) -> str:
    return f"---\nname: x\nstatus: {status}\nclasses: {classes}\n---\n{body}"


def test_good_brief_passes():
    assert bc.problems("x", brief(), DEFINED) == []


def test_missing_all_fails():
    assert bc.problems("x", brief(classes="[reader]"), DEFINED) == ["x: classes lacks `all`"]


def test_two_roles_fail():
    assert bc.problems("x", brief(classes="[all, reader, writer]"), DEFINED) == [
        "x: classes names no single role of ['committer', 'reader', 'writer']"]


def test_undefined_class_fails():
    assert bc.problems("x", brief(classes="[all, reader, poet]"), DEFINED) == [
        "x: class `poet` is not defined in the README"]


def test_missing_pointer_fails():
    assert bc.problems("x", brief(body="\n# Brief\n"), DEFINED) == [
        "x: no pointer to the standing instructions"]


def test_retired_brief_is_skipped():
    assert bc.problems("x", brief(status="retired", classes="[]", body=""), DEFINED) == []


def test_defined_classes_reads_headings():
    assert bc.defined_classes("## Standing\n\n### all\n\nx\n\n### reader\n") == {"all", "reader"}
