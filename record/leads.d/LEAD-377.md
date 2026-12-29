---
number: 377
status: Open
formerly:
- LEAD-tmp78iy5
title: 'Adapt the matched-cause design of CausalTrustBench to the governed schema adaptation study'
short_label: "Borrow CausalTrustBench"
stage: idea
priority: 20
urgency: medium
delegation: agent
method:
- empirical
- operationalization
tags:
- design-rationale
- causality
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-458
- CLAIM-667
summary: >-
  Borrow four parts of Jayshree et al.'s experiment design ([THEORY-2476](../theory.d/THEORY-2476.md))
  for [CASE-253](../cases.d/CASE-253.md), the proposed study of governed schema adaptation that would
  answer [QUESTION-458](../questions.d/QUESTION-458.md)'s second half: interventions matched on outcome and
  varied in cause; a ladder of arms that adds one layer of the coupling at a
  time, up to an oracle upper bound; ablations of single fields of the
  recorded reason; and scoring oversight decisions apart from task
  accuracy. Filed at the owner's suggestion of 2026-12-05; the selection
  and the mapping are the assistant's (Claude, in this session), and
  adopting them is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2476 — Open, Proposed or new; entries this lead advances or draws on -->

# LEAD-377: Adapt the matched-cause design of CausalTrustBench to the governed schema adaptation study

The paper's headline is mixed: its cause record alone does not beat a cheap
baseline. Its design is the useful part, because it separates exactly the
layers [QUESTION-458](../questions.d/QUESTION-458.md)'s second half needs separated. Four parts carry over to
[CASE-253](../cases.d/CASE-253.md).

1. **Matched interventions.** CausalTrustBench fails each base task four
   ways with the same wrong answer, so the outcome is fixed and only the
   cause varies, and the correct response differs by cause. The analogue: a
   schema-change episode in which the same symptom (a misfiled entry, a
   failing check) arises from different causes. The category may be
   inadequate, the entry misread, the rule stale, or the check itself wrong.
   Each cause has a different correct change, from revising the schema to
   changing nothing.
2. **A ladder of arms, one layer at a time.** The paper's ladder runs
   outcome-only, then skill-conditioned, then raw history, then the cause
   graph, then the graph with a rule (inferred cause), then the rule with
   the oracle cause. The analogue for luria's coupling: change with no
   record; change with a changelog; with a recorded decision (ADR); with a
   decision and a migration; with a decision, a migration and executable
   checks; and an oracle arm, given the true cause. That arm bounds what
   the coupling can achieve. The performance-gated and argumentation-governed
   arms of [QUESTION-458](../questions.d/QUESTION-458.md) sit beside the ladder as comparisons.
3. **Field ablations.** The paper masks parent links, persistence and
   cause fields one at a time. Lineage alone did nothing in its short
   episodes. The analogue masks an ADR's parts (context, rejected
   alternatives, `supersedes` chain) to find which part of the recorded
   reason the agent actually uses. Long-horizon episodes would test whether
   lineage starts to matter where the paper's did not.
4. **Oversight scored apart from accuracy.** The paper's gain showed in
   oversight decisions (regret, scope error, false-claim survival), not in
   task success. [CASE-253](../cases.d/CASE-253.md) scores semantic correction without regressions.
   This lead would add the scope of each change (too wide, too narrow) and
   wrong changes that survive, scored separately.

What not to copy: the hand-set update rule, the seeded weakness and the
choices made after seeing an initial run, all of which the authors name as
limits. Pre-register the arms and metrics instead.

The next step is to write the matched causes for a schema-change episode.
That would move this lead to `specified`.

**Priority, urgency and delegation** (set 2026-12-05 at the owner's
request).
- **Priority 20.** This is sooner than [LEAD-085](LEAD-085.md)'s 25, because [LEAD-085](LEAD-085.md)
  runs [CASE-253](../cases.d/CASE-253.md) and this lead would change its design. Doing it after the
  run would be wasted.
- **Urgency medium.** It sharpens a study and settles nothing by itself.
- **Delegation agent.** Writing the matched causes, the ladder and the
  ablations is design work an agent can do alone from the paper and
  [CASE-253](../cases.d/CASE-253.md). Adopting the revised design is the owner's call, as for any
  Proposed entry, but no step of the lead needs a person.
