# note-kinds-check, shard b: S078–S154

Brief: note-kinds-check v1, for LEAD-502 plan step 1. 77 notes labelled,
blind to the classifier (sample_key.json not opened). Labels are below and
in the lead's output file labels-b.txt.

## Counts

By kind: exchange-relay 18, reading-bearing 12, lead-run 12, development 9,
pointer 7, owner-ruling 6, reading-no-relation 5, status-lifecycle 5,
access 3.

By upkeep: yes 43, no 34.

By elsewhere: yes 12, no 27, unsure 38. Entries opened for an `elsewhere`
verdict: THEORY-213, LIT-1830, THEORY-815, CLAIM-927, CLAIM-906, CLAIM-888,
CLAIM-931, CLAIM-453, TERM-197, THEORY-1907, CLAIM-1611, CLAIM-1465,
CASE-411, SYNTHESIS-094, NOTE-1765. Every other `yes` rests on text inside
the sample (S112, whose outcome is S122). Most `unsure` are notes whose
named entry was not opened, so they are unverified, not judged doubtful.

Kind by upkeep:

- upkeep in every case: pointer 7/7, access 3/3, reading-no-relation 5/5.
- mostly upkeep: exchange-relay 13/18, status-lifecycle 4/5,
  owner-ruling 4/6.
- split: lead-run 6/12.
- almost never upkeep: reading-bearing 1/12, development 0/9.

So for the sweeps, the kind alone settles upkeep for pointer, access and
reading-no-relation. It mostly settles it for exchange-relay and
status-lifecycle, and it mostly rules it out for reading-bearing and
development. lead-run does not settle it: whether the run's findings are
also held in the CASE/CLAIM it filed matters more than the kind.

## Hardest to label, and why

- **S085** (CASE-162, a rerun not possible): I labelled it `access`, but
  what was sought was code to rerun, not a work. No label covers a re-run
  attempted and blocked.
- **S111, S127** (LEAD-448 Rust; CLAIM-709 Nagel): the notes say "no
  relation" / "Relation: none" but then argue how the reading bears on
  the host (where a design would bite; outcome-weighting against a count
  of acts). I labelled them `reading-bearing`. The "no relation" phrase
  means no edge was written, not that the reading is unrelated. A
  classifier that keys on "no relation" would put these in
  reading-no-relation.
- **S124** (CLAIM-331, promoted): clearly `status-lifecycle`, but its
  reasons assess the evidence against defeated_if, and that assessment is
  not held anywhere else. I marked upkeep no. The brief's "with or
  without reasons" folds this note together with bare status notes like
  S099 and S144.
- **S089, S113, S148** (owner's words followed by development): the
  owner's turn starts the note, but most of it is the assistant's
  argument. I used `development` for S089, where the owner's words are a
  suggestion, and `owner-ruling` for S113 and S148, where the owner's
  words are the substance.
- **S108, S128** (lead-run vs development): both report work a lead did
  and correct the host's figures or condition. I labelled S108 lead-run
  and S128 development, which is not consistent. When a lead run corrects
  the host, the labels pull two ways.
- **S152** (CLAIM-328, CASE-411 documents successions): I labelled it
  `pointer`, but it also turns an unverified A36 report into documented
  evidence for the host, which is evidential work.
- **S118** (owner's restatement, version 4): the content now lives in the
  host's own statement, not in another entry, so `elsewhere` as defined
  (another entry) doesn't fit. I marked it unsure.

## Where the labels did not fit

- No label covers **a proposed change awaiting the owner** (S098, S135,
  S136): a narrowing, a rests_on edge or a synthesis revision is
  identified but not applied. They read as development whose effect is
  deferred.
- The **exchange-relay** notes vary widely in weight. An accuracy check
  ("cites correctly; no change", S092, S133, S139) is pure upkeep, while
  an extension held only in the note (S106, "Held here, not filed
  separately"; S080) carries argument. The kind would need a sub-split:
  relay-check vs relay-extension.
- **lead-run on a LEAD host vs on a claim host.** On a lead (S094, S115,
  S129, S141, S149, S153) the run note is process and its findings are
  filed elsewhere. On a claim or question host (S081, S095, S100, S140,
  S151) the same kind of note carries evidence. Host type predicts
  upkeep better than the kind does.
- **Malformed or truncated notes**: S082 begins mid-sentence ("the
  reader's assessment as checked by the filer: and **THEORY-045**"); it
  looks like a list was cut when it was copied from NOTE-1765, whose line
  134 it repeats. S122 ends with an empty "**Status.**" bullet. S131 and
  S153 are cut by the sample's 2,500-character limit, so they are not
  truncated in the record.
- **A stale note, found incidentally:** S145 (TERM-177) says "This term's
  status is unchanged; which wins is the owner's call". But TERM-197's
  version 2 (2026-11-28) records that it was adopted, superseding
  TERM-177. The note now states something that is no longer true (DP-017).
  I'm proposing it for the lead to check, not deciding it.

## Labels

```
S078 | reading-bearing | no | no | Ziyin's mirror-symmetry result read as consistent with host's bound; THEORY-213 dropped the SGD half and holds no bearing
S079 | exchange-relay | yes | unsure | Shows the objection was already stated in A30; attribution of the objection, host argument unchanged
S080 | exchange-relay | no | no | A69 extends the design; note says which conditions the case tests and what extra arms would separate
S081 | lead-run | no | unsure | LEAD-073's measurement bearing on the in-probe form; results in CASE-398 and CLAIM-1027, not opened
S082 | reading-bearing | yes | yes | Reader's relation of the paper to host and THEORY-045; NOTE-1765 holds it verbatim; note text is truncated
S083 | reading-bearing | no | no | Two readings pressing and confirming against defeater (b) and non-eliminativism; bearing held only here
S084 | exchange-relay | no | no | Owner's niche idea returns; A46 sharpens the question's experiment with criteria and baselines
S085 | access | yes | no | Rerun attempted, scripts not in this repository; nothing rerun, figures stand; no status change
S086 | development | no | unsure | Derivation that slow modes make change last and cheap, not fast; owner's thesis is CLAIM-533
S087 | pointer | yes | yes | Bond registered as LIT-1830; corrected citation is in LIT-1830's history, opened
S088 | exchange-relay | yes | unsure | A9 cites host correctly twice; mechanism said held in CLAIM-361's note; no change
S089 | development | no | unsure | Owner's tolerance-bounds step gives the clause a formal object; three moves distinguished; CLAIM-534 not opened
S090 | access | yes | no | Crawford's book not reached, op-ed read to paywall; nothing registered, no relation
S091 | owner-ruling | yes | unsure | Owner's "yeah, exactly" recorded for a later status decision; CLAIM-1580 builds on it
S092 | exchange-relay | yes | yes | A5 cites host as analogy; the question it raises is CLAIM-1465, opened; no change
S093 | owner-ruling | yes | unsure | Owner's ruling keeps the term and adds TERM-160 beside it; TERM-159 Deferred
S094 | lead-run | yes | unsure | Lead run's predictor results filed as CASE-389 and claims; origami-search shortfall may be only here
S095 | lead-run | no | unsure | LEAD-077 run results for host's test; CLAIM-906 holds the router finding, not the seed counts
S096 | reading-bearing | no | no | Craver and Bechtel's discriminator is a coupling notion, so inherits host's point; argued here only
S097 | pointer | yes | yes | Wider claim filed as THEORY-815, opened; host unchanged
S098 | exchange-relay | no | no | A18 shows the statement's first clause reads general; proposed narrowing waits on owner
S099 | status-lifecycle | yes | no | Marked Done at owner's word in the triage closing
S100 | lead-run | no | yes | LEAD-063 result for one measure; CLAIM-927's statement holds it, opened; question stays Open
S101 | access | yes | no | Second search for a copy, PhilArchive 403; stays Unfetched, needs owner
S102 | exchange-relay | yes | no | A41 applies host beyond its stated scope; nothing changes the host; scope check only
S103 | exchange-relay | yes | unsure | A27/A29 cite and generalize host to use-relative fidelity; application, no edge
S104 | exchange-relay | yes | unsure | A3 relays host's natural/intended split accurately; owner's usage analysed against it; no status change
S105 | reading-bearing | no | unsure | Kane first-hand states the historical condition host's disclaimer leaves open
S106 | exchange-relay | no | no | A9 extends host across levels as affective invisibility; explicitly held here, not filed separately
S107 | reading-bearing | no | no | Gould objects to first path, bounds second; Palio parallel; defeat condition pressed, not met
S108 | lead-run | no | unsure | LEAD-182 search update plus correction of the 650 figure via CLAIM-896 and CASE-328
S109 | development | no | no | Deferred proofs read; two corrections to the body's bound and its conditions
S110 | reading-bearing | no | no | Two readings bear on the question, neither answers; evidence partial and a candidate architecture
S111 | reading-bearing | no | no | Rust runs the lead's contrast in one case; says where a matched design would bite; "no relation"
S112 | pointer | yes | yes | Works registered and sought; outcome said to be in CLAIM-1992's note (S122 holds it)
S113 | owner-ruling | no | unsure | Owner's motivation statement and how it bears on the question's halves; CLAIM-1611 holds the thesis only
S114 | reading-bearing | no | unsure | Baumgartner and Wilutzky support and check second-hand the parthood reading; THEORY-2566 not opened
S115 | lead-run | yes | unsure | Lead carried out; derivation in CLAIM-964/CASE-370; what remains listed here
S116 | development | no | unsure | Cases answer "by what intervention" within an assigned catalog; narrowed by v2.5 result
S117 | exchange-relay | yes | unsure | A6 gives host's form in the attention economy; parallel, claim unchanged
S118 | owner-ruling | yes | unsure | Owner declines restatement: journal is a feed; statement restated as version 4
S119 | status-lifecycle | yes | no | Lead reopened at owner's word; waits on ruling between CLAIM-1058 and CLAIM-1088
S120 | exchange-relay | yes | unsure | A6 cites host accurately as agnotological selection; application and contrast, no edge
S121 | development | no | no | States the warrant is interpretive and proves the one mechanical step
S122 | reading-bearing | no | no | Smith and Sandler bear on the unargued step and defeasibility; "Status." bullet left empty
S123 | pointer | yes | unsure | Nothing cites this reading; ties via CLAIM-1736 and CLAIM-1711; companions registered
S124 | status-lifecycle | no | no | Promoted, with an assessment of the readings and defeated_if held only here
S125 | exchange-relay | yes | unsure | Owner's U4 filed in two readings; A5 cites host accurately and builds on it; no change
S126 | exchange-relay | yes | unsure | A4 cites the question accurately for memetic nucleation; application, no change
S127 | reading-bearing | no | no | Nagel's resultant luck qualifies host's tally; note says "Relation: none" yet bears
S128 | development | no | unsure | Recursion over several periods corrects the one-period condition; checked in LEAD-080's CASE-315
S129 | lead-run | yes | unsure | Kleene item done through van Oosten; finding in CLAIM-949 and ARG-244; status the owner's
S130 | status-lifecycle | yes | unsure | Promoted under ADR-065; wider thesis and critique moved to THEORY-1201 and CLAIM-509
S131 | reading-bearing | no | no | Nine readings on merge loss, evidence on magnitude side, none settles promote_when; truncated
S132 | reading-no-relation | yes | unsure | Background citations now read or registered; rival framing recorded on THEORY-188; no edge
S133 | exchange-relay | yes | no | A45 cites host less than precisely; CLAIM-1400 the nearer support; no change
S134 | reading-no-relation | yes | unsure | Later liquid-types account compared; not rival, not correction; no edge
S135 | exchange-relay | no | unsure | A67's proposition gives host's first link a formal floor; proposed rests_on CLAIM-1661
S136 | development | no | yes | Audit finds CLAIM-1064 left out; SYNTHESIS-094's note of same date holds it, opened
S137 | development | no | no | Proposes the cheapest organizational test of CLAIM-577 with A's simulator
S138 | reading-no-relation | yes | unsure | Carnap's comparative confirmation a structural parallel, not evidence; claim unchanged
S139 | exchange-relay | yes | unsure | A41 cites host twice, once for a case not its thesis; no change
S140 | lead-run | no | unsure | LEAD-029 derived joint prediction and ran defeater's comparison; CLAIM-888 holds prediction, not the clause verdict
S141 | lead-run | yes | unsure | Lead found its corollary already held as CLAIM-629; checks re-run; done is owner's call
S142 | development | no | no | Corrects the history's reason for the meta-analysis result from the paper's text
S143 | pointer | yes | yes | Neighbour paper stands in for one claim of the review; THEORY-1907 holds it, opened
S144 | status-lifecycle | yes | no | Re-ranked urgency and priority after CLAIM-2031 reframed CLAIM-2017
S145 | owner-ruling | yes | yes | Owner's cache gloss filed as TERM-197; TERM-197 now supersedes this term, so note's "unchanged" is stale
S146 | exchange-relay | yes | no | A12/A13 offer affect as candidate mechanism, no evidence; claim unchanged
S147 | reading-no-relation | yes | unsure | Moles a contrast, not evidence, no relation; cost point relates to host's last clause
S148 | owner-ruling | no | unsure | Owner's objection (CLAIM-1320) narrows host to the effective-weight reading
S149 | lead-run | yes | unsure | Lead carried out on one model; CASE-321 and CLAIM-887 hold it; what remains listed
S150 | pointer | yes | yes | Owner's restated hypothesis filed as CLAIM-453, which corroborates host; opened
S151 | lead-run | no | yes | LEAD-020 simulation of host's thesis; CLAIM-931 states the finding, opened
S152 | pointer | yes | yes | CASE-411 now documents the successions earlier taken unverified from A36; opened
S153 | lead-run | yes | unsure | Lead carried out: readings, prosecution finding, blameless practice; claims filed; truncated
S154 | reading-no-relation | yes | unsure | Kildall a parallel, no relation; one-line gloss
```

## For the retro

- **Went right:** reading the shard whole before labelling made the
  pattern by host type visible (lead-run on a LEAD vs on a CLAIM), which
  labelling note by note would have missed. Opening a dozen named entries
  in one batch kept the `elsewhere` checks cheap, and it found one
  concrete stale note (S145 against TERM-197).
- **Went wrong:** `elsewhere` costs one open per note, and I opened only
  15. So 38 of 77 are `unsure`, which means unverified, not doubtful.
  The brief's "open that entry before you say yes" is right, but it
  makes `elsewhere` the expensive column. A shard of 77 is too large to
  verify it fully within one pass.
- **I was not consistent** on lead-run vs development when a lead's run
  corrects the host (S108 vs S128). Without a tie-break rule in the
  brief, both labels look defensible.
- **A theory that turned out wrong:** I expected the "no relation" notes
  to be the cleanest upkeep. Reading S111 and S127 showed that "no
  relation" in this record means "no edge written", and some of those
  notes carry the reading's whole bearing. I found out by reading the
  bodies rather than the opening phrase.
