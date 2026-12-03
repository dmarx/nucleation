# Reader report: Richens & Everitt (2024), "Robust agents learn causal world models"

Reader, 2026-12-03. Status: report drafted. Downloads stay in the scratchpad, not committed.

## Provenance
- Read: arXiv 2402.10877v7 (19 Jul 2024), PDF, 33 pp., from https://arxiv.org/pdf/2402.10877, as text via pdftotext.
- Read in full: abstract, §§1-6 (pp. 1-10); Appendix A (setup, parameterisation, shifts, policy oracle; pp. 15-18); B (simplified proof; pp. 18-19); Lemma 6 and the proof of Theorem 2 in D (pp. 27-28); E (proof of Theorem 3; p. 29); F (experiments; pp. 29-31); G (transportability and the causal hierarchy theorem; pp. 30-33).
- Skimmed only: Appendix C (proof of Theorem 1, pp. 19-26) and Lemma 5 in D. Not read: references.

## Copies located (2026-12-03)
- https://arxiv.org/abs/2402.10877: abstract page, fetched 200. It gives v1-v7 and the comment "ICLR 2024 (oral). Updated agents section, new corollary".
- https://arxiv.org/pdf/2402.10877: arXiv PDF (v7), fetched 200, read.
- OpenReview forum pOoKI3ouv1 (https://openreview.net/forum?id=pOoKI3ouv1): found through the documented API at api2.openreview.net (venue "ICLR 2024 oral"). Its PDF, /pdf/82e4b7b89fa93d52b6278d9d868ccb4800abb8ff.pdf, was not fetched because arXiv v7 is later and sufficient. Nothing stopped a fetch.
- Found by the same search and not read: OpenReview JvHif4fyeP, "Agents Robust to Distribution Shifts Learn Causal World Models Even Under Mediation", NeurIPS 2025 poster. It is a follow-up that targets this paper's Assumption 1 (see Limitations).

## Bibliographic data
Jonathan Richens and Tom Everitt (both Google DeepMind). "Robust agents learn causal world models". International Conference on Learning Representations (ICLR) 2024, oral. arXiv:2402.10877 [cs.AI]; v1 submitted 16 Feb 2024; v7, read here, 19 Jul 2024.

## Summary
The setting is a single-decision, single-utility causal influence diagram (CID) over finite variables. The environment is a causal Bayesian network (CBN) over a causally sufficient set C. The agent's decision does not affect any ancestor of the utility (unmediated), and the optimal policy depends on the environment's distribution (domain dependence).

Suppose we are given the policy an agent returns in every shifted domain σ, where σ ranges over all mixtures of local interventions on C. If those policies are optimal, then for almost all CIDs the DAG and the joint distribution over the utility's ancestors can be identified from the policies alone (Thm 1). If they are only δ-regret-bounded, an approximate CBN can be identified: a subgraph of the true DAG and parameters within γ(δ), linear in δ for small δ (Thm 2). Conversely, an approximate CBN yields regret-bounded policies (Thm 3). Corollary 1 reads this as saying that an agent whose σ-conditioned policy meets the bound "is informationally equivalent to" an approximate causal model.

## Contribution
The necessity direction. Sufficiency, that a causal model gives regret-bounded policies under shift, was already known from transportability. The paper shows that regret-bounded adaptation to known local shifts already fixes the causal model. It does this without assuming that the agent's inductive biases are causal (§5, App. G). In Pearl's hierarchy, the optimal-policy oracle over mixtures of local interventions is "L2-complete" (§3.2, p. 7).

## Key results
- **Thm 1** (p. 5; proof App. C): "we can identify the directed acyclic graph G and joint distribution P over all ancestors of the utility AncU given {π*σ(d | paD)}σ∈Σ ... Σ is the set of all mixtures of local interventions."
- **Thm 2** (p. 5; proof App. D): "|P′(vi | pai) − P(vi | pai)| ≤ γ(δ) ... γ(0) = 0 and γ(δ) grows linearly in δ for small regret δ ≪ Eπ*[U]." For δ > 0 only a subgraph is recovered: "no false positives", and a missed parent has a causal effect of "O(δ)" (p. 28).
- **Thm 3** (p. 6; App. E): sufficiency, with "regret δ grows linearly in ϵ."
- Together (p. 6): "learning an approximate causal model of the data generating process is necessary and sufficient for learning regret-bounded policies under local interventions."
- **Corollary 1** (p. 6): "π is informationally equivalent to an approximation M′ of M, with M′ → M smoothly as δ → 0." What it means (p. 7): "any associative or causal query that can be identified using the true causal model ... can be identified using π(d | paD, σ)."
- **Known versus unknown shifts** (p. 6): the agent "conditions their policy on σ". Adapting to known shifts is "strictly easier", so the necessity carries over to unknown shifts (fn. 4).
- **Causal inference** (p. 7): "Theorem 1 can be summarised as Π*Σ is L2-complete."
- **Experiments** (App. F, pp. 29-31): binary D, X and Y, 1000 random CIDs. "when the regret bound is 30% of the expected utility difference, we can still identify the correct causal structure in ∼ 90%" of cases. The empirical error grows "sub-linear[ly]".

## Assumptions (as stated)
- **Finite variables**: |dom(V)| < ∞ (p. 2).
- **CBN on a DAG**: acyclic, as in Def. 1. The environment's variables C are causally sufficient, which the paper notes always exists (p. 3, by Reichenbach, App. A.3).
- **Single decision, single utility.** The utility function U(paU) is known to the reconstructor (p. 3). The reconstruction in App. F also assumes knowledge of the set C and of U (pp. 29-30).
- **Observability.** No assumption about what the agent observes beyond PaD ⊆ C: "Note, this assumes the agent is robust to distributional shifts on a causally sufficient set of variables C, not that the set of variables the agent observes is causally sufficient" (p. 5). The latents need not be observed by anyone. The reconstructor only needs to be able to intervene on them and read the decision.
- **Assumption 1, unmediated**: "DescD ∩ AncU = ∅" (p. 3). This excludes MDPs where actions change the state, i.e. "most control and reinforcement learning tasks" (p. 16). (Footnote 1 recasts an MDP as one decision, the choice of policy, but §2.2 still lists mediated MDPs as not covered.)
- **Assumption 2, domain dependence** (p. 4). Lemma 1 then gives D ∈ PaU.
- **The shift family**: all mixtures of local interventions on C. A local intervention is do(Vi = f(vi)), "not conditional on any other endogenous variables" (Def. 2, p. 3). This includes hard interventions, translations, NOT, noise, and dropping policy inputs (masking). It excludes changes to U or D, changes to the variable set, and selection bias (pp. 4, 18). Limitations: "local interventions on all environment variables" (p. 9).
- **Regret**: δ := Eπ*[U] − Eπ[U], in each shifted CID M(σ), with utility normalised to [0,1] (pp. 3, 17). The bound must hold uniformly over all σ ∈ Σ (Def. 5, p. 18).
- **Generic parameters**: "almost all CIDs", meaning the failures have Lebesgue measure zero, via Meek and Okamoto (pp. 5, 17-18). A counterexample is given where a variable changes only the variance of U (p. 5).
- **Known shift**: σ is an input to the policy (Cor. 1).
- **Policy, not internals**: the policy oracle "specifies only what policy the agent returns ... It does not specify how this policy is generated" (p. 18). The conclusion says the result holds "regardless of how the agent is trained or the details of its architecture" (p. 10).

## Concepts
- causal influence diagram
- unmediated decision task
- domain dependence
- local intervention and mixed intervention
- domain indicator / regime node σ
- δ-optimal policy oracle
- informational equivalence (of a policy and a causal model)
- L2-completeness
- critical mixture / indifference point q_crit: the recovery device (App. B). This is the analogue of the 2025 paper's either-or goals.
- a "more precise, causal good regulator theorem" (p. 8)
- "no competence without understanding" (p. 9)

## Verdict on the synthesis's characterization (source.md §2)
"Under specified assumptions, an agent satisfying a regret bound across a sufficiently rich family of interventional distribution shifts must encode an approximate causal model of the data-generating process." This is accurate as a gloss of the abstract, with four precisions it omits:

1. **"Sufficiently rich" means all mixtures of local interventions on every variable of a causally sufficient C.** The bound must hold for each of them uniformly. The authors expect only partial causal knowledge from smaller families (p. 9), but they prove nothing for them.
2. **"Encode" means recoverable from the σ-conditioned policy**: informational equivalence (p. 7). It does not mean an internal component. The recovery is done by an external reconstructor who knows C and U and can apply the shifts.
3. **The model recovered is the CBN over AncU only, not over all of C.** It is the exact DAG for almost all CIDs at δ = 0. For δ > 0 it is a sparse subgraph, with no false edges and missed edges of O(δ) effect. The parameter error is linear only to first order in small δ (Lemma 6 carries O(δ²) terms). The paper gives no closed-form global γ.
4. **It holds only for unmediated tasks.** The decision must not influence the environment.

The synthesis's §2 list of record codes all concern the 2025 paper. None was filed from this one, and the record holds no LIT for it (grep for 2402.10877: no hit).

## The synthesis's "developmental counterpart" and "family of developmental tests"
The mapping is weak in three places.

**(a) The formative interventions in the synthesis are the learner's own acts on itself: acquiring a capability.** They change what later inquiry can reach. That is a mediated decision task in exactly the sense Assumption 1 excludes. In this paper, the shifts are exogenous interventions on environment variables applied by someone other than the agent, and the agent's decision changes nothing upstream of U. The mediated case is left as a conjecture: "We expect Theorems 1 and 2 can be extended to active decision tasks" (p. 9). It is the subject of a 2025 follow-up not read here.

**(b) The quantity bounded differs.** Here it is regret of a decision in each shifted domain. The single response variable is the decision, which is much coarser than a prediction. The synthesis bounds prediction error on P(O_τ | h, do(τ)). A learner that predicts interventional distributions over a family of tests is already answering L2 queries directly. Recovering a causal model from those is ordinary causal identification from interventional data. The surprise of this paper, that decisions alone suffice (p. 7, "Why is this surprising?"), does not carry over to that formulation. So this paper is not a precedent for the synthesis's separation inequality.

**(c) The synthesis's tests are sequences of interventions on the learner–environment state with outcomes at a horizon.** Their richness is undeclared. This paper's family is fixed and complete: all mixtures of local interventions on each variable, including the latent ones. It also needs the variable set and U to be known.

The closest correct analogue would be this. A learner whose choice of capability to acquire stays near-optimal under every known local shift to an exogenous, unmediated developmental environment yields that environment's CBN over the ancestors of its utility. That is not the synthesis's claim.

## Bearing on the record's codes
- **CLAIM-513** (counter, Active): consistent with it, and an earlier instance of the same pattern. Here the claim is causal (L2) rather than about transition dynamics, the family is shifts on a fixed task rather than many goals, and the task is unmediated rather than full-observation MDPs. Like CLAIM-513, it is silent on internals. CLAIM-513's "what it does not say" about single fixed objectives needs a qualification: this paper gets a model from a single utility under many domain shifts. Its Figure 4 says domain shifts subsume task shifts ("Π*U ⊆ Π*C").
- **THEORY-1260**: yes, the lookup-table corollary holds of this paper too. Def. 5 and Cor. 1 constrain only the map σ ↦ π(d | paD, σ). The authors' "informationally equivalent" (p. 7) and "regardless of ... architecture" (p. 10) are the same policy-level sense. (Reader's inference, not in the paper:) one caveat applies. Σ includes mixtures with real-valued weights, and the recovery probes arbitrary q, so a literal finite table over Σ cannot implement the map exactly. A table over a finite discretisation implements only a δ-bounded oracle, which Theorem 2 covers. The paper's own wording, "we can always extract an interpretable causal model of the system it is controlling" (p. 9) and "learning causal representations is necessary" (p. 1), sometimes reads stronger than its theorem.
- **THEORY-1249**: a precursor with a different mechanism. Here the indifference point of mixed interventions does the work, where THEORY-1249 uses a binomial-median switch. The error forms differ: linear in δ to first order, versus √(·/((n−1)(1−δ))). This paper has no depth parameter: richness comes from the set of shifts, not from goal depth.
- **CLAIM-519** (thesis, Proposed): this paper does not meet its defeated_if. There is no matched-resource comparison and no intervention on internals, and it claims policy-level equivalence. It sits with CLAIM-513 as an objection to the functional reading only.
- **QUESTION-362**: it adds a sixth input to the "behaviourally encoded world model" row. That row is about causal (interventional) structure recovered by an external reconstructor from a σ-conditioned policy. Its "recoverable is not available" distinction applies verbatim: the reconstructor, not the agent, runs the q_crit search.
- **CLAIM-1580** (owner's thesis): bears only by analogy. Its "model mapping μ_E to μ_{E∪p}" is a predictive model of a mediated, self-caused shift. This paper's necessity theorem does not reach it, by (a) and (b) above. It neither supports nor threatens the claim. At most it suggests what a necessity result for CLAIM-1580 would need: a declared, complete family of known shifts, and a decision whose regret is bounded under each.
- **LIT-1891 / NOTE-1469**: the 2025 paper is this one's successor. It moves to mediated MDPs, at the price of full observation and determinism. A LIT for 2402.10877 would sit beside LIT-1891.

## Limitations
The authors' own:
- the large shift family;
- weaker recovery at larger δ;
- unmediated tasks only (p. 9).

Gaps in the argument (reader's):
1. "γ(δ) grows linearly" is a first-order statement. The constants depend on the model parameters through 1/(β(c′k) − β(c″k)) and Δ0, and they can blow up near degenerate utilities. No uniform bound is given.
2. The "almost all" genericity excludes finely tuned environments. Designed or adversarial environments, and agents in them, may be among those.
3. The reconstructor must know C, U and the shifts. "Robust agents learn causal models" is shorthand for "an informed observer can compute the model from the robust agent's policy".
4. Corollary 1 assumes known shifts. Fn. 4's reduction of unknown shifts to known ones assumes the agent still meets the bound for every σ.
5. Appendix C was only skimmed here. The general proof (Case 2, policy-input masking) is unchecked by this reader.
6. The experiments cover only two binary latents with hard interventions (App. F).

## Candidate THEORY sentence
Richens and Everitt (2024) prove the following. In a finite, unmediated, single-decision causal influence diagram with domain dependence, an agent's policy, conditioned on the shift and within regret δ under every mixture of local interventions on a causally sufficient set of environment variables, determines for almost all such diagrams the causal graph and joint distribution over the utility's ancestors. For δ > 0 this is a subgraph with no false edges and parameters within an error linear in δ for small δ. Conversely, such a model yields regret-bounded policies. So, at the level of the policy rather than its implementation, regret-bounded adaptation to these shifts is equivalent to having an approximate causal model.

promote_when: A check of the proofs of Theorems 1 and 2 (Appendices C-D of arXiv 2402.10877v7) confirms that, under Assumptions 1-2 and the full family of mixed local interventions, the policy oracle determines the DAG and the joint over AncU exactly for generic parameters, and to a no-false-edge subgraph with parameter error linear in small δ otherwise.

## Recheck: held entries the first search missed
I searched claims.d, theory.d, questions.d, terms.d, cases.d, distinctions.d and leads.d for: distributional shift, causal Bayesian network, regret bound, domain generalisation/adaptation, unmediated, causal influence diagram, transportability, good regulator, causal hierarchy, causal representation learning, causal world model, local intervention, policy oracle, Richens.

Pertinent hits not named in the brief:
- **THEORY-527** (Active), "Causal game graphs recoverable by intervention". It is from Kenton, Kumar, Farquhar, Richens, MacDermott & Everitt 2022 (LIT-909). This paper cites that line for its definition of agents (p. 6) and uses the same mechanised-CID machinery.
- **THEORY-801** (Proposed), "Agents are systems that would adapt their policy". This is the definition this paper adopts on p. 6 ("would change their behaviour if they knew the consequences of their actions had changed").
- **CLAIM-991** (Proposed): "competence fixes readable, not answerable, queries". This is the record's version of the external-reconstructor point above.
- **CLAIM-514** (Proposed): world-modeling as a family of capabilities.
- **CASE-187** (Active), **CASE-384** (Proposed) and **LEAD-160** (Open): the matched-competence study, which tests the 2025 composite goals, not this paper's shifts.
- **CLAIM-1457** (Proposed): shortcut harm by "jurisdiction" under distribution shift. It is the non-causal shortcut view that this paper's necessity result constrains, but only for the full local-shift family.

The remaining term hits are unrelated: THEORY-580 and THEORY-710 (CBN as a formalism), THEORY-1358 (causal hierarchy in one-shot causal learning), TERM-172, the domain-adaptation pretraining entries, THEORY-427, and the three "unmediated" hits, which use it in other senses.

No entry holds "good regulator", "causal influence diagram", "local intervention", "transportability" in the causal sense, or "causal representation learning".
