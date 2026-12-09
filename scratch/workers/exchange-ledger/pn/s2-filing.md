# Filing report: "Paper Neighborhood Overview", segment 2 (pn-s2)

Brief: exchange-filing v5. Tree: scratchpad/wt-pn (branch
claude/exchange-paper-neighborhood). Nothing staged or committed there.

## Entries filed (5)

- **CASE-tmpujtz6**, Active, construction, stipulated: "A threshold learner
  that keeps only its largest positive loses, when that witness is
  retracted, an inference its other observations supported". This is A7 §2's
  example with positives at 2, 5 and 8. It illustrates CLAIM-1427 and
  CLAIM-tmp6fddv and bears on QUESTION-105.
- **CLAIM-tmp6fddv**, Proposed, thesis, demonstrated: "Exact threshold
  inference under at most r named deletions needs the r+1 largest
  observations and no fewer: n+1 states with insertions alone, all 2^n with
  deletion unbounded".
  - Relations: rests_on CLAIM-1427; bears_on QUESTION-105.
  - Tagged novelty-unchecked. The status_note says novelty is unchecked
    against Cherapanamjeri et al. (COLT 2025).
  - The body has the sufficiency invariant, the necessity argument (A8 §9's
    sketch, quoted) and the two ends (A7 §2, quoted).
  - The gap, in the assistant's voice: the indistinguishability at budget r
    is not preserved by a deletion, so this result is outside CLAIM-1427's
    all-sequences frame, and the condensed state must carry the remaining
    budget.
  - Run: s2chk/budget.py, python3 -I, n = 1 to 7. Every count equals
    N(n,r); the classes are the sets of r+1 largest points; 21 of 28
    (n,r) pairs fail congruence. A table of counts is in the body.
  - It quotes A10 (lines 2819-2829) on Cherapanamjeri et al.
- **LEAD-tmpj01op**, stage idea, formal: correction-relative compression
  beyond the threshold class, with budgets. Advances QUESTION-105,
  CLAIM-1427 and CLAIM-tmp6fddv.
- **LEAD-tmpg314i**, stage idea, formal and conceptual: recovery resource
  regions. Advances QUESTION-110 and CLAIM-585. No lead advanced
  QUESTION-110 before.
- **LEAD-tmpczttv**, stage idea, reading: the dynamic-streaming,
  deletion-robust and learning-unlearning literature (A7 §7, A10 §§1, 2,
  5). Advances QUESTION-105, CLAIM-1427 and CLAIM-tmp6fddv. It lists six
  works by A's account. None is registered, as instructed.

## Notes added (2)

- **QUESTION-110**, "Note of 2026-12-09: ... A7 §5 and A8 §2".
  - A's recovery resource region, quoted with its own list of what is
    missing.
  - In the assistant's voice: the region is CLAIM-585's kind of set (a
    union of up-sets), so CLAIM-585's (3,1)/(1,3) toy carries over and no
    weighted total describes the region. A18's scalar is one weighting.
    M_use is this question's cost at a peak-memory coordinate.
  - A8 §2 on inference dimension being relative to the permitted questions,
    quoted. The query family is a possible fourth parameter.
  - The question stays Open; points to LEAD-tmpg314i.
- **CLAIM-758**, "Note of 2026-12-09: ... A7 §3".
  - A's proposed overconsolidation measure, quoted.
  - In the assistant's voice, a scope question: A's case is a single
    condensation under correction. That is CLAIM-1427 unsafety, not a
    stabilization trajectory with later acquisitions. It would be an
    instance only if the condensation coarsened with continued
    stabilization.
  - No change is proposed; widening the claim's "later acquisitions" waits
    on the owner.

## Skipped

- **Item 5, the DISTINCTION** between acquiring a kind of question and
  formulating an instance. There are no real relata. TERM-092 [Active] is
  the formulating side. No TERM or CLAIM holds "acquiring a question kind"
  (searched terms.d and claims.d for "kind of question", "question kind",
  "query language" and similar; the hits are TERM-088, CLAIM-1119, CLAIM-401,
  CLAIM-763 and another filer's CLAIM-tmp56iur, none of them on point).
  CLAIM-475 and TERM-092's summary already treat acquisition as the
  frontier moving when reusable specifications make formulation cheaper.
  Filing it would first need a new TERM, which was not assigned.

## Findings for the lead

- A8 §9's count N(n,r) and its lower-bound sketch are correct and match
  the run. A8's M*(n,r) = ceil(log2 N(n,r)) is cited in the claim.
- CLAIM-tmp6fddv is Proposed only for novelty. Its derivation is checked.
  If the owner holds that novelty does not bear on credence, it could be
  Active with the doubt kept as a tag (novelty-unchecked).
- Another filer's CLAIM-tmp56iur covers resource trade-offs including
  query language. It is relevant to the skipped distinction, and I did not
  touch it.
- The reserved entries were not edited.

## For the retro

- Went right: the ledger's brute-force script carried straight into the
  claim's run. Only a cleaner version and a congruence count were needed.
- Went right: the ledger had found CLAIM-585, and it turned the
  QUESTION-110 note from a paraphrase of A into an argument the record can
  check.
- Went wrong: the filing brief's luria new lead stub is a bare ADR-like
  template (status Done, line record), unlike the case and claim stubs. I
  rewrote it from LEAD-338. A filer copying the stub would misfile.
- Theory held and dropped: nothing to note.

## FILES

record/cases.d/CASE-tmpujtz6.md
record/claims.d/CLAIM-tmp6fddv.md
record/leads.d/LEAD-tmpj01op.md
record/leads.d/LEAD-tmpg314i.md
record/leads.d/LEAD-tmpczttv.md
record/questions.d/QUESTION-110.md
record/claims.d/CLAIM-758.md
