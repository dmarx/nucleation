<!-- scratch/manuscripts/governance-of-memory/03-economics-of-retained-work.md -->

# 3. The economics of retained work

## 3.1 The claim of this section

If memory is retained work, it has an economy, and the economy is richer than the one a count of retrievals measures. A store is paid for when it is built and kept; it pays when it replaces later work, when it makes a demand feasible within its deadline, and when it is right. It also costs in ways that are easy to leave out: recognizing which stored item serves a new question, checking that the item is still correct, the loss when it is wrong and nobody notices, the decay of the skill it replaces, the work it moves onto other people, and the cost of changing the organization itself when the demands it was built for have changed. This section assembles those terms from what the record holds and states three consequences that do not depend on any particular values: that the economics of memory are not those of a cache, that a ranking of memories by present savings can be reversed by what they do to later acquisitions, and that the cost of changing a memory's organization can grow with the memory's success.

All of the formal results here are about stipulated cost structures. None of them measures a real memory's costs, and the record says so at each step.

## 3.2 When filing pays

The simplest accounting is the record's own: "Filing an argument moves work across time: it is paid for now, in filing, indexing, tracking dependencies and checking it is still current, against reconstruction later, so it is worth its cost only when expected reuse covers it, and where reuse can be forecast, recurrence is evidence of reuse, not the criterion" (CLAIM-303, Active). It takes its framing from A11: "Memory does not merely preserve information. It allocates work across time" (CLAIM-303, quoting A11).

For a fixed workload, write F for the upfront cost of filing, c_r for the cost of reconstructing the result on each use, c_a for access and verification per use, u for upkeep per use and n for the number of uses. "Filing is cheaper when F + n(c_a + u) < n·c_r, that is, when c_r > c_a + u and n > F/(c_r − c_a − u)" (CLAIM-303). The record's worked case: an objection costs 15 to reconstruct and answer; filed with its strongest form, its answer and the answer's assumptions for 25, each later encounter costs 3 to retrieve and check; over three further encounters, 45 against 34, so filing saves 11, and the break-even is "n > 25/(15 − 3) ≈ 2.1, so three uses" (CASE-088, Active). Its other case: an argument "Filed for 20, reconstructible for 10, never needed again. 'The record's storage was successful. Its amortization failed'" (CASE-088, quoting A11).

Two consequences of the accounting matter for everything that follows.

The first is that a memory's economics include its errors. A11 "added the term that makes this more than caching: 'the cost of incorrectly reusing an obsolete argument may exceed the cost of recomputing it', and 'persistence can preserve errors as efficiently as valid discoveries'" (CLAIM-303). A memory is not only a source of savings; it is a source of commitments that can be wrong.

The second is a scope limit the record insists on. The accounting does not show "that the record's filing pays off"; A11 itself: "I would keep that last statement as a proposed economic account of nucleation, not an established explanation of how this particular repository performs" (CLAIM-303). And "saved effort is" not "better reasoning. A filed answer to an objection can be wrong, and can stop being right" (CLAIM-303).

## 3.3 Filing under uncertainty

The break-even rule assumes n is known. Usually it is not. The record holds a demonstrated answer for that case, taken from the rent-or-buy problem in online algorithms: "Where reuse cannot be forecast, recurrence weighted by reconstruction cost is the filing criterion, not only evidence for one: filing at the first use at which reconstructing again would take the overpayment past the cost of filing is within 2 − (c_a + u)/c_r of the hindsight optimum on every sequence of uses, at most twice, and no deterministic rule without foresight guarantees materially better, under fixed known costs, with staleness left out and the cost of recognizing what a filed argument answers taken as fixed" (CLAIM-308, Active, demonstrated).

The statement carries its own scope, and each part of it matters. The costs are fixed and known. Staleness is left out: "The theorem forbids stale reads rather than pricing them", so CLAIM-303's added term "is outside the result" (CLAIM-308). Recognition is taken as fixed (§3.4). And the bound is for deterministic rules: a randomized rule "is known to guarantee e/(e − 1) ≈ 1.58 in expectation for rent-or-buy (Karlin, Manasse, McGeoch and Owicki)", a source the claim says "The record does not hold" (CLAIM-308). What survives these limits is a principle: without a forecast, the right signal for whether to keep something is how much has already been spent re-deriving it, not merely how often it recurred. A rarely recurring result that is very expensive to rebuild can deserve keeping before a frequent cheap one; A11 makes the same point, that "a rare, expensive-to-reconstruct argument might deserve persistence more than an often-repeated trivial observation" (CLAIM-303, quoting A11).

## 3.4 Recognition precedes reuse

A stored result helps only if someone can tell that it answers the question at hand. The record holds, as a proposed claim, that this is not a fixed per-use price: "Reusing a filed argument has a recognition cost that a fixed per-use price leaves out: certifying that stored answers cover a new question is NP-complete even for conjunctive queries, grows with the number and size of the stored definitions rather than being a constant per item, and is undefined for an item filed without a statement of what it answers, so each filing raises the cost of later reuse and per-item break-even decisions are not independent" (CLAIM-314, Proposed). The source is Levy and colleagues' analysis of answering queries using stored views, which the record holds as a reading: a stored view can be used in an equivalent rewriting exactly when its body maps homomorphically into the query's, and finding a rewriting is NP-complete for conjunctive queries without comparisons (LIT-1100).

The claim's own limits are severe and must be kept. The hardness "is worst case, in the size of short definitions, and the stored data does not enter. The authors expect polynomial methods to cover many practical cases. Most of the record's reuse is a lookup by code, not a search for what covers a question" (CLAIM-314). Partial reuse is not hard: a maximally contained rewriting can be built in polynomial time, and only certifying exact coverage is hard (CLAIM-314). And for arguments in prose, "coverage is not shown to be decidable, let alone in NP. The formal case is a floor on the difficulty, not a model of it" (CLAIM-314).

What the section takes from it, at its Proposed standing, is the structural point and not the complexity result: an item filed without a statement of what it answers cannot be recognized as answering anything, and each filing can raise the cost of finding the others. The second half has an outside echo the record holds in its cost model, where a store imposes "added retrieval cost ... on other demands" (CASE-326, the term "spill").

## 3.5 Four grounds for keeping something

A count of how often an item is retrieved prices only one of the reasons for keeping it. The record holds the separation: "A governed record can have four distinct grounds for keeping an entry: recurring economy (it is reused often enough to repay its upkeep), operational feasibility (a later task could not reconstruct it within its budget), corrective readiness (it is needed only when a premise is challenged) and historical accountability (it shows how a commitment developed); reuse frequency against cost prices the first, and the other three are priced by what the record could not do at the rare demand if the entry were gone, which a frequency count does not see" (CLAIM-1594, Active, in ChatGPT's wording). It does not claim the four are exhaustive, and it does not say that rarely retrieved entries should all be kept, since "Each ground has its own cost" (CLAIM-1594); how the last three are to be priced "is open" (CLAIM-1594).

The four grounds connect the economics of this section to the arguments of the others. Operational feasibility is §1's situated feasibility. Corrective readiness and historical accountability are the subject of §6. And the observation that a frequency count does not see three of the four is the reason an evaluation by usage alone misjudges a memory (§10), and the reason a memory that forgets by its own usage can confirm its earlier choices (§9.5).

## 3.6 One model of stored work

The record's most complete accounting prices three quite different memories with one set of terms (CASE-326, Active, an executed study with illustrative values). Two routes meet a stream of demands: compute each time, or build a store once, keep it, and read it back, falling back to computing when the store does not serve or is wrong. Its terms, "fixed before any case was priced" (CASE-326), are:

| term | meaning |
|---|---|
| F, λ_F | construction, and the price of work at the moment it is paid |
| U | upkeep over the store's life |
| π | predictability: the chance a demand is one the store serves |
| ρ, miss | retrieval per served demand (recognizing, searching, reading), and the cost of finding out it does not serve |
| v, δ | verification per use, and the chance it catches a wrong result |
| σ, L, R | chance the stored result is wrong for this demand (staleness or bias), loss if used undetected, revision when caught |
| ε | erosion: rise in the on-demand cost, paid whenever the store route falls back on it |
| spill | added retrieval cost the store imposes on other demands |
| c, σ_A, L_A | the on-demand route's cost, chance of error and loss |
| λ, B | price of work at the moment of a demand, and the work available for it then |
| party | who pays each item |

(Terms and meanings as CASE-326 states them.)

"Per served demand the store route costs ρ + v + σ[δ(c(1+ε) + R + σ_A L_A) + (1 − δ)L]; an unserved one costs miss + c(1+ε) + σ_A L_A" (CASE-326). Three verdicts are reported apart: feasibility, the chance a demand is met correctly within its budget; lifetime cost; and distribution, the same totals by party (CASE-326).

The study reports three results it says "do not depend on the illustrative values" (CASE-326). First, with every demand served (π = 1) and work priced flat, a store built for four uses repays itself only if building it costs less than the reads it saves; "where it does not, the bugs pay through λ or B or not at all" (CASE-326), which is §1's point that some memories pay by moving work or fitting a deadline and not by reuse. Second, erosion "is weighted by the chance of falling back, (1 − π) + πσδ (CLAIM-892), so it matters where predictability is low and not where it is high" (CASE-326). Third, "A cheap construction at the moment of a demand (the found brick) and a construction at a quiet moment (the bugs) are the same term, λ_F F" (CASE-326).

At its illustrative values, the filed-argument case reduces to CLAIM-303 exactly, and then shows how fragile the saving is: "Staleness priced (σ = 0.1, δ = 0.5, L = 60, R = 5, illustrative) turns a saving of 11 into a loss of 1 at three uses", and recognition by search, upkeep and a small spill onto other reuses "take it to break-even exactly at three" (CASE-326). The first of these is the one this work leans on: in a memory whose stored results can go wrong without notice, a store that looks like a saving under the simple accounting can be a loss once the chance and cost of undetected error are priced.

What the study says it cannot show is as important: "Any measured cost"; "That the terms are complete", with two strains noted (staleness correlated across a whole episode, and a store that prompts a demand as well as answering it); and "Anything about the record's own filings" (CASE-326; CLAIM-891).

## 3.7 Erosion of what the store replaces

A store that does a task for its user can weaken the user's ability to do it unaided. The record holds the cost term: "Erosion of the skill a store replaces costs, per demand, the skill's price times the chance that the demand falls back on it plus the share of the skill that checking the stored result repeats: it weighs little where demand is predictable, the store rarely wrong and checking cheap, as with a cockpit's speed bugs, and most where reuse cannot be forecast or checking re-derives, as with a filed argument" (CLAIM-892, Active, demonstrated). Its scope: ε "is a rate the formula weights, not estimates; no reading on the record measures it"; erosion could also lower the chance that checking notices a wrong result, "a second-order path the formula leaves out"; and the model holds ε constant, while "in Risko and Gilbert it grows with reliance" (CLAIM-892).

Risko and Gilbert's account of cognitive offloading is held as a reading (LIT-1059): offloading is "the use of physical action to alter the information processing requirements of a task in order to reduce cognitive demand"; the choice to offload follows beliefs about internal versus external strategies, tracks objective demand but can be wrong, and feeds back through lost memory and changed confidence "into a drift toward external reliance"; and people "offload where it gives nothing", so "when it pays and when people do it come apart" (LIT-1059). The reading also records that it "reports no effect sizes and gives no cost formalism" (LIT-1059).

The erosion term is the economic face of a claim §9 develops normatively: support that does the work for its user can leave the user less able later, and so has to be assessed by the capability trajectory it produces (CLAIM-675, Active, demonstrated in a model).

## 3.8 Work transferred

§1 gave the claims office: a form that makes the office's work cheaper by making the claimants' work dearer, saving no work in total (CLAIM-760). In the cost model this is the term "party": "who pays each item" (CASE-326). The consequence for evaluating memory is direct. A memory's efficiency "depends on the boundary of the system whose costs are counted" (CLAIM-760). A personal assistant's memory that is cheap for its provider because it asks its user to restate their circumstances in the provider's categories may be dear for the user. The study prices one version of this for the record's own practice: counting only the session's work, the filing case breaks even at 1.7 uses; "counting the owner's review at four times the session's price, 3.3 (loss 4)" (CASE-326, illustrative). The boundary of the accounting changed the verdict.

The motivating draft draws from this the normative significance this work develops in §§7 and 9: categories that minimize the provider's cost can do so by moving representational work onto the user, and the user may "become increasingly skilled at translating their activities into the supported categories" (the sketch, A62 §9.20). That is the sketch's statement, not a held claim.

## 3.9 Acquisitions valued by what they do to later ones

The accounting so far values a memory by what it saves on a fixed set of demands. The record holds a demonstrated reason this can rank memories wrongly: "An acquisition can be worth making for what it does to the cost of other acquisitions: valued only by its own savings on a fixed task distribution, a learning step that lowers the cost of a later one can show a loss, and the ranking of learning policies can reverse once its effect on later acquisitions is counted" (CLAIM-756, Active, demonstrated).

The construction (CASE-295, Active, stipulated): a procedure P costs 4 to acquire and saves 2 on the one question it serves; a second competence Q saves 3 on each of three later questions, and costs 10 to acquire from scratch or 1 if P is already held.

| policy | cost | savings | net |
|---|---|---|---|
| nothing | 0 | 0 | 0 |
| P alone | 4 | 2 | −2 |
| Q alone | 10 | 9 | −1 |
| P then Q | 4 + 1 | 2 + 9 | +6 |

"A rule that acquires a competence only when its own savings exceed its own cost rejects P and Q both and acquires nothing; the best policy acquires both, P first" (CASE-295). It "shows that the ranking can reverse. It does not show how often such structure arises, or how a learner would know Q is coming" (CASE-295).

For memory, the consequence (the drafter's application) is that a distinction can be worth keeping for what it makes cheap to learn next, even when it saves nothing on present demands. A memory evaluated only on its present savings will under-value such distinctions systematically. This is the economic half of §5's separation of operational from developmental adequacy.

## 3.10 The cost of changing the organization

The terms so far price a store under a fixed organization. The last term prices changing it.

The motivating draft decomposes it, schematically: the cost of amending a grammar G to G′ "can include" design of the new grammar, migration of retained objects, verification of the transformations, coordination of dependent procedures and participants, and the loss of capabilities that cannot be preserved through the transition, with the caution that "The terms need not be independent" and "The equation supplies a decomposition of the relevant work rather than a universal additive model" (the sketch, A62 §9.15.2). The record holds no entry for the decomposition. Its significance, in the sketch's words, "is that the cost of changing a classification can depend extensively upon the organization subsequently built around it" (the sketch, A62 §9.15.2), because "The cost of amendment can increase through successful use" (the sketch, A62 §9.15.1).

The sketch's numerical illustration is quoted on the record: adding an object under the schema costs one unit, changing the schema fifty "because existing operations depend upon it", so "The memory can become increasingly populated while remaining insufficiently expressive" (CLAIM-1639, quoting A62 §9.15.6). Each decision to force a new object into an old category is locally economical; their accumulation can leave the memory less adequate to the activity it serves. This is the owner's entrenchment clause made concrete: "If revising a schema is vastly more expensive than adding another record under the existing schema, inquiry may remain trapped in a locally convenient representation" (CLAIM-475, as ARG-280 quotes it).

Two held results give the cost of change its exact form.

The first is that the resources needed to reach a configuration are not the resources needed to hold it. "For a fixed architecture and one resource that must be held at each moment, the resource threshold for reaching a target configuration need not equal the resource requirement of the target: it is the least, over admissible transition paths, of the peak requirement along the path, and it is infinite when no admissible path joins the two" (CLAIM-571, Active, demonstrated). Its scope is important: "The construction is formal; an organizational configuration space with a holding requirement is A's model, not something the record has measured" (CLAIM-571). The extra resource a transition needs has a name, reconfiguration slack: "the temporary resources a system needs to move between two configurations it can each hold, beyond what holding either one requires, while keeping specified commitments" (TERM-106, Active). And its corollary: "cutting the resource an organization holds toward what holding its present configuration requires leaves that configuration feasible and removes exactly the transitions whose threshold lies between the old holding and the new, so that at the limit the organization can still hold where it is and can reach no configuration whose transition carries any reconfiguration slack" (CLAIM-679, Active, demonstrated). It does not say efficiency is bad: "Not unlimited reserves. Not inefficiency for its own sake" (CLAIM-679, quoting A).

The second is the owner's generalization of overfitting to the developmental case: "relative to a declared family of later acquisitions lying outside the training task distribution, continued stabilization of a learner can keep improving its present objective while raising the budget it needs to acquire that family to a declared reliability with its held capabilities kept above a declared floor, so collateral forgetting counts as part of the cost" (CLAIM-758, Active, the owner's thesis at U22, in A's general form). It "is a failure only relative to that family and horizon" (CLAIM-758). Its version 2 notes what it still lacks: "a case where present performance rises, the constrained cost of a declared out-of-distribution family rises with training time, and forgetting is measured, all in one run" (CLAIM-758).

For memory, the motivating draft calls the analogue "an architectural analogue of the overconsolidation hypothesis" that "supplies a research question rather than a demonstration that the same learning dynamics govern both systems" (the sketch, A62 §9.15.5). §5 states the demonstrated piece of that question, and says why it is not overconsolidation in CLAIM-758's sense.

## 3.11 Consequences that do not depend on the values

Collected, and stated as this drafter reads them:

1. **Memory is not a cache.** A cache is valued by hit rate under a fixed workload. A memory is valued also by what it makes feasible within a deadline (CASE-326), by the errors it preserves (CLAIM-303), by the skill it erodes (CLAIM-892), by whose work it moves (CLAIM-760), and by three grounds for keeping that a frequency count does not see (CLAIM-1594).
2. **Present savings do not rank memories.** A distinction can be worth keeping for what it does to the cost of later acquisitions even when it shows a loss now (CLAIM-756, CASE-295).
3. **The cost of changing a memory's organization can grow with its success**, and the resources a change needs are the peak along its path, not the cost of the end state (CLAIM-571, TERM-106, CLAIM-679), so an organization run at the cost of holding its present memory can lose the ability to change it.

None of these says that any particular memory pays, that any real memory has these cost structures, or that keeping more is better. Each is a reason the evaluation of a memory cannot be done by one number, and §10 returns to what that implies.
