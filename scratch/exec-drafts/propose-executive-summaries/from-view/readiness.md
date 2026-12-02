<!-- Written in the experiment of 2026-12-02 (https://github.com/dmarx/nucleation/pull/914, scratch/line-views/readiness-exec-from-view.md), from an earlier version of the line view; the writer went through every member. Copied here unchanged. -->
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
summarizes: []  # none: written from the line view
bears_on:
- QUESTION-386
- QUESTION-395
- QUESTION-394
- QUESTION-392
- QUESTION-404
---

# Readiness and slack

*An experiment: written from the generated line view
(`scratch/line-views/readiness.md`) and the member entries, with no
account (SYNTHESIS) read. See "Experiment notes" at the end.*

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
of the rest rests on (eighteen entries), is a result about transitions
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
and the derivation gives only a lower bound (CLAIM-1259). No Proposed entry has five or more entries resting on it,
so the line has no load-bearing candidates for promotion. Four leads
whose studies have been run (LEAD-036, LEAD-075, LEAD-080, LEAD-226) are
still Open, their status left to the owner.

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

## Black sheep

Members that, from the view and the entries, do not belong to this
line's story. Proposals only; nothing has been changed.

- **The intelligence cluster: QUESTION-558, CLAIM-1574 (Superseded),
  CLAIM-1575, CLAIM-1576, CLAIM-1577, CLAIM-1578, CLAIM-1579, CLAIM-1580,
  LEAD-335.** What intelligence is, from the owner's turn of 2026-11-29.
  All relations run among themselves and to CLAIM-1042; each lists
  learning-and-inquiry first. *Proposal:* re-line to learning-and-inquiry
  alone; keep CLAIM-1575 on both, since it states a capability's utility
  as excess readiness, and say so by citing TERM-115 in its body.
- **Asking and answering under a deadline: CLAIM-1157, CLAIM-1008,
  CLAIM-1203, CLAIM-1025, QUESTION-520 (Answered), CASE-386.** They answer
  a learning-and-inquiry question (QUESTION-520) and none relates to the
  line's spine; CLAIM-1157's dependants are this cluster, the cognitive
  load claim CLAIM-1404 and one entry off the line.
  *Proposal:* re-line to learning-and-inquiry. Keep CLAIM-1114 (response
  time is a property of the route), which belongs here, and link it:
  CLAIM-1114 `complements` CLAIM-922, whose least time at budget it
  explains.
- **The query–target game: CLAIM-1031, CLAIM-1012, CLAIM-1032, ARG-230,
  QUESTION-524.** A game-theoretic reframing whose only tie to the line is
  CLAIM-1012's use of TERM-115. *Proposal:* add learning-and-inquiry as
  primary (CLAIM-1031 and CLAIM-1012 already carry it) and keep readiness
  second; leave CLAIM-1054 and CLAIM-1003 on this line, since LEAD-218
  ties CLAIM-1054 to QUESTION-395.
- **Co-adapting standards: CLAIM-1087, CLAIM-1053, CLAIM-1050,
  CLAIM-1188.** Compliance and a standard converging to each other; no
  relation to readiness, slack or budgets. *Proposal:* re-line to
  governing-possibility.
- **Nucleation sites: CLAIM-1004, CLAIM-1177.** Persisted perspectives
  and an inquiry ecology; learning-and-inquiry and distributed-agency
  primary. *Proposal:* drop readiness. Keep CLAIM-1148 and CLAIM-1195 (the
  standing cost of a maintained nucleus), and link CLAIM-1195
  `complements` CLAIM-921, both decay-and-maintenance models.
- **Cognitive load: CLAIM-1450, CLAIM-1404.** Applications of the root to
  minds. *Proposal:* re-line to learning-and-inquiry; keep CLAIM-1360 on
  both, since it rests directly on CLAIM-571 and CLAIM-567.
- **Review saturation: CLAIM-1534, CLAIM-1539, CLAIM-1542; curatorial
  scarcity, CLAIM-1523.** Scholarly-publishing or learning-and-inquiry
  first, no relation to the spine but CLAIM-1542's `complements` to
  CLAIM-1288. *Proposal:* re-line to their first lines; the complements
  edge stays as the bridge.
- **Consumption trap: CLAIM-1541, CLAIM-1526, ARG-274.** They bear on
  QUESTION-555 (learning-and-inquiry, distributed-agency). *Proposal:*
  re-line to learning-and-inquiry.
- **Other lines' normativity: CLAIM-1253, TERM-178, LEAD-267 (rightful
  power); CLAIM-1561 (self-correction); CLAIM-1355, LEAD-291
  (governing-possibility, record-as-apparatus).** No relation to any
  member here. *Proposal:* drop readiness from each.
- **Leads advancing only other lines' claims: LEAD-256, LEAD-279.**
  *Proposal:* drop readiness. LEAD-166 and LEAD-171 (Done) advance
  CLAIM-602 on transient support, which the line's blurb names as a line
  of its own: re-line both there.
- **DNA origami and actuation: CLAIM-598, CASE-215, QUESTION-400,
  CASE-205.** Assembly yield and actuated folding, illustrating
  realizability claims (CLAIM-562). *Proposal:* re-line to realizability.
- **Cases illustrating CLAIM-296 (distributed-agency): CASE-201, CASE-203,
  CASE-211.** CASE-211 is the example in CLAIM-571's "What it does not
  say" (time substituting for peak capacity); CASE-203 shows fire records
  omitting the calls a department could not answer. *Proposal:* link
  CASE-211 `illustrates` CLAIM-569 or cite it from CLAIM-571; link
  CASE-203 `bears_on` QUESTION-395; re-line CASE-201 to realizability.
- **Overconsolidation: CLAIM-757, QUESTION-495.** Learned-structure.
  *Proposal:* drop readiness; keep CLAIM-758, which rests on CLAIM-569.
- **Governance across time: CLAIM-1060, ARG-238; and CLAIM-1137.** Stored
  inquiry and reference adaptation, no tie to the spine. *Proposal:*
  re-line to realizability.
- **ARG-222.** Concludes CLAIM-1038 on another line. *Proposal:* re-line
  to realizability.
- **CASE-432 (northern cod).** Illustrates CLAIM-464 and CLAIM-1443, on
  other lines. *Proposal:* re-line to dependence-and-domination, or link
  it `illustrates` CLAIM-679 if its overcapacity story is meant to.
- **Unlinked but in the story: CLAIM-1246, CLAIM-1378.** Option value of
  waiting, and a collective lacking readiness for a transition it wants.
  *Proposal:* keep; link CLAIM-1246 `complements` CLAIM-679 and CLAIM-1378
  `complements` CLAIM-577.
- **Reading-check questions: QUESTION-434, QUESTION-435, QUESTION-444.**
  Second-source checks moved off readings at status reviews; no member
  relation. *Proposal:* leave (they verify readings the line uses), but
  they belong in no story and an EXEC should not list them as open.
- **QUESTION-528, QUESTION-543.** Manuscript gaps about viability kernels
  and deferred work. *Proposal:* re-line to realizability.

---

## Experiment notes

**What the view gave directly.** The member list with standing and
rest-counts found the root at once (CLAIM-571, eighteen) and the
load-bearing tier. The stored relations gave the spine's chains
(CLAIM-571 → CLAIM-577 → CLAIM-878, CLAIM-1099 → CLAIM-1180), the
objection pair (CLAIM-1099 objects to CLAIM-1093) and which questions each
claim bears on. Lines shown per member would have been better still: the
view does not show them, and they decided most black sheep.

**What I had to reconstruct.** The story's order and its five parts came
from reading about forty statements and a dozen bodies, not from the
view. The best-written material was in the questions' dated notes
(QUESTION-386, QUESTION-395, QUESTION-392): they already narrate how the
line moved, and much of "Where it has got to" is their content. Whose an
idea is, and the facts that two Active claims conflict and that one has
conceded, were in the bodies only. Lead statuses that lag their notes
were found by reading.

**Where the missing account cost.** Less than expected for the spine,
which is relation-dense. More at the edges: 155 members, of which about
70 belong to other stories, and nothing in the view says which. An
account's choice of what to integrate is a membership judgement the view
cannot make. Without one, triage is the main cost.

**What the view could add.** Each member's lines (primary first);
connected components of the relation graph, so the intelligence, game and
nucleation clusters show as islands; the rest-chains as trees from the
roots; Proposed-but-demonstrated claims; leads with a carried-out note and
Open status; and the count of a member's dependants that are themselves on
the line.

**Gaps found, to be filed rather than written here.** The blurb's "slack
and reconfiguration slack as different reserves" has no entry binding
TERM-107 to TERM-106: a DISTINCTION. QUESTION-386 has no claim that
`answers` it, though CLAIM-921 gives the model answer. And no claim states
the result the line's two halves reach together: that funding and
maintained skill are separate conditions of readiness, now only in a note
on QUESTION-386.
