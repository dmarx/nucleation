<!-- scratch/manuscripts/cost-structure-of-possibility/02-realizability-and-nucleation.md -->

# Capability under a budget, and organization that changes the cost of organization

## 4. Resource-bounded realizability and the emergence of capabilities

### 4.1 A capability repertoire

Let M_t be a system's accumulated organization at time t. For a target outcome y, the sketch defines the least reliable realization cost

  c*(y | M_t; T, ρ) = inf { C(π) : π admissible, P_π(y achieved by T | M_t) ≥ ρ },

where π ranges over admissible procedures, T is the available time and ρ the required probability of success, and the cost is infinite if no procedure meets the conditions. For a budget B the affordable repertoire is

  𝒦_B(M_t) = { y : c*(y | M_t; T, ρ) ≤ B }.

This is a model of resource-bounded capability: the outcomes the system can reliably realize with its present organization. In the sketch's antecedent, "The organization is not itself the capability set. It is part of the mechanism determining the capability set." A change from M to M′ expands the repertoire exactly when it brings some target from c*(y | M) > B to c*(y | M′) ≤ B. No physical law has changed; what has changed is how the available resources convert into outcomes.

The frame is the record's. A constrained system is characterized by "a repertoire of realizable processes, indexed by resources and dependent on its architecture, rather than its set or space of states" (CLAIM-576, interpretive), and the record's term for the object is a resource-bounded constraint system: architectures, the configurations and costed processes each admits, costed changes of architecture, and the observations available, "with reachability indexed by a partially ordered budget" (TERM-114). The sketch's single scalar budget B is a special case of that partial order.

The definition carries a distinction the record holds separately. That a target is feasible, that it is reachable from the start under the admissible transformations, and that the process reliably reaches it "are three properties, each implied by the next and none implying it" (CLAIM-567, demonstrated by construction, relative to a declared class of transformations). The repertoire 𝒦_B is defined at the third level, reliability ρ, and that matters for what follows.

### 4.2 Three routes, and one guard

The sketch distinguishes three routes by which a repertoire changes:

- **cost reduction**: an operation already exists, and learned organization makes it cheaper;
- **reliability improvement**: an outcome is possible, and the organization suppresses failure paths or improves control enough to meet the reliability threshold;
- **architectural change**: a new procedure, interface, component or coordination relation makes a previously inadmissible process available.

The record holds the same three as the ways a repertoire changes that "an equivalence between such systems must keep apart": a budget makes an existing transformation affordable, observational or computational capability makes an existing possibility discoverable or controllable, and a change of architecture alters which transformations are possible (CLAIM-576). The two lists are close and not identical. The record's second route is about what an observer can find or control, the sketch's about how reliably the process succeeds; this paper follows the sketch.

The guard is a theorem. Under a fixed dynamical model an added hard constraint cannot enlarge the set of admissible trajectories, "so it cannot enlarge what some admissible path reaches or lower the least cost of reaching it; what it can improve is a property required of every path a disturbance or a given process may take, such as robustness or reliability, and a constraint that does more has changed the mechanism" (CLAIM-582, demonstrated). So the distinction the sketch draws is between restricting a fixed process space and changing the process space through acquired organization. A stabilized constraint that lowers a cost has changed the mechanism: it supplies cheaper operations, a procedure, an index, a framework, and not only a restriction, and the thesis is about constraints of that kind (CLAIM-761).

### 4.3 When each route strictly expands the repertoire

A's closing note asked that the formal model "distinguish reductions in operating cost from changes in reachable pathways, and show exactly when each produces a strict expansion of a budget-feasible repertoire". What follows is the drafter's, in the sketch's notation. It is a sketch of definitions, not a result held on the record.

Write an organization M as fixing three things: the admissible procedures Π(M), their costs C_M(π), and their success probabilities P_M(π) for a target y by T. Then c*(y | M) is the least C_M(π) over procedures in Π(M) with P_M(π) ≥ ρ, and the reachable set is Reach(M) = { y : some π in Π(M) has P_M(π) > 0 }. The three routes are three ways of changing M to M′ with the other two components fixed:

1. **Cost.** Π and P unchanged; C_M′ ≤ C_M, strictly for some procedure.
2. **Reliability.** Π and C unchanged; P_M′ ≥ P_M, raised only for procedures that already sometimes succeed.
3. **Architecture.** Π(M) ⊊ Π(M′), the new procedures carrying their own costs and probabilities.

Three things follow directly from the definitions.

*Under routes 1 and 2 alone, Reach(M′) = Reach(M).* Every target that enters 𝒦_B was already reachable; what has changed is that it can now be reached cheaply enough, or reliably enough, within B. These are QUESTION-392's "cheaper, faster or more reliable" cases. Only route 3 can bring in a target that no admissible procedure reached before, which is QUESTION-392's "a capability the system lacked".

*Each route strictly expands the repertoire on a condition that is about one quantity.* Route 1 does so when the cheapest procedure that meets ρ for some y falls from above B to at or below it. Route 2 does so when some procedure already within B rises from below ρ to at least ρ for a target whose cheapest reliable procedure was above B. Route 3 does so when a new procedure meets ρ for y within B and every old one that met ρ cost more than B. In each case the condition is on per-task cost and success, and says nothing about what the organization cost to acquire. That is the formal content of the point in Section 3.4: an expansion can precede repayment (CLAIM-761; CLAIM-303).

*An added hard constraint shrinks Π and so cannot help under route 1 or route 3; it can help only through route 2.* If the constraint removes procedures and changes nothing else, c* can only rise and 𝒦_B can only shrink. If it removes options from a disturbance, it raises the success probability of procedures the system already had, which is route 2. That is CLAIM-582 restated in these terms: robustness and reliability are the properties a constraint can improve.

Two of these consequences are held for particular models. Of the four ways a transition can fail, "added actuation can overcome an energy barrier and cannot join disconnected configurations" (CLAIM-568, Active, interpretive), which is the first consequence's division between cheaper and new. And in a model with a home and a staging architecture, admitting the staging architecture "creates reachability where the home configuration space is disconnected and only lowers the bottleneck budget where it is connected, while a budget or a reserve changes neither" (CLAIM-922, Active, demonstrated), which is route 3 doing route 1's work when the space is already connected. The third consequence is CLAIM-582's. What is the drafter's is the one notation in which all three are stated for any organization, and the per-task conditions for strict expansion.

This does not answer QUESTION-392, which stays Open. The question asks also how the two kinds of change can be told apart, and the sketch tells them apart only once Π, C and P are declared. Which procedures count as admissible is a modelling choice: the budget selects affordable compositions of declared operations but does not fix the primitive operations or the system's boundary (CLAIM-697), and a real intervention can do all three things at once (CLAIM-576). Whether a given change created a capability or cheapened one is therefore relative to the declared class, as reachability itself is (CLAIM-567). The sketch makes the "when" exact relative to a declaration; the "how to tell" is an empirical question for each system, and Section 7.1 gives the record's clearest example of it being settled one run at a time.

### 4.4 From efficient operation to expanded possibility

A large capability gain need not show in present performance at any fixed task. An organization may let an agent formulate problems it could not formulate before, coordinate with parties it could not coordinate with, or build procedures that were too costly to acquire. The first is the owner's claim about inquiry. Specifying a question "is itself a resource-bounded realization: formulating a question takes time, concepts and computation as realizing a configuration takes energy and matter, so the questions an agent can ask are a product of what it has already realized" (CLAIM-475, interpretive). The record's name for what a stabilized specification enlarges is the inquiry frontier: the questions an agent "can formulate, making them determinate enough to pursue, with the concepts, records, tools, time and computation it actually has" (TERM-092).

The third is the step that makes the account dynamic. The relevant opportunity is then not always performance at a fixed task. It may be the ability to produce further capabilities.

## 5. Nucleation: organization changes the cost of further organization

### 5.1 Productive nuclei

The record's term for a partial organization valued by what it makes easier afterwards is the *productive nucleus*:

> a partial organization whose establishment, relative to a declared target, context, horizon and comparator, causally improves the probability, timeliness, robustness or resource-feasible accessibility of forming the target by changing later interaction opportunities, constraints or transition rates; distinct from a structural seed and a kinetic nucleus (TERM-117).

The term was proposed by A in an earlier synthesis on DNA origami and was on the record, as an Active term, before the sketch was written; the sketch gives a shorter definition of its own without citing it. This paper uses the record's. Its measure is an interventional difference, the chance of reaching the target by T when the candidate is established against the chance under the comparator, Δ_N = Pr(τ_F ≤ T | do(I_N), c) − Pr(τ_F ≤ T | do(I_0), c), and an observed association between the candidate and success does not identify it (TERM-117). A nucleus is identified by what its formation does to later development, not by its size, age, persistence or resemblance to the finished form (TERM-117).

Two cautions belong with the definition. A positive Δ_N shows target-relative productivity under the conditions of the comparison; it does not show self-maintenance, identity over time or that the target is desirable. And yields alone cannot tell a nucleus that speeds a later step from one that only gives a head start: two assemblies can have the same chance of success with the nucleus and without it, by different routes, and the route is identified by the rate of the later step compared with and without the nucleus (CLAIM-596, demonstrated in a constructed model).

### 5.2 Recursive capability formation

Let 𝓕_B(M_t) be the set of successor organizations constructible within budget B, so that development satisfies M_(t+1) ∈ 𝓕_B(M_t). The point of the notation is that 𝓕_B depends on M_t: what has been acquired affects what can now be acquired. A concept makes further concepts easier to formulate, a learned skill lowers the cost of advanced skills, a stable convention makes larger collective projects feasible, an infrastructure makes its own extension cheaper. A's closing note named this as the sketch's strongest potential contribution: "an acquired organization changes the costs of acquiring further organizations".

The record holds the step, and it is not new to the sketch: the record files it from a later turn of the same exchange, where A answered the owner's question of how to formulate optimal learning, and notes that the sketch "put the same as recursive capability formation" (CLAIM-756). The claim is:

> An acquisition can be worth making for what it does to the cost of other acquisitions: valued only by its own savings on a fixed task distribution, a learning step that lowers the cost of a later one can show a loss, and the ranking of learning policies can reverse once its effect on later acquisitions is counted (CLAIM-756, Active, demonstrated).

Its demonstration is a stipulated case (CASE-295). A procedure P costs 4 and saves 2 on the one question it directly serves. A second competence Q saves 3 on each of three later questions, 9 in all, and costs 10 to acquire from scratch but 1 once P is held. P alone nets −2 and Q alone −1, so a rule that acquires a competence only when its own savings cover its own cost acquires nothing. P then Q nets (2 − 4) + (9 − 1) = +6, the best policy (CASE-295; CLAIM-756). In TERM-117's terms P is a productive nucleus for Q.

The case shows that the ranking can reverse. It does not show how often such structure arises or how a learner would know that Q is coming (CASE-295). The claim declines the stronger reading that learners should prefer such steps, since the case stipulates that the later questions will come; when they cannot be specified in advance, the value of a productive step is uncertain, which is the owner's open question of what would make learning optimal when its most valuable consequences are changes in what can later be learned, asked and afforded (CLAIM-756; QUESTION-495).

### 5.3 Two regimes: compounding and the trap

A's closing note asked for a small constructive model with two regimes, one in which retained structure yields compounding gains and one in which maintenance or reconfiguration costs produce a capability trap. The record does not hold such a model as one system. It holds the two regimes in separate constructions, and an account that maps them as two outcomes of the same recursion: a new capability need not support further organization, and below a threshold "the recursion traps instead of accumulating" (SYNTHESIS-107, Proposed).

**The compounding regime** is CASE-295's: an acquisition lowers the cost of the next, so a sequence is worth more than its parts.

**The trap** is the record's model of capacity learned by doing. Capacity C grows with the work the party does, at a rate that also needs capacity already present, and decays with disuse: dC/dt = λPC(1 − C) − μC (CLAIM-605, Active, demonstrated). With its stipulated parameters a party alone keeps C = 0.7, and below an unstable threshold of 0.276 capacity decays to nothing. Support that does the work has a deadline: after about 3.10 time units, withdrawal no longer restores capacity, and a slow taper of such support is worse than an abrupt cut, because it holds practice down until capacity crosses the threshold (CLAIM-605). Capacity is needed to build capacity, so the same dependence of acquisition on what is held that makes CASE-295 compound makes this model trap, and the record notes that CLAIM-605 shows "the same compounding for one capacity, with a threshold below which it traps" (CLAIM-756).

**Acquiring is not keeping.** The threshold for acquiring a capability can differ from the threshold for keeping it (CLAIM-569), and restoring the conditions under which a capacity was lost need not restore it: where the activity that maintains it reinforces itself, "a capacity lost past a threshold returns only under conditions better than those it was lost under, or by rebuilding the activity directly, and restoring it can cost more than preserving it would have" (CLAIM-463, demonstrated in a normal form, CASE-111). That gives the trap its asymmetry. An organization can cross into the trap under conditions from which it cannot cross back.

These are the record's constructions, with invented parameters; they show directions, not magnitudes (CLAIM-605). Three further constructions hold pieces of the boundary. In a toy model of mutual production and consumption with independent maintenance, there is no trap at all: every start tends to one attractor set by maintenance alone, and "a threshold appears only when reinforcement can outrun decay" (CLAIM-1526, Proposed, demonstrated), which is a stated condition for the trap regime to exist. Where competence decays without funded maintenance and a capability is committed only when competent enough, a budget that follows observed use has a state in which the capability is never used or funded again, while "maintenance funded apart from use, at a level that sustains the threshold, has no such state" (CLAIM-921, Active, demonstrated), which is the trap produced by a budget rule. And a budget set each period to the last period's peak never rises, so what an organization can reach shrinks monotonically (CLAIM-577, Active). The owner's question whether gains in capabilities can be made self-reinforcing, "and if so past what threshold and on what continuing supply", asks the two-regime question for people's capabilities (QUESTION-462, Open). What the record still lacks, and what the sketch's closing note asks for, is one model in which both regimes arise from the same dynamics across several capabilities, with the boundary between them stated: a per-period budget, an acquisition cost that depends on what is held, upkeep on what is held, and decay with disuse. CLAIM-605 has both for one capacity, CLAIM-1526 the condition for a threshold in a two-variable map, CLAIM-921 the budget rule; none has CASE-295's dependence of one acquisition's cost on another. SYNTHESIS-107 says no case on record runs through more than two steps of the chain in one system. This paper does not supply the model; it is the first gap the README lists.

### 5.4 Path dependence

The recursion yields path dependence. Two systems with the same present outputs can have different futures because they hold different accumulated organizations, and they can differ also in recovery cost, reconfiguration cost and access to supporting institutions. The relevant state is therefore not a snapshot of current performance; it includes the organization that sets later construction costs. Section 8 takes up the normative form of this point, and Section 10 reports the record's demonstration of it.
