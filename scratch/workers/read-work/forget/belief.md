# Findings: belief-revision strand of LEAD-tmp7hpp8 (forget-belief)

Reader's findings for strand 3 of LEAD-tmp7hpp8. Works: (1) Harman 1986,
Change in View (LIT-tmprudn6), read; (2) AGM, from the record's own
reading (LIT-1050, NOTE-874, THEORY-347, THEORY-353), no new reading.
Read against QUESTION-552, QUESTION-105, CLAIM-1427, CLAIM-1440,
CLAIM-1365, CLAIM-1594, CLAIM-664, CLAIM-294 (each opened before the
reading). Everything here is the reader's (Claude) proposal; nothing is
filed.

## Step log

- 2026-12-13: lawful copy of Harman located: the whole book on a course
  site (below). Committed.
- 2026-12-13: Harman read (chapters 1-6 and 10 in full; rest searched).
  AGM reread from NOTE-874, THEORY-347, THEORY-353. Recheck done.

---

## Work 1: Harman, Change in View: Principles of Reasoning (LIT-tmprudn6)

### Provenance

- **Copy read**: http://fitelson.org/probability/harman_change_in_view.pdf,
  fetched 2026-12-13, HTTP 200, application/pdf, 4,018,004 bytes, 79 PDF
  pages, each a scanned two-page spread of the printed book (Adobe Acrobat
  8.0 Paper Capture, created 2007-05-10). It is the whole MIT Press book.
- **Kind (step 5)**: a course-hosted copy. The host is the site of Branden
  Fitelson's course "Probability and Induction (Phil. 148 | Spring 2008 |
  UCB | Philosophy)", http://fitelson.org/probability/ . Its syllabus,
  http://fitelson.org/probability/syllabus.html, lists among the readings
  "Harman, Chapters 1 and 2 of Change in View", with the title linked to
  this whole-book file and "Chapters 1 and 2" linked to a separate excerpt
  (harman_civ_chs_1_2.pdf, not fetched). Anything a course hosts on its
  site counts, a whole in-copyright book included (ADR-113). The course
  page and syllabus are catalogue pages: a mention in the NOTE history is
  enough (ADR-114).
- **Other copies located, not used**: the publisher's page (the LIT's url)
  answered 403 on 2026-12-13 per the LIT's history; a web search also
  returned en.de1lib.org (a Z-Library mirror: excluded, not opened) and a
  ResearchGate record (publication/364786731, not opened: not needed, and
  a challenge host). So the outcome is **read**, not Unfetched or
  Unavailable.
- **Format and method**: text extracted with pdftotext (reading order) and
  pdftotext -layout (for page numbers). The OCR is mostly clean; it is
  mangled where the scan's previous owner underlined or struck through
  text (pp. 29, 33-35, 38-39). Those passages were read from page images
  (pdftoppm, PDF pages 20, 22 and 25). Every quotation below was matched
  against the extracted text by script (whitespace normalized), except the
  p. 29 and p. 39 quotations, which are transcribed from the page images.
- **Read**: front matter and contents; chapters 1-6 in full (pp. 1-63);
  chapter 10 (pp. 115-116); chapter 7's passage on order of inference
  (p. 71); the opening of appendix A (pp. 117-119). **Skipped**: chapters 7
  (explanatory coherence), 8 (intentions) and 9 (double effect) except
  p. 71, appendix A after p. 119, appendix B, bibliography and indexes;
  searched for "clutter", "keep track", "forget", "remember" in all of it,
  and every hit was read. Chapters 8-9 concern practical reasoning and
  bear on nothing here.
- **Metadata corrections for the LIT**: author Gilbert Harman; A Bradford
  Book, The MIT Press, Cambridge, Massachusetts and London, England;
  © 1986; Library of Congress BC177.H37 1986; ISBN 0-262-08155-5 on the
  scanned copyright page (the LIT's url carries 9780262580915, a different
  ISBN, presumably the paperback; not checked). Year 1986 stands; no month
  is given in the text. The acknowledgments say chapter 4 includes
  material from "Positive versus Negative Undermining in Belief Revision,"
  Noûs 18 (1984), 39-49. Harman thanks Jon Doyle among readers of the
  manuscript.

### Summary

Harman treats reasoning as "reasoned change in view", which subtracts
beliefs as well as adds them, and separates it from implication, which
only accumulates. Because a reasoner is finite, logic gives no closure
norm: a principle of Clutter Avoidance forbids filling the mind with
trivial consequences, and is applied through an Interest Condition (add P
only if one is interested in whether P). Chapter 4 compares a
"foundations theory" of revision, which keeps track of each belief's
justifications and drops beliefs whose justifications fail, with a
"coherence theory", which keeps no justifications, holds beliefs by
conservatism, and revises by minimal changes that increase coherence. The
belief-perseverance experiments show people behave as the coherence
theory says; Harman argues the coherence theory is also normatively
right, because keeping justifications would cost memory that clutter
avoidance forbids, and the foundations theory's Principle of Negative
Undermining would make people unjustified in almost everything. Revision
instead follows Positive Undermining: drop P when one positively believes
one's reasons for P were no good. Chapter 5 restores dependency-keeping
for working hypotheses in an open inquiry, and explains full acceptance
as ending inquiry because no finite reasoner can keep every inquiry's
record of reasons. Chapter 6 adds the Get Back Principle and a measure of
minimal change, and says forgetting is not a change that minimal change
should count.

### Contribution

A normative account, for a resource-bounded reasoner, of what may be kept
out of memory: trivial consequences, intermediate steps, original
evidence and the justification links themselves, once a conclusion is
drawn and its inquiry closed. The criterion is interest and the cost is
storage, processing time and retrieval. The price, belief perseverance
after the evidence is discredited, is accepted, and the revision rule is
changed (positive in place of negative undermining) so that it operates
on what is kept.

### Key results

1. **Clutter Avoidance and its three costs** (ch. 2, p. 12). "Clutter
   Avoidance One should not clutter one's mind with trivialities." To
   suppose a mind can be cluttered is to suppose "(1) that it takes time
   to add to one's beliefs further propositions that are trivially
   implied by them, time that might be better spent on other things,
   and/or (2) that one has "limited storage capacity" for beliefs ...
   and/or (3) that there are limits on "information retrieval," so the
   more one believes the more difficult it is to recall relevant beliefs
   when one needs them."
2. **Against closure** (ch. 2, pp. 12-14). The Logical Closure Principle
   "is not right either. Many trivial things are implied by one's view
   which it would be worse than pointless to add to what one believes."
   Closure under obvious implication collapses into closure under all
   implication, so neither can be required.
3. **Explicit and implicit belief** (ch. 2, p. 13). "something is believed
   only implicitly if it is not explicitly believed but, for example, is
   easily inferable from one's explicit beliefs." Clutter avoidance
   applies to explicit belief only.
4. **A metaprinciple, not a reason** (ch. 2, p. 15). One cannot refuse a
   conclusion one is considering on grounds of clutter (Stalnaker's
   George and Bob example). "The Principle of Clutter Avoidance is a meta
   principle that constrains the actual principles of revision", which
   "must be such that they discourage a person from cluttering up either
   long-term memory or short-term processing capacities with
   trivialities."
5. **Conditionalization is infeasible** (ch. 3, pp. 25-27). Updating by
   conditionalization needs probabilities of exponentially many
   conjunctions: "Clearly, one could not represent all the needed
   conjunctions explicitly." Keeping the evidence instead fails because
   "one rarely remembers such evidence beyond the moment".
6. **The key issue** (ch. 4, p. 29, from the page image): "The key issue
   is whether one needs to keep track of one's original justifications
   for beliefs. What I am calling the foundations theory says yes; what I
   am calling the coherence theory says no." The foundations theory
   computes a "chain reaction" of withdrawals (citing Doyle 1979, 1980);
   the coherence theory holds that "one is justified in continuing to
   believe something as long as one has no special reason to stop
   believing it" (p. 32).
7. **Karen's case and perseverance** (ch. 4, pp. 33-37). Karen infers
   much from a misreported aptitude test; the report is withdrawn.
   Intuition sides with the foundations theory; Ross and Anderson's
   debriefing studies show people keep such beliefs.
8. **Positive against negative undermining** (ch. 4, pp. 38-39, from the
   page image). "Principle of Positive Undermining One should stop
   believing P whenever one positively believes one's reasons for
   believing P are no good." "Principle of Negative Undermining One
   should stop believing P whenever one does not associate one's belief
   in P with an adequate justification (either intrinsic or extrinsic)."
   The second, given that people do not keep track of justifications,
   "says that one should stop believing almost everything one believes,
   which is absurd." Successful "process debriefing" must "directly
   attack each of these conclusions themselves" (p. 40).
9. **Why not keep justifications** (ch. 4, pp. 41-42). "People do not
   seem to keep track of the justifications of their beliefs." Under
   "Clutter Avoidance Again": one "does not normally need to remember all
   the intermediate steps"; one "should not be disposed to try to keep
   track of the local justifications of one's beliefs"; the reason is not
   combinatorial explosion, but "It is more efficient not to try to
   retain these justifications and the accompanying justifying beliefs.
   This leaves more room in memory for important matters."
10. **Open inquiry keeps dependencies** (ch. 5, pp. 49-50). For working
    hypotheses "something like the foundations theory applies". The
    jurors keep all reasons until the verdict: "After that, it is no
    longer necessary to remember the reasons for the verdict, since the
    inquiry is now closed." "Until an inquiry is ended, one needs to keep
    a record of reasons for various conclusions, possible counters to
    these reasons, counters to those counters, and so on." "If one had
    unlimited powers of record keeping and an unlimited ability to survey
    ever more complex structures of argument, replies, rebuttals, and so
    on, it would be rational always to accept things only tentatively".
    Full acceptance ends inquiry, which may be reopened for "a special
    reason" (p. 48).
11. **Interest Condition, and failed routes** (ch. 6, pp. 55-56). Add P
    "only if one is interested in whether P is true". On a failed route
    to a goal: "It is useful to have some record of ways one knows one
    cannot get to P, But this does not normally mean one will want to
    keep an explicit record of all failed attempts. It is enough to note
    general characteristics of unsuccessful routes."
12. **Inconsistency is always of interest** (ch. 6, p. 56). "One always
    has a reason to be interested in avoiding inconsistency"; the
    summary (p. 63) adds that this "makes it difficult to forget about
    inconsistencies one has discovered."
13. **Get Back Principle, and what it allows to go** (ch. 6, pp. 58-59).
    "One should not give up a belief one can easily (and rationally) get
    right back." But it "does not keep one from forgetting one's reasons
    for one's beliefs, including any observational evidence"; observation
    "is usually OK to forget about it once one has gone on to draw from it
    conclusions in which one is interested" (p. 63).
14. **Minimal change depends on history** (ch. 6, pp. 59-61). Counting
    explicit beliefs added and dropped, the same inconsistency calls for
    dropping not R before one infers not P and not Q, and P and Q after:
    "it is characteristic of a coherence approach (in contrast to the
    foundations theory) that the order of inference can matter in this
    sort of way, since in a coherence approach no record has to be kept of
    one's reasons for one's beliefs." Whether giving up a premise and what
    rests only on it counts as one change or several decides how far
    "central" beliefs are protected; Harman leaves it open.
15. **Forgetting is not revision** (ch. 6, p. 61). On momentary acceptance:
    "Part of the solution here is not to count forgetting (that is, giving
    up something in which one is no longer interested) as inference that
    is subject to the principle of minimizing change in view". Long-term
    additions perhaps weigh more than momentary ones.
16. **Recapitulation** (ch. 10, p. 115). "although in revising one's view
    it would be useful to have a record of one's reasons for various
    beliefs, this would involve too much record keeping."

### Assumptions

- Beliefs are explicitly represented, finitely many; the rest implicit.
- Belief is all-or-nothing for the principles of revision; degrees are
  implicit (ch. 3).
- The reasoner is human and bounded in memory and retrieval; Harman says
  AI systems may not share the short-term limits (p. 10).
- Justification relations are local and causal at the time of inference;
  the coherence theory denies "continuing links of justification
  dependency that can be consulted when revising" (p. 39).
- Every inference carries an implicit commitment that one's grounds are a
  reliable indicator (ch. 5), which is what positive undermining later
  finds false.

### Concepts

Clutter avoidance; explicit and implicit belief; interest condition;
foundations and coherence theories of belief revision; conservatism;
positive and negative undermining; belief perseverance; process
debriefing; full acceptance (ends inquiry) against working hypothesis;
Get Back Principle; Simple Measure of change in view; momentary against
long-term acceptance.

### Verdict on the LIT's registered summary

Accurate as far as it goes. Add: clutter avoidance is a metaprinciple
carried by the Interest Condition, with three costs, retrieval among
them; the case against keeping justifications is both descriptive
(perseverance) and normative (the cost of record keeping, and the
absurdity of negative undermining); it is limited to fully accepted
beliefs, since dependencies are kept for working hypotheses until an
inquiry closes; the book also covers practical reasoning (chs. 8-9).
Keywords could add "positive undermining", "belief perseverance".

### Bearing on each entry

- **QUESTION-552** (what to cool, condense or erase): **bears on, as
  background and parallel.** Harman answers the human version of
  "condense" and "erase": keep conclusions, let intermediate steps,
  original evidence and justification links go once a conclusion one
  cares about is drawn and its inquiry closed; keep discovered
  inconsistencies; keep "general characteristics of unsuccessful
  routes". He says nothing on governance (item 4) or on a middle tier:
  his only gradation is explicit against implicit (easily re-inferable).
- **QUESTION-105** (least retained state for a family of revisions):
  **qualifies.** Harman gives a two-regime answer for a bounded agent.
  For an open inquiry, the retained state is reasons, counters and
  dependencies (the question's "provenance, dependencies and defeated
  alternatives", near enough); for a closed one, conclusions only, with
  revision by positive undermining. He does not claim the closed state
  supports the same family of revisions: Karen's case shows it does not.
  He changes the family instead (see CLAIM-1427). He gives no
  minimality result.
- **CLAIM-1427** (correction-safe condensation): **parallels, and
  qualifies its application; does not touch the derivation.** Dropping
  justifications merges Karen-with-the-report and Karen-without-it; the
  correction "the report was wrong" separates them under the foundations
  theory. That is CLAIM-1427's unsafe merge in a human case, and Harman
  accepts the loss (perseverance). His normative move is to change the
  declared correction family: the correction that remains, positive
  undermining, acts on what is kept (a new positive belief about one's
  reasons), and repair then has to "directly attack each of these
  conclusions", one correction per conclusion where the foundations
  theory needed one. So Harman's book is a case for choosing Δ to fit
  the retention budget, and for the cost of doing so being paid at
  correction time. His open/closed split gives a rule for when Δ is
  declared: while an inquiry is open its corrections are declared and
  the dependencies are kept; closing it undeclares them.
- **CLAIM-1440** (keeping costs retrieval): **supports, as a parallel for
  minds.** Harman's cost (3), "the more one believes the more difficult it
  is to recall relevant beliefs when one needs them", is CLAIM-1440's first
  clause stated for a reasoner. Interpretive: no evidence about the
  record.
- **CLAIM-1365** (standing, availability, fidelity separate): **supports
  in part.** Harman separates forgetting from revision ("not to count
  forgetting ... as inference that is subject to the principle of
  minimizing change", p. 61), and holds that losing a belief's reasons
  (fidelity) does not change its standing: only positive undermining
  does. His "general characteristics of unsuccessful routes" parallel
  A27 §9's negative knowledge capsule (a rejected route kept condensed).
  Momentary against long-term acceptance is a two-level availability
  distinction. He does not separate availability from fidelity.
- **CLAIM-1594** (four grounds for keeping): **qualifies.** Harman prices
  only by interest, which is close to the first ground, and adds a
  standing exception: inconsistencies are always of interest. His
  explicit/implicit line is the feasibility ground inverted: what is
  "easily inferable" need not be stored. He denies corrective readiness
  as a reason to keep justifications for closed inquiries, accepting
  perseverance as the cost, so for a bounded mind he holds that ground
  is usually outweighed; he keeps it for open ones (the jurors). The
  jurors' "no longer necessary to remember the reasons for the verdict"
  denies historical accountability, which a court's record in fact keeps
  for appeal; Harman does not discuss record keeping for others beyond
  vouching (ch. 5, "Acceptance for Oneself and for Others").
- **CLAIM-664** (the record computes no withdrawals): **parallel and
  background.** Harman's foundations theory is the truth-maintenance
  chain reaction, cited to Doyle; his coherence theory computes none and
  keeps nothing to compute from. The record sits between: it keeps
  dependency links (foundations-style) and leaves each withdrawal to a
  judgment (coherence-style positive undermining). Harman's p. 39 denial
  of "continuing links of justification dependency" is the opposite of
  the record's design, for a different reason (cost, not weights).
- **CLAIM-294** (current belief does not fix updating): **parallels.**
  Karen's case is the claim's structure: the same current beliefs, with
  and without the remembered justification, call for different
  revisions under the foundations theory. Result 14 is a second instance:
  the minimal change depends on the order of earlier inferences, "since in
  a coherence approach no record has to be kept". Harman's normative
  conclusion differs: a bounded reasoner should revise without that
  state.
- **Recheck hits** (below): CLAIM-295 and CLAIM-300 also bear.

### Toward a theory of productive forgetting

- **Criterion**: interest. Keep explicitly what one has an interest in
  (directly, or for practical or theoretical reasoning one is engaged in);
  let go what is easily re-inferable (implicit), intermediate steps,
  original evidence once its conclusions are drawn, and justification
  links once an inquiry is closed. Two exceptions are never let go:
  discovered inconsistencies, and (in condensed form) the general
  characteristics of failed routes.
- **Cost counted**: time spent deriving, storage, and retrieval
  difficulty; short-term processing as well as long-term memory. The
  cost of keeping justifications is linear, not explosive, but still
  outweighs their use for most beliefs.
- **Guarantee**: none formal. What survives is conclusions plus an
  implicit commitment that the grounds were reliable, so a later
  positive belief that they were not can still undo each conclusion. The
  Get Back Principle guarantees that a dropped belief cannot be easily
  re-derived (revision does not oscillate).
- **Failure guarded against**: clutter (time, storage, retrieval); and,
  by refusing negative undermining, the collapse of nearly all belief
  when records of justification are lost. **Failure accepted**: belief
  perseverance after discrediting, repaired only conclusion by
  conclusion.

### Limitations

- The argument for not keeping justifications is a cost comparison never
  quantified; "more room in memory for important matters" assumes memory
  is the binding constraint, which an external record relaxes.
- It is about a single human mind. A shared record has readers who did
  not do the inferring, for whom Harman's "acceptance for others" (ch. 5)
  is the only nearby discussion, and it does not address retention.
- Whether the measure of change counts dependants once or severally is
  left open (p. 61), and with it how central beliefs are protected.
- Positive undermining needs a belief about one's reasons, which, absent
  any record of reasons, rests on the implicit reliability commitment
  (ch. 5); how an agent finds out its reasons were "no good" without the
  record is not worked out beyond process debriefing.
- No formal result: principles stated, defended by cases.

### Candidate THEORY

**Statement**: Harman argues that a reasoner with limited memory should
not keep track of the justifications of beliefs it fully accepts,
dropping a belief only when it positively believes its reasons were no
good, because recording justifications costs storage and retrieval that
the principle of clutter avoidance forbids and a rule that dropped every
belief lacking a recorded justification would drop almost every belief;
he keeps records of reasons and dependencies only for working hypotheses
while an inquiry is open, does not count forgetting as a change in view,
and accepts that beliefs then persist after their evidence is
discredited.

**promote_when**: A second reader of Change in View, or a published
reading of it, confirms that chapters 4-6 argue for positive over
negative undermining from the cost of keeping justifications and the
consequence that negative undermining would abandon almost every belief;
that chapter 5 confines keeping dependencies to working hypotheses in an
open inquiry; that chapter 6 excludes forgetting from the measure of
change; and that the book treats perseverance after discrediting as what
the coherence theory permits.

---

## Work 2: AGM, from the record's own reading (LIT-1050; NOTE-874, THEORY-347, THEORY-353)

### Provenance

No new reading. Reread NOTE-874 (Read, 2026-10-15, full text from
Makinson's own site), THEORY-353 (Active), THEORY-347 (Active, with
Hansson's survey LIT-1072 / NOTE-866). Quotations are from NOTE-874
only, as the brief asks.

### What the record's reading holds, as it bears here

- Contraction is A ∸ x = ⋂γ(A ⊥ x), γ picking "most important"
  remainders, importance deferred (NOTE-874, Key insight).
- Recovery (∸6), A ⊆ Cn((A ∸ x) ∪ {x}); even full meet satisfies it over a
  theory (Lemma 2.1). NOTE-874: "A belief set is not memoryless with
  respect to the proposition just removed."
- Vacuity (∸3): "If x ∉ Cn(A), then A ∸ x = A".
- Observation 4.6: in the finite case "distinct selection functions give
  distinct contractions".
- NOTE-874: "Nothing determines the selection function of the theory
  that results, so iterated change is outside the paper."
- THEORY-347 (from Hansson): bases {p, q} and {p, p ↔ q} share a closure
  and revise by ¬p to opposite conclusions; base contraction escapes
  Recovery.

### Bearing on each entry

- **CLAIM-1427**: **parallels, with two instances from held readings;
  no relation to write from AGM itself.**
  - Logical closure is an entailment-preserving condensation of a base,
    and THEORY-347's Abe and Bob pair is a pair it merges and a declared
    correction (revision by ¬p) followed by a query (is q held?)
    separates: CLAIM-1427's only-if direction, instanced by a held
    reading, the same shape as A's K₁, K₂ example.
  - Belief-set models restore safety by keeping γ with the closed set
    (THEORY-347's "belief-set reply"). Observation 4.6 says that for the
    family "one contraction by any x" with membership queries, no two
    distinct γ are indistinguishable in the finite case: γ cannot be
    condensed at all for that family. That is CLAIM-1427's quotient
    computed for one AGM step: the least correction-safe state is the
    closed theory with the whole of γ.
  - The derivation needs corrections to be maps on records. AGM
    contraction is a map on (A, γ), not on A, and NOTE-874 says nothing
    fixes the next γ, so iterated AGM contraction is not yet a map on
    any record the paper defines. That is the case CLAIM-1427's
    `defeated_if` sets aside as leaving "its application unmade": for
    iterated AGM change the claim does not apply until a rule for the
    next γ is declared.
  - Recovery is a correction-safety property of the uncondensed closed
    theory for the two-letter word (contract x, then expand by x): the
    closed set implicitly keeps ¬x ∨ a, enough for one undo. Bases lose
    it (THEORY-347). So the move from closed set to base, which Hansson
    favours for other reasons, itself forgets what this word needs.
- **QUESTION-105**: **already placed.** THEORY-353 and THEORY-347 answer
  the one-step version (theory plus ordering, or a base); NOTE-874: the
  paper "says nothing about what must be retained to support a sequence
  of revisions". The rereading adds only the CLAIM-1427 framing above.
- **Does contraction give a criterion for what may be given up?** Only
  inside a change already demanded. Contraction is driven by an input x
  to be removed; vacuity says nothing goes when x is not believed, so
  AGM has no operation for giving something up because it costs. Among
  candidates, the criterion is γ, whose content the paper defers.
  Recovery and Observation 2.7 (closure, vacuity and recovery imply a
  lower bound at full meet) bound how much may go, from below. AGM's
  minimal change is the reverse of culling: lose as little as
  possible. So AGM gives a criterion for keeping, not for forgetting.
- **CLAIM-1365**: **supports by contrast.** Every AGM operation changes
  standing; none changes availability or fidelity. AGM theories are
  infinite closed sets, which idealize away the fidelity question
  entirely. Harman's chapter 2 attack on the Logical Closure Principle is
  an attack on the assumption under (∸1).
- **CLAIM-294**: **supports, already recorded** (NOTE-874: the paper
  "agrees that current conclusions are not a sufficient state for
  revision"; QUESTION-289 Answered).
- **CLAIM-664**: **background, already recorded** (CLAIM-664 cites
  LIT-1050 as the operator that "computes the new belief set").
- **QUESTION-552, CLAIM-1440, CLAIM-1594**: **none** beyond the above: AGM
  has no cost and no notion of retrieval.

### Toward a theory of productive forgetting

- **Criterion**: none for forgetting; for giving up a demanded x, a
  selection over remainders by unexplained importance.
- **Cost**: informational loss only (minimal change); no storage or
  retrieval cost.
- **Guarantee**: recovery, for closed theories, one undo; Observation 4.6,
  minimality of γ for one step.
- **Failure guarded**: losing more than the demanded change requires.

### Candidate THEORY

None proposed: THEORY-353 and THEORY-347 already state what is used. A
dated note on CLAIM-1427 could record the instance (closure as an unsafe
condensation of bases; γ as the quotient for one AGM step; iterated AGM
change outside the claim's application).

---

## Recheck

Searched record/ case-insensitively for: perseverance, debrief, positive
undermining, negative undermining, conservatism, working hypothes,
implicit belief, explicit belief, logical closure, minimal change,
negative knowledge, Ross and Anderson, Nisbett, closed inquiry, Doyle.

- **CLAIM-295** (Active, "Records of justification widen sufficiency"):
  missed by the first search. Harman bears on it: he argues that for a
  bounded reasoner the wider family a record of justifications supports
  is not worth its memory once an inquiry closes, and worth it while
  open. Bears on its computational clause by denying it for minds, not
  by test. Also on QUESTION-098 (cost of keeping a filed structure
  current), Open.
- **CLAIM-300** (Active, "Sufficiency voids history until it lapses"):
  Harman's closed inquiry is its human case; Karen's withdrawn report is
  the lapse. Parallel.
- **LIT-2291** (Doyle, "A truth maintenance system", Unfetched) and
  THEORY-1753: Harman cites Doyle 1979, 1980 as the working-out of the
  foundations theory's chain reaction. Held; no new reading.
- **LIT-1643** (Fagin and Halpern, "Belief, awareness, and limited
  reasoning", Unavailable): the formal neighbour of Harman's explicit and
  implicit belief. Held, unread.
- **LIT-1072 / NOTE-866**: Hansson's warning that bases against sets
  "should not be equated with that between foundationalism and
  coherentism" (THEORY-347) bears on any filing that maps Harman's
  foundations/coherence split onto bases/sets: they are different
  splits.
- **CLAIM-1403 and LEAD-294** mention negative knowledge (with
  CLAIM-1365): Harman's "general characteristics of unsuccessful routes"
  bears on them as on CLAIM-1365.
- No held entry for Ross and Anderson 1982 or for belief perseverance
  (NOTE-275's hit is unrelated); "positive undermining" and "negative
  undermining" not held. Not-held verdicts above stand.

## Neighbours

None needed: the work itself was read. Found and not read: Balcerak
Jackson, DiDomenico and Lota, "In Defense of Clutter" (Ergo,
journals.publishing.umich.edu/ergo/article/id/2257), and Rasmussen, "An
Informationally Novel Sense of Triviality for Harman's Clutter
Principle" (Aporia 26(1), aporia.byu.edu). Both are open-access critiques
of clutter avoidance a later reader could take up. No other work was
read or quoted.

## For the retro

- Going right: the brief's expectation ("the copy is likely the
  obstacle") was wrong; a search naming the book's own phrase found a
  course-hosted whole copy at once, and ADR-113 settled its standing
  without a judgment call. Worth trying a phrase search before falling
  back to neighbours.
- A scan with an earlier owner's underlining defeats OCR exactly at the
  passages that matter most (they were underlined because they matter).
  Rendering those pages to images was necessary; a reader brief could say
  so.
- Restricting the AGM part to quoting NOTE-874 kept it honest, and the
  rereading still found something new (closure as an unsafe condensation,
  γ as the one-step quotient), which suggests reading old notes against
  new claims is cheap and productive.

---

## Filing

Filed 2026-12-13 in /home/user/nucleation on claude/lead-forgetting-theory,
under brief file-reading v2 and the lead's changes 1-5. Nothing staged or
committed there. NOTE-tmpkk6ug, THEORY-tmpmbuf0 and LIT-tmplk0gy were
scaffolded with `luria new`. The lead's WIP commit 9f737bbf3f already holds
LIT-tmplk0gy in its final form, and the other two as scaffolds; the rest of
my changes are in the working tree.

FILES CREATED
record/notes.d/NOTE-tmpkk6ug.md
record/theory.d/THEORY-tmpmbuf0.md
record/literature.d/LIT-tmplk0gy.md

FILES EDITED
record/literature.d/LIT-tmprudn6.md
record/questions.d/QUESTION-552.md
record/questions.d/QUESTION-105.md
record/claims.d/CLAIM-1427.md
record/claims.d/CLAIM-1440.md
record/claims.d/CLAIM-1365.md
record/claims.d/CLAIM-1594.md
record/claims.d/CLAIM-664.md
record/claims.d/CLAIM-294.md
record/claims.d/CLAIM-295.md
record/claims.d/CLAIM-300.md

What each is:
- NOTE-tmpkk6ug: status Read, paper LIT-tmprudn6. The history names the
  course copy, the pages read from images, and what was read and skipped.
  Positive and negative undermining and belief perseverance are held here
  and in the THEORY only (change 3).
- THEORY-tmpmbuf0: Proposed, warrant interpretive, source LIT-tmprudn6,
  bears_on QUESTION-552 and QUESTION-105. No corroborates or bounds: the
  bearings on claims are about minds, not the record, so they are analogies.
- LIT-tmplk0gy: Ross and Anderson 1982, doi:10.1017/cbo9780511809477.010,
  Deferred. NOTE-tmpkk6ug quotes it at second hand through Harman (p. 37),
  and relies on it. Not found in the tree or on any remote head.
- LIT-tmprudn6: Active, with the course copy in status_note; history v2
  corrects the citation (ISBN 0-262-08155-5 from the scan; url kept;
  published stays 1986). Summary, keywords and body rewritten, and the
  `cognition` tag added after `epistemology`.
- Harman dated notes ("Note of 2026-12-13: Harman (1986), read") on
  QUESTION-552, QUESTION-105, CLAIM-1427, CLAIM-1440, CLAIM-1365,
  CLAIM-1594, CLAIM-664, CLAIM-294, CLAIM-295 and CLAIM-300 (the last two
  are recheck hits). Each says what kind of bearing it is. No version bumps.
- AGM notes headed "Note of 2026-12-13: Alchourrón, Gärdenfors and Makinson
  (1985), reread for the forgetting lead" on CLAIM-1427 (the two instances,
  the iterated-change limit, and recovery) and on QUESTION-552 (a criterion
  for keeping, not for forgetting). Both quote NOTE-874 only (change 2).

Quotes the filing leans on (THEORY, titles, status):
- p. 29 (from the page image): "The key issue is whether one needs to keep
  track of one's original justifications for beliefs. What I am calling the
  foundations theory says yes; what I am calling the coherence theory says
  no."
- p. 39 (from the page image): "Principle of Positive Undermining One should
  stop believing P whenever one positively believes one's reasons for
  believing P are no good." The Principle of Negative Undermining "says that
  one should stop believing almost everything one believes, which is
  absurd."
- p. 42: "It is more efficient not to try to retain these justifications and
  the accompanying justifying beliefs."
- p. 12: "One should not clutter one's mind with trivialities"; and cost (3),
  limits on "information retrieval".
- pp. 49-50: "something like the foundations theory applies"; "Until an
  inquiry is ended, one needs to keep a record of reasons for various
  conclusions, possible counters to these reasons, counters to those
  counters, and so on."
- p. 61: "not to count forgetting (that is, giving up something in which one
  is no longer interested) as inference that is subject to the principle of
  minimizing change in view".
- NOTE-874 (for AGM): Observation 4.6, "If A is finite modulo Cn, distinct
  selection functions give distinct contractions"; "Nothing determines the
  selection function of the theory that results, so iterated change is
  outside the paper."; (∸3) as transcribed there.

promote_when met: none. No THEORY's condition is met by this reading.

Bearings left out, and why:
- No relations to claims: every bearing on a claim is an analogy from one
  mind to the record (step 8: "An analogy gets a note and no edge").
- No ARG: the filing makes no support judgement that is load-bearing or
  contested. Nothing cited Harman before this reading, and the AGM notes
  give instances, not support.
- No note on LEAD-tmp7hpp8 (change 4).
- No note on CLAIM-1403 or LEAD-294 (negative knowledge): too loose beyond
  the CLAIM-1365 note, which names it.
- No notes on THEORY-347 or THEORY-353: the reread adds nothing to them.
- No new CLAIM or TERM (change 3).
- The two critiques of clutter avoidance (Balcerak Jackson et al., Ergo;
  Rasmussen, Aporia) are not quoted, so no LIT (change 5).

Works quoted that I could not identify: none. Doyle 1979 is LIT-2291
(held, Unfetched); the Noûs 1984 article is a mention in the LIT history,
not quoted.

### For the retro (filing)

- The lead's WIP commit and CI repair landed on the shared tree between my
  read and my write of LIT-tmprudn6. A scripted replace that assumed the
  old status line silently matched nothing; I caught it by printing the
  file. Filers in a shared tree should assert that each replacement
  matched.
