# Filing report: "Paper Neighborhood Overview", segment s3 (U5 to A10)

Brief: exchange-filing v5. Tree: /tmp/claude-0/s/977116762353/scratchpad/wt-pn (branch claude/exchange-paper-neighborhood). Nothing staged or committed there. Findings: s3.md beside this file.

## New entries (3)

- **CLAIM-tmpq5cus**, "The resources that make a system correctable need not be held by the system". Thesis, interpretive, **Proposed**. Its status_note says it rests on A's report of Ghazi et al. (COLT 2023), which is unread. A10 §1, A's wording. Relations: bears_on QUESTION-105; uses TERM-085. Ledger row 17.
- **CLAIM-tmpdcgjv**, "Correcting a present judgment does not require being able to reconstruct the corrected history". Thesis, **demonstrated, Active**. A10 §2 (partial vs full retroactivity) in A's wording. The construction is the assistant's gap fill (ADR-137), since A only cites the literature:
  - Two arrival orders, (5, 8) and (8, 5), keep the same correction-safe threshold state {5, 8} with r = 1.
  - After 8 is retracted, both give the same present answer.
  - They differ on the corrected past query "what was inferred after step 1".
  - Run with `python3 -I`; the numbers are in the body. Script: /tmp/claude-0/s/977116762353/scratchpad/s3chk/retro.py.
  - Relations: bears_on QUESTION-105; uses TERM-085. Ledger row 19.
- **QUESTION-tmp4p426**, "Under what structural conditions does one organization of distinctions confer a resource advantage over others that are equally sufficient for the same task and budget?". A8 §4, A's wording. Lines learned-structure and realizability. Ledger row 7.

Held-checks before filing: grep over the argument schemes for "resource advantage", correctability with distributed/external/environment, "reconstruct ... history/trajectory" and "counterfactual history". The nearest hits I opened do not state these ideas: SYNTHESIS-121, CLAIM-1200, CLAIM-1833, CLAIM-1755 and LEAD-357.

## Dated notes added (5), each headed "Note of 2026-12-09: the exchange "Paper Neighborhood Overview", ..."

- **QUESTION-524** (A8 §6, A10 §5): A's payoff V(q|S), flagged as schematic, one-step and with no equilibrium. The first-order vs developmental value split, set beside CLAIM-754 and CLAIM-1059. The 2x2 of fixed or adaptive queries against passive or adaptive targets, with CLAIM-1031 as the fourth cell. Added an inactive-ok directive for CLAIM-1059.
- **QUESTION-362** (A8 §8): generation without identification, and A's six-competence table, noting that its "resource" column names no resources. Added an inactive-ok directive for CASE-384.
- **CLAIM-761** (A10 §4, §8): A's "qualification of the stored-work thesis" read as a scope limit. Once read, the continual-learning bound would `bounds` this claim, not deny it. Also the breadth vs depth split of Palmarini et al.
- **CLAIM-571** (A8 §3): the gap A presents as new, "compactly representable without being efficiently discoverable", is this claim's gap between holding a target and reaching it. What A does add is lower bounds over whole classes of procedures, and the chain of four costs.
- **QUESTION-495** (A8 closing, A10 closing): the "complexity theory of becoming" and A's C_extend restate this question. The other four costs are mapped to QUESTION-110, QUESTION-105, CLAIM-1427 and CLAIM-571.

None of the notes changes a status, statement, relation or version. Every code cited was opened. All quoted text was checked by script against exchange.txt. The quotes that did not match were reworded or unquoted, and one is the question's own title.

## Skipped, and why

- N(n,r) claim; notes on QUESTION-110, QUESTION-105, QUESTION-112, CLAIM-758 and CLAIM-1427: assigned to s2.
- Ledger row 12 (the method of moving from separating cases to scaling laws): left for the curation entry, as assigned.
- **LEAD-295**: my ledger proposes no note on it. LEAD-295 is about retention policies on a snapshot of the record, and nothing in s3 bears on it.
- Notes the ledger proposed on entries not in the assignment, not filed. The lead may assign them:
  - LEAD-218: candidate literatures for the capability-trap model, such as exploration budgets and streaming bandits (row 10).
  - QUESTION-395: the computed reserve of r+1 witnesses (row 8; it overlaps s2's N(n,r)).
  - CLAIM-576: the four grades of possibility (row 6).
- DISTINCTIONs the ledger named as candidates, not filed (not in the assignment's list of kinds):
  - The four costs of A8 §3, binding CLAIM-571, CLAIM-1639 and CLAIM-567. Partly recorded in the CLAIM-571 note.
  - The 2x2 of A10 §5. Recorded in the QUESTION-524 note.
  - The five costs of A10. Recorded in the QUESTION-495 note.
- Works: none registered, as instructed.

## Findings for the lead

- Other filers' edits are in the tree: CLAIM-758, QUESTION-110 and QUESTION-112 show diffs that are not mine. I did not touch them.
- CLAIM-tmpdcgjv cites CLAIM-1427's least state for thresholds with one deletion (the top two). That is the r = 1 case of s2's N(n,r) claim. The lead may add `rests_on` to that claim once its temporary code is known.
- CLAIM-tmpq5cus could take `grounds` on a LIT for Ghazi et al. once it is registered.

## For the retro

- Went right: checking quotes by script, extracting every quoted string and searching for it in the normalized source, caught five quotes that were not verbatim. Four were my own phrasings in quotation marks.
- Went right: the retroactivity claim, which A only asserted, became a demonstrated entry from a four-line construction reusing the segment's threshold model.
- Went wrong (caught): the first draft named the construction's histories "A" and "B", which clashes with "A" as ChatGPT's voice. They are renamed H1 and H2. Worth a line in the brief: never use A or U as variable names.
- Theory dropped: I took "LEAD-295" in the assignment as something my ledger proposed. It proposes LEAD-218, so either one of the two codes is a typo or the item was meant for another filer.

## FILES

record/claims.d/CLAIM-tmpq5cus.md
record/claims.d/CLAIM-tmpdcgjv.md
record/questions.d/QUESTION-tmp4p426.md
record/questions.d/QUESTION-524.md
record/questions.d/QUESTION-362.md
record/questions.d/QUESTION-495.md
record/claims.d/CLAIM-571.md
record/claims.d/CLAIM-761.md

## Addendum, second assignment (after d581fa8619): three more dated notes

Each is headed "Note of 2026-12-09: the exchange "Paper Neighborhood Overview", ...". Each note's quotes were checked by script against exchange.txt. No status, statement, relation or version changed.

- **LEAD-218** (A8 §7, A10 §5): A's five design questions from active learning, exploration theory and streaming bandits. The fixed-target caution, which this lead's target already meets. A suggested control from robust streaming: the reinforced questioner with an unbounded capacity budget, to tell narrowing caused by the coupling from decay caused by the budget. That control is the assistant's suggestion.
- **QUESTION-395** (A8 §5, A10 §1): redundancy is relative to a query family and a transformation family. The threshold reserve is given as s2's CLAIM-tmp6fddv (r+1 largest). Also Dütting et al.'s summary size O(k + d log k / eps^2), as A reports it. What the note says this leaves open: the route moves the identification problem onto the declared disturbance family, and says nothing about cost or standing, which A concedes.
- **CLAIM-576** (A8 §3): A's four grades of possibility mapped onto this claim's three ways the repertoire changes. A gives no criterion between "inefficiently accessible" and "inaccessible". The note proposes CLAIM-571's bottleneck budget as that criterion.

For the retro (addendum): I loosened the quote check to ignore bullet markers so that a bulleted list quoted as running text would pass. That is a deliberate loosening, and the only one.

## FILES (addendum)

record/leads.d/LEAD-218.md
record/questions.d/QUESTION-395.md
record/claims.d/CLAIM-576.md
