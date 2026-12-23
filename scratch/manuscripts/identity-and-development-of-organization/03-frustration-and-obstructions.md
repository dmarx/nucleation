<!-- scratch/manuscripts/identity-and-development-of-organization/03-frustration-and-obstructions.md -->

# Part III. What an organization cannot do together, and how it comes to see why

## 6. Frustration

### 6.1 The primitive is frustration, not distress

Part II described how an organization accumulates capability. This part describes the obstruction development works against. An organization can maintain requirements that cannot be jointly realized, and it can do so without any process that represents the fact. A52's draft states the point that makes this the right place to start: "A system can maintain requirements that cannot be jointly realized without possessing a process that explicitly represents their incompatibility" (A52 §4.2). And it gives the methodological reason: "We should not assume the existence of the very process capable of identifying a problem when explaining how that process could develop" (A52 §4.2).

The record's claim is interpretive and Active:

> The primitive for an organization's regulatory difficulty is frustration, not distress: a relation between maintained, consequential demands and the incompatibilities, constraints or countervailing processes that limit their realization, independent of strain, the burden of sustaining activity, and distinct from distress, a possible integrated response to either (CLAIM-368)

The term is defined by a failure of joint realizability: "frustration, of an organization's demands: the failure of the demands it maintains to be jointly realizable under its admissible transformations and its governance" (TERM-060).

A52 keeps four relations apart (A52 §4.2), and the draft adopts the four as A's analysis, each with the entry that holds it:

- **strain**, the resources or regulatory effort needed to maintain a requirement;
- **structural frustration**, the absence of an admissible realization of a declared collection of requirements (TERM-060; CLAIM-347);
- **realized shortfall**, the failure of an actual realization to meet a requirement (CLAIM-357);
- **distress**, a possible integrated response to strain, incompatibility or shortfall (CLAIM-368).

They come apart in every direction. A demanding activity can be highly strained and realizable; an organization can hold incompatible requirements with no unified distress response; a failure can occur where an adequate realization was available; a process can show distress without correctly identifying what generates it (A52 §4.2). CLAIM-368's limits record a correction that matters: strain and frustration were once read as exclusive, and a review relayed by the owner made them independent dimensions, so that "a demand can be frustrated with little effort spent or met through heavy strain, and an organization can be both or neither" (CLAIM-368). The claim is not that a frustrated organization feels anything; the candidate conditions "don't establish consciousness, suffering, or moral standing" (CLAIM-368, quoting A33 §7). Nor that frustration is bad: "a good organization may correctly prevent an unreliable process from taking control" (CLAIM-368, quoting A34).

### 6.2 Frustration is ordinal before it is a quantity

Frustration needs demands with acceptance conditions, and then it is a fact about which sets of demands have a common realization:

> Frustration among an organization's demands is an ordinal fact before it is a quantity: the jointly satisfiable sets of demands form a downward-closed complex whose minimal non-faces are the minimal conflicts, relief is strict enlargement of that complex for the same declared demands, reorganizations that relieve different conflicts are incomparable, and dropping or suppressing a demand is not relief (CLAIM-347)

Three features of this statement carry the rest of the work.

**Downward closure.** If a set of demands is jointly satisfiable, every subset is. So the jointly satisfiable sets form a simplicial complex, the compatibility complex, and the conflicts are the sets just outside it, its minimal non-faces.

**Relief is enlargement, for the same demands.** An organization relieves frustration only when a set of its original demands that had no common realization comes to have one. Changing the demands does not count: "dropping or suppressing a demand is not relief" (CLAIM-347). A further claim says against what reference relief is judged: "Relief of an organization's frustration must be judged for an identified organization against a fixed reference set of its original demands, under an explicit correspondence between earlier and later demands: a demand excised or suppressed has changed the comparison and has not been satisfied, an endogenous revision of what the organization maintains is a transformation of it and not relief" (CLAIM-361). Section 9 returns to this, because it requires identifying the organization across the change.

**Reorganizations can be incomparable.** Two reorganizations that relieve different conflicts enlarge the complex in different directions, and neither need contain the other. A partial order does not choose, and CLAIM-347 says so: weakening the output to a partial order "does not eliminate the practical problem of selecting an action when alternatives remain incomparable" (CLAIM-347, quoting A37).

The claim's defeater is a kind of demand that has no acceptance condition except through a common scale with other demands (CLAIM-347). Demands of the form "improve as much as possible" are the pressure point. The draft notes this as a scope condition: what follows applies to demands with acceptance conditions, and the work does not argue that every organizational demand has one.

### 6.3 Frustration can be higher-order

A52's three-demand construction shows why pairwise diagnostics are not enough (A52 §4.5.1). Take three binary variables a, b, c and the demands A: a = b, B: b = c, C: c ≠ a. Every pair is jointly realizable: A and B by setting all equal, A and C by a = b with c different, B and C by b = c with a different. The three together are not, since A and B imply a = b = c, which contradicts C. The compatibility complex contains every singleton and every pair and not the triple: "Its geometric realization is the boundary of a triangle rather than a filled triangle" (A52 §4.5.1). A diagnostic that examined only pairwise incompatibilities would find no conflict.

The construction is A's and is elementary; the draft uses it as the simplest witness of what CLAIM-347's minimal non-faces can be. The general lesson for organizations is the drafter's: an organization that audits its demands two at a time can certify each pair compatible and still be unable to meet all its demands at once. The audit was not wrong about any pair. It was asking a question too small for the obstruction.

A related demonstrated result shows that the familiar continuous diagnostic of conflict misleads in the same way. Whether several objectives share a strict first-order descent direction, 0 ∉ conv{gᵢ}, "is invariant under smooth invertible reparameterization, while the sign of a Euclidean gradient inner product is not, and a negative inner product does not exclude common descent" (CLAIM-366). Pairwise cosines between gradients are chart-dependent; the shared-descent test is not.

### 6.4 A quantitative refinement, and what it certifies

The ordinal fact has a cardinal refinement for local, linearized demands. On a norm-ball update set the local frustration residual "Φ_r = min over ‖d‖ ≤ r of max_i(ε_i + g_iᵀd) equals the maximum over the simplex of Σλ_iε_i − r‖Σλ_ig_i‖_*, so infeasibility of the declared improvements has a certificate, and any admissible actual update exceeds Φ_r by a nonnegative governance regret" (CLAIM-365, demonstrated). The multipliers λ certify the difficulty; "these dual multipliers are not endorsement weights" (CLAIM-365, quoting A35). And the residual's sign survives a consistent rescaling of the gᵢ and εᵢ together while its size does not, so its magnitude means nothing without units (CLAIM-365).

The residual separates three things an aggregate performance measure merges. "A positive residual says no admissible update meets every declared requirement, a positive regret only that the actual update's worst residual exceeds the best achievable, which can hold while every requirement is met, and actual violation needs regret above the negative residual; aggregate performance does not tell infeasibility from realized violation" (CLAIM-357). So structural frustration, governance regret and realized violation are three facts, and an organization's record of failures cannot tell the first from the third.

### 6.5 Scarcity and structural incompatibility are different obstructions

The decisive distinction of this section is between demands that cannot be met because resources are short and demands that cannot be met at any budget. The record holds it demonstrated:

> Indexing the compatibility complex by a resource budget gives a complex that grows with the budget and never exceeds the complex with no budget, so a set of demands outside the unbudgeted complex is structurally frustrated at every budget, and one inside it but outside the complex at budget b is frustrated only relative to b, short of resources and not structurally frustrated (CLAIM-586)

The witness is the shared-parameter case: "Two incompatible quadratic demands on one shared parameter, L₁ = (θ − 1)² and L₂ = (θ + 1)², frustrated at θ = 0 for every update budget" (CASE-115). Both demands ask for strict improvement over θ = 0; the first is met on 0 < θ < 2 and the second on −2 < θ < 0; the acceptance regions are disjoint, and no larger step size helps (A52 §4.13). In the residual's terms, the residual is ε for every budget (A52 §4.13.1).

A52 draws the practical consequence, and the draft adopts it as A's: "A larger computational budget can improve search within an established representation. It cannot independently supply distinctions excluded by that representation" (A52 §4.7.3). And: "The resource account therefore motivates investigating the kind of obstruction present before determining which capacity should be expanded" (A52 §4.7.3). CLAIM-586's own qualifier is load-bearing, and the draft keeps it exactly: money can buy new configurations and new acceptance sets, but that is "a change of architecture, and the claim says nothing about it" (CLAIM-586).

Two further separations from the record belong here. Possibility and realization are different dimensions: a regime's compatibility complex "says which sets of public demands some attainable history meets", the probability of meeting them under a model of participants' behaviour "says how reliably the regime selects such a history", and "a regime can improve either without the other" (CLAIM-1193). And feasibility is one of three independent obstructions: "Feasibility, aggregation and epistemic coordination are independent obstructions to an organization's realizing its demands: each can occur with the other two absent" (CLAIM-346), with the independence holding "when the demands are the constituents' own acceptance conditions and the procedure is held separately" (CLAIM-346). This work is about the first of the three. Aggregation and coordination are other works' questions.

### 6.6 Whose demands, and how they come to be recognized

The outline flags the question this section cannot answer: whose demands are these? The compatibility complex is relative to a declared set of demands, and A54 §5.3 says their normative status "cannot be recovered from the geometry of their satisfaction regions alone" (cited in the outline). That is Work VII's question, and the draft leaves it there.

What the draft can say is how the set of recognized demands interacts with frustration, because a demonstrated result makes it uncomfortable. "For a fixed arrangement, expanding the recognized demand set cannot improve conjunctive compliance and cannot decrease the count of recognized violations; where governance penalizes newly recognized violations without rewarding their discovery, an organization may acquire an incentive not to improve its identification of its obligations" (CLAIM-662). The premise is CLAIM-347's downward closure. So recognizing more of what an organization maintains can only reveal more frustration, and an evaluation that punishes the revelation punishes inquiry. CLAIM-662 says nothing about whether any organization behaves this way.

The open question at this point is how a transient conflict becomes a persistent regime of frustration: "When do conferral dynamics turn a transient conflict among an organization's demands into a persistent regime of frustration, and can the condition be stated in an architecture-sensitive update geometry such as modular duality's?" (QUESTION-124). The next section takes up what an organization can do once a frustration does persist.

---

## 7. The individuation of obstructions

This is the section the record attests as §6 of the prospectus (ADR-169), and its member claim is CLAIM-1627.

### 7.1 An obstruction that belongs to a cycle

A52 builds the case in which an obstruction has the clearest identity across its local appearances (A52 §4.10). Let a finite oriented graph have a scalar value x_v at each vertex, a local context, and a preferred difference a_e on each edge, so that exact compatibility is x_v − x_u = a_e, or Dx = a with D the incidence operator. Every single edge requirement can be met, and on a forest all can be met together. On a cycle the actual differences telescope to zero, so exact compatibility requires the oriented sum of the preferred offsets around every cycle, its holonomy, to vanish. "The obstruction belongs to the cycle" (A52 §4.10.1).

With tolerances the record holds the exact statement, demonstrated:

> On a finite graph of contexts whose overlaps carry preferred real offsets a and tolerances δ_e ≥ 0, an assignment within every tolerance, |Dx − a| ≤ δ, exists exactly when no cycle's holonomy exceeds the sum of its tolerances; with every δ_e > 0 the least uniform enlargement of the tolerances that admits one is the largest ratio, over simple cycles, of holonomy to summed tolerance, so the obstruction is certified by a cycle; the feasible allocations of tolerance depend on the offsets only through their class in H¹, so local adjustment can move a mismatch among the overlaps of a cycle and never remove it; and an evaluation that omits one overlap of every witnessing cycle reports a compatibility that does not hold (CLAIM-538)

A's draft gives a number to fix ideas: a triangle whose oriented offsets sum to 1.2 with edge tolerances summing to 0.9 needs its tolerances enlarged proportionally by at least 4/3 (A52 §4.10.3). And it adds the caution the draft keeps: the ratio "does not establish that increasing those tolerances is an appropriate response. That would require an account of the significance and warrant of the original requirements" (A52 §4.10.3).

### 7.2 Invariant under recentering

The step that makes the obstruction an object, and not only a failure, is its invariance. Recenter the local descriptions by a vertex assignment h: the offsets become a′ = a + Dh and the assignment x′ = x + h. Then the residual Dx′ − a′ = Dx − a is unchanged, and for any circulation c, cᵀa′ = cᵀa (A52 §4.10.4). "The cycle obstruction is invariant under the recentering" (A52 §4.10.4, which CLAIM-1627 quotes). The compatibility condition and its certificate depend on a only through its class modulo the image of D, the class [a] in H¹(G; ℝ).

A's proposition states the organizational content: "Local adjustment can redistribute an incompatibility's residual without relieving the incompatibility when the generating obstruction is invariant under the available adjustments" (A52 §4.10.4). The obstruction "is not identified solely with the edge currently displaying the largest mismatch. It is identified through a relation that survives changes in the location of that mismatch" (A52 §4.10.4).

### 7.3 The member claim

The record's claim joins the invariance to a criterion of individuation:

> On a graph of contexts whose overlaps carry preferred offsets, the class of the offsets in H¹ meets the criterion for an individuated obstruction wherever the offsets persist while the local assignments turn over: it generates every edge residual, every recentering leaves it unchanged while moving the mismatch among the overlaps, and identifying it predicts what a run of local repairs would miss, that only a change of the offsets outside the image of D, or of the tolerances, can relieve the incompatibility, while every local adjustment only redistributes it (CLAIM-1627)

The criterion it meets is general and interpretive:

> A recurring obstruction among an organization's demands is individuated, and is more than a series of local failures, when a distinguishable relation among requirements and mechanisms generates its manifestations, that relation persists while they turn over, and identifying it supports predictions, explanations or interventions that treating each manifestation separately would miss; duration is neither necessary nor sufficient, and the criterion is relative to the inquiry (CLAIM-1600)

The fit is exact, clause by clause. The generating relation is the class [a]. It persists while the manifestations turn over, by the hypothesis that the offsets persist while the assignments change. And identifying it supports an intervention that case-by-case handling would miss: a run of local repairs, each recentering one context to fix the edge currently in violation, can move the mismatch around the cycle indefinitely and never remove it, while the class says at once that only a change of offsets outside im D, or of the tolerances, can.

Two limits are part of the claim and the draft keeps both. The class is individuated in TERM-088's descriptive and dynamical senses, "as CLAIM-1600 says"; it is not an agent or self-maintaining: "We do not imply that the obstruction thereby becomes an autonomous agent" (CLAIM-1627, quoting A52 §4.11.4). And not every obstruction has a class: "Not every compatibility complex supplies the additional correspondence maps required for a sheaf or cohomological interpretation", and "An arbitrary minimal non-face should not be described as a topological obstruction without establishing the relevant structure" (CLAIM-1627, quoting A52 §4.10.5). So the three-demand obstruction of section 6.3 is a minimal non-face and is not, without further structure, a cycle class. CLAIM-538 itself declines the link between minimal non-faces and cycle obstructions (CLAIM-538, under its limits).

### 7.4 Suppression of evidence conceals the obstruction

The last clause of CLAIM-538 is the one an organization is most likely to meet in practice: "an evaluation that omits one overlap of every witnessing cycle reports a compatibility that does not hold". A52 says what has changed and what has not: if the remaining graph is a forest, all retained requirements can be satisfied exactly, and "The original collection of requirements has not become jointly realizable. The distinction being evaluated has changed" (A52 §4.10.5). "An organization can improve its measured performance by changing which relationships are represented" (A52 §4.10.5).

The record holds the organizational form of the omission clause: where a legibility regime selects which contests are admitted or recorded, "an acyclic record, even a persistent potential, can be the product of selective contestation, so observed coherence is not evidence that the organization's perspectives are integrated" (CLAIM-448, Active, interpretive). The drafter joins this to section 6.6. CLAIM-662 says that recognizing more demands can only reveal more violations; CLAIM-538's omission clause says that recognizing fewer overlaps can hide an obstruction entirely. Together they say that an organization's view of its own frustration is monotone in what it chooses to represent, in the direction that rewards representing less. This is a join of the draft, listed in section 11, and it bears on Work II's question of which distinctions an organization must keep.

### 7.5 From recurring failures to an individuated obstruction

A52 turns the construction into an organizational story, and the draft keeps it as A's illustration (A52 §4.11). A producer maintains several commitments about access to a shared capacity. Particular conflicts arise as consumers use them. The producer can resolve each locally, postponing one, substituting for another, acquiring temporary resources. "The next conflict can involve different consumers and different activities. The manifestations change. Nevertheless, the same relationships among commitments, capacity and scheduling may continue generating conflicts" (A52 §4.11).

Three points from A's development, each with the entry that holds it, make this rigorous enough to use.

**The rate difference is what makes the object visible.** In A's minimal temporal construction, a violation indicator v_t = V(d_t, C_t, M_t) depends on fast-changing demands and slowly changing commitments and mechanisms, and over a window in which C and M are nearly fixed the violation rate p(C, M) depends on the maintained organization (A52 §4.11.1). The observation window lies between the two rates: "long enough to encounter variation among manifestations, but short enough for the candidate generating organization to remain sufficiently stable", and "This is a finite-timescale argument. It does not require an asymptotic separation of rates" (A52 §4.11.5). This is section 5's CLAIM-478 at work: the persisting relation is available as an object over the window between the rates. The record states the organizational form as the owner's: "development is the accumulation of constraints, and recurring obstructions among the accumulated demands become individuated through rate differences, so a service simple at the level of one transaction becomes complex once it must keep commitments to many heterogeneous consumers over time" (CLAIM-1599, Active, interpretive). And A's caution is CLAIM-478's: "Rate differences do not independently establish which relationship should be individuated" (A52 §4.11.5).

**The same symptom can conceal different obstructions.** Two service organizations each show ten per cent delayed delivery; in one the delays come from a recurring capacity shortage, in the other from a scheduling procedure that fails to coordinate sufficient capacity. "Their observed failure rates are identical. Their obstructions differ" (A52 §4.11.2). Adding capacity relieves the first and not the second; changing the scheduling procedure relieves the second and not the first. This is CLAIM-586's distinction between scarcity and structural incompatibility, seen from outside, and it is part I's matched-behaviour problem in another register: the aggregate does not identify what generates it.

**Individuation is by intervention, relative to a declared criterion.** A stronger criterion of obstruction identity concerns interventions on the proposed generating relationship: add capacity holding the commitments and mechanism fixed; change the coordination procedure holding capacity and requirements fixed; introduce a previously unavailable distinction holding the requirements fixed (A52 §4.11.3). The relationship "is individuated relative to a declared explanatory criterion and a collection of relevant perturbations", which A's draft ties to the record's account of individuation without a presupposed unit (CLAIM-529): a candidate obstruction can be declared for investigation without assuming it has the identity being tested. And by CLAIM-405 the verdict, once the criterion is declared, can be false.

### 7.6 The gap: a case where identifying the class changes what is done

The outline names the gap exactly: CLAIM-1627's defeater, "a graph, offsets and tolerances in which the class is fixed while the assignments turn over, yet identifying the class predicts nothing about which interventions relieve the incompatibility that treating each edge residual separately would not" (CLAIM-1627), is untested, and the work needs a case where identifying the class changes what the organization does. The record holds the corresponding lead: "Construct a case where repairing a recurring obstruction as a class beats repairing each instance" (LEAD-342, Open), which CLAIM-1600 names as the test that would separate an individuated obstruction from a run of failures.

The lead has a first instance, in a different model. Where challenges arrive faster than review can resolve them and a review of a challenge that stems from a defective rule can correct the rule and resolve up to k pending challenges of its class, "the share of challenges that can be resolved in time rises from μ/λ to min(1, kμ/λ) when every challenge is of the class, and to at most min(1, q + μ/λ − q/k) ... when a share q is", so "identifying the class pays as a change of corrective organization, and it pays in proportion to the share of challenges the class generates" (CLAIM-1638, Active, demonstrated; it corroborates CLAIM-1600 and calls itself "the first instance for LEAD-342"). So the record already holds a case in which identifying the class changes what is done and what it achieves. What it does not hold is the case in CLAIM-1627's own setting, a cycle of contexts with persisting offsets, where the class is a holonomy rather than a defective rule, and that is the case CLAIM-1627's defeater names.

The draft does not run that case. It states what the case must contain, as a design and in the drafter's words, so that the claim's standing is clear:

1. **A cycle of contexts with persisting offsets and turning-over assignments**: for instance, three teams whose interfaces each carry a preferred offset, with nonzero holonomy against the summed tolerances, and assignments re-chosen at each period.
2. **Two repair policies at matched budget.** A local policy repairs, at each period, the edge currently in worst violation by recentering one context. A class policy, given the holonomy, spends the same budget on changing one offset outside im D, or one tolerance, once.
3. **The prediction, stated in advance.** CLAIM-538 implies that the local policy's worst residual, measured against its edge's tolerance, never falls below the largest holonomy-to-tolerance ratio, whatever its schedule, while the class policy's residual falls to zero once the class is changed enough. If the local policy matches the class policy, CLAIM-1627's defeater is met.

That prediction is a consequence of a demonstrated claim, so in the model it is not in doubt. What the case would add is the organizational step CLAIM-1600 requires: that an organization treating the residuals one at a time is in fact doing the local policy, and that one that identifies the class can do the class policy at no greater cost. That step is interpretive. CLAIM-1638 shows it pays in a model of review in which case-by-case resolution is stipulated as the alternative; that any organization's case-by-case handling is in fact the local policy is untested, and it is where the work is weakest.

### 7.7 What the individuation of an obstruction makes possible

Once an obstruction is distinguishable, the object of the organization's activity can change. A's draft puts it as a change of question: from "How should the producer accommodate this particular request?" to "What organization of scheduling would accommodate this class of requirements across subsequent requests?" (A52 §4.12). "The first question concerns a realization within the present organization. The second concerns the acquisition of a different organization through which subsequent realizations would occur" (A52 §4.12).

That is where part II and part III meet. A's draft makes the connection with section 4's accounting: if fresh negotiation costs c_r per conflict, and a scheduling mechanism costs F to develop and maintain and reduces later resolutions to a units, then the acquisition saves total work when F + na < n·c_r, and "It can also make previously unavailable schedules realizable within a binding operational budget before its acquisition cost has been recovered" (A52 §4.12.1). So the individuated obstruction is what makes stored work aimable: it says which class of later tasks the acquired mechanism will serve. Two entries already say parts of this. CLAIM-1638 (Active) gives the gain of a class repair as proportional to the share of later demands the class generates, which is the "known shape" in a queueing model; and CLAIM-1602 (Active) says that a memory should keep unresolved obstructions "as objects of their own", and that "the retention pays only where expected recurrence and reuse cover its cost". Whether a system itself acquires such a representation, and whether it "enable[s] transferable relief beyond what local repair or ordinary adaptation achieves", is QUESTION-578 (Open). The drafter states this as a join (section 11): **CLAIM-761's stored work is invested well exactly when it is aimed at a class CLAIM-1600 individuates**, because only then does the "distribution of later demands" CLAIM-761 makes its gain conditional on have a known shape. Section 8 takes up what the acquired mechanism is.
