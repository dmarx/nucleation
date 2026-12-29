---
number: 9
status: Active
title: Judge whether a lead can be delegated to an agent
short_label: "Judge lead delegability"
slug: judge-delegation
summary: judging, for each of a list of LEADs, whether an agent could carry it out
  alone, and writing the `delegation` field
revision: 4
date: '2026-12-24'
preface:
- SEC-002
purpose: 'Judge, for each of a list of LEADs, whether an LLM agent could carry it
  out alone, start to finish (`delegation: agent`), or a step needs a person (`delegation:
  human`), and write the field, in a shared tree.'
used:
- date: '2026-12-05'
  pr: the pull request sweeping the Open leads' delegation
  outcome: 'First use (v1); four workers over the 351 Open leads unjudged after
    ADR-173: 179 agent, 172 human, 106 marked unsure. The workers split on three
    cases the brief left open (a lead already partly run, a Deferred commercial
    book, compute), and the lead reconciled five leads to the rules v2 states. In
    review the owner ruled that a reading-only lead is an agent''s, and 49 reading-only
    leads judged `human` were changed to `agent` (v3).'
---

# BRIEF-009: Judge whether a lead can be delegated to an agent

## Parameters

- `{TREE}`: the working tree, shared with other workers.
- `{LIST}`: a file listing your lead codes, one per line.
- `{OUT}`: your findings file, `{FINDINGS}` (see your standing
  instructions), one line per lead.

## The brief

[ADR-173](../decisions.d/ADR-173.md) (`record/decisions.d/ADR-173.md`) gives each LEAD a
`delegation` field: `agent` when an LLM agent could carry the lead out
alone, start to finish, with what it can reach itself; `human` when some
step needs a person. Read the ADR first. The owner's examples of `agent`
are "a lead suggesting reading deferred work, a numerical simulation".

Other workers write in the same tree at the same time, on other leads.

### Hard rules

- **Edit only your leads, and only by adding one line**: `delegation:
  agent` or `delegation: human`, directly after the `stage:` line of the
  frontmatter. Change nothing else, not even whitespace. If a lead already
  has `delegation:`, leave it.
- **Do not commit, push, stage, stash, checkout, reset or pull.** The lead
  commits. Do not run `luria repair`, `link --fix`, `index` or `lint`.
- **No network.** Judge from the record: the lead, the entries it names
  (a CASE it runs, the LITs it reads), and their status notes.
- Keep any helper script in a folder of your own under the scratchpad,
  never at its top level.

### How to judge

Read the whole lead, and the CASE or design it says to run when the lead
alone does not say what running it takes. Then ask of every step: can an
agent in a cloud session, with a shell, Python, ordinary compute, the
record, and lawful access to the open web, do it with no person's help?
`agent` only if every step passes. Otherwise `human`.

- **Reading.** A lead whose only method is `reading` is `agent`, whatever
  the standing of its works (the owner's ruling of 2026-12-05). Reaching a
  lawful copy is part of the agent's work; when none is reached, the
  worker asks the owner for one, and that request does not make the lead
  `human`. A lead with other methods besides reading is judged by them.
- **Formal and conceptual** (a proof, a derivation, a model, a
  distinction, a construction): `agent`, unless a step is an owner's
  ruling or judgement the lead reserves to the owner.
- **Empirical.** `agent` for a simulation, a computation, an experiment run
  on LLM agents or models it can run, analysis of data the record holds or
  a public dataset it can download, and coding entries the record holds.
  `human` for human participants, coders or raters (an LLM coder does not
  count where the lead asks for a human), interviews, field or lab work,
  data behind registration or payment, the owner's private data, or
  compute beyond a session (training a large model).
- **Historical.** `agent` when the sources are the record, its git history
  or public archives; `human` when they are private or need a visit.
- **Operationalization** (working out how something could be advanced):
  `agent`, unless it ends in a choice reserved to the owner.
- **`blocked_on`.** When the lead is blocked on something only a person can
  clear (a copy, a ruling, a host to allow), `human`.
- **A lead already partly run.** Judge what remains, from its dated notes,
  not the original plan. When nothing remains but the owner's choice
  between alternatives a run filed, a promotion, or closing the lead,
  `human`. When real work an agent could do remains, `agent`, even if the
  owner will also have a choice to make: adopting a result is not a step of
  the lead, or every lead would be `human`.
- **Compute.** A session has CPUs and no GPU. Training or fine-tuning
  beyond a small model, or runs that take GPU-hours, are `human`, unsure.
- **"A second coder" or "a rater"** with nothing saying a person is meant
  may be another agent: `agent`. Only a lead that asks for a human, or for
  people's judgements as data, is `human` on that account.
- **When in doubt, `human`**, and say why on your line: an `agent` lead is
  handed to a worker, so a wrong `agent` costs a failed run.

## Your report

Write `{OUT}` as one line per lead: `CODE<TAB>agent|human<TAB>sure|unsure<TAB>reason`
(a reason of at most 20 words: the step that needs a person, or what
makes it the agent's).
After the last lead, write a line `---` and, under it, in under 40
lines, anything about the brief that did not fit and your "For the
retro" section. Reply with the pointer your standing instructions ask
for and the counts.

## Changes

- v2 (2026-12-05): rules for a partly run lead, a Deferred commercial
  work, compute and an unspecified second coder, after the first run's
  workers split on them.
- v3 (2026-12-05): a reading-only lead is `agent`, at the owner's review
  comment "reading-only LEADs get 'agent' delegation"; the rule on a
  Deferred commercial work is dropped.

- v1 (2026-12-05): written for the sweep after [ADR-173](../decisions.d/ADR-173.md).
- v4 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
