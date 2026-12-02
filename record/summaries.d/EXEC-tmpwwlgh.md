---
status: Proposed
title: 'Readiness and slack'
date: '2026-12-02'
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
<!-- inactive-ok-file: ARG-053 CLAIM-584 CASE-200 CLAIM-922 CLAIM-1259 CLAIM-1360 CLAIM-1450 TERM-108 CLAIM-758 CLAIM-1004 CLAIM-1087 CLAIM-1148 CASE-424 CLAIM-700 CLAIM-1288 CLAIM-1256 CLAIM-1221 CLAIM-1054 CLAIM-1003 QUESTION-498 TERM-164 CASE-345 CLAIM-1177 CLAIM-1060 ARG-238 CLAIM-1137 CASE-201 CLAIM-1195 CLAIM-1561 CLAIM-1378 CLAIM-1541 CASE-203 CASE-211 CLAIM-1576 CLAIM-1577 CLAIM-1578 CLAIM-1053 CLAIM-1050 CLAIM-1188 CLAIM-1534 CLAIM-1523 CLAIM-1355 CASE-205 CASE-432 CLAIM-1012 CLAIM-1031 — Proposed, except ARG-053 (Rejected, the argument the line rejects) and QUESTION-498 (Answered); the entries the summary reports, counts as promotion candidates, or names in its membership proposals -->

# EXEC-tmpwwlgh: Readiness and slack

## The question

Some capacities earn their keep only in rare circumstances: a heavy
rescue squad, a fallback service, the ability to reorganize. Ordinary
operation seldom calls on them, so ordinary records show them idle. The
line asks what it takes to keep such a capacity, to reach it when it is
needed, and to pay for it, and why the usual ways of budgeting lose it.
Its working questions are two. Under what funding and incentive rules
does allocating resources by observed activity cause an organization to
lose capabilities whose value lies in rare circumstances (QUESTION-386)?
And what evidence can tell a warranted reserve from wasteful redundancy
when ordinary operation seldom exercises it, and how is that weighed
against its cost (QUESTION-395)?

## Where it has got to

**What readiness is.** The line starts by saying what is being kept.
Scenario-conditioned readiness (TERM-115) is the probability that an
organization, under the policy it actually follows, delivers an effective
response to a specified contingency within its deadline. The contingency
is imposed, not waited for, so an organization that has never met it
still has a readiness for it, and a record of what was done does not
measure it. It is a family of values, one per contingency, not a single
score. Where a response needs several complementary capacities, crew,
proficiency, equipment and timely assembly, the value of keeping one
depends on the others, so how much a resource is used need not track how
ready the organization is (CLAIM-587). Records kept of each capacity
bound readiness and do not identify it: they can refute a required
readiness through the weakest capacity, but certify it only when the
shortfalls together fit within its margin (CLAIM-632).

**Why low use is not evidence of waste.** The inference from "kept at a
cost, seldom or never used" to "wasteful" is on the record as an argument
the record rejects (ARG-053); its conclusion is filed only so the
rejection has something to name (CLAIM-584). Two results undercut it.
Sending a specialized resource early, on a provisional commitment
(TERM-109) that can be released, can minimize expected loss even when it
is more likely to be cancelled than used, so a cancellation rate alone
cannot identify waste (CLAIM-561); and dispatching and then cancelling can
each be optimal on what was known when each was done (CLAIM-559).

**Reaching costs more than holding.** The line's root, and the entry most
of the rest rests on (seventy-five entries, counted through the chain), is a result about transitions
(CLAIM-571). For one resource that must be held at every moment, the
threshold for reaching a configuration is the least, over the admissible
paths to it, of the peak requirement along the path, and it is infinite
when no path exists. So it can exceed what holding either end costs. In
the worked case two configurations each cost 0.7 to hold and every path
between them passes 1.3; at a budget of 1.0 each is feasible and neither
can reach the other (CASE-233, argued in ARG-077). The gap, 0.6 there, is
the transition's reconfiguration slack (TERM-106). Around this root the
line holds that a form has separate costs to build, keep and move into,
so a capability can be cheap to keep and costly to acquire (CLAIM-569);
that feasible, reachable and reliably reached are three properties
(CLAIM-567); that a transition can fail in four ways with different
remedies (CLAIM-568), with a failure of compatibility before them and of
regeneration after (CLAIM-556); that the threshold is stable under error
in estimating costs (CLAIM-580); that with several resources no weighted
total describes which budgets suffice (CLAIM-585); and that slack counts
only where it can be applied at the bottleneck (CLAIM-579).

**Budget rules that remove options no one chose to give up.** This is
where the two halves meet. A budget set each period to the last period's
peak spending never rises, and an organization that only holds its
configuration loses, after one period, every transition that needs
slack, without anyone deciding so and with no sign in routine output;
only money from outside restores it (CLAIM-577). A rule that carries
unspent funds over keeps the same transition (CASE-200). Cutting
resources toward what the present configuration needs is a special case:
it leaves the organization as able to hold where it is and strictly less
able to move (CLAIM-679).

The same rule explains how rare capabilities go. Under it a capability
stays funded exactly as long as every period occupies capacity at its
cost, and anything that mobilizes it counts: a use, a drill, a false
alarm, a cancelled dispatch (CLAIM-878). In a simulated heavy-rescue
squad, sent only on confirmation it was lost in every run, by a median of
the third month; sent provisionally to every report, in a fifth of runs
within nine years; drilled monthly, never (CASE-315). Where competence
decays without funded maintenance and the budget follows observed use,
there is a state from which the capability is never used or funded again,
and the chance of reaching it rises as occasions grow rarer, whatever is
paid per use; maintenance funded apart from use has no such state
(CLAIM-921, run in CASE-343 with invented rates). Funding and skill are
separate conditions: in the rescue model, full carry-over kept the squad
funded, but without drills the share of needs it met fell from 0.92 to
0.59 (QUESTION-386, note of 2026-11-22). What keeps skill is practice
outside operation (CLAIM-558), and outside supply that does the work an
organization learns from lowers the capacity it keeps (CLAIM-602).

**Reserve or redesign.** The newest part asks whether lowering the
barrier can replace holding the reserve. A language model's proposal in
an exchange of 2026-11-23 set the two side by side as routes to readiness
(CLAIM-1093). The assistant's objection shows that under the peak rule a
redesigned route is lost like the original unless its threshold is no
more than the cost of holding, so redesign lowers the reserve a
transition needs and replaces it only where no slack is left (CLAIM-1099);
the proposal has since conceded the point. A reserve keeps every
transition below its level while a redesign helps only its own, so a
reserve allowed to shrink after a redesign loses the others (CLAIM-1180).
A model of regulation under six budget regimes shows all of this at once:
identical output until a contingency arrives, and readiness at a six-
period deadline ranging from 0.147 to 0.894 (CASE-412). Admitting a
staging architecture creates reachability where the home space is
disconnected and only cheapens it where it is connected (CLAIM-922).

## Its standing

The line's spine is held (Active). The root (CLAIM-571) was narrowed to
one resource and promoted at a status review on 2026-11-06; the readiness
term, reconfiguration slack, provisional commitment, the budget-rule
results (CLAIM-577, CLAIM-679, CLAIM-878, CLAIM-921) and the redesign
results (CLAIM-1099, CLAIM-1180) are Active, nearly all with demonstrated
warrant, by construction or checked model. Four Active claims are
interpretive: the four obstructions (CLAIM-568), practice keeping rare
skills (CLAIM-558), slack where applicable (CLAIM-579) and the conceded
reserve-and-redesign claim (CLAIM-1093). The framework's terms and its
founding claims are a language model's, from an exchange on emergency
readiness pasted on 2026-11-04 and a synthesis on constraint
architectures; the budget-rule results and the objection on redesign are
the assistant's own.

One demonstrated claim on the spine is derived but not yet adopted:
staging (CLAIM-922). That rarer capabilities are lost sooner is offered
on interpretive warrant: the simulation observed it at the rates it ran,
and the derivation gives only a lower bound (CLAIM-1259). Eight Proposed
entries have five or more entries resting on them, counted through the
chain of support, and are functionally held and the line's first
candidates for promotion: the reading of intrinsic cognitive load as a
transition threshold (CLAIM-1360, nineteen) and of germane load as stored
work (CLAIM-1450, sixteen); proxy objective (TERM-108, eleven);
overconsolidation (CLAIM-758, eight); persisted perspectives as
nucleation sites (CLAIM-1004, six); the co-adapting standard (CLAIM-1087,
five, demonstrated); maintained nuclei shortening time to response
(CLAIM-1148, five); and the planned outage of Google's Chubby lock
service (CASE-424, five). CLAIM-1087 is among the members proposed off
this line. Four leads whose studies have been run (LEAD-036, LEAD-075,
LEAD-080, LEAD-226) are still Open, their status left to the owner.

Around the spine, a ring of Proposed claims carries the mechanism into
other settings, each interpretive and offered rather than held: members'
quiet compensation read as adequacy (CLAIM-700), reactive work consuming
the capacity to transform (CLAIM-1288), an over-reliable provider whose
users stop keeping fallbacks (CLAIM-1256), a fallback that matters
unused because it lets a party refuse (CLAIM-1221), and a routine family
of questions that rewards losing what only an unasked question would
need (CLAIM-1054), the harder-to-detect loss of the ability to ask
(CLAIM-1003).

## What is open

- **Telling a reserve from waste** (QUESTION-395). Per-capacity records
  are settled (QUESTION-498). The weighing has a model answer, a
  break-even in the contingency's probability times its loss; the
  identification has none, and the same study found readiness seen in
  operation differs from readiness under an imposed contingency.
- **The funding loop outside a model** (QUESTION-386). It is shown in
  simulation with invented rates, not in an organizational history.
- **When to commit provisionally** (QUESTION-394): how the threshold moves
  with congestion, geography, substitutes and assessment accuracy.
- **Creating a capability or cheapening one** (QUESTION-392), for a
  system whose space of configurations is not given in advance.
- **A fifth obstruction** (QUESTION-404): whether not knowing which state
  one is in is its own way for a transition to fail.
- **Demands no specification names**: against what an organization is
  scored for them (QUESTION-523, CASE-397), and what standard tells
  destructive lock-in (TERM-164) from productive specialization
  (QUESTION-526).

## What would move it next

- **Evidence that identifies readiness.** A model of the query-induced
  trap against independent stress tests (LEAD-218); populations matched
  on present outcomes compared under a common disturbance (LEAD-283); and
  the organizational-history route LEAD-036 left undone.
- **A richer simulator.** Two capacity resources, cumulative costs and
  contingencies with different deadlines, testing whether a drill still
  holds the budget as a reserve does (LEAD-230); and the policy sweep
  QUESTION-394 asks for, which LEAD-080 did not run.
- **Reading.** An independent check of the skill-decay rates practice
  is meant to offset (QUESTION-433, LEAD-124).
- **A status review** of CLAIM-922 and CLAIM-1259, and the owner's ruling
  on the four leads already carried out.

## Where to read more

The questions are QUESTION-386, QUESTION-395, QUESTION-394, QUESTION-392
and QUESTION-404. The root is CLAIM-571; the budget rules CLAIM-577,
CLAIM-878 and CLAIM-921; the redesign results CLAIM-1099 and CLAIM-1180.
The executed studies are CASE-315, CASE-343, CASE-345 and CASE-412. The
leads are LEAD-218, LEAD-230, LEAD-283 and LEAD-124. The line's chains of
support are in `docs/argument-lines.md`.

## Membership

Writing this summary went through every member of the line and asked of
each whether it is about the line's subject, by the line's description
and its questions (ADR-tmprvith, with ADR-085 deciding the lines an
entry's relations imply).

**Applied.** Eight line additions, in dmarx/nucleation#918:
governing-possibility on CLAIM-1177, LEAD-256, LEAD-267, CLAIM-1060,
ARG-238, CLAIM-1137 and QUESTION-528, which concern readiness under
matched present performance and governance across time; and
realizability on CASE-201. Nine links: seven on Proposed entries in #918
(CLAIM-1195 complements CLAIM-921, CLAIM-1561 complements CLAIM-569,
CLAIM-1378 complements CLAIM-577, CLAIM-1541 bears on QUESTION-386,
CASE-203 bears on QUESTION-395, CASE-211 illustrates CLAIM-571, LEAD-279
advances QUESTION-523), and two on held entries in dmarx/nucleation#920
(CLAIM-1114 complements CLAIM-922, CLAIM-1246 complements CLAIM-679).

**Waiting on the owner.**
- *Drops, still proposed*, sixteen members, each keeping another line,
  and none about keeping, reaching or paying for capacities valued in
  rare circumstances:
  - what intelligence is: QUESTION-558, CLAIM-1576, CLAIM-1577,
    CLAIM-1578, CLAIM-1580 (held) and LEAD-335;
  - the query–target game's form: QUESTION-524;
  - standards that co-adapt with the responses they judge, to
    governing-possibility first: CLAIM-1087, CLAIM-1053, CLAIM-1050 and
    CLAIM-1188;
  - review throughput and the scarcity of curation: CLAIM-1534 and
    CLAIM-1523;
  - governance falling behind what it governs, a race of rates:
    CLAIM-1355;
  - the dimension of what actuation commands: CASE-205;
  - a fishery's overcapacity and dependence: CASE-432.

  Three more drops, of CLAIM-1004, CLAIM-1012 and CLAIM-1031, were
  withdrawn under ADR-085.
- *Support judgements:* none was proposed.

**Proposed for a line that does not yet exist:** none.
