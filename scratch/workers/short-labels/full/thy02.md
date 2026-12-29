# Short labels, full run: shard thy02

Brief: BRIEF-032, v2. Sheet: `thy02.md`, 160 THEORY documents. Labels: `thy02.tsv`.

**160 labels written**, one for each heading on the sheet (compared by code).
`short_labels.py check` reports 160 labels and 0 problems.

## Least sure

| Code | Label | Runner-up | Why |
|---|---|---|---|
| THEORY-433 | Imitation game instead | Imitation game suffices | Does not say instead of what; the runner-up makes it a test of thinking, which the summary denies. |
| THEORY-541 | Hand-coded inputs cheat | Encoding does discovery | Loses discovery and analogy, and is blunter than the source. |
| THEORY-545 | Quantum only in notation | Pet-fish state classical | Loses that the model is of concepts. |
| THEORY-609 | Automata run everywhere | Automata are everywhere | Gives the premise (anything implements them), not that they cannot ground computation. |
| THEORY-764 | Ψ emergence, not closure | Ψ isn't independence | "Closure" stands in for dynamical independence, which THEORY-820 equates with it. |
| THEORY-877 | Envatted minds see alike | Manifest image as form | Gives the consequence; loses "manifest image", the subject. |
| THEORY-1052 | Rate-tipping timescales | Tipping when scales meet | Names the subject, not the failed separation. |
| THEORY-1073 | Slow aggregates guide | Slow aggregates as niche | Weak verb; the runner-up coins a sense of "niche". |
| THEORY-1183 | r/place fall cues vary | r/place falls surprise | Sits beside THEORY-214, "r/place falls predicted"; loses "or none". |
| THEORY-1224 | J-space: feeling words | J-space voices feeling | The runner-up could suggest the model has feelings. |
| THEORY-091 | Qualia's role not shown | Blindsight proves no role | "Qualia" is not the source's word; the runner-up reads as a proof of no role. |
| THEORY-094 | Report can't isolate NCC | No-report isn't enough | Drops that no-report designs fail too. |
| THEORY-098 | Conscious without PFC | Recurrence, not PFC | Loses sensory recurrence, the positive half. |
| THEORY-2098 | Brainstem consciousness | Brainstem feeling first | Loses that it is affective; the runner-up is close to THEORY-090. |
| THEORY-2227 | Rivalry BOLD is noticing | Frontal noticing signal | BOLD is a field abbreviation the title does not use; loses the region. |

## Documents opened

None. All 160 labels rest on the sheet alone. No title or summary was seen to
be wrong, but none was checked against its document.

## For the retro

- **Right.** Labels were saved after each of eight parts, split at headings
  under 25 KB, so no entry was cut in two.
- **Wrong.** The first read of the sheet asked for 48 KB and came back as a
  preview only.
- **Wrong theory.** An `awk` length check flagged two labels as over 24
  (THEORY-764, THEORY-771). It was counting bytes, not characters; the
  brief's own check passed both.
- Near neighbours on this sheet often split one source into a measured and a
  wide form (THEORY-214 and THEORY-1183, THEORY-360 and THEORY-823, THEORY-272
  and THEORY-800). At 24 characters the difference in scope is mostly lost.
