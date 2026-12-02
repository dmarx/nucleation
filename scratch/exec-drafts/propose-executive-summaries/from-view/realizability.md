---
status: Proposed
title: 'Resource-bounded realizability and individuation'
date: '2026-12-02'
tags:
- mathematics
- complex-systems
- operations-research
- individuation
line:
- realizability
bears_on:
- QUESTION-373
- QUESTION-392
- QUESTION-393
- QUESTION-380
- QUESTION-397
- QUESTION-374
- QUESTION-404
- QUESTION-546
---

# Resource-bounded realizability and individuation

## The question

What can a system held together by constraints actually realize, reach,
tell apart and become, when what it can spend is bounded? A system here
may be a folding sheet, a strand of DNA origami, a learned network or an
organization. The line keeps apart things that ordinary talk of "what a
system can do" runs together: whether a configuration is possible at
all, whether the system can get there from where it is, whether it can
afford to, whether it gets there reliably, and whether what it reaches
lasts. Origami is its laboratory, because a crease pattern makes each of
these separations visible.

The line was filed from syntheses another language model wrote, which
the owner pasted on 2026-11-04 and 2026-11-05, on constraint
architectures, on resource-bounded realizability, on individuation and
on DNA origami, with propositions the assistant (Claude) added at the
owner's invitation. It has no single root question. Its oldest open
questions ask who supplies the resource that carries a system across a
transition's bottleneck, and when that capacity moves inside the system
(QUESTION-373, the assistant's); when an intervention creates a
capability rather than cheapening one the system had (QUESTION-392);
when a relational structure suffices to individuate an object
(QUESTION-393); and when a small, internally compatible part makes the
whole organization more likely (QUESTION-380).

## Where it has got to

**The object.** The line's object is a resource-bounded constraint
system: architectures, the configurations and costed processes each
admits, costed changes of architecture and the observations available,
with reachability indexed by a budget (TERM-114). Resources are not one
budget: a stock, an instantaneous capacity, a rate, a cumulative
expenditure, a reserve and a deadline bound different things
(TERM-105).

**Possible is not reachable, and reachable is not reliable.** That a
target configuration is feasible, that it is reachable from the start,
and that the process reliably reaches it are three properties, each
implied by the next and none implying it (CLAIM-567). Indexing by budget
sharpens this. The sets of demands some affordable configuration meets
grow with the budget and never exceed the unbudgeted set, so a conflict
outside that set is frustrated at every budget and more resource only
relieves scarcity (CLAIM-586, illustrated in CASE-212). The budget that
makes a set of demands jointly satisfiable and the budget that makes a
transition affordable are separate, and neither fixes the other
(CLAIM-560). Two systems can agree on every compatibility and differ in
what reaches what (CLAIM-583). An added hard constraint can never enlarge
what is reachable or lower its cost (CLAIM-582), and a motion the
constraints permit need not be one the inputs can drive, cheaply or at
all (CLAIM-589).

**Reaching costs more than holding.** The line's most relied-on result,
another model's proposal checked by the assistant, is that the resource
needed to reach a target need not equal what the target needs to be
held: it is the least, over paths, of the peak along the path, so a
barrier can stand between two configurations that are each cheap to keep
(CLAIM-571, shown by the construction CASE-233 and argued in ARG-077). A
form has separate costs to build, to keep and to move into or out of,
and none fixes another (CLAIM-569). The assistant showed that under
peak costs on reversible moves this threshold is a pseudo-ultrametric, so
configurations reachable from one another within a budget form classes
that nest as the budget grows (CLAIM-581). Processes within a budget
compose only when the budget composed with itself stays within it
(CLAIM-563), and how the resource composes fixes the modal logic of
"reachable within budget" (CLAIM-1439, derived but not yet adopted).
Where the resource that pays for crossing barriers also sets them, as
heat does when DNA origami anneals, more of it can make a target harder
to reach (CLAIM-594, CASE-216).

Two consequences reach outside the laboratory. A budget set each period
to the last period's peak spending never rises, so what the organization
can reach shrinks and any transition dearer than holding the present
configuration is lost after one period (CLAIM-577, the assistant's).
Redesigning a transition lowers the reserve it needs but rarely removes
it, so reserve and redesign are complementary (CLAIM-1093, CLAIM-1099,
CLAIM-1180), as two simulations of rescue capacity and regulation show
(CASE-315, CASE-412). These results are shared with the readiness line.

**Diagnosing a failed transition.** A transition can fail in four ways
that call for different remedies: no affordable path, no path in the
configuration space, no input that executes the path, or no reliable
way to follow it (CLAIM-568). Before these stands a failure of
compatibility, and after them a failure of regeneration (CLAIM-556).
Whether a failure of information is a fifth way is open (QUESTION-404).
Telling which obstruction blocks a transition can itself be
computationally hard (CLAIM-575), because complexity belongs to a family
of problems and not to a configuration space (CLAIM-578): two constraint
languages equally hard to satisfy can differ in how hard it is to move
between their solutions (CLAIM-565, CLAIM-607). An intervention that
admits a staging architecture creates reachability only where the
original space is disconnected, and otherwise only lowers the bottleneck
(CLAIM-922, derived but not yet adopted, from the executed study
CASE-345).

**Telling apart, and turning into one another.** The second half of the
line asks what makes two configurations, or two systems, the same.
Distinctions drawn by a configuration's relations to a family of probes
only grow as the family grows (CLAIM-574). The assistant joined this to
the threshold result: more resource for observing splits what can be
told apart, and more resource for acting merges what can be turned into
one another, so a system's individuation is indexed by a pair of budgets
and runs in opposite directions from outside and inside (CLAIM-557). The
budget pairs at which everything indistinguishable is mutually reachable
form an up-set (CLAIM-570); whether a system's own classes ever match
what an observer can tell apart depends on the order of the observer's
probe costs (CLAIM-592); and where observing and acting share one budget
the affordable splits can be disconnected (CLAIM-572). The choice of
category decides which configurations count as the same (CLAIM-590),
and isomorphism is not persistence in either direction: two separately
made mechanisms can be structurally identical and still two, and one
mechanism can persist while its structure changes (CLAIM-593).

**Becoming and lasting.** That a form assembles, that it persists and
that the system regenerates it are three properties with separate
probabilities (CLAIM-566). For assembly the line's concept is the
productive nucleus, a partial organization that improves the chance,
timing or affordability of forming the target by changing later
transitions, not by its size (TERM-117). The assistant's DNA-origami
results fill it in. Persistence and productivity in the committor sense
vary independently (CLAIM-595); yields cannot tell a nucleus that
changes the dynamics from one that only gives a head start (CLAIM-596);
uniform abundance helps or hurts at each branch according to whether the
competing steps consume (CLAIM-598); and two productive nuclei can
combine into a trap (CLAIM-599). From self-folding sheets, where an
intervention acts predicts success better than how much there is
(CLAIM-562, empirical). Out of sample, in a kinetic growth model, adding a
correct seed could halve the chance of exact assembly, every
island-based predictor failed, and what worked counted the states open
when each part first bound (CASE-389, CLAIM-1085, CLAIM-1204,
CLAIM-1205). Whether that means a predictor cannot come from the
constraint architecture alone (CLAIM-1090), or only that the race reading
fails in systems without coherent wrong branches (CLAIM-1078), is filed
as two alternatives for the owner. In one organization, a school system,
equal budgets at different places differed threefold (CLAIM-1160), though
place and kind of instrument vary together there (CLAIM-1107).

For an organized individual that persists, the line proposes, from an
exchange of 2026-11-06 and 2026-11-07 the owner steered, that what
persists is the organization that keeps its repertoire realizable
(CLAIM-611), and that identity over time is carried by the causal
transmission of those relations (CLAIM-615). Whether an outside
maintainer is part of what is transmitted is filed as two readings
(CLAIM-983, CLAIM-986). Over time, gluing local histories and continuing
them are different properties (CLAIM-625).

**Systems that change their own costs.** The later filings carry the
budget-indexed picture to systems whose own earlier activity changes
what they can later reach. A stabilized constraint can be stored work,
so amortization becomes capability expansion with no added resource
(CLAIM-761, the owner's thesis in another model's wording); but making an
activity cheaper does not show that work was saved, since it may have
been moved earlier, into upkeep or to others (CLAIM-760). One cost model
prices a cockpit's speed markers, a filed argument and a parts bin with
the same terms (CLAIM-891, CASE-326). A learned system's success is
resource-conditional, so reinforcement learning can make a capability
cheaper without creating it (CLAIM-697, the owner's). Learning is an
experience-dependent change in retained organization judged by what it
later costs (TERM-131), and fixes three frontiers that move separately,
what a learner can do, come to do, and ask (CLAIM-754); an acquisition
can be worth making for what it does to the cost of later ones
(CLAIM-756). The newest strand asks which differences could come to
matter to a party within a budget (TERM-185; CLAIM-1370, CLAIM-1416).

This summary reads these strands as partial answers to QUESTION-373:
each is a way the capacity to cross a barrier moves inside the system,
by storing work, by learning or by building the capacities a difference
needs to matter. No relation on the record says so; the reading is the
writer's (see "For the owner").

## Its standing

Fifty-six of the line's 124 claims are Active, that is, held. The
formal core filed on 2026-11-05 and reviewed at the status reviews from
2026-11-06 is held almost entire, and almost all of it is demonstrated:
the three properties and the budgeted complexes (CLAIM-567, CLAIM-586,
CLAIM-560, CLAIM-583, CLAIM-582), the threshold and its consequences
(CLAIM-571, CLAIM-569, CLAIM-581, CLAIM-563, CLAIM-577), the
complexity results (CLAIM-575, CLAIM-578, CLAIM-565, CLAIM-607), the
individuation results (CLAIM-574, CLAIM-557, CLAIM-570, CLAIM-592,
CLAIM-590, CLAIM-593) and the nucleation results (CLAIM-595, CLAIM-596,
CLAIM-598, CLAIM-599). CLAIM-568, CLAIM-566, CLAIM-556 and CLAIM-761 are
held as interpretive, CLAIM-562 as empirical. TERM-114, TERM-117 and
TERM-105 are held.

Five Proposed entries are load-bearing, five or more entries resting on
each, and are functionally held and the first candidates for promotion
at the next status review:
- CLAIM-478 (ten), the owner's claim that rate differences make
  structure. It was filed for the distributed-agency line, and whether
  Ott and Antonsen's reduction meets its first defeater is filed as two
  alternatives, CLAIM-1058 (not met, the filer's lean) and CLAIM-1088
  (met within its class), for the owner to choose between.
- TERM-131 (seven), learning; a candidate third version waits on the
  owner's ruling.
- TERM-158 (seven), richness, another model's.
- CLAIM-697 (five); it uses a term not yet adopted (TERM-118), and
  nothing else holds it.
- TERM-185 (five), potential consequentiality.

Twenty-one members are derived but not yet adopted, demonstrated and
Proposed, among them CLAIM-697, CLAIM-1439, CLAIM-922, CLAIM-969,
CLAIM-968 and CLAIM-646. The general object the realizability
syntheses proposed, a system as a repertoire of realizable processes
(CLAIM-576), stays Proposed because no comparison on file shows the
repertoire doing work that a costed configuration space with its moves
does not. CLAIM-611 and CLAIM-615 are Proposed and interpretive.

## What is open

- **No question is answered.** The line holds 42 open questions and none
  has an answer offered, though several have claims bearing on them.
- **Who supplies the resource** (QUESTION-373), and **creating against
  cheapening** (QUESTION-392).
- **Predicting productive nuclei** from the constraint architecture
  (QUESTION-380), and whether a partial organization changes the dynamics
  or only gives a head start (QUESTION-397), or whether reallocating a
  fixed stock changes which form nucleates (QUESTION-400).
- **Individuation**: the structure of the two-budget family
  (QUESTION-374), when relations suffice (QUESTION-393, refined by
  QUESTION-382 and QUESTION-384), and when local histories glue
  (QUESTION-379, QUESTION-437).
- **Complexity and design**: whether topology detects hard navigation
  (QUESTION-375), what fixes navigation's complexity (QUESTION-376), and
  the design questions the constraint-architecture synthesis left
  (QUESTION-377, QUESTION-378, QUESTION-381, QUESTION-383,
  QUESTION-385, QUESTION-387, QUESTION-388, QUESTION-389, QUESTION-390,
  QUESTION-391, QUESTION-396).
- **The geometry of possibility**: whether one modal logic indexed by
  resources, actors and authority states the record's several geometries
  (QUESTION-546, the owner's), whether authorization is itself a costed
  transition (QUESTION-530), and how contracts and deferred work enter
  the cost model of stored work (QUESTION-531, QUESTION-543).
- **Whether the readings replicate.** Eight questions ask whether the
  origami, DNA-origami and mechanical-network results the line argues
  from have been reproduced independently (QUESTION-402, QUESTION-405,
  QUESTION-410, QUESTION-419, QUESTION-423, QUESTION-428, QUESTION-445,
  QUESTION-447).

## What would move it next

- **A status review** of the five load-bearing Proposed entries and the
  21 derived ones, with the owner's choices between CLAIM-1058 and
  CLAIM-1088, CLAIM-1090 and CLAIM-1078, and CLAIM-983 and CLAIM-986.
- **The comparison CLAIM-576 waits on**, and LEAD-246: profiles of two
  organizations matched on their ordinary behaviour, probed at rising
  observing and acting budgets, to see whether the two-budget account
  tells them apart.
- **Indexing reach by actor and authority** (LEAD-254), which would bear
  on QUESTION-530 and QUESTION-546.
- **Learned systems**: comparing a reinforcement-trained model against its
  base under the training verifier at matched compute (LEAD-117), and
  the separating cases for potential consequentiality (LEAD-285).
- **Reading** transaction-cost economics against the stored-work model
  (LEAD-263), and extending that model to a store its own use updates
  (LEAD-237).
- **Closing what was done.** Eleven of the line's leads were carried out
  in November 2026 and are still marked Open (see the notes).

## Where to read more

The object is TERM-114, with TERM-105 and TERM-117. The core results are
CLAIM-567, CLAIM-586, CLAIM-571, CLAIM-569, CLAIM-581, CLAIM-568,
CLAIM-556, CLAIM-574, CLAIM-557 and CLAIM-593, with the constructions
CASE-233, CASE-212, CASE-206 and CASE-216. The nucleation results are
CLAIM-595 to CLAIM-599 and CASE-389. The persistence claims are
CLAIM-611 and CLAIM-615; the stored-work and learning strands start at
CLAIM-761 and CLAIM-754. The open questions are QUESTION-373,
QUESTION-392, QUESTION-393, QUESTION-380 and QUESTION-546.

## Black sheep

Rechecked under ADR-tmprvith v3: a member is a black sheep only if it is
not about the line's subject, judged by the blurb (what a constrained
system can realize, reach, tell apart and become under bounds;
compatibility against reachability; budgeted composition; isomorphism
against persistence) and the line's questions. Lines hold several
values, so a member that later exchanges filed for another subject stays
here if it is also about this one. Six of the 77 members the first
section named are black sheep. Proposals only; nothing has been changed.

**Drop realizability** (not about the line's subject; each keeps another
line):

- **CLAIM-1131, CLAIM-1201, CLAIM-1108.** What a regulation is (a
  constraint on conduct, not a demand specification), and that no
  optimal regulation exists before commitments are declared. About
  regulation, not about what a bounded system can realize. *Proposal:*
  add governing-possibility, drop realizability; they keep
  distributed-agency. CLAIM-1131 is Active.
- **QUESTION-522.** How an organization's classification of signal
  against noise is revised, and its responsiveness to reasons. About
  revising a classification, not a bound on telling apart. *Proposal:*
  add governing-possibility, drop realizability; it keeps
  organizational-normativity.
- **CLAIM-1036.** Self-changing values fix no scalar optimum of learning:
  about valuation across the selves a learner becomes, with no bound in
  it. *Proposal:* add learning-and-inquiry, drop realizability; it keeps
  learned-structure.
- **CLAIM-909.** Matched constructions discriminating contractualism from
  rightful power. Keeps rightful-power and organizational-normativity.
  QUESTION-484 and CASE-282 stay as the line's normative bridge.

**Keep, and add governing-possibility.** The regulation and
identity–adaptability entries from "Explain First Contact RL" are about
what a system can reach, redirect, tell apart and stay while changing,
under rates, deadlines and effort budgets: this line's subject. They are
also about governing-possibility's ("identity stabilization as filtering
indexed to the timescales of demands"), which none carries.

- **Reach and redirection under rates and deadlines:** CLAIM-1152,
  CLAIM-1051, CLAIM-1010, CLAIM-1137, CLAIM-1082.
- **Identity kept through change** (persistence, the blurb's last pair):
  CLAIM-1144, CLAIM-1104, CLAIM-1066, CLAIM-1135, CLAIM-1070, and
  LEAD-219, which tests CLAIM-1066.
- **What regulation makes attainable:** CLAIM-1173; LEAD-234, which
  measures the compatibility complex.
- **Governance as allocation of stored work across time:** CLAIM-1060,
  ARG-238, resting on CLAIM-761.
- **Telling demand from noise:** CLAIM-1040.
- **Routes to alternatives kept affordable:** QUESTION-528, TERM-164,
  and TERM-167, which also wants readiness (it defines reorganization
  readiness).
- **CLAIM-1132** (possibility shaped by affordable legibility).

**Keep, and add another line:**

- **CLAIM-1197, CLAIM-1130, ARG-227**: whether an optimum of learning
  exists turns on how fast what learning makes attainable grows. Add
  learning-and-inquiry.
- **CLAIM-1038**: add readiness; it `bears_on` QUESTION-395, readiness's
  question.
- **CLAIM-724** (correctability against opposition, a robust
  reachability): add self-correction.

**Keep, and link:**

- **CLAIM-966** `complements` CLAIM-697: forgetting as readdressing is
  coverage without delivery.
- **CLAIM-1265** `bears_on` QUESTION-530: an obligation as a condition on
  which transitions count, not a cost, is the question's second reading.
- **CLAIM-1557** `bears_on` QUESTION-543, which asks whether deferral is
  a movement of work of its own.
- **QUESTION-530**: `LEAD-254 advances QUESTION-530`.

**Keep** (about the line's subject; no change):

- **CLAIM-1079, CLAIM-1192**: affordable tangential adaptation, and
  slowness as persistence rather than hardness to redirect.
- **Learned-system studies: CLAIM-695, CLAIM-699, CLAIM-936, CASE-274,
  CASE-275, CASE-357, CASE-371, LEAD-082, LEAD-117.** What a network can
  still realize under budgeted elicitation, and whether training created
  or cheapened a capability (QUESTION-392).
- **Richness and diversity: TERM-158, CLAIM-1034, CLAIM-1042, ARG-222,
  ARG-226, QUESTION-529, LEAD-232.** Richness as the independent routes
  through a possibility space that a coverage model counts.
- **Joint inquiry: CLAIM-1115, CLAIM-1190, ARG-221, CLAIM-1171.** Jointly
  realizable question–answer pairs under a composition rule, the blurb's
  budgeted composition.
- **CLAIM-746**: two of its four judgements are compatibility and
  reachability.
- **CLAIM-998** (effort along a controllability Gramian), **CLAIM-1565**
  (an act made practically unrealizable by its costs), **CLAIM-1555**
  (an agent's effective possibility space narrowing; a close call).
- **CLAIM-1246** (an irreversible transition cost gives waiting an option
  value).
- **CASE-297, LEAD-003**: whether a community individuates and makes the
  next cheaper to form.
- **CLAIM-616, ARG-072, CASE-225**: synchronization as a laboratory for
  compatibility and individuation transitions.
- **Rate differences: CLAIM-478, CLAIM-781, CLAIM-755, CLAIM-1058,
  CLAIM-1088, ARG-220, ARG-121.** When an effective constraint holds,
  QUESTION-391.
- **CASE-308, LEAD-095, CASE-269**: they bear on QUESTION-397.

---

## Workshop notes

**Members gone through.** 255 of 255. Statement and summary, from
frontmatter, read for every member, with the view's relations and other
lines. Bodies read in part for 12: the "what holds it back" notes of
CLAIM-697, CLAIM-576 and TERM-131; CLAIM-478's defeat condition and its
note on Ott and Antonsen; TERM-158's and TERM-185's standing sections;
CLAIM-611's and CLAIM-615's standing notes; and the run notes of LEAD-044,
LEAD-075, LEAD-108 and LEAD-183, with the note headings of all 22 leads.

**Gaps for the record.**

- **Eleven leads carried out and still Open.** LEAD-044 (CASE-406),
  LEAD-075 (CASE-345), LEAD-080 (CASE-315), LEAD-082 (CASE-357),
  LEAD-095 (CASE-308), LEAD-108 (CASE-326, CLAIM-891), LEAD-116 (CASE-374),
  LEAD-135 (CASE-373), LEAD-145, LEAD-163 (CLAIM-983, CLAIM-986) and
  LEAD-183 (CASE-389) each carry a note that they were run or done. Each
  should go to Done, or say what remains. The assistant's, as
  bookkeeping.
- **Offered answers filed as bearings.** CLAIM-596's summary calls it "a
  partial answer" to QUESTION-397 but it `bears_on` it; CLAIM-922 settles
  QUESTION-392's question within its model; CLAIM-1090 offers an answer
  to QUESTION-380. Under ADR-060 an offered part-answer keeps `answers`.
  A pass over the line's 42 questions, in the assistant's voice, would
  show whether "no answer offered" is true of the line or of its edges.
- **The reading that joins the strands.** That stored work, learning and
  consequentiality are ways capacity moves inside a system, partial
  answers to QUESTION-373, is the writer's. A CLAIM in the assistant's
  voice, `bears_on QUESTION-373`, `rests_on CLAIM-761` and `CLAIM-754`,
  would hold it.
- **Missing edges:** `CLAIM-1557 bears_on QUESTION-543`; `LEAD-254
  advances QUESTION-530`; from the recheck, `CLAIM-966 complements
  CLAIM-697` and `CLAIM-1265 bears_on QUESTION-530`.
- **Separating cases for historical individuation.** Cases in which
  relational resemblance and causal continuation vary independently, as
  the model that proposed CLAIM-611 asked; no lead holds it. A LEAD
  advancing CLAIM-611 and CLAIM-615, the assistant's (carried over).
- **Which resource semantics fit which real systems.** Asked by that
  model, held by no QUESTION. A QUESTION in the model's wording, if the
  owner wants it asked (carried over).
- **No question for the line as a whole.** Forty-two questions and no
  root; the view's ordering is by reliance, and every question has none.
  A root QUESTION in the owner's or the record's voice ("what can a
  resource-bounded constraint system realize, reach, tell apart and
  become?") would give the line's claims something to answer.

**For the owner.**

- Add governing-possibility to 19 of the regulation and
  identity–adaptability group, keeping realizability on them, and drop
  realizability from four (CLAIM-1131, CLAIM-1201, CLAIM-1108,
  QUESTION-522); see "Recheck". The line edits on Active entries
  (CLAIM-1152, CLAIM-1051, CLAIM-1010, CLAIM-1040, CLAIM-1131) are the
  owner's.
- The other black-sheep proposals. The closest calls are CLAIM-1036
  (dropped) against CLAIM-1197, CLAIM-1130 and ARG-227 (kept), and
  CLAIM-1555 (kept).
- **Candidate claim (the writer's reading):** the stored-work, learning
  and consequentiality strands are partial answers to QUESTION-373.
- The three pairs of alternatives (CLAIM-1058 or CLAIM-1088; CLAIM-1090
  or CLAIM-1078; CLAIM-983 or CLAIM-986) and the third version of
  TERM-131.

**Carried over** from the polished draft's notes, credited to it: the
two gaps above marked so, and LEAD-108's open status, which this draft
widens to eleven leads. Its "account lags the line" and stale-standing
gaps concern the line's syntheses, which this summary did not open and
under ADR-tmprvith does not need; they are left to a decision on the
existing accounts. Checked against its corrections: CLAIM-646, CLAIM-654
and CLAIM-697 are given as derived but not yet adopted; CLAIM-611 and
CLAIM-615 as Proposed and interpretive, apart from CLAIM-593, which is
Active and demonstrated; CLAIM-761 as the owner's thesis in another
model's wording; CLAIM-585, which is not on this line, is not cited; and
CASE-269 is not offered as an intervention that would settle
QUESTION-397.

### Recheck

Rechecked on 2026-12-02 under ADR-tmprvith v3 (black-sheep-recheck,
brief v1). Each of the 77 members the first section named, the "left"
ones included, was asked whether it is about this line's subject, by its
statement and, where needed, its relations. The six sections above are
unchanged, and "Members gone through" stands: the recheck re-read the
named members, it did not widen the pass.

- **Proposals: 77 before, 77 after.** Before: 65 re-line or drop, 2
  link, 10 leave. After: 42 keep, 25 add a line (keeping realizability),
  4 link, 6 drop, 0 merge or retire, 0 leave.
- **The drops that remain:** CLAIM-1131, CLAIM-1201, CLAIM-1108 (what a
  regulation is and when one is optimal, not what a bounded system can
  realize); QUESTION-522 (revising a classification, not a bound on
  telling apart); CLAIM-1036 (valuation across selves, no bound in it);
  CLAIM-909 (contractualism against rightful power).
- **No member is left with no line.** Each dropped member keeps
  distributed-agency, organizational-normativity, learned-structure or
  rightful-power, and four also gain governing-possibility or
  learning-and-inquiry.
- **What changed from the first section.** It had treated `line` as
  single-valued and moved whole groups whose first line was elsewhere.
  Read against the blurb, the formal results on reach and redirection
  under rates, the identity–persistence claims, the learned-system
  studies (sharpening against expanding is QUESTION-392), the richness
  entries and joint inquiry are this line's subject; the regulation
  group needs governing-possibility added, not realizability removed.

### ADR-085 check (2026-12-02)

Checked by `scratch/formal/check_proposals.py` against ADR-085 and across all twenty summaries. These drops in the "Black sheep" section above are **withdrawn**, and the members keep this line:

- by ADR-085, since each answers, objects to, bears on or refines an entry whose first line is this one (1): CLAIM-1036;
