# Short labels, full run: lit11

Brief: BRIEF-032, v2. Sheet: `lit11.md`, 197 documents, all LIT. Labels:
`lit11.tsv`.

**197 labels written**, one for each heading on the sheet (codes compared).
`short_labels.py check` reports 197 labels and 0 problems.

## Least sure

| Code | Label | Runner-up | Why |
|---|---|---|---|
| LIT-1635 | Observer-relative states | Relational QM (1996) | The runner-up is the field's name, but "QM" is not an allowed abbreviation and "Relational quantum mechanics" is 28. |
| LIT-541 | Barnes-Holmes on frames | RFT for psychopathology | "Frames" is vague alone. The title does not abbreviate RFT. |
| LIT-1978 | Need frustration doubted | Murphy on the BPNSFS | What is doubted is the scale's measure of need frustration, not the construct. |
| LIT-3519 | LMs know what they know | Kadavath on calibration | Drops the title's "(Mostly)" as a hedge, and reads as a flat claim. |
| LIT-3529 | ADHD attentional capture | Sali on ADHD attention | Does not say that the capture is reduced. |
| LIT-555 | Acceptance & commitment | Hayes on the ACT model | "Therapy" does not fit; LIT-1844 says ACT, as its title does. |
| LIT-579 | Schwartz on inner parts | Evolution of IFS | The runner-up is nearer the title, which spells IFS out. |
| LIT-1218 | Flexible organizations | Guida on flexibility | Loses "propagation, not aggregation". |
| LIT-2836 | Jacobs on neural waves | Waves integrate space | "Neural" stands for recurrent networks and could suggest brains. |
| LIT-3125 | Depression early warning | Smit on critical slowing | Could suggest that the warning works; it preceded about a third of recurrences. |
| LIT-062 | PBR theorem | Pusey on ψ's reality | An abbreviation the title lacks, but the theorem's name; the keywords of LIT-090 use it. |
| LIT-1547 | ACDC circuit discovery | Automated circuit search | ACDC is the method's name and is not in the title. |
| LIT-073 | Probabilistic theories | Plávala's introduction | "General" is dropped; "GPT" would mislead. |
| LIT-2811 | In-context estimators | Akyürek on in-context ML | Names the finding, not the question of the title. |
| LIT-276 | Sheafified measurement | Ghose on sheafification | Rejected, so a noun phrase that asserts nothing. |

Also from outside the title: PubMedBERT, H-Net and K-Tokeniser are the names
of the systems, taken from the sheet.

## Documents opened

None. All labels rest on the sheet. No title or summary seemed wrong there.

## For the lead

- Two series are numbered alike: "Topos foundation I" to "IV" (LIT-343, 335,
  299, 310) and "Kochen-Specker topos I" to "IV" (LIT-325, 381, 380, 382).
- No label matched one in the other shards' files when I finished, but those
  files were incomplete. Generic ones to compare at the merge: "Transformer
  circuits", "Intrinsic dimension", "Neural collapse review", "Experiential
  avoidance", "Quantum thermodynamics".

## For the retro

- **Right**: reading in six parts of under 25 KB, split at headings, and
  saving each part's labels before the next. Each part's codes were compared
  with its headings at once.
- **Wrong**: the first length check counted bytes, so an en dash read as three
  characters and flagged a good label. A count in Python fixed it.
- **For the brief**: a work known by an abbreviation its title lacks (PBR,
  ACDC, RFT, IFS, QM) is caught between "the name a reader would use" and the
  abbreviation rule. I kept system and theorem names and spelled out fields.
