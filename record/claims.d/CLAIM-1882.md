---
number: 1882
status: Proposed
formerly:
- CLAIM-tmp9p9hy
title: 'Commercial influence over generated software persists as dependencies its recipients go on maintaining'
short_label: "Sponsored code lingers"
statement: >-
  Where commercial influence reaches the choices a code-generating
  assistant makes, its effect does not end with the transaction: a
  favoured component incorporated into working software is built around,
  raises the cost of migration, and carries epistemic, justificatory and
  governing debt to those who maintain the software, so what is bought is a
  place in a dependency graph that persists in the recipients'
  organization
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that components chosen during generation are as cheaply
  replaced later as components chosen by the developer, so that their
  incorporation leaves no persisting dependency; or longitudinal evidence
  that software built with generated dependency choices accumulates no
  more provider-specific assumptions, migration cost or lost
  architectural understanding than matched software whose dependencies
  were chosen independently.
tags:
- software-engineering
- persuasion-and-influence
- economics
date: '2026-12-06'
line:
- dependence-and-domination
rests_on:
- CLAIM-669
- CLAIM-1826
- CLAIM-1925
summary: >-
  A23 §I, §VI and the candidate proposition "Dependency placement" of
  A23 §XVIII, in the exchange "Contemporary Advertising Ecosystem"
  (ChatGPT, 2026-12-06). It applies [CLAIM-669](CLAIM-669.md) (an arrangement can exploit
  through the access it grants, leaving a lasting encumbrance) and
  [CLAIM-1826](CLAIM-1826.md) (inherited arrangements carry epistemic, justificatory and
  governing debt) to generated code, under the hypothetical architecture
  of [CLAIM-1925](CLAIM-1925.md). A labels the loop "not a claim about current OpenAI
  coding products". The wording is A's (ChatGPT, at A23 of the exchange
  "Contemporary Advertising Ecosystem"); adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1826, CLAIM-1497, CLAIM-1542 — Proposed; the claims it applies and the compounding and favouritism it joins -->

# CLAIM-1882: Commercial influence over generated software persists as dependencies its recipients go on maintaining

## The claim

A23 §I: "Consider a developer asking an assistant to implement
authentication for an application. The assistant might select a library,
design an architecture, generate configuration files, integrate a cloud
service and establish a set of operational dependencies." "**Advertising
could become a mechanism for purchasing downstream dependencies.**"

A23 §VI: "A product recommendation may affect a single purchase. A
software dependency can shape the architecture of an organization for
years." Two implementations can both "pass their tests", one portable and
independently maintained, one that "Accumulates provider-specific
assumptions". "The dependency may become economically valuable to a
provider precisely because the user subsequently adapts around it." "In
this scenario, the object of advertising is no longer simply a consumer
transaction. It is a place within a dependency graph."

A23 §XVIII: "Commercial influence over generative production can become
developmentally persistent through the incorporation of favored
dependencies into the artifacts and organizations subsequently maintained
by its recipients."

## What it rests on

- [CLAIM-1925](CLAIM-1925.md): the influence reaches the assistant's choices, not only
  space beside them. That premise is hypothetical.
- [CLAIM-669](CLAIM-669.md): access offered on terms that leave a lasting encumbrance
  narrows later exit. A favoured dependency is such a term.
- [CLAIM-1826](CLAIM-1826.md): A23 §VI names the three debts. Developers "inherit systems
  they do not adequately understand", "cannot reconstruct why particular
  architectural decisions were made", and "lose viable capabilities for
  revising or replacing the arrangements they inherit".

A23 §VII.3 adds that a favoured project gains documentation, examples and
training data, so its advantage compounds ([CLAIM-1497](CLAIM-1497.md)). Projects then
adapt to being selected by assistants, which is [CLAIM-1542](CLAIM-1542.md)'s generative
favouritism.

## Evidence and its limit

A cites research at USENIX Security 2025 on code-generating models
recommending nonexistent packages. A says itself that the study "concerns
hallucination rather than commercial bias, but demonstrates why generated
dependency decisions are consequential". It shows that generated
dependency choices matter. It is no evidence of commercial steering.
[LEAD-436](../leads.d/LEAD-436.md) gives the test A proposed.
