<!-- scratch/manuscripts/self-as-recursive-ecology/motivating/A11-proposal-and-outline.md — exchange "Model multi agent meaning making", share https://chatgpt.com/share/6ace9fd9-72c0-83e8-b504-df18a42f0fc8, turn A11 (A's manuscript proposal and detailed outline, the motivating draft; the record's A7). Verbatim from the decoded transcript; nothing trimmed or paraphrased inside the turn. -->

===== A11 (assistant) 2026-10-13 20:25 UTC =====
The strongest framing, I think, is a **theoretical and computational research paper on selfhood as an emergent regime of recursively organized, mutually governing processes**.

The paper should do two things independently: establish the framework's explanatory value for psychological phenomena, and investigate the stronger claim that some such organizations constitute selves or collective agents.

I would not make the manuscript depend on resolving the metaphysics of selfhood. A useful theory of psychological organization should stand even if its constitutive claims remain contested.

<box gap={2}>
  <text color="secondary" weight="medium" size="xs">Proposed manuscript</text>
  <title size="2xl">The Self as a Recursive Ecology of Meaning and Influence</title>
  <text color="secondary" size="sm">Endogenous Authority, Temporal Dynamics, and the Emergence of Psychological Organization</text>
  <row gap={2} wrap="wrap" align="center">
    <text color="secondary" size="xs">Theoretical framework</text>
    <text color="tertiary">·</text>
    <text color="secondary" size="xs">Computational modeling</text>
    <text color="tertiary">·</text>
    <text color="secondary" size="xs">Philosophy of cognitive science</text>
  </row>
</box>

### Central thesis

A self may be modeled as a metastable, recursively compositional organization of heterogeneous processes that transform meaning and regulate one another's opportunities to influence subsequent cognition and action. Authority, trust, specialization, and higher-level agency arise endogenously through history-dependent interaction rather than being imposed by a privileged executive.

The novelty is not any individual ingredient—multi-agent cognition, competing control systems, temporal discounting, self-exciting processes, and organizational emergence all have substantial literatures—but their unification through a **spatially structured, recursively compositional influence architecture**.

### Proposed contributions

1. A general operator ontology that does not privilege denoising, coherence, rationality, or any particular psychological function.
2. Coupled meaning and influence fields, with endogenous endorsement and delegation constrained against unbacked self-amplification.
3. Temporal and event-driven dynamics accounting for learned trust, causal cascades, conflict, and stabilization.
4. Recursive coarse-graining through which populations can become higher-level effective operators.
5. A research program connecting the resulting dynamical regimes to psychological phenomena and testing whether the self-framing adds explanatory power.

The crucial methodological distinction is between **what the architecture makes possible**, **what its dynamics actually produce**, and **what would justify interpreting the resulting organization as a self**.

## Manuscript proposal and detailed outline

<WritingBlock id="73518" variant="document"># The Self as a Recursive Ecology of Meaning and Influence
### Endogenous Authority, Temporal Dynamics, and the Emergence of Psychological Organization

**Manuscript type:** Theoretical and computational framework, with a proposed simulation research program.

**Keywords:** Selfhood; distributed cognition; multi-agent systems; endogenous governance; collective agency; organizational closure; temporal discounting; Hawkes processes; dynamical systems; psychological integration; emergence; recursive organization.

---

## Abstract

We propose a process-based framework for modeling selves as emergent organizations of heterogeneous, recursively compositional operators. Rather than treating cognition as the activity of a unified agent, a centralized executive, or a collection of specialized faculties, the framework begins with interacting processes that transform a shared representational environment while regulating one another's opportunities to exert influence. Two coupled structures organize these interactions: a *meaning canvas*, describing the evolving configuration of representations, affordances, and interpretive possibilities; and an *influence canvas*, describing the spatially and functionally differentiated distribution of authority over subsequent transformations. Influence is allocated endogenously through endorsement, delegation, and history-dependent assessments of policy compatibility and effectiveness. Operator specialization, trust, persistent governance structures, and higher-level agency are treated as potential emergent consequences rather than primitive assumptions.

We introduce temporally discounted valuation and memory, marked self- and mutually exciting event processes, and recursive coarse-graining to characterize how local interactions generate persistent behavioral tendencies, cascading reorganizations, and nested organizational scales. The framework admits stabilizing and destabilizing transformations, allowing conflict, exploration, and resistance to premature convergence to participate constructively in meaning-making. We distinguish the explanatory utility of modeling the self as an operator ecology from the stronger metaphysical thesis that particular organizational regimes constitute selves. Finally, we propose computational experiments and empirical signatures addressing specialization, habit, self-control, rumination, flexibility, identity persistence, and organizational reconfiguration. The resulting framework offers a candidate common dynamical vocabulary for phenomena traditionally modeled as distinct psychological faculties or mechanisms.

---

# Part I. Introduction and theoretical motivation

## 1. The explanatory problem of the self

### 1.1. The apparent unity of agency

Ordinary psychological explanation frequently attributes actions, beliefs, intentions, and commitments to a single individual. Yet many familiar phenomena suggest that psychological organization is neither perfectly unified nor governed by a single, stable set of preferences.

A person can simultaneously endorse and oppose an action, preserve a commitment while violating it, act against an explicitly held judgment, sustain incompatible interpretations, or undergo changes in identity without losing all organizational continuity.

These phenomena motivate a distributed account of cognition. But decomposition into interacting components does not itself explain how organized agency arises.

The problem is to explain both **the plurality of constituent processes** and **the partial, variable unity of the organizations they produce**.

### 1.2. Two distinct research questions

The framework addresses two questions that should remain analytically separate.

**Explanatory question:** Does modeling cognition as an ecology of mutually influencing processes provide explanatory compression, novel predictions, or useful interventions across otherwise distinct psychological phenomena?

**Constitutive question:** Under what conditions does such an ecology generate a coherent, self-maintaining organization that merits characterization as a self or agent?

The explanatory question does not presuppose a positive answer to the constitutive question.

### 1.3. Core proposal

We conceptualize a cognitive system as a population of generalized operators that transform meaning and influence one another's capacity to participate in future transformations.

Operators are heterogeneous in their reach, temporal horizons, sensitivity, learned policies, histories, and relational influence. Their interactions can produce cooperation, competition, suppression, amplification, and organizational differentiation.

No operator is assumed to be a privileged executive. No universal objective of increasing coherence is imposed.

Instead, the system's organization is an outcome of its own evolving dynamics.

### 1.4. Contributions and scope

The manuscript contributes a minimal process ontology, a coupled spatial governance architecture, a temporal and event-driven dynamical formulation, a recursively compositional model of higher-level operators, and a set of falsifiable computational and psychological hypotheses.

The theory is proposed as a modeling framework, not as an established neurobiological account or a sufficient definition of personhood or consciousness.

**Primary antecedents:** Minsky (1986, 2006); Frijda, Ridderinkhof, and Rietveld (2014); Daw, Niv, and Dayan (2005); Ainslie (2005); List and Pettit (2006).

---

# Part II. Ontology and coupled field architecture

## 2. Generalized operators

### 2.1. Processes rather than psychological faculties

Let the system comprise operators \(O_i\) that implement state-dependent transformations.

At a sufficiently abstract level:

\[
O_i=(\mathcal T_i,\Lambda_i,\mathcal G_i)
\]

where:

- \(\mathcal T_i\) governs state transitions and transformations.
- \(\Lambda_i\) governs event generation and responses to historical activity.
- \(\mathcal G_i\) governs endorsement, delegation, and participation in authority allocation.

An operator need not possess explicit propositional beliefs, intentions, or a conscious self-model.

### 2.2. Heterogeneity without fixed functional types

The operator population may vary in perceptual reach, salience valuation, translation rates, temporal integration, influence sensitivity, and learning dynamics.

We do not posit denoisers, critics, synthesizers, or re-noisers as ontologically separate kinds.

These are possible regimes of a more general transformation process.

### 2.3. Meaning construction and destabilization

Operators may amplify, transform, displace, stabilize, or destabilize representational structures.

A perturbation that increases local uncertainty may be productive if it makes previously inaccessible interpretations available.

Consequently, representational coherence is an outcome to explain, not an objective that all operators necessarily pursue.

### 2.4. Policies as general response dispositions

An operator's policy is a conditional distribution over transformations given its available state and history:

\[
\pi_i(u\mid z_i,M,I,H_i).
\]

Policy alignment between operators concerns the consequences of their interventions, not necessarily agreement over explicit propositions.

**Core proposition:** Functional cooperation can arise between operators whose representations, preferred transformations, or proximal objectives differ.

---

## 3. The meaning canvas

### 3.1. Representational geometry

Let \(\mathcal C\) denote a representational space and \(M(x,t)\) its evolving field of semantic, inferential, affective, or action-relevant structure.

The space need not possess a fixed Euclidean geometry. Its distances and neighborhoods may themselves change through learning and transformation.

### 3.2. Reach and translation

Operators sample limited regions of the canvas through reach kernels. Their interventions may propagate locally or transform structure across distant semantic regions.

We distinguish observational access, intervention scope, and transport capacity.

### 3.3. Endogenous representational organization

The canvas evolves through environmental inputs, intrinsic dynamics, and operator interventions:

\[
\partial_t M(x,t)
=
F_0[M,Y](x,t)
+
\sum_i
\int
I_i^{S}(x,u,t)
\mathcal T_i[M](x,u,t)
\,du.
\]

Here \(I_i^S\) denotes the operator's effective semantic influence.

The equation is schematic: the appropriate state space and transformation algebra depend on the chosen computational realization.

### 3.4. Action as a source of meaning

Meaning need not precede action. Transformations may create the conditions under which new interpretations become available.

This motivates an explicitly reciprocal model in which meaning, policy, and influence co-evolve.

**Relevant antecedents:** Frijda's action-readiness account; Barrett's theory of constructed emotion; enactive and predictive-processing approaches to cognition.

---

## 4. The influence canvas

### 4.1. Spatially structured authority

Define:

\[
I_i(x,u,t)
\]

as operator \(i\)'s effective authority to apply transformation \(u\) in region \(x\).

Influence is spatially registered to meaning but need not inherit its geometry.

An operator may possess broad observational reach but narrowly restricted authority, or authority to influence regions it cannot directly observe.

### 4.2. Endogenous endorsement

Operators evaluate the suitability of others to influence future transformations.

Let:

\[
E_{ij}(x,u,t)
\]

describe operator \(i\)'s endorsement of operator \(j\) for interventions of type \(u\) in region \(x\).

Endorsement may respond to policy alignment, observed effectiveness, reliability, complementarity, and contextual suitability.

Importantly, endorsement need not be explicit voting. It may be realized through attention allocation, recruitment, facilitation, inhibition, or other causal effects on another process's future influence.

### 4.3. Anti-self-allocation and delegation

The authority-allocation mechanism should constrain direct self-endorsement and prevent unbacked multiplication of influence through circular delegation.

In a simple implementation:

\[
E_{ii}=0,
\qquad
\sum_j E_{ij}\le 1.
\]

A stronger model tracks the provenance of delegated authority and conserves its budget through recursive delegation.

The intended restriction is not against reciprocal support generally, but against an operator generating additional authority for itself through accounting loops.

### 4.4. Alignment-driven functional amplification

Operators may realize their preferred consequences more effectively by empowering better-positioned operators.

This distinguishes direct authority from realized policy influence.

Delegation becomes advantageous when it improves expected policy realization after accounting for competence, reliability, risk, and opportunity cost.

### 4.5. Emergent trust and persistent authority

No separate primitive of persistent authority is required.

Repeatedly successful policies may attract endorsement, generating durable authority allocations. Such authority may subsequently produce expertise, stability, rigidity, or entrenchment.

Trust is modeled as a temporally extended regularity of interaction, rather than an imposed governance status.

### 4.6. Semantic and constitutive influence

Distinguish authority to transform representations from authority to alter the organization through which future influence is allocated:

\[
I_i^S(x,t),\qquad I_i^C(x,t).
\]

These dimensions are orthogonal to intervention scope. Either may act locally or globally.

Constitutive influence permits the organization of governance itself to evolve endogenously.

**Relevant antecedents:** Minsky's resource selection; Daw et al.'s uncertainty-sensitive arbitration; List and Pettit's account of collective judgment.

---

# Part III. Temporal, stochastic, and recursive dynamics

## 5. Temporal valuation, memory, and trust

### 5.1. Future discounting

Operators evaluate anticipated consequences using heterogeneous discount functions:

\[
Q_i(u,t)=
\mathbb E
\left[
\int_0^\infty
D_i^F(\tau)
r_i(t+\tau;u)\,d\tau
\right].
\]

Variation in temporal horizons permits conflicting policy preferences without requiring distinct rational and irrational subsystems.

### 5.2. Historical discounting

Endorsements respond to performance histories weighted by memory kernels.

Fast decay supports adaptation but weakens continuity. Slow decay supports persistent trust but may produce inertia.

Memory and future valuation kernels need not share a functional form.

### 5.3. Activation persistence

The duration of an operator's current activity is distinguished from the persistence of its learned authority.

A process may remain trusted while inactive, or become highly activated without acquiring lasting authority.

### 5.4. Intertemporal bargaining

Hyperbolic and heterogeneous discounting can produce preference reversals and conflicts among processes representing different temporal interests.

Self-control may emerge through delegation, reputation, reciprocal constraint, and commitments that alter the authority available to future configurations.

**Relevant antecedents:** Ainslie (1975, 2005); Schelling (1984); Shenhav, Botvinick, and Cohen (2013).

---

## 6. Hawkes dynamics and causal cascades

### 6.1. Marked operator events

Represent transformations as events with an origin, location, time, and state-dependent mark:

\[
e_n=(t_n,i_n,x_n,m_n).
\]

Marks encode changes to semantic or organizational structure.

### 6.2. Self- and mutually exciting activity

Introduce a marked, spatial, multivariate point process:

\[
\lambda_i(x,t)=
f_i\left[
\mu_i(x,t)
+
\sum_{n:t_n<t}
\Phi_{i,i_n}(x,x_n,m_n,t-t_n)
\right].
\]

The response kernels may encode excitation, inhibition, translation, reach, and sensitivity to previous transformations.

A nonnegative link permits inhibitory interactions while preserving valid event intensities.

### 6.3. Cascade structure and stability

For the restricted case of a stationary linear excitatory Hawkes process, the integrated excitation matrix and its spectral radius characterize branching behavior and stationary stability.

The richer nonlinear, history-dependent system requires separate stability analysis.

### 6.4. Psychological regimes

Different temporal and coupling structures may support recurrent rumination, abrupt insight, sustained action, cascading conflict, or rapid organizational reconfiguration.

These interpretations are hypotheses derived from shared dynamical structure, not assumed equivalences between psychological phenomena.

### 6.5. Endogenous regulation of cascading activity

The influence canvas changes recruitment probabilities and effective propagation kernels.

Thus the population may collectively regulate the likelihood, extent, and direction of its own cascades.

**Relevant antecedents:** Hawkes (1971); Hawkes and Oakes (1974); nonlinear and marked Hawkes-process literature; complex-systems approaches to criticality.

---

## 7. Recursive composition and multi-scale agency

### 7.1. Operators as operator populations

Every operator may itself be modeled as a population of interacting operators with local meaning and influence structures.

The architecture is recursive rather than dependent on a predefined lowest psychological unit.

### 7.2. Effective higher-level policies

Define a coarse-graining map:

\[
O_A^{(\ell+1)}
=
\Gamma_A
\left(
\{O_i^{(\ell)}:i\in A\},
\mathcal E_A
\right).
\]

Higher-level operator descriptions are justified when they provide stable, predictively useful characterizations of lower-level interactions.

### 7.3. Emergent hierarchy and niche specialization

Repeatedly effective patterns of cooperation can produce specialized suborganizations.

Niches may form around representational regions, temporal scales, transformation regimes, or relationships between subsystems.

Hierarchical structure is not imposed; it is an outcome to investigate.

### 7.4. Cross-scale delegation

Constituent operators may endorse higher-level policies, higher-level organizations may delegate to specialized subprocesses, and neighboring organizations may form cooperative or competitive relationships.

Delegation must avoid double-counting influence across levels.

### 7.5. When is coarse-graining legitimate?

Potential criteria include predictive sufficiency, causal autonomy, robustness to microstate changes, organizational persistence, and the ability to predict intervention consequences.

Scale-dependent agency need not imply equally strong agency at every scale.

**Relevant antecedents:** Minsky; List and Pettit; multiscale information theory; dynamical coarse-graining; organizational approaches to biological individuality.

---

# Part IV. Selfhood and psychological explanation

## 8. The self as a metastable organizational regime

### 8.1. A provisional definition

A self-like organization is a metastable, recursively compositional pattern of processes that maintains characteristic capacities for transforming representations, allocating influence, and coordinating action.

Its boundaries and persistence are explananda, not initial assumptions.

### 8.2. Organizational continuity without continuous activation

Identity may persist through reconstructible causal relationships, learned policies, and durable patterns of endorsement even when specific processes are inactive.

We distinguish continuity of activation, policy, and organization.

### 8.3. Self-maintenance and closure

The system's authority relations constrain interpretive processes, while the consequences of those processes maintain or revise the authority relations.

We investigate whether particular organizations satisfy stronger criteria of organizational closure, rather than identifying every feedback loop with closure.

### 8.4. Unity without unanimity

Coherence may emerge from structured integration among disagreeing processes.

A self-like organization need not eliminate internal plurality to exhibit coordinated action.

### 8.5. Explanatory selfhood versus constitutive selfhood

A higher-level self-description may offer predictive or intervention-relevant advantages even if its ontological interpretation remains unsettled.

The paper should not infer phenomenal consciousness, moral responsibility, or personhood solely from recursive organization.

**Relevant antecedents:** Montévil and Mossio (2015); List and Pettit (2006); Frankfurt (1971); Dennett (1991); organizational and dynamical accounts of agency.

---

## 9. Psychological phenomena as organizational regimes

### 9.1. Ambivalence and internal conflict

Incompatible policies persist within interacting coalitions, with context-dependent influence and incomplete mutual constraint.

### 9.2. Habit and authority inertia

Repeatedly successful policies attract durable endorsement, producing efficient but potentially unresponsive behavior.

### 9.3. Self-control and commitment

Operators representing longer-horizon interests establish arrangements that influence later authority allocation, making temporarily disadvantageous commitments collectively sustainable.

### 9.4. Procrastination and akrasia

A valued long-term policy can retain explicit endorsement while repeatedly failing to acquire local control over action initiation.

### 9.5. Rumination and repetitive processing

Recurrently exciting operator configurations repeatedly reestablish restricted semantic and influence states.

### 9.6. Creativity and insight

Disruptive transformations open previously inaccessible regions; subsequent interactions reorganize semantic relations and endorsements.

### 9.7. Identity persistence and transformation

Relatively slow-moving patterns of authority and policy coordination create continuity. Large-scale restructuring of those relationships can support identity change.

### 9.8. Rigidity and flexibility

The same learned governance mechanisms can be adaptive under stable environments and maladaptive following environmental change.

**General hypothesis:** Several psychological phenomena typically assigned to different faculties can be modeled as distinct dynamical regimes of a shared organizational architecture.

---

# Part V. Computational research program

## 10. Minimal computational realization

### 10.1. Starting model

Construct a population of generic stochastic operators acting on a low-dimensional representational manifold.

Every operator follows the same general class of update rules, with heterogeneous parameter values and learned states.

### 10.2. Minimal primitives

The simulation includes:

- Local state transformations and limited reach.
- Endogenous endorsement and budget-constrained delegation.
- Policy valuation and historical learning with temporal discounting.
- Marked, history-dependent activation events.
- Environmental feedback and shared representational consequences.

Initially, no named psychological modules, central controller, or fixed specialization categories are included.

### 10.3. Learning and adaptation

Operators update both transformation policies and endorsement policies based on locally available consequences.

Authority distributions evolve as a consequence of learning.

### 10.4. Recursive composition

Compare flat populations with systems in which persistent coalitions can acquire effective higher-level representations or policies.

Coarse-graining must avoid introducing new degrees of causal influence merely through redundant representation.

---

## 11. Experimental hypotheses

| ID | Hypothesis | Primary test |
|---|---|---|
| H1 | Trust and specialized authority can emerge from heterogeneous policy performance without fixed governance roles | Vary performance reliability and endorsement learning |
| H2 | Slow historical discounting improves organizational persistence but can impair adaptation after regime shifts | Change environmental dynamics and measure authority reallocation |
| H3 | Re-noising and destabilizing transformations improve exploration under some conditions but impair performance under others | Manipulate uncertainty, coupling, and access to alternative hypotheses |
| H4 | Influence allocation modulates cascade sizes and recurrent activation regimes | Vary spatial coupling and endorsement responsiveness |
| H5 | Heterogeneous future discounting permits conflict and endogenous commitment formation | Compare discount functions and delegation strategies |
| H6 | Recursive organization yields effective higher-level policies under identifiable conditions | Compare hierarchical and flat populations with matched resources |
| H7 | Persistent governance structures can arise without a globally privileged controller | Remove centralized arbitration and test stability and task performance |
| H8 | A common set of organizational variables predicts multiple behavioral phenotypes | Compare shared dynamical models with phenomenon-specific alternatives |

These hypotheses should be treated as falsifiable questions, not expected results.

---

## 12. Measurements and ablations

### 12.1. Organizational measurements

Candidate variables include influence concentration, endorsement entropy, trust persistence, adaptation latency, coalition modularity, cross-regional coupling, event reproduction structure, and predictive information retained under coarse-graining.

### 12.2. Functional outcomes

Measure predictive accuracy, adaptation after environmental change, cumulative task performance, persistence of long-term commitments, exploration of novel states, and robustness to removal or perturbation of operators.

### 12.3. Model comparisons

Compare the proposed system against fixed-weight ensembles, centralized control architectures, flat multi-agent learning, and models without endogenous authority allocation.

### 12.4. Ablation strategy

Remove temporal heterogeneity, recursive composition, endorsement learning, constitutive influence, or self-exciting activation separately.

The key question is not whether the full model can produce interesting behavior, but which proposed mechanisms are necessary or sufficient for each regime.

### 12.5. Identifiability

Different micro-organizations may generate similar observed behavior. The manuscript should distinguish behavioral fit from structural identification and emphasize interventions capable of separating competing mechanisms.

---

# Part VI. Implications and limitations

## 13. Philosophical implications

### 13.1. Distributed agency without a privileged executive

The model investigates how internally governed organizations can coordinate without requiring one constituent to exercise global control.

### 13.2. Emergence without irreducibility

Higher-level agency may be useful and causally explanatory while remaining dependent on lower-level processes.

### 13.3. The boundaries of selves

Boundaries may depend on organizational closure, predictive autonomy, and the scale at which the system is studied.

### 13.4. Conflict as a constitutive possibility

Disagreement and destabilization need not be treated as departures from proper cognition. They may help maintain the system's adaptive capacities.

### 13.5. Agency, consciousness, and responsibility

The proposed architecture does not establish consciousness, phenomenal subjectivity, moral status, or responsibility. These require additional arguments and potentially independent criteria.

---

## 14. Limitations and open questions

The framework faces several substantial challenges.

**Generality versus explanatory content.** A sufficiently flexible operator framework could redescribe almost any dynamical process. The model must earn its value through restrictive assumptions, predictive compression, and intervention-sensitive predictions.

**Endorsement identifiability.** Inferring trust or endorsement from observed causal facilitation may conflate authorization, incidental coupling, and common-cause effects.

**Authority accounting.** Recursive delegation and nested organizations introduce opportunities for circular amplification or duplicated authority.

**Topology and geometry.** The meaning manifold and influence structure are not uniquely defined by observations. Their inferred geometry may be model-dependent.

**Stochastic stability.** Generalized marked Hawkes dynamics with signed interactions, adaptation, and recursive coupling do not inherit the simple stability guarantees of linear excitatory Hawkes processes.

**Normative assumptions.** Successful policy realization does not automatically imply truth, rationality, welfare, or morally appropriate behavior.

**Psychological validation.** Computational similarity to a phenomenon is insufficient evidence that the same mechanism explains the human case.

**Ontological interpretation.** Even successful modeling of coherent, persistent agency does not settle what makes an organization a self.

These limitations should guide, rather than merely qualify, the research program.

---

## 15. Conclusion

The proposed framework treats the self not as a primitive executive entity but as a possible organizational achievement of recursively interacting processes.

By coupling representational transformation with endogenous influence allocation, the model accommodates both cooperation and conflict, stabilization and disruption, short- and long-horizon concerns, persistent trust and organizational change.

Temporal discounting characterizes the differing valuations and memories of constituent processes. Marked Hawkes dynamics provide a language for cascading activation and transformation. Recursive coarse-graining makes it possible to describe the same organizational principles across nested levels.

The framework's primary empirical and theoretical claim is not that every interacting population constitutes a self. It is that a common, sufficiently constrained model of processes and their mutual governance may explain diverse psychological phenomena more economically than a collection of specialized, independently stipulated mechanisms.

Its stronger constitutive conjecture is that self-like agency can arise when these interactions generate persistent, adaptive, and recursively maintained patterns of organizational coordination.

Whether these descriptions yield a genuine theory of selfhood remains an open question. Their explanatory value can be investigated independently.

---

# References and theoretical antecedents

*Nucleation identifiers refer to the corresponding records in [dmarx/nucleation](https://github.com/dmarx/nucleation). They index the source corpus, not independent empirical evidence.*

## Distributed cognition, selfhood, and collective agency

- Minsky, M. (1986). *The Society of Mind*. Simon & Schuster. **LIT-429**.
- Minsky, M. (2006). *The Emotion Machine: Commonsense Thinking, Artificial Intelligence, and the Future of the Human Mind*. Simon & Schuster. **LIT-432**.
- Frankfurt, H. G. (1971). Freedom of the will and the concept of a person. *The Journal of Philosophy, 68*(1), 5–20. **LIT-692**.
- Dennett, D. C. (1991). *Consciousness Explained*. Little, Brown.
- Clark, A., & Chalmers, D. (1998). The extended mind. *Analysis, 58*(1), 7–19. **LIT-097**.
- List, C., & Pettit, P. (2006). Group agency and supervenience. *The Southern Journal of Philosophy, 44*(S1), 85–105. **LIT-705**.
- List, C. (2014). Three kinds of collective attitudes. *Erkenntnis, 79*, 1601–1622. **LIT-700**.
- Bratman, M. E. (2014). *Shared Agency: A Planning Theory of Acting Together*. Oxford University Press. **LIT-488**.

## Self-regulation, competing policies, and temporal choice

- Ainslie, G. (1975). Specious reward: A behavioral theory of impulsiveness and impulse control. *Psychological Bulletin, 82*(4), 463–496.
- Ainslie, G. (2005). Précis of *Breakdown of Will*. *Behavioral and Brain Sciences, 28*(5), 635–650. **LIT-586**.
- Schelling, T. C. (1984). Self-command in practice, in policy, and in a theory of rational choice. *American Economic Review, 74*(2), 1–11. **LIT-602**.
- Daw, N. D., Niv, Y., & Dayan, P. (2005). Uncertainty-based competition between prefrontal and dorsolateral striatal systems for behavioral control. *Nature Neuroscience, 8*, 1704–1711. **LIT-580**.
- Shenhav, A., Botvinick, M. M., & Cohen, J. D. (2013). The expected value of control: An integrative theory of anterior cingulate cortex function. *Neuron, 79*(2), 217–240. **LIT-585**.
- Frijda, N. H., Ridderinkhof, K. R., & Rietveld, E. (2014). Impulsive action: Emotional impulses and their control. *Frontiers in Psychology, 5*, 518. **LIT-540**.
- Gross, J. J. (1998). The emerging field of emotion regulation: An integrative review. *Review of General Psychology, 2*(3), 271–299. **LIT-554**.
- Barrett, L. F. (2017). The theory of constructed emotion: An active inference account of interoception and categorization. *Social Cognitive and Affective Neuroscience, 12*(1), 1–23. **LIT-542**.

## Event dynamics and interacting stochastic systems

- Hawkes, A. G. (1971). Spectra of some self-exciting and mutually exciting point processes. *Biometrika, 58*(1), 83–90.
- Hawkes, A. G., & Oakes, D. (1974). A cluster process representation of a self-exciting process. *Journal of Applied Probability, 11*(3), 493–503.
- Brémaud, P., & Massoulié, L. (1996). Stability of nonlinear Hawkes processes. *Annals of Probability, 24*(3), 1563–1588.
- Bacry, E., Mastromatteo, I., & Muzy, J.-F. (2015). Hawkes processes in finance. *Market Microstructure and Liquidity, 1*(1), 1550005.

## Emergence, organizational closure, and multi-scale systems

- Montévil, M., & Mossio, M. (2015). Biological organisation as closure of constraints. *Journal of Theoretical Biology, 372*, 179–191. **LIT-582**.
- Mossio, M., Saborido, C., & Moreno, A. (2009). An organizational account of biological functions. *The British Journal for the Philosophy of Science, 60*(4), 813–841. **LIT-570**.
- Hoel, E. P., Albantakis, L., & Tononi, G. (2013). Quantifying causal emergence shows that macro can beat micro. *Proceedings of the National Academy of Sciences, 110*(49), 19790–19795.
- Crutchfield, J. P. (1994). The calculi of emergence: Computation, dynamics and induction. *Physica D, 75*(1–3), 11–54.
- Simon, H. A. (1962). The architecture of complexity. *Proceedings of the American Philosophical Society, 106*(6), 467–482.

---

## Proposed supplementary materials

**Appendix A — Mathematical specification.** Formal state spaces, transformation operators, authority-allocation rules, budget conservation, stochastic-event dynamics, and coarse-graining criteria.

**Appendix B — Stability and organizational regimes.** Linearized dynamics, Hawkes branching structure, delayed feedback, influence concentration, and conditions for metastable organization.

**Appendix C — Simulation protocol.** Environment design, baselines, ablations, learning rules, observables, and reproducibility.

**Appendix D — Psychological interpretation map.** Explicit mappings from computational regimes to candidate psychological phenomena, with competing explanations and discriminating empirical predictions.

**Appendix E — Philosophical boundary conditions.** Emergence, explanatory autonomy, functional individuation, nested agency, personal identity, and the limits of organizational criteria for selfhood.</WritingBlock>

## Recommended figures

I would plan for five main figures, with the first two carrying most of the conceptual exposition.

<box gap={3}>
  <row align="start" gap={3}>
    <box width="92px">
      <svg viewBox="0 0 100 75" width="100%">
        <rect x="5" y="5" width="90" height="65" rx="7" fill="#7595B4" fillOpacity=".08" stroke="currentColor" strokeOpacity=".2"/>
        <circle cx="26" cy="25" r="15" fill="#6494C2" fillOpacity=".18" stroke="#6494C2"/>
        <circle cx="70" cy="27" r="21" fill="#B193C2" fillOpacity=".16" stroke="#B193C2"/>
        <circle cx="44" cy="53" r="12" fill="#74A58C" fillOpacity=".17" stroke="#74A58C"/>
        <path d="M26 25L70 27L44 53L26 25" stroke="currentColor" strokeOpacity=".5" strokeDasharray="3 3" fill="none"/>
      </svg>
    </box>
    <box flex="1" gap={1}>
      **Figure 1. The coupled meaning–influence architecture**

      <text color="secondary" size="sm">Spatial meaning field, endorsement and governance relationships, and the feedback connecting representational change to authority allocation.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box width="92px">
      <svg viewBox="0 0 100 75" width="100%">
        <g stroke="currentColor" strokeOpacity=".4" fill="none">
          <path d="M12 38L40 16M12 38L40 57M40 16L80 15M40 16L80 38M40 57L80 59"/>
        </g>
        {#each [[12,38],[40,16],[40,57],[80,15],[80,38],[80,59]] as p,i}
          <circle cx={p[0]} cy={p[1]} r={i===0?8:5} fill={i===0?"#6494C2":"#A785BE"}/>
        {/each}
      </svg>
    </box>
    <box flex="1" gap={1}>
      **Figure 2. Recursive organization**

      <text color="secondary" size="sm">Nested operator populations, coarse-grained effective policies, and lateral, upward, and downward authority relationships.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box width="92px">
      <svg viewBox="0 0 100 75" width="100%">
        <g stroke="currentColor" strokeOpacity=".2">
          <path d="M4 62H96M7 10V65"/>
        </g>
        <path d="M8 16Q17 48 30 57T96 64" stroke="#5999C2" fill="none" strokeWidth="2"/>
        <path d="M8 16Q28 36 45 44T96 54" stroke="#B48C56" fill="none" strokeWidth="2"/>
      </svg>
    </box>
    <box flex="1" gap={1}>
      **Figure 3. Temporal discounting, trust, and policy conflict**

      <text color="secondary" size="sm">Future valuation, memory persistence, policy disagreement, and endogenous commitment dynamics.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box width="92px">
      <svg viewBox="0 0 100 75" width="100%">
        <g stroke="currentColor" strokeOpacity=".4">
          <path d="M14 38L37 20L60 12M37 20L61 39M14 38L38 59L69 58M61 39L87 28"/>
        </g>
        {#each [[14,38],[37,20],[60,12],[61,39],[38,59],[69,58],[87,28]] as p}
          <circle cx={p[0]} cy={p[1]} r="4" fill="#A585BA"/>
        {/each}
      </svg>
    </box>
    <box flex="1" gap={1}>
      **Figure 4. Marked-event cascades**

      <text color="secondary" size="sm">How interventions propagate through semantic, endorsement, and activation relationships to produce recurrent and restructuring events.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box width="92px">
      <svg viewBox="0 0 100 75" width="100%">
        {#each [[18,20],[48,20],[78,20],[18,55],[48,55],[78,55]] as p,i}
          <rect x={p[0]-11} y={p[1]-11} width="22" height="22" rx="4" fill={["#6799BD","#84A9BC","#A58BB9","#BC946B","#87AB88","#B78492"][i]} fillOpacity=".35"/>
        {/each}
      </svg>
    </box>
    <box flex="1" gap={1}>
      **Figure 5. Emergent psychological regimes**

      <text color="secondary" size="sm">A simulation phase diagram distinguishing adaptable governance, rigid coalitions, fragmentation, repetitive activity, and global reorganization.</text>
    </box>
  </row>
</box>

## Publication strategy

I would pursue this initially as a **theory-plus-minimal-simulation paper**, rather than attempting a comprehensive neuropsychological account.

The conceptual architecture is broad enough to unify substantial territory, but breadth is also its main vulnerability. The manuscript would be strongest if it demonstrates at least one nontrivial result that competing architectures do not naturally produce.

The ideal first result would be something like this:

*A population of initially undifferentiated, heterogeneous operators develops specialized niches, persistent but revisable trust, and higher-level governance structures solely through local transformation, temporally discounted policy evaluation, and constrained endogenous endorsement.*

That would establish a concrete basis for the stronger psychological interpretations.

A second particularly valuable result would be a regime in which **constructive dissent improves adaptation**: operators that destabilize current meanings and recruit alternative operators produce superior outcomes after environmental change, compared with populations constrained to prioritize immediate coherence.

I would keep the first manuscript's claims modest about actual human psychology, but ambitious about offering a general mechanism. The psychological applications can then be developed as progressively more specific research programs.

**The strongest conceptual payoff** would be demonstrating that organization commonly described as self-control, trust, identity, or internal conflict need not be introduced as separate faculties. They may emerge from the same recursive dynamics through which a population of processes negotiates what to transform, what to preserve, and whose interventions to authorize.

----- A11 · reasoning (not shown on the share page) -----
Searched 7 websites

----- A11 · reasoning (not shown on the share page) -----
Fetching Literature Sources for Manuscript Proposal

----- A11 · reasoning recap (not shown on the share page) -----
Worked for 24s
