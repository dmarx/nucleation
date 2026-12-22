<!-- scratch/studies/upkeep-attention/README.md: the materials of CASE-tmpupk02 -->
# Touches, upkeep and revisions of claims with inbound edges

The study filed as CASE-tmpupk02 (2026-12-21), for the owner's question of
whether the workflow's notes make settled claims look revised, and for
LEAD-502's hand-checked sample of note kinds. `classify.py`, `extract.py` and
`analyze.py` are LEAD-199's (`scratch/studies/lead-199/`), extended.

## Rerun

On a full clone of the repository (the session's checkout is shallow):

    git clone --bare --single-branch -b staging <repo> /tmp/nuc
    REF=staging python3 -I extract.py /tmp/nuc data      # revisions.json, edges.json, population.json
    REPO=/tmp/nuc DATA=data python3 touchkinds.py         # touch_kinds.txt: what each touch changed
    REPO=/tmp/nuc DATA=data python3 forms.py              # occasion and form of each substantive revision
    DATA=data python3 per_touch.py                        # revisions per touch, cited against uncited
    DATA=data B=300 python3 analyze.py                    # CASE-307's rates

`analyze.py` reads `DATA` and, with `EXCL=note`, drops substantive revisions
made in a commit that also added a dated note or history item. The
per-kind rate tables were made by rewriting `revisions.json` so that only
one touch kind (or occasion, or form) counts as an event, then running
`analyze.py` on each copy.

`notekinds.py NOTES.json OUT.json` sorts the dated notes parsed from the
tree into eleven kinds.

## Files

- `table.txt`: CASE-307's ratio rerun, early window (to 2026-11-22) and full, with and without revisions co-committed with a note or history item.
- `touch_kinds.txt`, `touch_ratios.txt`: touches by kind, and each kind's rate ratio.
- `forms_table.txt`: substantive revisions by occasion and form, and their ratios.
- `sample_key.json`, `labels-a.txt`, `labels-b.txt`, `handcheck.txt`: the sorter's kinds for the 154 sampled notes, the two workers' blind labels (`Snnn | kind | upkeep | elsewhere | reason`), and their comparison. The workers' reports are on `claude/workers/note-kinds-a` and `-b`.

## Findings

See CASE-tmpupk02. In short:
- Cited claims are touched 1.65 times as often.
- A touch is no likelier to revise them (OR 0.93 [0.77, 1.10]).
- The touches that concentrate most are converse relations, dated notes and membership.
