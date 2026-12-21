# note-kinds-check, shard a: S001 to S077

Brief: note-kinds-check v1, for LEAD-502 plan step 1. Labels written
blind to the lead's classifier; sample_key.json not opened. The tree
(/home/user/nucleation) was only read. Labels file:
/tmp/claude-0/s/891547216263/scratchpad/upkeep/labels-a.txt (copied below).

## Counts

By kind (77 notes):

| kind | n | upkeep yes | upkeep no |
|---|---|---|---|
| exchange-relay | 16 | 6 | 10 |
| development | 15 | 0 | 15 |
| reading-bearing | 14 | 0 | 14 |
| reading-no-relation | 9 | 9 | 0 |
| lead-run | 9 | 4 | 5 |
| status-lifecycle | 9 | 8 | 1 |
| owner-ruling | 3 | 3 | 0 |
| pointer | 1 | 1 | 0 |
| access | 1 | 0 | 1 |

Upkeep: 31 yes, 46 no. Elsewhere: 17 yes, 27 no, 33 unsure.

Every `elsewhere: yes` was checked by opening the named entry: NOTE-2459,
NOTE-2573, NOTE-2571, THEORY-2277, THEORY-2563 (each states the same
relation to the host), QUESTION-297 (LEAD-156's run), ADR-053, CLAIM-1127,
CASE-336, ARG-051, CLAIM-906, CLAIM-907, CLAIM-975, CASE-320 and CLAIM-884,
THEORY-1038, CLAIM-646, THEORY-2549 and THEORY-2398 (the two owner-direction
notes, S012 and S073). Two candidates I checked came back no: NOTE-2250
says THEORY-078 is "background and parallel (notes there)", which hands the
detail back to the host (S001); and THEORY-1738 does not name CASE-108, so
S042's bearings exist only on the case. `unsure` means I did not open the
entry, or the entry holds part of the note and not the rest.

## Hardest to label, and why

- **S004, S048, S076: reading-bearing or reading-no-relation.** Each one
  says "no relation is written" or "no edge" and then argues how the work
  bears on the host: it fits one clause, it does not support another, it is
  consistent with a lower bound. I labelled S004 and S076 bearing because
  the note judges the host's content. I labelled S048 no-relation because
  its finding is "an analogy, no relation". The heading's "no edge" is a
  claim about the graph. The body's bearing is a claim about the evidence.
  These are two separate axes, and the kinds merge them.
- **S010, S014, S040, S061, S068: exchange-relay, development or
  owner-ruling.** In these the exchange turn or the owner's remark is the
  trigger, and most of the body is the assistant's own argument. "What it
  does for the host" points to development, and "where it came from" points
  to relay or owner-ruling. I chose by what most of the body does. That
  gives development for S061 and S068, and relay for S010, S014 and S040,
  where the turn's text carries the point.
- **S055, S069: pointer or development.** Both say another entry, filed
  elsewhere, stands in an unlinked relation to the host, which is the
  pointer case. Both also raise a possible circularity or conflict for the
  owner. I chose development with upkeep no, because a reader of the host
  would lose the open objection.
- **S057: status-lifecycle (split off) with upkeep no.** The split is a
  lifecycle event. The note also explains why what remains on the host is
  unchecked, which is about how the host stands with its evidence. It is
  the only lifecycle note with upkeep no.
- **S015, S024, S029, S049: lead-run notes with very different upkeep.**
  S024 and S049 are written on the lead itself and mostly report filings,
  access attempts and pointers (upkeep yes). S029 is written on a question
  and summarizes what a construction shows (upkeep no, elsewhere yes). The
  kind follows the source, and upkeep follows the host.
- **S050: reading-bearing on an attribution.** This is an abstract-only
  check of whether a work supports a tie that A asserted. It bears on the
  exchange's citation more than on the claim. There is no kind for "a
  check of a citation's support".

## Where the labels did not fit

1. **No kind for "a relation not written, argued".** The notes that say
   "parallel/no edge" (S001, S017, S018, S044, S047, S058, S059, S070) are
   uniformly upkeep yes, and five of the eight are held word for word in
   the reading's NOTE or THEORY (elsewhere yes). They are the most clearly
   duplicative group in the shard, which bears on the sweep's targeting.
   S004, S048 and S076 look like them in the heading and are not like them
   in the body.
2. **Reruns (S019, S034, S041, S062) are development by the list, but they
   share a boilerplate frame:** "Rerun on 2026-11-25 by the assistant ... in
   the recomputation pass of LEAD-252 ... No status change ... The note is
   the assistant's". The frame is upkeep and the result is not. A
   note-level label cannot split them. A sub-note label could, and so could
   a convention that moves the frame to the case's history.
3. **Lead closings (S026, S039, S051, S067) are formulaic status notes**
   whose evidence lists repeat the lead's links. They are clean upkeep. I
   marked elsewhere no or unsure because the closing is not held in any
   other entry. The status field holds the state but not the reasons.
4. **A note can do two things for its host.** S003 (promoted, plus content
   moved to THEORY-1197 and CLAIM-508), S012 (owner's ruling, plus "not
   filed: a counter" with reasons) and S066 (pointer, plus a confirmation
   that "nothing contradicts") each do two jobs. A single kind loses the
   second.
5. **Upkeep for notes on leads.** A lead's run report is the lead's content,
   yet by the definition it is upkeep, because it reports a process and
   pointers. Proposal: the owner may want lead hosts judged by a different
   upkeep test, or excluded from it.

## For the retro

- **Went right:** I labelled first and then opened entries only where an
  `elsewhere: yes` was on the table. That kept the checks to about twenty
  files and caught two yeses that would have been wrong (S001, S042). The
  brief's rule "open that entry before you say yes" earned its place.
- **Went wrong:** 33 of 77 `elsewhere` values are `unsure`, which the lead
  cannot score well. Most of them are cases where I did not open the entry,
  not cases where I opened it and could not tell. A future brief could ask
  for "unchecked" and "partial" as separate values.
- **Theory that turned out wrong:** I expected the "parallel, no relation"
  reading notes to be the hard boundary. They were the easiest. The hard
  boundary is between relay or owner and development (who triggered the
  note against what it adds). I found this while labelling S061 and S068,
  where the owner's words are one line and the argument is twenty.
- I read CLAIM-205's title as unrelated to S030's description (it is now
  about Nida, Nord and Gutt, at version 3), so I left S030 unsure. An entry
  revised since a note cited it can make a past `elsewhere` judgement
  unreliable.

## Labels (copy of labels-a.txt)

```
S001 | reading-no-relation | yes | no | Background parallel, no relation written; NOTE-2250 defers detail to "notes there", i.e. here.
S002 | development | no | unsure | Model run separating state and rate effects; adds results at matched states.
S003 | status-lifecycle | yes | unsure | Promotion recorded; points to THEORY-1197 and CLAIM-508 for moved content.
S004 | reading-bearing | no | no | Darwall via Stern: fits one clause, does not support plurality; bearing stated only here.
S005 | reading-bearing | no | unsure | Gonnet/Pellis bound sense 5 for conflicts; analysis of the term's senses.
S006 | development | no | unsure | Applies CLAIM-885 to the question on one reading, with two limits.
S007 | reading-bearing | no | unsure | Gould abstract bounds transfer of this reading to feud.
S008 | development | no | no | Full re-derivation of the renormalized dynamics from LIT-974 App. D.
S009 | exchange-relay | yes | unsure | A16 cites claim accurately; points to CLAIM-1553, CLAIM-1544; no status change.
S010 | exchange-relay | no | no | A30 adds a limit: cycling fast dynamics block the slow reduction.
S011 | lead-run | yes | yes | LEAD-156 found no bearing; results held in QUESTION-297's note.
S012 | owner-ruling | yes | unsure | Owner's words and rivals edges (also on THEORY-2398); counter reasoning only here.
S013 | reading-bearing | no | unsure | Tatel qualifies cost asymmetry: relearning savings make restoring cheaper.
S014 | exchange-relay | no | no | A9 cites accurately; assistant's check and reading on the inverse problem added.
S015 | lead-run | yes | unsure | Draft preregistration for LEAD-146 in scratch; design unchanged, nothing fixed.
S016 | lead-run | no | no | LEAD-032 search: neither accepted evidence found; narrows both, synthesized here.
S017 | reading-no-relation | yes | yes | Parallel, no relation; NOTE-2459 states the same parallel for CLAIM-296.
S018 | reading-no-relation | yes | unsure | Contrast, no edge; liquid types assignment has term's shape, filer's reading.
S019 | development | no | no | Re-derived by exhaustive finite model with negative control.
S020 | status-lifecycle | yes | yes | Amended by ADR-053; the amendment is held in ADR-053.
S021 | reading-bearing | no | no | Castano: perceivers move the term's line under threat; one small study.
S022 | reading-bearing | no | yes | Sani et al. weak evidence; THEORY-2563 states its bears_on and the conclusion.
S023 | reading-bearing | no | unsure | Cameron supports the question's second branch; mechanism is design of wins.
S024 | lead-run | yes | yes | Tension stated, CLAIM-1127 filed, resolutions on CLAIM-266/517 notes; owner's choice.
S025 | exchange-relay | yes | unsure | Owner's gut-brain question; A15 states status correctly; works registered unread.
S026 | status-lifecycle | yes | no | Marked Done at owner's word; evidence and remainder listed.
S027 | reading-bearing | no | unsure | Lewis-Martin supplies a ready instance of the lead's removal contrast.
S028 | owner-ruling | yes | unsure | Owner rules the WebFetch copy was not a refusal worked around.
S029 | lead-run | no | yes | LEAD-033 construction C4; held in CASE-336 and CLAIM-908/909/911/912.
S030 | exchange-relay | yes | unsure | Interlocutor's advice filed as CLAIM-205 (since revised) and QUESTION-074.
S031 | lead-run | no | no | LEAD-172 reduced run gives null; assessment against question's comparison here.
S032 | reading-bearing | no | yes | Metzinger does not yet support; filed as ARG-051, which holds add, gap, test.
S033 | status-lifecycle | yes | unsure | Narrowed and promoted; grounds for promotion listed.
S034 | development | no | no | Independent rerun reproduces every asserted number.
S035 | lead-run | no | yes | LEAD-077 run answers ARG-036 against claim; CLAIM-906 and CASE-338 hold it.
S036 | exchange-relay | yes | unsure | A39/A43 restate separation as amortization vs revisability; fit noted.
S037 | exchange-relay | no | unsure | A5 offers USIP as a second case of respects coming apart.
S038 | exchange-relay | no | no | A4 extends with a stronger prediction, recorded here, not filed apart.
S039 | status-lifecycle | yes | no | Marked Done at owner's word; extensions would be new leads.
S040 | exchange-relay | no | no | A20 review plus assistant's note that CLAIM-1088 must also be answered.
S041 | development | no | no | Independent rerun reproduces; adds that the gap is an L1 norm.
S042 | reading-bearing | no | no | Thaman, Huang supports/qualifies case; THEORY-1738 does not state the case bearing.
S043 | development | no | no | Synthetic lab construction separating denied uptake from nonregistration.
S044 | reading-no-relation | yes | unsure | Parallels, no edge; Gaussian spin-wave computation and its limit.
S045 | exchange-relay | yes | no | A37 re-derives term's senses without citing; no change.
S046 | reading-bearing | no | unsure | Brake's standard offered as one declared standard; bears_on.
S047 | reading-no-relation | yes | yes | Parallel, no relation; NOTE-2573 states it for CLAIM-1403.
S048 | reading-no-relation | yes | unsure | Originals unread; Applebaum's restatement gives analogy, no duty, no relation.
S049 | lead-run | yes | unsure | LEAD-196 run: access failures, substitute read, results on other entries.
S050 | reading-bearing | no | no | Abstract does not show the tie A asserted; tie stays unverified.
S051 | status-lifecycle | yes | no | Marked Done at owner's word; evidence and remainder pointers.
S052 | development | no | no | Rechecked paper's measurements; title narrowed to them.
S053 | exchange-relay | no | unsure | Exchange re-derives thesis four times; A41 variant puts claim under attack.
S054 | development | no | unsure | Argues closure testable by within-fibre interventions; CLAIM-526 uses it.
S055 | development | no | no | Flags CLAIM-217's standard as possibly the circular case; left to owner.
S056 | lead-run | no | yes | LEAD-067 construction; CLAIM-907 and CASE-339 hold the result.
S057 | status-lifecycle | no | unsure | Derivation split to THEORY-778; explains why remaining evidence is unchecked.
S058 | reading-no-relation | yes | yes | Parallel, no edge; CLAIM-975 holds the widening.
S059 | reading-no-relation | yes | yes | Parallel, no relation; NOTE-2571 states it for CLAIM-1427.
S060 | development | no | yes | CASE-320 computes Bourrat's two measures; CASE-320, CLAIM-884 hold details.
S061 | development | no | no | Owner's U31 prompts test of term's senses; two resolutions set out.
S062 | development | no | no | Rebuilt and reran forced Stuart-Landau checks; all reproduce.
S063 | exchange-relay | no | unsure | A22 cites accurately and supplies the test this claim lacked.
S064 | status-lifecycle | yes | unsure | Answered once CLAIM-485 went Active.
S065 | exchange-relay | no | no | A14 sorts reasons entries stay Proposed; mapped onto the worklist.
S066 | pointer | yes | yes | Later article now held; content in THEORY-1038 and THEORY-1042.
S067 | status-lifecycle | yes | unsure | Closed Done in LEAD-252 pass; open choices named.
S068 | development | no | unsure | Owner's distinction developed; CLAIM-765 states it, version 3 awaits ruling.
S069 | development | no | no | Identifies conditional conflict with CLAIM-204, no relation joins them; owner's.
S070 | reading-no-relation | yes | yes | Background, not evidence; THEORY-2277 states the same for QUESTION-045.
S071 | exchange-relay | no | no | A13 qualification: record's own paperclip list, mapped to claims here only.
S072 | exchange-relay | yes | unsure | A5 cites accurately and applies without testing; no change.
S073 | owner-ruling | yes | yes | Rivals edge set at owner's direction; THEORY-2549 note holds the ruling.
S074 | exchange-relay | no | yes | A's construction illustrates the step; filed as CASE-236 and CLAIM-646.
S075 | access | no | unsure | Wilson papers not reached; abstracts check the case's sourcing.
S076 | reading-bearing | no | unsure | Consistent, no edge: authors state the claim's lower bound informally.
S077 | reading-bearing | no | unsure | LEAD-395 readings qualify the bearing; routes filed as CLAIM-1963.
```
