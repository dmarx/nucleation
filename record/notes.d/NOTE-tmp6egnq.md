---
status: Read
paper: LIT-tmpq1jm6
title: 'Weiser — Program Slicing'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8: the IEEE TSE
    1984 article, pp. 352-357, every section, Table I and the references.
    Copy: https://se421-fall2018.github.io/resources/readings/WeiserStaticSlicing.pdf,
    a course's readings folder (ADR-074); an IEEE Xplore download with a
    university licence stamp. A scan with a text layer; the formulas for
    B_C and S_C^i (p. 354), Fig. 5 and parts of Table I are garbled in it,
    and the Table I figures below marked "scan" are read from a damaged
    layer. Not read: the 1981 ICSE first version, whose course copy at
    https://courses.cs.washington.edu/courses/cse503/11au/readings/weiser-slicing-icse81.pdf
    answered on 2026-12-13 with a redirect to the University of
    Washington's Shibboleth sign-in, a gate, not an open copy; not
    pursued. The IEEE Xplore copy, paywalled, was not tried.
date: '2026-12-13'
summary: >-
  Weiser's program slicing: what may be deleted from a program relative to
  a declared observation, defined by the behaviour preserved; the smallest
  such deletion is uncomputable and not unique, and dataflow computes a
  conservative one. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) on the forgetting line
  ([QUESTION-552](../questions.d/QUESTION-552.md)).
---

<!-- inactive-ok-file: CLAIM-1389 CLAIM-1412 CLAIM-1403 CLAIM-1365 CLAIM-1448 — Proposed; the forgetting line's claims this reading bears on -->

# NOTE-tmp6egnq: Weiser — Program Slicing

## Contribution

A criterion-relative, behaviour-preserving account of what in a program
can be deleted, with a proof that the least such deletion cannot be
computed and a sound over-approximation that can.

## Key results

- **A slice preserves a projection** (pp. 352-353). The criterion (i, V)
  "determines a projection function Proj_C which throws out of the state
  trajectory all ordered pairs except those starting with i, and from the
  remaining pairs throws out everything except values of variables in V."
  "A slice is now defined behaviorally as any subset of a program which
  preserves a specified projection of its behavior": obtainable by
  "deleting zero or more statements", and agreeing on the projection
  whenever the original halts.
- **Only halting runs** (footnote 1, p. 353): "there is no way to
  guarantee that a slice will fail to halt whenever the original program
  fails to halt."
- **The program is always a slice** (p. 353): "There is always at least
  one slice for a given slicing criterion-the program itself."
- **Minimality is undecidable, and not unique** (Theorem, p. 353): "There
  does not exist an algorithm to find statement-minimal slices for
  arbitrary programs"; "A similar argument demonstrates that
  statement-minimal slices are not unique."
- **Conservative slices** (p. 353): "Data flow analysis can be used to
  construct conservative slices, guaranteed to have the slice properties
  but with possibly too many statements."
- **Relevance, by data and by control** (pp. 353-354): if w is relevant
  after n and defined at n, "then w is no longer relevant and all the
  variables used to define w's value are relevant"; and "any branch
  statement which can choose to execute or not execute some statement in
  S_C should also be in the slice."
- **Least fixed point** (p. 354): R_C and S_C "are nondecreasing subsets
  and are bounded above by the set of variables and set of program
  statements, respectively. Therefore, each has a least fixed point".
- **Slices combine by union** (p. 354): S⟨i, A⟩ ∪ S⟨i, B⟩ = S⟨i, A ∪ B⟩,
  and likewise R.
- **The dataflow slice over-keeps** (pp. 354-355, Fig. 3): a statement in
  S_C that "can have no effect on the value of Z at 10"; "only anomolous
  cases like Fig. 3" do this, proved in Weiser's 1979 thesis.
- **Closure across procedures** (p. 355): criteria for callers and callees
  are generated until "no new slicing criteria are seen".
- **Remember or recompute** (p. 355): reusing R from earlier slices "seems
  to have the potential for eliminating quite a bit of slicing work, at
  the expense of remembering the value of R for all slices."
- **Unknown code is kept worst-case** (pp. 355-356): calls on external
  routines "must be assumed to both reference and change any external
  variables", giving slices "at least as large as necessary".
- **Nineteen compilers** (p. 356, Table I): per program, statements in no
  output slice ("Useless") mean 9.16, median 6; slices per program mean
  37.26, median 32; clusters (slices merged when within 30 statements)
  mean 9.74, median 7; pairwise overlap between clusters about 52 % (scan).
  "The useless statements were usually either subroutine stubs which
  immediately returned or loops which computed statistics never written
  out." The run "took approximately 36 hours of CPU time on a VAX-11/780".
- **Strengths and problems** (p. 357): slices "can be found
  automatically", are "generally smaller", "execute independently", and
  each "reproduces exactly a projection of the original program's
  behavior"; but "1) they can be expensive to find, 2) a program may have
  no significant slices, and 3) their total independence may cause
  additional complexity in each slice that could be cleaned up if simple
  dependencies could be represented."

## Assumptions

Single-entry single-exit (hammock) flowgraphs; REF and DEF sets known per
statement; halting runs only; variables, not the heap; branches
uninterpreted by the dataflow.

## Concepts

- **slicing criterion**: a statement and a set of variables.
- **slice**: a deletion of statements preserving the criterion's
  projection on halting runs.
- **statement-minimal slice**: none smaller exists for the criterion.
- **relevant variables** R_C and **INFL(b)**, the statements between a
  branch and its nearest inverse dominator.
- **useless statements**: in no slice of any output.

## Bearing on the record

- **[QUESTION-552](../questions.d/QUESTION-552.md)**: bounds the rule it asks for; a dated note there. The
  least safe deletion relative to declared observations is uncomputable
  and not unique, so a checkable rule can be sound, not minimal.
- **[CLAIM-1412](../claims.d/CLAIM-1412.md)** (liveness relative to roots; a review candidate, not
  disposal): supports, with a qualification. What is useless is relative
  to the chosen outputs; slicing deletes nothing from the original; the
  guarantee covers only the projection. But the dataflow answer can keep
  what provably cannot affect the criterion (Fig. 3): reachability
  over-keeps even for referential liveness.
- **[CLAIM-1448](../claims.d/CLAIM-1448.md)** (alternative support has no least requirement): parallel.
  "statement-minimal slices are not unique" is the same shape, two minimal
  ways of meeting one observation and no least; dataflow resolves it as
  [CLAIM-1448](../claims.d/CLAIM-1448.md)'s first horn does, by keeping every definition that may reach.
- **[CLAIM-1389](../claims.d/CLAIM-1389.md)** (requirements join over uses): supports and qualifies.
  The union property is the distributivity that lets per-use requirements
  be joined. Weiser's relevance is conditional (operands become relevant
  only if what they define is), and has a second channel, control: a
  branch kept because it governs whether a kept statement runs. [CLAIM-1389](../claims.d/CLAIM-1389.md)'s
  table of relations carries neither.
- **[CLAIM-1440](../claims.d/CLAIM-1440.md)** (keeping costs retrieval): supports its idle and
  redundant clauses for programs: a median of six statements in no output
  slice, mostly stubs and unreported statistics, and heavy overlap
  between slices.
- **[CLAIM-1403](../claims.d/CLAIM-1403.md)**: parallel. Remembering R against recomputing slices is the
  retention-against-reconstruction trade, priced only in words.
- **[CLAIM-1365](../claims.d/CLAIM-1365.md)**: parallel. A slice is a view for a purpose; the original
  keeps its standing.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md)** (correction-safe condensation): parallel. A slice is a
  condensation exact for one declared family of observations and no other
  (it may halt where the original loops), as [CLAIM-1427](../claims.d/CLAIM-1427.md) makes safety
  relative to declared queries and corrections. Weiser's merging of
  slices within 30 statements is a lossy condensation with no such
  condition.
- **[QUESTION-105](../questions.d/QUESTION-105.md)** (the least an inquiry must retain for a family of
  revisions): bounds, by analogy; a dated note there.
- **[LEAD-315](../leads.d/LEAD-315.md)** and **[LEAD-289](../leads.d/LEAD-289.md)**: support. A backward slice from an entry's
  roots is `luria gc explain`; "Useless" is the candidate list [LEAD-289](../leads.d/LEAD-289.md)
  would compare with history; worst-case assumptions for unknown code are
  [CLAIM-1389](../claims.d/CLAIM-1389.md)'s conservative default; and the 36 CPU hours on small
  programs are the cost caveat [LEAD-315](../leads.d/LEAD-315.md) carries. [NOTE-1231](NOTE-1231.md) (abstraction
  refinement) is the record's held account of refining such an
  over-approximation when its excess is shown spurious.
- **Crafting Interpreters** ([NOTE-tmp4rk7n](NOTE-tmp4rk7n.md)): parallel. An AST "elides
  productions that aren't needed by later phases"; slicing is discarding
  relative to a stated consumer, licensed by preserving one projection of
  meaning, not all of it.

## Limitations

- The empirical section is descriptive: 19 student compilers, no measure
  of use to a person.
- The over-approximation's rarity ("only anomolous cases") is proved in
  the thesis, not here.
- No pointers, aliasing or heap; procedures through summary dataflow.
- Non-halting runs fall outside the guarantee.
- Control relevance by inverse dominators is not argued exact.
