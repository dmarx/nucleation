<!-- scratch/manuscripts/mathematics-of-governable-organization/04-observation-and-representation.md -->

# 4. Observation and Representation

## What a coarse description keeps, for whom, and what it cannot show

**Abstract.** The third area concerns coarse descriptions: maps from the states of a system to a smaller set of descriptions, and families of probes through which a system is seen. Its anchor is an elementary lemma, the most relied-on result in this survey: a coarse-graining preserves a deterministic judgment exactly when the judgment is constant on its fibres (CLAIM-350). Around it the record holds that any boundary drawn by sufficiency is relative to its target (CLAIM-152); that agreement on every probe of a restricted family falls short of identity unless the family is rich enough (CLAIM-264), and that distinctions only grow as nested probe families grow (CLAIM-574); that a policy acceptable everywhere exists exactly when each observation class shares an acceptable action, so the coarsest sufficient observations can be several (CLAIM-535); that equal entropy does not fix relational structure (CLAIM-043); and that a matrix factorization is identified only up to a gauge (CLAIM-148). Two interpretive entries carry the area's readings: that no coarse-graining is normatively adequate in itself (CLAIM-348), and that a receiver's usable information is bounded above by Blackwell's order but can be raised by a garbling (CLAIM-199). A defined term fixes the regime under which any such adequacy is judged (TERM-065). The chapter states each with its proof status, and marks where the record holds a theorem only as a reading.

## 4.1 The setting

Fix a set of states X. A *coarse-graining* is a map C : X → Z; a *judgment* is a map J : X → Y. A probe family is a set of maps through which X is observed. The question of the area is what is kept, and what lost, when a system is seen through C or through probes rather than in full. The program uses the answer everywhere: an institution's performance metric is a coarse-graining, an organization's observation of its circumstances is one, and a memory schema is one (chapters 7 and 11).

## 4.2 Judgment preserved exactly when constant on fibres

> *CLAIM-350. Active; demonstrated; granted. A's statement, from an exchange of 2026-10-17. Proof: written in the entry; "elementary (the universal property of a quotient)". Ninety entries rest on it.*

"A coarse-graining preserves a deterministic judgment exactly when the judgment is constant on its fibres: the judgment then factors through the coarse description, uniquely on its image, and otherwise two states the judgment tells apart have been merged" (CLAIM-350).

The entry's proof, which this text restates. Let C : X → Z and J : X → Y be any functions on one set of states.

- *If J = j∘C, J is constant on C's fibres*: if C(x₁) = C(x₂), then J(x₁) = j(C(x₁)) = j(C(x₂)) = J(x₂).
- *If J is constant on C's fibres, J = j∘C*: for z in the image of C, choose any x with C(x) = z and set j(z) = J(x); another choice gives the same value, so j is well defined.
- *j is unique on the image, and free off it.* "Values at points of Z that no state reaches are unconstrained" (CLAIM-350).

Equivalently, "C preserves J exactly when the partition of X into C's fibres refines the partition into J's level sets. The coarsest coarse-graining that preserves J is therefore J's own partition", and a different judgment has a different coarsest description (CLAIM-350).

A's gloss, which the entry quotes, is the reading the program builds on: "A coarse description is adequate for a normative judgment exactly when it does not merge states that the judgment must distinguish" (CLAIM-350, quoting A). The lemma itself contains nothing normative; "normative" enters only through what J is.

**A's further statements, recorded and not claimed.** The entry keeps three extensions apart from the lemma, and each has a different standing.

- *Probabilistic.* "For finite X with every state of positive probability, C is sufficient for a random judgment Y … exactly when the map x ↦ P(Y | X = x) is constant on C's fibres", which is the proof above applied to that map; "Checked here for the finite case only" (CLAIM-350).
- *Decision-theoretic.* "Preservation of achievable risk over a declared family of decisions is Blackwell's order …, not this lemma", and choosing the loss in a bounded decision-loss criterion is, in A's word, "itself normative" (CLAIM-350).
- *Causal.* A's condition for intervention-consistent coarse-graining "is a definition, not a theorem, and it holds only relative to the macro-interventions" (CLAIM-350).

**What it does not say.** "That the judgment is correct"; "That a description adequate for one judgment is adequate for another"; "That observational adequacy is causal adequacy", since "A state space with a distribution can satisfy the probabilistic version while interventions tell its merged states apart"; and "Anything about bounded judges. A receiver that cannot compute j can do better with a different description" (CLAIM-350). The third and fourth limits are developed in chapter 5 (§5.4) and in §4.8 below.

## 4.3 Boundaries drawn by sufficiency are target-relative

> *CLAIM-152. Active; demonstrated; thesis. Dual-filed from a sibling record's position. Proof: "It holds by definition".*

"Any individuation built on sufficiency is relative to the target it is sufficient for: fix the outcomes differently and a different partition wins, so no boundary drawn this way is universal" (CLAIM-152). A statistic is sufficient *for predicting Y*; "With no Y, the notion picks out nothing", and the sibling record's example is that for locomotion and metabolism "organism" wins while for niche "animal" does, so that no partition is universal on both (CLAIM-152).

Its defeater is not a proof error but a privileged target: "A privileged target, argued for independently of the partition it selects, under which one individuation is sufficient for every query that matters" (CLAIM-152). And it does not say "That boundaries are arbitrary. Given a target, the criteria decide, and can be wrong" (CLAIM-152).

CLAIM-350 is the judgment-valued special case of this claim with the converse added: CLAIM-152 says a partition sufficient for one target need not be for another, and CLAIM-350 says which partitions serve a deterministic judgment, "those whose fibres lie inside its level sets" (CLAIM-350's summary).

## 4.4 Probes, and what agreement on them shows

> *CLAIM-264. Active; demonstrated; thesis. The general content of an earlier claim, filed alone. Proof: cited classical results and the record's own counterexamples.*

"Two objects can agree on every probe in a restricted family without being isomorphic, so equivalence under a probe family is coarser than identity unless the family is rich enough" (CLAIM-264).

Restrict an object's profile to a full subcategory 𝒬 of probes, A ↦ Hom(−, A)|_𝒬. The entry distinguishes three properties this functor can have, which come apart:

- "**It is fully faithful exactly when 𝒬 is dense**", and then objects with isomorphic profiles are isomorphic.
- "**In a category with finite limits, it is conservative exactly when 𝒬 is a strong generator**", which is weaker: a morphism the probes see as invertible is invertible, but two objects with isomorphic profiles need not be. The record's counterexample: through ℤ, a group's profile is its underlying set with the power maps; for an odd prime p, (ℤ/p)³ and the Heisenberg group of 3 × 3 upper unitriangular matrices over ℤ/p both have order p³ and exponent p, and a bijection sending gᵏ to hᵏ on chosen generators of their order-p subgroups commutes with every power map, so the profiles are isomorphic, "and one group is abelian and the other is not".
- "**When 𝒬 is not a strong generator** in such a category, the functor is not conservative" (CLAIM-264).

The same holds for distributions read through probes: "matching each probe's marginal leaves the joint across probes unconstrained", while a rich enough family separates (all one-dimensional linear projections determine a distribution; homomorphism counts from every finite structure determine a finite relational structure) (CLAIM-264). The defeater is "An error in a cited result … or in one of the record's counterexamples" (CLAIM-264).

**What it does not say.** That any domain has a category whose objects the probes approximate, "a premise of each application"; which probes to choose; or anything about contextuality, since "being representable and having a global section are independent" (CLAIM-264).

> *CLAIM-574. Active; demonstrated; thesis.*

A companion result fixes the direction in which probe distinctions move: "Distinctions drawn by restricted Yoneda profiles only grow as nested probe families grow: a natural isomorphism of profiles on a probe subcategory restricts to one on every subcategory of it, so objects equivalent under a larger family are equivalent under each smaller one and objects told apart at a lower budget stay apart at every higher one; an equivalence a richer regime breaks was relative to its regime, not false; and the monotonicity needs an every-probe comparison, which an averaged distortion is not" (CLAIM-574). It rests on CLAIM-264, and it is the observing half of chapter 3's two-budget result (CLAIM-570).

## 4.5 One acceptable action per observation class

> *CLAIM-535. Active; demonstrated; thesis. A's, from an exchange of 2026-11-02, with an example and a claim from earlier turns. Proof: written in the entry; "elementary", with its monotonicity "Blackwell's easy direction".*

Take circumstances W, an observation map h : W → O, and for each circumstance a set A(w) of acceptable actions. A policy π : O → actions is acceptable everywhere when π(h(w)) ∈ A(w) for every w. The result: "An organization that acts on what it observes has a policy acceptable in every circumstance exactly when, for each observation, the circumstances it cannot tell apart share an acceptable action; so every circumstance having an acceptable action does not give a policy, a finer observation never removes one, and where acceptable actions overlap the coarsest observations that suffice are several and incomparable, so which distinctions must be made legible depends on which acceptable action the organization commits to" (CLAIM-535).

The entry's argument:

- **Criterion.** A policy exists exactly when ∩ over each observation's circumstances of A(w) is non-empty for every observation: pick π(o) in each intersection; if one is empty, any choice fails some circumstance in it.
- **Possibility is not enough.** A(w) non-empty for every w does not give a policy.
- **Refinement.** If h = g ∘ h′, a policy π for h gives π ∘ g for h′, so a finer observation never removes an acceptable policy.
- **Policy-relativity.** "With W = {1, 2, 3}, A(1) = {a}, A(2) = {a, b}, A(3) = {b}, the partitions {1, 2} | {3} and {1} | {2, 3} both suffice, neither refines the other, and the trivial partition does not. So there is no unique coarsest sufficient observation" (CLAIM-535).

CLAIM-350's unique coarsest partition "is the case with one acceptable action per circumstance" (CLAIM-535). What CLAIM-535 adds, as its summary says, is that "with overlapping acceptable sets, legibility is relative to policy" (CLAIM-535). In the four-object arrangement, the result is the criterion and the non-uniqueness; "legibility" and "the organization commits to" are the reading, and chapter 1 lists the entry among those a split would divide.

**What it does not say.** "Anything about memory, the cost of observing, or limits on action. One step only"; "That the acceptable sets are the right ones"; and "That choosing what to observe under cost is covered" (CLAIM-535).

## 4.6 What invariants do not fix

Two granted results bound what a summary of a system can identify. The record already sets them side by side, in its part account of what an invariant keeps and forgets: "equal entropy does not give equal relational structure, ... and a factorization is fixed only up to a gauge that is no symmetry of the data, so identifiability comes before automorphisms and characters" (SYNTHESIS-077, Current, integrating CLAIM-043, CLAIM-132, CLAIM-148 and CLAIM-209). It adds nothing of its own, and it does not say any of this of organizations.

> *CLAIM-043. Active; demonstrated; granted. A's, from an earlier exchange; "Granted, because it is elementary".*

"Equal entropy does not entail equal relational structure, and a collection of local entropies need not characterize global compatibility" (CLAIM-043). The example: perfect correlation and perfect anticorrelation of two fair binary observables "have equal entropy yet reverse a fundamental relationship" (CLAIM-043, quoting the manuscript it came from). It is why, the entry says, the earlier manuscript "needs both a sheaf model and information measures" (CLAIM-043).

> *CLAIM-148. Active; demonstrated; granted. Drawn in an exchange and kept in its manuscript; "Granted, because it is elementary, and the record already held its mathematics". Proof: written in the entry; checked numerically.*

"A matrix factorization is identified only up to an invertible change of latent coordinates, which weight decay narrows to rotations and nonnegativity to rescalings and permutations plus a data-dependent remainder; such a gauge is not a symmetry of the relational system, and automorphisms of the data act on the factors only when the factorization is identifiable" (CLAIM-148).

For R ≈ PQᵀ, the change P ↦ PA, Q ↦ QA⁻ᵀ leaves PQᵀ unchanged for every invertible A. What the gauge leaves invariant is the predicted matrix and everything computed from it: its rank and singular values, its row and column spaces, and the item kernel R̂ᵀR̂ = Q(PᵀP)Qᵀ. "The latent Gram matrix QQᵀ is not invariant", and neither are latent cosines or any reading of an axis (CLAIM-148). So "the similarity of two items is gauge-invariant when it is computed from their response profiles … It is not invariant when it is computed from their latent vectors" (CLAIM-148). Weight decay narrows the gauge to orthogonal changes, since the minimum of the Frobenius penalty over factorizations of M is its nuclear norm, attained at balanced factorizations; the latent inner products it fixes are "chosen by the penalty, not by the ratings" (CLAIM-148). The check: on random factors, the predicted matrix and Q(PᵀP)Qᵀ were unchanged under a random invertible change and QQᵀ changed; the penalty was unchanged under an orthogonal change "and rose from 17.0 to 73.1 under the general A" (CLAIM-148).

**What it does not say.** "It does not say latent axes are meaningless. Constraints that break the gauge, such as nonnegativity under separability, can identify them"; it does not say observed data have non-trivial automorphisms, which "almost never hold in a noisy real-valued matrix"; and "It does not say gauge freedom is unimportant. It is the record's cleanest case of a representation without identity" (CLAIM-148).

The area's outline phrase, that invariants "do not identify the organization that produced them", is the drafter's gloss on these two results together: a summary statistic (an entropy, a predicted matrix) can be fixed while what produced it varies. Neither entry states it of organizations.

## 4.7 The regime of adequacy

> *TERM-065. Active (a defined term). The owner's revision of a signature A proposed; adopted by the owner on 2026-10-21.*

Every adequacy verdict in this chapter is relative: to a judgment, a target, a probe family, a set of acceptable actions. The record names what such verdicts are relative to. An **effective-description regime** is "the system, query family, intervention family, resource bounds, tolerance and horizon under which a candidate description's adequacy is assessed, ℛ = (X, 𝒬, ℐ, ℬ, ε, τ), kept apart from the description T it evaluates, so that rival descriptions are compared under one regime and whether each is adequate, Adequate(T; ℛ), is settled once the regime is stated" (TERM-065). The description is kept out of the regime on purpose: "if T were a component, changing the description would change the regime by definition, and every comparison would move the goalposts" (TERM-065). A's point, which the term exists to keep: "Adequacy is relational, but whether the relation holds can be objective" (TERM-065, quoting A).

The term is "Not a claim that adequacy is only relative", "Not a fixed list" (seven components are "a convenient specification"), and "Not a privilege for its components. Naming a target or a budget in a regime does not say it is the right one" (TERM-065).

For causal coarse descriptions the regime's intervention family is where the two causal-abstraction papers the record has read draw their lines: one proves that marginalising childless or never-intervened variables, averaging linear micro-variables under an equal-column-sum condition, and taking the equilibrium of a contracting linear process are each exact, "and stresses that each is exact only for the intervention set declared" (NOTE-1037, Read); the other shows that exact transformation "is too permissive, because a distribution or a sparse intervention set can hide essential differences", and strengthens it in four steps (NOTE-1032, Read). Chapter 5 states the record's result relating these notions to governance (CLAIM-399).

## 4.8 Two readings held as interpretive

The area's two most-cited readings are held at an interpretive warrant, and the outline notes the second as a case where a theorem (Blackwell's) is held as a reading rather than as a record result.

> *CLAIM-348. Active; interpretive; thesis. A's, with A's clause against circularity and a construction. The case demonstrated; "The general conclusion is interpretive".*

"No coarse-graining is normatively adequate in general because it preserves stability, prediction or aggregate performance: a description adequate for an institution's performance can merge states its members' claims must distinguish, so adequacy is fixed by the evaluative target, and the target cannot be justified solely by the description that preserves it" (CLAIM-348).

The argument is in five steps: CLAIM-350; target-relativity (CLAIM-152), with "Stability, prediction and aggregate performance are targets too: the whole's"; that a whole's success does not establish its constituents' well-being; a constructed case in which "Total output decides an institution's performance and its survival, and merges a state in which a member works within an agreed cap with one in which that member works far past it"; and the conclusion that "Adequacy is settled one target at a time" (CLAIM-348). A's added clause is the normative object: "The correct coarse-graining depends on the evaluative target; the evaluative target must not be justified solely by the coarse-graining that preserves it" (CLAIM-348, quoting A).

Its defeater is a target-free criterion: "A criterion for choosing a coarse-graining that merges some states, stated without reference to any evaluative target … shown to preserve every judgment in a declared class that includes judgments about members, not only judgments about the whole" (CLAIM-348). And it does not say "Which target is right", "That institutional descriptions are worthless", "That there is no adequate coarse-graining", "That the whole and its members always come apart", or "That the logical point is new. It is CLAIM-152 and [a third claim] together. What the exchange added is the coarse-graining form and the clause against circularity" (CLAIM-348).

> *CLAIM-199. Active; interpretive; thesis. The record's reconciliation of an objection. Its example "elementary and checkable"; "That real receivers gain from garblings is an empirical proposal".*

"Blackwell's order bounds what a rendering makes possible for any receiver, and a given receiver's access is usable information relative to the rules it can apply, which a garbling can raise for that receiver but never above what the source makes possible" (CLAIM-199).

Two quantities are kept apart: "What a rendering makes possible is the best risk over all decision rules that read it", which Blackwell's order compares and by which "a garbling is never better"; and "What a receiver can use is the best risk over the rules in a class the receiver can apply" (CLAIM-199). For a restricted class, "a garbling can lower the receiver's risk, because the garbling can compute for the receiver something the receiver cannot compute from the source", but not below what the source makes possible (CLAIM-199).

The entry's defeater is empirical: renderings made without the situation, on which "the named receivers never do better than with the source on any task in Q, beyond sampling error, in a sample large enough to detect such gains at a rate fixed in advance" (CLAIM-199). So the entry holds, at one warrant, a classical ordering (used, not proved), an elementary example, and an empirical proposal about real receivers. A four-object split would give the first two to object 1 and the third to object 3, and the record would then need an entry stating what it uses of Blackwell's theorem as a result.

## 4.9 Readings elsewhere

- **Mechanism interpretation.** Coarse-graining as the form of a metric, a dashboard or a memory schema; legibility as what an organization's observation must supply for action (CLAIM-535). Argued in the work on the theory of distinctions (its §2, as ADR-169 records), the organization of ignorance (its §7) and the governance of memory (its §5).
- **Empirical hypothesis.** That real receivers gain from garblings (CLAIM-199's defeater). Not run.
- **Normative implication.** That an institution's adequate description can merge what its members' claims must distinguish, and that the target may not be justified by the description (CLAIM-348).

## 4.10 What the area establishes, and what it does not

It establishes an exact, elementary criterion for when a coarse description preserves a judgment (CLAIM-350), with its target-relativity (CLAIM-152), its failure for probe families short of dense or generating (CLAIM-264) and its monotonicity in nested families (CLAIM-574), its policy form with overlapping acceptable sets (CLAIM-535), and two granted limits on what summaries identify (CLAIM-043; CLAIM-148). All are elementary or classical, and the record says so of each.

It does not establish that any real description is adequate or inadequate for any real judgment; which target is right (CLAIM-348 denies the description can decide); or anything about bounded receivers beyond an example and a proposal (CLAIM-199). The probabilistic, decision-theoretic and causal extensions of the anchor lemma are recorded in its entry, "not claimed" (CLAIM-350).
