---
status: Proposed
title: 'Resource-bounded realizability and individuation'
date: '2026-12-02'
tags:
- complex-systems
- mathematics
- individuation
line:
- realizability
summarizes:
- SYNTHESIS-043
bears_on:
- QUESTION-379
- QUESTION-393
- QUESTION-374
- QUESTION-380
- QUESTION-397
- QUESTION-095
---
<!-- inactive-ok-file: SYNTHESIS-043 SYNTHESIS-042 SYNTHESIS-040 SYNTHESIS-045 SYNTHESIS-046 SYNTHESIS-106 — Proposed; the account this summarizes and its five part accounts -->
<!-- inactive-ok-file: CLAIM-576 CLAIM-646 CLAIM-654 CLAIM-697 CLAIM-611 CLAIM-615 CLAIM-623 CLAIM-616 CLAIM-755 CLAIM-756 CLAIM-478 — Proposed; the claims the summary reports, cited with their standing -->
<!-- inactive-ok-file: CASE-219 CASE-220 — Proposed; the assembly designs the summary names as what would move the line -->

# Resource-bounded realizability and individuation

## The question

What can an organized system actually do, as against what is possible
for it in principle? A configuration may meet every constraint and still
be out of reach from where the system stands; a change may be possible
and still cost more than the system has; a form may be built once and
never rebuilt. The line asks how such separations change three accounts:
of what a system can do, of what makes it one individual rather than
another, and of what makes a partial organization help a larger one
form.

Its object is a resource-bounded constraint system (TERM-114): a set of
architectures, the configurations and costed processes each admits, and
the observations available, with what can be reached indexed by a
budget. Most of the line's results are small constructions and proofs.
Where they are read as statements about organizations, the claims
themselves say that the reading is an analogy or a model. The line does
not claim that any real organization has these structures.

## Where it has got to

**The separation the line turns on.** That a form assembles, that it
persists over a stated horizon, and that the system regenerates it after
its parts turn over are three properties with separate probabilities. A
structure that assembles and persists without producing the constraints
that would regenerate it does not show that it is organizationally closed
(CLAIM-566). The claim was proposed in an exploratory dialogue with a
language model and is held. Each of the line's parts takes it up.

**Reaching under resources.** Being feasible, being reachable and being
reliably reached come apart (CLAIM-567). A change has a cost of its
own: its threshold is the lowest peak demand over all admissible paths to
the target, which can exceed what holding either end requires and is
infinite where no path exists (CLAIM-571). So what it costs to build a
form, to keep it and to move it are three requirements, not one
(CLAIM-569). A single fold of origami shows it. Two folded states that
are each cheap to hold can be joined only through a much larger
footprint (CASE-206).

A budget is not one thing. A fixed stock, a capacity at each moment, a
rate limit, a cumulative spend and a deadline bound different features
of a path (TERM-105). As a budget grows, what it makes compatible and
what it makes reachable both grow, and neither fixes the other
(CLAIM-560). A set of demands that no budget can make
compatible is structurally frustrated, while one that a larger budget
would satisfy is only short of resources (CLAIM-586). A
transition can fail in four ways, each with its own remedy (CLAIM-568,
CLAIM-556). Telling which way it failed can itself be computationally
hard (CLAIM-575). Adding a hard constraint to a fixed mechanism can
make paths more reliable but cannot enlarge what is reached, so a
constraint that does more has changed the mechanism (CLAIM-582). Where
an intervention acts can predict its success better than how much of it
there is (CLAIM-562, an empirical claim).

How a budget is set matters too. A budget reset each period to the peak
spent the period before never rises. Any change whose threshold exceeds
the cost of holding the present configuration is then lost after one
period of holding, with no sign in output (CLAIM-577). The readiness
line takes up this result.

Some newer results in this part are derived but not yet adopted. Peak
thresholds do not fix cumulative costs (CLAIM-646). A process whose
choices read the remaining budget can reach a target at a small budget
and miss it at a larger one (CLAIM-654). A disposition's success is
conditional on resources, and having a behaviour available is not
delivering it (CLAIM-697). The general thesis behind the part, that a
system is its repertoire of processes (CLAIM-576), is Proposed.

**Two budgets, running opposite ways.** The same costs bear on
individuation. As an observer's affordable probes grow, the distinctions
it can draw only split objects apart (CLAIM-574). Under reversible moves
with peak costs, configurations a system can pass between within an
acting budget form nested classes, and a larger budget only merges them
(CLAIM-581). So what counts as one individual is indexed by two
budgets, one for observing and one for acting (CLAIM-557). Where the two
partitions agree can be computed (CLAIM-570). Whether a given level of
agreement is ever reached depends on the order in which probes become
affordable (CLAIM-592), and knowing the costs only to within a small
error can reorder near merges (CLAIM-639). Which mathematical category
is chosen decides which configurations count as the same, so being
equally possible is not being equally affordable (CLAIM-590). And two
mechanisms with the same structure need not be the same individual
(CLAIM-593).

**Assembly and productive nuclei.** In assembly, a resource can change
the costs it pays for. A target can then be reachable only within a
window of resource levels, and varying the resource over time can reach
what no constant level does (CLAIM-594). More of a resource helps or
hurts by which steps consume it (CLAIM-598). These delimit the earlier
results rather than overturn them: raising a fixed ceiling is not the
same as intervening on how a resource is consumed. The line's term for a
partial organization that helps is a productive nucleus (TERM-117): one
whose establishment, against a declared target, comparator and horizon,
causally improves the chance, timing or affordability of forming the
target. How long an intermediate persists and how much it helps vary
independently (CLAIM-595). Measured yields cannot tell a nucleus that
changes later dynamics from one that only gives a head start
(CLAIM-596). And two helpful partial organizations can together form a
trap (CLAIM-599).

**Persisting individuals.** The fourth part offers, without holding it, a
historical account of individuation. What persists through changes of
configuration is the organization that keeps a repertoire realizable
(CLAIM-611), and identity over time is carried by the causal
transmission of the relations that maintain it (CLAIM-615). Both are
Proposed and interpretive. Of the part's formal results, one is held: a
history that coheres over an interval can still be terminal, with no
viable continuation (CLAIM-625). One is derived but not yet adopted:
forgetting a hidden mechanism can leave observations that are each
realizable with no common realization (CLAIM-623). The proposal that
synchronization phenomena could serve as a laboratory for these
distinctions is Proposed (CLAIM-616). This part rests on the others and
nothing in them rests on it. Most of its claims belong first to the
record's line on distributed agency.

**Stored work.** The newest part carries the line to inquiry. The owner
asked whether leaving a result where it can be cheaply retrieved is the
same trade as amortizing a computation (QUESTION-095). Storing work is
paid for now against reconstruction later (CLAIM-303). A stabilized
specification is past inquiry stored, which makes some later questions
cheaper to ask and others harder (CLAIM-475, the owner's). On these
rests a thesis the owner endorsed, in a language model's wording: a
stabilized constraint can be stored work that moves a task under a fixed
per-task budget before it has repaid its cost, so amortization becomes a
gain in what can be done, with no added resources (CLAIM-761). It is
held, with two guards. An added constraint under a fixed mechanism
enlarges nothing (CLAIM-582), and persistence is not amortization
(CLAIM-443). It is also qualified: a fall in one party's cost may be
work transferred rather than saved (CLAIM-760). Two further results are
derived but not yet adopted: the economic and the dynamical separation of
time scales come apart (CLAIM-755), and an acquisition can be worth
making for what it does to the cost of later ones (CLAIM-756).

## Its standing

The line's account (SYNTHESIS-043) is Proposed: drafted and offered,
its mapping not yet reviewed by the owner. It was last revised on
2026-11-19, and much has been filed since (see below).

The formal core is held. Most of the separations above are demonstrated
claims in force (Active): feasibility, reachability and reliability;
building, keeping and moving; the two budgets; persistence and
productivity. The hinge (CLAIM-566) and the stored-work thesis
(CLAIM-761) are held as interpretive claims. What is not held is the
general picture the line reaches for: a system as its repertoire
(CLAIM-576) and the historical account of persisting individuals
(CLAIM-611, CLAIM-615) are Proposed, offered on evidence that is
suggestive rather than settling. So are the newer results on cumulative
cost and on budget-reading processes.

Several Proposed entries that other entries rest on are waiting for a
status review. The heaviest are rate differences making structure
(CLAIM-478, with 23 entries resting on it), resource-conditional success
(CLAIM-697, 8), the process repertoire (CLAIM-576, 6) and persistence of
the organization (CLAIM-611, 5).

The results establish separations and possibilities under stated
models. They do not show how often these structures occur in real
organizations.

## What is open

- **When a description is the system's own.** When does a coherent
  family of local observations and constrained interactions correspond
  to an object the system itself can construct or sustain
  (QUESTION-379)? And when does a relational structure suffice to
  individuate it (QUESTION-393)?
- **How the two budgets combine.** What is the structure of
  individuation indexed jointly by an observing and an acting budget
  (QUESTION-374)?
- **Finding nuclei in advance.** When does establishing a small,
  compatible subsystem make global organization more likely, and how
  could that be read from the architecture rather than from outcomes
  (QUESTION-380)? And when does a partial organization help by
  changing later dynamics rather than by a head start (QUESTION-397)?
- **Whether stored retrieval and amortized computation are one trade**
  (QUESTION-095). The stored-work thesis says what stored work does to
  a budget. No entry says the two trades are the same.

## What would move it next

- **Running the assembly studies.** Stochastic and factorial assembly
  scored by the probability of completing (LEAD-116) would separate
  feasibility, early stabilization, routing and success, using the
  designs the line has filed (CASE-219, CASE-220).
- **Probing at rising budgets.** Individuation by probing at rising
  budgets (LEAD-135), and profiles of two organizations matched on
  their ordinary record and compared under nested probes and paired
  budgets (LEAD-246), would test the two-budget account on cases.
- **Comparing where against how much.** Comparing equal-budget
  interventions at different places in an organization's constraint
  structure (LEAD-044) would test the claim that location predicts
  better than amount.
- **Checking the stored-work model.** The model has been run on three
  cases (CASE-326). Extending it to a store that its own use updates
  (LEAD-237), and reading the transaction-cost and planning literature
  it must be compared against (LEAD-263), would test it further.
- **A synthesis review.** It would bring the account up to the line as
  it now stands.

## Where to read more

The line's account is SYNTHESIS-043. Its parts are SYNTHESIS-042
(reaching under resources), SYNTHESIS-040 (budgeted individuation),
SYNTHESIS-045 (assembly and productive nucleation), SYNTHESIS-046
(persisting organized individuals) and SYNTHESIS-106 (stored work and
the cost structure of possibility). The hinge is CLAIM-566. The open
questions are QUESTION-379, QUESTION-393, QUESTION-374,
QUESTION-380, QUESTION-397 and QUESTION-095. The leads are
LEAD-116, LEAD-135, LEAD-246, LEAD-044, LEAD-237 and
LEAD-263.

---

## Workshop notes

### Changes from A's draft

- **SYNTHESIS-106 is a part, not a neighbour** (audit a). SYNTHESIS-043
  integrates it since version 3. Stored work is told as the line's fifth
  part, and "Where to read more" lists it with the other parts.
- **CLAIM-646 marked as Proposed** (audit b), as "derived but not yet
  adopted", with CLAIM-654 and CLAIM-697, which A also presented as
  results without their standing.
- **CLAIM-577 added** (audit c), the last-peak budget rule, which
  SYNTHESIS-042 integrates. Other Active components A dropped are added
  where the argument uses them: CLAIM-586, CLAIM-560, CLAIM-575,
  CLAIM-582, CLAIM-562, CLAIM-590, CLAIM-639, CLAIM-625, CLAIM-303,
  CLAIM-443, CLAIM-760 and TERM-114.
- **CLAIM-585 dropped from this line.** A cited it for the non-convex
  region of sufficient budgets. It is on the readiness line only and no
  part of this account integrates it.
- **CLAIM-611 and CLAIM-615 given as Proposed and interpretive.** A
  called them "a proposed historical account", which is right, but
  stated CLAIM-593 beside them as if it carried the same standing.
  CLAIM-593 is Active and demonstrated.
- **Voice.** CLAIM-761 is the owner's thesis in A's wording (A wrote
  "The owner holds"), and CLAIM-475 is the owner's. CLAIM-566 is from an
  exploratory dialogue with a language model.
- **Open items coded or cut.** "Which resource semantics best describe
  ... particular physical, cognitive and institutional systems" holds no
  entry and is moved to the gaps. QUESTION-095 is added. "What would move
  it next" now cites leads: LEAD-116 for the assembly designs, LEAD-135
  and LEAD-246 for individuation, LEAD-044, LEAD-237 and LEAD-263. A
  cited CASE-269 as an intervention that would separate a generator
  from a head start. It is a field testbed (Proposed) on distributed
  agency, and no part of this account integrates it, so it is cut.
- **Load-bearing list narrowed** to entries the account integrates.
  CLAIM-1104, CLAIM-1132, TERM-131, TERM-158, TERM-185 and CASE-357 are on
  the line but outside the account; see the gaps.

### Gaps for the record

- **The account lags the line.** The line has 233 claims, terms, cases,
  questions, arguments and readings; the account and its parts integrate
  126 of them. The Active entries on the
  line that no part integrates include CLAIM-1010, CLAIM-1040,
  CLAIM-1042, CLAIM-1051, CLAIM-1084, CLAIM-1093, CLAIM-1099,
  CLAIM-1115, CLAIM-1121, CLAIM-1131, CLAIM-1152, CLAIM-1180,
  CLAIM-1190, CLAIM-1192, CLAIM-1193 and CLAIM-1246, and CASE-315,
  CASE-326 and CASE-412. Seven other accounts carry the line and are not
  integrated: SYNTHESIS-107, 109, 112, 122, 123, 124 and 125. The
  account's own defeater ("an in-force component of the realizability
  line that neither a part account nor this account integrates") reaches
  it. Fill: a synthesis review of realizability (synthesis revision, the
  assistant's).
- **Standing misreported in the account's parts.** SYNTHESIS-046 says
  "all claims Proposed", but CLAIM-625 is Active. SYNTHESIS-040 gives
  CLAIM-639 as Proposed, but it is Active. SYNTHESIS-106 gives CLAIM-761
  and CLAIM-760 as Proposed (its own note of 2026-11-24 says so). Fill: a
  dated note on SYNTHESIS-043, or corrections at the same review.
- **Which resource semantics fit which real systems.** A's first open
  item has no QUESTION. Fill, if the owner wants it asked: a QUESTION
  (A's wording, offered).
- **Historical individuation needs separating cases.** A asked for cases
  in which relational resemblance and causal continuation vary
  independently. No LEAD holds this. Fill: a LEAD advancing CLAIM-611
  and CLAIM-615 (the assistant's).
- **LEAD-108 appears done.** CASE-326 runs one cost model on the speed
  bugs, a filed argument and a LEGO bin, which is LEAD-108's task, and
  the lead is still Open. Fill: a status change on LEAD-108 (owner's or
  a backlog sweep).

### For the owner

- The summary reads an account that integrates just over half the line.
  The recommendation is to run a synthesis review of realizability before
  this becomes an EXEC, or to file it now as a reading of the account as
  it stands and supersede it after the review.
- Whether SYNTHESIS-106's stale standing (CLAIM-761, CLAIM-760) is
  corrected at that review or by a note now.
