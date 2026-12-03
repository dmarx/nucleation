---
number: 8
status: Current
formerly:
- EXEC-tmp9bkxx
title: 'Resource-bounded realizability and individuation'
version: 2
date: '2026-12-02'
history:
- version: 2
  date: '2026-12-02'
  note: >-
    Set Current at the owner's word of 2026-12-02: "set the execs
    current". Promoted the same day from the line's workshop summary,
    written from its line view (ADR-162). The text is unchanged.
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

# EXEC-008: Resource-bounded realizability and individuation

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
([QUESTION-373](../questions.d/QUESTION-373.md), the assistant's); when an intervention creates a
capability rather than cheapening one the system had ([QUESTION-392](../questions.d/QUESTION-392.md));
when a relational structure suffices to individuate an object
([QUESTION-393](../questions.d/QUESTION-393.md)); and when a small, internally compatible part makes the
whole organization more likely ([QUESTION-380](../questions.d/QUESTION-380.md)).

## Where it has got to

**The object.** The line's object is a resource-bounded constraint
system: architectures, the configurations and costed processes each
admits, costed changes of architecture and the observations available,
with reachability indexed by a budget ([TERM-114](../terms.d/TERM-114.md)). Resources are not one
budget: a stock, an instantaneous capacity, a rate, a cumulative
expenditure, a reserve and a deadline bound different things
([TERM-105](../terms.d/TERM-105.md)).

**Possible is not reachable, and reachable is not reliable.** That a
target configuration is feasible, that it is reachable from the start,
and that the process reliably reaches it are three properties, each
implied by the next and none implying it ([CLAIM-567](../claims.d/CLAIM-567.md)). Indexing by budget
sharpens this. The sets of demands some affordable configuration meets
grow with the budget and never exceed the unbudgeted set, so a conflict
outside that set is frustrated at every budget and more resource only
relieves scarcity ([CLAIM-586](../claims.d/CLAIM-586.md), illustrated in [CASE-212](../cases.d/CASE-212.md)). The budget that
makes a set of demands jointly satisfiable and the budget that makes a
transition affordable are separate, and neither fixes the other
([CLAIM-560](../claims.d/CLAIM-560.md)). Two systems can agree on every compatibility and differ in
what reaches what ([CLAIM-583](../claims.d/CLAIM-583.md)). An added hard constraint can never enlarge
what is reachable or lower its cost ([CLAIM-582](../claims.d/CLAIM-582.md)), and a motion the
constraints permit need not be one the inputs can drive, cheaply or at
all ([CLAIM-589](../claims.d/CLAIM-589.md)).

**Reaching costs more than holding.** The line's most relied-on result,
another model's proposal checked by the assistant, is that the resource
needed to reach a target need not equal what the target needs to be
held: it is the least, over paths, of the peak along the path, so a
barrier can stand between two configurations that are each cheap to keep
([CLAIM-571](../claims.d/CLAIM-571.md), shown by the construction [CASE-233](../cases.d/CASE-233.md) and argued in [ARG-077](../arguments.d/ARG-077.md)). A
form has separate costs to build, to keep and to move into or out of,
and none fixes another ([CLAIM-569](../claims.d/CLAIM-569.md)). The assistant showed that under
peak costs on reversible moves this threshold is a pseudo-ultrametric, so
configurations reachable from one another within a budget form classes
that nest as the budget grows ([CLAIM-581](../claims.d/CLAIM-581.md)). Processes within a budget
compose only when the budget composed with itself stays within it
([CLAIM-563](../claims.d/CLAIM-563.md)), and how the resource composes fixes the modal logic of
"reachable within budget" ([CLAIM-1439](../claims.d/CLAIM-1439.md), derived but not yet adopted).
Where the resource that pays for crossing barriers also sets them, as
heat does when DNA origami anneals, more of it can make a target harder
to reach ([CLAIM-594](../claims.d/CLAIM-594.md), [CASE-216](../cases.d/CASE-216.md)).

Two consequences reach outside the laboratory. A budget set each period
to the last period's peak spending never rises, so what the organization
can reach shrinks and any transition dearer than holding the present
configuration is lost after one period ([CLAIM-577](../claims.d/CLAIM-577.md), the assistant's).
Redesigning a transition lowers the reserve it needs but rarely removes
it, so reserve and redesign are complementary ([CLAIM-1093](../claims.d/CLAIM-1093.md), [CLAIM-1099](../claims.d/CLAIM-1099.md),
[CLAIM-1180](../claims.d/CLAIM-1180.md)), as two simulations of rescue capacity and regulation show
([CASE-315](../cases.d/CASE-315.md), [CASE-412](../cases.d/CASE-412.md)). These results are shared with the readiness line.

**Diagnosing a failed transition.** A transition can fail in four ways
that call for different remedies: no affordable path, no path in the
configuration space, no input that executes the path, or no reliable
way to follow it ([CLAIM-568](../claims.d/CLAIM-568.md)). Before these stands a failure of
compatibility, and after them a failure of regeneration ([CLAIM-556](../claims.d/CLAIM-556.md)).
Whether a failure of information is a fifth way is open ([QUESTION-404](../questions.d/QUESTION-404.md)).
Telling which obstruction blocks a transition can itself be
computationally hard ([CLAIM-575](../claims.d/CLAIM-575.md)), because complexity belongs to a family
of problems and not to a configuration space ([CLAIM-578](../claims.d/CLAIM-578.md)): two constraint
languages equally hard to satisfy can differ in how hard it is to move
between their solutions ([CLAIM-565](../claims.d/CLAIM-565.md), [CLAIM-607](../claims.d/CLAIM-607.md)). An intervention that
admits a staging architecture creates reachability only where the
original space is disconnected, and otherwise only lowers the bottleneck
([CLAIM-922](../claims.d/CLAIM-922.md), derived but not yet adopted, from the executed study
[CASE-345](../cases.d/CASE-345.md)).

**Telling apart, and turning into one another.** The second half of the
line asks what makes two configurations, or two systems, the same.
Distinctions drawn by a configuration's relations to a family of probes
only grow as the family grows ([CLAIM-574](../claims.d/CLAIM-574.md)). The assistant joined this to
the threshold result: more resource for observing splits what can be
told apart, and more resource for acting merges what can be turned into
one another, so a system's individuation is indexed by a pair of budgets
and runs in opposite directions from outside and inside ([CLAIM-557](../claims.d/CLAIM-557.md)). The
budget pairs at which everything indistinguishable is mutually reachable
form an up-set ([CLAIM-570](../claims.d/CLAIM-570.md)); whether a system's own classes ever match
what an observer can tell apart depends on the order of the observer's
probe costs ([CLAIM-592](../claims.d/CLAIM-592.md)); and where observing and acting share one budget
the affordable splits can be disconnected ([CLAIM-572](../claims.d/CLAIM-572.md)). The choice of
category decides which configurations count as the same ([CLAIM-590](../claims.d/CLAIM-590.md)),
and isomorphism is not persistence in either direction: two separately
made mechanisms can be structurally identical and still two, and one
mechanism can persist while its structure changes ([CLAIM-593](../claims.d/CLAIM-593.md)).

**Becoming and lasting.** That a form assembles, that it persists and
that the system regenerates it are three properties with separate
probabilities ([CLAIM-566](../claims.d/CLAIM-566.md)). For assembly the line's concept is the
productive nucleus, a partial organization that improves the chance,
timing or affordability of forming the target by changing later
transitions, not by its size ([TERM-117](../terms.d/TERM-117.md)). The assistant's DNA-origami
results fill it in. Persistence and productivity in the committor sense
vary independently ([CLAIM-595](../claims.d/CLAIM-595.md)); yields cannot tell a nucleus that
changes the dynamics from one that only gives a head start ([CLAIM-596](../claims.d/CLAIM-596.md));
uniform abundance helps or hurts at each branch according to whether the
competing steps consume ([CLAIM-598](../claims.d/CLAIM-598.md)); and two productive nuclei can
combine into a trap ([CLAIM-599](../claims.d/CLAIM-599.md)). From self-folding sheets, where an
intervention acts predicts success better than how much there is
([CLAIM-562](../claims.d/CLAIM-562.md), empirical). Out of sample, in a kinetic growth model, adding a
correct seed could halve the chance of exact assembly, every
island-based predictor failed, and what worked counted the states open
when each part first bound ([CASE-389](../cases.d/CASE-389.md), [CLAIM-1085](../claims.d/CLAIM-1085.md), [CLAIM-1204](../claims.d/CLAIM-1204.md),
[CLAIM-1205](../claims.d/CLAIM-1205.md)). Whether that means a predictor cannot come from the
constraint architecture alone ([CLAIM-1090](../claims.d/CLAIM-1090.md)), or only that the race reading
fails in systems without coherent wrong branches ([CLAIM-1078](../claims.d/CLAIM-1078.md)), is filed
as two alternatives for the owner. In one organization, a school system,
equal budgets at different places differed threefold ([CLAIM-1160](../claims.d/CLAIM-1160.md)), though
place and kind of instrument vary together there ([CLAIM-1107](../claims.d/CLAIM-1107.md)).

For an organized individual that persists, the line proposes, from an
exchange of 2026-11-06 and 2026-11-07 the owner steered, that what
persists is the organization that keeps its repertoire realizable
([CLAIM-611](../claims.d/CLAIM-611.md)), and that identity over time is carried by the causal
transmission of those relations ([CLAIM-615](../claims.d/CLAIM-615.md)). Whether an outside
maintainer is part of what is transmitted is filed as two readings
([CLAIM-983](../claims.d/CLAIM-983.md), [CLAIM-986](../claims.d/CLAIM-986.md)). Over time, gluing local histories and continuing
them are different properties ([CLAIM-625](../claims.d/CLAIM-625.md)).

**Systems that change their own costs.** The later filings carry the
budget-indexed picture to systems whose own earlier activity changes
what they can later reach. A stabilized constraint can be stored work,
so amortization becomes capability expansion with no added resource
([CLAIM-761](../claims.d/CLAIM-761.md), the owner's thesis in another model's wording); but making an
activity cheaper does not show that work was saved, since it may have
been moved earlier, into upkeep or to others ([CLAIM-760](../claims.d/CLAIM-760.md)). One cost model
prices a cockpit's speed markers, a filed argument and a parts bin with
the same terms ([CLAIM-891](../claims.d/CLAIM-891.md), [CASE-326](../cases.d/CASE-326.md)). A learned system's success is
resource-conditional, so reinforcement learning can make a capability
cheaper without creating it ([CLAIM-697](../claims.d/CLAIM-697.md), the owner's). Learning is an
experience-dependent change in retained organization judged by what it
later costs ([TERM-131](../terms.d/TERM-131.md)), and fixes three frontiers that move separately,
what a learner can do, come to do, and ask ([CLAIM-754](../claims.d/CLAIM-754.md)); an acquisition
can be worth making for what it does to the cost of later ones
([CLAIM-756](../claims.d/CLAIM-756.md)). The newest strand asks which differences could come to
matter to a party within a budget ([TERM-185](../terms.d/TERM-185.md); [CLAIM-1370](../claims.d/CLAIM-1370.md), [CLAIM-1416](../claims.d/CLAIM-1416.md)).

This summary reads these strands as partial answers to [QUESTION-373](../questions.d/QUESTION-373.md):
each is a way the capacity to cross a barrier moves inside the system,
by storing work, by learning or by building the capacities a difference
needs to matter. No relation on the record says so; the reading is the
writer's, offered to the owner as a candidate claim.

## Its standing

Fifty-nine of the line's 143 claims are Active, that is, held. The
formal core filed on 2026-11-05 and reviewed at the status reviews from
2026-11-06 is held almost entire, and almost all of it is demonstrated:
the three properties and the budgeted complexes ([CLAIM-567](../claims.d/CLAIM-567.md), [CLAIM-586](../claims.d/CLAIM-586.md),
[CLAIM-560](../claims.d/CLAIM-560.md), [CLAIM-583](../claims.d/CLAIM-583.md), [CLAIM-582](../claims.d/CLAIM-582.md)), the threshold and its consequences
([CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-569](../claims.d/CLAIM-569.md), [CLAIM-581](../claims.d/CLAIM-581.md), [CLAIM-563](../claims.d/CLAIM-563.md), [CLAIM-577](../claims.d/CLAIM-577.md)), the
complexity results ([CLAIM-575](../claims.d/CLAIM-575.md), [CLAIM-578](../claims.d/CLAIM-578.md), [CLAIM-565](../claims.d/CLAIM-565.md), [CLAIM-607](../claims.d/CLAIM-607.md)), the
individuation results ([CLAIM-574](../claims.d/CLAIM-574.md), [CLAIM-557](../claims.d/CLAIM-557.md), [CLAIM-570](../claims.d/CLAIM-570.md), [CLAIM-592](../claims.d/CLAIM-592.md),
[CLAIM-590](../claims.d/CLAIM-590.md), [CLAIM-593](../claims.d/CLAIM-593.md)) and the nucleation results ([CLAIM-595](../claims.d/CLAIM-595.md), [CLAIM-596](../claims.d/CLAIM-596.md),
[CLAIM-598](../claims.d/CLAIM-598.md), [CLAIM-599](../claims.d/CLAIM-599.md)). [CLAIM-568](../claims.d/CLAIM-568.md), [CLAIM-566](../claims.d/CLAIM-566.md), [CLAIM-556](../claims.d/CLAIM-556.md) and [CLAIM-761](../claims.d/CLAIM-761.md) are
held as interpretive, [CLAIM-562](../claims.d/CLAIM-562.md) as empirical. [TERM-114](../terms.d/TERM-114.md), [TERM-117](../terms.d/TERM-117.md) and
[TERM-105](../terms.d/TERM-105.md) are held.

Twelve Proposed entries are load-bearing, five or more entries resting on
each, counted through the chain of support. They are functionally held
and the first candidates for promotion at the next status review:
- [CLAIM-478](../claims.d/CLAIM-478.md) (twenty-three), the owner's claim that rate differences make
  structure. It was filed for the distributed-agency line, and whether
  Ott and Antonsen's reduction meets its first defeater is filed as two
  alternatives, [CLAIM-1058](../claims.d/CLAIM-1058.md) (not met, the filer's lean) and [CLAIM-1088](../claims.d/CLAIM-1088.md)
  (met within its class), for the owner to choose between.
- [TERM-131](../terms.d/TERM-131.md) (nineteen), learning; a candidate third version waits on the
  owner's ruling.
- [CLAIM-1218](../claims.d/CLAIM-1218.md) (thirteen), the owner's claim that a meme can be a
  nucleation site, filed for the distributed-agency and
  pragmatic-transport lines.
- [CASE-357](../cases.d/CASE-357.md) (ten), the assistant's toy-scale study of a trigger that
  fine-tuning stops expressing without removing.
- [CLAIM-697](../claims.d/CLAIM-697.md) (eight); it uses a term not yet adopted ([TERM-118](../terms.d/TERM-118.md)), and
  nothing else holds it.
- [CLAIM-758](../claims.d/CLAIM-758.md) (eight), overconsolidation, the owner's generalization of
  overfitting.
- [TERM-158](../terms.d/TERM-158.md) (seven), richness, another model's.
- [CLAIM-576](../claims.d/CLAIM-576.md) (six), the general object the realizability syntheses
  proposed, a system as a repertoire of realizable processes. It stays
  Proposed because no comparison on file shows the repertoire doing work
  that a costed configuration space with its moves does not.
- [CLAIM-1104](../claims.d/CLAIM-1104.md) (six), another model's claim that identity stabilization
  and adaptability are not two ends of one scale.
- [CLAIM-611](../claims.d/CLAIM-611.md) (five), that what persists is the organization that keeps a
  repertoire realizable.
- [CLAIM-1132](../claims.d/CLAIM-1132.md) (five), another model's claim that possibility is shaped by
  affordable legibility.
- [TERM-185](../terms.d/TERM-185.md) (five), potential consequentiality.

Twenty-five members are derived but not yet adopted, demonstrated and
Proposed, among them [CLAIM-697](../claims.d/CLAIM-697.md), [CLAIM-1439](../claims.d/CLAIM-1439.md), [CLAIM-922](../claims.d/CLAIM-922.md), [CLAIM-969](../claims.d/CLAIM-969.md),
[CLAIM-968](../claims.d/CLAIM-968.md) and [CLAIM-646](../claims.d/CLAIM-646.md). [CLAIM-611](../claims.d/CLAIM-611.md) and [CLAIM-615](../claims.d/CLAIM-615.md) are Proposed and
interpretive.

## What is open

- **No question is answered.** The line holds 44 open questions and none
  has an answer offered, though several have claims bearing on them.
- **Who supplies the resource** ([QUESTION-373](../questions.d/QUESTION-373.md)), and **creating against
  cheapening** ([QUESTION-392](../questions.d/QUESTION-392.md)).
- **Predicting productive nuclei** from the constraint architecture
  ([QUESTION-380](../questions.d/QUESTION-380.md)), and whether a partial organization changes the dynamics
  or only gives a head start ([QUESTION-397](../questions.d/QUESTION-397.md)), or whether reallocating a
  fixed stock changes which form nucleates ([QUESTION-400](../questions.d/QUESTION-400.md)).
- **Individuation**: the structure of the two-budget family
  ([QUESTION-374](../questions.d/QUESTION-374.md)), when relations suffice ([QUESTION-393](../questions.d/QUESTION-393.md), refined by
  [QUESTION-382](../questions.d/QUESTION-382.md) and [QUESTION-384](../questions.d/QUESTION-384.md)), and when local histories glue
  ([QUESTION-379](../questions.d/QUESTION-379.md), [QUESTION-437](../questions.d/QUESTION-437.md)).
- **Complexity and design**: whether topology detects hard navigation
  ([QUESTION-375](../questions.d/QUESTION-375.md)), what fixes navigation's complexity ([QUESTION-376](../questions.d/QUESTION-376.md)), and
  the design questions the constraint-architecture synthesis left
  ([QUESTION-377](../questions.d/QUESTION-377.md), [QUESTION-378](../questions.d/QUESTION-378.md), [QUESTION-381](../questions.d/QUESTION-381.md), [QUESTION-383](../questions.d/QUESTION-383.md),
  [QUESTION-385](../questions.d/QUESTION-385.md), [QUESTION-387](../questions.d/QUESTION-387.md), [QUESTION-388](../questions.d/QUESTION-388.md), [QUESTION-389](../questions.d/QUESTION-389.md), [QUESTION-390](../questions.d/QUESTION-390.md),
  [QUESTION-391](../questions.d/QUESTION-391.md), [QUESTION-396](../questions.d/QUESTION-396.md)).
- **The geometry of possibility**: whether one modal logic indexed by
  resources, actors and authority states the record's several geometries
  ([QUESTION-546](../questions.d/QUESTION-546.md), the owner's), whether authorization is itself a costed
  transition ([QUESTION-530](../questions.d/QUESTION-530.md)), and how contracts and deferred work enter
  the cost model of stored work ([QUESTION-531](../questions.d/QUESTION-531.md), [QUESTION-543](../questions.d/QUESTION-543.md)).
- **Whether the readings replicate.** Eight questions ask whether the
  origami, DNA-origami and mechanical-network results the line argues
  from have been reproduced independently ([QUESTION-402](../questions.d/QUESTION-402.md), [QUESTION-405](../questions.d/QUESTION-405.md),
  [QUESTION-410](../questions.d/QUESTION-410.md), [QUESTION-419](../questions.d/QUESTION-419.md), [QUESTION-423](../questions.d/QUESTION-423.md), [QUESTION-428](../questions.d/QUESTION-428.md), [QUESTION-445](../questions.d/QUESTION-445.md),
  [QUESTION-447](../questions.d/QUESTION-447.md)).

## What would move it next

- **A status review** of the twelve promotion candidates and the 25
  derived ones, with the owner's choices between [CLAIM-1058](../claims.d/CLAIM-1058.md) and
  [CLAIM-1088](../claims.d/CLAIM-1088.md), [CLAIM-1090](../claims.d/CLAIM-1090.md) and [CLAIM-1078](../claims.d/CLAIM-1078.md), and [CLAIM-983](../claims.d/CLAIM-983.md) and [CLAIM-986](../claims.d/CLAIM-986.md).
- **The comparison [CLAIM-576](../claims.d/CLAIM-576.md) waits on**, and [LEAD-246](../leads.d/LEAD-246.md): profiles of two
  organizations matched on their ordinary behaviour, probed at rising
  observing and acting budgets, to see whether the two-budget account
  tells them apart.
- **Indexing reach by actor and authority** ([LEAD-254](../leads.d/LEAD-254.md)), which would bear
  on [QUESTION-530](../questions.d/QUESTION-530.md) and [QUESTION-546](../questions.d/QUESTION-546.md).
- **Learned systems**: comparing a reinforcement-trained model against its
  base under the training verifier at matched compute ([LEAD-117](../leads.d/LEAD-117.md)), and
  the separating cases for potential consequentiality ([LEAD-285](../leads.d/LEAD-285.md)).
- **Reading** transaction-cost economics against the stored-work model
  ([LEAD-263](../leads.d/LEAD-263.md)), and extending that model to a store its own use updates
  ([LEAD-237](../leads.d/LEAD-237.md)).
- **Closing what was done.** Eleven of the line's leads were carried out
  in November 2026 and are still marked Open.

## Where to read more

The object is [TERM-114](../terms.d/TERM-114.md), with [TERM-105](../terms.d/TERM-105.md) and [TERM-117](../terms.d/TERM-117.md). The core results are
[CLAIM-567](../claims.d/CLAIM-567.md), [CLAIM-586](../claims.d/CLAIM-586.md), [CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-569](../claims.d/CLAIM-569.md), [CLAIM-581](../claims.d/CLAIM-581.md), [CLAIM-568](../claims.d/CLAIM-568.md),
[CLAIM-556](../claims.d/CLAIM-556.md), [CLAIM-574](../claims.d/CLAIM-574.md), [CLAIM-557](../claims.d/CLAIM-557.md) and [CLAIM-593](../claims.d/CLAIM-593.md), with the constructions
[CASE-233](../cases.d/CASE-233.md), [CASE-212](../cases.d/CASE-212.md), [CASE-206](../cases.d/CASE-206.md) and [CASE-216](../cases.d/CASE-216.md). The nucleation results are
[CLAIM-595](../claims.d/CLAIM-595.md) to [CLAIM-599](../claims.d/CLAIM-599.md) and [CASE-389](../cases.d/CASE-389.md). The persistence claims are
[CLAIM-611](../claims.d/CLAIM-611.md) and [CLAIM-615](../claims.d/CLAIM-615.md); the stored-work and learning strands start at
[CLAIM-761](../claims.d/CLAIM-761.md) and [CLAIM-754](../claims.d/CLAIM-754.md). The open questions are [QUESTION-373](../questions.d/QUESTION-373.md),
[QUESTION-392](../questions.d/QUESTION-392.md), [QUESTION-393](../questions.d/QUESTION-393.md), [QUESTION-380](../questions.d/QUESTION-380.md) and [QUESTION-546](../questions.d/QUESTION-546.md).

## Membership

Writing this summary went through every member of the line and asked of
each whether it is about the line's subject, by the line's description
and its questions ([ADR-162](../decisions.d/ADR-162.md), with [ADR-085](../decisions.d/ADR-085.md) deciding the lines an
entry's relations imply).

**Applied.** Twenty-six line additions on 25 members: governing-possibility
on twenty, the entries on regulation and on identity kept through change;
readiness on [TERM-167](../terms.d/TERM-167.md) and [CLAIM-1038](../claims.d/CLAIM-1038.md); learning-and-inquiry on
[CLAIM-1197](../claims.d/CLAIM-1197.md), [CLAIM-1130](../claims.d/CLAIM-1130.md) and [ARG-227](../arguments.d/ARG-227.md); and self-correction on [CLAIM-724](../claims.d/CLAIM-724.md).
The 22 on Proposed entries are in dmarx/nucleation#918, the four on held
entries ([CLAIM-1152](../claims.d/CLAIM-1152.md), [CLAIM-1051](../claims.d/CLAIM-1051.md), [CLAIM-1010](../claims.d/CLAIM-1010.md), [CLAIM-1040](../claims.d/CLAIM-1040.md)) in
dmarx/nucleation#920. Four links are in [#918](https://github.com/dmarx/nucleation/issues/918): [CLAIM-966](../claims.d/CLAIM-966.md) complements
[CLAIM-697](../claims.d/CLAIM-697.md), [CLAIM-1265](../claims.d/CLAIM-1265.md) bears on [QUESTION-530](../questions.d/QUESTION-530.md), [CLAIM-1557](../claims.d/CLAIM-1557.md) bears on
[QUESTION-543](../questions.d/QUESTION-543.md), and [LEAD-254](../leads.d/LEAD-254.md) advances [QUESTION-530](../questions.d/QUESTION-530.md).

**Waiting on the owner.**
- *Drops, still proposed* (each member keeps another line):
  - [CLAIM-1131](../claims.d/CLAIM-1131.md), [CLAIM-1201](../claims.d/CLAIM-1201.md), [CLAIM-1108](../claims.d/CLAIM-1108.md) and [QUESTION-522](../questions.d/QUESTION-522.md), to
    governing-possibility and off this line: what a regulation is and
    when one is optimal, and how an organization revises its
    classification of signal against noise, say nothing of what a bounded
    system can realize or tell apart. [CLAIM-1131](../claims.d/CLAIM-1131.md) is held.
  - [CLAIM-909](../claims.d/CLAIM-909.md), off this line: matched constructions setting
    contractualism against rightful power, with no bound in them.

  A sixth drop, [CLAIM-1036](../claims.d/CLAIM-1036.md)'s, was withdrawn under [ADR-085](../decisions.d/ADR-085.md).
- *Support judgements:* one. [CLAIM-596](../claims.d/CLAIM-596.md) calls itself a partial answer to
  [QUESTION-397](../questions.d/QUESTION-397.md) but only bears on it; whether it `answers` it is the
  owner's call.

**Proposed for a line that does not yet exist:** none.
