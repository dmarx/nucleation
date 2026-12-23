<!-- scratch/manuscripts/mathematics-of-governable-organization/03-resource-composition.md -->

# 3. Resource Composition

## How budgets compose, and what "the same within budget" sorts

**Abstract.** A budget on a process is not one notion. This chapter states the record's results on how costs compose along a sequence of processes and what follows. Processes affordable within a budget are closed under composition exactly when the budget composed with itself does not exceed it, which holds at every budget for a peak capacity composed by maximum and, for a cumulative expenditure composed by sum, only at zero and infinity (CLAIM-563). Under peak costs on reversible moves, the least peak between configurations is an extended pseudo-ultrametric, so "reachable within b" is an equivalence at every budget and the classes nest into one tree; under additive costs none of this holds (CLAIM-581). The budget-indexed compatibility complex and the budget-indexed reachability relation both grow with the budget and neither fixes the other (CLAIM-560); with an observing budget beside the acting budget, the pairs at which indistinguishability and reachability contain one another form an up-set and a down-set with explicit boundaries (CLAIM-570). A budget rule that sets each period's budget to the last period's peak spending never rises, and loses every transition that needs slack (CLAIM-577). And composing interactions can turn an equilibrated interior into an effective constraint on the boundary, sometimes of a kind no part has (CLAIM-480). Several of these are the filing assistant's own propositions; the chapter says which.

## 3.1 Why composition is part of the specification

A's starting point, in a pasted synthesis on resource-bounded realizability, was that "For instantaneous-capacity constraints, sequential composition uses the maximum requirement along a path; for cumulative expenditure, it uses addition. Replenishable reserves require tracking an evolving state. So I'd treat resource composition as part of the mathematical specification, not assume one universal notion of cost" (CLAIM-563, quoting A). And: "For peak-capacity budgets, processes executable within b can often be composed without exceeding b. For cumulative budgets, two processes costing at most b each may together cost 2b. Thus the collection of b-affordable processes need not itself be a category under ordinary composition" (CLAIM-563, quoting A).

The record's result turns A's "need not" into an exact condition.

## 3.2 Closure under composition

> *CLAIM-563. Active; demonstrated; thesis. A's proposal, sharpened by a reader's derivation and checked by the filer. Proof: written in the entry, five steps.*

"When process costs compose by a monotone operation, the processes costing at most b are closed under composition whenever b composed with itself is at most b, and not otherwise once two composable processes each cost b: at every budget for a peak capacity composed by maximum, and for a cumulative expenditure composed by sum only at budgets 0 and infinity" (CLAIM-563).

Let costs lie in an ordered monoid (R, ⪯, ⊗, 0), with ⊗ monotone in each argument, and let a composite cost the ⊗ of its parts. The entry's argument:

1. **Sufficient.** If both parts cost at most b and b ⊗ b ⪯ b, their composite costs at most b ⊗ b ⪯ b; identities cost 0. So the processes costing at most b form a subcategory.
2. **Necessary, given a witness.** If b ⊗ b ⋠ b and two composable processes each cost exactly b, their composite is not affordable.
3. **Peak capacity**, ⊗ = max: max(b, b) = b at every b.
4. **Cumulative expenditure**, ⊗ = +: b + b ≤ b only for b = 0 or ∞. "At every finite positive budget the affordable processes are not closed, as soon as two composable ones each cost more than b/2."
5. **A's pair law** (max, +), peak and expenditure together, "is closed only when e is 0 or ∞: the expenditure component decides it" (CLAIM-563).

**What follows.** A's remedy, to carry the cost as a grade that composes and then let a budget select, "is the right one" (CLAIM-563). The entry records the reader's identification of this structure as a graded category, which keeps every process with its grade, as against an enriched category, which keeps only the best grade between two objects. And it records a correspondence with chapter 7 that the entry states for itself: under maximum, the cost base ([0, ∞], inf, max) is a quantale, and "The least cost of going from q to q′ in the free category it enriches is the infimum over paths of the largest cost along the path, CLAIM-571's bottleneck budget B*" (CLAIM-563).

**Order-dependent costs.** For a replenishable reserve, the order of operations can decide feasibility. The filer's instance: a reserve starting at 0, replenished by 1 before each step; a process p spends 2 in one step and q spends 0. "Then q followed by p is feasible and p followed by q is not, though each spends the same in total. No commutative composition law on the two processes' costs can tell the orders apart" (CLAIM-563); the reserve must be carried in the state.

**Scope.** The claim is "Not defeated by composites that cost less than the operation of their parts (shared setup), where the condition stays sufficient and stops being necessary, nor by replenishable reserves, which the claim sets aside as having no such law" (CLAIM-563). It does not say that one law fits a resource ("Which law composes a cost is a fact about the resource and the process"), nor that several capacities compose into one number: for two paths needing (3, 1) and (1, 3), the componentwise infimum is (1, 1), "which suffices for neither" (CLAIM-563).

**A correspondence the record declined.** The least effort of linear control (chapter 6, CLAIM-345) is a sum over steps. It might seem worth filing that, by CLAIM-563, the displacements affordable within a finite positive energy budget are therefore not closed under composition. The account of reaching under a budget tested and declined it as "An instance of CLAIM-563's sum case. Not filed" (SYNTHESIS-076, Proposed). It is true, and it adds nothing to the components.

## 3.3 "Reachable within budget" as an ultrametric

> *CLAIM-581. Active; demonstrated; thesis. The filing assistant's own proposition, offered at the owner's invitation. Proof: written in the entry; checked numerically on 3,000 random move graphs.*

"Under peak-capacity costs on reversible moves, the transition threshold between configurations is an extended pseudo-ultrametric, so identifying configurations reachable within a budget is an equivalence relation at every budget and the identifications nest into one tree as the budget grows; under additive costs the threshold is only an extended pseudometric, budgeted identification need not be transitive, and no such tree exists" (CLAIM-581).

Let configurations be the vertices of a graph whose edges are reversible moves, each with a non-negative peak requirement w, and let d(x, y) be the least, over paths from x to y, of the largest w on the path, with d(x, x) = 0 (CLAIM-581). The entry's proof:

1. **Pseudo-ultrametric.** A path from x to y followed by one from y to z has peak max(d(x, y), d(y, z)), so d(x, z) ≤ max(d(x, y), d(y, z)), the strong triangle inequality; with reversible moves d is symmetric. Distinct states joined at no cost are at distance 0 and unjoined ones at ∞, so d is an extended pseudo-ultrametric, and an ultrametric only when distinct states are always separated by a positive cost.
2. **Equivalence at every budget.** "x ≈_b y iff some path joins x and y whose largest move cost is at most b"; it is reflexive, symmetric and transitive, by concatenation. Its classes are the connected components of the graph of moves costing at most b.
3. **Nesting.** If b ≤ b′, ≈_b refines ≈_b′; the classes form one tree as b grows, "the merge tree, or single-linkage dendrogram, which is what zero-dimensional sublevel-set persistence records" (CLAIM-581).
4. **Additive costs differ.** Under addition d is only an extended pseudometric, and "costs 0.6 and 0.6 put x, y and y, z within 1 while x, z are 1.2 apart. No single tree of classes exists" (CLAIM-581).

The check: "on 3,000 random symmetric move graphs of eight configurations, no violation of the ultrametric inequality under max; under addition, budgeted identification at b = 1 was intransitive in 2,108 of them" (CLAIM-581).

**What it adds, as the entry states it.** A hierarchy of kinds "falls out of the resource semantics, with no classification imposed from outside", so that "The resource semantics is an individuation choice": "A system limited by peak capacity (staff on duty, clearance, a footprint) has a tree of kinds; one limited by spending does not" (CLAIM-581). The parenthesis is a reading, and the claim's "What it does not say" restates it as a limit: the claim "says nothing about which semantics a given organization obeys; that is empirical" (CLAIM-581).

**What it does not say.** With one-way moves, ≈_b must be replaced by mutual reachability within b, "still transitive but coarser"; with several resources "the classes then form a multiparameter structure, not a tree"; and, against a too-quick reading of point 4, "That additive costs give no hierarchy at all. The transitive closure of budgeted identification under addition does nest into a single-linkage tree, but its classes join states more than b apart, so they are not classes of what can be turned into one another within b" (CLAIM-581).

## 3.4 Two filtrations by budget, neither fixing the other

> *CLAIM-560. Active; demonstrated; thesis. A's proposal; demonstrated on A's own example, with demands the filer's. Proof: enumeration of a three-state construction.*

"The resource-indexed compatibility filtration and the resource-indexed reachability filtration of one architecture both grow with the budget and neither determines the other: a budget can make a transition between configurations already feasible affordable while adding no jointly satisfiable set of demands, and a configuration can be feasible at a budget at which it is unreachable from the start" (CLAIM-560).

Fix configurations Q, moves, a capacity requirement r and demands D_i, and let Q(b) = {q : r(q) ≤ b}. The compatibility filtration K(b) is chapter 2's budgeted complex (CLAIM-586); the reachability filtration R(b) is the pairs joined by moves through Q(b) (CLAIM-560). A's example is three states in a row, s₁ — s₂ — s₃, with r(s₁) = r(s₃) = 1 and r(s₂) = 3, and demands D₁ = {s₁}, D₃ = {s₃}:

| budget | Q(b) | K(b) | R(b) |
|---|---|---|---|
| b < 1 | ∅ | no faces | ∅ |
| 1 ≤ b < 3 | {s₁, s₃} | {∅, {1}, {3}} | ∅ |
| b ≥ 3 | {s₁, s₂, s₃} | {∅, {1}, {3}} | every ordered pair |

(CLAIM-560). At b = 3 a transition appears and the complex does not change; on [1, 3) the configuration s₃ is feasible and unreachable from s₁; and from b < 1 to [1, 3) the complex gains faces while R(b) stays empty, so "the reachability filtration does not fix the complex either" (CLAIM-560).

With reversible moves at equal cost, the reachability filtration is the zero-dimensional part of the sublevel-set persistence of r, A's "two disconnected regions merge when the budget reaches 3"; with one-way moves it is not (CLAIM-560).

**What it does not say.** "That a transition never comes with a face. A demand met only by s₂ would enter K(b) at 3 with the transition; which demands are declared decides that"; "That either filtration is the finer"; and "A's appraisal", that the pairing is "one of the most promising mathematical features of the entire proposal": "The claim is only the separation" (CLAIM-560).

## 3.5 Observing and acting on one budget

> *CLAIM-570. Active; demonstrated; thesis. A's construction; the boundary formulas and checks the filing assistant's. Proof: written in the entry; checked on 2,000 random systems and exhaustively on A's toy example.*

Let O_o be indistinguishability under the probes affordable at observing budget o, which refines as o grows (for nested probe families), and A_a mutual reachability within acting budget a under peak costs, which coarsens as a grows (§3.3). Both are equivalence relations. The result: "the budget pairs at which everything indistinguishable is mutually reachable form an up-set and those at which everything mutually reachable is indistinguishable form a down-set, with boundaries given by the largest peak distance within an observational class and the least observing budget that separates two mutually reachable states" (CLAIM-570).

The proof is the two monotonicities: raising o shrinks O_o and raising a enlarges A_a, so O_o ⊆ A_a, once it holds, still holds above, and A_a ⊆ O_o, once it holds, still holds below. On their intersection O_o = A_a, "what the observer cannot tell apart is exactly what the system can turn into one another", and the intersection can be empty. The boundaries are explicit: the least a with O_o ⊆ A_a is the largest peak distance between two states the observer identifies at o, and A_a ⊆ O_o holds exactly when o is below the least observing budget separating some pair A_a joins (CLAIM-570). Where observing and acting share one budget, o + a ≤ B, the boundaries pose an allocation "between telling apart and becoming" (CLAIM-570).

**What it does not say.** It "needs nested probe families and peak-cost reachability"; it "says nothing about whether either partition constitutes the system's identity"; and on the record's worked origami vertex the two partitions agree non-trivially in one window that disappears when two probe costs are swapped, "So a non-trivial agreement is a fact about the mechanism and the cost of observing it together, not about either alone" (CLAIM-570).

## 3.6 A budget rule that forecloses

> *CLAIM-577. Active; demonstrated; thesis. The filing assistant's own proposition, offered at the owner's invitation. Proof: written in the entry, four steps; demonstrated "for the pure rule".*

"A budget set each period to the peak resource spent the period before never rises, so the configurations an organization can reach shrink monotonically, and any transition whose threshold exceeds the cost of holding the current configuration is lost after one period spent holding it, unless the budget is raised from outside by at least the difference" (CLAIM-577).

The rule is B_{t+1} = s_t, the period's peak spending. The entry's argument: the budget never rises, because nothing above the budget can be occupied; what is reachable at budget B from q is the connected component of {r ≤ B} through q, and a smaller sublevel set's component through a point of a larger one lies inside it, so reachability shrinks; a period spent holding q costs r(q), so every transition with positive slack from q, B*(q, q′) − r(q) > 0, is then out of reach in every later period; and under the rule only an increase from outside restores it (CLAIM-577).

**Scope.** The claim is about "one capacity resource under the pure spend-matching rule", and is "Not defeated by budget rules with a floor, growth term, carry-over or discretion, which the claim does not cover, nor by cumulative or rate-limited resources" (CLAIM-577). It "says nothing about whether the lost transitions were worth keeping", and it is not a ratchet effect in the incentive sense: "the organization here does not anticipate it" (CLAIM-577).

**The reading it carries.** The entry's "What it adds" reads the result as a mechanism of loss without a choice: "Nothing in the rule decides to give up the transition; ordinary efficient operation does it", and "The loss leaves no trace in output" (CLAIM-577). Those are object 2 in the four-object arrangement; the result is the monotonicity.

## 3.7 Composition makes an interior into a constraint

> *CLAIM-480. Active; demonstrated; thesis. From two turns of an exchange that called composition "the most important missing mechanism". Proof: two computations written in the entry; a general theorem for passive linear networks the entry cites.*

"Composing interactions can turn an interior into a constraint, and sometimes into a constraint of a new kind: in the chain E = ½k₁(x₁ − x₂)² + ½k₂(x₂ − x₃)², with x₂ internal and equilibrated, the boundary sees E_eff = ½·k₁k₂/(k₁ + k₂)·(x₁ − x₃)², a coupling between x₁ and x₃ that neither part has; if the interior relaxes slowly, eliminating it leaves a history-dependent constraint, a memory kernel, so interconnection fixes an effective constraint on the boundary's trajectories and separation of time scales decides only whether that constraint is approximately memoryless; and for cellular sheaves the reduced constraint can relate three boundary values where every relation among the parts is pairwise" (CLAIM-480).

The static computation is the elimination of an equilibrated internal coordinate from a series pair of springs. The entry cites a black-boxing theorem for passive linear networks as the general result ("Black-boxing a circuit to the relation it imposes at its terminals is a functor, so the external behavior of a composite is the composite of external behaviors"), and a behavioural formulation in which "The external behaviour is the projection of the joint behaviour onto the variables an observer can reach" (CLAIM-480).

**The defeater has two parts.** "An error in either computation" is object 1's. "The reading, that the interior has become a constraint for whatever interacts only with the boundary, is defeated by an interaction confined to x₁ and x₃ that tells apart two equilibrated composites with the same k₁k₂/(k₁ + k₂); black-boxing says there is none for the static energy, and the claim makes no promise about probes faster than the interior relaxes" (CLAIM-480). Chapter 1 lists this as one of the entries a four-object split would divide.

**What it does not claim.** "That the composite is an individual", and that the effective coupling is "a new fundamental law. It is an effective restriction, and is no more fundamental than the parts it is realized by" (CLAIM-480).

## 3.8 Readings elsewhere

- **Mechanism interpretation.** That a peak-limited organization has a tree of kinds and a spending-limited one does not (CLAIM-581's "What it adds"); that efficient operation forecloses transitions without anyone choosing to (CLAIM-577); that an organization's interior becomes "apparatus" for those who meet only its boundary (CLAIM-480, quoting A). These are argued in the works on the cost structure of possibility, the governance of possibility, the passage from obstruction to reorganization, and the organizational origins of misalignment, which carry these results as members.
- **Empirical hypothesis.** Which resource semantics a given organization obeys is "empirical" (CLAIM-581), and which real budget rules are close enough to pure spend-matching "is empirical" (CLAIM-577). Neither is filed as a hypothesis with a test.
- **Normative implication.** Whether the lost transitions "were worth keeping" (CLAIM-577) is left open.

## 3.9 What the area establishes, and what it does not

It establishes an exact closure condition for budgeted composition (CLAIM-563), an ultrametric structure under peak costs that yields nested kinds and fails under additive costs (CLAIM-581), the independence of the budgeted compatibility and reachability filtrations (CLAIM-560), two monotone regions for a pair of observing and acting budgets (CLAIM-570), a monotone foreclosure under a pure budget rule (CLAIM-577), and an effective boundary constraint from an equilibrated interior (CLAIM-480). Three of the six are the filing assistant's propositions or formulas; two are A's proposals sharpened; one is A's computation with a classical theorem behind it.

The outline for this work listed as a gap that "the correspondence to §6's bottleneck is not stated as a result". It is stated, inside two entries: CLAIM-563 identifies the least cost in the max-enriched category with CLAIM-571's bottleneck, and CLAIM-581 is "the transition threshold of CLAIM-571 with identities free" (CLAIM-581). Chapter 12 counts it among the correspondences that hold.
