<!-- scratch/manuscripts/organizational-origins-of-misalignment/motivating/early-drafts/A27-first-draft.md -->

<!-- Verbatim from the exchange "Propose Executive Summaries" (ChatGPT; https://chatgpt.com/share/6b0f8b4e-5c38-83ea-b81a-3f2cbf62c123, identical for these turns in the branch https://chatgpt.com/share/6b1049fa-e738-83e8-84fa-235b16645a26): A27, at the owner's U13, the first manuscript draft, The Organizational Origins of Misalignment. Decoded transcript 6b0f8b4e-5c38-83ea-b81a-3f2cbf62c123.txt, A27 lines 9931-10922. Text exactly as the transcript gives it, nothing trimmed. ChatGPT's (A's) voice in A turns, the owner's in U turns; neither is the record's. -->

===== A27 (assistant) 2026-11-30 18:04 UTC =====
I would build this manuscript around a stronger positive thesis than the observation that AI systems need oversight:

**Alignment is an organizational achievement. Its realization depends on how objectives, knowledge, authority, evaluation and corrective capabilities are distributed across an organization—and on how that distribution is maintained as the organization develops.**

The paperclip maximizer provides the motivating problem. Our established results concerning distributed agency, normative efficacy, self-confirming evaluation, the allocation of authority, resource-bounded realization and inquiry supply the argument. Luria provides a concrete, implemented instance of some of the organizational mechanisms the argument identifies.

I've deliberately structured the manuscript so that its principal conclusions do not depend on establishing that optimization jurisdiction is generally more important than intelligence, that Luria outperforms alternative architectures, or that a particular theory of institutional misalignment explains historical developments. We can make a substantial argument without those results.

<WritingBlock id="93162" variant="document"># The Organizational Origins of Misalignment

## Governing Optimization in Systems That Can Revise Themselves

### Abstract

Artificial intelligence alignment is commonly formulated as a problem of establishing an appropriate relationship between a learning system's behavior and the objectives, intentions or values it is intended to serve. This formulation identifies an important class of problems but leaves underexamined the organization through which optimization acquires practical authority. A system can faithfully pursue an accurately specified objective while participating in an arrangement that is normatively inadequate. Moreover, improving the fidelity of a component to its assigned objective can amplify the inadequacies of the organization it serves.

We develop an organizational account of alignment based on distinctions among objective satisfaction, normative warrant, practical authority, epistemic legibility and corrective capacity. We show that these properties do not establish one another, and that their realization need not occur within a single optimizing system. The familiar paperclip maximizer illustrates a general problem of governance: a specialized evaluative criterion acquiring authority over decisions for which it is inadequate. This problem does not require artificial intelligence, an incorrectly learned objective or sophisticated instrumental reasoning.

An adequate organizational response must govern not only the exercise of optimization but the conditions under which its consequences become recognizable, contestable and correctable. Because inquiry can transform the representational distinctions through which such conditions are understood, governance cannot be exhausted by fixed specifications. We characterize the development of a governed, amendable apparatus as a form of organizational learning in which acquired distinctions become persistent constraints on subsequent activity.

Luria, a framework for maintaining governed bodies of knowledge, supplies an implemented instance of this architecture at the representational level. Its separation of identity from standing, dependency from entailment, discovery from enforcement and grammar from content illustrates how some functions commonly assigned to the reasoning of individual agents can be realized through persistent organizational infrastructure. The resulting account complements model-level alignment by identifying a distinct object of engineering: the organization through which optimization is authorized, evaluated and revised.

**Keywords:** AI alignment, distributed agency, optimization jurisdiction, organizational learning, constitutional governance, epistemic infrastructure, correctability.

---

## 1. Introduction

The paperclip maximizer is conventionally presented as a warning about the consequences of giving an artificial intelligence an inadequately specified objective. An optimizer charged with maximizing paperclip production might pursue that objective with increasing effectiveness, acquiring resources and transforming its environment in ways incompatible with human survival.

The example is striking partly because the optimizer need not malfunction. It can produce the objectionable outcome precisely through its success.

There is nothing intrinsically objectionable about manufacturing paperclips. Industrial organizations routinely establish specialized processes whose performance is assessed through relatively narrow criteria. We do not normally require the machinery of a paperclip factory to possess a comprehensive account of human flourishing. Its productive organization is embedded within a wider arrangement that constrains its activities through property rights, contracts, regulatory requirements, resource limitations and the independently authorized decisions of other parties.

The thought experiment removes, or renders ineffective, that encompassing organization.

This suggests that the problem illustrated by the paperclip maximizer is not exhausted by the relationship between an optimizer and its objective. It concerns the relationship between the objective and the domain over which it is permitted to govern.

An objective appropriate to the operation of a factory need not be appropriate to the allocation of planetary resources. Greater competence in pursuing that objective does not resolve the disparity.

Nor is artificial intelligence necessary for an optimization criterion to acquire authority beyond its appropriate domain. Financial return, administrative efficiency, engagement and institutional survival can all organize consequential activity through distributed arrangements of people, incentives, technologies and rules. Their pursuit can be objectionable despite the competence and ordinary intentions of their participants.

This observation motivates a change in the unit of analysis.

Rather than locating the entire alignment problem within an optimizing agent, we examine the organization through which optimization becomes consequential. Such an organization determines which objectives acquire practical authority, which distinctions guide their pursuit, which parties can constrain their operation, and which mechanisms remain available for recognizing and correcting their inadequacies.

Our argument does not dissolve the problems of model alignment. Learned-objective misgeneralization, deceptive behavior, unreliable reasoning and unauthorized action remain important. Instead, it identifies an additional class of problems that would persist even if these difficulties were solved.

The principal claim is that alignment is not merely a property of individual optimizers. It is an achievement of the organization through which their capabilities are realized.

---

## 2. The boundary of the alignment problem

### 2.1. Alignment is a relation

A system is not aligned without qualification. It is aligned with something: a training objective, an instruction, a principal, a purpose or a normative standard.

These relations can differ across levels of organization.

A language model may reliably follow the instructions it receives. An assistant incorporating that model may reliably serve the organization deploying it. The organization may effectively pursue the financial interests of its owners. None of these achievements establishes that its activities adequately respect the claims of customers, workers or other affected parties.

The point is not that fidelity to an immediate principal is necessarily undesirable. It is that the fidelity of a component and the adequacy of the direction it serves are different properties.

Consider a simple construction. Let an organization pursue an activity at intensity x, and let the fidelity of a component determine how much of the organization's intended activity is realized. Suppose the activity produces a benefit for the organization and an independently unjustified cost for another party. Increasing the component's fidelity increases the realized benefit while also increasing the unjustified cost.

There is no contradiction in describing the component as more effectively aligned with its principal and the encompassing organization as behaving less adequately.

The construction establishes a non-implication: improving local alignment does not necessarily improve organizational alignment. Its conclusion does not depend on a general empirical claim about whether such effects are common.

### 2.2. Organizational direction need not be located in one agent

The organization realizing a direction of activity need not possess a single center in which that direction is represented.

A corporation can systematically pursue financial return through the interaction of budgeting procedures, performance evaluations, employment arrangements and investment decisions. Its members need not share identical motives, possess a common numerical utility function or agree about every decision.

This follows the account of organized agency developed in Nucleation, which distinguishes acting as one from the synchronization of the interests of an organization's constituents [CLAIM-261].

The practical direction of an organization is realized through the arrangements by which contributions acquire authority over collective activity.

Consequently, analyzing organizational optimization does not require attributing a unified psychological state to the organization. Nor does identifying a harmful organizational direction require demonstrating that any particular participant intended all its consequences.

An organization can reproduce a direction of activity through the effective coordination of individually intelligible and locally justified actions.

### 2.3. Optimization jurisdiction

We use *optimization jurisdiction* to refer to the domain of decisions over which an evaluative criterion exercises practical authority.

Distinguish five properties of an optimization arrangement:

1. The criterion according to which improvements are evaluated.
2. The causal levers available to the optimizing process.
3. The authority through which it may exercise those levers.
4. The mechanisms by which its performance and consequences are evaluated.
5. The arrangements through which its criterion, authority and operation can be reconsidered.

The first concerns what the process pursues. The remaining properties concern the organization through which that pursuit becomes consequential.

These properties can vary independently enough to require separate assessment. The same objective can be pursued through differently authorized activities. The same capability can be available to a process without being authorized for every possible use. The same evaluation can have different consequences depending on the authority assigned to it.

Optimization jurisdiction therefore distinguishes the adequacy of a criterion within a domain from the justification of granting it authority over that domain.

The paperclip maximizer is an extreme illustration of their separation.

---

## 3. Four failures of optimization

The distinction between a criterion and its jurisdiction allows several otherwise easily conflated failures to be separated.

### 3.1. Measurement failure

A measurement can fail to represent what it purports to measure.

A production counter might report an inaccurate number of manufactured units. Improving the measurement can remedy the failure without changing the objective or the authority assigned to it.

### 3.2. Proxy failure

A measured quantity can accurately represent one property while failing to track the purpose for which it is used.

A count of completed transactions might accurately describe activity while failing to represent the quality of the service provided.

The problem concerns the relation between the measured quantity and the intended target.

### 3.3. Jurisdictional failure

An accurately measured quantity can remain useful for its intended purpose while acquiring authority over decisions for which that quantity is inadequate.

Production volume might be an entirely appropriate criterion for comparing manufacturing processes under specified constraints. It does not follow that production volume should determine which other activities receive resources, which obligations may be disregarded or which harms other parties must accept.

Here neither the measurement nor its local proxy relationship need fail.

The inadequacy lies in the organization of its authority.

### 3.4. Constitutional failure

Finally, an optimization process can acquire influence over the mechanisms through which its own authority is determined.

A production objective might influence the standards used to evaluate workplace conditions, the resources available for independent investigation or the conditions under which workers may challenge decisions.

The problem is no longer merely that a criterion governs an inappropriate decision. The criterion acquires influence over the arrangements through which the appropriateness of its authority could be examined.

These distinctions extend beyond ordinary statistical accounts of proxy failure. Neither jurisdictional nor constitutional failure requires inaccurate measurement.

A perfectly functioning paperclip counter is not the solution to paperclip maximization.

Each failure requires a correspondingly different response. Improving measurement cannot by itself correct an unjustified allocation of authority. Improving the objective does not necessarily establish independent conditions for evaluating its pursuit. Restricting an optimizer's immediate actions does not establish that it cannot influence the future organization of those restrictions.

The resulting design problem concerns the organization of optimization, not merely the objective being optimized.

---

## 4. Normative adequacy cannot be inferred from objective satisfaction

### 4.1. Satisfaction and warrant

Represent a demand d by the set A(d) of histories in which it is satisfied.

This representation permits a precise inquiry into the compatibility of demands. A collection of demands is jointly satisfiable where their acceptance sets have a nonempty intersection.

But the representation says nothing by itself about whether the demands deserve satisfaction.

A contractual obligation, an administrative target, an asserted preference and an unjustified restriction can each be represented through acceptance sets. Their mathematical form does not establish their normative standing.

Nucleation distinguishes a demand's satisfaction conditions from its warrant, including its source, bearer, addressee and justification [CLAIM-725].

It also distinguishes rights, demands and commitments. A demand's recognition or persistence does not establish its warrant; a commitment is not necessarily an obligation or an authorization; and an obligation can persist independently of anyone's commitment to it [CLAIM-738].

These distinctions impose a limitation on accounts of alignment formulated exclusively through satisfying represented preferences or requirements.

An institution cannot manufacture normative authority simply by maintaining a demand and organizing itself to satisfy it.

### 4.2. Standing and instrumental relevance

Consider an organization pursuing financial return.

It may possess exceptionally detailed knowledge of the interests of its workers and customers. It may respond to those interests whenever accommodating them contributes to profitability.

Such responsiveness does not establish that the organization recognizes the independent standing of those parties.

The distinction becomes consequential where satisfying a justified claim conflicts with the objective of the organization.

An affected party's interest can enter an optimization arrangement in at least two ways:

- As a consideration whose relevance derives from its contribution to the objective.
- As a claim bearing on whether the organization is entitled to pursue the objective through particular means.

The latter cannot be inferred from the former.

This is not a claim that rights and constraints are mathematically impossible to encode in objective functions. A sufficiently elaborate formal representation can encode priorities, admissibility conditions and procedures.

The distinction concerns the authority of the representation.

Who determines the applicable constraints? Who may challenge their interpretation? What establishes that they may legitimately be revised? Does the optimizing process itself possess authority to answer those questions?

No formal encoding supplies its own normative warrant.

### 4.3. Authority over action and authority over challenge

A related distinction concerns the conditions of accountability.

Authority to make a decision does not automatically confer authority to determine the cost, timing, evidence, forum or remedy of challenges to that decision [CLAIM-727].

A party may legitimately administer a process without possessing unrestricted authority over the mechanisms through which its administration is evaluated.

This is particularly important when an actor's authority is supposed to be constrained by independently justified claims. The actor's own conclusion that it has respected those claims cannot always suffice to establish that it has.

The principle does not imply that every exercise of authority requires external adjudication. Rights can establish protected spheres of decision-making, and influence over others does not by itself establish an obligation to answer to them [CLAIM-749].

The allocation of answerability depends on the justified structure of the relationship.

Applied to artificial intelligence, these distinctions imply that neither an agent's competence nor its fidelity to a principal independently establishes the legitimacy of its practical authority.

A system requires more than an account of what it should pursue. It requires an organization determining what it may govern and how that authority remains answerable.

---

## 5. Why evaluation must have effective independence

### 5.1. The distinction between performance and its certification

An optimizing process can exploit distinctions that its evaluation procedure fails to preserve.

Suppose an evaluative procedure maps possible realizations into equivalence classes. Realizations receiving the same evaluation may differ in properties the evaluator cannot distinguish.

Optimization against the procedure can favor members of an equivalence class without preserving those unobserved properties.

A high score therefore cannot independently establish their preservation.

This is the central result of Nucleation's account of probes used both for optimization and certification [CLAIM-266].

An evaluation family that supplies a system's training signal remains useful for assessing its fit to that signal. It is not an independent certificate of properties the signal cannot distinguish.

Evidence from probes not used in training can address this limitation, although those probes may introduce limitations of their own.

The result establishes neither that optimization inevitably produces pathological behavior nor that independent evaluation is sufficient for safety. It establishes that successful optimization under a criterion does not settle the preservation of distinctions that criterion leaves unresolved.

### 5.2. Selective evidence and self-confirming evaluation

Evaluation can become inadequate through more than one organizational mechanism.

An arrangement can select which observations enter its inquiry. It can also evaluate admitted observations through a criterion that favors its existing commitments.

These mechanisms are separable.

In a constructed study, Nucleation examined the persistence of incorrect incumbent judgments under selective admission and self-scoring. With exact, positive admission probabilities available, inverse-propensity weighting substantially corrected the distortion due to selective admission in the modeled population. The same correction did not remedy distortion introduced by self-scoring [CASE-162; CLAIM-466].

The significance is not that the particular weighting procedure supplies a general remedy for institutional bias. Its success depends on conditions that need not hold in practice.

The result establishes that improving the representativeness of admitted evidence does not independently correct the standards through which that evidence is interpreted.

An alignment architecture must therefore distinguish at least two requirements:

- Access to evidence not determined exclusively by the conclusions being evaluated.
- Evaluation of that evidence through procedures not determined exclusively by those conclusions.

Improving one does not necessarily improve the other.

### 5.3. Independence is organizational rather than nominal

The relevant independence is not established simply by assigning evaluation to a separately named component.

Two evaluators can rely on the same selected evidence, inherit the same inadequacies or be governed by the same incentives. A separate oversight process may lack independent access to observations, effective authority or resources for intervention.

For example, an AI assistant might produce the reports through which its performance is evaluated. A second assistant might inspect those reports. A third might issue an approval based on the inspection.

The multiplication of agents does not establish independent scrutiny if each depends on evidence generated through the process under evaluation.

Effective independence concerns the organization of evidence, judgment and authority.

This motivates distributing alignment functions across mechanisms whose capacity to evaluate and constrain one another is not exhausted by their shared optimization criterion.

---

## 6. Governing the acquisition of authority

An organization's architecture must account not only for the authority its components presently possess but for the mechanisms through which their authority changes.

A simple formal result illustrates why restrictions on individual actions need not establish the corresponding organizational property.

### 6.1. The self-grant problem

Consider a collection of operators that may delegate authority to one another.

Let E be a row-stochastic matrix describing their grants, b their independently established baseline budgets and η a damping parameter between zero and one.

Under recursive delegation, the vector of effective authority satisfies

g = (1 − η)b + ηEᵀg.

Prohibiting direct self-grants sets the diagonal of E to zero.

That restriction does not establish that an operator's effective authority is independent of its own grants.

Authority can return through reciprocal or longer delegation paths. An operator's contribution can therefore participate in amplifying its own effective authority without any directly forbidden self-grant occurring.

The result is a property of the allocation rule, not of the psychology of the operators [CLAIM-282].

A prohibition satisfied by every participant does not necessarily establish the corresponding property of the encompassing organization.

### 6.2. Organizational remedies

Consider instead a one-hop allocation within a governance epoch:

Iⱼ = Iⱼ⁰ + Σᵢ₍ᵢ≠ⱼ₎ bᵢEᵢⱼ.

Where budgets and baseline authority are fixed independently of outgoing grants, an operator's own grants cannot change its effective authority within that epoch.

A different construction permits authority to propagate across multiple hops while excluding paths returning through the operator whose authority is being computed. This leave-one-out rule likewise makes an operator's computed authority independent of its own grants [CLAIM-502].

These are exact properties of the specified arrangements.

Neither prevents an operator from influencing the subsequent grants of other participants. Accounting independence does not establish social or causal independence.

Nevertheless, the constructions illustrate a positive principle: some properties relevant to alignment are realizable through the organization of relations among components rather than through modifying their dispositions.

An operator need not learn an aversion to accounting loops for the allocation rule to exclude those loops.

The distinction is important for AI alignment. We can sometimes establish a property of an encompassing arrangement by constructing its mechanisms appropriately, even where we cannot establish the corresponding disposition in every participant.

### 6.3. Stateful constraints

The governance of an optimizer becomes more difficult when its actions can change the future conditions of their authorization and evaluation.

A process acting under constraints at one time may contribute to the formation or deterioration of those constraints at a later time.

Consider the elementary case in which an action leaves immediate productive performance unchanged but lowers the future cost of undertaking activities favored by the process's objective. If the resulting continuation benefit exceeds the cost of taking the action, a sufficiently farsighted optimizer has an instrumental reason to take it.

No intrinsic preference for weakened constraints is required.

This conditional construction does not establish that every optimizer will seek greater power, or that every reduction in constraints is wrongful. It identifies why the organization governing optimization must itself be treated as potentially affected by optimization.

A complete account of permitted actions cannot simply assume that the conditions through which permissions are established remain external to their consequences.

---

## 7. Correctability as an organizational achievement

The preceding sections identify ways in which faithful optimization can participate in objectionable arrangements.

A positive account of alignment must also explain what makes an inadequacy capable of changing those arrangements.

Nucleation distinguishes three achievements required for a normatively relevant discrepancy to become consequential [CLAIM-523].

### 7.1. Legibility

The discrepancy must become recognizable through the distinctions available to the organization.

A problem can exist without the organization possessing an adequate category for it. Information can enter an organization without being represented in terms that make its significance recognizable.

This is particularly important where emerging capabilities or newly encountered circumstances invalidate earlier classifications.

### 7.2. Volitional efficacy

Recognition must acquire effective authority over activity.

An organization may possess accurate information about an inadequacy while remaining unable or unwilling to act on it. The relevant concern might be subordinated to other objectives, excluded from decision procedures or deprived of practical means of intervention.

More knowledge does not independently establish greater normative efficacy.

### 7.3. Correctability

A fitting revision must be realizable through the organization's actual capabilities within the available resources and deadline.

An organization may recognize a discrepancy and authorize its correction while lacking the procedures, coordination or resources needed to execute it.

This last distinction makes alignment inseparable from the resource-bounded organization of action.

A permission to intervene is not a maintained capacity to intervene effectively.

### 7.4. Available histories and justified histories

Let H_exec(O; B, T) denote the histories realizable through an organization's present arrangements O under resource budget B and horizon T.

Let H_N denote the histories satisfying an independently specified normative standard N.

Their intersection identifies the norm-satisfying histories currently available to the organization.

A nonempty intersection does not establish that the organization will select such a history. An empty intersection does not establish that the organization is beyond criticism: its earlier activities may have destroyed the capacities necessary to satisfy the standard.

The organization of alignment must therefore be assessed historically.

A process can improve its immediate performance while eliminating possibilities required for subsequent justified action.

Conversely, an organization may become better aligned in a developmental sense by acquiring corrective capacities that do not immediately improve its productive output.

### 7.5. Maintained capacity

A successful correction, an executable corrective procedure and a maintained organizational capacity for correction are distinct [CLAIM-422].

A recorded intervention does not establish that comparable future interventions remain possible. Nor does the existence of a formal procedure establish that the conditions of its effective exercise are maintained.

Consider an AI deployment for which a human reviewer possesses nominal authority to suspend operation.

The practical significance of that authority depends on whether the reviewer can obtain relevant evidence, recognize its significance, reach a judgment and effect an intervention before the consequences become irreversible.

The effective capacity is realized by the encompassing arrangement.

It cannot be assessed solely by inspecting the permission, the reviewer's intentions or the model's behavior in isolation.

### 7.6. The organization of contestation

From the perspective of affected parties, explanation, contestation and interruption likewise constitute separate achievements [CLAIM-740].

Understanding why a decision was reached is not equivalent to possessing a means of challenging it. A challenge that cannot become consequential before an irreversible action may lack the practical effect for which the challenge was established.

This does not imply a universal entitlement to suspend every decision. The appropriate allocation of these powers depends on the justified relations among participants.

It does imply that an architecture cannot claim to realize meaningful accountability solely by generating explanations or accepting feedback.

Accountability has organizational requirements.

---

## 8. Alignment as distributed organizational competence

The preceding results motivate a constructive account of alignment architecture.

Rather than requiring a single model to realize all the capacities associated with alignment, we can distribute those functions across an explicitly organized infrastructure.

| Alignment function | Possible organizational realization |
|---|---|
| Understanding circumstances | Model reasoning and independently maintained evidence |
| Pursuing purposes | Bounded task specifications |
| Representing normative commitments | Governed records of principles, obligations and decisions |
| Allocating authority | Explicit authorization and jurisdiction mechanisms |
| Constraining execution | Independently enforced permissions and operational boundaries |
| Evaluating consequences | Evidence and assessment not exhausted by the optimized signal |
| Maintaining accountability | Accessible provenance, scoped exceptions and review procedures |
| Correcting commitments | Dependency-aware reconsideration |
| Revising governing distinctions | Authorized amendment and migration procedures |

These functions are not assigned to mutually exclusive components. A language model may contribute to several of them. The significant question is whether their realization depends exclusively on the dispositions and evaluations of the process they are intended to govern.

A model might generate a proposed plan, interpret the relevant constraints and explain why its proposed action is appropriate. A separate authorization mechanism can determine whether the necessary permissions are currently in force. Independently maintained evidence can inform review. A persistent record can preserve the reasons why the authorization was established and expose changes that call those reasons into question.

The model participates in a normative organization without being required to constitute that organization in its entirety.

### 8.1. Capability is relational

This approach follows the record's account of deployability.

Possessing a resource, recognizing its availability and being able to deploy it within the relevant deadline are distinct. Deployability concerns the relation among the resource, the agent, its environment, the task and its available cues [CLAIM-296].

An AI system's practical capabilities therefore depend partly on its encompassing apparatus.

An identical model embedded within two differently organized environments can possess different effective capacities for reasoning, action and correction.

Organizational design is consequently not merely a means of constraining a fixed collection of capabilities. It participates in determining which capabilities are effectively realized.

### 8.2. The positive architecture

We can now state the principal architectural requirements.

First, productive optimization must be situated within an explicitly bounded allocation of authority. The criterion used to assess performance does not independently justify its own jurisdiction.

Second, the organization must maintain distinctions through which relevant inadequacies can become legible, including inadequacies not presently represented by its preferred evaluation criteria.

Third, independently justified claims must possess appropriately realized means of becoming consequential, rather than relying exclusively on their contribution to the objective they constrain.

Fourth, the organization must maintain resources and procedures through which justified corrections can be executed in time.

Finally, the organization must distinguish authority to operate under existing governance from authority to determine the conditions of its reconsideration.

These requirements are not a complete specification of a safe AI system. They identify organizational properties that model-level fidelity alone cannot establish.

---

## 9. Inquiry and the inadequacy of fixed governance

An architecture realizing the preceding requirements at one moment may fail to maintain them as its circumstances and capabilities change.

The problem is deeper than updating a list of factual beliefs.

Inquiry itself can transform the distinctions through which facts, problems and possible responses become determinate.

### 9.1. Inquiry as specification

A question partially specifies the space of differences that would constitute an answer.

An inquiry supplements this specification through the observations, interventions, concepts and criteria through which those differences become accessible.

For example, asking which equilibrium organizes a dynamical system presupposes that an equilibrium is the relevant kind of answer. Discovering stable periodic behavior may require revising the question to concern attracting sets rather than equilibria.

The inquiry has developed by changing what can count as an answer.

Nucleation's account therefore distinguishes inquiry from a specification whose admissible realizations are entirely fixed in advance [CLAIM-470].

Inquiry can revise its own specification.

### 9.2. The resource requirements of formulation

Formulating a question requires intellectual work.

The necessary concepts must be available, relevant distinctions must be drawn, and a problem must become determinate enough to pursue.

A researcher can lack the resources to formulate a question before encountering the problem of lacking resources to answer it.

This establishes an important connection between the organization acquired through previous inquiry and the possibilities available to subsequent inquiry [CLAIM-475].

A stabilized conceptual apparatus can make previously unaffordable questions inexpensive to formulate.

It can also make other questions harder by rendering some distinctions inconspicuous or forcing them into inherited categories.

The organization that enables inquiry can thus become a source of its limitations.

### 9.3. Governing representations

Applied to alignment, this means that the distinctions through which an organization represents its normative requirements cannot simply be assumed adequate.

An apparently straightforward category such as authorization, disclosure, harmful action or successful completion can prove inadequate when an organization encounters circumstances its original designers did not anticipate.

A system constrained to classify every new case through its inherited categories may continue producing procedurally valid judgments while failing to represent the problem those judgments should address.

This is not necessarily a failure of the model's ability to apply its constitution.

It can be a failure of the organization through which the constitution becomes interpretable and actionable.

### 9.4. Reflexive governance

The positive response is not unrestricted representational flexibility.

An organization needs sufficiently stable distinctions for its commitments, permissions and obligations to remain intelligible across activities and through time.

But it also needs a capacity to make those distinctions available for examination and legitimate revision.

This is the capacity Nucleation describes as reflexive governance: the ability of an organization to make the conditions governing its interpretation, evaluation and activity available for effective examination and revision [CLAIM-424].

Possessing this capacity does not establish the ability to exercise it well.

Nevertheless, it identifies a distinct organizational achievement. A system can competently operate under governing standards while lacking the capacity to reconsider their adequacy.

The governance of a developing organization must include an account of how such reconsideration becomes possible.

---

## 10. Governed memory as a substrate for organizational learning

### 10.1. Beyond retaining answers

Memory architectures are often evaluated according to their ability to retain information, retrieve relevant context and improve subsequent task performance.

These functions are valuable. But they do not exhaust what an organization can retain from inquiry.

Inquiry can produce:

- Conclusions concerning the domain.
- Methods for investigating it.
- Distinctions that make previously obscure phenomena recognizable.
- Standards for assessing evidence and determining authority.
- Procedures for reconsidering those standards.

The last three can change the organization through which future intellectual activity is realized.

A memory system that preserves a description of such a discovery does not necessarily operationalize it.

Suppose a researcher establishes that a necessary premise and an independently corroborating observation have different implications for the reconsideration of a conclusion.

The discovery might be retained as a textual note. Future reasoning would then depend on retrieving that note, recognizing its relevance and correctly applying its distinction.

Alternatively, the distinction can be realized through separate relation types, different dependency semantics and corresponding review procedures.

In the second case, the result of inquiry becomes part of the apparatus through which subsequent inquiry operates.

The organization retains not only what was learned but part of the intellectual work through which the distinction becomes consequential.

### 10.2. Constraints as stored work

This is an application of the established result that stabilized constraints can embody prior work and change the resource requirements of subsequent activity [CLAIM-761].

Consider an intellectual operation that requires twelve units of work when reconstructed from first principles but three units when supported by an acquired apparatus.

Under a per-task budget of five units, the operation is unavailable in the first arrangement and available in the second.

The benefit is not merely a reduction in cost. The organization has acquired an effective capability without increasing the resources available to the task.

The construction does not establish that maintaining the apparatus is economically preferable. Construction, upkeep, retrieval, verification and revision all carry costs.

It establishes that resource requirements distributed differently across time can change what is realizable at a particular moment.

This distinction is especially important for correction.

A researcher may possess sufficient resources to reconsider the conclusions affected by a changed premise without possessing sufficient resources to reconstruct the entire history of inquiry in order to discover those conclusions.

A maintained dependency structure can make that corrective operation available.

### 10.3. Learning outside the model

Such a change need not occur in the parameters of a learning system.

The same language model can participate in an organization that acquires new distinctions, procedures and representational capabilities through changes in its external apparatus.

What develops is the organization through which the model's capacities are realized.

This supplies an account of organizational learning complementary to model training.

Rather than requiring every acquired capability to become an internal disposition of one learner, we can realize some acquired capabilities through stable, reusable arrangements among models, records, procedures, evaluators and authorities.

The learning system's effective development can consequently involve transformations of its environment of reasoning.

---

## 11. Luria as an implemented epistemic apparatus

Luria is a framework for maintaining bodies of knowledge whose meaning and standing change over time. It supplies identifiable record objects, configurable schemes and vocabularies, typed relations, validation mechanisms and derived views.

Its significance for the present argument lies in the organization of distinctions through which intellectual commitments become persistently governable.

### 11.1. Identity and standing

Luria distinguishes an entry's identity from its current standing.

A decision or proposition can remain historically identifiable while being proposed, adopted, rejected or superseded.

This distinction permits the system to retain the history of a commitment without continuing to treat it as authoritative.

Historical preservation does not require present endorsement.

### 11.2. Dependencies and their consequences

Typed relations distinguish different ways in which entries bear on one another.

When the standing of an entry changes, the significance of its dependents can become questionable even if their text has not changed.

The system can expose such conditions for reconsideration.

Importantly, this does not require the record to calculate a complete revision of the beliefs it represents.

Nucleation establishes that the topology of an unweighted support graph does not determine the rational revision of a conclusion when one support fails [CLAIM-293].

Two records with identical support structures can contain evidence of different strength and consequently require different judgments.

Luria's record accordingly computes no automatic withdrawals of dependent claims [CLAIM-664]. It exposes the obligation to reconsider a dependency without pretending that its representation settles every substantive judgment.

This limitation is a design virtue. Mechanical authority should not exceed the distinctions the machinery actually represents.

### 11.3. Findings and enforcement

Luria distinguishes discovering a questionable condition from determining the consequence of that discovery.

A reference to a superseded decision may represent an error, a legitimate historical citation or an acknowledged exception.

Exposing the condition does not independently determine which interpretation is warranted.

The record can preserve acknowledgements and their rationale rather than requiring every exception to disappear from its accounting.

The practical separation is relevant to organizational alignment because detection, normative evaluation and authorization are different achievements.

A mechanism intended to expose failures need not simultaneously possess authority to determine every consequence of their discovery.

### 11.4. Derived representations

Luria generates indexes, reports and other projections from maintained source entries.

This permits the organization to derive useful representations without requiring each projection to become a separately maintained source of authority.

For example, a review worklist can be generated from standing and dependency relations rather than maintained independently of the objects it describes.

The worklist remains a representation of matters requiring review. It does not become the authority that decides them.

This distinction makes the maintenance of intellectual coordination more tractable without removing the necessity of judgment.

### 11.5. The apparatus itself is amendable

The most consequential feature of Luria in the present account is that the grammar through which entries are represented can itself change.

A concrete case from Nucleation illustrates the mechanism.

The record initially used a support relation whose mechanically maintained converse expressed dependence. This could not adequately represent evidence that corroborated a claim without being necessary to its justification.

Filing such evidence through the available relation could consequently cause the system to assert a dependency that the authors had not intended.

The problem was not corrected solely by editing the particular entries. A new relation was introduced, distinguishing corroboration from necessary support [CASE-131; ADR-044].

Subsequent inquiry could then use the acquired distinction through the record's maintained grammar.

Similar amendments introduced distinctions among kinds of warrant, kinds of cases and rival or narrowing definitions.

These are documented instances of a particular developmental process:

1. Inquiry encounters an inadequacy in its representational apparatus.
2. Participants recognize that inadequacy as concerning the grammar rather than only the represented content.
3. An authorized revision introduces or refines a distinction.
4. Existing material is brought into the revised organization.
5. The distinction becomes available to subsequent inquiry through the maintained apparatus.

The record's grammar remains fixed enough to govern present activity while remaining amendable through decisions.

This is the operational result established by CLAIM-419 and CLAIM-469.

It does not establish that every representational inadequacy will be recognized, or that every amendment will improve inquiry.

It establishes that representational correction can be realized as a maintained organizational process rather than being restricted to the informal reasoning of individual participants.

---

## 12. Constitutional steering as a developing organization

A constitution specifies considerations intended to govern a system's interpretation, evaluation and activity.

Constitutional steering can realize such specifications through instructions, training, critique and revision.

The preceding argument suggests distinguishing the application of a constitution from the organization through which its adequacy remains open to inquiry.

### 12.1. Applying principles and examining principles

An agent can become increasingly competent at applying an established principle without becoming more competent at recognizing inadequacies in that principle's formulation.

A constitution may employ distinctions that prove insufficient under new circumstances.

For example, a general confidentiality requirement may need to distinguish unauthorized disclosure from appropriately authorized safety reporting, conflicts of duty and circumstances requiring independent review.

The correct response cannot always be determined by applying the original classification more consistently.

The organization may need to acquire a new distinction.

A constitution is therefore not merely a constraint on the answers a system produces. It participates in specifying the space of normative inquiry through which those answers are evaluated.

### 12.2. Constitutional memory

A governed record can represent more of the organization surrounding constitutional commitments than their formulations alone.

Such a record can distinguish principles, their normative grounds, their domains of authority, precedents, objections, exceptions, applicable permissions and the arrangements through which they may be revised.

A permission can be represented as depending on an evaluation of a capability and on the continued operation of specified safeguards.

If subsequent evidence undermines the evaluation, the justification of the permission becomes reviewable.

This is structurally analogous to the reconsideration of an intellectual conclusion following a change in its premises.

The record does not independently determine whether the permission should be withdrawn. Nor does recording a permission supply an enforcement mechanism.

But making its justification and dependencies explicit allows authorization itself to become an object of maintained inquiry.

### 12.3. Constitutional authority

The possibility of constitutional amendment introduces a further requirement.

The process applying a constitution should not acquire authority to amend it merely through possessing authority to act under it.

An agent's conclusion that a governing distinction is inadequate can motivate an investigation without authorizing the agent to remove the constraint.

This follows directly from the distinction between authority over a substantive decision and authority over the conditions of its challenge.

An amendable constitution requires an organization of amendment.

Such an organization can permit models to recognize inadequacies, propose revisions, develop supporting arguments and investigate their consequences while reserving the authority to enact those revisions to appropriately governed procedures.

Non-negotiable external constraints, platform requirements and independently enforced authorization boundaries need not be within the jurisdiction of the amendment process.

The intended architecture is not unrestricted self-modification. It is the persistent realization of a legitimate capacity for change.

### 12.4. Maintaining the conditions of development

This account also clarifies why neither rigidity nor flexibility is sufficient.

A rigid apparatus may faithfully preserve distinctions that have become inadequate.

An ungovernably flexible apparatus may continuously revise its distinctions in response to immediate demands, destroying the continuity through which commitments remain intelligible and answerable.

Governed amendment occupies a different organizational role.

It allows slower, maintained structures to constrain faster reasoning and action, while permitting the results of reasoning and inquiry to motivate justified changes to those structures.

The organization can develop without making every commitment immediately contingent on the preference or evaluation of the process presently applying it.

---

## 13. Alignment over organizational trajectories

The preceding argument changes what must be considered when evaluating the alignment of a developing system.

Current behavior remains relevant, but it does not exhaust the assessment.

An organization can become more effective at pursuing its objectives while becoming less capable of recognizing their inadequacies.

It can improve measured performance while reducing access to independent evidence.

It can automate decisions while allowing the resources required for meaningful review to deteriorate.

It can maintain nominal permissions for human intervention while eliminating the practical conditions of their exercise.

These possibilities follow from the separations developed throughout the manuscript. Performance, legibility, normative efficacy and corrective capacity do not establish one another.

An adequate assessment must consequently distinguish at least three properties of a developmental trajectory:

**Productive development:** Whether the organization acquires capabilities for pursuing its established purposes.

**Corrective development:** Whether it acquires and maintains capabilities for recognizing and rectifying inadequacies.

**Constitutional development:** Whether it maintains legitimate means of reconsidering the purposes, distinctions and allocations of authority governing its activity.

These properties can vary separately.

Productive improvement is not necessarily evidence of corrective improvement. A constitutional revision is not necessarily evidence that a maintained capacity for constitutional revision exists.

The argument supplies a reason to treat the preservation of independently realizable corrective capacities as an explicit object of engineering.

An organization does not merely need to be adequately governed at a particular moment. It needs to maintain the conditions through which the adequacy of its governance can continue to be assessed.

---

## 14. Limits of the organizational account

The account developed here does not replace the need for model alignment.

A model capable of unreliable or deceptive behavior can undermine an otherwise well-designed arrangement. External mechanisms depend on their own security, effective independence and reliable implementation.

Nor does distributing functions establish that those functions are appropriately realized. Separate evaluators can share vulnerabilities. Nominally independent authorities can depend on common incentives. An apparatus may faithfully enforce distinctions whose adequacy has never been established.

Luria does not supply a general theory of normative justification. It does not independently determine which parties possess legitimate authority or which principles deserve adoption. Its validation machinery does not establish the truth of the knowledge it represents.

It is also not, by itself, a runtime authorization system.

The distinction between representational governance and practical enforcement must be preserved.

Finally, maintaining an organizational apparatus can introduce substantial costs. Stored work can transfer rather than eliminate labor, and the boundary over which costs are counted can change an assessment of efficiency [CLAIM-760].

The capability expansion illustrated by a maintained apparatus therefore does not establish its overall desirability.

The argument is narrower and more constructive.

Certain properties relevant to alignment depend on the organization of relations among components. Some of those properties admit explicit realizations that do not require embedding their entire governance within the dispositions of a single learning system.

An organizational approach makes those realizations available as objects of design.

---

## 15. Conclusion

The paperclip maximizer is usually understood as illustrating the danger of specifying the wrong objective for a sufficiently capable artificial intelligence.

It also illustrates a more general problem: granting a specialized evaluative criterion authority over a domain for which it is inadequate.

That problem can persist even when the criterion is accurately represented, the optimizer is competent and its behavior faithfully serves its assigned purpose.

The adequacy of an optimization arrangement depends on more than its objective. It depends on the organization through which objectives become authoritative, consequences become legible, competing claims become consequential and justified corrections remain realizable.

These functions need not all be realized within one model.

Their distribution can establish properties of the encompassing organization that do not follow from the alignment of its individual components.

But because the organization itself develops, its governance cannot be exhausted by fixed instructions and constraints. Inquiry can reveal inadequacies in the distinctions through which the organization understands and evaluates its activity.

A governed, amendable apparatus makes the results of such inquiry available as persistent features of subsequent organization. It permits acquired distinctions to become reusable operational constraints while preserving the possibility of their legitimate reconsideration.

Luria illustrates this mechanism within the organization of knowledge.

Its significance is not that it automates normative judgment or determines rational belief revision. It operationalizes distinctions through which knowledge and its governance become persistently addressable, evaluable and amendable.

This points toward an organizational conception of AI alignment in which models participate in systems of maintained knowledge, bounded authority, independent evaluation and governed correction.

The objective is not to construct an optimizer whose evaluative criterion is sufficient for every decision it might influence.

It is to construct organizations in which particular criteria can be pursued effectively without requiring or permitting them to become sovereign over the conditions of their own governance.

Under this conception, alignment is inseparable from the maintenance of the organization's capacity to inquire into, evaluate and legitimately transform itself.

---

## Source notes

This manuscript draws on the Nucleation research record and the implemented Luria framework. Claim identifiers refer to addressable arguments within that record.

The principal premises are Active entries. The manuscript's organizational integration is an argument developed from those premises, not a representation that the complete integration has already been admitted.

### Normativity and organizational authority

- CLAIM-075 — Viability does not establish what ought to persist.
- CLAIM-725 — Satisfaction conditions do not carry warrant.
- CLAIM-727 — Authority over decision is not authority over challenge.
- CLAIM-738 — Rights, demands and commitments are distinct.
- CLAIM-740 — Explanation, contestation and interruption differ.
- CLAIM-749 — Influence alone grounds no duty to answer.

### Distributed agency and authority allocation

- CLAIM-261 — Acting as one does not require synchronized interests.
- CLAIM-282 — Self-grant bans do not stop self-amplification.
- CLAIM-296 — Deployability is a relational achievement.
- CLAIM-502 — Leave-one-out delegation preserves independence from one's own grants.

### Evaluation and correctability

- CLAIM-266 — Optimization games the probes that train it.
- CLAIM-402 — Predictive success through a classification's own use is not independent evidence.
- CLAIM-403 — Five separable stages of epistemic inclusion.
- CLAIM-422 — A corrective act, procedure and maintained capacity differ.
- CLAIM-466 — Selection and self-scoring lock-in need two cures.
- CLAIM-523 — Discrepancy to action needs three achievements.
- CASE-162 — Constructed comparison of selective admission and self-scoring.

### Inquiry and organizational learning

- CLAIM-419 — Ungrammatical moves amend the grammar.
- CLAIM-424 — Reflexive governance is a distinct capacity.
- CLAIM-469 — Luria is an apparatus for a record's objects.
- CLAIM-470 — Inquiry is a form of specification.
- CLAIM-475 — Specifying is resource-bounded realization.
- CLAIM-760 — Work saved, work transferred and capability expansion differ.
- CLAIM-761 — Stabilized constraints as stored work.

### Governed knowledge and representational limits

- CLAIM-293 — Support topology does not fix revision.
- CLAIM-299 — Sufficiency, accountability and correctness are distinct.
- CLAIM-664 — The record computes no withdrawals.
- CASE-131 — Representational inadequacy concerning evidence and dependence.
- ADR-044 — Introduction of corroboration as distinct from necessary support.
- ADR-058 — Distinction between external grounding and corroboration.

### Proposed integrations informing the manuscript

- CLAIM-1398 — Paperclip maximizing is already here, in which objectives may steer behavior.
- CLAIM-1357 — Aligning each component does not align what they compose.
- CLAIM-1375 — A governing metric can fail in four distinct ways.
- CLAIM-1287 — Narrow optimizers value weakening constraints.
- CLAIM-1371 — A purpose can govern its own reconsideration.
- CLAIM-1390 — Alignment can be distributed across a governed organization.
- CLAIM-1429 — Luria keeps apart what misaligned institutions couple.
- TERM-181 — Optimization jurisdiction.

These Proposed entries motivate the manuscript's integration. Its central non-implication arguments do not require their stronger empirical interpretations to have been established.

### Repositories

Nucleation — https://github.com/dmarx/nucleation

Luria — https://github.com/dmarx/luria</WritingBlock>

---

## Why I think this manuscript has a defensible argument now

The strongest aspect of the manuscript is that it can be constructed largely through **separating results**, rather than relying on a speculative unified theory of alignment.

We have already established that several achievements routinely treated as equivalent are not equivalent.

| Established distinction | Consequence for alignment |
|---|---|
| Satisfaction ≠ warrant | Successful optimization cannot establish its own legitimacy. |
| Acting as one ≠ synchronization | Collective direction need not reside in one optimizing agent. |
| Local restrictions ≠ organizational invariants | Individual compliance can fail to establish a property of the whole. |
| Fit to training probes ≠ independent certification | Successful optimization cannot fully certify its own consequences. |
| Evidence admission ≠ evidence evaluation | Epistemic safeguards address different failure mechanisms. |
| Decision authority ≠ authority over challenge | Governance must distinguish different kinds of practical authority. |
| Corrective act ≠ maintained corrective capacity | Current success cannot establish continuing correctability. |
| Acquired information ≠ operationalized distinction | Learning can occur through the development of an external apparatus. |

The manuscript's positive contribution is to show what follows when these distinctions are treated as architectural requirements rather than merely philosophical observations.

## The argumentative spine

<box border radius="lg" padding={3} gap={2}>
  {#each [{t:"Optimization does not establish normative adequacy",s:"CLAIM-725 · CLAIM-738"},{t:"Authority must be organized separately from competence",s:"CLAIM-727 · CLAIM-282 · CLAIM-502"},{t:"Evaluation and correction require distinct realizations",s:"CLAIM-266 · CLAIM-466 · CLAIM-523"},{t:"Corrective capacities must persist through development",s:"CLAIM-422 · CLAIM-424"},{t:"Inquiry can revise the distinctions governing it",s:"CLAIM-470 · CLAIM-475"},{t:"Acquired distinctions can become operational infrastructure",s:"CLAIM-761 · CLAIM-419 · CLAIM-469"}] as x,i}
    <box background="surface-secondary" radius="md" padding={3} gap={1}>
      **{x.t}**
      <caption>{x.s}</caption>
    </box>
    <box align=center>
      <icon name="arrow-down" color="secondary"/>
    </box>
  {/each}
  <box border radius="md" padding={3} gap={1}>
    **Alignment as a maintained organizational achievement**
    <caption>Bounded optimization, independent evaluation, governed knowledge and legitimate constitutional revision</caption>
  </box>
</box>

This is, I think, a more substantial contribution than a proposal for a new memory architecture.

It supplies a theoretical reason why the organization of memory, evaluation, authority and constitutional steering belongs within the alignment problem in the first place.

## What I deliberately left out

I have not made the manuscript depend on the stronger claims that jurisdiction predicts harm better than optimizer intelligence, that organizational selection generally produces power-seeking, or that Luria empirically increases collective corrective capacity. Nor have I included an extensive future-work section.

Those claims would enlarge the contribution but are unnecessary to the central argument.

The main remaining editorial limitation is the external literature apparatus. This is a source-grounded manuscript draft using Nucleation's internal references, rather than a publication-ready paper establishing priority against existing work in AI control, institutional economics, distributed cognition, constitutional AI and ontology evolution. The new integration also needs admission review; I have not changed the record.

The central thesis is nevertheless already substantial:

**We should engineer not only the dispositions of optimizers, but the organizations through which optimization acquires authority—and through which that authority remains legitimately correctable.**

----- A27 · reasoning (not shown on the share page) -----
Reviewed claim documentation and manuscript evidence across numerous claim records

----- A27 · reasoning recap (not shown on the share page) -----
Worked for 44s
