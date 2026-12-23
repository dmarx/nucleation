<!-- scratch/manuscripts/what-survives-translation/motivating/A47-proposal-v5.md
     Exchange: "Branch · Branch · Branch · Branch · Find Hofstadter Podcast"
     Share: https://chatgpt.com/share/6ac83fde-b150-83ea-9653-dda294f0883e
     Turn: A47 of the decoded transcript (2026-10-08 21:04 UTC); the record's A81–A84, proposal v5 (workbench 2026-10-09 023739)
     Verbatim: the turn's text exactly as the decoded transcript gives it, including its code and reasoning blocks; nothing trimmed. -->

# Manuscript Proposal — Version 5

<title size="xl">What Survives Translation?</title>

*Observational Geometry, Contextuality, and the Dynamics of Communicative Reconstruction*

**Proposed subtitle:** *A Sheaf-Theoretic Framework for Pragmatic Meaning, Translation, and Cultural Transmission*

<box gap={2}>
  <row align="center" wrap="wrap" gap={2}>
    <badge color="secondary">Theoretical framework</badge>
    <text color="secondary" size="xs">Formal pragmatics · Applied category theory · Computational cognition</text>
  </row>
  <text weight="medium">Central thesis</text>
  Communicative objects are characterized through overlapping constraints on observables distributed across multiple, partially ordered levels of description. Translation transports these locally constrained structures between communicative environments. Its fidelity is the graded, directed preservation of observational, pragmatic, and dynamical relationships, while repeated reconstruction changes both local interpretations and their global compatibility structure.
</box>

## Abstract — Proposed draft

Translation is conventionally understood through the preservation of semantic content, formal properties, communicative function, or audience response. These approaches typically presuppose identifiable properties of the source utterance that can be compared with corresponding properties of a target realization. We develop an alternative account grounded in the geometry of communicative observation. On this account, communicative objects are characterized by families of locally accessible observational constraints, whose relationships are organized by restriction, overlap, and compatibility rather than by a fixed hierarchy of representational objects.

Drawing on sheaf-theoretic contextuality, we represent communicative situations using measurement covers, local sections, and empirical models. We then define translation as a directed stochastic transport between such structures, equipped with quantitative measures of local distortion and changes in global compatibility. The framework accommodates transformations that preserve propositional content while altering speaker footing, illocutionary function, or interpersonal alignment, as well as transformations that substantially change linguistic form while preserving higher-order communicative relationships.

Composition of transport operations yields a dynamical theory of communicative transmission, accounting for cumulative distortion, contraction, amplification, and convergence toward cultural conventions. Context-conditioned language models provide computational realizations of these processes, while in-context learning and test-time training distinguish transient framing from adaptation of the interpreter. We develop experimental protocols for measuring observational transport, sequential framing effects, and the evolution of pragmatic structure through iterated reconstruction.

The resulting theory treats exact equivalence as a special case of graded structural preservation and makes the global compatibility of locally accessible meanings an empirical and mathematical question.

## The decisive conceptual change

The previous manuscripts treated a communicative object as a state carrying features at different abstraction levels. The strengthened synthesis instead treats the **observational structure as primary**.

This reverses the order of explanation:

<box border radius="xl" padding={3} gap={2}>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" weight="medium" size="xs">PREVIOUS FORMULATION</text>
      <box background="surface-secondary" radius="md" padding={2} align="center" gap={1}>
        **Global semantic state**
        <icon name="arrow-down" color="tertiary"/>
        <text size="sm">Hierarchical latent properties</text>
        <icon name="arrow-down" color="tertiary"/>
        <text size="sm">Observable responses</text>
      </box>
    </grid-item>
    <grid-item>
      <text color="secondary" weight="medium" size="xs">REVISED FORMULATION</text>
      <box background="surface-secondary" radius="md" padding={2} align="center" gap={1}>
        **Local observables**
        <icon name="arrow-down" color="tertiary"/>
        <text size="sm">Overlapping constraint regions</text>
        <icon name="arrow-down" color="tertiary"/>
        <text size="sm">Compatible realizations / obstructions</text>
      </box>
    </grid-item>
  </grid>
</box>

The crucial innovation is that a global communicative object is no longer stipulated in advance. We ask which locally observed distinctions can be reconciled, which remain multiply realizable, and which exhibit an obstruction to global reconciliation.

This draws directly on Abramsky and Brandenburger's distinction between local event assignments and the global-section properties of empirical models. <Cite ref="turn815729academia48"/>

---

# Detailed Manuscript Outline

## Part I. The problem: meaning across overlapping frames

### 1. Introduction — From translation equivalence to observational transport

- **1.1. Translation as selective preservation**
  - Introduce the problem of recognizing identity across substantial linguistic and pragmatic transformation.
  - Contrast lexical, semantic, illocutionary, and interactional criteria.
  - Present Hofstadter's translation experiments as a demonstration that different reconstructions preserve different aspects of a source.
  - **Cite:** Hofstadter (1997), *Le Ton beau de Marot*; Jakobson (1959); Nida (1964); Gutt (1991/2000).
  - **Why:** Establishes the problem and acknowledges the extensive prior art on pragmatic and functional equivalence.

- **1.2. The Villon–Henley case**
  - Introduce Henley's underworld rendering of Villon and our contemporary variants.
  - Show that “You blow it all on sex and booze” and “The high life eats your paycheck” can preserve a causal observation while producing different apparent relationships between speaker and audience.
  - Identify *delivery*, including footing and stance, as a constitutive variable in the communicative act.
  - **Cite:** Villon and Henley as primary sources; Austin (1962); Goffman (1981).

- **1.3. The observational turn**
  - Introduce the claim that communicative objects are identified through conjunctions of constraints obtained from different observational perspectives.
  - Distinguish levels of observability from levels of objects.
  - Argue that the appropriate mathematical structure is a cover of partially overlapping observations, not necessarily a fixed semantic vector.
  - Introduce the question of global compatibility.

- **1.4. Three running examples**
  - Literary translation: the Villon–Henley refrain.
  - Sequential transmission: the telephone game.
  - Computational interpretation: an LLM conditioned on different communicative contexts.
  - Explain how the three cases respectively expose local preservation, compositional drift, and experimentally controlled frame dependence.

- **1.5. Statement of contributions**
  - An observational account of communicative identity.
  - A directed transport framework for translations between observational structures.
  - Quantitative measures of pragmatic distortion.
  - A compositional theory of communicative reconstruction.
  - A computational research program using ICL, TTT, and contextuality measurements.

### 2. Speech acts and the observational structure of communication

- **2.1. Utterances as situated acts**
  - Establish propositional content, illocutionary force, and perlocutionary consequences.
  - Analyze how identical linguistic form can support distinct communicative acts.
  - **Cite:** Austin (1962), Searle (1969).

- **2.2. Footing, stance, and interpersonal relations**
  - Describe the speaker's position relative to an audience and to the content being communicated.
  - Distinguish affectionate teasing, reproach, commiseration, and condemnation.
  - **Cite:** Goffman (1981), Du Bois (2007).
  - **Why:** Supplies the pragmatics of delivery that motivated the entire project.

- **2.3. Observational levels form a partial order**
  - Identify families of linguistic, conceptual, pragmatic, interactional, and dynamical observations.
  - Specify refinement relations among measurement procedures rather than assuming one level is universally more abstract than another.
  - Represent the organization as a poset of observational contexts, permitting incomparable and overlapping regions.

- **2.4. Communicative objects as constrained realization spaces**
  - Begin with observational constraints \(R(o,v)\).
  - Define a locally identified object through the collection of states or assignments consistent with specified measurements.
  - Generalize from intersections in a shared state space to local sections defined on overlapping measurement contexts.
  - Establish the distinction between local identification and global realization.

## Part II. Sheaf-theoretic foundations

### 3. Observational covers and local sections

- **3.1. Measurement scenarios**
  - Define an observable set \(X\), outcome spaces \(O_x\), and a cover \(\mathcal M\) of admissible jointly observed sets.
  - Represent:
    \[
    \mathfrak S=(X,\mathcal M,\{O_x\}_{x\in X}).
    \]
  - Treat \(\mathcal M\) as specifying possible joint measurement arrangements.

- **3.2. The event presheaf**
  - Define:
    \[
    \mathcal E(U)=\prod_{x\in U}O_x.
    \]
  - Introduce restriction maps:
    \[
    \rho^U_V:\mathcal E(U)\to\mathcal E(V),
    \qquad V\subseteq U.
    \]
  - Explain how assignments to larger contexts restrict to assignments on their overlaps.
  - **Cite:** Abramsky and Brandenburger (2011). <Cite ref="turn815729academia48"/>

- **3.3. Local compatibility and gluing**
  - Define compatibility of local assignments on overlapping contexts.
  - Establish the gluing property for compatible assignments in the event sheaf.
  - Distinguish this mathematical property from the question of whether empirical constraints permit a global assignment.
  - Define a family of allowed local supports \(S_C\subseteq\mathcal E(C)\).

- **3.4. Objects as structured constraint families**
  - Characterize the observational identity of a communicative realization through compatible restrictions, supports, and their interrelations.
  - Define an object by its observational profile where a compatible global realization exists.
  - Where no such realization exists, retain the family of local constraints as the primary empirical object rather than inventing a global state.
  - Show how ambiguous communicative meaning can correspond to multiple compatible assignments, while incompatible constraints produce a different phenomenon.

- **3.5. Context-indexed observations**
  - Distinguish a nominally identical observable measured in different contexts.
  - Specify when those measurements may be treated as shared observables and when they must be indexed separately.
  - **Cite:** Dzhafarov, Kujala, and Cervantes (2015); Dzhafarov and Kujala's Contextuality-by-Default framework. <Cite ref="turn815729academia50"/>
  - **Why:** Provides a rigorous treatment of the direct influence of context on observed judgments.

### 4. Empirical models and global compatibility

- **4.1. Probability distributions over local assignments**
  - Associate each measurement context with an empirical distribution:
    \[
    e_C\in\mathcal D(\mathcal E(C)).
    \]
  - Define the empirical model \(e=\{e_C\}_{C\in\mathcal M}\).
  - Establish conditions for consistent marginalization on overlaps.

- **4.2. Global probability representations**
  - Define a global distribution \(p\in\mathcal D(\mathcal E(X))\).
  - Require its marginals to reproduce the local distributions:
    \[
    p|_C=e_C.
    \]
  - Characterize noncontextual empirical models through the existence of such an extension under the relevant compatibility assumptions.

- **4.3. Degrees and types of global obstruction**
  - Distinguish support-level obstructions from probability-level obstructions.
  - Introduce logical contextuality, strong contextuality, and probabilistic contextuality.
  - **Cite:** Abramsky and Brandenburger (2011); Abramsky, Mansfield, and Barbosa (2012), *The Cohomology of Non-Locality and Contextuality*. <Cite ref="turn815729academia51"/>

- **4.4. Graded contextuality**
  - Introduce the contextual fraction as one measure of the nonclassical component of an empirical model.
  - Explain its role as an observable structural descriptor rather than as the definition of translation fidelity.
  - **Cite:** Abramsky, Barbosa, and Mansfield (2017), *Contextual Fraction as a Measure of Contextuality*. <Cite ref="turn815729search0"/>

- **4.5. Pragmatic contextuality as an experimental question**
  - Construct measurement scenarios involving solidarity, condemnation, irony, footing, and conversational continuation.
  - Establish the distinction between ordinary context sensitivity and failures of global probabilistic compatibility.
  - Specify which measurement conditions permit standard sheaf-theoretic analysis and which require context-indexed methods.

## Part III. Translation as transport of observational structure

### 5. A theory of directed communicative transport

- **5.1. Source and target observational scenarios**
  - Define:
    \[
    \mathfrak S_o,\qquad \mathfrak S_t.
    \]
  - Permit differences in observable vocabularies, outcomes, and measurement covers.
  - Introduce correspondences between source and target observables and contexts.

- **5.2. Transport maps and kernels**
  - Define context correspondences:
    \[
    \tau:\mathcal M_o\to\mathcal M_t
    \]
    where appropriate.
  - Define outcome-level Markov kernels:
    \[
    K_C:\mathcal E_o(C)\rightsquigarrow
    \mathcal E_t(\tau(C)).
    \]
  - Require appropriate compatibility with restriction maps when a transport is intended to preserve observational structure.
  - Formulate the resulting construction as a morphism or lax morphism between observational systems.

- **5.3. Translation fidelity as directed distortion**
  - Define:
    \[
    D_{\mathrm{tr}}(T)
    =
    \sum_{C\in\mathcal M_o}
    w_C\,d_C\left(
    K_{C\#}e_C^o,
    e_{\tau(C)}^t
    \right).
    \]
  - Specify a family of admissible distances or divergences.
  - Treat the discrepancy as directed and dependent on the specified observational correspondences.

- **5.4. Transport of local compatibility**
  - Analyze whether compatible local assignments remain compatible following transport.
  - Define errors in commutation between restriction and transport.
  - Separate preservation of individual local distributions from preservation of compatibility relations among them.

- **5.5. Transport of global structure**
  - Investigate whether an empirical model admitting a global extension can be transported into one that does not.
  - Conversely, investigate whether reconstruction can eliminate an existing obstruction.
  - Define changes in the relevant contextuality measures for comparable measurement scenarios.

- **5.6. Exact equivalence as a limiting case**
  - Recover exact observational equivalence when transport preserves the specified outcomes, distributions, and compatibility relations without distortion.
  - Define approximate similarity as the general case.
  - Retain simulation and bisimulation for settings where the system contains explicit interactional transitions.

### 6. The geometry of pragmatic preservation

- **6.1. Cross-level observations without a hierarchy of objects**
  - Analyze cases in which a communicative act is identified by a conjunction of linguistic, pragmatic, and interactional constraints.
  - Show how a single change in speaker footing can reorganize an otherwise stable conceptual structure.

- **6.2. Partial preservation**
  - Model translations preserving only selected observational subcovers.
  - Represent which distinctions become inaccessible, which survive, and which become newly introduced.

- **6.3. Expansion and contraction of realization spaces**
  - Describe translation-induced changes in the sets of compatible realizations.
  - Distinguish relaxation of constraints from greater interpretive uncertainty.
  - Separate geometric changes in allowed assignments from probabilistic changes in their likelihood.

- **6.4. A worked Villon–Henley comparison**
  - Construct observable families for:
    - The causal claim about acquisition and expenditure.
    - Bawdy register and humor.
    - Speaker identification with the depicted social world.
    - Judgment versus complicity.
    - Audience expectations concerning possible responses.
  - Compare the four modernized refrains as directed transports.
  - Identify the specific regions and relations each version preserves or transforms.

- **6.5. Higher-order latent representations as summaries**
  - Introduce latent embeddings as compressed encodings of recurring observational patterns.
  - Define their role in predicting local distributions and compatibility structures.
  - Treat their geometry as learned and validated against observational constraints, rather than as the primitive ontology.

## Part IV. Dynamics, noncommutativity, and cultural transmission

### 7. Sequential framing and noncommutative interpretation

- **7.1. Framing as an intervention**
  - Distinguish observing an utterance under a frame from applying an operation that changes the interpreter's context.
  - Represent framing operations as transformations of empirical models or their underlying state representations.
  - Define the sequence:
    \[
    e\xrightarrow{A}e_A\xrightarrow{B}e_{BA}.
    \]

- **7.2. Noncommutativity of framing**
  - Compare:
    \[
    B\circ A
    \quad\text{and}\quad
    A\circ B.
    \]
  - Define behavioral order sensitivity through differences in resulting empirical distributions.
  - Develop the solidarity–condemnation example from our translation workshop.
  - Distinguish order dependence caused by interpretive updates from generic sequence-position effects.

- **7.3. Noncommutativity of observational transport**
  - Define how source and target framing operations correspond.
  - Introduce a bounded transport discrepancy:
    \[
    \delta_A(e)=d\bigl(T(A_o(e)),A_t(T(e))\bigr).
    \]
  - Formulate the corresponding discrepancy for \(B\) and their compositions.
  - Derive compositional bounds under appropriate contractivity assumptions.

- **7.4. Preservation of commutator structure**
  - In a linear realization, study:
    \[
    \Phi[A_o,B_o]-[A_t,B_t]\Phi.
    \]
  - Relate the commutator discrepancy to errors in transporting the generating operators.
  - Treat exact intertwining as the zero-error special case.
  - Explain how this representation supplies an algebraic summary of experimentally observable order dependence.

- **7.5. Causally ordered measurement scenarios**
  - Introduce causal order explicitly when the measurement performed at one step changes the context of subsequent observations.
  - Connect sequential pragmatics to sheaf-theoretic treatments of definite causal order.
  - **Cite:** Gogioso and Pinzani (2021/2022), *The Sheaf-Theoretic Structure of Definite Causality*. Their work extends the contextuality framework to explicitly causally ordered operational scenarios. <Cite ref="turn815729academia49"/>

- **7.6. Static preservation versus dynamical preservation**
  - Define a translation that preserves local judgment distributions but changes the distribution of subsequent responses.
  - Establish that matching one empirical model at an initial time does not guarantee preservation of its transitions under framing interventions.
  - Introduce trajectory-sensitive observational transport.

### 8. Iterated translation and the evolution of observational constraints

- **8.1. The telephone game as iterated transport**
  - Represent successive reconstructions:
    \[
    \mathfrak S_0
    \xrightsquigarrow{T_1}
    \mathfrak S_1
    \xrightsquigarrow{T_2}
    \cdots
    \xrightsquigarrow{T_n}
    \mathfrak S_n.
    \]
  - Treat each generation as producing a new communicative realization and a new associated observational model.
  - **Cite:** Bartlett (1932), *Remembering*.

- **8.2. Local versus global drift**
  - Distinguish changes between consecutive generations from departure relative to the initial generation.
  - Track drift separately across linguistic, conceptual, pragmatic, and interactional subcovers.
  - Define the changing intersection structure of constraints across generations.

- **8.3. Composition of stochastic transports**
  - Introduce kernels \(K_1,\ldots,K_n\) and their composition.
  - Define a reference trajectory and an actual reconstruction trajectory.
  - Under appropriate metric and Lipschitz assumptions, derive:
    \[
    e_{i+1}\leq L_i e_i+\epsilon_i.
    \]
  - Extend the bounds to probability distributions using contraction coefficients.

- **8.4. Contraction, amplification, and structural reorganization**
  - Define regimes in which local perturbations diminish, persist, or amplify.
  - Distinguish changes in distances between empirical models from changes in their contextual compatibility structure.
  - Investigate whether substantial conceptual or pragmatic reorganization can result from relatively small local distortions.

- **8.5. Cultural attractors**
  - Model the emergence of stable reconstruction patterns.
  - Examine convergence toward familiar narratives, normative judgments, rhetorical genres, or speaker stances.
  - Distinguish convergence of realizations from convergence of observable probability distributions.
  - **Cite:** Kirby, Cornish, and Smith (2008), *Cumulative Cultural Evolution in the Laboratory*.

- **8.6. Evolution of the measurement cover**
  - Extend the model to transmission processes that alter the available distinctions themselves.
  - Example: repeated retellings of a historically specific criminal ballad may progressively eliminate observables associated with its original subculture.
  - Conversely, a modern adaptation can introduce new distinctions involving contemporary social roles.
  - Model the changing cover as part of transmission dynamics.

- **8.7. The evolution of global compatibility**
  - Investigate how contextuality measures vary along a reconstruction chain.
  - Distinguish increased ambiguity from an increase in formal contextuality.
  - Formulate conditions under which transport preserves a noncontextual global extension, and conditions permitting changes in contextuality.

### 9. Information loss, preservation, and communicative identity

- **9.1. Translation as an information-processing channel**
  - Model a reconstruction stage as a stochastic channel.
  - Use conditional information and data-processing relations to characterize the loss of distinctions under fixed channel composition.
  - **Cite:** Shannon (1948); Cover and Thomas (2006).

- **9.2. Recoverability and asymmetric fidelity**
  - Show why a translation that compresses a rich communicative structure may preserve its important pragmatic function without permitting reconstruction of the original.
  - Connect asymmetric transport to information loss and reverse inference.

- **9.3. Observable invariants**
  - Identify preservation relative to selected subcovers rather than to an unrestricted notion of semantic identity.
  - Distinguish invariants of local sections, empirical distributions, compatibility relations, and dynamics.

- **9.4. Communicative identity through structural continuity**
  - Propose that continuity across transformations can be characterized by a family of directed preservation relations.
  - Distinguish historical descent, pragmatic similarity, and exact equivalence.
  - Revisit Hofstadter's analogical conception of identity.

## Part V. Computational realization with LLMs, ICL, and TTT

### 10. Language models as context-conditioned observational instruments

- **10.1. The conditional response model**
  - Introduce:
    \[
    P_\theta(y\mid c,u).
    \]
  - Represent explicit pragmatic contexts as controlled interventions.
  - Distinguish the utterance, measurement question, and surrounding context.

- **10.2. Extracting local empirical models**
  - For each observational context \(C\), define an elicitation procedure that maps generated responses into assignments on \(\mathcal E(C)\).
  - Estimate:
    \[
    \hat e_C(s)=
    \frac{1}{N}\sum_{i=1}^{N}
    \mathbf 1\{Y_i^C=s\}.
    \]
  - Construct measurement covers from jointly elicited pragmatic properties.
  - Preserve the distinction between a model's inferred stance and the stance encoded in the actual source situation.

- **10.3. ICL as latent-frame inference**
  - Model demonstration-based conditioning as inference over communicative conventions.
  - Introduce:
    \[
    P_\theta(y\mid c,u)
    =
    \int P_\theta(y\mid z,u)\,P_\theta(dz\mid c).
    \]
  - Compare directly instructed frames with frames induced through examples.
  - **Cite:** Xie et al. (2022), *An Explanation of In-Context Learning as Implicit Bayesian Inference*; Min et al. (2022), *Rethinking the Role of Demonstrations*.

- **10.4. ICL as effective computational adaptation**
  - Relate contextual inference to learning-like transformations implemented during a forward pass.
  - Distinguish fixed weights from context-dependent computational behavior.
  - **Cite:** von Oswald et al. (2023), *Transformers Learn In-Context by Gradient Descent*.

- **10.5. Learned observational conventions**
  - Use examples to induce particular distinctions among communicative situations.
  - Measure whether the resulting frame generalizes across lexical variations, genres, and speaker identities.
  - Evaluate preservation of local empirical distributions and their relational structure.

### 11. Test-time training and adaptive observers

- **11.1. Context-conditioned versus parameter-adapted interpretation**
  - Distinguish:
    \[
    P_\theta(y\mid c,u)
    \]
    from:
    \[
    \theta_c'=A(\theta,c),
    \qquad
    P_{\theta'_c}(y\mid u).
    \]

- **11.2. Adaptive observer states**
  - Define an interpreter state:
    \[
    s_t=(c_t,h_t,\theta_t).
    \]
  - Differentiate external context, fast internal state, and mutable model parameters.

- **11.3. TTT and learned fast states**
  - Analyze learning mechanisms that alter the interpreter during inference.
  - **Cite:** Sun et al. (2025), *Learning to (Learn at Test Time): RNNs with Expressive Hidden States*; Akyürek et al. (2025), *The Surprising Effectiveness of Test-Time Training for Few-Shot Learning*.

- **11.4. Observer adaptation as a change in observational geometry**
  - Investigate how learning changes the distinctions an interpreter can reliably make.
  - Treat adaptation as a possible refinement of measurement procedures, not merely as a change in response probabilities.
  - Compare empirical models before and after adaptation.

- **11.5. Adaptation and transport dynamics**
  - Study whether learned conventions reduce local reconstruction error.
  - Measure changes in long-run drift under repeated transmission.
  - Distinguish faithful retention of a particular communicative situation from convergence toward a learned, generalized convention.

## Part VI. Empirical evaluation and formal synthesis

### 12. Experimental program: measuring communicative structure across frames

- **12.1. Experiment A — Observational-cover reconstruction**
  - **Question:** Can locally measured pragmatic judgments be assembled into stable, predictive observational structures?
  - **Design:**
    - Choose utterances with systematically varied footing, stance, and illocutionary function.
    - Define overlapping measurement contexts involving solidarity, condemnation, humor, speaker authority, and permissible conversational continuations.
    - Estimate local response distributions from LLMs and human participants.
    - Examine agreement on overlapping observables.
  - **Primary outputs:** Empirical models, overlap-consistency diagnostics, and tests of global probabilistic compatibility.

- **12.2. Experiment B — Translation as observational transport**
  - **Question:** Which observable relations survive different modernizations of the same utterance?
  - **Design:**
    - Compare the Villon–Henley variants across matched observational contexts.
    - Measure preservation of local distributions, cross-context relationships, and speaker–audience alignment.
    - Construct directed transport-discrepancy profiles.
  - **Primary output:** A decomposition of pragmatic fidelity into preserved, relaxed, strengthened, and reorganized observational constraints.

- **12.3. Experiment C — Sequential framing**
  - **Question:** Do framing interventions exhibit reproducible order dependence, and do translations preserve that structure?
  - **Design:**
    - Apply solidarity and condemnation cues in alternative orders.
    - Vary source and target wording.
    - Control for token position, recency, and phrasing.
    - Analyze sequential response distributions.
  - **Primary outputs:** Order-effect matrices, discrepancies in transported framing dynamics, and tests of classical stochastic models.
  - **Cite:** Lu et al. (2022), *Fantastically Ordered Prompts and Where to Find Them*.

- **12.4. Experiment D — The sheaf-theoretic telephone game**
  - **Question:** How do local interpretive constraints and their global compatibility evolve under repeated reconstruction?
  - **Design:**
    - Initialize multiple reconstruction chains from the same source utterance.
    - Compare constant, alternating, and randomly varying pragmatic frames.
    - Use homogeneous and heterogeneous LLM interpreters.
    - Estimate empirical models at each generation.
  - **Primary outputs:** Local transport distortion, changes in observable availability, measures of global compatibility, and transmission trajectories.

- **12.5. Experiment E — ICL and TTT as observational adaptation**
  - **Question:** Does contextual or parameter-level adaptation change the structure of pragmatic distinctions an interpreter maintains?
  - **Design:**
    - Induce social conventions through demonstrations.
    - Compare prompt-conditioned and adapted interpreters.
    - Test transfer to unseen utterances and communicative contexts.
    - Analyze changes in local distributions, compatibility relations, and reconstruction stability.
  - **Primary outputs:** Generalization measures, observational refinement, and adaptation-dependent transport distortion.

- **12.6. Experiment F — Human judgments of fidelity**
  - **Question:** Does observational-structural similarity predict translation fidelity better than conventional semantic or static pragmatic measures?
  - **Design:**
    - Collect independent judgments of communicative fidelity.
    - Compare lexical overlap, embedding similarity, static pragmatic agreement, and structural transport measures.
    - Evaluate prediction on held-out translation families.
  - **Primary output:** The incremental explanatory and predictive value of observational transport.

### 13. Formal results and computational algorithms

- **13.1. Transport compatibility**
  - Define an admissible transport between observational scenarios.
  - Establish sufficient conditions under which compatible local assignments remain compatible after transport.
  - Express preservation through commuting or approximately commuting restriction–transport diagrams.

- **13.2. Preservation of global extensions**
  - Establish sufficient conditions under which a compatible family of transport maps takes an empirical model admitting a global distribution to another admitting a global distribution.
  - Identify when stochastic postprocessing on a fixed measurement cover preserves noncontextuality.
  - Distinguish this case from transformations that modify the cover or jointly accessible measurements.

- **13.3. Quantitative distortion bounds**
  - Derive local-to-global bounds for composed transport kernels.
  - Express them through contractivity coefficients and local discrepancies.
  - Extend to nonstationary reconstruction chains.

- **13.4. Compositional noncommutativity**
  - Define discrepancies between different framing orders.
  - Bound the difference between source and target order effects in terms of local transport errors and operator norms.
  - Recover exact commutator preservation as a limiting case of exact linear intertwining.

- **13.5. Computing global compatibility**
  - Formulate global-extension problems as linear feasibility problems for finite measurement scenarios.
  - Use linear programming to estimate contextual fraction where applicable.
  - Specify context-indexed alternatives for inconsistently connected data.
  - **Cite:** Abramsky and Brandenburger (2011); Abramsky, Barbosa, and Mansfield (2017); Dzhafarov and collaborators. <Cite refs={["turn815729academia48","turn815729search0","turn815729academia50"]}/>

- **13.6. Computational implementation**
  - Develop algorithms for estimating local distributions from model-generated responses.
  - Compute directed transport discrepancies across measurement covers.
  - Evaluate changes in global compatibility along reconstruction chains.
  - Estimate contraction and amplification of observational distortion.

### 14. Philosophical synthesis: communicative identity without a privileged global object

- **14.1. The ontological status of communicative objects**
  - Treat observationally characterized communicative objects as structured families of constraints.
  - Distinguish a globally realizable communicative state from a collection of local interpretations that does not admit such a realization.
  - Explain how this formulation replaces a strict hierarchy of latent meanings.

- **14.2. Speech acts as relational configurations**
  - Revisit the role of speaker footing and audience alignment.
  - Explain how communicative significance may depend on cross-context relationships rather than on individual semantic attributes.
  - **Cite:** Austin, Goffman, Du Bois, Krifka.

- **14.3. Relativistic frames and invariant structure**
  - Recover the initial physical analogy through changes of representation and preservation of relational structure.
  - Distinguish coordinate-like changes in description from interventions that change empirical models.
  - Present global compatibility as a question separate from frame invariance.

- **14.4. Quantum cognition as a special realization**
  - Situate Hilbert-space models within the broader sheaf-theoretic and probabilistic framework.
  - Distinguish empirical contextuality from ordinary framing effects.
  - Identify conditions under which the quantum representation offers distinctive predictions.

- **14.5. Hofstadter, analogy, and partial identity**
  - Return to the multiplicity of translations.
  - Argue that different translations retain overlapping sets of observational constraints and communicative relations.
  - Characterize identity across translation through directed structural continuity rather than exact global equivalence.

- **14.6. Cultural transmission as the evolution of observable worlds**
  - Connect repeated reconstruction to changes in which distinctions remain accessible, salient, and socially reproducible.
  - Explore the emergence of pragmatic conventions as stabilization of observational and interpretive structures.
  - Distinguish loss of source information from the creation of new communal regularities.

### 15. Conclusion — What survives, what changes, and what can be reconciled

- Summarize the movement from linguistic equivalence toward observational transport.
- Reiterate that pragmatic fidelity is graded, directed, and relative to selected communicative observations.
- Describe translation as transformation of local empirical structures and their relationships.
- Identify compositional dynamics as the mechanism underlying drift, stabilization, and cultural conventionalization.
- Establish the role of LLMs, ICL, and TTT as computational systems for measuring and manipulating these processes.
- Conclude:

  > **Translation does not simply carry a pre-existing meaning between linguistic realizations. It transports a structured family of observational constraints, preserving some distinctions, transforming others, and potentially altering the conditions under which locally coherent interpretations can be reconciled into a global account.**

---

## Proposed technical appendices

I'd still write these first, before composing the manuscript body.

- **Appendix A — Observational scenarios and event sheaves**
  - Measurement covers, outcome assignments, restriction maps, local sections, and gluing.
  - The relationship between intersections of constraint regions and compatibility of local assignments.

- **Appendix B — Empirical models and contextuality**
  - Local distributions, overlap consistency, global extensions, support obstructions, and contextual fraction.
  - Context-indexed observables under direct contextual influences.

- **Appendix C — Transport between observational scenarios**
  - Observable correspondences, context maps, stochastic outcome kernels, and compatibility with restrictions.
  - Directed discrepancy and preservation of global extensions.

- **Appendix D — Compositional distortion**
  - Metric and divergence-based distortion.
  - Lipschitz and stochastic contraction bounds.
  - Nonstationary transmission and long-run behavior.

- **Appendix E — Sequential interventions and operator algebra**
  - Framing operations, operational order effects, approximate intertwining, and commutator bounds.
  - Explicitly causal measurement scenarios.

- **Appendix F — Worked finite examples**
  - A three-observable parity-style contextuality scenario.
  - A noncontextual communicative measurement scenario.
  - Two locally similar empirical models with different global compatibility.
  - A reconstruction chain preserving selected local judgments while changing higher-order relationships.

- **Appendix G — Experimental and computational specifications**
  - Prompt templates, intervention schedules, sampling plans, empirical-model estimation, transport metrics, and compatibility-testing algorithms.

---

## Three propositions that should anchor the manuscript

Rather than making the paper an accumulation of loosely connected mathematical analogies, I would organize the technical development around three results.

### Proposition I — Preservation of local compatibility under transport

Given a source observational scenario and a target scenario, suppose the transport maps commute with restrictions on every relevant overlap.

Then compatible source assignments are mapped to compatible target assignments.

The precise result would concern the relevant family of local sections. It establishes a sufficient condition for preservation of the gluing structure.

**Interpretation:** A translation can preserve how local observations fit together, not just their values individually.

### Proposition II — Preservation of global noncontextuality under admissible postprocessing

For a fixed measurement scenario, let an empirical model admit a global probability distribution. Apply a family of local stochastic postprocessing maps induced by a common global stochastic channel that respects the measurement restrictions.

The transported empirical model also admits a global distribution.

**Interpretation:** A suitable form of postprocessing preserves the existence of a global probabilistic account. Changes in contextuality therefore have to be interpreted relative to the particular transformations and observational scenarios involved.

This creates a disciplined way to study whether reconstruction changes global compatibility without conflating such changes with arbitrary recoding.

### Proposition III — Compositional bounds on communicative distortion

For a chain of transport operations with local errors \(\epsilon_i\) and appropriate contractivity coefficients \(L_i\), the discrepancy between transported and reference trajectories satisfies:

\[
e_{n}
\leq
\left(\prod_{j=0}^{n-1}L_j\right)e_0+
\sum_{i=0}^{n-1}
\epsilon_i\prod_{j=i+1}^{n-1}L_j.
\]

**Interpretation:** The effects of small local translation errors depend on the dynamics of subsequent reconstruction, producing contraction, persistence, or amplification.

Combined with the first two results, this yields a framework in which we can study not just *how much* an utterance changes but **which relationships change, how they change, and what those changes imply for subsequent reconstruction**.

## Recommended manuscript positioning

I would now move the primary scholarly identity of the paper closer to **formal pragmatics and categorical/contextual probability**, with translation theory providing the motivating domain and language models providing the computational test bed.

The strongest title remains:

**What Survives Translation? Observational Geometry and the Dynamics of Communicative Reconstruction**

I would reserve “quantum cognition” for a dedicated section rather than the title. Sheaf theory is the broader mathematical foundation; quantum models and classical contextual systems are particular realizations or applications.

The distinction between our work and established contextuality theory should be expressed through the new construction itself: **directed, potentially lossy transport between context-indexed empirical models whose observational covers can change during communicative reconstruction**.

That is the mathematical development with the greatest potential to contribute something beyond applying an existing theory to a new dataset.

It also gives us a clean empirical centerpiece: construct locally overlapping pragmatic measurements of the same utterance, reconstruct their empirical models across translation and iterated retelling, and determine which local distributions and global compatibility relations persist.

The deepest research question becomes:

**What kinds of communicative identity can persist when the observational structure through which that identity is realized is itself being transformed?**

----- A47 · reasoning (not shown on the share page) -----
Searched 7 websites

----- A47 · reasoning recap (not shown on the share page) -----
Worked for 1m 4s
