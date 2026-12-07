---
number: 294
status: Active
formerly:
- CLAIM-tmp2rwpl
title: 'Current belief is not sufficient for updating'
statement: >-
  Two inquiry histories can agree on every current conclusion and still call
  for different revisions of it, so a current marginal belief is not a
  sufficient state for updating on evidence about what it depended on
version: 8
history:
- version: 2
  date: '2026-10-21'
  note: >-
    Note of 2026-10-21 added, from the exchange of 2026-10-20 on effective
    description, agency and legibility: A2 and A5 read this claim as a case
    for provenance, which its own "What it does not say" rules out. The
    claim is unchanged.
- version: 3
  date: '2026-11-07'
  note: >-
    Line nucleating-argument replaced by records-of-inquiry, at the split of that
    line (ADR-082). No other change.
- version: 4
  date: '2026-11-11'
  note: >-
    Stale text corrected, from the ninth synthesis review of
    2026-11-11: the body still named nucleating-argument as the
    line CLAIM-295's thesis belongs to. Since the split of that
    line (ADR-082) CLAIM-295 and this claim carry records-of-
    inquiry, which the body now names. No other change.
- version: 5
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-366, from the reading review of 2026-11-11, by
    question. The question gives it as the record's "one demonstrated
    reason" for keeping its history: "Two inquiries can agree on every
    current conclusion and still call for different revisions
    (CLAIM-294)", the narrow answer, revision only. It gains
    record-as-apparatus, the question's first line, after its own
    (ADR-085). No other change.
- version: 6
  date: '2026-11-25'
  note: >-
    Joins the work conditions-of-correction (ADR-145): Article 1 of
    A45 in the exchange "Hyper article interpretation" states its
    proposition or uses it as a step, in §3. No other change.
- version: 7
  date: '2026-11-25'
  note: >-
    Joins the work atlas (ADR-149): the hyperarticle atlas v0.3
    states its proposition or uses it as a step, in scope 02. No other
    change.
- version: 8
  date: '2026-11-26'
  note: >-
    A dated note: the exchange 'Alignment consequences brainstorm' (ChatGPT,
    2026-11-26), A29 §§10–11 (see the note). No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the construction: two distributions with the stated conditionals whose
  marginals for H differ, or whose updates on C = 1 coincide. Nothing empirical
  bears on it.
tags:
- epistemology
- probabilistic-modeling
date: '2026-10-15'
line:
- records-of-inquiry
- formal-apparatus
- record-as-apparatus
answers:
- QUESTION-289
grounds:
- CASE-093
- THEORY-347
- THEORY-353
summary: >-
  A5's central claim, made exact by A8's construction ([CASE-093](../cases.d/CASE-093.md)) and checked
  here. Two joint distributions over a hypothesis H and a condition C share P(H)
  = 0.9; learning C = 1 sends one to 1.0 and the other to 0.8. Keeping only the
  marginal merges histories that need different updates. It does not say a full
  posterior falls short ([CLAIM-300](CLAIM-300.md)), or that a dependency graph is the fix
  ([CLAIM-293](CLAIM-293.md)).
bears_on:
- QUESTION-366
works:
- atlas
- conditions-of-correction
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: CLAIM-295 — Proposed; open claims and accounts cited as open, nothing here rests on their being settled -->
<!-- inactive-ok-file: THEORY-1736 — filed from the exchange "luria experiment design", Proposed or Deferred; cited as filed alongside this entry -->

# CLAIM-294: Current belief is not sufficient for updating

## The claim

A5: "the information required for future epistemic revision may differ
from the information required to reconstruct present conclusions". A8
turned the intuition into a construction ([CASE-093](../cases.d/CASE-093.md)). With H, C binary and
P(C = 1) = 0.5 in both histories:

| | history A | history B |
|---|---|---|
| P(H = 1 \| C = 1) | 1.0 | 0.8 |
| P(H = 1 \| C = 0) | 0.8 | 1.0 |
| P(H = 1) | 0.9 | 0.9 |

Both marginals are 0.5·1.0 + 0.5·0.8 = 0.9. On learning C = 1, history A
goes to 1.0 and history B to 0.8. A memory that keeps P(H) maps both
histories to the same state and cannot make both updates. That is a
proof by counterexample of the non-implication, and the arithmetic was
checked for this entry.

## Why it is Active

It is an existence result, true by construction ([ADR-040](../decisions.d/ADR-040.md)
puts it in `formal-apparatus` as a second line). A8 drew the line where
this entry does: "The construction proves that preserving the current
marginal belief about H does not generally preserve everything required
for subsequent Bayesian updating. ... The broader hypothesis about real
research-agent memory should remain Proposed." The thesis the
records-of-inquiry line cares about, that some inquiries in fact lose
revision competence this way, is [CLAIM-295](CLAIM-295.md) and stays Proposed.

## What it does not say

- Not that a current state can never suffice. A5's qualification: "A
  complete Bayesian posterior over all relevant latent variables can be
  sufficient for subsequent updating." [CLAIM-300](CLAIM-300.md) and [CASE-082](../cases.d/CASE-082.md) hold that half.
- Not that keeping justifications is the remedy. Keeping the joint over
  (H, C) is enough here, with no history at all.
- Not that a counterexample to one representation is evidence for
  another. A18: "Showing that a conclusion-only summary fails on a
  revision task does not establish that a justification graph
  succeeds."

## The same point in belief-revision logic (note of 2026-10-15)

Two readings filed the same day give the full-belief form of this claim.
Hansson's survey ([LIT-1072](../literature.d/LIT-1072.md), read in [NOTE-866](../notes.d/NOTE-866.md)): bases {p, q} and
{p, p ↔ q} have the same closure, yet after revision by ¬p one agent
believes q and the other ¬q. The bases are "statically equivalent" and not
"dynamically equivalent". In AGM ([LIT-1050](../literature.d/LIT-1050.md), read in [NOTE-874](../notes.d/NOTE-874.md)) the
closed theory alone does not determine a revision; a selection function
over its remainders must be added. Both match this claim's caveat: a
richer current state, a base or an ordering, suffices for one revision.
Neither is a record of what a belief depended on, so neither supports
reading this claim as an argument for keeping justifications ([CLAIM-295](CLAIM-295.md)'s
question, not this one's).

## Note of 2026-10-21: the provenance misreading recurs

A2 and A5 of the exchange of 2026-10-20 read this claim as a case for
provenance ("The value of evidence provenance depends on ...", and "No
provenance" as an ablation that loses revision). This claim's own "What it
does not say" is against that reading: "Keeping the joint over (H, C) is
enough here, with no history at all." The misreading recurs. A1 of the
same exchange did keep the warning.

## Note of 2026-11-12: Park et al., read

Read on 2026-11-12 among the works of the exchange "luria experiment design"; each reading's NOTE and THEORY hold the detail.

- **Park et al.** ([THEORY-1736](../theory.d/THEORY-1736.md)): The memory stream keeps the history but no structure of dependence, so a reflection whose evidence later changes is not revisited; illustrates what the claim says a record must keep beyond conclusions, and that keeping observations is not enough.

The claim is unchanged.

## Note of 2026-11-19: Carnap, read
<!-- inactive-ok-file: THEORY-2004 — newly filed; the reading of 2026-11-19 -->

Carnap's relevance theory ([THEORY-2004](../theory.d/THEORY-2004.md), corroborates): c(h,e) and
the separate relevance of i and of j to h do not fix the relevance of i
and j together (§§68–69): "the superficial appearance of plausibility in
inductive logic is very often entirely misleading." A summary of each
support taken separately underdetermines the update on their
combination, which is the claim's insufficiency of a current marginal
state, in a different setting. Analogy of structure, not the claim's own
case. The claim is unchanged.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U16–A29), logical forgetting and correction
<!-- inactive-ok-file: CLAIM-1427 THEORY-1753 THEORY-1778 — Proposed or Deferred; filed from the same exchange on 2026-11-26 -->

A29 §10 reaches this claim from the logic of forgetting without citing it. K = {P, P → Q, Q → R} and its forgetting over {Q, R}, K′ = {Q, Q → R}, have the same consequences over Q and R, and "a representation can preserve all present logical consequences in a vocabulary while failing to preserve the consequences of future revisions. Entailment-preserving forgetting is not necessarily correction-preserving forgetting." That is this claim's two histories that agree on every current conclusion and call for different revisions, with K′ and the base {Q, Q → R} as the pair: retracting P removes Q from the first and not from the second. [CLAIM-1427](CLAIM-1427.md), the assistant's, generalizes both: a condensation is safe for a declared family of corrections exactly when it never merges two records some sequence of those corrections tells apart, so this claim is the case where the condensation is to the current conclusions. Checked by truth tables with python3 -I. A29 §11 points to the truth maintenance systems this claim's line already holds ([THEORY-1753](../theory.d/THEORY-1753.md), [THEORY-1778](../theory.d/THEORY-1778.md)) for what a condensed claim should keep: "the conditions under which the conclusion stands". The note is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A15 §III

A15 §III (exchange l.4869-4913) cites this claim, faithfully, as establishing "that different histories can produce identical present conclusions while requiring different subsequent revisions", beside [CLAIM-300](CLAIM-300.md) and [CLAIM-299](CLAIM-299.md), and offers a normative bridge from them: "If another agent must competently revise an inherited state, and doing so requires distinctions that one's own intervention has rendered inaccessible, one may have a duty to preserve those distinctions. This is the essence of justificatory stewardship." The case that joins them is the exchange's: "A successful intervention can destroy or obscure the evidence of its own necessity. The oxygen administration changes the patient's oxygen saturation" (the owner's EMT example, U2). In this claim's terms the intervention makes two histories (the patient needed oxygen and got it; the patient never needed it) agree on the present state, while the right revision (stop or continue) differs; the agent who intervened holds the distinction that tells them apart. [CLAIM-1670](CLAIM-1670.md) files that mechanism and [CLAIM-1672](CLAIM-1672.md) the duty; this claim is the formal reason the present state cannot replace the reasons, and stays a descriptive result: the duty is not derived from it. No change proposed. The note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call.
