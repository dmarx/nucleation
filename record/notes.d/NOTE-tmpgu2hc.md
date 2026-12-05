---
status: Read
paper: LIT-tmp90ofa
title: 'Jayshree, Sharma, Agrawal and Jiang — a recorded cause helps a supervisor calibrate trust only when an explicit rule turns it into magnitude'
version: 1
history:
- version: 1
  date: '2026-12-05'
  note: >-
    Read in full by the lead, not delegated, from the arXiv PDF of
    2612.04824v1, fetched 2026-12-05 with no obstacle and extracted with
    pdftotext: §§1–12, Tables 1–11 and the figure captions. The text is
    two-column, so the plotted values in Figures 2–3 were read from the
    captions and prose, not from the plots. The quotations below were
    checked against the extracted text.
date: '2026-12-05'
summary: >-
  On a benchmark that fails each task four ways with matched outcomes,
  outcome-only trust memory is miscalibrated in both directions; a
  claim-level graph recording each failure's cause improves on it but not
  consistently on skill-conditioned memory; an explicit update rule driven
  by the cause does most of the work, about sixfold lower regret than the
  graph alone with the true cause and part of that with an inferred one.
  Lineage alone does nothing; task success is unchanged.
---

# NOTE-tmpgu2hc: Jayshree, Sharma, Agrawal and Jiang — a recorded cause helps a supervisor calibrate trust only when an explicit rule turns it into magnitude

## Contribution

A lead agent that delegates to specialist subagents has to decide how much
to trust each one after it fails. The paper isolates the cause of a failure
from its outcome. Each base task is failed four ways with the same wrong
answer: missing context, tool failure, out-of-specialty routing and
persistent reasoning weakness. Each cause has a different correct trust
update. It then compares supervisor memories that record more or less of
why. The result is that recording the cause is necessary but not enough;
an explicit rule that maps the cause to an update is what calibrates.

## Key results

- **Benchmark (§4, Table 1).** CausalTrustBench has 200 base tasks and
  800 episodes. Each run tests on 40 base tasks, 160 episodes. The oracle
  target is zero for missing context and tool failure, a scoped penalty for
  out-of-specialty, and a lasting penalty for persistent weakness. The
  models are GPT-4o-mini, Claude Haiku 5.5 and Llama-3.3-70B, plus a mixed
  team, all through OpenRouter.
- **Outcome memory is miscalibrated both ways (§7, Table 3).** It
  over-penalizes transient failures by about 0.10–0.18 (H1 supported) and
  under-reacts to persistent weakness by +0.24 (H3 supported).
- **The graph against outcome memory (§7).** Regret 0.050 → 0.029, TUSE
  0.032 → 0.018, under-distrust 0.271 → 0.123. McNemar on correct
  same-skill delegation: 383 discordant episodes for the graph against 67.
- **The graph against skill memory (§7).** "we do not claim a general
  superiority" of the graph. On out-of-specialty failures, skill memory
  beats the graph. The graph earns its place on persistent weakness, and
  "the skill label buys scope and the cause buys magnitude."
- **The rule (§7, §9).** With the true cause, the rule gives TCE 0.024
  and regret 0.005, with 825 discordant episodes in its favor against none.
  It "cut regret by about a factor of six relative to the graph alone
  (0.029 → 0.005)". The LLM "handed the same label still does not map it
  onto the right magnitude". With the inferred cause it keeps part of the
  gain (TCE 0.043, regret 0.030). Its regret on missing context (0.054) is
  the highest of any condition, "because a misread cause turns a target of
  zero into a persistent penalty".
- **Ablations (§7).** "Parent links make almost no difference, which tells
  us that in these short episodes the lineage is not what the supervisor
  uses". Removing the persistence and resolution fields hurts TUSE and
  FCSR in all four runs. Masking the cause raises regret, TUSE and FCSR in
  three of four.
- **Where attribution fails (§7).** From the masked graph, missing context
  is identified 28% of the time against 83% from raw history. The model
  "does not make use of the fields recording items provided versus items
  required" (647 of 1,920 pairs misattributed). The provenance extractor
  itself is reliable: origin agent and lineage 0.97–1.00.
- **Blame (§9).** The graph does not stop the supervisor blaming the agent
  for context and tool faults: 204 and 230 cases, against 81 and 82 for
  outcome memory. Graph supervisors "name the cause, often correctly, and
  still lower trust".
- **Cost and benefit (§7).** Downstream success is 0.825–0.845 in every
  condition, "so the benefit is in oversight decisions rather than task
  accuracy". Graph prompts are about 2.8× longer.
- **Recommendation (§9, §11).** "causal state is most valuable when paired
  with an explicit update rule, and when cause inference is reliable enough
  to drive it". The authors also "recommend keeping a human-readable cause
  record for every trust change".

## Assumptions

- Four causes, fixed in advance, with oracle targets set by the authors.
- Persistent weakness is induced by seeded answer corruption, so the effect
  sizes depend on that corruption.
- The update rule is hand-set, not learned.
- The episodes are short, which the authors give as the reason lineage did
  not matter.

## Concepts

Claim-to-trust graph; failure provenance at claim level; outcome-only,
skill-conditioned and raw-history memories; TCE (trust calibration error),
regret, TUSE (trust update scope error), FCSR (false claim survival rate);
over- and under-distrust; true-cause and inferred-cause rules.

## Bearing on the record

- **[QUESTION-458](../questions.d/QUESTION-458.md) (evidence, by the owner's ruling).** The paper
  tests, in agent supervision, the shape of the question's second half:
  whether a change coupled to its recorded reason and to an explicit rule
  does work that the change without them does not. The recorded reason
  alone helps unevenly, and the rule does most of the work. It is not a
  test of schema evolution. It was first filed as a parallel with no edge;
  the owner ruled on 2026-12-05 to treat it as evidence, and the THEORY
  `bears_on` the question.
- **[CLAIM-277](../claims.d/CLAIM-277.md) (contrast, no edge).** That claim makes trust the regularity
  of grants that policies earn "by being right often", an outcome history.
  The paper finds outcome-only trust miscalibrated in both directions when
  failures have different causes. It qualifies outcome-regularity as a
  design for calibrated trust; it does not bear on the claim's own point,
  that authority need not be primitive.
- **[CASE-tmpjffl6](../cases.d/CASE-tmpjffl6.md) (parallel, open in pull request [#960](https://github.com/dmarx/nucleation/issues/960)).** The case of A's
  merge proposal being caught by [ADR-115](../decisions.d/ADR-115.md) is an oversight gain without a
  change in output, like the paper's. A's missing [ADR-115](../decisions.d/ADR-115.md) is a
  missing-context failure, the cause the paper's supervisors misread most
  often. The note goes on the case once [#960](https://github.com/dmarx/nucleation/issues/960) merges.
- **[CASE-253](../cases.d/CASE-253.md) (design, through [LEAD-tmp78iy5](../leads.d/LEAD-tmp78iy5.md)).** The paper's experiment
  design, more than its result, carries over to the proposed study of
  governed schema adaptation: matched causes, a ladder of arms with an
  oracle bound, field ablations, and oversight scored apart from accuracy.

## Limitations

- **Seeded weakness.** Persistent weakness comes from seeded corruption, so
  the effect sizes are the benchmark's.
- **Oracle upper bound.** The true-cause rule uses oracle labels. It bounds
  what cause-aware updating can achieve and is not a deployable system.
- **Post-hoc choices (§9).** After an initial GPT-4o-mini run, the authors
  redefined over- and under-distrust, set the routing penalty and stratified
  the split.
- **Parse failures.** 5–9% of replies are unparseable.
- **Narrow sample.** Three model families, through one provider.
- **Graph alone.** The graph is mixed across models; only Haiku beats both
  baselines.
