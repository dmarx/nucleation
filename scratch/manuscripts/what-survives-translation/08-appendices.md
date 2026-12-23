<!-- scratch/manuscripts/what-survives-translation/08-appendices.md -->

# Technical appendices

## Appendix A. Compatibility preservation

Fix finite measurement scenarios (X, M, O) and (X′, M′, O′). Let τ map source contexts into target contexts compatibly with inclusion and overlap, and let each context C carry a local kernel K_C : E(C) ⇝ E′(τ(C)). Assume, for every inclusion D ⊆ C, that marginalizing after K_C equals K_D after marginalizing, and that the source laws e_C restrict consistently.

**Proposition 1.** For contexts C and F with overlap D, the target marginal of K_C#e_C on τ(D) is K_D#(ρ^C_D#e_C) by naturality. Source consistency makes this K_D#e_D, and the same argument from F gives the same law. So the transported laws agree on mapped overlaps (CLAIM-121). Two conditions are needed. Kernels K_D must exist for each overlap, which the assumption supplies if the family of contexts is closed under overlaps. And the conclusion is consistency on τ(D), which is the mapped overlap only when τ(C) ∩ τ(F) = τ(C ∩ F). If mapped overlaps are larger than images of source overlaps, the conditions must cover the extra target variables too, which is why the geometric assumptions on τ matter (CLAIM-121).

**Proposition 2.** Let p be a global law on E(X) with marginals e_C, and let K_X be one global kernel of which each K_C is the restriction, read as naturality: the marginal of K_X on τ(C) depends only on the restriction of the source outcome to C and equals K_C applied to it. Then the marginal of K_X#p on τ(C) is K_C#(ρ_C#p) = K_C#e_C, since p's marginal on C is e_C. So K_X#p is a global extension of the transported model (CLAIM-070). The earlier draft's appendix proof assumed the equality of marginals it was meant to show; the one-line argument above is the one its main text gave, and it holds (CLAIM-070). The assertion fails if only local kernels are assumed with no globally compatible realization. The proposition therefore identifies a sufficient class, and a target: to measure departures from this class rather than treat every change of measurement cover as intrinsic contextuality. Both propositions are special cases of natural transformations between empirical models (LIT-846; THEORY-720).

## Appendix B. Conservation and drift bounds

For a Markov chain with transition K, define Kf(s) = Σ_t K(s, t) f(t). If Kf = f then E[f(S_{n+1}) | S_n] = f(S_n), so f(S_n) is a martingale and its expectation is constant for every starting law. If sup_s |K_i f(s) − f(s)| ≤ ε_i, then |E f(S_{i+1}) − E f(S_i)| ≤ ε_i, and summing gives drift at most Σ ε_i (CLAIM-107). On a finite irreducible chain the maximum principle makes only constants harmonic (CLAIM-107). These are statements about the mean. They say nothing about higher moments, about the law of f(S_n), which can spread while its mean is fixed (CLAIM-094), or about the empirical model's global compatibility.

For the comparison of reference and reconstructed chains, write e_i = d(Φ μ_i, ν_i). Insert and subtract B_i Φ μ_i, apply the triangle inequality, and use the local defect ε_i and the Lipschitz constant κ_i of B_i: e_{i+1} ≤ ε_i + κ_i e_i. Repeated substitution gives e_n ≤ (∏ κ_i) e_0 + Σ_i ε_i ∏_{j>i} κ_j (CLAIM-056). Total-variation contraction gives κ_i ≤ 1 for Markov kernels; distances on reconstructed relational representations need not satisfy the same bound. A result about state distributions is not a result about a contextuality measure. The contextual fraction, which the earlier plans proposed to track, is Lipschitz in the probability table within a fixed scenario and can jump only with a change of scenario (CLAIM-105; THEORY-165).

The commutator identity of §9 is algebra. With E_A = ΦA − A′Φ and E_B = ΦB − B′Φ, expanding Φ(AB − BA) − (A′B′ − B′A′)Φ and regrouping gives E_A B + A′ E_B − E_B A − B′ E_A. On observed responses, the bound that can be identified from data is the 2ε bound on the order effect (CLAIM-231), and growth in the order effect under one kernel bounds the order-context distortions from below (CLAIM-638, Proposed).

## Appendix C. Information-theoretic measurement conventions

For each admissible context C, responses Y_C are generated under a documented experimental law P(U, V, Y_C | C), and local information and task loss are defined within that probability space. A weighted bottleneck objective may sum information terms across separately elicited contexts (Tishby, Pereira and Bialek, LIT-338), but the sum is a designed scalar objective, not an assertion that the Y_C admit a common joint distribution (CLAIM-092 states the context-indexed objective as a proposal). In a controlled study one can instead randomize C and work with P(C, U, V, Y), where Y is the response elicited in the sampled context.

Task-relative comparisons use one source situation variable Z, a finite family Q of decision problems with losses in [0, 1], and a stated prior; the decision term is the directed positive part D⁺_Q of §5 (CLAIM-259). If source and target tasks differ, an explicit correspondence of tasks is needed, and none is yet fixed (CLAIM-259; QUESTION-005). The 1953 equivalence of Blackwell's order with garbling is proved for finitely many states (CLAIM-050); for experiments on a finite parameter set with standard Borel outcome spaces, being at least as informative for every decision problem is the same as being simulable by a randomisation (THEORY-156). The observational term is computed with one kernel family fixed across a class of items and scored on held-out items (CLAIM-228), and questions only one cover can host are reported separately as a change of cover (CLAIM-257).

## Appendix D. Conditional composition and cross-modal controls

The score identity s₁₂ − s₁ − s₂ + s₀ = ∇ₓ log [p(y₁, y₂ | x) / (p(y₁ | x) p(y₂ | x))] holds under positivity and differentiability, so adding scores composes two conditions exactly when that ratio does not vary with the noisy state x. Conditional independence of the conditions given x makes the ratio constant and is sufficient; it is not required, since conditions dependent given x can have a ratio that does not vary with x (CLAIM-123). The identity is not a generic statement about arbitrary prompt embeddings or finite-step samplers. When scores are approximate, compositional failures may reflect estimator error, misspecification or sampling (CLAIM-321).

To test structure rather than nuisance variance, pair prompts by entities, scene type and length while manipulating the relational description, keep a condition with the relation unspecified (CASE-004), randomize prompt order and seeds, evaluate blind to condition, and measure single-property satisfaction and joint relational interpretation on the same images. For cross-modal chains, do not let captioners see the source text or the intended communicative condition unless a specified side-information intervention is being tested (CASE-009).

## Appendix E. Formal agenda

The revised proposal organizes the remaining mathematics as four problems. Each is stated here with the entries that hold its present state.

- **F1, admissible correspondence.** Specify transport families that respect observational restrictions and independent anchor distinctions, excluding per-instance degeneracies (CLAIM-011; CLAIM-077; ARG-017). How corresponding environments and responses can be operationalized without building the preferred notion of fidelity into the measurement is open (QUESTION-005).
- **F2, identifiable task-sufficient signatures.** Characterize functions of relational models that are identifiable from restricted observations when full latent decompositions are not (CLAIM-209, Proposed; QUESTION-027).
- **F3, directed decision preservation.** Relate source-to-target Bayes-risk change, actual receivers' recovery and admissible changes of cover. Its first part is the first open problem of cover-changing transport (CLAIM-125), whose converse direction and deficiency bound are what remain (CLAIM-237).
- **F4, dynamics under repeated transport.** State composition and error-propagation results under explicit assumptions, without presuming that approximate transports compose with unchanged bounds (CLAIM-260; CLAIM-056).

Formal contextuality in pragmatic judgement data stays an exploratory branch, requiring proper handling of direct influences and enough observations per context (CLAIM-009; CASE-053).
