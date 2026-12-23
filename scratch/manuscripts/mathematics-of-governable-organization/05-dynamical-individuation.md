<!-- scratch/manuscripts/mathematics-of-governable-organization/05-dynamical-individuation.md -->

# 5. Dynamical Individuation

## Telling a persisting organization from its products, its imitations and its lineage

**Abstract.** The fourth area asks what observation can and cannot show about how a persisting system keeps itself in being. Its results are separations in small constructions. Recovery under interventions on state cannot show where maintenance is realized, since an ideal outside controller supplying the production law yields the same trajectory under every perturbation of state (CLAIM-522). Matched ordinary trajectories can hide differences in an interpretation's efficacy, its allocation, and the maintenance of its enabling constraints (CLAIM-414). A coarse-graining exactly closed under ordinary dynamics need not preserve the response to an intervention on a governing mechanism, and the deficiency has an exact condition (CLAIM-407); the standard notions of causal abstraction accept the construction that loses it (CLAIM-399). Capacities that turn over and are produced only by others persist only if there is a productive cycle among their ancestors, a cycle necessary and not sufficient, and a one-member cycle not closure (CLAIM-516). The one-step closure defect of the Simon–Ando aggregate has an exact form (CLAIM-386). And stability does not entail viability (CLAIM-079), a result the record holds as an application of viability theory, with no proof of its own. The record's account of this part tested and declined the tempting unifications; the chapter reports them.

## 5.1 The question

Two systems can look alike in everything ordinary observation records, and differ in how they keep themselves going: in which processes produce the constraints they run on, whether those processes lie inside or outside a declared boundary, and whether a governing parameter would change their response to an intervention. The area's results say which observations can and cannot separate such pairs. They are existence results: each exhibits a pair.

## 5.2 State recovery cannot locate maintenance

> *CLAIM-522. Active; demonstrated; thesis. A's Proposition 5, from an exchange of 2026-10-31. Proof: "Close to definitional, and checked: substituting the controller gives the same differential equation".*

"Recovery under interventions on state cannot show where maintenance is realized: an outside controller that measures the constraint capacities and supplies the internal production law as state feedback yields the same trajectory under every perturbation of state, damage and recovery included, even with every capacity observed exactly; only interventions on the production mechanisms, relative to a declared boundary, separate the two" (CLAIM-522).

The construction: system A maintains its capacities by its own production, ċ = P(c) − D(c); system B has no internal production, and an outside controller observes c exactly and supplies u_ext = P(c), so ċ = −D(c) + u_ext. "For every initial state, every perturbation of state applied at any time, and every damage schedule acting through D, the two satisfy the same equation and so have the same trajectory. Full observation of c changes nothing" (CLAIM-522). What separates them is an intervention on the mechanism: disabling a production pathway inside the declared boundary (A loses it, B does not), or interrupting the controller (B loses it, A does not) (CLAIM-522).

**Scope.** The defeater is an intervention on state alone that separates the two "when the controller supplies u_ext = P(c) exactly, with no delay, saturation or noise. The claim's limit is that ideal controller: a real one with lag or saturation may be detectable by state probes, and that is not a counterexample" (CLAIM-522). It does not say the two are the same organization, "That every controller mimics perfectly", or "That the boundary is given": which mechanism is "inside" is fixed by a declared boundary, and "a gap criterion cannot supply it" (CLAIM-522).

## 5.3 Matched trajectories can hide efficacy and maintenance

> *CLAIM-414. Active; demonstrated; thesis. A's, from an exchange on experience and interpretation, re-run by script. Proof: two finite constructions, enumerated.*

"Matched ordinary trajectories can conceal differences in an interpretation's efficacy, in the allocation of that efficacy, and in the maintenance of its enabling constraints: in two finite constructions, systems that agree under ordinary operation differ in each, and a specified intervention exposes the difference that passive observation of the matched trajectories does not" (CLAIM-414).

The two constructions, as the entry gives them:

1. **Efficacy and allocation.** Three one-bit systems, R (Y = 0), X (Y = J) and E (Y = A·J, with A′ = J and A₀ = 0), all give Y = 0, 0 when J = 0. "Under do(J₀ = J₁ = 1) they give 0, 0; 1, 1; and 0, 1": the first never acts on the interpretation, the second acts at once, the third one step late, because its own interpretation opens the gate (CLAIM-414).
2. **Maintenance.** In a closed system each of two constraints takes part in producing the other; a second system is reset to (1, 1) from outside. Both stay at (1, 1). "After C₂ is set to 0 at t = 0, the first goes (0, 1), then (0, 0) for good, and the second returns to (1, 1)" (CLAIM-414).

**Scope.** "The claim says only that matched passive observation can fail to identify these differences in the systems constructed. It is not a general independence theorem" (CLAIM-414). It does not say "that only an intervention can tell the systems apart. Knowing their mechanisms tells them apart at once"; nor that any of the four properties "is a mark of experience, or of a perspective"; nor that Boolean update rules are constraints in the biological sense, since "The production relation is stipulated"; nor that the properties are ordered by implication: "These arrows indicate increasingly demanding explanatory claims, not logical implications" (CLAIM-414, quoting A).

## 5.4 Informational closure need not keep the response to intervention

> *CLAIM-407. Active; demonstrated; thesis. A's Proposition 1, from an exchange of 2026-10-20. Proof: written in the entry; "checked exactly" by enumeration of the joint law. Rests on CLAIM-350.*

"A coarse-graining exactly informationally closed under a process's ordinary dynamics need not preserve its responses to an intervention on the mechanism: for a declared intervention distribution ρ, independent of the state, the deficiency Γ = I(S; Y^(I) | T(S), I) can be positive, as in the hidden governance bit, where it is ρ(h = 1) bits; and Γ = 0 exactly when, for every intervention ρ charges, the response kernels are constant on T's fibres over the states of positive probability" (CLAIM-407).

**The terms.** S is the state; I a family of interventions drawn by ρ independently of S; Y^(i) the outcome under intervention i, with response kernel K_i(y | s); the deficiency of a coarse description T = f(S) is Γ_ρ(T) = I(S; Y^(I) | T(S), I) (CLAIM-407).

**The witness.** S_t = (K, Y_t), K a fair bit fixed in time; under h = 0, Y_{t+1} is fresh fair noise, and under h = 1, Y_{t+1} = K; T = Y_t. Under h = 0 the coarse description is exactly closed, since Y_{t+1} is independent of every past. Under h = 1 the response is K, with one bit of conditional entropy given Y_t and none given S. "Averaging, Γ(Y_t) = ρ(h = 1), which is 0.5 bit at A16's ρ = ½" (CLAIM-407).

**The condition for Γ = 0.** Since I is independent of S, Γ = Σ_i ρ(i) I(S; Y^(i) | T(S)), each term non-negative and zero exactly when the response kernels agree on states of positive probability with equal T. "So Γ = 0 is CLAIM-350's factorization of J_I through T (its probabilistic version), **for the interventions ρ charges and on the states of positive probability**, and no more" (CLAIM-407). This is the first correspondence between areas that an entry states for itself: the governance-response condition is the observation lemma of chapter 4 applied to response kernels.

**What it does not say.** "Nothing new as information theory" ("This is a deliberately restricted application of ordinary causal sufficiency", CLAIM-407, quoting A); "Not that Γ can be had from passive data"; "Not a measure of will, or a showing of agency" ("K is simply a hidden mechanism parameter"); "Not that the system governs itself", since the profile "records how the system would respond if its governance were set from outside", and "An ordinary machine can respond dramatically to a technician rewiring it" (CLAIM-407, quoting A); and "Not one scale across regimes": deficiencies are not to be compared "numerically across different intervention distributions or outcome targets as though they were measurements on a common scale" (CLAIM-407, quoting A).

## 5.5 The causal-abstraction notions accept the hidden bit

> *CLAIM-399. Active; demonstrated; thesis. The record's join of its readings of three causal-abstraction papers with CLAIM-407. Proof: a construction "Re-checked step by step" against the three readings.*

"Causal abstraction in the senses of Rubenstein et al., Beckers and Halpern, and Beckers, Eberhardt and Halpern does not secure governance-response sufficiency: exact transformation, τ-abstraction and zero approximate-abstraction distance all accept the hidden-bit coarse-graining, which loses ρ(h = 1) bits of the response to h, because each lets high-level noise carry what the coarse state drops; for one outcome and the identity correspondence, sufficiency is their compatibility condition with the high-level context fixed to the coarse state, and strong abstraction rejects the case only through interventions on the hidden parameter" (CLAIM-399).

Written as a structural model, the hidden-bit construction has K = E_K, Y_t = E_t, H = E_H and Y_{t+1} = (1 − H)E_{t+1} + HK, with interventions on H only. Dropping K is exact, because K is set by no declared intervention; it is a τ-abstraction under a context map that carries u_K into the high-level noise; and so its approximate-abstraction distance is 0. But "Under do(H = 1) the response of the state (k, y) is the point mass at k, which differs between states with the same Y_t", so the coarse state keeps nothing of the response. "The high-level noise E′₂ is where K went" (CLAIM-399). Strong abstraction does reject the case, but "because the hidden parameter can be set …, not because states the description merges respond differently to the governance intervention" (CLAIM-399).

**The relation of the notions.** "Neither notion is a special case of the other": the papers' notions only ask that some context map exist, so they are weaker than governance-response sufficiency there, and they are stronger in asking for a structural high-level model, conditions on composed interventions, and more than one outcome (CLAIM-399).

**What it does not say.** "Not a new theory of causal abstraction" (the exchange's own caution, "We should not present governance-preserving coarse-graining as a new general theory of causal abstraction", stands); "Not that the papers are wrong. Their criteria are about models of populations under interventions, and they do what they say"; and not cyclic models, uncountable intervention sets or more than one outcome (CLAIM-399).

## 5.6 Persistence needs a production cycle

> *CLAIM-516. Active; demonstrated; thesis. A's, from an exchange of 2026-10-31. Proof: written in the entry, by induction on a topological order; "rechecked by the reader"; "known in substance from autocatalytic-set theory".*

"Where every constraint capacity turns over at a positive rate and is produced only by others, with no basal production and production vanishing as its producers do, capacities whose production graph is acyclic all decay to zero: a capacity that persists needs a productive cycle among its ancestors, and removing a feedback edge set extinguishes every capacity; a cycle is necessary and not sufficient, and a one-member cycle is not closure" (CLAIM-516).

The hypotheses: ċᵢ = Pᵢ(c) − dᵢ(t)cᵢ, with dᵢ(t) ≥ d₀ > 0, Pᵢ continuous and depending only on cᵢ's parents in the production graph, and Pᵢ → 0 uniformly as those parents go to zero. The proof: order the capacities topologically; a parentless capacity has ċᵢ ≤ −d₀cᵢ and decays exponentially; if all of cᵢ's parents tend to zero, Pᵢ eventually falls below any ε, so lim sup cᵢ ≤ ε/d₀ for every ε, and cᵢ → 0; by induction every capacity tends to zero. Since a capacity's ancestors form a forward-closed set, the same argument shows that a capacity with no ancestor on a cycle tends to zero (CLAIM-516).

**What it does not say.** "That a cycle suffices", since a recorded two-constraint model has a cycle and goes extinct from small seeds; "That the cycle is closure", since "A self-loop, a capacity producing itself, satisfies the necessary condition", while closure in the record's sense "needs at least two mutually dependent constraints"; "Anything about systems with basal production or an outside supply", where "An exogenous source keeps an acyclic graph alive; that is the externally maintained case"; "That real chemistry decays to zero", since under local detailed balance with any waste present "the capacities of an acyclic graph relax to (d′/d)[W], not to zero. The proof and the warrant stand for the stated hypotheses"; and "That the production cycle is a stoichiometric cycle", since "The graph is one of catalytic influence" (CLAIM-516).

## 5.7 An exact closure defect for block aggregation

> *CLAIM-386. Active; demonstrated; thesis. Derived in the reading of a paper that states the Simon–Ando aggregate without an error term. Proof: an algebraic identity written in the entry, re-checked numerically; "the post-transient orders reported below are numerical, not part of the claim".*

"For x(t+1) = (A* + εC)x with A* block-diagonal, the Simon–Ando aggregate Â = QAV has one-step closure defect exactly QA − ÂQ = QA(I − VQ); the part from the blocks' own dynamics vanishes iff every block has equal column sums, and then the whole defect is ε·QC(I − VQ)" (CLAIM-386).

Q is the block-sum map and V the matrix of the blocks' leading eigenvectors, normalized so that QV = I. The identity is D = QA − QAVQ = QA(I − VQ), which splits as QA*(I − VQ) + εQC(I − VQ). Block I's row of the first part is 1ᵀA*_I(I − v_I1ᵀ), which vanishes exactly when 1ᵀA*_I is a constant row, that is, when the block's column sums are equal; stochastic blocks are included (CLAIM-386). Without equal column sums the one-step defect "has an O(1) part from the blocks themselves, which Simon and Ando's argument relies on the fast transient to remove" (CLAIM-386). The checks held the identity to 2 × 10⁻¹⁶; the post-transient orders (second order in ε with equal column sums, first order without) "are numerical. They rest on the standard estimate that post-transient states lie within O(ε) of the slow subspace, which was not proved here" (CLAIM-386).

**What it does not say.** "No bound on dynamical dependence", since the defect is deterministic and one-step; "Nothing about the length of the window"; "Not that Shpak et al. state it" (CLAIM-386). The result belongs to this area because it says, exactly, when a block description is closed under one step of the dynamics it summarizes; chapter 9 returns to it as a temporal result.

## 5.8 Stability does not entail viability

> *CLAIM-079. Active; demonstrated; thesis. "Applied from viability theory … and the stability/resilience distinction". No proof in the entry beyond the statement.*

"Stability does not entail viability: a system can occupy a stable regime while losing access to trajectories that keep satisfying its constraints" (CLAIM-079). The entry's body is one sentence: "A system can currently satisfy the relevant constraints without possessing a trajectory that continues to satisfy them over the relevant horizon" (CLAIM-079). Its defeater is conceptual: "A notion of viability on which present constraint satisfaction under a stable regime guarantees viable trajectories over the relevant horizon" (CLAIM-079).

The record holds this as demonstrated, and its demonstration is the definitions: viability is a property of trajectories over a horizon, present satisfaction a property of a state, and stability a property of a regime, so nothing joins them without an argument. The entry gives no construction of its own. The record supplies instances elsewhere: the budget rule of chapter 3 is, in that entry's words, "CLAIM-079's stability without viability, produced by a budget rule" (CLAIM-577). This monograph reports CLAIM-079's standing as recorded and notes that, among the results it surveys, it is the one whose demonstrated warrant rests most nearly on definitions alone.

**What it does not say.** "That more options are better: 'A narrow path can be viable. A large option set can be nonviable.'" And who fixes the constraint set is left open (CLAIM-079).

## 5.9 What the record declined to unify

The record's account of this part, "Operational agreement hides intervention response" (SYNTHESIS-079, Current), tested the natural unifications of these results and filed none. Three of its declines bear directly on the area.

- **"One ladder of what separates."** That passive observation, interventions on state, interventions on mechanisms relative to a boundary, and the boundary itself form one order, each separating what the one before cannot. "Its steps are stated … Joined, it is a juxtaposition: no case has every step hold and the order fail, and no derivation adds to them" (SYNTHESIS-079).
- **"The producer's location as a hidden bit."** That CLAIM-522's pair is CLAIM-407's shape with where the producer sits as the hidden parameter. "The derivation is a substitution, and the identification is already stated by CLAIM-414 … and CLAIM-522" (SYNTHESIS-079).
- **"Closure as the boundary."** That CLAIM-516's productive cycle supplies the boundary that the separating interventions presuppose. The record names closure as "A candidate source for the boundary" and leaves open "Whether that is a constitutive criterion, or only another declared boundary"; "with no basal production the sentence is close to a definition" (SYNTHESIS-079).

These declines are instructive for the companion. Each proposed unification is true or nearly so, and each fails the record's test because it adds no case, derivation or prediction to its components. Chapter 12 generalizes the pattern.

## 5.10 Readings elsewhere

- **Mechanism interpretation.** Maintenance provenance as what ordinary criteria of organizational identity miss, and the separation of maintenance from behaviour and of formation from maintenance, are argued in the work on the identity and development of organization and, before it, in the first article of the series on the governance of becoming, which cites CLAIM-522 for "maintenance is located only by interventions on the maintaining mechanism, relative to a boundary declared in advance".
- **Empirical hypothesis.** That some real organization is maintained from outside in a way its state probes cannot detect. Not filed; CLAIM-522's own limit notes that a real controller with lag or saturation may leave signatures. The lag case is demonstrated, in a construction filed as complementing CLAIM-522: "a supply that ignores the structure's state is exposed by perturbing the state, one that runs the law on a delayed reading of the state is exposed only by perturbations faster than its delay, and one that runs the exact law on the present state is exposed only by intervening on the production mechanism" (CLAIM-693, Active, demonstrated). That grades the signatures; it does not find a real organization that has them.
- **Normative implication.** None is drawn in these entries. CLAIM-407 explicitly declines to read the governance-response profile as ownership or authority.

## 5.11 What the area establishes, and what it does not

It establishes, by construction: that interventions on state cannot locate maintenance against an ideal controller (CLAIM-522); that matched trajectories can hide efficacy, allocation and maintenance (CLAIM-414); that informational closure need not preserve intervention response, with an exact condition (CLAIM-407); that the standard causal-abstraction notions accept the losing construction (CLAIM-399); that persistence under turnover needs a production cycle, which is not closure (CLAIM-516); and an exact closure defect for block aggregation (CLAIM-386). It holds, as an application of a theory and without a proof of its own, that stability does not entail viability (CLAIM-079).

It does not establish that any real organization is one of these pairs, where any real boundary lies, or that any of the separated properties is agency, experience or ownership. Each entry's "What it does not say" denies these explicitly.
