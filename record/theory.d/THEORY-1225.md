---
number: 1225
status: Proposed
formerly:
- THEORY-tmpyx5bf
title: 'Slavery''s legacy shapes white Southern attitudes'
short_label: "Slavery shapes attitudes"
statement: >-
  Among white Southerners today, those living in counties where a larger
  share of the 1860 population was enslaved are somewhat less Democratic,
  less supportive of affirmative action and more racially resentful, by
  about a tenth of a standard deviation per standard deviation of slave
  share, and colder toward black Americans, by about a third; the difference
  is not accounted for by the present black share of the population, and in
  voting it appeared after Reconstruction rather than before the war, which
  supports its origin in the incentives that emancipation gave planters to
  repress black labor and votes, and its local transmission thereafter
version: 2
history:
- version: 2
  date: '2026-12-24'
  note: >-
    A dated note added: the step from timing to an origin in emancipation is
    disputed by Bateman and Schickler (THEORY-tmpmutjh, which `rivals` this entry) and
    defended by the authors (THEORY-tmpkniyg). Status, statement and promote_when
    unchanged.
tags:
- society-and-governance
- social-science
- causality
date: '2026-10-30'
source:
- LIT-1388
extends:
- THEORY-889
promote_when: >-
  An independent re-analysis or replication, by others than the authors,
  that keeps the county association between 1860 slave share and present
  white Southern attitudes after accounting for spatial dependence among
  neighbouring counties and for where respondents' families lived in the
  past rather than where respondents live now, and that confirms the
  post-Reconstruction timing in data that separate white from black voters.
  The transmission half needs more: evidence linking the attitudes of
  parents or of earlier local populations to the 1860 slave share of their
  own county, so that intergenerational transmission is shown for the
  counties in question and not inferred from a national panel. It is refuted
  if the association disappears among residents whose families were not in
  the county, or if it is accounted for by a present-day confounder the
  instrument shares with attitudes.
summary: >-
  The wide form of Acharya, Blackwell and Sen (2016), [LIT-1388](../literature.d/LIT-1388.md), kept here when the status review of
  2026-10-30 narrowed [THEORY-889](THEORY-889.md) to what the analysis measured and promoted it
  ([ADR-065](../decisions.d/ADR-065.md)). The paper argues that the attitude difference originated in emancipation's incentives to
  repress black labor and votes and was transmitted locally. The causal reading rests on an untestable exclusion restriction,
  residence stands in for descent, and the transmission evidence is not tied to county slavery.
---
<!-- pattern-ok-file: retired-citations THEORY-tmpmutjh, THEORY-tmpkniyg — Proposed; the two sides of the dispute over this account's timing -->

# THEORY-1225: Slavery's legacy shapes white Southern attitudes

## Source

[LIT-1388](../literature.d/LIT-1388.md), read in full in [NOTE-1089](../notes.d/NOTE-1089.md). What the source measured is [THEORY-889](THEORY-889.md), which this entry extends.

## The claim

Acharya, Blackwell and Sen argue that slavery's prevalence in 1860 caused
present white Southern attitudes by way of its abolition: emancipation gave
planters incentives to repress black labor and votes, which widened local
attitude differences after Reconstruction, and families and local
institutions passed them on.

## What would settle it

The promote_when, carried word for word from [THEORY-889](THEORY-889.md) when that entry was narrowed. More readings of the same source cannot settle it.

## Note of 2026-12-24: the step from timing to origin is disputed

This entry depends on the disputed claim. Its statement says that the
difference appeared after Reconstruction rather than before the war, "which
supports its origin in the incentives that emancipation gave planters".

- **The challenge.** Bateman and Schickler ([THEORY-tmpmutjh](THEORY-tmpmutjh.md), from [LIT-tmpis0ws](../literature.d/LIT-tmpis0ws.md); their article,
  [LIT-tmpmbqt4](../literature.d/LIT-tmpmbqt4.md), is unread) report that votes on slavery and free Black rights already
  followed slavery's prevalence before the war, and conclude that abolition's
  effect cannot be told from slavery's earlier effects.
- **The reply.** The authors ([THEORY-tmpkniyg](THEORY-tmpkniyg.md), from [LIT-tmpy0lld](../literature.d/LIT-tmpy0lld.md)) grant the correlations, and
  report that most lose significance under controls and that their main
  results hold with earlier slavery controlled. Some prewar relations remain,
  and several of the null results are imprecise ([NOTE-tmpcn648](../notes.d/NOTE-tmpcn648.md)).
- **What survives if the challenge is right.** That slavery's prevalence
  shapes present white attitudes, that present black share does not account
  for it, and that local transmission carried it. What falls is the support
  that the timing gives to an origin in emancipation; the critics still expect
  that Reconstruction added to the difference.
- **The `promote_when`** already asks others than the authors to confirm the
  timing in votes that separate white from black voters. Neither text meets
  it: the reply is the authors' own, and the challenge tells against the
  timing.
