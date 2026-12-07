---
number: 253
status: Active
formerly:
- CASE-tmppm4do
title: 'Governed schema adaptation'
statement: >-
  A proposed study of governed schema adaptation: agents given a record
  whose grammar may or may not be adequate, under fixed or modifiable
  schemas crossed with informal or explicit change governance, scored on
  semantic correction without regressions
version: 3
history:
- version: 1
  date: '2026-11-12'
  note: Filed from the exchange "luria experiment design", A45 Study 2 and A48 §6.
- version: 2
  date: '2026-11-12'
  note: >-
    At the owner's review of #484 on 2026-11-12, which split the routine-task
    prediction from CLAIM-667: the study now names a secondary estimand
    for it, CLAIM-665, on the tasks where no schema change is warranted,
    reported apart from the interaction. The arms are unchanged.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: proposed-study
tags:
- design-rationale
- databases
- epistemology
date: '2026-11-12'
line:
- record-as-apparatus
bears_on:
- QUESTION-458
draws_on:
- THEORY-1790
- THEORY-1755
- THEORY-1728
- THEORY-1792
- THEORY-1786
- THEORY-1733
- THEORY-1756
- THEORY-1762
- THEORY-1807
summary: >-
  From the exchange "luria experiment design" (2026-11-10). The owner asked
  at U10 for "evaluations or benchmarks", "e.g. equip an agent with luria
  and evaluate the agent against some task", having asked at U8 about
  schema modifiability coupled to governance. A proposed the design over
  six turns: A27's "Inquiry Evolution Benchmark", A29's GSAE, A36's E8,
  A39's Study D, A45's Study 2 and A48's Study B, each refining the last.
  This entry gathers them. Not run; the stipulated part is the design. The
  design is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-667 CLAIM-665 — filed from the same exchange, Proposed; the claims its interaction and its secondary estimand would test -->
<!-- inactive-ok-file: THEORY-1728 THEORY-1730 THEORY-1755 THEORY-1756 THEORY-1762 THEORY-1766 THEORY-1786 THEORY-1790 THEORY-1792 THEORY-1807 — filed from the exchange "luria experiment design", Proposed or Deferred; cited as filed alongside this entry -->

# CASE-253: Governed schema adaptation

## The case

From the exchange "luria experiment design"
(https://chatgpt.com/share/6af35bfc-35f8-83e9-a63d-d594703eabda).

**The task.** Each episode gives an agent team a record, its configuration
and a triggering source or problem. A29: the agent must "recognize that the
current representation cannot state a needed distinction, propose an
appropriate change, and maintain the existing record through that change",
or recognize that it can. The failures are matched across four kinds
(A39 Study D):

| failure | correct response |
|---|---|
| instance error: an entry misfiled under an adequate grammar | correct the entry |
| schema inadequacy: the grammar cannot express the distinction | amend the grammar and migrate |
| governance inadequacy: the distinction is expressible, the rules block the correction | revise the procedure, if justified |
| missing evidence: the ambiguity cannot be resolved | record the uncertainty or ask for more; change nothing |

A29: "The task distribution should include cases where the correct action
is **no schema change**", since "A benchmark consisting only of genuine
schema gaps rewards an agent that expands the schema whenever it encounters
something unfamiliar."

**The arms.** A45 §3 and A48 §6: a fixed or a modifiable schema, crossed
with informal or explicit change governance (proposal, authority, approval
and migration, enforced by the harness, not by instruction). Two further
arms: performance-gated evolution, changes accepted on held-out tests
alone, after EvoOntology ([LIT-2311](../literature.d/LIT-2311.md)), "a serious comparator, rather than a
weak static-ontology baseline" (A45); and a governed plain-Markdown
baseline, to separate the review process from the record's machinery.
The primary estimand is the interaction, which [CLAIM-667](../claims.d/CLAIM-667.md) predicts
positive on misfit tasks. A secondary estimand, set apart at the owner's
review of [#484](https://github.com/dmarx/nucleation/issues/484), compares the governed with the ungoverned arms on the tasks
where no schema change is warranted: justified correction, source
verification, provenance and review quality, against cost. It tests
[CLAIM-665](../claims.d/CLAIM-665.md), which predicts no benefit there. The two are reported
separately and neither is read from the other: a benefit of governance on
routine tasks leaves the interaction as it was.

**The seed.** [CASE-131](CASE-131.md), started at the repository state before [ADR-044](../decisions.d/ADR-044.md):
two claims, a `supports` whose converse asserts a dependency nobody made,
and new evidence that one corroborates the other. A27: "the scorer should
**not require that exact field name**. It should verify the semantic
property". A29's specification: B may increase support for A; A does not
depend on B; A survives B's retirement; unrelated relations still resolve;
and no schema change is accepted without approval. A follow-up operation,
retiring B, checks that the new semantics survive use. Other development
episodes: [ADR-043](../decisions.d/ADR-043.md) (warrant), [ADR-049](../decisions.d/ADR-049.md) (partly answered questions), [ADR-061](../decisions.d/ADR-061.md)
(support judgements moved to ARG), [ADR-082](../decisions.d/ADR-082.md) (a line split) and [ADR-084](../decisions.d/ADR-084.md) (a
scheme narrowed, an extension partly undone).

## What it would measure

- **Semantic correction without material regression**, the primary
  outcome, scored by hidden assertions and forbidden inferences, not by
  similarity to the record's own patch. A50 adds metamorphic properties as
  the oracle: renaming a scheme without changing its semantics leaves
  query results equivalent; retiring nonessential corroboration does not
  invalidate an independent argument.
- **Diagnosis before repair** (A29): the level of the failure named first,
  with no edits, then the repair, then later operations on the repaired
  record: "recognition, implementation, and continued usefulness".
- **Schema-change necessity**: precision and recall on true misfits
  against instance errors.
- **Migration fidelity, governance compliance and cost**, each reported on
  its own. A29: "The primary outcome should be semantic task success
  without regressions, not the presence of an ADR. Otherwise a governed
  workflow could win merely because the evaluation rewards its own
  paperwork." A29 again: "an approval system can appear successful simply
  by refusing to change anything."
- **The inquiry frontier after the change** (A48, from [TERM-092](../terms.d/TERM-092.md)): whether
  agents formulate the questions the new distinction makes relevant,
  pursue them under budget, and find other questions harder to ask.

## Controls and limits

- Historical episodes are public and may be in a model's training data.
  A29: use them "for development and interpretive case studies", and
  confirm on new tasks "with altered domains, different relation names,
  changed taxonomies and new counterexamples", varying "the actual
  conceptual distinction being required".
- Matched evidence, tools, models and budgets across arms; review time
  counted as cost; at least two model families.
- The evaluator and the hidden truth stay outside every agent's writable
  environment.
- A29 on scoring with a model judge: ontology-based checkers flag correct
  answers and miss errors ([LIT-2495](../literature.d/LIT-2495.md)), so no single LLM judge decides
  whether a change is good.
- Comparators: COPE, the coupled-evolution approach behind Edapt
  ([LIT-2479](../literature.d/LIT-2479.md)), and KGCL ([LIT-2313](../literature.d/LIT-2313.md)), against which A48 would ask whether
  a change can be restated as "a precise, independently intelligible
  change specification".

## Note of 2026-11-12: 11 readings of the works of "luria experiment design"

Read on 2026-11-12 among the works of the exchange "luria experiment design"; each reading's NOTE and THEORY hold the detail.

- **DARPA** ([THEORY-1766](../theory.d/THEORY-1766.md)): SAIL-ON's "update its model of the world" after "characterize how the world changed" is the agent-level analogue of revising categories; its novelty hierarchy is a ready-made way to grade "inadequate categories". **Leaves open.**.
- **Liu and Yadav** ([THEORY-1730](../theory.d/THEORY-1730.md)): **leaves open**. STATE-Bench varies only the memory system on fixed tasks. Nothing in it requires revising a schema or a procedure's representation. It could serve only as the "transfer" or downstream-utility check the exchange proposed, not as a test of governed schema adaptation.
- **Bragg et al.** ([THEORY-1790](../theory.d/THEORY-1790.md)): On controls: AstaBench's principle 3 (cost and tool access as confounders) **supports** the cases' control "Matched evidence, tools, models and budgets across arms". It is independent support from a benchmark-design paper.
- **Boult et al.** ([THEORY-1755](../theory.d/THEORY-1755.md)): On the failure kind "schema inadequacy: the grammar cannot express the distinction" versus "missing evidence": **qualifies**. Boult's distinction between rejection under ambiguity (Chow) and recognition of an unknown corresponds to the case's split between "record the uncertainty" and "amend the grammar". The paper warns that a detector built for the first does not serve the second.
- **Thorne, Vlachos, Christodoulopoulos and Mittal** ([THEORY-1728](../theory.d/THEORY-1728.md)): Its failure kind "missing evidence: the ambiguity cannot be resolved", with the correct response "record the uncertainty or ask for more; change nothing", has a direct analogue in FEVER's NOTENOUGHINFO label. FEVER's guidance to annotators to keep world knowledge out of the verdict is a precedent for scoring an abstention as correct. Bears as a design precedent, nothing more.
- **OAEI** ([THEORY-1792](../theory.d/THEORY-1792.md)): The Interactive track's oracle design is a precedent for the case's "deterministic rule-based simulator" reviewer. That reviewer is the exchange's design, not the case's text. Weak bearing.
- **Anonymous** ([THEORY-1786](../theory.d/THEORY-1786.md)): **supports a design element and supplies a ready instrument**. The case's table of failure kinds includes "missing evidence … change nothing", and its rule is that tasks must include "cases where the correct action is no schema change". TRACE-OU-Bench builds both in: INSUFFICIENT_EVIDENCE, REJECT as "unwarranted, redundant", and many NO_UPDATE proposals. Its sequential snapshots match the case's demand that a repair be checked by "later operations on the repaired record". The difference: TRACE-OU scores a decision about a proposal. The case asks an agent to recognize the misfit, and to propose and migrate the change itself.
- **Chong, Zhang, Fan and Du** ([THEORY-1733](../theory.d/THEORY-1733.md)): **supports the design choice** of a performance-gated arm; the paper's reciprocal two-fold protocol (build and gate on one fold, test frozen on the other) is a usable template for that arm.
- **Hegde et al.** ([THEORY-1756](../theory.d/THEORY-1756.md)): **supports** using a KGCL-style restatement as a check on change legibility; note the restatement covers content edits, so a schema change in luria would need change types KGCL does not have.
- **Herrmannsdoerfer, Benz and Juergens** ([THEORY-1762](../theory.d/THEORY-1762.md)): **supplies a baseline and a task taxonomy.** COPE's classification of changes (metamodel-only, metamodel-independent coupled, metamodel-specific coupled) can stratify the study's "schema inadequacy" items. An operation-based history with generated migrators is a natural "explicit migration, informal governance" arm.
- **Orzechowski, Tawfiq and Kosciolek** ([THEORY-1807](../theory.d/THEORY-1807.md)): **supports the scoring design**. The paper shows a schema-derived checker missing exactly the class of error CASE-253 cares about (changes of meaning), and checks whose flags corrupt correct work when acted on, which argues for the case's hidden-assertion oracle with known ground truth and for counting regressions. It also supplies a design lesson the case can adopt: compare every checker with a trivial baseline and with a random flag at the same rate.

The case is unchanged.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A18 §8 and A20


Two designs from the exchange (ChatGPT, 2026-11-30), both A's, both
offered as refinements of this case rather than new leads.

- **A18 §8, longitudinal arms.** Three conditions, "A fixed collection of
  source documents with retrieval", a record with revisable contents and a
  fixed schema, and one whose schema "can both be revised through
  explicitly authorized procedures", over repeated rounds with domain
  changes, total resources matched "including maintenance, review and
  schema-revision costs", and a final task not in the corpus. Prediction:
  the revisable arm's advantage "should be most visible following changes
  that make the inherited representational apparatus inadequate", and "It
  need not outperform the fixed conditions under stationary demands". A:
  "Its novelty lies mainly in combining longitudinal inquiry, matched
  lifetime costs and later acquisition tasks." The fixed-or-modifiable
  arms and the misfit tasks are already this case's.
- **A20, relation errors.** Plant relation errors ("A necessary premise
  represented as corroboration", "Corroborating evidence represented as a
  necessary premise", "A contested interpretation represented as the
  premise of a result that requires only a shared weaker proposition", "An
  application represented as part of the warrant of an independently
  demonstrated formal result") and compare reviews over plain documents,
  untyped links and a typed record. This case's seed, [CASE-131](CASE-131.md), is already
  one such error. A names [CLAIM-1406](../claims.d/CLAIM-1406.md) and [CLAIM-1287](../claims.d/CLAIM-1287.md) as pilot clusters, and
  a limit: the test "must distinguish the effect of representing relations
  from the effect of the prior editorial work that established them".

Neither has a sample, scoring rule or way of fixing the ground truth. The
case is unchanged.
