# Line views

Each file here is the output of `scratch/formal/line_view.py` for one
line, kept as the first application of ADR-tmprvith. A line view derives
from frontmatter what a line's account need not hold:
- the line's own accounts and its neighbours;
- coverage by its own account, and what was filed since;
- load-bearing members;
- open questions.

It decides nothing.

To regenerate one, run from the repository root:

    python3 -I scratch/formal/line_view.py <line> --generated YYYY-MM-DD > scratch/line-views/<line>.md

- `readiness.md`: generated 2026-12-02. A review of readiness starts from
  it.
- `readiness-account-after.md`: SYNTHESIS-031 rewritten as the decision
  would have it, argument only, with SYNTHESIS-124 joined as a third part.
  A demonstration, not a record revision.
- `readiness-before-after.md`: the two side by side, and what moved from
  the account into the view.
- `readiness-exec-from-view.md`: an executive summary of readiness
  written from the view and the member entries alone, with no account
  read: the owner's experiment of 2026-12-02. Members that do not belong
  to the line's story are listed under "Black sheep", each with a
  proposal. The file ends with notes on how the view served as a map.
- `transient-support-exec-from-view.md`: the same experiment on a sparse
  line, transient-support, with its black sheep and notes on the view as
  a map.
