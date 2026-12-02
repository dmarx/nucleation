# The readiness account, before and after ADR-tmprvith

This compares one line, readiness, before and after the decision. Nothing
on the record changes in this pull request: the "after" files are
demonstrations.

| | Before | After |
|---|---|---|
| The argument | `record/syntheses.d/SYNTHESIS-031.md`, and its parts SYNTHESIS-024 and SYNTHESIS-027 | `readiness-account-after.md`: the account as argument only |
| Members, standing, coverage, staleness | written by hand into the account's prose, and stale | `readiness.md`: the generated view |
| SYNTHESIS-124, the drills and use-based budgets account | a second account of the line that nothing unites with the first | a third part of the line's account. Its join is the mobilization step (CLAIM-878), which rests on CLAIM-577 |

## What moved where

| Content of the before account | After |
|---|---|
| Part sizes ("25 entries"), link counts, the table of pairs between parts | The view, and `scratch/formal/line_parts.py` |
| The standing beside each component ("CLAIM-632, Proposed") | The view, which reads standing live. The before account had it wrong: CLAIM-632 is Active |
| "It integrates every entry whose line includes readiness" | The view's coverage, which finds 38 in-force members it does not |
| Bullets naming each component with a gloss | Gone. The account cites a component only where the argument uses it |
| How keeping, reaching and drilling answer the line's two questions | The account's body, as one argument, in dependency order |
| Links stated only in a component's prose | Still in the account, and listed as relations to write (seven proposals, none applied) |
| "Not stated on the record" | Kept, updated, and extended to three load-bearing members the view surfaced |
| Steps that do no work in the argument | Cut by the DP-004 check, and listed in the demonstration notes |

## Excerpt of the before account

From `record/syntheses.d/SYNTHESIS-031.md`, "The parts" and "Whether the
line falls into parts", verbatim:

> ## The parts
> 
> - **Keeping and judging ([SYNTHESIS-027](SYNTHESIS-027.md)), 25 entries.** Readiness is a
>   probability of response to an imposed contingency ([TERM-115](../terms.d/TERM-115.md)), so use
>   and cancellation counts do not show waste ([CASE-210](../cases.d/CASE-210.md), [CLAIM-561](../claims.d/CLAIM-561.md),
>   [ARG-053](../arguments.d/ARG-053.md) Rejected); a capacity's value depends on the others it works
>   with ([CLAIM-587](../claims.d/CLAIM-587.md)); records per capacity bound readiness and do not
>   identify it ([CLAIM-632](../claims.d/CLAIM-632.md), Proposed); and a capability kept for rare
>   events decays without practice outside operation ([CLAIM-558](../claims.d/CLAIM-558.md)).
> - **Reaching and paying ([SYNTHESIS-024](SYNTHESIS-024.md)), 25 entries.** A transition has a
>   threshold of its own ([CLAIM-571](../claims.d/CLAIM-571.md)); feasible, reachable and reliably
>   reached come apart ([CLAIM-567](../claims.d/CLAIM-567.md)); obstructions have distinct remedies
>   ([CLAIM-568](../claims.d/CLAIM-568.md), [CLAIM-556](../claims.d/CLAIM-556.md)); a form costs separately to build, keep and move
>   ([CLAIM-569](../claims.d/CLAIM-569.md)); several resources give a frontier ([CLAIM-585](../claims.d/CLAIM-585.md)); and a
>   spend-matching budget loses transitions without a sign in output
>   ([CLAIM-577](../claims.d/CLAIM-577.md)).
> - **[CLAIM-602](../claims.d/CLAIM-602.md)** (the assistant's, demonstrated, Active), first line
>   transient-support since the split: supply that does the party's work
>   lowers the capacity it keeps. It keeps readiness because it bears on
>   [QUESTION-386](../questions.d/QUESTION-386.md) ("Funding that rewards disbursing, or that pays for the
>   work rather than for the organization doing it, selects substitution").
> 
> Withdrawing transient support, the third part of version 1, is the line

> ## Whether the line falls into parts
> 
> The counts below are version 1's, over the three parts, and are the
> record of why the line was split. Counting each pair of the 79
> components linked by a front-matter relation or a mention in either's
> body or summary, there are 163 pairs:
> 
> | | [SYNTHESIS-027](SYNTHESIS-027.md) | [SYNTHESIS-024](SYNTHESIS-024.md) | [SYNTHESIS-032](SYNTHESIS-032.md) |
> |---|---|---|---|
> | [SYNTHESIS-027](SYNTHESIS-027.md) | 50 | 28 | 5 |
> | [SYNTHESIS-024](SYNTHESIS-024.md) | | 59 | 1 |
> | [SYNTHESIS-032](SYNTHESIS-032.md) | | | 20 |

## Excerpt of the after account

From `readiness-account-after.md`, its first steps:

> # Readiness
> 
> The line asks what it takes to keep, reach and pay for a capacity whose
> value lies in rare circumstances, when what an organization can see of
> that capacity is its ordinary use. Its two open questions ask the same
> thing from opposite ends. One asks under which funding rules allocating
> by observed activity loses such a capability (QUESTION-386). The other
> asks which evidence tells a warranted reserve from waste, and how that
> evidence is weighed against the reserve's cost (QUESTION-395).
> 
> **Use does not show worth.** Readiness is defined under intervention. It
> is the probability that an organization, under the policy it actually
> follows, delivers an effective response to a specified contingency by
> its deadline. So "a record of what was done does not measure it"
> (TERM-115). Two departments with the same record of completed work can
> differ in whether they can meet an imposed extrication (CASE-210), and
> the inference from low exercise to waste is rejected (ARG-053).
> Cancellations do not show waste either. Provisional dispatch can
> minimize expected loss even when the resource is more likely to be
> cancelled than used (CLAIM-561).
> 
> **Records bound readiness and do not identify it.** Where a response
> needs several complementary capacities, the value of keeping one depends
> on whether the others can be deployed (CLAIM-587). So records kept for
> each capacity fix only its marginal probability. Those marginals bound
> readiness, and they identify it only when the dependence between the
> capacities is known. They can refute a required readiness through the
> weakest capacity, and they can certify it only when the shortfalls
> together stay within its margin (CLAIM-632). That answers the part of
> QUESTION-395 split off as QUESTION-498.
> 
> **Keeping takes practice outside operation.** A procedural capability
> that is seldom called on decays with the time since its use, and
> practice in the interval slows the decay. So a capability kept for rare
> events is kept by practice, not by operation (CLAIM-558). The step from
> an individual's skill to an organization's capability is the filer's
> and interpretive. Decay is why a records-based certification expires
> while a refutation outlasts the record (CLAIM-632).
> 

The full after account, its prose links to convert, its DP-004 check
and the errors it found in the before account are in
`readiness-account-after.md`. The generated view is in `readiness.md`.
