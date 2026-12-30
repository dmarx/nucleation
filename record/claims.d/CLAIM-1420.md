---
number: 1420
status: Proposed
formerly:
- CLAIM-tmpjom83
title: 'One dominant ranking makes the web a monoculture whose failures are correlated'
short_label: "Ranking monoculture"
statement: >-
  Where one ranking dominates, every publisher optimizes for the same
  correlates, so the web converges on pages written for one reader, the
  ranking's errors become everyone's, and gaming pays because a single
  target suffices; a plurality of rankings that read different correlates is
  then a remedy beyond competition, since a correlate is unreliable for
  gaming when the evaluators that read it differ, as it is for a shortcut
  when the training family breaks it; and shared algorithmic rankings can be
  adopted by each party even when all would do better without them
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that content optimized for one dominant ranking is no more
  homogeneous than content in a market of several rankings; or that gaming
  pays as well against several rankings reading different correlates as
  against one.
tags:
- search-and-ranking
- economics
- society-and-governance
- learning-theory
date: '2026-11-27'
line:
- organizational-normativity
- learned-structure
- gamed-evaluators
answers:
- QUESTION-549
rests_on:
- CLAIM-1002
- CLAIM-1406
- CLAIM-1381
grounds:
- THEORY-835
summary: >-
  The monoculture part of the owner's request of 2026-11-27. It uses
  [THEORY-835](../theory.d/THEORY-835.md) (Kleinberg and Raghavan: a shared algorithmic ranking that
  each firm prefers whatever the other does, with which both and total
  welfare do worse) and [CLAIM-1002](CLAIM-1002.md) (perspectives help only if their failures
  are independent). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1406, CLAIM-1399 — Proposed, Open or new; the claims it rests on, the question, and the claim on language-model readers -->

# CLAIM-1420: One dominant ranking makes the web a monoculture whose failures are correlated

## The claim

**Homogeneity.** With one ranking that matters, every publisher reads the
same guidelines and optimizes the same correlates. Pages converge on one
shape, the shape the ranker rewards. This is the agricultural sense of
monoculture: one variety everywhere.

**Correlated failure.** [CLAIM-1002](CLAIM-1002.md) says parallel perspectives raise the chance
of an answer only insofar as their failures are independent. One ranking
reading one set of correlates fails the same way for everyone. Its blind
spots are the web's blind spots.

**Why each adopts it anyway.** [THEORY-835](../theory.d/THEORY-835.md) is Kleinberg and Raghavan's result.
For decision-makers using a noisy ranking, there can be a shared algorithmic
ranking that each strictly prefers whatever the others do, and with which all
of them, and total welfare, do worse. Each publisher optimizing for the
dominant ranker, and each engine copying the dominant ranker's signals, can
be that equilibrium.

**Plurality as the remedy.** [CLAIM-1406](CLAIM-1406.md) says a shortcut is prevented by a
family in which the correlate is unreliable. For gaming, plurality is that
family. If rankings read different correlates, manufacturing any one
correlate buys rank in only one of them, and only having the quality buys it
in all. Competition in search is then worth more than lower prices or better
service. It makes the correlates unreliable to game.

## The language-model turn

Answer engines trained on the same web, and retrieving from it
([CLAIM-1399](CLAIM-1399.md)), deepen the monoculture. Their readers share training data
and tastes, so content optimized for one is optimized for most.

## What it does not say

That rankings must differ arbitrarily. They must read different *correlates*
of quality, so that only the quality itself is common to all of them.

## Note of 2026-12-05: Krier (2026), read

A parallel, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), argues for model diversity on the same ground in another domain: "a monoculture (Bommasani et al., 2022) of base models will share correlated blind spots and biases that adversaries can easily leverage" (p.12), and multiple lineages can "cross-examine outputs" (p.13). The claim's mechanism, that gaming pays against one target, supports his argument; his gives no evidence on rankings.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A7 §4, §9 and A8 §7

A7 (ChatGPT) applies the claim's correlated failure to ad screening,
without citing it. §4: "Centralized screening, by contrast, can introduce
correlated failure modes. If a particular form of deception passes a
widely used screening mechanism, it may gain access to a very large
population of audiences." §9's model compares one shared evaluator that
passes a deceptive advertiser with probability p against n independent
evaluators that all pass it with probability p^n: "the expected fraction
of publications admitting the advertiser is identical in both
arrangements. But the distribution of failures differs dramatically." A
gives the converse: "a single rejection by a competent central evaluator
can protect everyone, whereas distributed systems may allow scammers to
seek out permissive publishers", and concludes for "**layered, polycentric
quality assurance**". The model measures universal admission, as its
caption says, not reach; an advertiser needs only some permissive
publishers, which the claim's plurality remedy must also answer.

A8 §7 adds the selection side, as the claim's monoculture does: "A
business can become more successful by becoming valuable to a network of
independently evaluating relationships. Alternatively, it can become
successful by becoming particularly effective at satisfying a centralized
allocation mechanism." Filed under [CLAIM-1921](CLAIM-1921.md). No change proposed.

A23 §VII.1 (exchange l.7484-7494), at the owner's U18 on LLM-mediated
software development and OpenAI's interest in advertising, applies the
claim's language-model turn to the choice of dependencies, without
citing it: "Those relationships constituted a distributed curatorial
ecology. LLM-mediated development increasingly delegates part of that
selection to assistants. A small number of widely deployed models could
therefore acquire substantial influence over which projects enter new
software. This could create correlated selection pressures across
otherwise independent development communities." It extends the claim
from ranking pages to selecting packages: a few assistants recommending
libraries are one ranking read by every project, so their errors and
favours become correlated across projects. It is a hypothesis. A23
§XVII's nearest test ("Compare generated dependency graphs under
controlled commercial objectives, holding user requirements and
technical adequacy fixed") measures commercial distortion, not
correlation. No change proposed.
