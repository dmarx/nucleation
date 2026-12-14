# scratch/studies/lead-tmpyndan/test_git_attribution.py: tests for the git attribution parser
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from git_attribution import norm, parse_log  # noqa: E402


def test_parse_log_and_norm():
    log = [
        "@@@abc\t2026-12-01T10:00:00+00:00\tFile X (#12)\n",
        "diff --git a/record/claims.d/CLAIM-tmpabcde.md b/record/claims.d/CLAIM-tmpabcde.md\n",
        "+++ b/record/claims.d/CLAIM-tmpabcde.md\n",
        "+## Note of 2026-12-01: Smith (2020), read\n",
        "+plain line\n",
        "+++ /dev/null\n",
        "+## Note of 2026-12-02: ignored, file deleted\n",
    ]
    alias = {"CLAIM-tmpabcde": "CLAIM-7", "THEORY-tmpzzzzz": "THEORY-9"}
    got = list(parse_log(log, alias))
    assert got == [("abc", "2026-12-01T10:00:00+00:00", "File X (#12)", "CLAIM-7",
                    "2026-12-01", "smith (2020), read")]
    assert norm(": [THEORY-tmpzzzzz](../theory.d/THEORY-tmpzzzzz.md) read", alias) == "theory-9 read"
