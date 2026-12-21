---
status: Proposed
title: An executive summary says where its line is weak and what would strengthen
  it, not its standing
version: 1
tags:
- record
- style
date: '2026-12-21'
summary: 'At the owner''s word of 2026-12-21. The third section of an executive
  summary, "Its standing", becomes "Where it is weak": the line''s weak points,
  most consequential first, each with what would strengthen it. It reads them
  off the record''s structure: held entries whose warrant is only interpretive,
  empirical claims scoped to the record''s own history or one case, claims under
  an objection, load-bearing Proposed entries, and open questions and leads awaiting
  a ruling. It describes weakness by warrant, evidence and relation, not by status,
  so a promotion review does not leave it stale. First applied to [EXEC-006](../summaries.d/EXEC-006.md). Rejected:
  refreshing every summary''s standing after each review, generating it from the
  view, and folding weaknesses into what would move the line next. The wording
  is the assistant''s (Claude, in this session).'
---

# ADR-tmpgui9x: An executive summary says where its line is weak and what would strengthen it, not its standing

## Context

An executive summary has six sections under [ADR-156](ADR-156.md); the third, "Its standing", says which of the line's entries the record holds and which it only offers. Those are statuses, and statuses live on the entries and in the generated views. The promotion review of 2026-12-07 ([ADR-187](ADR-187.md)) changed many of them, and nothing tied the summaries to the change. Two weeks later, 22 of the 24 summaries reported entries as offered or as promotion candidates that the review had made Active (devlog of 2026-12-21). Restating status in prose is what [ADR-188](ADR-188.md) stopped entries doing to themselves, for the same reason: promoting an item should not mean rewriting prose about it.

What a reader outside the record needs from a summary is judgment that statuses alone do not give: where the line's argument is weakest, and what would make it stronger. The owner, on 2026-12-21: "how about rather than 'standing', EXECs can report on opportunities to strengthen the line, or highlight its weaknesses (e.g. active claims whose warrant is only interpretive rather than demonstrated empirically or analytically)".

## Decision

1. **The third section is "Where it is weak".** It names the line's weak points, most consequential first, and says for each what would strengthen it: a proof, a study, an answer to an objection, a review. It reads them off the record's structure:
   - held entries whose warrant is interpretive only, ranked by how much rests on them, which a demonstration or evidence would strengthen;
   - empirical claims scoped to the record's own history or to one case, or grounded on stipulated cases, which evidence from outside would strengthen;
   - claims under an objection the record holds or offers, which an answer would strengthen;
   - load-bearing Proposed entries ([ADR-156](ADR-156.md)'s rule, kept): an argument leaning on what the record does not yet hold, which a status review would strengthen;
   - open questions the line's account depends on, and leads carried out but not ruled on.
2. **It describes weakness by warrant, evidence and relation, not by status.** It does not inventory which entries are Active and which Proposed; the entries and the line's view carry that. Where a status is the weakness (a load-bearing entry not yet held), it says so as a weakness, and that sentence is the one a promotion review can make stale.
3. **[ADR-156](ADR-156.md)'s "Standing, in the record's words" becomes "Weakness, in the record's words":** the warrant vocabulary (demonstrated, empirical, interpretive), a case's standing, and load-bearing as [ADR-057](ADR-057.md) uses it, not words of the writer's own such as "shaky".
4. **First applied to [EXEC-006](../summaries.d/EXEC-006.md).** Each other summary takes the new section when it is next refreshed (the `exec-promote` brief's refresh step). On adoption, [ADR-156](ADR-156.md)'s section list reads "3. where it is weak", and the `summary-from-view` and `exec-promote` briefs and the EXEC scheme's blurb follow.

## Consequences

- A promotion review no longer leaves every summary's third section behind it. What can still go stale is narrower: a weakness that a later entry answers, or a load-bearing entry that is promoted.
- Writing the section is harder than listing statuses: the writer judges which weaknesses matter most. The ranking by what rests on an entry is the record's own measure and the default.
- The section doubles as a worklist. Its items are what the line's next filing, study or review should address, and "What would move it next" can point at them rather than repeat them.

## Alternatives considered

- **Keep "Its standing" and refresh every summary after each promotion review.** It works, at the cost of a sweep of every summary per review, and the 22 lagging summaries show the sweep is not done.
- **Generate the standing from the view.** The view already lists each member's status. A generated list adds nothing the view lacks; the summary's value is the judgment.
- **Fold weaknesses into "What would move it next".** The actions would lose the diagnosis that says why each is worth doing.
