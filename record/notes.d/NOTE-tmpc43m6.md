---
status: Read
paper: 'LIT-tmpcm22y'
title: 'Matiisen, Oliver, Cohen and Schulman — a teacher choosing subtasks by the student''s absolute learning progress on each'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1707.00183,
    arXiv v2 of 29 November 2017 (footer: Deep Reinforcement Learning
    Symposium, NIPS 2017), in full including Appendices A–D, fetched
    2026-12-04 with no obstacle, and compared with v1 (1 July 2017), which
    has the same substance. The TNNLS version of record
    (doi:10.1109/TNNLS.2019.2934906) was not attempted: IEEE is paywalled
    and OpenAlex lists no open copy; its PubMed abstract (PMID 31502993,
    fetched without any email address) matches the arXiv abstract.
    Sections cited are arXiv's. The filer rechecked the quotations below
    against the extracted text.
date: '2026-12-04'
summary: >-
  Poses curriculum learning as a teacher–student POMDP, then uses bandit
  heuristics (Online, Naive, Window, Sampling) valuing each subtask by the
  absolute slope of the student's learning curve on it; matches or beats
  manual curricula on 1D addition and Minecraft, where training on the
  final task alone made no progress; uniform sampling competitive in 2D;
  the absolute value mattered most.
---
<!-- inactive-ok-file: CLAIM-756 THEORY-2045 THEORY-2065 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpc43m6: Matiisen, Oliver, Cohen and Schulman — a teacher choosing subtasks by the student's absolute learning progress on each

## Contribution

A teacher–student formulation for supervised and reinforcement learning,
four teacher heuristics, and the finding that the absolute value of the
progress signal matters.

## Key results

- **Signal (§1).** "the Student should practice more the tasks on which it
  is making fastest progress". Taking the absolute value makes forgotten
  tasks get practised again (§3).
- **The objective set aside (§3).** The POMDP methods need many episodes:
  "Therefore, we resort to simpler heuristics."
- **Link to the target (§2.3).** The paper asserts that "good performance in
  the intermediate tasks usually leads to good performance in the final
  task".
- **Results (§4).** On 1D addition the absolute-value variants surpass the
  best manual curriculum. "There is no universal best algorithm";
  "Uniform sampling is surprisingly efficient", especially in 2D. In
  Minecraft, training only on the final task made no progress, and the
  teacher matched the manual curriculum.
- **Credit.** Each task's value is updated from that task's own score
  change (App. B). Gains it produces on other tasks are not credited to it.

## Assumptions

Subtasks are given, discrete and predefined. Subtask competence makes up the
final task. Learning curves are smooth. The teacher sees scores only.

## Concepts

Teacher–student POMDP; learning progress as slope; absolute value against
forgetting; non-stationary bandits.

## Bearing on the record

- **[CLAIM-756](../claims.d/CLAIM-756.md) (contrast, with a weak premise instance).** It values each
  acquisition by its own recent slope, the per-step valuation the claim says
  can misrank. In Minecraft, earlier subtasks were needed for the final one.
  The claim's own case is never tested.
- **[QUESTION-495](../questions.d/QUESTION-495.md).** It answers myopically the question of when investing in
  future learnability beats present competence.
- **[CLAIM-572](../claims.d/CLAIM-572.md) (background).** An example of greedy selection accepted because
  the full problem is intractable.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (parallel).** Uniform sampling is competitive and the manual
  curriculum is hard to beat in 2D, echoing "not reliably".
- **[LIT-2849](../literature.d/LIT-2849.md) and [THEORY-2065](../theory.d/THEORY-2065.md), Skill-It (contrast).** Skill-It models which
  skills help which. This teacher has no model of transfer.
- **Neighbours found on recheck.** [CLAIM-596](../claims.d/CLAIM-596.md) (yields cannot tell a nucleus
  from a head start), [QUESTION-397](../questions.d/QUESTION-397.md), [THEORY-2057](../theory.d/THEORY-2057.md), [LIT-2868](../literature.d/LIT-2868.md).

## Limitations

- The link from subtasks to the final task is asserted.
- The heuristics are not argued to approximate the POMDP.
- Learning and forgetting are valued alike without analysis.
- Three seeds. Minecraft uses one algorithm, and unsuccessful runs were
  discarded (App. D).
- Subtasks are hand-chosen.
