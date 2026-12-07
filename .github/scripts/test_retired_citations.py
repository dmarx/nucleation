# .github/scripts/test_retired_citations.py: tests for the retired-citation gate
# run: python3 -m pytest .github/scripts/test_retired_citations.py
from dataclasses import dataclass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
import retired_citations as rc  # noqa: E402


@dataclass
class Doc:
    code: str
    status: str


@dataclass
class Site:
    path: Path
    line: int

    def __str__(self) -> str:
        return f"{self.path}:{self.line}"


def test_retired_in_a_brief_fails():
    rows = [(Doc("ADR-047", "Superseded"), [Site(Path(".claude/briefs/x.md"), 3)], 0)]
    assert rc.failures(rows) == ["ADR-047 (Superseded) .claude/briefs/x.md:3"]


def test_proposed_in_a_brief_passes():
    rows = [(Doc("ADR-120", "Proposed"), [Site(Path(".claude/briefs/x.md"), 3)], 0)]
    assert rc.failures(rows) == []


def test_retired_in_the_record_is_left_to_the_warning():
    rows = [(Doc("CLAIM-1", "Rejected"), [Site(Path("record/claims.d/CLAIM-2.md"), 9)], 0)]
    assert rc.failures(rows) == []


def test_skills_and_views_are_gated():
    rows = [(Doc("CLAIM-1", "Rejected"),
             [Site(Path(".claude/skills/s/SKILL.md"), 1),
              Site(Path("record/views.d/v.md.j2"), 2)], 0)]
    assert rc.failures(rows) == ["CLAIM-1 (Rejected) .claude/skills/s/SKILL.md:1",
                                 "CLAIM-1 (Rejected) record/views.d/v.md.j2:2"]
