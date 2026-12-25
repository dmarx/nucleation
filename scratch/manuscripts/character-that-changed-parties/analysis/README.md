<!-- scratch/manuscripts/character-that-changed-parties/analysis/README.md -->
# The counts behind section 5

**Question.** Did a pattern of votes on civil rights stay with a Mississippi House seat when the seat changed parties, and did segregationist answers stay together among white Southerners who changed theirs?

**Data** (accessed 24 December 2026; not included here)

- Voteview, 75th to 100th House. Members' votes and roll calls: `https://voteview.com/static/data/out/votes/H075_votes.csv` and `https://voteview.com/static/data/out/rollcalls/H075_rollcalls.csv`, and so on to `H100`. Members: `https://voteview.com/static/data/out/members/HSall_members.csv`. Put all of them in one directory.
- General Social Survey cumulative file 1972–2024, release 3a, Stata (`gss7224_r3a.dta`, 598 MB), from `https://gss.norc.org`.

**To run** (Python 3 with `pandas`, `pyreadstat`, `loguru`, `fire`)

    python -I rollcalls.py --data VOTEVIEW_DIR
    python -I survey.py --data GSS_DIR

Tables go to `output/`, or to the directory given as `--out`.

**The selection.** `selection.csv` was drawn up from the roll-call descriptions and Voteview's issue codes before anyone's votes were read. Afterwards only four miscopied tallies were corrected.

- `tier`: `core` meets the rule (the House finally approved a measure mainly about racial discrimination or the enforcement of civil rights); `broad` is a neighbouring subject; `reversed` is an anti-busing bill, on which a yes limits enforcement; `no` is a near miss, with the reason.
- `last` is 1 for the House's last approving roll call on a measure. `kind` separates bills from riders and votes on commissions.
- Voteview mislabels one vote. Roll 360 of the 92nd Congress (8 March 1972, 303–110) is described as an aeronautical exposition. The *Congressional Record* (1972, part 6, Roll No. 67) shows that it is the conference report on the Equal Employment Opportunity Act.
- As a check for other mislabelled votes, every approving roll call on which most Southern Democrats opposed most Northern Democrats and Republicans was read. None had to be added. Measures passed by voice are not covered.
- The `broad` tier is a judgement and is not exhaustive: a 1983 vote on minority enterprise pilot programmes (98th, roll 225), for one, is not in it.

**Notes.** A paired or announced position is reported apart from a vote, and an absence is neither. Survey percentages use the weight `WTSSPS`. The public file gives census divisions and no states, so the eleven ex-Confederate states cannot be separated from the census South; the two South Central divisions are shown as a partial check.
