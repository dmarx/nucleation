<!-- scratch/manuscripts/mathematics-of-governable-organization/06-capability-dynamics.md -->

# 6. Capability Dynamics

## Feasible, reachable, reliable, affordable, useful

**Abstract.** What is it for an organization to be able to do something? The record's results in this area separate the notions a single word conflates. That a target is feasible, that it is reachable from the start, and that the process reliably reaches it are three properties, each implied by the next and none implying it (CLAIM-567). Equal controllability rank can carry any ratio of cost, since least quadratic effort is set by the Gramian's eigenvalues and not its rank (CLAIM-345). Under a fixed dynamical model an added hard constraint cannot enlarge reach or lower the least cost of reaching, and what it can improve is a property required of every path a disturbance or a process may take (CLAIM-582). A capability's utility to an inquiry is the coverage it adds under the distribution of questions the inquiry will reach once it has it, which can differ from its utility under the present distribution (CLAIM-1575). Two Proposed results bound what developmental prediction reveals: a learner that predicts every test in a declared family to within ε cannot merge histories whose predictions differ by more than 2ε (CLAIM-1732), and relative to a stably separating family, prediction error bounds the error of the causal model recoverable from the predictions (CLAIM-1776). A proposed chain from equivalence to capability is mapped and not asserted (SYNTHESIS-107).

## 6.1 Three properties of a target

> *CLAIM-567. Active; demonstrated; thesis. A's two separations, joined; the construction the filer's. Proof: the implications immediate, the non-converses by two constructions, written in the entry.*

"That a target configuration is feasible, that it is reachable from the start under the admissible transformations, and that the process reliably reaches it are three properties, each implied by the next and none implying it" (CLAIM-567).

With a start s0, a target s* and a declared class of admissible transformations: *feasible* means s* meets the constraints; *reachable*, that some admissible path leads from s0 to s*; *reliably reached*, that the process as it runs "ends at s* with probability P_a(s* | s0) ≥ 1 − ε, for a declared ε < 1" (CLAIM-567). Each implies the one before: a positive probability of ending at s* means some admissible run ends there, and a run is an admissible path; a path ending at s* lies in the configuration space (CLAIM-567). Neither converse holds:

- **Feasible, not reachable.** In chapter 7's example at a budget of 1.0, "both 0 and 1 meet the constraint r(q) ≤ 1.0, and they lie in different components of the feasible set, so no admissible path joins them" (CLAIM-567).
- **Reachable, not reliably reached.** "Let a flat state branch into two paths, one ending at s* and one at a distractor, and let the actuation be unbiased between them. Then s* is reachable and P(s* | s0) = 1/2, below 1 − ε for any ε < 1/2" (CLAIM-567).

"Both separations are relative to the declared class" (CLAIM-567); in A's words, "impossibility is relative to the declared model of admissible transformations" (CLAIM-567, quoting A). The defeater says so: the claim is "Not defeated by systems in which the three coincide, nor by a richer class of admissible transformations that reconnects what a poorer one separates" (CLAIM-567).

**What it does not say.** "That organizations exhibit the separations. The witnesses are a construction and mechanical systems. A's organizational reading is an analogy"; "That reliable emergence needs more intervention. Where intervention is placed can matter more than how much"; "That the separations are absolute" (CLAIM-567).

## 6.2 Equal controllability rank, unequal cost

> *CLAIM-345. Active; demonstrated; thesis. A's Proposition 1, from an exchange of 2026-10-17. Proof: written in the entry ("Proved here because the record holds no source for it"); "already a standard result from linear control theory".*

"Equal controllability rank does not fix the cost of control: for x_{t+1} = x_t + b·u the least quadratic effort for a displacement Δ is Δ²/b², unbounded as b → 0 while the system stays controllable, and in general the least effort is Δxᵀ W_T^† Δx, set by the Gramian and not by its rank" (CLAIM-345).

The entry's proof. *Scalar case*: reaching x₁ = x₀ + Δ in one step forces b·u₀ = Δ, so the only admissible input costs Δ²/b², which diverges as b → 0; over T steps, by Cauchy–Schwarz, the least cost is Δ²/(T b²). *General case*: for x_{t+1} = Ax_t + Bu_t over T steps with cost Σ‖u_k‖², the constraint is 𝒞U = Δx with 𝒞 the controllability matrix; W_T = 𝒞𝒞ᵀ is the finite-horizon Gramian; Δx is reachable exactly when it lies in the range of W_T; every solution splits orthogonally into a part in the range of 𝒞ᵀ and a part in the kernel of 𝒞, so the least cost is at U* = 𝒞ᵀW_T^†Δx, whose cost is Δxᵀ W_T^† Δx (CLAIM-345). "The rank of W_T says which directions are reachable. Its eigenvalues say what they cost" (CLAIM-345).

**What it does not say.** "Not a fact about units. The cost is for a fixed input and a fixed norm. Put v = b·u and every scalar system costs Δ²"; "Not a psychological measure" ("a Gramian is not automatically a meaningful psychological measure", quoting A); "Not new"; "Not constrained or nonlinear control" (CLAIM-345). The first limit is load-bearing for every reading: a comparison of costs across systems needs inputs in common units, which is a modelling step and not a theorem.

## 6.3 Hard constraints cannot enlarge reach

> *CLAIM-582. Active; demonstrated; thesis. A's proposal; the construction of its second half the filer's. Proof: the inclusion immediate; two witnesses constructed, one checked by a script that asserts the bound.*

"Under a fixed dynamical model an added hard constraint cannot enlarge the set of admissible trajectories, so it cannot enlarge what some admissible path reaches or lower the least cost of reaching it; what it can improve is a property required of every path a disturbance or a given process may take, such as robustness or reliability, and a constraint that does more has changed the mechanism" (CLAIM-582).

**The inclusion.** "A hard constraint K is a condition on histories, and Traj(K) is the set of allowed histories that meet it. If K′ ⊆ K, every history meeting K′ meets K, so Traj(K′) ⊆ Traj(K). Nothing more is needed" (CLAIM-582). So every property asking only that some admissible history exist is monotone: the reachable set and the viably reachable set can only shrink, and the least cost of reaching a target can only rise.

**What need not follow.** A property that asks something of every history another party may produce is not monotone the same way, because "Removing that party's options weakens the requirement" (CLAIM-582). Two witnesses:

- **Robustness.** Take ẏ = u + w with |u| ≤ 1 and a disturbance |w| ≤ 2, from y = 0, with the task of keeping |y| ≤ 0.1 on [0, 1] whatever w does. No policy achieves it, since against w ≡ 2, y(1) ≥ 1. Add the hard constraint |w| ≤ 1. Then a saturated feedback keeps |y| ≤ 0.1 for every admissible disturbance. "The robust property, ∃π ∀w, is gained, while what the controller alone can reach is unchanged" (CLAIM-582). The entry reports a script that asserts the bound against eight disturbance laws and that w ≡ 2 exceeds it.
- **Reliability.** The fork of §6.1: "A constraint that blocks the distractor branch leaves one admissible continuation, and the same actuation reaches the target with probability 1" (CLAIM-582).

**Anything more is a change of mechanism.** "By the contrapositive, if a constraint makes some history possible that was not, the model was not fixed" (CLAIM-582). The claim is "Not defeated by a redesigned mechanism that does better with fewer degrees of freedom, nor by an ideal constraint whose reaction forces lower a cost, both of which the claim counts as a change of model" (CLAIM-582).

**What it does not say.** "That constraints never help"; "That an ideal constraint never lowers a cost" (a mass resting on a table "needs no effort to stay at height"; the claim counts that as a change of mechanism); "That a robust gain is free"; "Anything about organizations. A's organizational reading, that structure can make an organization more capable while it has fewer options, is an analogy. This claim fixes only which version of it is a theorem" (CLAIM-582).

The last sentence states this companion's method in miniature: a slogan (constraints enable freedom) is reduced to the version that is a theorem (constraints can gain universal properties and cannot gain existential ones, in a fixed model), and the rest is left to the reading.

## 6.4 A capability's utility is coverage under its own future

> *CLAIM-1575. Active; demonstrated; thesis. The filing assistant's, filling a gap in a turn of the owner's. Proof: a derivation and a worked example written in the entry, checked by script.*

"The utility of a new capability for an inquiry is the coverage it adds under the distribution of questions the inquiry will reach once it has the capability, the sum over those questions of its excess readiness over the best already held; this equals the excess under the present distribution whenever acquiring the capability leaves the distribution unchanged, and not in general otherwise, and a capability that opens questions the inquiry could not otherwise reach can have zero utility under the present distribution and positive utility under its own; it is measured on the distribution the capability brings about, and is not the change in total coverage, which also counts the coverage that newly reached questions draw away from the old" (CLAIM-1575).

**The derivation.** An inquiry holds capabilities E, each with readiness r_i(q) for each question q; with μ a distribution over the questions it will reach, its coverage is C(E; μ) = Σ_q μ(q) · max_{i∈E} r_i(q). Adding p adds the excess Σ_q μ(q) · max(0, r_p(q) − max_{i∈E} r_i(q)) "if μ is the same with and without p" (CLAIM-1575). But which questions an inquiry reaches depends on what it can already do; with μ_E the distribution it reaches holding E, the utility is U(p) = C(E ∪ {p}; μ_{E∪p}) − C(E; μ_{E∪p}), "the excess under the distribution p itself brings about" (CLAIM-1575).

**The worked example.** Two capabilities a and b and three questions, neither reaching q3, so μ_E = (0.5, 0.5, 0). A new capability p "is weak on q1 and q2 (readiness 0.3 against a's 0.8 and b's 0.7) but strong on q3 (0.9). Holding p makes q3 a question the inquiry reaches: μ_{E∪p} = (0.35, 0.35, 0.30). Under μ_E, p adds 0. Under μ_{E∪p}, it adds 0.27" (CLAIM-1575).

**Scope.** The defeater is "a showing that the distribution of questions an inquiry reaches cannot depend on the capabilities it holds" (CLAIM-1575). And it does not say "that μ can be known. Only that it is the quantity the turn's third formulation needs" (CLAIM-1575). So the result is a definition shown to differ from its natural rival, with a witness; it gives no way to estimate the quantity it defines.

## 6.5 What developmental prediction reveals (Proposed)

Two results filed from a synthesis A wrote on developmental prediction bound what a learner's predictions of its own development show about the distinctions and the model it holds. Both are demonstrated and Proposed: the proofs hold, and adopting them is the owner's call.

> *CLAIM-1732. Proposed; demonstrated; thesis. A's. Proof: elementary, by the triangle inequality, "correct and tight (checked)"; "it adds no mathematics, as A's §6 concedes".*

"If a learner's predictions of a declared family of developmental tests are functions of its retained representation and each is within ε of the true interventional probability, uniformly over tests and histories, then any two histories it represents alike have true predictions within 2ε on every test in the family, and the bound is tight; at ε = 0 its representation refines the partition of histories by their predictions for the family, which is the coarsest representation sufficient for them" (CLAIM-1732).

A developmental test τ is "a specified sequence of admissible interventions together with an observable outcome at some subsequent horizon", with f_τ(h) = P(O_τ | h, do(τ)) (CLAIM-1732, quoting A). If R(h) = R(h′), both histories receive the same prediction, each within ε of its true value, so their true values differ by at most 2ε; the bound is attained at true values 0.5 − ε and 0.5 + ε, both predicted 0.5 (CLAIM-1732). The exact case is the causal-state construction the record already holds, and the predictive-state construction with formative interventions as actions (CLAIM-1732). A's reading: "A learner capable of making sufficiently comprehensive developmental predictions cannot discard distinctions that are causally consequential to the tested developmental alternatives", a result "about what distinctions must be available, not necessarily how they are represented" (CLAIM-1732, quoting A). It does not say "That the learner holds the distinctions in any particular form, or holds the quotient as a state it can update" (CLAIM-1732).

> *CLAIM-1776. Proposed; demonstrated; thesis. A's, as corrected by the filing assistant. Proof: written in the entry; A's bound holds only for predictions that are some model's, and the corrected bound is 2ε/κ otherwise.*

"For a class of causal models of learner–environment development and a family of formative interventions, let the separation modulus ω(r) be the least predictive difference the family shows between two models at causal distance at least r; then if a learner's predictions are those of some model in the class and lie within ε of the true model's, ω(r) > ε implies that model is within r of the true one, and where ω(r) ≥ κr it is within ε/κ, or within 2ε/κ of the nearest model when the predictions are no model's; the resolution of the inference is set jointly by the learner's error and the conditioning of the family, and the bound says nothing outside the class or the family, or about how or whether the learner realizes the model" (CLAIM-1776).

A stated the bound as d_causal(M̂, M*) ≤ E_pred/κ; "That holds only if the learner's predictions are exactly those of some model M̂ in the class; otherwise the nearest model is within 2E/κ (a correction by the assistant, Claude, in this session, checked below)" (CLAIM-1776). "As A says, the work is in establishing κ, which is 'likely to be highly dependent on the intervention repertoire and the observables'" (CLAIM-1776).

The entry also records where A's framing leaves its precedent. A offered the result as "a developmental counterpart to the Richens results"; the record's reading finds that those results bound the regret of a decision in an unmediated task, while "Acquiring a capability is a mediated decision, the case their Assumption 1 excludes", so "The counterpart is an inverse problem of system identification, not an instance of their theorem" (CLAIM-1776).

**What it does not say.** "That a learner's predictive organization realizes the model", which A itself marks "Not established"; and "That any family of formative interventions an actual inquiry meets is separating. A single learner cannot replicate an intervention on its own development" (CLAIM-1776).

## 6.6 A chain the record maps and does not assert

> *SYNTHESIS-107. Proposed (an account). Its shape ChatGPT's; "It maps and adds nothing".*

The record's account "Equivalence to capability: a proposed chain" sets out, "From equivalence to recursive capability, as a chain of separable achievements: differences cease to matter to a family of operations, the resulting classes become operative units, persistent organization replaces repeated work, operating, learning and inquiry costs change, possibly in different directions, and the new capabilities shape later experience and organization; each step is stated by its own entry, each can fail without the next, and the chain as a whole is a proposed sequence the record does not assert" (SYNTHESIS-107). Its "Not stated on the record" says what the chain lacks: "That systems which emerge commonly go through all five steps, or that each step tends to produce the next, is stated by no entry"; and "No case on record runs through more than two steps" (SYNTHESIS-107). It does not say "That emergence progresses through the steps automatically" (SYNTHESIS-107).

For this companion the chain is a candidate organizing frame for chapters 4, 6 and 7 (a coarse-graining, a capability, a reorganization), and it is a proposal, not a result.

## 6.7 Readings elsewhere

- **Mechanism interpretation.** That an organization's structure can make it more capable while it has fewer options (CLAIM-582's analogy); that readiness differs among organizations with the same output; that an inquiry should value a capability by where it would go with it (CLAIM-1575). Argued in the works on the governance of possibility and on developmental justice, which index capability loss by actor.
- **Empirical hypothesis.** That organizations exhibit the separations of §6.1 is "an analogy" (CLAIM-567); that a learner's developmental predictions are comprehensive enough for CLAIM-1732's bound to bite, and that any real family of interventions is separating (CLAIM-1776), are open. A lead the record holds would build benchmark families "in which an abstraction gives little present benefit but opens a new family of problems", which A calls "a direct test of CLAIM-1575" (LEAD-354, Open, A's).
- **Normative implication.** None is drawn in these entries.

## 6.8 What the area establishes, and what it does not

It establishes three strict implications that do not reverse (CLAIM-567), a cost of control that rank does not fix (CLAIM-345), the monotonicity of existential properties under added constraints and its failure for universal ones (CLAIM-582), and a definition of a capability's utility that differs from its natural rival (CLAIM-1575). Two Proposed bounds on developmental prediction are demonstrated (CLAIM-1732; CLAIM-1776), and the second was corrected at filing. A chain joining these to chapter 4 is mapped and not asserted (SYNTHESIS-107).

It does not establish that any organization's capabilities have these structures, how a capability's future distribution of questions could be known (CLAIM-1575 denies it can be, as stated), or that any real intervention family separates causal models (CLAIM-1776).
