---
number: 1397
status: Proposed
formerly:
- CLAIM-tmpe27ub
title: 'SEO is adversarial and causal Goodhart, and a ranking escapes only by reading effects costly to forge'
short_label: "SEO as Goodhart"
statement: >-
  Of the variants into which Goodhart's law has been divided, search engine
  optimization is chiefly the adversarial and causal kinds: publishers
  optimize against the ranking, and they intervene directly on effects of
  quality, such as inbound links, cutting the causal path from quality to
  the signal; the regressional and extremal kinds follow without any gaming,
  since the top of a ranking by a noisy indicator over-represents pages whose
  indicator overstates them; so the escape CLAIM-1381 gives, reading
  effects of quality, holds only for effects whose forgery costs at least as
  much as the quality, since an effect of the truth, read, is reliable until
  it is forged
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    CLAIM-1086 moved from rests_on to complements, in the follow-up to the
    promotion review of 2026-12-07, at the owner's word ("open the
    follow-up PR as recommended"; the curation entry of 2026-12-07 08:56,
    section 10): it uses only the diagnosis CLAIM-1086 shares with its
    alternative CLAIM-1028 (effect against correlate under intervention),
    not the choice between them. The premise check found the edge
    misplaced. No change to the statement.
role: thesis
warrant: interpretive
defeated_if: >-
  A ranking signal that is an effect of quality, cheaper to forge than to
  earn, and that stays reliable under optimization pressure; or evidence that
  top-ranked pages are not over-represented among those whose signals
  overstate their quality when no one games the ranking.
tags:
- search-and-ranking
- economics
- epistemology
date: '2026-11-27'
line:
- learned-structure
- organizational-normativity
- gamed-evaluators
works:
- organizational-origins-of-misalignment
answers:
- QUESTION-549
rests_on:
- CLAIM-1381
grounds:
- THEORY-2402
complements:
- CLAIM-1086
summary: >-
  Filed at the owner's request of 2026-11-27 to relate SEO to Goodhart's
  law. The division into regressional, extremal, causal and adversarial
  variants is Manheim and Garrabrant's (2018), from the assistant's memory
  and unregistered ([LEAD-311](../leads.d/LEAD-311.md)). It sharpens [CLAIM-1381](CLAIM-1381.md)'s ending
  condition using [CLAIM-1086](CLAIM-1086.md)'s point that forged smoke deceives anyone who
  knows fire by its smoke. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1381, CLAIM-1086, CLAIM-1420 — Proposed, Open or new; the claims it rests on, the question, and the lead -->

# CLAIM-1397: SEO is adversarial and causal Goodhart, and a ranking escapes only by reading effects costly to forge

## The claim

Manheim and Garrabrant, as the assistant recalls them, divide Goodhart's law
into four variants. SEO shows all four:

| Variant | The mechanism | In search |
|---|---|---|
| Regressional | selecting on a noisy indicator selects its noise too | the top results are over-represented by pages whose signals happen to overstate them, with no gaming at all |
| Extremal | the indicator–target relation that holds in the bulk fails in the tails | the relation between links and quality, fitted on ordinary pages, fails at the extremes rankings select from |
| Causal | intervening on a correlate does not move the target | buying links moves the signal without moving the quality that ordinarily causes links |
| Adversarial | agents optimize against the indicator | publishers, and link sellers serving them |

The causal variant is [CLAIM-1086](CLAIM-1086.md)'s distinction. A system that reads an effect
of the truth, as smoke is of fire, survives interventions on the truth, but
"forged smoke deceives anyone who knows fire by its smoke". Inbound links are
an effect of quality, and link-buying forges them.

## What it sharpens

[CLAIM-1381](CLAIM-1381.md) said the arms race ends where the ranking reads effects of
quality that cannot be manufactured more cheaply than the quality itself.
The variants say why both parts of that are needed:
- **An effect, not a correlate.** Otherwise the causal variant applies even
  without forgery.
- **Costly to forge.** Otherwise the adversarial variant forges the effect.

The regressional and extremal variants remain even then. They need no gaming,
so no ranking escapes them entirely. They are the cost of selecting by any
noisy indicator.

## What it does not say

That forgery cost can be made high everywhere. Where it cannot, the remaining
remedy is plurality of rankings ([CLAIM-1420](CLAIM-1420.md)), which raises the cost of
forging for all of them at once.

## Note of 2026-12-02: grounded on an expected reading

Added `grounds: THEORY-2402`, an expected reading filed at the owner's direction of 2026-12-02 ("go ahead and write expected readings where they're still needed"). The claim names Manheim and Garrabrant's four variants, which no reading stood behind. Under [ADR-167](../decisions.d/ADR-167.md) the reading's Proposed standing carries to this entry, and the dependence marks the work as one to read sooner. The edge is the assistant's (Claude's).
