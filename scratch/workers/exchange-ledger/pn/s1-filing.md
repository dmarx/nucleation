# Filing report: "Paper Neighborhood Overview", segment s1 (pn-s1)

Brief: exchange-filing v5. Tree: /tmp/claude-0/s/977116762353/scratchpad/wt-pn
(branch claude/exchange-paper-neighborhood). Ledger: s1.md beside this file.
Every code cited was opened in the filing tree; every quote of A was checked
against exchange.txt. No works registered. No reserved entry touched.

## Entries filed (2)

- **QUESTION-tmp4emv9**, Open, "Can a memory be held to keeping what it can
  infer, and what must it keep besides for its conclusions to stay
  revisable?" (L8 with L16). line learning-and-inquiry, records-of-inquiry;
  tags learning-theory, epistemology. A2 §2, §8 Dir. 3 and A4 §8 quoted for
  the criterion and its agent analogy; the gap, in the assistant's voice:
  the paper assumes realizability and a correct oracle (A2 §9), so nothing
  is revised, while CLAIM-294 (Active) says current conclusions are not a
  sufficient state for revision and THEORY-1780 (Proposed; inactive-ok
  directive) reports agent memories failing there. Sets out what would
  count as an answer. Relates to QUESTION-112, CLAIM-300, CLAIM-1575 in
  prose. **Added `refines: QUESTION-112`** (a real QUESTION field, "the
  broader question this one is a part or a sharpening of"); the
  assignment said to relate in prose because bears_on is not a QUESTION
  field. Drop the line if you want prose only.
- **CLAIM-tmp56iur**, Proposed, thesis, interpretive, "Resource-bounded
  learning trades queries, memory, computation, query language and adaptive
  rounds against one another, so its object is the frontier of what is
  jointly achievable" (L17). line learning-and-inquiry, realizability; tags
  learning-theory, operations-research. A4 §9 quoted (table, resource
  vector, "Pareto frontier", A's own disclaimer). status_note: rests on a
  partial two-hop traversal; no frontier computed; whether the resources
  trade in any problem is not shown. defeated_if: a problem from these
  branches where each bound is attained independently (frontier a single
  corner), or branches whose results bound none of the five resources.
  Relations in prose only, as assigned: CLAIM-1197 (Proposed; inactive-ok),
  CLAIM-1157, CLAIM-560.

## Note added (1)

- **QUESTION-112**: "## Note of 2026-12-09: the exchange "Paper Neighborhood
  Overview", A2 §2 and A4 §8". Lossless compression as sufficiency for an
  exhaustive fixed family under a deductive rule, finite only under
  realizability and correct answers; *Learning What to Remember* as the
  regret end with no declared family; neither handles a changing family;
  names QUESTION-tmp4emv9 as the narrower part. Proposes no change.

## Findings the lead must know

- **The general form of L17 is already in the record, in a body, not a
  statement**: CLAIM-1197 (Proposed), condition 2: "where they are several
  resources with no declared exchange, a Pareto frontier is the most there
  is (CLAIM-585's case for thresholds)". CLAIM-1157's body also writes
  vector-valued budgets (C_Q + C_A ⪯ B). My ledger said none stated a
  multi-resource frontier; that was true of statements only. The new claim
  is filed as the learning-theory specialization with the five resources
  named, and says so. If you judge it held, retire it rather than keep it.
- Statement softened from A's wording only to match A's "one could seek":
  "is better characterized by ... than by a bound on each resource".
- Title check (luria.lint.check_title) passes on all three files; YAML
  parses. No luria repair/link/index/lint run.

## Skipped

Nothing assigned was skipped.

## For the retro

- Went right: re-reading the related entries' bodies, not just their
  statements, before writing the claim caught that CLAIM-1197 already holds
  the general Pareto point; the claim now says so instead of claiming
  novelty.
- Went wrong: my ledger's "not held" for the Pareto framing (L17) read only
  statements; a body-level grep for "Pareto" would have found CLAIM-1197's
  condition 2 at ledger time.
- Wrong theory: that a claim's statement carries everything it holds.
  Found out by grepping the bodies of the entries I was about to cite.

## FILES

record/questions.d/QUESTION-tmp4emv9.md
record/claims.d/CLAIM-tmp56iur.md
record/questions.d/QUESTION-112.md
