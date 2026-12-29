# Short labels, shard adm01

- **Labels written:** 145, one for every heading of the sheet (26 BRIEF, 27 SEC,
  73 ADR, 4 POSTMORTEM, 15 RETRO). The check reports 0 problems.
- **Documents opened:** the 27 SEC passages on the sheet (the start of each),
  and SEC-016 to 019, 025 and 039 beside them, since the sheet gives a SEC no
  summary; and the `map-members` query in `views.yaml`, for SEC-006. Every other
  label comes from the sheet, whose summaries are cut off for most ADRs and RETROs.

## Least sure

- POSTMORTEM-001, 002, 003 "... (refiled)": each is Superseded by a RETRO with the same title, so it is named as refiled. Runner-up "(dup)", the brief's form.
- ADR-064 "Lawful-copy rule, v1": Superseded by ADR-074, which keeps its rule. "v1" is mine. ADR-076 "Synthesis scheme, v1" likewise.
- ADR-142 "Lead-worker saving rule": the Rejected alternative to ADR-141 "Save all work as it goes"; it also covers long computations.
- ADR-024 "Agent, self and person": drops "individual" and the four unities. Runner-up "Four unities kept apart", opaque alone.
- ADR-065 "Titles set promotion bar": ADR-148 since moved the rule from titles to statements. Runner-up "Promote on what's stated".
- ADR-072 "Second-time rule limited": needs the rule known. Runner-up "When to file an idea".
- ADR-084 "Syntheses add no claims": gives half of the decision; the other half is that what adds is a CLAIM.
- ADR-158 "Terms' readings are held": hard to follow outside the record.
- ADR-114 "Register stand-in works": drops supplements. Runner-up "Every read work gets LIT", jargon.
- ADR-135 "Obstruction work renamed" and RETRO-006 "Obstruction manuscript": "Obstruction" stands for "From Obstruction to Reorganization".
- RETRO-010 "Wrong kinds of filing": names the recurring error. Runner-up "Session of 23–25 Nov".
- RETRO-001, 013, 014, 016, 017, 019 "Session of ...": dates only, after RETRO-015's label.
- SEC-012, 015 "Map of a line", "Map of a work": their titles are the placeholder `{term.label}`.
- SEC-014, 020, 021, 031: pairs with one title each, told apart as "A work's ..." and "A line's ...".
- ADR-189 "Briefs as templates": Active, but ADR-211's summary says it replaces ADR-189's arrangement.

## Titles and summaries that seemed wrong

- ADR-189 is Active though ADR-211's summary says "This replaces ADR-189's ..."
  (cut off on the sheet; I did not open either). Whether its status should change
  is for the lead to check.
- SEC-012 and SEC-015 show `{term.label}` wherever a page prints a raw title.

## For the retro

- Right: opening the SEC passages settled the pairs that share a title; the sheet
  alone could not.
- Wrong: the brief asks for labels to be saved after each 25 KB part. I saved
  after the first, then read the remaining four parts together and saved once.
- Wrong: the brief has no form for a document refiled under another scheme, nor
  for a Superseded rule whose successor restates it.
