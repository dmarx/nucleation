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
<!-- inactive-ok-file: CLAIM-1439 CLAIM-922 CASE-345 CASE-389 CLAIM-1085 CLAIM-1204 CLAIM-1205 CLAIM-1090 CLAIM-1078 CLAIM-1160 CLAIM-1107 CLAIM-611 CLAIM-615 CLAIM-983 CLAIM-986 CLAIM-891 CLAIM-697 TERM-131 CLAIM-754 CLAIM-756 TERM-185 CLAIM-1370 CLAIM-1416 CLAIM-478 CLAIM-1058 CLAIM-1088 CLAIM-1218 CASE-357 TERM-118 CLAIM-758 TERM-158 CLAIM-576 CLAIM-1104 CLAIM-1132 CLAIM-969 CLAIM-968 CLAIM-646 TERM-167 CLAIM-1038 CLAIM-1197 CLAIM-1130 ARG-227 CLAIM-724 CLAIM-966 CLAIM-1265 CLAIM-1557 CLAIM-1201 CLAIM-1108 CLAIM-909 CLAIM-1036 — Proposed; the claims, terms, cases and arguments the summary reports, counts as promotion candidates, or names in its membership proposals -->

# EXEC-tmp9bkxx: Resource-bounded realizability and individuation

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

Fifty-nine of the line's 143 claims are Active, that is, held. The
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

Twelve Proposed entries are load-bearing, five or more entries resting on
each, counted through the chain of support. They are functionally held
and the first candidates for promotion at the next status review:
- CLAIM-478 (twenty-three), the owner's claim that rate differences make
  structure. It was filed for the distributed-agency line, and whether
  Ott and Antonsen's reduction meets its first defeater is filed as two
  alternatives, CLAIM-1058 (not met, the filer's lean) and CLAIM-1088
  (met within its class), for the owner to choose between.
- TERM-131 (nineteen), learning; a candidate third version waits on the
  owner's ruling.
- CLAIM-1218 (thirteen), the owner's claim that a meme can be a
  nucleation site, filed for the distributed-agency and
  pragmatic-transport lines.
- CASE-357 (ten), the assistant's toy-scale study of a trigger that
  fine-tuning stops expressing without removing.
- CLAIM-697 (eight); it uses a term not yet adopted (TERM-118), and
  nothing else holds it.
- CLAIM-758 (eight), overconsolidation, the owner's generalization of
  overfitting.
- TERM-158 (seven), richness, another model's.
- CLAIM-576 (six), the general object the realizability syntheses
  proposed, a system as a repertoire of realizable processes. It stays
  Proposed because no comparison on file shows the repertoire doing work
  that a costed configuration space with its moves does not.
- CLAIM-1104 (six), another model's claim that identity stabilization
  and adaptability are not two ends of one scale.
- CLAIM-611 (five), that what persists is the organization that keeps a
  repertoire realizable.
- CLAIM-1132 (five), another model's claim that possibility is shaped by
  affordable legibility.
- TERM-185 (five), potential consequentiality.

Twenty-five members are derived but not yet adopted, demonstrated and
Proposed, among them CLAIM-697, CLAIM-1439, CLAIM-922, CLAIM-969,
CLAIM-968 and CLAIM-646. CLAIM-611 and CLAIM-615 are Proposed and
interpretive.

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

## Membership

Writing this summary went through every member of the line and asked of
each whether it is about the line's subject, by the line's description
and its questions (ADR-tmprvith, with ADR-085 deciding the lines an
entry's relations imply).

**Applied.** Twenty-six line additions on 25 members: governing-possibility
on twenty, the entries on regulation and on identity kept through change;
readiness on TERM-167 and CLAIM-1038; learning-and-inquiry on
CLAIM-1197, CLAIM-1130 and ARG-227; and self-correction on CLAIM-724.
The 22 on Proposed entries are in dmarx/nucleation#918, the four on held
entries (CLAIM-1152, CLAIM-1051, CLAIM-1010, CLAIM-1040) in
dmarx/nucleation#920. Four links are in #918: CLAIM-966 complements
CLAIM-697, CLAIM-1265 bears on QUESTION-530, CLAIM-1557 bears on
QUESTION-543, and LEAD-254 advances QUESTION-530.

**Waiting on the owner.**
- *Drops, still proposed* (each member keeps another line):
  - CLAIM-1131, CLAIM-1201, CLAIM-1108 and QUESTION-522, to
    governing-possibility and off this line: what a regulation is and
    when one is optimal, and how an organization revises its
    classification of signal against noise, say nothing of what a bounded
    system can realize or tell apart. CLAIM-1131 is held.
  - CLAIM-909, off this line: matched constructions setting
    contractualism against rightful power, with no bound in them.

  A sixth drop, CLAIM-1036's, was withdrawn under ADR-085.
- *Support judgements:* one. CLAIM-596 calls itself a partial answer to
  QUESTION-397 but only bears on it; whether it `answers` it is the
  owner's call.

**Proposed for a line that does not yet exist:** none.
