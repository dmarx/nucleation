### Added

- A brief for writing one section of a manuscript as finished prose, with its bookkeeping in a separate notes file ([BRIEF-027](record/briefs.d/BRIEF-027.md)).
- A manuscript's outline now says what is fixed: the thesis, the definitions, each section's claim, what each case is for, and what is left open. Writers first give that argument with nothing added, and then list what they would add or change, which is checked before the owner decides. A new brief compares the finished text with the outline ([BRIEF-030](record/briefs.d/BRIEF-030.md)), beside new ones for fact-checks ([BRIEF-028](record/briefs.d/BRIEF-028.md)) and cold reads ([BRIEF-029](record/briefs.d/BRIEF-029.md)).
- An outline also lists the cases its argument still needs. They are looked for and checked, and the owner chooses among them, before any prose is written ([BRIEF-031](record/briefs.d/BRIEF-031.md)).

### Changed

- Manuscripts are written as the finished text ([ADR-tmpd6ehf](record/decisions.d/ADR-tmpd6ehf.md)). A writer may build on the motivating draft's prose, and may propose sources and facts the record does not hold. The text cites entries by code alone; standings, voices and provenance stay in the notes. This amends four of [ADR-143](record/decisions.d/ADR-143.md)'s invariants.
- The write-manuscript skill follows it in steps 2a, 5, 6, 7 and 8, and its review now begins with a reader who gets only the text. The outline brief ([BRIEF-011](record/briefs.d/BRIEF-011.md)) puts standings and voices in one table at the end.
- A brief no longer lists the runs it was used in. The commit of a run's work names the brief instead ([ADR-163](record/decisions.d/ADR-163.md)).
