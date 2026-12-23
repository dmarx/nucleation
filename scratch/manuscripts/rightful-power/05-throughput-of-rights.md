<!-- scratch/manuscripts/rightful-power/05-throughput-of-rights.md -->

# 6. The throughput of rights

## 6.1 The question

Sections 4 and 5 treated a challenge as a single case. This section treats challenges as a stream. An organization that makes consequential decisions at scale, especially by automated means, generates challengeable decisions at some rate; its corrective process resolves them at some rate. If the first rate exceeds the second, what happens to the right to challenge?

The plan of works numbers this section as the prospectus's sixth and names a paper "The Throughput of Rights" among the works (ADR-169). Its results are the most formal in the work, and also the narrowest. They are derivations and simulations in idealized queueing models: homogeneous challenges, steady rates, one window for all. They show what follows under those assumptions, for any parameters, and the simulations illustrate the shape with invented numbers. They are not estimates of any real institution's throughput, and the work has no real case of review capacity measured against challenge volume (§6.8).

## 6.2 The setting, and what one might expect

The setting is the same throughout (CLAIM-705). Valid challenges arrive at a steady long-run rate λ. The corrective process resolves them at a steady long-run rate μ. A challenge resolved more than a window F after it is filed comes after the harm it targets has become irreversible: it may still lead to compensation, but it no longer prevents anything. F is the deadline in the record's definition of correctability, for that challenge (TERM-085). In some runs, review takes a fixed service time s = 1/μ per challenge.

Before the results, it is worth saying what a reader might expect, since three of the four results are reversals of a natural expectation.

- **Expectation 1.** If review is overloaded, cases take longer, and more of them are resolved late; but every challenger still has some chance of a timely hearing, and the share heard in time declines gradually as overload grows. *The bound and the first-come corollary (§6.3) show this is wrong for first-come review: past a finite time, no challenger is heard in time.*
- **Expectation 2.** First-come review is the fair order, and fairness and prevention go together: if any order preserves the right for those who file, it is the one that hears them in order. *The scheduling result (§6.4) shows that under overload first-come is the order that defeats prevention entirely, and that the orders reaching the maximum preserve the right for some challengers only, by choosing which.*
- **Expectation 3.** Recognizing more valid objections is progress toward rights: an organization that notices more of its errors will correct more of them. *The recognition result (§6.5) shows that at fixed review capacity, under first-come review, recognizing more lowers the number corrected in time, and that the reversal depends on the order of review.*
- **Expectation 4.** The cap set by the ratio of capacities is a hard limit: the only way past it is more reviewers. *The class-repair result (§6.6) shows that where errors share a cause, a review that corrects the cause can lift the cap, if the reviewer has authority over the cause.*

Each result says what would falsify it. For the derivations, an error in the derivation, or a showing that an idealization carries the result: for instance, that corrective throughput rises with backlog without bound, or that challenges resolved after their window still prevent the harm (CLAIM-705; CLAIM-704). For the runs, a recomputation of the model as specified that does not reproduce the pattern (CLAIM-1624; CLAIM-1638). Evidence that real processes differ bounds the application, not the claim (CLAIM-1624).

## 6.3 The bound

The record holds the first result, as Active and demonstrated: "When an institution produces challengeable decisions faster than its corrective process can resolve them, the formal right to challenge stays with everyone while its preventive effect cannot: if valid challenges arrive at rate λ and are resolved at rate μ < λ, at most a share μ/λ can ever be resolved in time, whatever the order of review, and under first-come review none filed after a finite time is" (CLAIM-705). It was A's, from the first share of the exchange "Assess Depp Heard Abuse": "**an action-producing system can exceed the corrective throughput of the institutions intended to constrain it**", which A called "analogous to stability conditions in queueing theory" (A35 §3, in CLAIM-705).

The derivation has three steps (CLAIM-705).

1. *The backlog is unbounded.* By time T, λT challenges have been filed and at most μT resolved, so at least (λ − μ)T wait.
2. *At most μ/λ are ever resolved in time, under any order.* At most μT are resolved by T, so at most a share μT/λT = μ/λ of those filed, in time or not. The bound does not depend on which challenges are taken first.
3. *Under first-come review, the share resolved in time goes to zero.* A challenge filed at t finds (λ − μ)t ahead of it and waits (λ − μ)t/μ. It is late when that exceeds F, that is, for every t > t* = Fμ/(λ − μ). With a service time s = 1/μ, the latency is s + (λ − μ)t/μ and t* = (F − s)μ/(λ − μ). Only the challenges filed before t*, a fixed number, are resolved in time, so their share of all those filed tends to zero.

A56 writes the bound for finite T and takes the limit: "Taking T to infinity gives lim sup pₜ ≤ μ/λ" (A56 §6.12.2).

A's example is an agency whose automated system makes 10,000 consequential decisions a day, of which 1% need correction: 100 valid challenges a day, if each is detected and appealed, against appeals that resolve 50 a day. "If some consequences become irreversible within ten days, the growing backlog may cause the effective loss of preventive remedies, despite the legal right to appeal remaining unchanged" (A35 §3, in CLAIM-705). With λ = 100, μ = 50 and F = 10 days, t* = 10 days in the fluid limit and 9.98 days with s = 0.02. A day-by-day simulation agrees: under first-come review, every challenge filed from day 11 on is late, and the share resolved in time falls to 10.5% by day 100 and 1.05% by day 1,000; serving the newest first keeps it at the bound, 50%, with the oldest challenges never served (CLAIM-705).

The entry's gloss is the section's thesis in miniature: "Throughout, every affected person keeps the same formal right to challenge. What the rates fix is how many of those rights can prevent anything" (CLAIM-705). This is contestation without interruption, the second failure of §5.2, derived from rates: "This claim derives one case of that failure from rates; that one names the entitlements" (CLAIM-705, on CLAIM-740). It is also an instance of an Active claim that "An arrangement of institutions can keep, or increase, its capacity for effective action while its capacity to be effectively corrected by others degrades, because the two are maintained by different relations" (CLAIM-462); here "the degradation is arithmetic: λ rises with the speed of action and μ does not" (CLAIM-705).

Three things the bound does not say. It does not need steady rates: "The bound needs only long-run averages; the first-come result needs the backlog to persist." It does not say which order is right. And it does not say faster correction is the only response: A35 names fewer errors, more appellate capacity and suspension, and a Proposed counter from the same exchange adds standing constraints that stop decisions before they take effect (CLAIM-705; CLAIM-711, §8.6).

## 6.4 The order of review distributes rights

The second result was the filer's, worked out the same day. It states its assumptions in full, and they should be read before its conclusion: "Valid challenges arrive steadily at rate λ, each needs the same review time s = 1/μ (one reviewer, or c reviewers with μ = c/s), and μ < λ; every challenge has the same window F after filing, with F ≥ s; a challenge resolved more than F after filing comes too late to prevent the harm it targets; challenges are resolved one at a time, so no correction to a rule or to code resolves many at once ...; and windows are known when the order is chosen. Real arrivals vary, cases differ in effort and stakes, and fixes are often batched; the claim says what the order does where these idealizations roughly hold" (CLAIM-704).

Under those assumptions, the record holds, as Active and demonstrated: "the order of review decides whose right to challenge still prevents anything: first-come review in the limit resolves none in time, while an order that serves only challenges it can still finish in time reaches the largest possible share, μ/λ, once F ≥ s + 1/λ; under insufficient review capacity, scheduling distributes preventive rights" (CLAIM-704).

The argument is short. Capacity spent on an expired challenge is lost to prevention. First-come review eventually spends all of it so: from the time the challenges filed at t* come up, every resolution is of an expired challenge. An order that serves the oldest challenge it can still finish in time, setting aside any it cannot, is never idle once arrivals have begun (given F ≥ s + 1/λ), and every resolution it completes is in time: a share tending to μ/λ. Serving the newest feasible challenge first does the same (CLAIM-704).

The checks: with A35's numbers, by day 1,000 first-come review resolves 1.05% of challenges in time, and newest-first and oldest-open-first each resolve 50.0%, the bound. Under oldest-open-first, 48,950 of the 100,000 challenges filed had expired unheard by day 1,000. An event-level simulation with evenly spaced arrivals over 400 days gives first-come 2.5% and feasible-oldest-first 50.0%; with F = s, 49.5%; with F < s, none (CLAIM-704).

The result's normative content is in its fourth step: "Under first-come review, everyone filed after t* has a right to challenge that prevents nothing. Under feasible-oldest-first, a share μ/λ do, and the rest are set aside to remedy. Under newest-first, the same share do, and the oldest are never heard. No order preserves everyone's right; each distributes which rights stay preventive" (CLAIM-704). And the entry draws the reversal of the second expectation explicitly: "First-come is the order that looks fair, and under overload it is the one that defeats prevention entirely: it gives everyone the same right, and past t* the same right is worth nothing" (CLAIM-704).

A56 puts the same point as a remark about engineering: "An engineering rule for maintaining throughput can become an operative allocation of effective standing. Its appropriateness cannot be assessed exclusively through the number of completed cases. The first-come construction shows that a process can maximize neither prevention nor substantive correction merely by remaining continuously occupied" (A56 §6.12.5). The entry itself says nearly as much: "when review capacity is insufficient, the administrative choice of an order distributes which rights to challenge keep preventive force" (CLAIM-704, why it matters). The choice of a queue discipline, made by whoever administers the review, is thus a choice about whose standing is operational. By §4, it is an authority over a condition of challenge, distinct from the authority over the decisions challenged, and it needs its own justification. The record does not say the second half of this of CLAIM-704, that the choice is an authority needing its own justification; it is the drafter's application of CLAIM-727 to the order of review, and it is listed among the joins (§11.2).

Three limits are kept. The result does not say which order is just: "Oldest-open-first and newest-first reach the same share and distribute it differently; the claim does not choose. Nor does it say that triage by severity, which the derivation ignores (all challenges are alike here), is wrong." It does not say that real correctors run first-come. And setting expired challenges aside does not abandon them: "They remain open to remedy after the fact; what they have lost is prevention" (CLAIM-704).

## 6.5 Recognizing more can correct less

The third result answers a proposal of A's. A69 decomposes the efficacy of a correction pathway into recognition of a discrepancy, uptake of its warrant and realization of the correction, and then writes:

> Suppose an organization doubles its ability to identify valid objections.
>
> The resulting findings exceed the capacity of its review mechanism.
>
> The time required for adjudication increases.
>
> More disputed operations become irreversible before review concludes.
>
> The organization can improve one component of efficacy while worsening another.

(A69 §12.5.5, quoted in CLAIM-1624.) The overload step is asserted, not shown. The filer's observation was that it is CLAIM-705's, and that by CLAIM-704 whether the product falls must turn on the order of review (CLAIM-1624). The filer ran it.

**The construction** (CLAIM-1624). Discrepancies arrive at rate D = 1. Each is recognized with probability p, so findings arrive at λ = pD. One reviewer takes s = 1/μ = 2 per finding, so μ = 0.5. A finding is irreversible F = 5 after it arrives. Uptake is taken as certain. The measure is the share of *all* discrepancies, recognized or not, corrected in time, over a horizon T = 20,000, as a mean of ten seeds. Two orders: first-come, and an order that passes over a finding it can no longer finish in time.

**The results** (CLAIM-1624):

| p (= λ) | first-come | pass over late | bound min(p, μ/D) |
|---|---|---|---|
| 0.2 | 0.1897 | 0.1939 | 0.2000 |
| 0.3 | 0.2470 | 0.2764 | 0.3000 |
| 0.4 | 0.2191 | 0.3429 | 0.4000 |
| 0.45 | 0.1431 | 0.3692 | 0.4500 |
| 0.5 | 0.0109 | 0.3923 | 0.5000 |
| 0.55 | 0.0008 | 0.4119 | 0.5000 |
| 0.6 | 0.0006 | 0.4277 | 0.5000 |
| 0.8 | 0.0002 | 0.4674 | 0.5000 |
| 1.0 | 0.0002 | 0.4855 | 0.5000 |

Under first-come review at p = 0.8, the share falls with the horizon: 0.0217 at T = 200, 0.0029 at T = 2,000, 0.0002 at T = 20,000, as CLAIM-705's "none filed after a finite time" requires (CLAIM-1624).

Three features of the table matter.

First, under first-come review the share corrected in time peaks near p = 0.3, at 0.247, and falls *before* capacity is reached: 0.219 at p = 0.4 and 0.143 at p = 0.45, where λ is still below μ. "With a tight window, queueing delay alone makes findings late" (CLAIM-1624). So the reversal does not need overload; it needs a window short relative to the delays that variable arrivals produce.

Second, the measure is the share of all discrepancies, so the fall is in the *number* corrected, not only in the share of findings. "Doubling recognition from 0.3 to 0.6 takes the share corrected in time from 0.247 to 0.0006. So the number corrected falls, not only the share of findings" (CLAIM-1624). That is the precise sense in which the third expectation fails.

Third, under the order that passes over late findings, raising recognition does not lower the share corrected in time: it rises from 0.194 to 0.486, toward μ/D = 0.5. "The share of *findings* corrected still falls, as μ/λ, but no discrepancy that would have been corrected is lost by recognizing more" (CLAIM-1624).

The record holds the result, as Active and demonstrated: "At a fixed capacity to review, raising the rate at which an organization recognizes discrepancies can lower the share of all discrepancies corrected before they become irreversible, so legibility is not monotone in end-to-end corrective efficacy; in a queueing construction it does so under first-come review, where timely correction rises, peaks and then collapses as findings approach and pass capacity, and does not under review that passes over findings it can no longer finish in time, where timely correction keeps rising toward the bound set by capacity" (CLAIM-1624). The run "names its condition: the deterioration is a property of the review order at fixed capacity, not of recognition. Legibility is not monotone in efficacy where review is first-come; a deadline-aware order removes the reversal and leaves only the cap" (CLAIM-1624).

Two cautions. The result does not say that recognition should be held down: "The remedy the run points to is the order of review, or capacity, or class repair" (CLAIM-1624). And the defeater bounds it: "Evidence that real review processes are not first-come, or that their capacity grows with their load, would bound the claim's application, not defeat it" (CLAIM-1624).

The result is the record's constructed instance of the composition failure of §5.6: a reform that raises one stage's success (recognition, L) lowers the whole, by loading another stage (review, A). It is a construction with a mechanism, "not an observed reform" (CLAIM-1624; CLAIM-732).

## 6.6 Correcting the cause lifts the cap

The cap μ/λ assumes each review resolves one challenge. Where many challenges stem from one defective rule, that assumption fails. A56 sketches the point in words: "Suppose an automated eligibility system incorrectly classifies members of a particular category because of one defective rule. Individual review can correct one decision at a time. An appropriately authorized correction to the governing rule can prevent or remedy a much larger collection of errors" (A56 §6.12.6, in CLAIM-1638). Citron, whose reading the record holds as the limit of CLAIM-705 for rule-level errors, had made the point that "one discovered distortion, once fixed, 'would avoid errors in thousands of other cases'" (CLAIM-705's note of 2026-11-16, quoted in CLAIM-1638). A gave no model.

The filer derived the ceiling and ran it. The record holds it, as Active and demonstrated: "Where valid challenges arrive at rate λ, review resolves them at rate μ < λ, and a review of a challenge that stems from a defective rule can correct that rule and resolve up to k pending challenges of its class, the share of challenges that can be resolved in time rises from μ/λ to min(1, kμ/λ) when every challenge is of the class, and to at most min(1, q + μ/λ − q/k) (or kμ/λ, if qλ/k > μ) when a share q is; the ceiling is reached only if class reviews wait for full batches, so identifying the class pays as a change of corrective organization, and it pays in proportion to the share of challenges the class generates" (CLAIM-1638).

The bound comes from a linear programme: with x_c and x_i the long-run rates of class and other resolutions, review capacity gives x_c/k + x_i ≤ μ, and arrivals give x_c ≤ qλ and x_i ≤ (1 − q)λ; maximizing x_c + x_i spends capacity on full class batches first (CLAIM-1638). The run (λ = 10, μ = 4, F = 5, horizon 4,000, coverage over filings in the middle 80% of the horizon) compares four orders: class-blind newest-first, dropping cases whose window can no longer be met; class-first, always the newest class case if any; full-batch, a class review only once k class cases are pending; and first-come (CLAIM-1638). Selected rows:

| q | k | ceiling | class-blind | class-first | full-batch | first-come |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.400 | 0.405 | 0.405 | 0.405 | 0.000 |
| 1 | 2 | 0.800 | 0.805 | 0.805 | 0.805 | 0.000 |
| 1 | 3 | 1.000 | 0.996 | 0.996 | 0.996 | 1.000 |
| 0.5 | 3 | 0.733 | 0.690 | 0.612 | 0.737 | 0.000 |
| 0.5 | 10 | 0.850 | 0.713 | 0.617 | 0.845 | 0.000 |
| 0.2 | 5 | 0.560 | 0.521 | 0.448 | 0.563 | 0.000 |

When every challenge is of the class, coverage meets min(1, kμ/λ), and from k = 3 the queue is stable (kμ ≥ λ), so first-come is as good as any. When only some are, the simple formula overstates the gain: at q = 0.5 and k = 10 it would give 1, the ceiling is 0.850, and only full-batch review approaches it (0.845); serving any class case first does worse than class-blind review, "since it spends reviews on batches of one or two" (CLAIM-1638). The excesses of a few thousandths over the ceiling are sampling.

So the fourth expectation fails too, in a specific way. The cap is not a fixed fact about capacity; it is a fact about how corrective work is organized. "Identifying the class pays as a change of corrective organization" (CLAIM-1638). A56: "The individuation of the persistent obstruction changes the organization of corrective work. It can create a new corrective capability rather than merely increasing the resources devoted to an existing procedure" (A56 §6.12.6, in CLAIM-1638).

The claim says three things it does not. It does not price finding the class: "The run assumes the class is known", and the cost of inferring the generating relation "must be charged against the same budget". It does not say a rule fix only clears a backlog: a fix that stops the defective rule from producing further errors "removes arrivals as well, which is stronger and outside this model". And it does not say the rule fix is authorized: "A's 'appropriately authorized' matters: a reviewer who may decide a case may not have the authority to change the rule, and that is a question of jurisdiction, not throughput" (CLAIM-1638).

That last limit returns the section to §4. The authority to decide a case and the authority to change the rule that generated it are different authorities. An organization can lift the cap only if its reviewers hold, or can reach, the second. Where the reviewers' jurisdiction stops at the case, the cap stays at μ/λ however obvious the common cause. This is the drafter's link between CLAIM-1638's third limit and CLAIM-727, and it is listed among the joins (§11.2). Note also that CLAIM-1638 is not, at the time of writing, a listed member of this work; this draft takes it up, which under the project's rule makes the membership a matter to revisit (README, open items).

## 6.7 Related constructions the section does not rely on

Two constructions on the record bear on the section and belong to a neighbouring line of argument. A queueing run that varies the acting institution's speed with the same oversight found that "at ten times the speed the share of objectionable actions stopped before they became irreversible fell from 0.99 to 0.40, and to 0.04 when speed also multiplied the volume of actions"; precommitted limits brought back about the share they foresaw and automatic suspension up to the share detected in time, "while pauses brought it back only by giving up the speed, and not at all when volume rose" (CASE-316). The claim it supports, which is Active and demonstrated, is about the model's shape: "The rates are invented; that speed lowers capacity is built into the timing condition the model embodies" (CLAIM-879). §8.6 uses its remedies. The record also warns, in a note on preemption, that the fall in that case's stopped share measures the occasion for a wrong, not the wrong (a note on CLAIM-723 about CASE-316; §7.3 below).

## 6.8 What is missing: a real case

The section is held and formal, and it lacks an observed case. The record holds qualitative support. A paper of the Hong Kong Monetary Authority, read on the record, states CLAIM-705's point in words: "approval fatigue" leaves an approval step "formally in place" but no longer effective, which "creates a practical limit on the speed and volume at which an agent can" operate safely, and where the rate of actions exceeds reviewers' ability the formal step is not to be treated as oversight (CLAIM-705's note of 2026-11-16; THEORY-1931). The paper gives no rates or derivation, and A had read it before stating the claim, so "its independence is partial" (CLAIM-705). Citron's account supplies instances of rights formally intact while correction comes too late (two months to clear a false child-support match; "no assured way to get removed" from a no-fly list; incorrect rules left unfixed for extended periods) and, as §6.6 says, qualifies the fixed μ for rule-level errors (CLAIM-705's note of 2026-11-16). Bovens and Zouridis's study of an automated traffic system supplies "Only qualitative support": appeals are rare, and at welfare-state scale case-by-case accountability "is no longer feasible in each concrete case" (CLAIM-705's note of 2026-11-16).

What the section needs and does not have is a corrective process whose arrival rate, review capacity and windows have been measured, so that one could say whether λ exceeds μ, what order the process runs, and what share of valid challenges is resolved in time. A56's own §6.12.4 is "A numerical example". The README lists the need as an open item; this draft does not supply one.

## 6.9 What the section establishes

As derivations, all Active and demonstrated: that under sustained overload at most a share μ/λ of valid challenges can be resolved in time, under any order, and none under first-come review after a finite time; that under idealized assumptions the order of review decides whose right still prevents anything, with first-come preventing nothing and a deadline-aware order reaching the cap; that at fixed capacity, under first-come review, raising recognition can lower the number of discrepancies corrected in time, and a deadline-aware order removes the reversal; and that where challenges share a defective rule, a review that corrects the rule lifts the cap, to a ceiling reached only by full batches.

It does not establish that any real process is overloaded, first-come, or homogeneous; which order is just; or who may change a defective rule. And it establishes nothing about challenges that must be corrected case by case beyond the idealized model, or about the cost of finding a class.

The section's contribution to the work's argument is this. Every other section describes a way in which a party can defeat another's standing: by controlling evidence, timing, resources or review. Here no one does anything of the kind. Every challenge is accepted, every reviewer works continuously, every rule of procedure is followed, and the formal right is the same for all. The right to challenge stops preventing anything because the rate at which the organization acts exceeds the rate at which it can be corrected, and the order in which it hears challenges decides who keeps what is left. An organization can, in the record's phrase, "comply with every rule of review and still have chosen, by its order, that no one is protected" (CLAIM-704).
