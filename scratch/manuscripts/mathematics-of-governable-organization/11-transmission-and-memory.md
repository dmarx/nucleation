<!-- scratch/manuscripts/mathematics-of-governable-organization/11-transmission-and-memory.md -->

# 11. Transmission and Memory

## What a chain of copies keeps, and what a stored schema costs

**Abstract.** The tenth area concerns chains of restatement: a message retold, a practice taught, an entry restated across sessions. Its anchor separates two properties that ordinary talk of "fidelity" merges: retaining information about where a chain started, and staying close to the starting distribution (CLAIM-270). From it the record builds a small, connected theory. An observable conserved exactly at every step keeps information about the start, bounded below for every generation, and a bounded conservation defect does not (CLAIM-635); in a linear Gaussian step, a contracted feature forgets its start geometrically, a feature copied with error forgets it only as 1/n, and only a feature copied exactly keeps it (CLAIM-779); and drift splits into four kinds by how each feature is copied, varying independently of retention (CLAIM-773). The temporal bound of chapter 9 (CLAIM-267) bounds how per-step errors compound. A demonstrated condition says when a representation's circulation amplifies its own realization (CLAIM-1333), and it maps exactly onto an earlier condition on coupled meaning and influence (CLAIM-330). The line-bound readings of these results are held at interpretive (CLAIM-081; CLAIM-056) or empirical (CLAIM-090) warrants. For memory, chapter 7's result that present adequacy does not rank schemas (CLAIM-1639) belongs here too. The outline records "None" as the gaps in this area's results; this chapter confirms that, with two qualifications.

## 11.1 Two quantities easy to conflate

> *CLAIM-270. Active; demonstrated; thesis. The general content of an interpretive claim, filed alone under ADR-040. Proof: a construction of the four combinations, written in a note on the entry.*

"Retaining information about where a Markov chain started and staying close to the starting distribution are different properties: a chain can forget its initial state while its distribution stays far from where it began, so convergence is not preservation and losing information about the origin is not degradation" (CLAIM-270).

For a chain U_0 → U_1 → … → U_n, the entry separates "**Retention**, I(U_0; U_n), or I(G(U_0); U_n) for a feature G: information about a particular starting point" from "**Drift**, D[P(U_n), P(U_0)]: how far the population's distribution has moved from where it began" (CLAIM-270). "They come apart in both directions" (CLAIM-270). The data-processing inequality says retention cannot increase along a Markov chain; it is "not a theorem that messages get less comprehensible" (CLAIM-270, quoting its source).

**The construction.** On two states {a, b}, with drift in total variation and one step:

| start P(U_0) | kernel | retention I(U_0; U_1) | drift TV(P(U_1), P(U_0)) |
|---|---|---|---|
| (1/2, 1/2) | both states go to a | 0 | 1/2 |
| (1/2, 1/2) | resample uniformly | 0 | 0 |
| (0.9, 0.1) | swap a and b | H(U_0), the maximum | 0.8 |
| (0.9, 0.1) | identity | H(U_0), the maximum | 0 |

"The first two rows have the same retention and different drift. The last two do as well, so neither quantity is a function of the other" (CLAIM-270, its note of 2026-10-19). That meets the defeater's terms, which ask for "A proof that, for Markov chains in general, the mutual information between the initial state and the n-th state and the divergence of the n-th marginal from the initial distribution are monotone functions of one another", and fails it (CLAIM-270).

**What it does not say.** "Which quantity matters for a given question. That depends on whether the question is about the original or about the convention"; and "That a real transmission chain is Markov. Adding independent historical evidence to later states changes the graph and invalidates a naive use of the inequality" (CLAIM-270).

**Its pair under ADR-040.** The line-bound reading is CLAIM-081 (Active, interpretive): "Retaining information about the ancestor and drifting in the population's distribution are different profiles: a chain can forget where it started while staying far from the original, so convergence is not preservation and transmission is not degradation" (CLAIM-081). Its defeater is empirical and domain-bound: "In serial reconstruction, ancestral information retention and distributional drift from the source always move together" (CLAIM-081). The pair is the record's cleanest illustration of ADR-040: the same sentence, nearly, at two warrants, one defeated by an error in a construction and the other by a finding in a domain.

## 11.2 Conserved observables remember the start

> *CLAIM-635. Active; demonstrated; thesis. The filing assistant's. Proof: written in the entry in four steps, "re-checked" by a second checker at a status review; a numerical check on 3,000 random chains. Rests on CLAIM-107 and CLAIM-270.*

"Under Markov reconstruction kernels, an observable conserved exactly at every step and not constant on the support of the starting law keeps information about the start at every generation, bounded below independently of the generation, so such a chain cannot converge to a law independent of its start, while a bounded conservation defect does not prevent forgetting" (CLAIM-635).

The bound: for a chain with kernels K_1, K_2, …, possibly different at each step, and an observable f with K_i f = f for every i, with m = E f(S_0) and g = f − m not almost surely zero, "for every n, I(S_0; S_n) ≥ (E|g(S_0)|)² / (2‖g‖∞²) nats" (CLAIM-635).

**The proof, as the entry gives it.**

1. Since K_i 1 = 1, g is harmonic for every K_i too, so by the martingale step of CLAIM-107 (Active, demonstrated), E[g(S_n) | S_0] = g(S_0) for every n.
2. "Let h(x, y) = sgn(g(x)) g(y), so |h| ≤ ‖g‖∞. Under the joint law of (S_0, S_n), E[h] = E[sgn(g(S_0)) g(S_0)] = E|g(S_0)| by step 1. Under the product of the marginals, E[h] = E[sgn(g(S_0))] · E g(S_n) = 0."
3. The difference of a bounded function's means under two laws is at most 2‖h‖∞ times their total-variation distance.
4. "Pinsker's inequality gives TV(joint, product) ≤ √(I(S_0; S_n)/2) in nats. Squaring gives the bound" (CLAIM-635).

"The bound does not depend on n, and it needs no irreducibility or time-homogeneity", and "On a finite irreducible chain only constants are harmonic (CLAIM-107), and the claim is empty there" (CLAIM-635).

**A bounded defect does not prevent forgetting.** "On {0, 1} let each kernel flip the state with probability p ∈ (0, 1), and f(x) = x. Then ‖K f − f‖∞ = p, the mean drifts by at most np (CLAIM-107), and I(S_0; S_n) → 0, so the chain forgets its start" (CLAIM-635).

**A check.** With a uniform start on {0, 1}, identity kernels and f(x) = x, the bound gives 1/2 nat against a true ln 2; over 3,000 random reducible, time-dependent five-state chains with a harmonic f, the bound held in every case (CLAIM-635).

The entry states the join it makes: "CLAIM-107 has the martingale and says when non-constant harmonic observables exist; CLAIM-270 and CLAIM-081 separate retention from drift; no entry joins conservation to retention" (CLAIM-635). It was admitted by ADR-075's derivation route.

## 11.3 Three rates of forgetting

> *CLAIM-779. Active; demonstrated; thesis. The filing assistant's. Proof: a closed-form derivation written in the entry; checked by simulation with 200,000 chains. Rests on CLAIM-635 and CLAIM-270.*

"In a linear Gaussian restatement step with per-step noise, the information a feature keeps about its start falls geometrically, as a to the power 2n, where the step contracts the feature, and only as 1/n where the step copies it with error: a feature copied with any error drifts slowly instead of settling, and only a feature copied exactly keeps its start" (CLAIM-779).

**The derivation.** For x_{n+1} = a·x_n + (1 − a)·c + σ·ξ_n with ξ_n i.i.d. standard normal and x_0 ~ N(0, s²), "x_n = aⁿx_0 + (1 − aⁿ)c + noise of variance V_n, V_n = σ²(1 − a²ⁿ)/(1 − a²) for |a| < 1, and V_n = nσ² for a = 1", and since the pair is jointly Gaussian, "I(x_0; x_n) = ½ ln(1 + a²ⁿ s² / V_n)" (CLAIM-779). Three cases follow:

- **Contracting (|a| < 1).** I ≈ ½ a²ⁿ s²(1 − a²)/σ²: "the start is forgotten geometrically, and x_n settles near c".
- **Copied with error (a = 1, σ > 0).** I = ½ ln(1 + s²/(nσ²)) ≈ s²/(2nσ²): "the start is forgotten, but only as 1/n, and the feature does not settle; it random-walks with spread √n·σ."
- **Copied exactly (a = 1, σ = 0).** x_n = x_0: "the start is kept whole. This is CLAIM-635's case" (CLAIM-779).

The check: at a = 1, n·I rose toward s²/(2σ²) = 50, at 12.0, 34.7 and 44.6 for n = 10, 100 and 400 (CLAIM-779).

**What it does not say.** "Not that noiseless contraction forgets in the information sense. With σ = 0 and |a| < 1, x_0 is recoverable in principle from x_n … Forgetting in information needs noise"; and "Not that restatement is linear or Gaussian. … That the neutral case forgets polynomially and not geometrically beyond this model is not shown" (CLAIM-779).

## 11.4 Four kinds of drift

> *CLAIM-773. Active; demonstrated; thesis. The filing assistant's, at the owner's request for a formal account of drift. Proof: the model of CLAIM-779 with a bias added, derived in the entry; exit and crossing times checked by simulation.*

"In a linear Gaussian restatement step, an idea's drift from its source splits by the part of the step each feature lies in: a contracted feature drifts toward the convention and stops there, a feature copied with random error drifts undirected as the square root of the number of steps, a feature copied with a bias drifts directed and without bound, and a conserved one does not drift; a constant bias costs no retention, so drift and retention vary independently" (CLAIM-773). The statement continues with the number of restatements before a feature passes a distance δ: "about δ²/σ² restatements by random error, after ln(D/(D − δ))/ln(1/a) by contraction toward a convention at distance D > δ, and by contraction toward a convention nearer than δ only through noise" (CLAIM-773).

| Part | E[d_n \| x_0] | Var(d_n \| x_0) | Kind |
|---|---|---|---|
| contracting, a < 1 | (1 − aⁿ)(c − x_0) | σ²(1 − a²ⁿ)/(1 − a²) | directed, saturating at the convention |
| copied with error, a = 1, μ = 0 | 0 | nσ² | undirected, diffusive, RMS √n·σ |
| copied with bias, a = 1, μ ≠ 0 | nμ | nσ² | directed, unbounded, linear in n |
| conserved, a = 1, μ = σ = 0 | 0 | 0 | none |

(CLAIM-773). The independence of drift and retention follows because "I(x_0; x_n) = ½ ln(1 + a²ⁿ s²/V_n) … does not depend on μ: a constant shift is invertible and loses nothing", so a biased, noiseless copy has "drift nμ, retention whole" (CLAIM-773). "Every combination of large or small drift with high or low retention occurs. CLAIM-081 and CLAIM-270 hold that the two are different profiles; this constructs each pairing in one model" (CLAIM-773).

**A caveat the entry states.** The discrete-step overshoot correction it uses, "about 0.583σ (−ζ(½)/√(2π), cited from memory and not on the record)", is flagged as such (CLAIM-773). The estimate it supports, (δ + 0.583σ)²/σ², is a refinement of the leading-order δ²/σ², and the simulations matched it (31.7 steps against 31.2, and 112.5 against 112.0) (CLAIM-773). This monograph reports the constant as the entry does: used, checked against simulation, not sourced.

**What it does not say.** "Not that restatement is linear, Gaussian or one feature at a time"; "Not that distance is the only drift that matters. A change of identity with every distance small … is outside it"; "Not that drift is loss. The biased, noiseless case drifts without bound and loses nothing"; and nothing about "distortion that breaks the triangle inequality" (CLAIM-773).

**The reading built on these.** A Proposed interpretive claim joins them into a thesis about the record itself: "Forgetting a source and anchoring to it are one contraction, told apart by what each restatement step conserves exactly" (CLAIM-772, Proposed, interpretive). CLAIM-779 says its rates are what "CLAIM-772's three kinds of feature are distinguished by" (CLAIM-779). In the four-object arrangement CLAIM-772 is the mechanism interpretation, and it is the one that has not been adopted.

## 11.5 How per-step errors compound along a chain

CLAIM-267 (Active, demonstrated), stated in chapter 9 (§9.3), bounds the end-to-end error of a chain of maps by the per-step discrepancies weighted by the later Lipschitz constants. Its line-bound reading is CLAIM-056 (Active, interpretive): "Local transport errors in a reconstruction chain are bounded by the per-step discrepancies weighted by the sensitivity of the later reconstructions, so the same local error can be damped, accumulated or amplified, and local similarity can coexist with large global drift; the bound measures departure from a reference transport, not whether the act survives" (CLAIM-056). The interpretive entry's defeater is a test that could be run: a chain "whose per-step kernels are estimated from several independent retellers on held-out and perturbed inputs, in a metric fixed before the data, and whose end-to-end departure from the reference transport … exceeds the bound computed from those estimates by more than their estimation error" (CLAIM-056). And it says the bound "is an upper bound. Its constants belong to the retellers' kernels, which a chain with one retelling per node cannot estimate" (CLAIM-056).

The two entries are the second ADR-040 pair in this area. The demonstrated half can only be defeated by an error in the triangle inequality; the interpretive half can be defeated by a chain that is not a composition of per-step transports, "as when a reteller sees earlier generations" (CLAIM-056).

## 11.6 What the evidence on human chains adds

> *CLAIM-090. Active; empirical; thesis.*

"Serial transmission is reconstructive and filtered by the transmitters' inductive biases, so a stable endpoint can be far from the ancestral utterance while remaining interpretable" (CLAIM-090). It is the area's only empirical entry, and the outline lists it for that reason: the formal results of §§11.1–11.4 say that convergence and preservation can come apart, and CLAIM-090 says that in human serial-reproduction chains they do. Its source is a manuscript citing experimental work, and the entry records that the classical serial-reproduction study it names "is unread here" (CLAIM-090). Its defeater is a chain "whose stationary output tracks the ancestral input rather than any measured prior of the transmitters" (CLAIM-090).

## 11.7 When circulation amplifies realization

> *CLAIM-1333. Active; demonstrated; thesis. A's model and condition; "The algebra and the mapping to CLAIM-330 are checked". Proof: a 2 × 2 stability argument written in the entry; checked on 100,000 random draws.*

"In a linear model of a representation's cultural salience and its material or organizational realization, each decaying alone and each raising the other, the representation's circulation amplifies its own realization exactly when the product of the two gains exceeds the product of the two decay rates, so hyperstitional efficacy is a property of the coupling between a representation and the activity that can realize it, not of the representation; it is the continuous-time form of the meaning–authority condition" (CLAIM-1333).

**The derivation.** For ṁ = αr − μm and ṙ = βm − νr, "The Jacobian is [[−μ, α], [β, −ν]], with trace −(μ + ν) < 0 and determinant μν − αβ. A real 2×2 system with negative trace has an eigenvalue with positive real part exactly when its determinant is negative, so the zero state is unstable exactly when αβ > μν" (CLAIM-1333).

**The mapping, which the entry states.** The discrete map x_{t+1} = Ax corresponds to ẋ = (A − I)x; with A = [[α′, β′], [γ′, δ′]], "μ = 1 − α′, ν = 1 − δ′ and CLAIM-330's β′γ′ > (1 − α′)(1 − δ′) becomes αβ > μν, under CLAIM-330's conditions (nonnegative entries, α′, δ′ < 1). A10's 'continuous-time analogue' is exact" (CLAIM-1333). CLAIM-330 (Active, demonstrated) is the record's earlier result that "In the coupled meaning–influence model linearized at its symmetric state, with each field stable alone and nonnegative couplings, the coupling destabilizes symmetry exactly when βγ > (1 − α)(1 − δ): only the loop can do it" (CLAIM-330). This is one of the correspondences between results that the record states exactly, and chapter 12 counts it.

**Its defeater has two parts**, the first object 1's and the second object 3's: "An error in the stability condition …; or, for the reading, a showing that representations whose circulation helped bring about what they say differ from those whose circulation did not in a property of the representation alone, with the gains of the activity that realizes them held fixed" (CLAIM-1333). Chapter 1 lists the entry among those a four-object split would divide. The summary is explicit about the limit: "It is a condition on gains in a model, not a way to measure them" (CLAIM-1333).

**What it does not say.** "**Not that hyperstition is a mechanism the record lacked.** … The claim adds a condition, in a model, for when the circuit amplifies"; and not a way to tell, in a case, which judgements' circulation helps make them true (CLAIM-1333).

## 11.8 Memory: present adequacy does not rank schemas

The outline places CLAIM-1639 in this area as well as in the reorganization area. Its statement and construction are in chapter 7 (§7.2): "A memory schema can be operationally adequate and developmentally inadequate" (CLAIM-1639), under an exact condition on the upkeep of compiled operations, 2m < s < 5m, with controls. For transmission, its bearing is this: a memory is a chain of restatements whose schema fixes what is copied exactly and what is contracted (CLAIM-772, Proposed), and CLAIM-1639 says that the schema best for present service can be the costliest to change when what must be copied exactly changes. The join between the two, that the conserved part of a restatement step is the part a schema compiles, is the drafter's, and chapter 12 lists it as a candidate, not a result.

## 11.9 Readings elsewhere

- **Mechanism interpretation.** That a tradition can be stable and unfaithful; that an anchored record copies its content exactly and lets its form contract (CLAIM-772, Proposed); that a representation's efficacy lies in the coupling with what realizes it (CLAIM-1333's reading). Argued in the work on memes that make worlds (its §2 and §6, per the outline) and the work on the governance of memory.
- **Empirical hypothesis.** That human chains converge to their transmitters' priors (CLAIM-090); that retention and drift come apart in serial reconstruction (CLAIM-081's defeater); that real retellings compose as per-step transports (CLAIM-056's defeater).
- **Normative implication.** Not drawn in these entries. CLAIM-270 says only that which quantity matters "depends on whether the question is about the original or about the convention".

## 11.10 What the area establishes, and what it does not

It establishes that retention and drift are independent (CLAIM-270); that exact conservation of a non-constant observable keeps a generation-independent lower bound on retention and a bounded defect does not (CLAIM-635); three rates of forgetting in a linear Gaussian model (CLAIM-779); four kinds of drift in the same model, independent of retention (CLAIM-773); the compounding of per-step errors (CLAIM-267); and an exact stability condition for coupled circulation and realization, mapping exactly onto an earlier discrete condition (CLAIM-1333; CLAIM-330).

Two qualifications on the outline's "None" for the area's gaps. First, three of its results are proved only for a linear Gaussian model, and CLAIM-779 says that the polynomial rate of the neutral case "beyond this model is not shown". Second, one constant in CLAIM-773 is "cited from memory and not on the record". Neither is a gap in what the entries claim, since each says so; both are places where a reader of this monograph should not generalize.
