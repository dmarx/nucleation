---
number: 22
status: Current
formerly:
- EXEC-tmpwwlgh
title: 'Readiness and slack'
short_label: "Readiness and slack"
version: 3
date: '2026-12-02'
history:
- version: 2
  date: '2026-12-02'
  note: status
- version: 3
  date: '2026-12-21'
  note: >-
    "Its standing" became "Where it is weak" (the decision making the
    summary say where its line is weak); wording the promotion review of
    2026-12-07 had made false is corrected: the status review asked for in
    what would move it next no longer names CLAIM-922 and CLAIM-1259 or
    four leads, three of which are Done, and points at the new section.
tags:
- operations-research
- society-and-governance
- mathematics
line:
- readiness
bears_on:
- QUESTION-386
- QUESTION-395
- QUESTION-394
- QUESTION-392
- QUESTION-404
---
<!-- pattern-ok-file: retired-citations ARG-053, CLAIM-584, CASE-201, CLAIM-1195, CLAIM-1378, CLAIM-1541, CASE-203, CLAIM-1576, CLAIM-1577, CLAIM-1578, CLAIM-1050, CLAIM-1534, CLAIM-1523, CASE-205, CASE-432, TERM-242 — Proposed, except ARG-053 (Rejected, the argument the line rejects); the entries the summary reports, names where its line is weak, or names in its membership proposals -->

# EXEC-022: Readiness and slack

## The question

Some capacities earn their keep only in rare circumstances: a heavy
rescue squad, a fallback service, the ability to reorganize. Ordinary
operation seldom calls on them, so ordinary records show them idle. The
line asks what it takes to keep such a capacity, to reach it when it is
needed, and to pay for it, and why the usual ways of budgeting lose it.
Its working questions are two. Under what funding and incentive rules
does allocating resources by observed activity cause an organization to
lose capabilities whose value lies in rare circumstances ([QUESTION-386](../questions.d/QUESTION-386.md))?
And what evidence can tell a warranted reserve from wasteful redundancy
when ordinary operation seldom exercises it, and how is that weighed
against its cost ([QUESTION-395](../questions.d/QUESTION-395.md))?

## Where it has got to

**What readiness is.** The line starts by saying what is being kept.
Scenario-conditioned readiness ([TERM-115](../terms.d/TERM-115.md)) is the probability that an
organization, under the policy it actually follows, delivers an effective
response to a specified contingency within its deadline. The contingency
is imposed, not waited for, so an organization that has never met it
still has a readiness for it, and a record of what was done does not
measure it. It is a family of values, one per contingency, not a single
score. Where a response needs several complementary capacities, crew,
proficiency, equipment and timely assembly, the value of keeping one
depends on the others, so how much a resource is used need not track how
ready the organization is ([CLAIM-587](../claims.d/CLAIM-587.md)). Records kept of each capacity
bound readiness and do not identify it: they can refute a required
readiness through the weakest capacity, but certify it only when the
shortfalls together fit within its margin ([CLAIM-632](../claims.d/CLAIM-632.md)).

**Why low use is not evidence of waste.** The inference from "kept at a
cost, seldom or never used" to "wasteful" is on the record as an argument
the record rejects ([ARG-053](../arguments.d/ARG-053.md)); its conclusion is filed only so the
rejection has something to name ([CLAIM-584](../claims.d/CLAIM-584.md)). Two results undercut it.
Sending a specialized resource early, on a provisional commitment
([TERM-109](../terms.d/TERM-109.md)) that can be released, can minimize expected loss even when it
is more likely to be cancelled than used, so a cancellation rate alone
cannot identify waste ([CLAIM-561](../claims.d/CLAIM-561.md)); and dispatching and then cancelling can
each be optimal on what was known when each was done ([CLAIM-559](../claims.d/CLAIM-559.md)).

**Reaching costs more than holding.** The line's root, and the entry most
of the rest rests on (seventy-five entries, counted through the chain), is a result about transitions
([CLAIM-571](../claims.d/CLAIM-571.md)). For one resource that must be held at every moment, the
threshold for reaching a configuration is the least, over the admissible
paths to it, of the peak requirement along the path, and it is infinite
when no path exists. So it can exceed what holding either end costs. In
the worked case two configurations each cost 0.7 to hold and every path
between them passes 1.3; at a budget of 1.0 each is feasible and neither
can reach the other ([CASE-233](../cases.d/CASE-233.md), argued in [ARG-077](../arguments.d/ARG-077.md)). The gap, 0.6 there, is
the transition's reconfiguration slack ([TERM-106](../terms.d/TERM-106.md)). Around this root the
line holds that a form has separate costs to build, keep and move into,
so a capability can be cheap to keep and costly to acquire ([CLAIM-569](../claims.d/CLAIM-569.md));
that feasible, reachable and reliably reached are three properties
([CLAIM-567](../claims.d/CLAIM-567.md)); that a transition can fail in four ways with different
remedies ([CLAIM-568](../claims.d/CLAIM-568.md)), with a failure of compatibility before them and of
regeneration after ([CLAIM-556](../claims.d/CLAIM-556.md)); that the threshold is stable under error
in estimating costs ([CLAIM-580](../claims.d/CLAIM-580.md)); that with several resources no weighted
total describes which budgets suffice ([CLAIM-585](../claims.d/CLAIM-585.md)); and that slack counts
only where it can be applied at the bottleneck ([CLAIM-579](../claims.d/CLAIM-579.md)).

**Budget rules that remove options no one chose to give up.** This is
where the two halves meet. A budget set each period to the last period's
peak spending never rises, and an organization that only holds its
configuration loses, after one period, every transition that needs
slack, without anyone deciding so and with no sign in routine output;
only money from outside restores it ([CLAIM-577](../claims.d/CLAIM-577.md)). A rule that carries
unspent funds over keeps the same transition ([CASE-200](../cases.d/CASE-200.md)). Cutting
resources toward what the present configuration needs is a special case:
it leaves the organization as able to hold where it is and strictly less
able to move ([CLAIM-679](../claims.d/CLAIM-679.md)).

The same rule explains how rare capabilities go. Under it a capability
stays funded exactly as long as every period occupies capacity at its
cost, and anything that mobilizes it counts: a use, a drill, a false
alarm, a cancelled dispatch ([CLAIM-878](../claims.d/CLAIM-878.md)). In a simulated heavy-rescue
squad, sent only on confirmation it was lost in every run, by a median of
the third month; sent provisionally to every report, in a fifth of runs
within nine years; drilled monthly, never ([CASE-315](../cases.d/CASE-315.md)). Where competence
decays without funded maintenance and the budget follows observed use,
there is a state from which the capability is never used or funded again,
and the chance of reaching it rises as occasions grow rarer, whatever is
paid per use; maintenance funded apart from use has no such state
([CLAIM-921](../claims.d/CLAIM-921.md), run in [CASE-343](../cases.d/CASE-343.md) with invented rates). Funding and skill are
separate conditions: in the rescue model, full carry-over kept the squad
funded, but without drills the share of needs it met fell from 0.92 to
0.59 ([QUESTION-386](../questions.d/QUESTION-386.md), note of 2026-11-22). What keeps skill is practice
outside operation ([CLAIM-558](../claims.d/CLAIM-558.md)), and outside supply that does the work an
organization learns from lowers the capacity it keeps ([CLAIM-602](../claims.d/CLAIM-602.md)).

**Reserve or redesign.** The newest part asks whether lowering the
barrier can replace holding the reserve. A language model's proposal in
an exchange of 2026-11-23 set the two side by side as routes to readiness
([CLAIM-1093](../claims.d/CLAIM-1093.md)). The assistant's objection shows that under the peak rule a
redesigned route is lost like the original unless its threshold is no
more than the cost of holding, so redesign lowers the reserve a
transition needs and replaces it only where no slack is left ([CLAIM-1099](../claims.d/CLAIM-1099.md));
the proposal has since conceded the point. A reserve keeps every
transition below its level while a redesign helps only its own, so a
reserve allowed to shrink after a redesign loses the others ([CLAIM-1180](../claims.d/CLAIM-1180.md)).
A model of regulation under six budget regimes shows all of this at once:
identical output until a contingency arrives, and readiness at a six-
period deadline ranging from 0.147 to 0.894 ([CASE-412](../cases.d/CASE-412.md)). Admitting a
staging architecture creates reachability where the home space is
disconnected and only cheapens it where it is connected ([CLAIM-922](../claims.d/CLAIM-922.md)).

## Where it is weak

- **Its most relied-on readings beyond budgets are interpretive.** The
  readings of cognitive load theory, intrinsic load as a least-peak
  threshold ([CLAIM-1360](../claims.d/CLAIM-1360.md), twenty entries resting on it through the chain)
  and germane load as stored work ([CLAIM-1450](../claims.d/CLAIM-1450.md), seventeen), carry the
  demonstrated root ([CLAIM-571](../claims.d/CLAIM-571.md)) to cognition by argument, and the second
  takes the expertise reversal literature from the assistant's memory,
  unregistered. Overconsolidation ([CLAIM-758](../claims.d/CLAIM-758.md), ten) is interpretive too.
  The experiment [CLAIM-1360](../claims.d/CLAIM-1360.md)'s defeater names, a task reordered to lower
  its peak with its total work fixed, would test the first.
- **The funding loop is demonstrated only in models with invented
  rates.** The budget results ([CLAIM-878](../claims.d/CLAIM-878.md), [CLAIM-921](../claims.d/CLAIM-921.md)) are demonstrated
  within simulations ([CASE-315](../cases.d/CASE-315.md), [CASE-343](../cases.d/CASE-343.md)) whose rates are the
  assistant's invention, and no organizational history shows the loop
  ([QUESTION-386](../questions.d/QUESTION-386.md)). That rarer capabilities are lost sooner ([CLAIM-1259](../claims.d/CLAIM-1259.md)) is
  interpretive: observed at one horizon and five rarities, with only a
  lower bound derived. A derivation of the ordering or a sweep of
  [CASE-343](../cases.d/CASE-343.md)'s model, and the organizational-history route [LEAD-036](../leads.d/LEAD-036.md) left
  undone, would strengthen it.
- **Nothing yet identifies readiness.** Records kept of each capacity
  bound it ([CLAIM-632](../claims.d/CLAIM-632.md)), but no observation tells a warranted reserve from
  waste ([QUESTION-395](../questions.d/QUESTION-395.md)). A model of the query-induced trap against
  independent stress tests ([LEAD-218](../leads.d/LEAD-218.md)), and populations matched on
  present outcomes under a common disturbance ([LEAD-283](../leads.d/LEAD-283.md)), would give the
  line its first identifying evidence.
- **The account of failed transitions is interpretive and may be
  incomplete.** The four obstructions ([CLAIM-568](../claims.d/CLAIM-568.md)), the failures of
  compatibility and regeneration around them ([CLAIM-556](../claims.d/CLAIM-556.md)) and slack
  counting only at the bottleneck ([CLAIM-579](../claims.d/CLAIM-579.md)) are argued from the root,
  not derived from it, and whether a failure of information is a fifth
  is open ([QUESTION-404](../questions.d/QUESTION-404.md)). A derivation, or a set of cases each failure
  sorts into, would strengthen it.
- **The skill-decay premise rests on one meta-analysis.** That practice
  keeps rare skills ([CLAIM-558](../claims.d/CLAIM-558.md)) takes its decay rates from one source
  ([THEORY-1424](../theory.d/THEORY-1424.md)), which no independent study has yet checked
  ([QUESTION-433](../questions.d/QUESTION-433.md)). Reading for that check ([LEAD-124](../leads.d/LEAD-124.md)) would settle it.
- **The mechanism's reach beyond the spine is interpretive.** Quiet
  compensation read as adequacy ([CLAIM-700](../claims.d/CLAIM-700.md)), reactive work consuming the
  capacity to transform ([CLAIM-1288](../claims.d/CLAIM-1288.md)), over-reliable providers ([CLAIM-1256](../claims.d/CLAIM-1256.md)),
  the fallback that lets a party refuse ([CLAIM-1221](../claims.d/CLAIM-1221.md)), the routine-query
  trap ([CLAIM-1054](../claims.d/CLAIM-1054.md), [CLAIM-1003](../claims.d/CLAIM-1003.md)), and persisted perspectives as nucleation
  sites ([CLAIM-1004](../claims.d/CLAIM-1004.md), six) with maintained nuclei ([CLAIM-1148](../claims.d/CLAIM-1148.md), five) carry
  the budget results to other settings by argument alone. A documented
  case in any one of them would test the transfer.
- **It leans on one entry the record does not yet hold.** Developmental
  preconditioning ([TERM-242](../terms.d/TERM-242.md)) has five entries resting on it; a status
  review would settle whether the record holds it.
- **A lead carried out waits on a ruling:** the simulator's redesign arm
  ([LEAD-226](../leads.d/LEAD-226.md)), run as [CASE-412](../cases.d/CASE-412.md) and [CASE-397](../cases.d/CASE-397.md).

## What is open

- **Telling a reserve from waste** ([QUESTION-395](../questions.d/QUESTION-395.md)). Per-capacity records
  are settled ([QUESTION-498](../questions.d/QUESTION-498.md)). The weighing has a model answer, a
  break-even in the contingency's probability times its loss; the
  identification has none, and the same study found readiness seen in
  operation differs from readiness under an imposed contingency.
- **The funding loop outside a model** ([QUESTION-386](../questions.d/QUESTION-386.md)). It is shown in
  simulation with invented rates, not in an organizational history.
- **When to commit provisionally** ([QUESTION-394](../questions.d/QUESTION-394.md)): how the threshold moves
  with congestion, geography, substitutes and assessment accuracy.
- **Creating a capability or cheapening one** ([QUESTION-392](../questions.d/QUESTION-392.md)), for a
  system whose space of configurations is not given in advance.
- **A fifth obstruction** ([QUESTION-404](../questions.d/QUESTION-404.md)): whether not knowing which state
  one is in is its own way for a transition to fail.
- **Demands no specification names**: against what an organization is
  scored for them ([QUESTION-523](../questions.d/QUESTION-523.md), [CASE-397](../cases.d/CASE-397.md)), and what standard tells
  destructive lock-in ([TERM-164](../terms.d/TERM-164.md)) from productive specialization
  ([QUESTION-526](../questions.d/QUESTION-526.md)).

## What would move it next

- **Evidence that identifies readiness.** A model of the query-induced
  trap against independent stress tests ([LEAD-218](../leads.d/LEAD-218.md)); populations matched
  on present outcomes compared under a common disturbance ([LEAD-283](../leads.d/LEAD-283.md)); and
  the organizational-history route [LEAD-036](../leads.d/LEAD-036.md) left undone.
- **A richer simulator.** Two capacity resources, cumulative costs and
  contingencies with different deadlines, testing whether a drill still
  holds the budget as a reserve does ([LEAD-230](../leads.d/LEAD-230.md)); and the policy sweep
  [QUESTION-394](../questions.d/QUESTION-394.md) asks for, which [LEAD-080](../leads.d/LEAD-080.md) did not run.
- **Reading.** An independent check of the skill-decay rates practice
  is meant to offset ([QUESTION-433](../questions.d/QUESTION-433.md), [LEAD-124](../leads.d/LEAD-124.md)).
- **A status review** of the load-bearing Proposed entry, and the
  owner's ruling on the lead carried out, both under "Where it is weak".

## Where to read more

The questions are [QUESTION-386](../questions.d/QUESTION-386.md), [QUESTION-395](../questions.d/QUESTION-395.md), [QUESTION-394](../questions.d/QUESTION-394.md), [QUESTION-392](../questions.d/QUESTION-392.md)
and [QUESTION-404](../questions.d/QUESTION-404.md). The root is [CLAIM-571](../claims.d/CLAIM-571.md); the budget rules [CLAIM-577](../claims.d/CLAIM-577.md),
[CLAIM-878](../claims.d/CLAIM-878.md) and [CLAIM-921](../claims.d/CLAIM-921.md); the redesign results [CLAIM-1099](../claims.d/CLAIM-1099.md) and [CLAIM-1180](../claims.d/CLAIM-1180.md).
The executed studies are [CASE-315](../cases.d/CASE-315.md), [CASE-343](../cases.d/CASE-343.md), [CASE-345](../cases.d/CASE-345.md) and [CASE-412](../cases.d/CASE-412.md). The
leads are [LEAD-218](../leads.d/LEAD-218.md), [LEAD-230](../leads.d/LEAD-230.md), [LEAD-283](../leads.d/LEAD-283.md) and [LEAD-124](../leads.d/LEAD-124.md). The line's chains of support are on the site's argument view
(https://dmarx.github.io/nucleation/#/graph/argument).

## Membership

Writing this summary went through every member of the line and asked of
each whether it is about the line's subject, by the line's description
and its questions ([ADR-162](../decisions.d/ADR-162.md), with [ADR-085](../decisions.d/ADR-085.md) deciding the lines an
entry's relations imply).

**Applied.** Eight line additions, in dmarx/nucleation#918:
governing-possibility on [CLAIM-1177](../claims.d/CLAIM-1177.md), [LEAD-256](../leads.d/LEAD-256.md), [LEAD-267](../leads.d/LEAD-267.md), [CLAIM-1060](../claims.d/CLAIM-1060.md),
[ARG-238](../arguments.d/ARG-238.md), [CLAIM-1137](../claims.d/CLAIM-1137.md) and [QUESTION-528](../questions.d/QUESTION-528.md), which concern readiness under
matched present performance and governance across time; and
realizability on [CASE-201](../cases.d/CASE-201.md). Nine links: seven on Proposed entries in [#918](https://github.com/dmarx/nucleation/issues/918)
([CLAIM-1195](../claims.d/CLAIM-1195.md) complements [CLAIM-921](../claims.d/CLAIM-921.md), [CLAIM-1561](../claims.d/CLAIM-1561.md) complements [CLAIM-569](../claims.d/CLAIM-569.md),
[CLAIM-1378](../claims.d/CLAIM-1378.md) complements [CLAIM-577](../claims.d/CLAIM-577.md), [CLAIM-1541](../claims.d/CLAIM-1541.md) bears on [QUESTION-386](../questions.d/QUESTION-386.md),
[CASE-203](../cases.d/CASE-203.md) bears on [QUESTION-395](../questions.d/QUESTION-395.md), [CASE-211](../cases.d/CASE-211.md) illustrates [CLAIM-571](../claims.d/CLAIM-571.md), [LEAD-279](../leads.d/LEAD-279.md)
advances [QUESTION-523](../questions.d/QUESTION-523.md)), and two on held entries in dmarx/nucleation#920
([CLAIM-1114](../claims.d/CLAIM-1114.md) complements [CLAIM-922](../claims.d/CLAIM-922.md), [CLAIM-1246](../claims.d/CLAIM-1246.md) complements [CLAIM-679](../claims.d/CLAIM-679.md)).

**Waiting on the owner.**
- *Drops, still proposed*, sixteen members, each keeping another line,
  and none about keeping, reaching or paying for capacities valued in
  rare circumstances:
  - what intelligence is: [QUESTION-558](../questions.d/QUESTION-558.md), [CLAIM-1576](../claims.d/CLAIM-1576.md), [CLAIM-1577](../claims.d/CLAIM-1577.md),
    [CLAIM-1578](../claims.d/CLAIM-1578.md), [CLAIM-1580](../claims.d/CLAIM-1580.md) (held) and [LEAD-335](../leads.d/LEAD-335.md);
  - the query–target game's form: [QUESTION-524](../questions.d/QUESTION-524.md);
  - standards that co-adapt with the responses they judge, to
    governing-possibility first: [CLAIM-1087](../claims.d/CLAIM-1087.md), [CLAIM-1053](../claims.d/CLAIM-1053.md), [CLAIM-1050](../claims.d/CLAIM-1050.md) and
    [CLAIM-1188](../claims.d/CLAIM-1188.md);
  - review throughput and the scarcity of curation: [CLAIM-1534](../claims.d/CLAIM-1534.md) and
    [CLAIM-1523](../claims.d/CLAIM-1523.md);
  - governance falling behind what it governs, a race of rates:
    [CLAIM-1355](../claims.d/CLAIM-1355.md);
  - the dimension of what actuation commands: [CASE-205](../cases.d/CASE-205.md);
  - a fishery's overcapacity and dependence: [CASE-432](../cases.d/CASE-432.md).

  Three more drops, of [CLAIM-1004](../claims.d/CLAIM-1004.md), [CLAIM-1012](../claims.d/CLAIM-1012.md) and [CLAIM-1031](../claims.d/CLAIM-1031.md), were
  withdrawn under [ADR-085](../decisions.d/ADR-085.md).
- *Support judgements:* none was proposed.

**Proposed for a line that does not yet exist:** none.
