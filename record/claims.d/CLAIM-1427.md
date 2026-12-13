---
number: 1427
status: Active
formerly:
- CLAIM-tmpnf6q4
title: 'A condensation is correction-safe only if no correction separates what it merges'
statement: >-
  For a declared family of queries and of corrections, each a map on
  records, a condensation can be kept in place of the records it condenses,
  answering every query after every sequence of corrections applied to the
  condensed form, exactly when it never merges two records that some
  sequence of those corrections, followed by some query, tells apart; the
  least condensation that is safe is the quotient by the largest such
  indistinguishability, so a condensation that preserves every present
  consequence, as logical forgetting does, is unsafe whenever two records
  agree now and a declared correction separates them
version: 3
role: thesis
warrant: demonstrated
defeated_if: >-
  A condensation, a query family and a correction family, all as defined
  here, for which corrected condensed forms answer every query as the
  corrected originals would and yet two merged records are told apart by
  some sequence of corrections and a query, or the converse; that is, an
  error in the derivation. A showing that the record's corrections are not
  maps on records (that what a correction does depends on more than the
  record it is applied to) would leave the derivation standing and its
  application unmade.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): complements CLAIM-300, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
- version: 3
  date: '2026-12-07'
  note: status
tags:
- logic
- mathematics
- databases
date: '2026-11-26'
line:
- records-of-inquiry
- formal-apparatus
works:
- organizational-origins-of-misalignment
bears_on:
- QUESTION-105
- QUESTION-552
complements:
- CLAIM-300
summary: >-
  The assistant's fill for a gap in A29 §§10–11 of the exchange "Alignment
  consequences brainstorm" (ChatGPT, 2026-11-26). A shows by example that
  "Entailment-preserving forgetting is not necessarily correction-preserving
  forgetting" and asks, for a consolidation C and a correction U_δ, that
  C(U_δ(K)) agree on the declared queries with U′_δ(C(K)) for an
  "appropriately" corrected U′, without saying when such a U′ exists. It
  exists exactly when C's merges lie inside the largest congruence for the
  corrections that the queries respect, the Myhill–Nerode construction
  applied to records. A's example, checked by truth tables, is a pair the
  condensation merges and a retraction separates. Checked by brute force
  on 400 random finite systems with python3 -I. It answers [QUESTION-105](../questions.d/QUESTION-105.md)
  for deterministic correction families at zero tolerance and leaves its
  information-theoretic form open. The wording is the assistant's (Claude,
  in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmpmbuf0 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: TERM-182 — Proposed or Deferred; filed from the same exchange on 2026-11-26 -->
<!-- inactive-ok-file: THEORY-2660 CLAIM-2002 CLAIM-1978 — Proposed or new; filed by the lead's run of 2026-12-11, or the claim the reading was to place -->

# CLAIM-1427: A condensation is correction-safe only if no correction separates what it merges

## The gap

A29 §10 gives the logical sense of forgetting: K′ over a reduced vocabulary
Σ with K ⊨ φ iff K′ ⊨ φ for every φ over Σ. Its example: K = {P, P → Q,
Q → R} and Σ = {Q, R} give K′ = {Q, Q → R}. Then: "What if we subsequently
discover that P was false or unjustified? The condensed representation no
longer contains the original reason for believing Q." A29 §11 asks for
C(U_δ(K)) ≡_Q U′_δ(C(K)), "condensing after correcting the original record
should agree, for a declared family of queries, with appropriately
correcting the condensed record", and leaves "appropriately" undefined.
The gap is when such a U′ exists. [TERM-182](../terms.d/TERM-182.md)'s test of a consolidation
needs the answer.

## The result

Let 𝓡 be a set of records, Q a set of queries (maps from 𝓡 to answers), Δ a
set of corrections (maps U_δ from 𝓡 to 𝓡), and U_w the composite for a word
w over Δ. Call K₁ ~ K₂ when q(U_w K₁) = q(U_w K₂) for every q in Q and every
word w, the empty word included. ~ is the largest equivalence that refines
agreement on Q and is preserved by every U_δ.

Let C map 𝓡 to condensed forms. Say C is **correction-safe** when there are
maps U′_δ on condensed forms and answer maps q′ with
q′(U′_w(C K)) = q(U_w K) for all K, q and w.

**C is correction-safe if and only if C K₁ = C K₂ implies K₁ ~ K₂.**

*Only if.* If C K₁ = C K₂, then for every q and w,
q(U_w K₁) = q′(U′_w(C K₁)) = q′(U′_w(C K₂)) = q(U_w K₂).

*If.* Fix for each condensed form c one record K_c with C K_c = c. Set
q′(c) = q(K_c) and U′_δ(c) = C(U_δ K_c). If C K = c then K ~ K_c, since C
merges only ~-equivalent records. By induction on w, U′_w(C K) = C(K_w)
for some K_w ~ U_w K: the empty word is K_w = K; and if it holds for w,
U′_δ(C K_w) = C(U_δ K*) with K* ~ K_w ~ U_w K, so U_δ K* ~ U_{wδ} K, ~
being preserved by U_δ (if K₁ ~ K₂ then U_δ K₁ ~ U_δ K₂, since every word
after δ is a word). Then q′(U′_w(C K)) = q′(C K_w) = q(K_c) for the chosen
K_c with C K_c = C K_w, so K_c ~ K_w ~ U_w K, and ~ refines agreement on Q,
so this is q(U_w K).

So the least correction-safe condensation is the quotient 𝓡/~, and any
coarser one fails. It is the Myhill–Nerode construction, records as states
and corrections as inputs.

## A's example, checked

K₁ = {P, P → Q, Q → R} and K₂ = {Q, Q → R}. Over Σ = {Q, R} they have the
same consequences: each has the single model Q = R = 1 on Σ. So logical
forgetting of P maps both to K′ = {Q, Q → R}. Let the correction be the
retraction of the base item P (it removes P where present). After it, K₁
becomes {P → Q, Q → R}, which does not entail Q; K₂ is unchanged and does.
So K₁ ≁ K₂ for the query "is Q entailed?", and by the result no correction
of K′ alone can answer both. Checked with `python3 -I` by truth tables.

## The check

A brute-force search over 400 random systems (2 to 4 records, 1 or 2
corrections, a two-valued query, a random C) compared the condition with a
direct search for maps U′ and q′; they agreed in all 400. The script is in
the filing session's scratchpad; it enumerates every choice of U′ on C's
image and checks q′ for consistency over all reachable pairs.

## What it settles and what it leaves

- **[QUESTION-105](../questions.d/QUESTION-105.md)** asks for the least an inquiry must retain to support a
  family of revisions. For a declared deterministic family at zero
  tolerance, the answer is 𝓡/~: what must be kept is exactly what some
  sequence of declared corrections could later make visible to a query.
  Its information-theoretic form, with tolerance ε and I(H; M), is open.
- **Declared corrections only.** A correction not in Δ can separate records
  C merged. If Δ includes the retraction of each base item and Q can see
  the effect, few merges are safe; [CLAIM-294](CLAIM-294.md) is the case of a single
  marginal belief. A29 VIII's "developmental root set" is the same limit:
  no condensation is safe against corrections nobody has declared.
- **Logical forgetting** (LETHE, [LIT-3307](../literature.d/LIT-3307.md), unread) preserves Q for the
  empty word only. It is correction-safe when no declared correction
  reaches the forgotten vocabulary.

## Note of 2026-12-11: Hopkins, Kane, Lovett and Moshkovitz, read

Hopkins, Kane, Lovett and Moshkovitz (COLT 2021, [LIT-4007](../literature.d/LIT-4007.md)), read in
[NOTE-2561](../notes.d/NOTE-2561.md) ([THEORY-2660](../theory.d/THEORY-2660.md)). The lead asked whether their lossless
compression is this claim's condensation safe for insertions under label
queries, the insertion-only end of [CLAIM-1978](CLAIM-1978.md), and whether it holds for
every insertion sequence or only the observed stream.

- **For every sample, not the observed stream; but per set, not per
  sequence.** Definition 11 quantifies over every hypothesis, every
  monochromatic sample and every valid response, and asks for a subset W
  with the same inference region. It says nothing about later
  insertions, and the proof of Theorem 15 composes compressions only
  through a union containment, so the memory is proved to keep at least
  each round's own inferences.
- **With label queries alone the reading is supported.** W then has the
  same version space as S, so W and S are indistinguishable under every
  sequence of insertions followed by any label-inference query, the
  relation ~ of this claim with Δ the insertions. Keeping W is safe.
  The derivation is the assistant's, filed as [CLAIM-2002](CLAIM-2002.md), which
  rests on this claim.
- **With comparisons it is qualified.** A subset meeting Definition 11
  can infer strictly less than S after one insertion, because the
  comparisons between dropped and new points are lost
  ([CLAIM-2002](CLAIM-2002.md)'s counterexample). The definition then guarantees
  only the empty word of this claim's correction words, as logical
  forgetting does.

A parallel and an instance, not evidence for the derivation above; no
relation is written from the reading.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)), read in [NOTE-tmpkk6ug](../notes.d/NOTE-tmpkk6ug.md)
([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)). A parallel in a human reasoner; the derivation is
untouched. Harman's coherence theory keeps no justifications for what one
fully accepts (pp. 41-42), which merges Karen who believes her history course
was easy because of a test report with a Karen who holds the same beliefs
without it; the correction "the report was wrong" then separates them under
the foundations theory (pp. 33-35). The merge is unsafe in this claim's sense,
and Harman accepts the loss: beliefs persist after their evidence is
discredited. His answer is to change the correction family, not to keep more:
positive undermining acts on what is kept, a new belief that one's reasons
"are no good" (p. 39), at the cost of one correction per conclusion, since a
successful debriefing must "directly attack each of these conclusions
themselves" (p. 40). His rule that dependencies are kept "Until an inquiry is
ended" (p. 50) says when a family of corrections is declared. An analogy; no
edge. The note is the assistant's (Claude, in this session).

## Note of 2026-12-13: Alchourrón, Gärdenfors and Makinson (1985), reread for the forgetting lead

No new reading: [LIT-1050](../literature.d/LIT-1050.md) as read in [NOTE-874](../notes.d/NOTE-874.md), with [THEORY-347](../theory.d/THEORY-347.md) and [THEORY-353](../theory.d/THEORY-353.md),
reread against this claim. Two instances and one limit.

- **Closure is an unsafe condensation of belief bases.** [THEORY-347](../theory.d/THEORY-347.md)'s bases
  {p, q} and {p, p ↔ q} have one logical closure, so closing merges them; the
  correction "revise by ¬p" followed by the query "is q held?" separates them.
  That is this claim's only-if direction in a held reading, the same shape as
  A's K₁ and K₂.
- **For one AGM step, the least safe state keeps the whole selection
  function.** Belief-set models keep a selection function with the closed set
  instead of a base. [NOTE-874](../notes.d/NOTE-874.md), Observation 4.6: "If A is finite modulo Cn,
  distinct selection functions give distinct contractions". So for the family
  "one contraction by any x" with membership queries, no two distinct
  selection functions are indistinguishable, and the quotient by ~ keeps all
  of it.
- **Iterated AGM change is outside the claim's application.** The derivation
  needs corrections that are maps on records. AGM contraction is a map on a
  theory together with its selection function, and [NOTE-874](../notes.d/NOTE-874.md): "Nothing
  determines the selection function of the theory that results, so iterated
  change is outside the paper." Until a rule for the next selection function
  is declared, a sequence of AGM changes is not a map on any record, which is
  the case this claim's `defeated_if` sets aside as leaving its application
  unmade.

Recovery fits the same frame: over a closed theory, contracting by x and
adding x back restores the theory, since "every ¬x ∨ a survives" ([NOTE-874](../notes.d/NOTE-874.md)),
and bases lose this ([THEORY-347](../theory.d/THEORY-347.md)). Instances, not new evidence; no relation is
written. The note is the assistant's (Claude, in this session).

## Note of 2026-12-13: Kildall (1973), read

Parallel ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md), [NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md)); no relation. Kildall's common
subexpression pools are partitions into classes "known to have
equivalent values" (§4, p. 198); the meet intersects classes, so two
expressions stay merged only if they agree on every path. No minimality
result is stated.

## Note of 2026-12-13: Weiser (1984), read

Parallel ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md), [NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md)); no relation. A slice is a
condensation exact for one declared family of observations and no other:
"there is no way to guarantee that a slice will fail to halt whenever
the original program fails to halt" (footnote 1, p. 353). Safety relative
to a declared family, as here. Weiser's merging of slices within 30
statements (p. 356) is a lossy condensation with no such condition.

## Note of 2026-12-13: Chaitin (1982), read

Parallel ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md)); no relation. Coalescing merges a
copy's source and target "only if these nodes do not interfere with each
other" (§2, p. 99): a merge safe because no use tells the two apart.
