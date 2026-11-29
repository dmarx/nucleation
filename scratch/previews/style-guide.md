<!-- PREVIEW of docs/style-guide.md as rendered on this branch, 2026-11-29; delete before merge -->

# Style guide

*How the record's entries are written: every standing rule in one place.
Generated from the decisions tagged `style` in `record/decisions.d/`. To
change a rule, change or supersede its decision; to add one, tag it.*

Each rule is the decision's own summary, followed by its Decision section,
the rule as it was decided. A rule still proposed is listed after the
rules in force and marked so.

## published: is the exact date of first appearance where a source gives one ([ADR-002](../../record/decisions.d/ADR-002.md))

A LIT's `published:` records the day the work first appeared — an arXiv v1 submission date, a court filing date, a post's date — and falls back to the first of the month only when no source gives a day. The month-only convention inherited from the anthology threw away a fact every source already states.

`published:` is the exact date of first appearance:

- **arXiv:** the v1 "Submitted on" date from the abstract page.
- **DOI without arXiv:** the earliest full (year-month-day) date Crossref reports
  among posted, published-online, published-print and issued.
- **URL-only documents:** the date the document itself carries (a filing date,
  a hearing date, a post date).
- **No day available:** the first of the month, as before. This is the only
  case where `-01` means "month precision", and it should be rare.

Deposit or indexing dates (Crossref `created`) are not publication dates and
are not used.

**When unsure, the earlier date.** Where sources disagree, or the rules above
leave open which appearance came first, `published:` takes the earliest date
any of them gives, and the history note names the alternatives. That covers
a preprint posted before the journal version under its own DOI or title,
a publisher's online date earlier than every Crossref field, and an arXiv
copy posted after the journal version. (Owner's ruling, 2026-10-09.)

## A concept invoked as the record defines it is cited by its TERM code where it is used; a word used in another's sense is left unlinked ([ADR-038](../../record/decisions.d/ADR-038.md))

The owner's rule of 2026-10-11: "where we are invoking a concept specifically as its defined on the record, we can make that explicit by linking to the TERM". The code goes inline at the first use in an entry's body, and `uses:` lists the TERMs a claim is stated in. A word used in someone else's sense, such as the will paper's supposed "agent", is not linked, and the absence says so. Quotations are never altered. Applied the same day across the record's argument schemes: 25 inline citations and 13 `uses:` entries. Version 2 makes the `uses:` half a mechanism the record already had: `explain: cited` on CLAIM `uses`, so a listed TERM must be cited in the body, written at the point of use as `[[uses::TERM-…]]`. Phrase detection, the half no field can carry, is filed upstream as dmarx/luria#370.

- **Cite at the point of use.** When an entry's body invokes a concept as a
  TERM defines it, the bare TERM code follows its first use in that body.
  `luria link --fix` spells the target.
- **Leave other senses unlinked.** A word used in another sense stays bare:
  a reading's term, the will paper's supposed "agent" ([CLAIM-080](../../record/claims.d/CLAIM-080.md)), or an
  ordinary-language use. The absence of a code is then information, not an
  omission. Where the difference matters, the TERM's "what it is not"
  section says how the other sense relates. [TERM-044](../../record/terms.d/TERM-044.md) does this for
  "agent".
- **`uses:` is narrower than citation.** A claim lists in `uses:` only the
  TERMs it is *stated in*. An inline citation that discusses a term, as its
  history or as a contrast, is a citation and not a use. The sweep's check
  found four such cases and kept them out of `uses:` ([CLAIM-004](../../record/claims.d/CLAIM-004.md),
  [CLAIM-055](../../record/claims.d/CLAIM-055.md), [CLAIM-139](../../record/claims.d/CLAIM-139.md), [CLAIM-142](../../record/claims.d/CLAIM-142.md)).
- **Quotations are never altered.** A code for a term that occurs inside a
  quotation goes outside it, or not at all.
- **Terms with several versions are linked by hand.** "Fidelity" (eight
  Active versions), "frame" (five) and "communicative object" (two) need a
  judgement about which version a passage means. They are linked when an
  entry is written or revised, not by sweep.
- **Adding a citation is not a revision.** An inline TERM code changes no
  wording, like the targets `luria link --fix` writes, so it takes no
  version bump. Changing the wording to state a sense does take one, as in
  [CLAIM-169](../../record/claims.d/CLAIM-169.md) and [CLAIM-172](../../record/claims.d/CLAIM-172.md).
- **The field and the prose are held together by luria, not by sweep.**
  CLAIM `uses` declares `explain: cited` in `luria.yaml`: every TERM in a
  claim's `uses:` must be cited in its body, or the lint reports the row
  as `unexplained-relations`. A use is written where the claim is stated
  in the term, as `[[uses::TERM-…]]`; `luria link --fix` expands it to a
  citation and pushes the code up into `uses:`. Where no point of use can
  carry the code, the body states why in a `ref::uses-file:` line: the
  term is named only inside a quotation, the claim applies it without
  naming it, or the TERM has since been superseded and the claim was
  stated in the definition current when it was written.

## The record's own argument is stated ordinally first: orderings, partial orders and classes before scales, a numerical measure only with what it is cardinal in stated, and incomparability or partial identification reported as a result, not a gap ([ADR-052](../../record/decisions.d/ADR-052.md))

Three lines reached the same method separately: freedom of will as a partial order ([CLAIM-354](../../record/claims.d/CLAIM-354.md)), frustration as an ordinal complex ([CLAIM-347](../../record/claims.d/CLAIM-347.md)), and valence as an ordinal potential fixed up to a class ([TERM-077](../../record/terms.d/TERM-077.md)). Each came from the owner's correction of 2026-10-17, "We can do quite a lot with access to an ordering, even if it doesn't give us a true measure", and each was paid for when a measure was used before its cardinality was stated: two reviews of the valence line found Hodge measures reversing ordinal facts. At the owner's direction (2026-10-23) the method is recorded as a rule for the record's own argument. Rejected: leaving it to each claim, and a scale-first default with ordinal statements as a fallback.

For entries of the record's own argument (CLAIM, TERM, QUESTION, CASE,
ARG):

1. **Ordinal first.** A comparison is stated as an ordering, a preorder
   or a partial order when that suffices for what the entry claims. A
   scalar is introduced only when the claim needs one.
2. **State what a measure is cardinal in.** A numerical measure names what
   its differences mean (margins as intensities, costs, rates) and is
   checked against the ordinal facts it should respect. Where it can
   reverse one, as a least-squares fit can, the entry says so.
3. **Incomparability is a result.** Where two things are incomparable
   under the declared order, the entry says they are, and does not force
   a ranking.
4. **Report the class.** Where a record fixes only a class of orderings,
   potentials or representations, conclusions drawn from it are stated
   for the class, set-valued where its members disagree, and narrowed
   only by an intervention or further observation named in the entry.
5. **Scope.** The rule binds the record's own argument. Readings (LIT,
   NOTE, THEORY) report what their sources say, cardinal or not.

## A claim or account that bears on a question without answering it says bears_on, and answers is for an answer, held or offered ([ADR-060](../../record/decisions.d/ADR-060.md))

The third status review ([ADR-057](../../record/decisions.d/ADR-057.md)) found 34 Open questions with Active answerers, and under [ADR-049](../../record/decisions.d/ADR-049.md) none of the 102 edges settled a part of its question exactly. They were evidence, premises, sufficient cases for which-questions, or results for one model class. `answers` was the only relation from a claim or account to a question, so filing used it for "bears on" too. The owner: "split the relation ... the jobs filing onto the record clearly want one, and `answers` is not it." A CLAIM or THEORY now has `bears_on` (QUESTION), with the converse `bearing`. `answers` means an answer to the question as posed: held if Active, offered if Proposed. A part that is settled exactly is split off under [ADR-049](../../record/decisions.d/ADR-049.md). The 102 Active edges are moved. The 240 edges from Proposed entries on Open questions are left for review, because whether an offered entry would answer if held needs reading. Rejected: a qualifier on `answers`, which would make every consumer read two cases out of one relation.

- **`bears_on` (CLAIM or THEORY to QUESTION), with the converse
  `bearing`:** evidence for or against a question, or a premise of it,
  that neither answers it nor settles a part of it exactly.
- **`answers`:** an answer to the question as posed, alone or with others.
  An Active entry holds the answer, and a Proposed one offers it. A part
  that is settled exactly is split off under [ADR-049](../../record/decisions.d/ADR-049.md), and the answer links
  to the child.
- **The 102 Active edges on Open questions are moved** from `answers` to
  `bears_on`, each on both sides. The review that read them is the third
  status review's workbench entry.

**An offered part-answer.** A Proposed entry that would, if held, settle a
delimited part of a question keeps `answers`. It goes Active and is split
off under [ADR-049](../../record/decisions.d/ADR-049.md) then, and not before, because [ADR-049](../../record/decisions.d/ADR-049.md) splits only what is
settled. The fourth status review found 15 such edges among the 240 it read.

## A reading's promote_when asks only for what its title asserts ([ADR-065](../../record/decisions.d/ADR-065.md))

A THEORY's promote_when asks for exactly what its title asserts, at filing and at review. A title that reports what a source proposes, argues or finds, or what one study measured with the study's own hedges kept, goes Active once its source is read in full and nothing in the record contradicts the report. A demand for replication, an independent test or the version of record of a copy already read moves to a QUESTION, or, where the source asserts the wider thesis, to a Proposed THEORY that extends the entry and keeps the old condition. A proof a reading re-derived counts once a second checker has gone through it. The survey of 2026-10-30 found about 58 of 597 Proposed readings whose conditions exceed their titles; general titles keep their strict conditions. Rejected: loosening conditions across the board, which would collapse the difference between reading a source and believing it; and leaving the rule where it was, in superseded [ADR-047](../../record/decisions.d/ADR-047.md)'s text, which intake did not apply.

1. **A promote_when asks for exactly what the title asserts.** This holds
   at filing and at every review.
2. **A reported title goes Active on its reading.** That is a title that
   says what a source proposes, argues or finds, or what one study
   measured with the study's own hedges kept. It goes Active once a NOTE
   reads the source in full and nothing in the record contradicts the
   report. Its promote_when says so.
3. **What a condition asked beyond the title is kept, not deleted.** It
   moves by [ADR-047](../../record/decisions.d/ADR-047.md)'s routing:
   - A request to replicate or test the same claim independently moves to
     a QUESTION.
   - A wider thesis the source asserts moves to a Proposed THEORY that
     `extends` the reported entry. That THEORY keeps the old condition word
     for word ([ADR-047](../../record/decisions.d/ADR-047.md) kind 1).
   - The record's own extrapolation moves to an interpretive CLAIM (kind 2).
4. **The version of record is asked for only where a discrepancy is
   named.** That means a table, a sign or an omitted proof that the copy
   read may get wrong. Otherwise the NOTE records which copy was read, and
   that is enough.
5. **A proof condition is met by a re-derivation recorded in the file, once
   a second checker has gone through it.** The second checker follows each
   step and re-runs any script. A summary saying it was checked is not
   enough ([ADR-047](../../record/decisions.d/ADR-047.md), "A summary that says it was checked is not enough").
6. **A general title keeps its strict condition.** A title that asserts an
   empirical generalization, a causal claim or a theory's truth keeps its
   demand for evidence beyond the source. Nothing here lets one
   unreplicated study promote a general claim.
7. **A condition that disputes a study's internal validity stays.** It is
   not a demand for generality. Such an entry is narrowed to "X report…"
   only when that frees something (the status-review README, §2).

The status review applies this to the entries the survey found, in the
same pull request that files this decision. Intake applies it from now on.

## An argument's title names its route, its grounds and the step, before its conclusion, and a Rejected argument says where its conclusion's own standing lives, so that rejecting a route is not read as rejecting what it concludes ([ADR-136](../../record/decisions.d/ADR-136.md))

At the owner's objection of 2026-11-21 to [ARG-142](../../record/arguments.d/ARG-142.md), whose title stated a conclusion ("the behaviour of sloppy models carries over to overparameterized neural networks") and whose status, Rejected, judged only one route to it: "marking it rejected predisposes future inquiry to treat that conclusion (which I think is actually probably correct) as rejected, rather than this particular path to that conclusion as rejected." Under [ADR-061](../../record/decisions.d/ADR-061.md) an argument's status is a verdict on the inference, not the conclusion, but its title, which the index shows, did not say so. Decided: a title leads with the grounds and the step ("X, by analogy, shows that Y"), never the bare conclusion; a Rejected argument's summary says where the conclusion's own standing lives, in the claim or question that holds it, or that no entry holds it; and an untouched conclusion with content of its own is held in an entry of its own. One of two alternatives filed together; the other, [ADR-138](../../record/decisions.d/ADR-138.md), makes the title state the verdict instead. The assistant leans to this one. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.

- **A title names the route first.** An ARG's title leads with its grounds and the step it takes: "X, by <form>, shows that Y", or "X supports Y". It never states the bare conclusion. A reader of the title alone must be able to tell what was inferred from what.
- **A Rejected ARG says where its conclusion stands.** Its summary has one sentence giving the conclusion's own standing, apart from this route. That sentence names the claim or question that holds the conclusion, with its status, or says that no entry holds it, or says that the record holds evidence against it, naming the entry.
- **An untouched conclusion is held on its own.** Where a route fails but its conclusion is not shown false and has content of its own ([ADR-072](../../record/decisions.d/ADR-072.md)), the conclusion is held in a claim or question of its own, in the voice of whoever put it forward. The ARG's `concludes` points there. Rejecting the route then leaves that entry's standing unchanged, as [ADR-061](../../record/decisions.d/ADR-061.md) intends.
- **The rule is about construction, not status.** [ADR-061](../../record/decisions.d/ADR-061.md)'s convention stands: a route that fails is Rejected.

## Titles are addresses; statements hold the assertion ([ADR-148](../../record/decisions.d/ADR-148.md))

An entry's title is a short label that addresses it, 30 to 50 characters as a target, with no code in it. It is an address first and a distillation second. The full assertion the title used to carry moves, verbatim, to a new `statement:` field on CLAIM, THEORY, ARG, SYNTHESIS, CASE and TERM. The rules that said a title must assert something ([ADR-065](../../record/decisions.d/ADR-065.md), [ADR-075](../../record/decisions.d/ADR-075.md), [ADR-136](../../record/decisions.d/ADR-136.md), [ADR-138](../../record/decisions.d/ADR-138.md)) now apply to the statement. Moving a title into `statement:` changes no claim, so it takes no version bump under [ADR-120](../../record/decisions.d/ADR-120.md). TERMs are retitled first. Rejected: keeping sentence titles and deriving labels for graphs, and shortening titles without keeping the assertion.

- **A title is an address.** It names the entry so that a reader, a graph or
  an index can point at it. Target 30 to 50 characters, and as short as
  identifies the entry. It contains no code. It may distil the entry, but
  only as far as the length allows.
- **The assertion moves to `statement:`.** CLAIM, THEORY, ARG, SYNTHESIS,
  CASE and TERM may carry a `statement:` field. When an entry is
  retitled under this decision, its old title is moved to `statement:`
  verbatim. A new entry states its assertion there and gives a short title.
- **Rules about what a title asserts now apply to the statement.** Where
  [ADR-065](../../record/decisions.d/ADR-065.md), [ADR-075](../../record/decisions.d/ADR-075.md), [ADR-136](../../record/decisions.d/ADR-136.md) and [ADR-138](../../record/decisions.d/ADR-138.md) speak of a title stating
  or asserting something, read "statement". An entry with no statement yet is
  read as before, from its title.
- **Moving a title to `statement:` is not a change of claim.** The assertion
  is kept word for word, so the move takes no version bump and no history
  note under [ADR-120](../../record/decisions.d/ADR-120.md). Changing a statement's wording is a change of claim,
  and does.
- **Titles stay distinct.** Where several entries share a name, a short
  parenthetical says which: `fidelity (inferential sufficiency)`.
- **First application: TERMs.** Each TERM is retitled with the term itself, and a sense in
  parentheses where several TERMs share the term. The schemes then follow
  one at a time, each in its own pull request, with a sample reviewed before
  the bulk.

---

# Proposed rules

*Not yet in force: offered, awaiting the owner.*

## A synthesis states its scope's argument as one argument, not an inventory of its components; an exchange is taken into account by revising the syntheses of the lines it advanced; and a manuscript argues for its reader, with the record's apparatus in its README ([ADR-151](../../record/decisions.d/ADR-151.md))

At the owner's word of 2026-11-25: "an 'account' of a discussion should not be a play-by play. it should be updating the nucleation record to *take into account* the progress that was made in the conversation. synthesis 'accounts' suffer a same issue. listing items is not a synthesis of them", and "maybe the word choice of 'synthesis' or 'account' is a source of confusion". The scheme had taken "account" in its bookkeeping sense, an itemized statement, and its syntheses had become inventories: each component with its status, voice and a quotation. Now a SYNTHESIS states its scope's argument as one argument, in prose, in the order its steps depend on each other, citing its components where it uses them; the inventory is the data the entries carry and the generated views render, and is not restated. "Account" is kept only in the sense of an explanation. An exchange gets no synthesis of its own: its filing ends by revising the syntheses of the lines it advanced, so that they take its progress into account, and the curation entry keeps the map of turns. A manuscript argues for a reader outside the record, citing codes in parentheses, with standings, voices and provenance in its README. Rejected: renaming the scheme, since its code and entries stay; and keeping the inventory beside the prose, which is a hand-kept projection of what the entries already say ([DP-003](../../docs/design-principles.md#dp-3)).

- **Words.** A synthesis is the integration of parts into one argument.
  "Account" is used only in the sense of an explanation, an account of
  something; never a ledger. The SYNTHESIS scheme's description and the
  skills are reworded to match. The scheme's code and entries stay.
- **What a synthesis says.** Its body states, in prose:
  - the scope's question;
  - the argument that answers it, in the order its steps depend on each
    other, each step citing in parentheses the entry that holds it;
  - where the argument is firm and where it is open, said where it
    matters, not item by item;
  - what the components do not establish: a link no entry states is filed
    as a claim when it passes [ADR-075](../../record/decisions.d/ADR-075.md)'s test, or named as open.

  It still adds nothing ([ADR-084](../../record/decisions.d/ADR-084.md)): a step no component holds is not
  asserted by the synthesis. Its `integrates` field is the list of
  components. Their statuses and voices are in their own entries and the
  generated views; the body does not restate them, and names a voice only
  where the argument turns on whose a step is.
- **Exchanges.** An exchange gets no synthesis of its own. Its filing ends
  by revising the syntheses of the lines it advanced, as new versions, so
  that they take its progress into account. The map of turns to codes
  stays in the curation entry. The exchange syntheses held ([SYNTHESIS-100](../../record/syntheses.d/SYNTHESIS-100.md),
  [SYNTHESIS-122](../../record/syntheses.d/SYNTHESIS-122.md), [SYNTHESIS-125](../../record/syntheses.d/SYNTHESIS-125.md)) are Superseded as their lines'
  syntheses are revised.
- **Manuscripts.** A draft argues for its thesis to a reader outside the
  record. Its steps cite the entries that hold them, in parentheses, as
  the owner asked of the hyperarticle drafts (U20 of "Hyper article
  interpretation"). Standings, voices, provenance, reviews and the
  record's process go in the README and a short note on method, not in the
  argument. The draft still keeps its scope conditions, and its joins
  still go back to the record (the write-manuscript skill, step 6).
