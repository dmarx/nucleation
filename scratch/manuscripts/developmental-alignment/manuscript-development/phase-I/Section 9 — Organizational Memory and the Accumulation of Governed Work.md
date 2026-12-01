# **Section 9 — Organizational Memory and the Accumulation of Governed Work**

The previous section established the requirements of an adequately governed organization of intelligent service provision.

We now investigate how the work required to realize those requirements can become accumulated.

A developing organization does not begin each activity from the same initial conditions. Its earlier activity can leave behind representations, procedures, commitments, capabilities and constraints that transform what subsequently becomes possible.

Memory is one of the principal mechanisms through which this transformation occurs.

Our central argument is that **memory should be understood as an organization of retained work, whose adequacy depends upon the developing requirements of the activities it serves.**

This interpretation extends beyond the persistence and retrieval of information.

An intelligent service can retain the results of earlier inquiry. It can also retain the distinctions through which subsequent inquiries become formulable, the procedures through which realizations become accessible, and the governing relationships through which those realizations become authorized.

The organization of memory consequently affects the future capabilities of the service and its consumers.

Its structure can make particular purposes easier to pursue, particular objections easier to formulate, and particular commitments easier to maintain. It can also make alternatives difficult to recognize, governing assumptions difficult to challenge, and acquired dependencies difficult to escape.

For this reason, the architecture of memory becomes part of the normative architecture of intelligent service provision.

We will develop the argument independently of any particular implementation, culminating in the case against treating a universally optimal, permanently specified memory schema as the appropriate foundation for steering a developing intelligent service.

# 9. Organizational Memory and the Accumulation of Governed Work

## 9.1. Memory as an organization of work

Consider a person engaged in a sustained intellectual collaboration with an intelligent service.

During their first interaction, considerable work can be required to establish the conditions of cooperation.

The person must articulate their purposes.

The service must acquire the distinctions necessary to interpret them.

The participants must establish which kinds of contribution are useful, which standards govern their evaluation, and which decisions require further consultation.

They can develop a shared vocabulary.

They can discover inadequacies in their initial understanding of the activity.

They can establish procedures through which subsequent contributions become recognizable and usable.

If none of this work persists, much of it must be performed again during subsequent interactions.

The collaboration can repeatedly produce valuable realizations without developing a correspondingly more capable organization.

Alternatively, some of the work can become retained.

The participants need not reestablish every distinction.

Previously investigated relationships can become available for subsequent inquiry.

Established commitments can continue governing activity.

Procedures can make previously expensive operations inexpensive.

The organization of cooperation can develop capabilities unavailable during its earlier interactions.

The difference concerns memory.

However, the relevant conception of memory extends beyond the storage of facts concerning previous interactions.

It concerns the persistence of structures through which the work performed during those interactions changes the conditions of subsequent activity.

This is the conception developed in this section.

### 9.1.1. Retaining a product and retaining a capability

Suppose an intelligent service answers a mathematical question.

The answer can be retained.

When the same question subsequently arises, the organization can retrieve it rather than reproduce the original derivation.

Alternatively, the organization can retain the method through which the answer was obtained.

That method can become useful for answering additional questions.

The organization can also retain the distinctions necessary to identify when the method applies.

It can preserve the assumptions under which the derivation remains valid.

It can acquire a mechanism for identifying which previously established results require reconsideration when those assumptions change.

These forms of retention supply different capabilities.

Retaining the answer makes a particular realization available.

Retaining the method can make a family of realizations available.

Retaining its applicability conditions can make the selection of appropriate methods more reliable.

Retaining its dependencies can make targeted reconsideration possible.

Retaining an appropriate mechanism for revising those relationships can improve the organization's subsequent inquiry.

The memory of the collaboration becomes part of its operative organization.

### 9.1.2. Memory is not defined by a particular substrate

The relevant work can become retained in several ways.

A person can acquire a skill.

A model can acquire a learned disposition.

An organization can acquire a maintained procedure.

A computational system can retain an intermediate result.

An institution can stabilize a division of responsibilities.

A collaborative arrangement can establish a shared representational grammar.

The mechanisms differ.

They should not automatically be identified as implementations of one computational operation.

Nevertheless, they can share an organizational consequence: earlier activity changes the resources and transformations available to subsequent activity.

We employ organizational memory to investigate this broader relationship.

The term does not require attributing phenomenal experience, recollection or psychological agency to every organization possessing retained structures.

It concerns the maintenance and subsequent use of historically acquired organization.

### 9.1.3. Memory participates in the constitution of a service

A service supplied repeatedly to the same consumer can acquire an identity not exhausted by the identity of the productive process.

The same computational model can participate in several service relationships.

Each relationship can maintain different purposes, commitments, representations and procedures.

Each can possess different histories of correction.

Each can make different activities realizable.

The resulting services can therefore differ substantially despite sharing the same underlying model.

The retained organization participates in constituting the particular service.

This observation will become especially important when we examine the steering of individual language models.

## 9.2. Memory and computation as alternative organizations of work

We begin with the elementary economic relationship motivating the retention of previously realized work.

Suppose a recurring task can be performed through computation whenever it arises.

Alternatively, the organization can perform some of that computation in advance, retain its result, and subsequently retrieve it.

The alternatives differ in the temporal distribution of work.

They can also differ in the resources required at the moment the realization becomes necessary.

### 9.2.1. A basic accounting model

Following CLAIM-303, let:

F denote the upfront cost of constructing and filing a reusable result.

cᵣ denote the cost of reconstructing the result on each occasion.

cₐ denote the cost of accessing and verifying the retained result.

u denote its maintenance cost per use.

n denote the number of subsequent uses.

The total cost of reconstruction is

Cᵣ(n) = ncᵣ.

The total cost of retention and reuse is

Cₘ(n) = F + n(cₐ + u).

Retention is less expensive when

F + n(cₐ + u) < ncᵣ.

Rearranging,

F < n(cᵣ − cₐ − u).

If

cᵣ > cₐ + u,

then retention becomes less expensive after sufficiently many uses:

n > F/(cᵣ − cₐ − u).

The construction establishes an elementary break-even condition.

Its significance concerns the organization of memory.

The cost of retaining an object cannot be assessed independently of the activities subsequently employing it.

An expensive representation can become worthwhile through extensive reuse.

An inexpensive representation can remain wasteful if it never becomes useful.

### 9.2.2. A numerical example

Suppose reconstructing an argument costs ten units of work.

Constructing a maintained representation of it costs twenty-four units.

Retrieving, checking and maintaining the representation costs two units per reuse.

The two total costs are

Cᵣ(n) = 10n,

Cₘ(n) = 24 + 2n.

| Number of uses | Reconstruct each time | Retain and reuse |
| -------------- | --------------------- | ---------------- |
| 1              | 10                    | 26               |
| 2              | 20                    | 28               |
| 3              | 30                    | 30               |
| 4              | 40                    | 32               |
| 6              | 60                    | 36               |
| 10             | 100                   | 44               |

The investment breaks even after three uses.

Its subsequent value derives from the difference between the work required to construct the result and the work required to employ its retained representation.

The representation is not intrinsically efficient.

Its efficiency is a relationship among construction, retrieval, verification, maintenance and the subsequent demand for the work it embodies.

### 9.2.3. Retrieval is itself an activity

The preceding model must not treat retrieval as costless.

A participant must recognize that a previously retained object is relevant.

They must locate it.

They must interpret its representation.

They must establish whether the circumstances supporting its earlier use continue to obtain.

They may need to transform it into a form suitable for the present activity.

The cost of employing memory can therefore depend extensively upon its organization.

An archive containing the required result can remain practically inadequate where locating or interpreting that result exceeds the resources available for the task.

The existence of information within the system is distinguishable from its effective availability.

This distinction applies directly to language models.

A model can receive a large collection of relevant documents and nevertheless fail to identify the relationships needed for a particular inquiry.

The documents can contain the required answer.

The organization of the service may not make that answer realizable within its available context, computation and time.

### 9.2.4. Retention can preserve error

The economic value of memory must also distinguish correct reuse from inappropriate reuse.

A stored result can become obsolete.

An earlier judgment can have been mistaken.

An assumption can cease to hold.

A procedure can become inappropriate to the circumstances in which it is subsequently invoked.

Retaining a conclusion can make the repeated production of an erroneous realization inexpensive.

The value of memory must consequently be assessed through the adequacy of the activities it supports, not merely the reduction in repeated computation.

Verification and revision are constituent activities of a maintained memory organization.

Their costs belong to the accounting.

## 9.3. Filing under uncertainty

The preceding model assumes that the future number of uses can be estimated.

A developing organization frequently lacks such information.

It can encounter a question whose future recurrence remains uncertain.

It can acquire a potentially useful distinction without knowing which subsequent inquiries will require it.

The decision whether to retain the result must therefore be made under incomplete knowledge of the future demand stream.

This motivates an online formulation of the filing problem.

### 9.3.1. Cost-weighted recurrence

Let

a = cₐ + u,

and

d = cᵣ − a > 0.

The quantity d denotes the additional cost of reconstruction relative to reuse.

Suppose the organization does not know how many times the task will arise.

It can reconstruct the result during early encounters.

Once the accumulated additional cost of reconstruction reaches approximately the cost of filing, it can acquire the retained representation.

The rule can be stated as follows:

Continue reconstructing while the cumulative additional cost remains below the filing cost; acquire the representation when another reconstruction would exceed that threshold.

The relevant recurrence is weighted by cost.

A rarely encountered but expensive problem can warrant retention.

A frequently encountered but trivial problem may not.

This is the filing rule developed in CLAIM-308 from the rent-or-buy structure identified in Karlin, Manasse, Rudolph and Sleator's work on competitive caching.

### 9.3.2. The competitive bound

Assume F > 0 and d > 0, with the relevant costs fixed.

Let

k = floor(F/d).

The online policy reconstructs during the first k encounters and files at the next.

The policy does not know the eventual number of uses n.

If

n ≤ k,

the policy spends

ncᵣ = n(a + d).

Since nd ≤ F, reconstruction is at least as inexpensive as filing throughout that sequence.

The online policy consequently achieves the hindsight optimum.

Now suppose

n ≥ k + 1.

The online policy spends

Cₒₙ(n) = kcᵣ + F + (n − k)a

\= F + na + kd.

Because

nd > F,

the hindsight optimum files immediately:

Cₒₚₜ(n) = F + na.

The competitive ratio is therefore

Cₒₙ(n)/Cₒₚₜ(n)

\= 1 + kd/(F + na).

For n ≥ k + 1,

Cₒₙ(n)/Cₒₚₜ(n)

≤ 1 + kd/[F + (k + 1)a].

Since F ≥ kd,

the additional term is bounded by

kd/[kd + (k + 1)a]

≤ d/(d + a).

Consequently,

Cₒₙ(n)/Cₒₚₜ(n)

≤ 1 + d/(d + a)

\= 2 − a/cᵣ.

**Proposition 9.1. Under the stipulated fixed-cost, single-item filing model, cost-weighted recurrence supplies an online retention policy whose lifetime cost is at most twice the hindsight optimum, with the sharper bound 2 − a/cᵣ.**

The result does not require forecasting the eventual number of uses.

### 9.3.3. The architectural significance of the result

The construction suggests why memory need not begin with a complete specification of what will become useful.

A service can develop persistent representations in response to encountered demands.

Repeated expensive reconstruction can provide evidence that an acquired representation would be valuable.

The organization can consequently develop its memory in response to the problems arising within its own activity.

This differs from beginning with a comprehensive ontology whose categories are independently assumed to organize every future inquiry adequately.

The filing policy makes persistence responsive to the experienced cost structure of the relationship.

### 9.3.4. The limits of recurrence

The formal result depends upon restrictive assumptions.

The filing cost remains fixed.

The cost of reconstruction remains fixed.

Retrieval and upkeep costs remain fixed.

The retained object serves a well-defined recurring task.

The acquisition of one retained object does not substantially change the costs of other acquisitions.

Actual organizational memory need not satisfy these conditions.

A single retained distinction can alter many subsequent inquiries.

An early acquisition can change the demand stream.

The cost of searching an archive can grow as additional objects are retained.

A result can become obsolete.

A rarely exercised governing capability can warrant retention because failing to preserve it would have unacceptable consequences.

The competitive filing rule therefore supplies one useful mechanism, not a complete memory policy.

Its most important contribution is to make the cost of retention an object of developmental inquiry.

## 9.4. The organization of retrieval

A memory system can acquire value not only by retaining results, but also by developing mechanisms through which they become recognizable as relevant to new tasks.

This is an independent organizational problem.

### 9.4.1. Recognition precedes reuse

Suppose an organization has retained an argument establishing a particular result.

A subsequent inquiry encounters a related problem.

Employing the earlier argument can require recognizing a correspondence between the two problems.

The correspondence need not be explicit in their wording.

The same mechanism can appear through different representations.

The earlier argument can establish only one component of the new result.

Its application can require checking additional conditions.

The cost of recognizing the applicability of stored work can consequently exceed the cost of retrieving its text.

The memory architecture must organize both recognition and access.

### 9.4.2. A formal precedent in database theory

Levy, Mendelzon, Sagiv and Srivastava's work on answering queries using views supplies a precise instance of this problem.

A database can retain the results of earlier queries as views.

A later query can potentially be answered using those views rather than reconstructing its answer from the underlying relations.

However, the system must determine whether the available views can answer the new query.

For relevant classes of conjunctive queries, this involves determining mappings between relational structures and identifying collections of views covering the required query.

Several exact query-rewriting problems are NP-complete under the conditions studied in that work.

The result should not be generalized indiscriminately to all forms of memory retrieval.

Its significance concerns the distinction between possessing useful stored results and possessing an efficient means of recognizing how they can be used.

The latter is a computational achievement in its own right.

### 9.4.3. A new filing can impose costs upon other filings

Suppose an archive contains m potentially relevant objects.

A simple retrieval procedure examines each candidate.

Let κ denote the cost of examining one candidate.

The recognition cost can then scale as

Crecognition(m) = κm.

Adding a new object can increase the recognition cost of subsequent inquiries even when the new object is not useful to them.

More sophisticated indexing can change this relationship.

It can reduce the number of candidates requiring examination.

The index itself requires construction and maintenance.

The significance of the construction is that the cost of filing an object cannot always be assigned exclusively to its own future uses.

It can alter the performance of the encompassing memory organization.

This is the concern developed in CLAIM-314.

### 9.4.4. Memory organization must be evaluated collectively

Suppose every retained object individually appears worthwhile when its construction cost is compared with the savings obtained through its own reuse.

The entire archive can nevertheless become inefficient if the combined objects make relevance recognition substantially more expensive.

Conversely, a collection of individually modest representations can become valuable through a shared index or grammar making relationships among them inexpensive to investigate.

The organization of memory consequently introduces a compositional problem.

The value of the whole cannot generally be obtained by summing the isolated values of its entries.

We must investigate the structures through which those entries become jointly usable.

### 9.4.5. Retrieval architectures embody judgments of relevance

An index distinguishes which similarities matter.

A classification system determines which objects become candidates for a particular query.

A dependency structure determines which relationships can be traversed efficiently.

A summary determines which distinctions remain immediately available.

A search procedure establishes conditions under which one retained object becomes salient rather than another.

These mechanisms are not merely neutral conduits between a request and stored information.

They organize the work through which the relevance of information becomes established.

Their adequacy depends upon the purposes served by the memory.

## 9.5. From amortization to capability expansion

The lifetime-cost account does not exhaust the significance of stored work.

An organization can acquire a representation whose value lies in making an otherwise unavailable activity realizable within its present resources.

This can occur before the representation has economically repaid its construction cost.

### 9.5.1. Total work and situated feasibility

Suppose a task requires twelve units of work when performed from scratch.

Using an acquired representation, it requires three.

The resources available at the moment the task arises are five units.

Without the acquired representation, the task is unavailable.

With it, the task becomes realizable.

Suppose constructing the representation required twenty-four units of prior work.

After its first use, the total historical expenditure associated with the retained route exceeds the cost of a hypothetical unconstrained reconstruction.

Nevertheless, the stored work makes the present realization possible.

The benefit concerns feasibility under a situated resource constraint.

It is distinguishable from lifetime amortization.

### 9.5.2. A formal construction

Let q denote a task.

Let M denote the retained organization of the service.

Define

c(q|M)

as the least cost of realizing q through the operations available under M.

Let B denote the resources available for the task.

Define the effective capability set

F(M;B) = {q : c(q|M) ≤ B}.

Suppose the organization acquires a retained structure ΔM.

Write the resulting organization as M′.

If

c(q|M) > B

and

c(q|M′) ≤ B,

then

q ∉ F(M;B)

and

q ∈ F(M′;B).

The retained structure has expanded effective capability with respect to q.

The resource budget has not increased.

The organization through which the resources become effective has changed.

**Proposition 9.2. Retained work can make a task newly realizable within a fixed resource budget independently of whether its construction cost has yet been repaid through reuse.**

This is the capability-expansion result developed in CLAIM-761.

### 9.5.3. Acquisition and operation can have different budgets

The construction depends upon the possibility of performing some work under earlier or otherwise different resource conditions.

The organization can acquire a structure during a period when sufficient resources are available.

It can subsequently employ that structure during periods when reconstructing it would be impossible.

The acquisition budget need not equal the operating budget.

This distinction is important in the development of organizations.

Training can occur before operational deployment.

A reference framework can be prepared before an emergency.

A procedure can be investigated before its invocation becomes urgent.

An intellectual collaboration can establish distinctions during an extended investigation that make later questions tractable during brief interactions.

Memory can reorganize not only the amount of required work, but also when that work must become available.

### 9.5.4. A lower operating cost can alter the development of a relationship

Once a particular activity becomes inexpensive, it can occur more frequently.

A previously exceptional contribution can become part of ordinary provision.

Other activities can develop in reliance upon it.

The retained structure can therefore participate in changing the demand stream it serves.

The development of memory is not necessarily a response to an independently fixed workload.

It can make new workloads possible.

This introduces a feedback relationship between retention, capability and the development of cooperation.

The same relationship can create valuable opportunities or problematic dependencies.

Its normative significance must be investigated separately.

## 9.6. Stabilized constraints as stored work

The preceding argument allows us to clarify the relationship between memory and constraint accumulation.

A retained structure can constrain subsequent activity.

It can establish which transformations are available.

It can determine how particular operations are performed.

It can preserve distinctions that subsequent inquiry treats as already established.

The constraint can embody the work through which it was acquired.

### 9.6.1. The apparent paradox of enabling constraints

An additional constraint ordinarily reduces the collection of permitted realizations.

How, then, can constraint accumulation expand effective capability?

The apparent paradox arises from conflating two different transformations.

First, an organization can impose an additional restriction upon an unchanged mechanism.

Second, it can acquire a new organized mechanism whose operation depends upon maintained constraints.

The two transformations have different consequences.

### 9.6.2. Hard constraints cannot enlarge reach under an unchanged mechanism

Let Γ denote the trajectories available under a fixed dynamical model.

Let K denote a condition imposed upon those trajectories.

The admissible trajectories are

ΓK = {γ ∈ Γ : γ satisfies K}.

Suppose an additional hard constraint defines a stronger condition K′.

Then

ΓK′ ⊆ ΓK.

Any endpoint reachable through a trajectory in ΓK′ was already reachable through a trajectory in ΓK.

Consequently, the reachable set cannot enlarge merely through the addition of the stronger constraint.

Likewise, if the cost of each trajectory remains fixed, the infimum of costs over the smaller admissible set cannot decrease.

This is CLAIM-582.

The result concerns existential reachability under an unchanged model.

It does not imply that restricting another participant's or a disturbance's behavior cannot improve the realizability of robust objectives. Such an intervention changes the universal conditions under which the policy must succeed.

### 9.6.3. Acquired mechanisms change the organization of available work

Now suppose the organization acquires a mechanism providing a new operation.

A stored theorem can replace a derivation.

An index can replace an exhaustive search.

A stable interface can replace repeated coordination.

A maintained authorization can replace repeated negotiation.

A procedural abstraction can replace a sequence of elementary operations.

The organization has not merely removed trajectories from an unchanged mechanism.

It has acquired a different organization of operations and costs.

The relevant constraint participates in maintaining that organization.

Its persistence can be necessary for the new operation to remain available.

The capability expansion consequently arises from the transformation of the mechanism rather than from the mathematical act of restricting an unchanged feasible set.

### 9.6.4. Persistence does not establish amortization

A structure can remain stable without saving any work.

An organization can maintain a classification that is never employed.

A governing prior can reproduce the same allocation of authority while participants continue performing the same expensive deliberation.

A stored procedure can remain available while every application requires reconstructing the work it ostensibly embodies.

CLAIM-443 distinguishes persistence from amortization.

The latter must be demonstrated by examining which subsequent work the retained structure actually replaces.

This qualification prevents treating every durable feature of an organization as evidence of accumulated productive value.

Some persistent structures are unused.

Some preserve obsolete work.

Some increase the resources required for subsequent activity.

Their longevity does not independently establish their worth.

## 9.7. Economic and dynamical timescale separation

Part I investigated the significance of rate differences in the emergence of organized structure.

The account of stored work introduces a related distinction between the timescale on which a structure becomes acquired and the timescale on which it becomes employed.

We should distinguish the relationships precisely.

### 9.7.1. Dynamical separation

Consider an organization containing fast variables x and slow variables z.

Under appropriate conditions, the fast dynamics can become effectively organized by the relatively persistent values of z.

A schematic model is

ε dx/dt = f(x,z,u),

dz/dt = g(x,z,u),

with ε small.

The slow variables can supply effective constraints upon the faster activity.

Their persistence makes it appropriate, within a declared regime, to treat them as approximately fixed.

This is a dynamical relationship.

### 9.7.2. Economic separation

Now consider a representation constructed through expensive prior work.

Its subsequent uses require substantially less work.

The construction and use of the representation occupy different positions in the economic organization of the activity.

The earlier cost can be distributed across later uses.

This is an economic relationship.

A slowly changing variable need not reduce the cost of any subsequent activity.

A retained representation need not supply an explanation in terms of relaxation onto a slow manifold merely because it is reused economically.

The two analytical descriptions answer different questions.

### 9.7.3. The relationship requires investigation

Nucleation develops the distinction in CLAIM-755.

The record supports the separation between slowness and work savings particularly clearly: a persistent variable that no relevant process employs can remain slow without amortizing any work.

The stronger converse separating example remains less secure.

If an archived result is counted as a maintained component of the encompassing system, its persistence can itself constitute a slow variable relative to its uses.

The precise relationship consequently depends upon how dynamical separation is defined and which processes belong to the organization being analyzed.

The manuscript should not present the two kinds of separation as demonstrated to be universally independent.

Their distinction is nevertheless useful.

A theory explaining how a structure persists is not independently a theory explaining what work its persistence saves.

### 9.7.4. Productive retained structures can participate in both relationships

A maintained procedure can remain relatively stable across rapid operational episodes.

Its stability can make the procedure available without repeatedly reconstructing it.

The procedure can therefore participate both in the temporal organization of activity and in the economic organization of work.

Where both relationships are established, we obtain an account of how a slower developmental achievement can govern faster activity.

The mechanism supplies a bridge between constraint accumulation and organizational memory.

It also explains why changing the retained structure can have consequences extending across many subsequent activities.

## 9.8. Distributed cognition and the transformation of operations

The theory of stored work has an important empirical precedent in the study of distributed cognition.

Hutchins' investigation of memory within an aircraft cockpit provides a particularly useful case.

The relevant unit of analysis is not simply the memory of an individual pilot.

It is the organization of people, instruments, representations and procedures through which the cockpit performs a task.

### 9.8.1. Remembering speeds through an organized environment

Aircraft crews must maintain awareness of appropriate speeds during different phases of operation.

The relevant values depend upon conditions including aircraft weight.

In the cockpit studied by Hutchins, written speed information and instrument settings participate in making those values available.

The crew identifies the relevant values.

The values are communicated and checked.

Movable speed indicators are positioned on the instruments.

The resulting instrument configuration makes particular comparisons available perceptually.

A task that could otherwise require recalling a numerical value and comparing it with a current reading becomes partly organized through the relationship between visible indicators.

The relevant memory resides in the functional organization of the cockpit.

### 9.8.2. External representation can transform the operation

The speed indicators do more than supply an alternative storage location for a remembered number.

They transform how the subsequent comparison becomes realizable.

The participant can respond to a spatial relationship between indicators rather than independently reconstructing and comparing the numerical values.

The work required at the consequential moment differs.

Earlier selection, communication and configuration work becomes embodied in the operative environment.

The external representation is not merely supplementary information.

It participates in realizing the activity.

### 9.8.3. The significance of timing

The organization can perform some of the relevant work before the period in which the comparison becomes urgent.

The value of the representation therefore depends partly upon the difference between the resources available during preparation and those available during execution.

A procedure can remain valuable even where an unconstrained lifetime accounting does not demonstrate a large reduction in total work.

The retained structure makes the required operation available at the appropriate moment.

This connects the distributed-cognition account directly to the distinction between amortization and situated feasibility.

### 9.8.4. Distributed memory requires maintenance

The instrument configuration must remain appropriate to the current circumstances.

The values must be correctly selected.

The relevant settings must become legible.

Cross-checking must remain effective.

The procedure for updating the configuration must remain available.

The retained structure does not independently establish the accuracy of the relationship it represents.

Its value depends upon the organization of the surrounding activities.

This is an important precedent for intelligent service memory.

An external representation can reduce the work performed by a model or human participant, while introducing responsibilities concerning its construction, verification, interpretation and revision.

## 9.9. Cognitive offloading and developmental dependence

The distributed-cognition account motivates examining which work becomes externalized and which capabilities remain within the participants.

A service can make a task easier by transforming the environment through which it is performed.

The resulting reduction in internal work can be valuable.

Its developmental consequences nevertheless require investigation.

### 9.9.1. Offloading as transformation of task requirements

Risko and Gilbert's review of cognitive offloading investigates activities through which people alter the information-processing requirements of tasks.

Participants can write information down.

They can establish reminders.

They can reorganize physical representations.

They can employ external devices.

These activities can reduce the cognitive demands of subsequent performance.

The review also identifies relationships among perceived demand, actual demand and decisions to offload.

Participants do not necessarily choose offloading in accordance with its objectively established benefit.

The organization of memory must therefore distinguish the availability of an external support from the adequacy of the policy determining when it is employed.

### 9.9.2. Offloading does not necessarily develop internal memory

An organization can improve performance by employing external representations without increasing the participants' independent capacity to recall the relevant information.

That is not independently a defect.

The purpose of the organization can be successful performance rather than internal memorization.

However, the distinction becomes consequential where the participants subsequently require the internal capability.

The architecture must investigate whether the external support preserves adequate fallback and governing capacities.

### 9.9.3. The cost of erosion depends upon the likelihood of fallback

Consider an organization employing a retained representation rather than reconstructing a result.

Let π denote the probability that a future demand is served by the retained representation.

Let c denote the original reconstruction cost.

Suppose disuse increases reconstruction cost to

c(1 + ε),

where ε ≥ 0 denotes the modeled erosion of the reconstruction route.

The value of maintaining that route depends partly upon how often the organization must return to it.

If the stored representation serves nearly every demand and rarely requires substantive reconstruction, the cost associated with erosion can remain comparatively small.

If the representation serves only a limited and unpredictable fraction of demands, the erosion can become consequential across ordinary operation.

The same loss of independent competence can have different significance under different memory organizations.

### 9.9.4. A more complete erosion calculation

CLAIM-892 develops the preceding relationship within a broader cost model.

Let:

π be the probability that a demand is served by the memory.

σ be the probability that the retained result requires correction because it is stale or inappropriate.

δ be the probability that verification detects that problem.

φ be the share of the reconstruction route required during ordinary verification.

Under the specified model, the cost of reconstruction enters through:

Unserved demands, with probability 1 − π.

Served but stale demands whose inadequacy is detected, with probability πσδ.

Verification work associated with served demands, weighted by πφ.

Holding the remaining model parameters fixed, the derivative of expected per-demand cost with respect to erosion is

∂E[C]/∂ε

\= c[(1 − π) + π(σδ + φ)].

The expression identifies how the value of preserving the reconstruction route depends upon the organization of reuse and checking.

**Proposition 9.3. Under the stipulated fallback-and-verification model, the marginal cost of reconstruction-capacity erosion is determined by the frequency of fallback and the extent to which checking itself requires reconstruction.**

The result is especially important where retained work serves an unpredictable portfolio of inquiries.

The organization can frequently need the very capabilities whose ordinary exercise has been displaced.

### 9.9.5. Erosion can also undermine verification

The preceding derivative holds the detection probability δ fixed.

A more extensive developmental failure can occur where the loss of reconstruction capacity also reduces the ability to recognize stale or inappropriate retained results.

The organization can then become less capable of identifying when it needs to fall back.

The effect introduces an additional relationship between memory, independent evaluation and governing capacity.

The cited cost model does not establish its magnitude.

Nevertheless, the possibility identifies why evaluating memory exclusively through successful retrieval can be inadequate.

An organization can become increasingly reliant upon a retained representation while losing some of the competence required to evaluate its continued appropriateness.

### 9.9.6. Memory should be evaluated relative to the capacities that matter

The preceding argument does not motivate preserving every unaided capability.

An external representation can appropriately replace internal work.

The relevant question concerns which capacities remain necessary for satisfactory provision, correction, revision and effective standing.

Where a capability is required only under rare exceptional circumstances, its maintenance can still be justified.

Where an alternative independent route exists, preserving the original capability can be unnecessary.

The adequate division of work depends upon the organization of the relationship.

## 9.10. Memory has a distribution of costs

The foregoing economic analysis has mostly treated the organization as possessing a common resource accounting.

We must now restore the distinction among participants.

Work can become distributed across time and across organizational boundaries.

An apparent improvement in memory can transfer work from one participant to another.

### 9.10.1. A separating construction

Suppose a service receives requests expressed through an informal language.

Initially, the consumer spends one unit of work describing their circumstances.

The producer spends three units interpreting and processing the request.

The total cost is four units.

The organization introduces a structured form.

The producer's cost falls from three units to one.

The consumer must now spend four units translating their circumstances into the required categories.

The new total cost is five units.

| Participant | Before | After |
| ----------- | ------ | ----- |
| Consumer    | 1      | 4     |
| Producer    | 3      | 1     |
| Total       | 4      | 5     |

The producer's apparent efficiency improves.

The encompassing organization performs more work.

No new activity becomes realizable in the stipulated example.

The transformation has redistributed work rather than saved it.

This is the separating construction established in CLAIM-760.

### 9.10.2. Formalization can transfer interpretive work

A memory architecture can require a consumer to label information according to an existing ontology.

The producer can subsequently retrieve and interpret the information more efficiently.

The relevant formalization work has been transferred to the consumer.

That transfer can be appropriate.

The consumer may possess the distinctions needed to classify the material accurately.

The process can improve the quality of the retained representation.

However, the transfer must become visible in the evaluation.

A reduction in the resources required by the model does not independently establish an improvement in the joint service.

### 9.10.3. The distribution can become normatively significant

Suppose the formalization work is required for a participant to make a justified claim recognizable.

The participant must translate their circumstances into categories established by the institution responsible for evaluating the claim.

The institution becomes more efficient at processing the resulting representations.

However, participants lacking the resources or conceptual apparatus required for the translation can become unable to make their claims effective.

The memory architecture has altered the conditions of standing.

Its adequacy cannot be assessed exclusively through processing cost.

This connects the economic account of memory directly to the normative account developed in Sections 5 and 8.

### 9.10.4. Three independent achievements

The evaluation of organizational memory should preserve three distinctions.

Work can become cheaper within a selected accounting boundary.

Work can become cheaper across the encompassing organization.

A valuable activity can become newly realizable.

These achievements need not occur together.

Moreover, newly realizable activities need not independently expand the effective freedom of every participant.

The normative evaluation must investigate who can employ them, under which authority, and through which conditions of access.

Memory architecture participates in distributing capabilities as well as storing information.

## 9.11. The complete economics of retained work

The preceding constructions motivate a broader cost model.

A serious evaluation of a memory architecture cannot ordinarily be reduced to construction cost and the number of subsequent reads.

Its value can depend upon several interacting relationships.

### 9.11.1. The cost components

Nucleation's CASE-326 develops a common model for evaluating several apparently different forms of retained work.

Its components include:

| Component    | Question                                                               |
| ------------ | ---------------------------------------------------------------------- |
| Construction | What work is required to create the retained structure?                |
| Upkeep       | What resources are required to preserve its availability and adequacy? |
| Coverage     | Which future demands can the structure serve?                          |
| Recognition  | What work identifies the structure as relevant?                        |
| Retrieval    | What work makes the retained object available?                         |
| Verification | What work establishes its continued appropriateness?                   |
| Staleness    | Under which conditions does the retained result become inadequate?     |
| Revision     | What work corrects or replaces the structure?                          |
| Fallback     | What happens when the memory does not serve the demand?                |
| Erosion      | How does reliance affect the alternative route?                        |
| Interference | How does the retained structure affect other inquiries?                |
| Timing       | When must the relevant work become available?                          |
| Distribution | Which participants bear its costs and receive its benefits?            |

These components concern different aspects of the organization.

A particular memory system need not require equally extensive treatment of all of them.

Their significance depends upon the demands it serves.

### 9.11.2. A simplified expected-cost representation

Let π denote the probability that the retained representation serves a demand.

Let ρ denote the recognition and retrieval cost for a served demand.

Let v denote the verification cost.

Let σ denote the probability of a stale or inappropriate retained result.

Let δ denote the probability of detecting the inadequacy.

Let R denote the cost of revising the stored representation.

Let L denote the loss associated with an undetected inappropriate reuse.

Let cε = c(1 + ε) denote the cost of reconstructing through a potentially eroded route.

Let m denote the cost incurred discovering that the memory does not serve a demand.

Under one simplified set of assumptions, the expected variable cost per demand can be represented as

E[Cₘ]

\= π[ρ + v + σδ(cε + R) + σ(1 − δ)L]

- (1 − π)(m + cε).

The total cost over a horizon must additionally include construction, upkeep and any costs imposed upon other activities.

The representation is not intended as a universal cost model.

It identifies several relationships omitted by a simple count of retrievals.

The original CASE-326 model includes further accounting distinctions, including the timing and incidence of costs.

### 9.11.3. The model distinguishes different reasons for retaining work

A representation can be valuable because it has high coverage.

Another can be valuable because it has very low retrieval cost.

Another can be valuable because its construction occurs when resources are abundant and its use occurs under a severe deadline.

Another can be valuable because it supplies a capability unavailable through ordinary reconstruction.

The architecture should not infer one universal retention strategy from the success of any particular mechanism.

Different memory organizations can solve different problems.

### 9.11.4. Three cases

The record compares three illustrative cases.

The first concerns aircraft speed indicators, whose relevant demands are highly predictable and whose value is strongly related to the timing of available work.

The second concerns filed arguments, whose subsequent applicability can be difficult to forecast and whose reuse can require substantive recognition and verification.

The third concerns sorting reusable physical components into bins, where retaining organization can substantially reduce later search.

The cases exhibit different economic structures.

| Case                      | Principal source of value                                            | Important limitation                                         |
| ------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------ |
| Aircraft speed indicators | Makes a required comparison available during constrained operation   | Requires correct configuration and cross-checking            |
| Filed arguments           | Makes prior inquiry available for reuse and targeted reconsideration | Recognition, staleness and verification can remain expensive |
| Sorted components         | Reduces search through acquired physical organization                | The appropriate classification depends upon future use       |

The comparison supplies an account of why apparently similar memory investments can warrant different design choices.

The record's numerical cost comparisons employ illustrative parameter values rather than empirical cost measurements.

Their role is to distinguish mechanisms and identify measurements required for further evaluation.

### 9.11.5. Memory is a service supplied to future activity

The preceding analysis motivates treating the memory organization as a differentiated producer.

It supplies retained representations, recognized relationships and reusable operations to subsequent activities.

Those activities are its consumers.

They make demands upon its organization.

The appropriate form of memory can consequently develop through the same producer–consumer relationships investigated in Part I.

The memory can encounter persistent inadequacies in its ability to serve its consumers.

It can acquire new representational mechanisms.

It can develop specialized retrieval procedures.

It can transform the organization of its stored objects.

Memory is not merely something an intelligent service possesses.

It can itself constitute an organized service whose adequacy develops through use.

## 9.12. Retained specifications as cognitive infrastructure

The theory of inquiry developed in Part I establishes that formulating a question can require substantial work.

A memory architecture can retain not only answers, but also the conditions through which questions become formulable.

This introduces a particularly important kind of stored work.

### 9.12.1. The work required to formulate a question

Consider an inquiry into the stability of a dynamical system.

Before the relevant investigation becomes possible, the participants may need to determine:

Which aspects of the system are to be treated as states.

Which transformations count as perturbations.

Which behavior constitutes stability.

Over which horizon the behavior matters.

Which observations distinguish the candidate regimes.

Which mathematical procedures can investigate them.

Once these distinctions have become established, subsequent inquiries can employ them without reconstructing the complete specification.

The earlier inquiry has produced cognitive infrastructure.

### 9.12.2. A specification can become the condition of subsequent inquiry

CLAIM-470 establishes that inquiry can transform what counts as an answer.

Its findings can become stabilized into specifications, methods and representations.

CLAIM-475 establishes that formulating those specifications is itself resource-bounded work.

The two relationships together identify why retaining an acquired specification can expand the inquiry frontier.

A later question can become inexpensive to formulate because the required distinctions have already been established.

The stored object is not merely the answer to an earlier question.

It participates in making later questions possible.

### 9.12.3. The inquiry frontier

Let M denote the retained organization available to an agent.

Let Πform(M) denote the procedures through which questions can be formulated.

Let

cform(q|M)

denote the least cost of making question q sufficiently determinate to pursue.

Define

Qform(M;B) = {q : cform(q|M) ≤ B}.

An acquired specification can make a question newly formulable:

q ∉ Qform(M;B),

but

q ∈ Qform(M′;B).

The achievement concerns the availability of the question as an actionable object of inquiry.

It does not establish that the question can be answered.

The costs of formulation and investigation remain distinguishable.

### 9.12.4. The expansion can concern the organization of cooperation

A collaborative service can acquire distinctions enabling its participants to express concerns previously difficult to formulate.

For example, a research collaboration can initially employ one undifferentiated notion of evidential support.

It can subsequently distinguish necessary inferential dependence from independent corroboration.

The distinction makes new questions inexpensive to formulate.

Which conclusions require reconsideration if a premise is withdrawn?

Which conclusions merely lose one source of support?

Which findings retain independent grounds?

Which arguments require new justification?

The conceptual acquisition changes the inquiry frontier.

It does not merely improve the answer to an already determinate question.

The memory organization has acquired a representation through which new investigative operations become available.

### 9.12.5. Stored inquiry can have normative significance

The ability to formulate an objection can depend upon possessing the relevant distinctions.

A participant can experience a recurring inadequacy without having an available language through which to identify its generating relationship.

An intelligent service can contribute to developing such a language.

Once retained, the acquired distinction can make subsequent objections easier to formulate and investigate.

The architecture can thereby increase the effectiveness of standing.

The positive normative significance of memory can include reducing the work required for a participant to make a justified concern recognizable.

## 9.13. Three independently developing frontiers

The preceding distinctions motivate separating several dimensions of an intelligent organization's capability.

An organization can become more competent at performing existing tasks while becoming less capable of acquiring new ones.

It can acquire concepts that make previously unavailable questions formulable without improving its immediate productive performance.

A memory architecture should be assessed relative to these different developmental possibilities.

### 9.13.1. The operational frontier

Let

Fop(M;B,ρ)

denote the tasks the organization can realize with probability at least ρ using the operations available under M within budget B.

An acquired representation can expand this frontier by reducing the cost of existing operations.

It can also alter their reliability.

The operational frontier concerns what the organization can presently accomplish.

### 9.13.2. The developmental frontier

Let L denote an acquisition budget.

Let Πlearn(M) denote the available learning and reorganization procedures.

Let the relevant learning interface specify which observations, interventions and information become available.

Define a developmental frontier consisting of tasks for which the organization can acquire sufficient operational capability within the acquisition budget and declared reliability conditions.

The developmental frontier concerns what the organization can become capable of accomplishing.

It depends upon its retained organization, its available learning mechanisms and the information it can obtain.

A memory architecture can influence this frontier by making some acquisitions easier and others more expensive.

### 9.13.3. The inquiry frontier

The inquiry frontier concerns which questions can become adequately formulated and investigated within the available resources.

It is distinct from the collection of tasks whose answers the organization can presently realize.

An acquired vocabulary can make a question formulable before the organization develops the mechanisms required to answer it.

The frontier concerns the organization's capacity to determine what requires further investigation.

### 9.13.4. The frontiers can develop differently

Nucleation develops this distinction in CLAIM-754.

Consider an organization that consolidates a highly efficient procedure for its present activities.

Its operating performance improves.

Alternative organizations of the work can become increasingly expensive to acquire because more of the existing apparatus depends upon the consolidated procedure.

Its operational frontier can expand while its developmental frontier contracts.

Alternatively, an organization can acquire a new vocabulary making a previously obscure class of problems recognizable.

Its inquiry frontier expands even if the immediate productive capabilities remain unchanged.

The distinctions identify why a memory architecture cannot be evaluated exclusively through present retrieval performance.

It also participates in determining which future capabilities become attainable.

## 9.14. Stored work can nucleate additional capabilities

The lifetime value of a retained structure need not arise exclusively from its direct use in productive tasks.

It can also reduce the cost of acquiring other structures.

This introduces a recursive relationship among acquisitions.

### 9.14.1. An acquisition can have indirect value

Suppose a collaboration acquires a method for organizing dependencies among its findings.

The method can produce relatively little immediate benefit.

However, the resulting organization can make it inexpensive to acquire a subsequent capability for identifying which conclusions require reconsideration when new evidence arrives.

The value of the first acquisition includes its contribution to making the second available.

Evaluating the first exclusively through its direct uses can miss that relationship.

### 9.14.2. A worked acquisition construction

CLAIM-756 develops a simple separating case.

Suppose acquiring procedure P costs four units.

Its direct use saves two units.

Its net direct value is therefore

V(P) = 2 − 4 = −2.

Now suppose acquiring procedure Q costs ten units when undertaken independently.

Q saves nine units through its subsequent uses.

Its net direct value is

V(Q) = 9 − 10 = −1.

However, suppose possessing P reduces the acquisition cost of Q from ten units to one.

The combined policy then has value

V(P,Q) = (2 − 4) + (9 − 1)

\= 6.

| Acquisition policy | Net value |
| ------------------ | --------- |
| Acquire neither    | 0         |
| Acquire P alone    | −2        |
| Acquire Q alone    | −1        |
| Acquire P, then Q  | +6        |

A policy evaluating each acquisition independently rejects both.

A policy evaluating their developmental relationships acquires both.

**Proposition 9.4. An acquisition with negative direct value can belong to a superior developmental policy when it sufficiently reduces the cost of subsequent acquisitions.**

The result follows from the stipulated acquisition-cost relationship.

It does not establish that future valuable acquisitions can always be identified in advance.

### 9.14.3. Productive nuclei

The construction gives a precise interpretation to one aspect of nucleation.

A retained structure can become an organizing condition around which additional capabilities become less expensive to acquire.

Its significance need not be exhausted by its immediate function.

It can alter the developmental possibilities of the encompassing organization.

A concept can make further concepts easier to formulate.

A shared representation can make additional coordination mechanisms feasible.

A maintained procedure can supply the basis for more extensive automation.

An explicit distinction between normative roles can make previously unavailable governing mechanisms intelligible.

The acquisition becomes a productive nucleus where its contribution to later development can be established.

### 9.14.4. The memory architecture can exhibit cumulative development

A service can acquire a representation making subsequent inquiries less expensive.

Those inquiries can produce findings that become retained.

The newly retained findings can support further acquisitions.

The organization can thereby develop an increasingly extensive apparatus of inquiry.

The process does not require that every acquired structure immediately produce a favorable direct return.

Its value can arise through the relationships among acquisitions.

However, cumulative development is not guaranteed.

The same process can acquire structures that make alternative development increasingly expensive.

The positive mechanism must consequently be considered together with its complementary failure mode.

## 9.15. Overconsolidation and the cost of changing a memory organization

A memory architecture can improve present performance while making future transformation more difficult.

The preceding account of productive nuclei therefore requires a theory of entrenchment.

### 9.15.1. Consolidation creates dependencies

Suppose an organization introduces a representational distinction.

Subsequent records employ it.

Procedures become organized around it.

Indexes depend upon it.

Participants acquire expectations concerning its meaning.

Additional distinctions are established in relation to it.

The original representation becomes embedded in a network of acquired structures.

Replacing it can require transforming those structures as well.

The cost of amendment can increase through successful use.

### 9.15.2. A formal account of amendment cost

Let G denote a representational grammar.

Let E(G) denote the retained objects and operations organized through it.

Suppose the organization proposes a replacement G′.

The cost of amendment can include:

Cdesign, the cost of developing the new grammar.

Cmigrate, the cost of transforming retained objects.

Cverify, the cost of establishing the adequacy of the transformations.

Ccoordinate, the cost of updating procedures and dependent participants.

Closs, the cost of capabilities that cannot be preserved through the transition.

Write schematically

Camend(G → G′)

\= Cdesign + Cmigrate + Cverify + Ccoordinate + Closs.

The terms need not be independent.

The equation supplies a decomposition of the relevant work rather than a universal additive model.

Its significance is that the cost of changing a classification can depend extensively upon the organization subsequently built around it.

### 9.15.3. Present performance can improve beyond the point of desirable consolidation

Consider a simplified consolidation parameter s ≥ 0.

Suppose present performance increases according to

P(s) = 1 − e⁻ˢ.

Suppose the cost of acquiring a future capability increases according to

A(s) = a + αs,

with α > 0.

Let λ denote the weight assigned to future acquisition cost under the declared evaluation.

Define

V(s) = P(s) − λA(s).

Then

V′(s) = e⁻ˢ − λα,

and

V″(s) = −e⁻ˢ < 0.

Where

0 < λα < 1,

the unique interior optimum is

s\* = ln(1/λα).

For every finite s,

P′(s) = e⁻ˢ > 0.

Present performance therefore continues improving beyond the point at which the stipulated developmental value is maximized.

**Proposition 9.5. Where consolidation improves current performance while sufficiently increasing the cost of future acquisition, the preferred degree of consolidation can precede the point at which current performance ceases improving.**

The construction establishes a possible relationship.

It does not establish that every learning or memory system exhibits the stipulated acquisition-cost dynamics.

### 9.15.4. Overconsolidation as a developmental failure

Nucleation develops the broader hypothesis in CLAIM-758.

The concern is that learning can make acquired capabilities inexpensive to employ while making capabilities outside the earlier task family increasingly expensive to acquire, particularly where the organization is required to preserve its existing competence during the transformation.

The relevant comparison must therefore include the cost of retaining previously acquired capabilities.

An organization should not be credited with inexpensive adaptation if the adaptation simply destroys other valuable capacities.

The stronger empirical claim remains under investigation.

The record identifies related evidence from work on fine-tuning, meta-learning and loss of plasticity, but does not treat every instance of deteriorating adaptation as demonstrating the same mechanism.

### 9.15.5. Organizational memory can exhibit analogous entrenchment

The same developmental question arises outside model training.

A memory system can become increasingly efficient at representing information according to its established grammar.

More operations can become automated within that grammar.

A substantial collection of records can become organized around it.

At the same time, representing a newly important distinction can require more extensive reconstruction.

The architecture can acquire greater competence within its established organization while becoming less capable of transforming that organization.

This is an architectural analogue of the overconsolidation hypothesis.

The analogy supplies a research question rather than a demonstration that the same learning dynamics govern both systems.

### 9.15.6. The asymmetry between adding an entry and changing the grammar

Suppose adding another object under the existing memory schema costs one unit.

Representing the object appropriately requires introducing a new category.

Changing the schema costs fifty units because existing operations depend upon it.

The organization can repeatedly choose to force new objects into the existing categories.

Each individual choice can appear economical.

The accumulation of those choices can make the organization less adequate to the developing activity.

The memory can become increasingly populated while remaining insufficiently expressive.

The relevant developmental obstruction concerns the cost of changing the grammar.

An adequately organized service should preserve affordable routes for reconsidering it where such reconsideration becomes necessary.

## 9.16. Representation determines which distinctions become available

The preceding economic account establishes that memory can affect the resources required for subsequent activities.

We now return to the formal theory of representation.

A memory organization cannot generally preserve every feature of every encountered circumstance in a form equally available to every future inquiry.

It must establish distinctions.

It must organize relationships.

It can merge circumstances treated as equivalent for particular purposes.

The appropriateness of those transformations depends upon the activities subsequently employing them.

### 9.16.1. Representation as selective identification

Let W denote a collection of circumstances.

Let

h: W → Z

denote a representation.

The representation induces an equivalence relation:

w \~h w′ if and only if h(w) = h(w′).

Circumstances belonging to the same equivalence class become indistinguishable through h alone.

The representation preserves differences among classes.

It discards or makes unavailable differences within classes.

The consequences depend upon which distinctions the relevant task requires.

### 9.16.2. Task-relative sufficiency

Suppose a question is represented through

q: W → A.

The representation h preserves all distinctions necessary to recover q exactly if there exists a function

g: Z → A

such that

q = g ∘ h.

Equivalently,

h(w) = h(w′)

implies

q(w) = q(w′).

If the implication fails, no function using only h can recover the answer in every circumstance.

The result identifies the relationship between representation and the question it serves.

A representation adequate to one question need not be adequate to another.

### 9.16.3. Policy-relative sufficiency is weaker than complete factual distinction

A governing process need not always distinguish every circumstance possessing different underlying properties.

The relevant requirement can concern selecting an acceptable action.

As established in Section 8, the process can merge circumstances where a common acceptable action exists.

Consequently, the appropriate representation depends partly upon the policy the organization adopts.

Different acceptable policies can require different distinctions.

The memory architecture is not independently determined by the facts of the world alone.

Its organization also depends upon what participants need to do with those facts.

### 9.16.4. New distinctions can become operative units

The selective identification of circumstances can produce reusable classes.

Suppose a collection of objects differs in ways irrelevant to a declared activity.

The organization treats the objects as interchangeable for that activity.

The resulting class can become a unit available to further operations.

The class can subsequently become a component of more extensive representations.

This is the mechanism investigated in the owner's thesis in CLAIM-762.

Its substantive form requires more than the mathematical existence of a partition.

The organization must employ operations respecting the relevant equivalence and must reuse the resulting classes.

Where an operation F respects the equivalence, it can induce an operation F̄ over the quotient representation:

h ∘ F = F̄ ∘ h.

The organization can then operate upon the class rather than reconstructing distinctions among all of its members.

The class becomes an operative abstraction.

### 9.16.5. The abstraction can become a form of stored work

Once a class has been acquired and made available to subsequent activity, employing the class can replace repeated investigation of its members.

A procedure can act upon a recognized type.

A classification can supply a reusable interpretation.

A concept can make a family of inquiries formulable.

The acquisition of an operative abstraction can therefore participate in reducing the cost of subsequent work.

The relationship remains conditional.

The abstraction must actually support relevant operations and save work under the declared accounting.

Its existence as a category does not independently demonstrate the economic or developmental achievement.

## 9.17. Information availability and effective legibility

A representation can preserve information while failing to make it usable to a resource-bounded observer.

Conversely, transforming a representation can make a distinction usable even while discarding other information.

This is central to the architecture of intelligent memory.

### 9.17.1. A resource-bounded observer

Consider two independent fair binary variables,

X₁ and X₂.

Suppose an observer can read one supplied coordinate but cannot perform the exclusive-or operation.

Compare two representations:

U = (X₁,X₂),

V = X₁ ⊕ X₂.

Consider two questions:

qA = X₁ ⊕ X₂,

qB = X₁.

Under U, the observer can answer qB exactly.

They cannot recover qA through their available operation, and their least error for qA is one-half.

Under V, the observer can answer qA exactly.

However, because X₁ is independent of the exclusive-or of the two fair bits, the observer cannot answer qB with error below one-half.

The results are:

| Representation   | Error on qA | Error on qB |
| ---------------- | ----------- | ----------- |
| Raw pair U       | 0.5         | 0           |
| Derived parity V | 0           | 0.5         |

Neither representation is uniformly superior for the stipulated observer across the two tasks.

This is the construction in CLAIM-455 and CASE-154.

### 9.17.2. More information need not mean greater usable information

The representation V is a deterministic transformation of U.

For an unconstrained observer capable of computing parity, U is at least as informative as V.

The bounded observer cannot realize that advantage.

The representation V performs work in advance that makes the relevant distinction directly available.

It improves effective legibility for one task while eliminating information required for another.

**Proposition 9.6. A transformation that discards information can improve the effective legibility of a declared distinction for a bounded observer while reducing the legibility of another distinction.**

The result does not contradict the data-processing principle.

It concerns the operations and resources actually available to the observer rather than the total information available to an ideal receiver.

### 9.17.3. Representation can reorganize computation

The preceding example supplies a precise connection between representation and stored work.

The parity representation makes the result of an otherwise unavailable computation directly accessible.

The observer need not acquire the operation required to derive it.

The work has become embodied in the representation.

The result can generalize to more extensive representational arrangements.

An indexed relation can make a dependency directly accessible.

A normalized vocabulary can make a comparison inexpensive.

A retained derivation can make an otherwise difficult inference available.

The architecture can consequently transform effective computational capacity through the organization of information.

### 9.17.4. A representation can be adequate for one observer and inadequate for another

The bounded-observer construction also motivates distinguishing the recipients of a representation.

An experienced researcher can possess conceptual structures that make a concise formal description readily intelligible.

A novice can require additional explanatory material.

A language model operating under a limited context can require relationships to be explicitly presented even where a human collaborator can readily reconstruct them.

The appropriate representation can differ across these observers.

Their informational needs depend upon the operations, knowledge and resources they already possess.

The adequacy of a memory architecture cannot be established independently of the agents who must employ it.

## 9.18. Cognitive load and the organization of accessible work

The preceding account has a natural connection to research on cognitive load and expertise.

An acquired schema can make a task easier by changing how its elements become organized.

The relevant advantage can concern the peak resources required during performance rather than total work alone.

### 9.18.1. A peak resource threshold

Recall the distinction established in CLAIM-571.

A task can require a sequence of intermediate configurations.

The resources required at some intermediate step can exceed those required to maintain either endpoint.

Let Γ denote the available solution paths for a task.

Let r(γ,t) denote the instantaneous resources required along a path.

The least peak threshold is

B\* = infγ∈Γ supₜ r(γ,t).

A task can possess a solution while remaining unavailable within a resource budget below B\*.

An acquired representation can alter the available solution paths.

It can make operations available whose peak requirements are lower.

The task can become realizable without increasing the available peak budget.

### 9.18.2. Schemas can change the effective units of work

A participant lacking an acquired schema can need to maintain several interacting elements independently.

A participant possessing the schema can employ an established organization of those elements as a unit.

The schema can thereby transform the operations available to the participant.

Earlier acquisition work becomes embodied in the representation.

The participant can subsequently perform tasks whose unaided organization would require excessive simultaneous resources.

Nucleation develops this interpretation of cognitive load in CLAIM-1360 and CLAIM-1450.

The formal least-peak interpretation remains a proposed integration with cognitive load theory.

It should not be presented as an established identification of every psychological construct in that literature with the mathematical threshold.

### 9.18.3. Expertise can reverse representational advantages

A representation designed to assist a novice can become redundant for an expert.

The expert can already possess the relevant schema.

Processing the additional guidance can impose work without supplying a corresponding capability.

The same representational structure can consequently have different effects on the performance of different participants.

The expertise-reversal literature motivates this distinction.

The architectural implication is not that every novice requires one kind of memory and every expert another.

It is that the usefulness of retained structure depends upon what the participant already possesses and what activity they must perform.

### 9.18.4. The service relationship develops both observers

An individual language-model service can acquire new tools, representations and reasoning procedures.

Its consumer can also acquire new concepts and capabilities through their collaboration.

The representations that were appropriate during the early relationship can become inefficient or inadequate during later stages.

A detailed explanatory scaffold can initially supply important assistance.

Later, the participant can no longer require it.

A distinction initially too specialized to justify formal maintenance can become central to subsequent inquiry.

The appropriate organization of memory must be expected to change as the capacities of its participants develop.

### 9.18.5. Presentation and maintained knowledge are distinct

The preceding account motivates separating the underlying organization of retained information from its presentation to a particular observer.

Several views can be derived from a shared maintained body of work.

One can expose a concise operational summary.

Another can preserve detailed provenance.

Another can support a reader unfamiliar with the underlying concepts.

Another can organize the information around unresolved questions.

The views can differ without requiring independent and potentially divergent copies of every retained object.

This distinction becomes especially valuable where several participants possess different information-processing capacities and different purposes.

## 9.19. Why there is no universally optimal memory schema

We are now equipped to develop one of the central architectural arguments of the manuscript.

An intelligent service operating through a maintained memory organization must establish some structure for the persistence and use of information.

A tempting approach is to seek a sufficiently comprehensive schema that can be specified independently of the particular service relationship and subsequently populated with its information.

Our preceding results identify limitations of that aspiration.

The relevant argument is not that universal storage languages cannot exist.

It concerns the distinction between universal expressibility and an appropriate operational organization of retained work.

### 9.19.1. The difference between expressibility and adequacy

A sufficiently general representational language can express an extensive collection of relationships.

It can represent objects, attributes, events, dependencies and operations.

The existence of such a language does not independently establish which objects should become maintained units.

It does not establish which distinctions should remain immediately available.

It does not establish which relationships should receive explicit operational significance.

It does not establish which procedures should become inexpensive to perform.

It does not establish which information should be discarded, protected or kept available for reconsideration.

These questions concern the organization of memory relative to its consumers and their demands.

A universal syntax can support many different operational schemas.

It does not independently choose among them.

### 9.19.2. A finite-retention construction

Consider a memory architecture required to retain a representation of two independent fair binary variables X₁ and X₂.

Suppose the architecture can retain only one bit.

Consider two possible future demands.

Demand A requires answering X₁ exactly.

Demand B requires answering X₂ exactly.

A representation

MA = X₁

satisfies Demand A.

A representation

MB = X₂

satisfies Demand B.

No one-bit deterministic representation can satisfy both demands exactly across all four possible combinations.

Suppose it could.

Then both X₁ and X₂ would be recoverable from the retained bit.

The original pair would consequently be recoverable from the retained representation.

The representation would require distinguishing all four possible states.

A one-bit representation can distinguish only two.

The supposition is impossible.

**Proposition 9.7. Under a finite retention budget, there can be task families whose individually sufficient memory organizations cannot be jointly realized within that budget.**

The result establishes that the selection of retained distinctions can depend upon which demands the memory is required to serve.

### 9.19.3. Optimal retention can reverse with the workload

Continue with the two-bit construction.

Suppose future inquiries request X₁ with probability p and X₂ with probability 1 − p.

Under MA, the expected error is

RA(p) = (1 − p)/2.

Under MB, the expected error is

RB(p) = p/2.

Therefore,

RA(p) < RB(p)

when

p > 1/2,

and

RB(p) < RA(p)

when

p < 1/2.

Both representations are implementable under the same resource budget.

The preferred one changes with the demand distribution.

The example is deliberately elementary.

It establishes why the adequacy of a memory schema cannot be inferred independently of the workload and evaluative requirements it serves.

### 9.19.4. The problem remains even where information is not discarded

Suppose the architecture retains both X₁ and X₂.

The finite-retention obstruction disappears.

However, the parity example from Section 9.17 establishes that the raw representation can remain inadequate to a resource-bounded observer who cannot perform the required transformation.

The organization can need additional derived representations.

Those representations consume construction, maintenance and retrieval resources.

The appropriate derived organization depends upon the activities that require it.

A lossless archive does not independently establish an optimal operational memory.

It preserves information that subsequent inquiry might employ.

It does not make every potentially useful relationship inexpensive to recognize or realize.

### 9.19.5. Nonunique adequate schemas

The observation-class result from CLAIM-535 supplies a complementary argument.

Even when the task and acceptable actions are fixed, several incomparable representations can support acceptable policies.

There need not be a unique coarsest sufficient representation.

Consequently, the existence of a well-defined task does not always independently determine one privileged organization of its information.

The appropriate choice can depend upon the costs of acquiring the representation, its compatibility with other activities, the available observers and its prospective developmental value.

### 9.19.6. Optimal representations need not form a nested hierarchy

A further result arises from the record's work on information bottlenecks.

Suppose X is uniform over four states and Y is a binary target with

Pr(Y = 1|X = x) = (0,0,1/8,3/8).

Consider deterministic encoders T = f(X) maximizing

I(T;Y) − H(T)/β.

The parameter β determines the relative importance of preserving information about Y and compressing X.

CLAIM-387 examines all fifteen partitions of the four input states.

The optimal partitions include the following regimes, with transition values rounded:

| β regime    | Optimal partition |
| ----------- | ----------------- |
| Below 6.91  | {0,1,2,3}         |
| 6.91–9.26   | {0,1,2}, {3}      |
| 9.26–16.06  | {0,1}, {2,3}      |
| Above 16.06 | {0,1}, {2}, {3}   |

The middle two partitions cross.

In one, state 2 is grouped with states 0 and 1.

In the other, state 2 is grouped with state 3.

Neither partition is a refinement of the other.

The optimal representation at one compression regime therefore need not be obtainable simply by adding distinctions to the optimal representation at another.

**Proposition 9.8. Optimal deterministic representations at different compression regimes need not form a nested family of partitions.**

The result is especially useful because the target distribution remains fixed.

A change in the resource trade-off can be sufficient to motivate a reorganization of the representation.

The architecture can need to revise its classifications rather than merely make an existing classification more detailed.

### 9.19.7. What the no-universal-schema argument establishes

The preceding results establish several distinct limitations.

Under finite retention budgets, different tasks can require incompatible selections of retained information.

Under computational constraints, information-preserving representations can differ in effective legibility.

Even for fixed acceptable-action sets, there need not be a unique coarsest sufficient representation.

Under changing compression trade-offs, preferred representations need not be nested.

Together, these results supply grounds for rejecting the assumption that one substantive memory organization can be presumed optimal independently of the demands, observers and resources it serves.

They do not establish that no general-purpose architecture can support diverse memory organizations.

They do not establish that shared standards are undesirable.

They do not establish that every user requires an entirely idiosyncratic data model.

They establish why the appropriateness of the operative schema must remain an object of inquiry.

### 9.19.8. A universal apparatus can support particular grammars

The preceding distinction permits a constructive alternative.

A general-purpose memory apparatus can supply mechanisms for:

Defining retained objects.

Representing relationships.

Maintaining identity.

Organizing access.

Checking declared constraints.

Transforming representations.

Recording the provenance of amendments.

Different service relationships can employ those mechanisms to develop different substantive grammars.

The generality can reside in the apparatus's capacity to support appropriately governed development rather than in the universality of one fixed ontology.

This is a different architectural ambition.

It concerns developing reusable means for organizing memory without independently determining the complete substantive organization every memory must acquire.

## 9.20. The inadequacy of another person's ontology

The preceding formal results establish why memory organization depends upon the activities it serves.

We now apply that conclusion to the steering of an individual intelligent service.

Suppose a service acquires a memory schema developed through another person's activities.

The schema may be highly sophisticated.

It may embody extensive work.

It may have performed exceptionally well within the relationship through which it developed.

Its effectiveness there does not independently establish its adequacy within a new relationship.

### 9.20.1. Ontologies embody previous demands

A memory schema distinguishes which kinds of object are worth maintaining.

It determines which relationships can be represented explicitly.

It establishes the operations available over those objects and relationships.

It determines which changes require substantive amendment.

The schema therefore embodies judgments concerning what matters to the activities that motivated its development.

These judgments can be reasonable within those activities.

They can remain incomplete or inappropriate elsewhere.

A software-development collaboration can require distinctions concerning requirements, implementations, tests, defects and releases.

A theoretical research collaboration can require distinctions concerning definitions, propositions, evidence, objections and unresolved questions.

A personal planning collaboration can require distinctions concerning commitments, preferences, circumstances, obligations and available alternatives.

The distinctions overlap.

They need not coincide.

### 9.20.2. The origin of a schema does not determine its generality

A schema developed in one relationship can identify abstractions useful in others.

A mechanism developed for organizing software requirements can also prove useful for organizing research commitments.

A dependency-tracking mechanism can serve several kinds of inquiry.

A maintained distinction between identity and changing status can support many activities.

The relevant generality must nevertheless be established through the new uses.

The fact that a representation originated in another domain is not independently an objection to employing it.

The difficulty arises when its prior success substitutes for investigating its adequacy to the new relationship.

### 9.20.3. Imported grammars can make relevant distinctions expensive

Suppose a service's existing memory distinguishes only facts, preferences and tasks.

A user develops an intellectual collaboration in which it becomes essential to distinguish:

A proposition the user endorses.

A proposition the user wishes to investigate.

A hypothesis proposed by the assistant.

A hypothetical assumption adopted for a derivation.

A previously endorsed proposition subsequently rejected.

A proposition retained because another argument depends upon its historical identity.

The imported grammar can force several of these relationships into the same category.

The resulting memory can remain populated with accurate text while losing distinctions necessary for the collaboration.

Alternatively, the service can retain the distinctions informally inside unstructured text.

The information remains present, but the operations required to employ it can become substantially more expensive.

The mismatch concerns the organization of retained work.

### 9.20.4. A representational mismatch can become a normative mismatch

Suppose the user introduces a proposition for investigation.

The service records it as an endorsed belief.

Subsequent interactions employ the retained proposition as evidence of the user's established commitments.

The service begins interpreting future requests through that representation.

The user must repeatedly correct the resulting interpretation.

The system has not merely failed to remember the proposition accurately.

It has misrepresented the normative or epistemic relationship the user possesses to it.

The distinction matters because the service's retained representation participates in determining which activities become appropriate.

An architecture that cannot distinguish speculation from endorsement can undermine the user's authority over their own commitments.

### 9.20.5. Memory can impose the provider's categories upon the consumer

Consider a user whose purposes do not fit the service's pre-established categories.

The service requires the user to express those purposes through its existing grammar.

The user adapts their requests.

They become increasingly skilled at translating their activities into the supported categories.

The collaboration can appear to improve because the user's requests become easier for the service to process.

However, some of the improvement can arise through the user's adaptation to the service rather than the service's development in response to the user.

The distinction resembles the earlier analysis of work displacement.

The architecture can transfer the work of resolving representational incompatibility to the participant whose requirements it is supposed to serve.

It can also make requirements outside its grammar increasingly difficult to express.

### 9.20.6. The service should be capable of learning what its memory needs to represent

The appropriate response is not necessarily to replace every imported category.

Existing structures can embody valuable work.

The service can begin with useful defaults.

It can employ conventions established through broader experience.

It can benefit from shared standards and interoperable representations.

However, the apparatus should retain the capacity to investigate whether those structures remain appropriate.

Repeated representational difficulties can supply evidence of a persistent obstruction.

The service can propose a new distinction.

It can identify previously conflated relationships.

It can investigate how the proposed representation would affect existing operations.

It can assist in transforming the retained organization under appropriate authority.

The development of memory becomes an inquiry conducted within the service relationship.

This is the principal architectural consequence of the argument.

## 9.21. Memory structure should develop with the service relationship

The inadequacy of a fixed imported ontology is not exhausted by differences among users.

The same user's requirements can develop substantially over time.

The memory architecture must be capable of responding to that development.

### 9.21.1. The service transforms the user's realizable activities

An intelligent assistant can help a person acquire a new capability.

That capability can make additional activities possible.

The person can subsequently develop purposes that were not part of the original service relationship.

The memory architecture can encounter demands that did not previously exist.

Its initial adequacy does not establish its continued adequacy.

The service's success can itself generate reasons for transforming its memory.

### 9.21.2. New capabilities can require new governing distinctions

Consider a service initially restricted to supplying information.

Its memory can appropriately focus upon questions, answers and the user's interests.

The service subsequently acquires the capability to execute external operations.

The relationship now requires distinctions concerning:

Proposals and authorizations.

Execution and verification.

Permitted resources.

Conditions requiring additional consultation.

Reversibility and corrective responsibility.

The same user can require a different organization of memory because the capabilities of the service have changed.

The new distinctions are not merely preferences concerning information storage.

They participate in governing the enlarged activity.

### 9.21.3. New dependencies can require new memory

Suppose a user gradually organizes a substantial project around a service.

The service becomes important to the maintenance of the project's history, reasoning and coordination.

The organization can now require retaining information concerning reconstruction, transfer, unresolved commitments and the provenance of decisions.

These requirements can be relatively unimportant during an isolated interaction.

They become consequential through accumulated dependence.

The architecture must investigate which retained structures are necessary to keep the developing relationship governable.

### 9.21.4. Some demands become discoverable only through provision

A person may not initially know which distinctions their collaboration requires.

They can discover them through difficulties encountered during the activity.

A particular kind of misunderstanding can recur.

An important relationship can repeatedly require expensive reconstruction.

A previously retained category can become inadequate.

The organization can learn what its memory needs to represent by investigating these failures.

This is not simply the process of eliciting a previously complete but unexpressed specification.

The specification itself can develop through cooperation.

The account follows the reflexive conception of inquiry established in CLAIM-470.

### 9.21.5. The memory problem is endogenous

Let Oₜ denote the organization of the service relationship at time t.

Let Dₜ denote its portfolio of demands.

Let Gₜ denote its representational grammar.

Let Mₜ denote the information and work retained through that grammar.

The organization employs the memory in subsequent activity.

Its realizations can transform the relationship:

Oₜ₊₁ = Φ(Oₜ,Mₜ,aₜ,wₜ).

The resulting relationship can develop new demands:

Dₜ₊₁ = Ψ(Dₜ,Oₜ₊₁).

The requirements of the memory grammar can consequently change.

A previously appropriate grammar Gₜ can become inadequate for Dₜ₊₁.

The memory organization is therefore part of the mechanism producing the future demands against which it will be evaluated.

A permanently fixed optimization problem over an independently given workload does not exhaust the developmental phenomenon.

### 9.21.6. The relationship can learn how to remember

The organization can develop more than the contents of its memory.

It can develop the procedures through which it decides what should become persistent.

It can develop more appropriate units of representation.

It can acquire new retrieval and verification operations.

It can change the conditions under which a retained object becomes operative.

It can improve its ability to identify representational inadequacies.

The collaboration can thereby acquire a capacity for learning how to organize its own memory.

This constitutes a more extensive developmental achievement than accumulating a larger collection of stored information.

## 9.22. Formalization should be incremental and governable

The preceding argument does not establish that the memory of an intelligent service should remain permanently informal.

Formal representation can make important operations possible.

The question concerns when distinctions become formalized, which work that formalization supports, and how its inadequacies can become corrected.

### 9.22.1. Premature formalization

Shipman and Marshall's study of formal representations in interactive systems identifies difficulties arising when intellectual work must be expressed through a pre-established formal structure.

Participants can be required to categorize information before adequately understanding the activity.

They can possess tacit distinctions difficult to express in the available formal language.

The representation can fit one person's organization of the work while remaining inappropriate to another's.

The resulting formal structure can reflect the requirements of the software rather than those of its users.

The authors motivate approaches supporting incremental formalization and restructuring as tasks become better understood.

This literature supplies an important intellectual precedent for the present argument.

### 9.22.2. Formalization can be a result of inquiry

An organization can begin with relatively unstructured material.

Through subsequent inquiry, it can identify recurring relationships.

It can distinguish which aspects require durable representation.

It can establish which operations would become less expensive if the distinctions were maintained explicitly.

Formalization can then embody the work of discovering the relevant organization.

The schema need not be completely specified before the activity begins.

It can develop as a consequence of the activity.

### 9.22.3. Not every distinction warrants formal maintenance

A distinction can be relevant to one interaction without justifying a persistent representational commitment.

Its future applicability can remain uncertain.

Maintaining it explicitly can impose costs upon other activities.

The memory architecture should preserve a means of allowing transient distinctions to remain transient.

It should distinguish experimental classifications from established classifications.

It should permit provisional organization where the adequacy of a new category remains uncertain.

This is especially important in intellectual service provision, where conceptual development can involve considering and subsequently rejecting alternative framings.

### 9.22.4. Formalization should respond to demonstrated representational work

A category can warrant maintenance where it supports a useful recurring operation.

A relation can warrant explicit representation where failing to distinguish it creates recurring mistakes.

A governing distinction can warrant persistence where its loss undermines effective standing.

A retrieval structure can warrant development where it makes otherwise expensive inquiries attainable.

The reasons for formalization can differ.

The architecture should preserve the provenance of those reasons.

Otherwise, the inherited grammar can become difficult to reconsider because the organization no longer understands which work its distinctions were intended to perform.

### 9.22.5. The distinction between vocabulary and grammar

Adding another term to a vocabulary can improve representation within an existing grammar.

A more extensive transformation can require changing the kinds of relationship the architecture permits.

For example, a service can initially permit statements to be labeled true, false or uncertain.

A later inquiry can require distinguishing a proposition's truth status from its authorization for use as an operative assumption.

The inadequacy concerns more than the absence of one label.

It concerns the relationships through which statements become consequential.

An amendable memory architecture should therefore support both the development of its vocabulary and appropriate transformations of its grammar.

## 9.23. The retention of unresolved obstructions

An intelligent memory architecture should not retain only successful realizations.

Some of its most valuable contents can concern activities that remain unrealizable.

The developmental theory supplies a reason for preserving these objects.

Persistent obstructions can become organizing centers of subsequent inquiry.

### 9.23.1. A failed realization can supply reusable work

Suppose a collaboration attempts to satisfy several requirements together.

It investigates several candidate realizations.

Each proves inadequate.

The inquiry can nevertheless establish useful information.

It can identify which requirements conflict under the existing mechanism.

It can eliminate candidate explanations.

It can determine which resource constraints are consequential.

It can discover conditions under which a proposed intervention fails.

It can identify distinctions required for more extensive inquiry.

The absence of a successful realization does not imply the absence of valuable acquired work.

### 9.23.2. Retaining the obstruction rather than only its manifestations

Consider a service repeatedly encountering the same class of representational failure.

The individual episodes can be retained as incidents.

However, the organization can acquire a more useful memory by identifying the persistent obstruction generating them.

The obstruction can become a maintained object of inquiry.

Subsequent episodes can become evidence concerning it.

New interventions can be evaluated relative to its declared conditions of resolution.

The organization need not treat each manifestation as a completely new problem.

This applies the account of individuation developed in Part I.

The retained object concerns a generating relationship rather than merely a collection of similar observations.

### 9.23.3. What the memory of an obstruction can preserve

An adequately organized record of an unresolved obstruction can include:

The requirements that remain unrealizable.

The relevant resource and temporal conditions.

The manifestations observed so far.

The candidate generating relationships.

The evidence supporting and opposing those candidates.

The interventions already attempted.

The assumptions remaining uncertain.

The criteria through which a resolution would become established.

The outstanding normative questions concerning its treatment.

The identity of the obstruction need not imply that its interpretation remains fixed.

The organization can retain its investigative history while revising its account of what generates it.

### 9.23.4. An unresolved obstruction can guide developmental investment

Suppose the organization repeatedly encounters failures associated with one retained obstruction.

The cumulative evidence can justify acquiring a new capability.

A specialized coordination mechanism can become worthwhile.

A new representational distinction can become necessary.

A new assurance procedure can become appropriate.

A previously underdeveloped corrective route can warrant additional resources.

The memory of the obstruction can therefore organize the development of the service.

It makes visible a pattern of demands whose treatment would otherwise remain fragmented across interactions.

### 9.23.5. The disappearance of manifestations is not proof of resolution

An obstruction can cease producing observable failures for several reasons.

The generating relationship can have been transformed.

The relevant activity can have ceased.

A participant can have stopped expressing the demand.

The organization can have changed its representation of the failure.

The resulting absence of manifestations does not independently identify the mechanism.

The memory architecture should preserve the original resolution conditions.

It should distinguish solving the obstruction from making its manifestations less visible.

This extends the fixed-reference principle of CLAIM-361 to the organization of developmental memory.

### 9.23.6. Remembering what remains impossible is a productive capability

A service can benefit from knowing that a particular family of requirements has not yet been made jointly realizable.

The retained obstruction can prevent repeated expenditure on already defeated approaches.

It can guide the search for new mechanisms.

It can preserve unresolved normative claims that would otherwise disappear from the organization's ordinary activity.

It can make subsequent evidence recognizable as relevant.

A memory system concerned exclusively with successful outcomes can lose these contributions.

The architecture should consequently preserve appropriately organized representations of unresolved work.

## 9.24. Memory of conclusions and memory of justification

The preceding account establishes the importance of retaining the organization of inquiry.

We now distinguish preserving conclusions from preserving their justificatory relationships.

The distinction is central to the governability of retained work.

### 9.24.1. A conclusion can remain accessible while its grounds disappear

Suppose an organization investigates a proposition H.

It concludes that H is adequately supported.

The conclusion becomes retained.

Subsequent inquiries employ H.

Later, new evidence undermines one of the original premises.

If the organization retains only H, it may need to reconstruct the entire earlier inquiry to determine whether the new evidence matters.

Alternatively, it can continue using H without recognizing that reconsideration is required.

The conclusion has persisted.

The organization of its justification has not.

### 9.24.2. Justificatory retention can support targeted reconsideration

Suppose the organization retains the sources, assumptions and inferential relationships supporting H.

When a premise becomes challenged, the organization can identify the conclusions whose standing may be affected.

It can focus investigative work upon the relevant dependencies.

It need not reconstruct every unrelated conclusion.

The stored justificatory organization can thereby reduce the cost of appropriate revision.

CLAIM-295 distinguishes several potential forms of value.

The retained justification can preserve information omitted by a narrower state representation.

It can make relevant relationships less expensive to investigate even where the underlying information has not changed.

It can supply option value by making future inquiries possible that were not part of the original task.

The forms of value should not automatically be added together without examining their relationships.

### 9.24.3. Dependency topology does not determine rational revision

The value of dependency-aware memory has an important limitation.

Suppose two independent pieces of evidence E₁ and E₂ support hypothesis H.

Consider two worlds possessing the same unweighted support graph:

E₁ → H ← E₂.

Let the prior odds of H be one to one.

In both worlds, let the Bayes factor supplied by E₁ be ten.

Let the Bayes factor supplied by E₂ be twenty in World A and 1.1 in World B.

Under conditional independence, the initial posterior odds are:

World A:

1 × 10 × 20 = 200:1.

World B:

1 × 10 × 1.1 = 11:1.

Now suppose E₁ is discounted entirely.

The remaining odds become:

World A:

20:1.

World B:

1.1:1.

The support topology and the fact of discounting E₁ are identical.

The appropriate revised assessment differs.

**Proposition 9.9. The unweighted topology of justificatory relationships does not generally determine how belief should be revised when evidence or assumptions change.**

This is the construction established in CLAIM-293.

### 9.24.4. The architecture should distinguish reconsideration from withdrawal

A dependency-aware memory can identify which objects require renewed investigation when a supporting premise changes.

It does not independently establish that every downstream conclusion should be rejected.

A conclusion can possess an alternative justification.

A changed premise can affect one interpretation but not another.

A piece of evidence can supply corroboration without constituting a necessary ground.

The architecture should distinguish a notification that reconsideration is warranted from a substantive judgment concerning the result of that reconsideration.

This distinction prevents the automated propagation of unwarranted epistemic consequences.

### 9.24.5. A richer representation can support more extensive inference

The preceding result does not establish a general impossibility of automated belief revision.

A representation can include likelihoods, dependence models, logical relations, assumptions and explicit revision procedures.

Under appropriate conditions, it can support substantial automated inference.

Truth-maintenance systems and formal belief-revision frameworks investigate such mechanisms.

Their adequacy depends upon the assumptions and semantics of the declared representation.

Our concern is that retaining some justificatory relationships should not be mistaken for retaining a complete model of rational revision.

An intelligent service must distinguish what its memory makes computable from what still requires substantive judgment.

## 9.25. Identity, standing and historical continuity

A developing memory organization must preserve relationships through change.

An object can retain its identity while its properties, interpretation or standing become revised.

The architecture should preserve this distinction where subsequent activity depends upon its history.

### 9.25.1. The identity of a retained object

Suppose a research collaboration maintains a particular hypothesis.

The hypothesis is initially proposed.

Subsequent investigation supplies support.

The collaboration adopts it provisionally.

Later evidence undermines it.

The hypothesis becomes superseded.

The organization can benefit from retaining the identity of the object throughout these transformations.

Other findings can refer to its earlier role.

The record can preserve the reasons it was adopted and subsequently reconsidered.

Its historical significance does not disappear when its current standing changes.

### 9.25.2. Standing is not an immutable property of identity

The persistence of a retained object does not independently establish that it remains authoritative.

An earlier conclusion can remain present while no longer being available as a justified premise.

An earlier permission can remain recorded while no longer authorizing execution.

An earlier preference can remain part of the history of a relationship without governing its present activity.

The architecture must distinguish the continued existence of a representation from the continued significance of the relationship it represents.

This is particularly important for individual LLM memory.

A system can preserve an earlier expression of preference without treating that expression as permanently authoritative.

### 9.25.3. Historical continuity supports accountability

Suppose a service performs an operation under an authorization subsequently withdrawn.

Understanding the earlier operation can require retaining the authorization that governed it at the time.

Replacing the record of the earlier authorization with its current status can erase information necessary to evaluate the historical activity.

Conversely, preserving the earlier authorization without distinguishing its expiration can permit inappropriate future use.

The architecture should preserve both historical identity and operative status where the governing purpose requires them.

### 9.25.4. Supersession is a different transformation from deletion

Deleting a retained object can eliminate access to its history.

Superseding it can preserve that history while establishing that a different object or interpretation should govern subsequent activity.

The latter can be valuable where other retained structures depend upon the original object's identity.

The architecture can consequently support transformation without requiring every earlier relationship to become unintelligible.

However, supersession must become operationally effective.

A retained object labeled superseded can continue influencing activity if retrieval and evaluation mechanisms ignore the distinction.

The status label must participate in the organization of subsequent use.

### 9.25.5. Historical preservation has legitimate limits

The preceding argument does not establish an unrestricted obligation to retain every historical object indefinitely.

Privacy, confidentiality, security and other independently justified requirements can require deletion or restricted access.

A person can possess authority to withdraw information from a service.

An organization can have obligations to avoid maintaining unnecessary personal information.

The memory architecture must govern retention, access and removal through the relevant normative relationships.

Historical continuity is valuable where it serves justified purposes.

It does not independently override every competing requirement.

## 9.26. Descriptive, procedural and operative memory

We can now differentiate several forms of retained work relevant to the governance of intelligent services.

The distinction concerns what the memory does within the organization.

### 9.26.1. Descriptive memory

Descriptive memory retains information concerning circumstances, findings and earlier activities.

It can record what occurred.

It can preserve what participants believed.

It can make evidence available.

It can describe governing relationships.

Its principal contribution concerns the legibility of retained information.

### 9.26.2. Procedural memory

Procedural memory retains methods through which an activity can become realizable.

It can include instructions, investigative methods, coordination procedures and corrective processes.

It can preserve relationships among operations.

Its principal contribution concerns the availability of reusable ways of performing work.

### 9.26.3. Operative memory

Operative memory concerns retained structures that participate directly in organizing subsequent activity.

A maintained permission can constrain execution.

An active dependency relation can initiate reconsideration when a relevant premise changes.

An established validation rule can detect a particular inconsistency.

A retained classification can determine which procedure is invoked.

Its principal contribution concerns the embodiment of earlier organizational work within the conditions of subsequent operations.

### 9.26.4. The distinction concerns function rather than storage format

The same textual representation can perform different roles.

A document can describe a procedure without any subsequent process employing it.

The document can supply instructions that participants manually execute.

It can also become an operative specification interpreted by an enforcing mechanism.

The underlying text can remain substantially unchanged.

Its relationship to subsequent activity differs.

The distinction is therefore organizational rather than merely syntactic.

### 9.26.5. A worked governance example

Consider an organization that has established a rule:

A consequential operation requires authorization from participant A.

The rule can be maintained descriptively in a document.

A reader can become informed of the governing relationship.

The organization can maintain a procedure specifying how authorization is obtained and checked.

A participant can execute the procedure.

The organization can additionally maintain an enforcing mechanism preventing the operation from proceeding without the relevant authorization.

The governing work has now become operative within the execution environment.

The three representations differ in what they make realizable.

The descriptive record can support accountability.

The procedural specification can support coordinated activity.

The operative mechanism can preserve the constraint even where the executing process fails to invoke the procedure appropriately.

None independently establishes the legitimacy of the original rule.

The distinction concerns the organization through which the rule becomes consequential.

### 9.26.6. Memory should preserve the relationships among its forms

An operative rule can benefit from descriptive information concerning its purpose and provenance.

A procedure can benefit from retained evidence concerning its validation.

A historical record can support the investigation of whether an existing rule should be revised.

The forms of memory can therefore supply complementary services.

An architecture preserving only operative constraints can make their revision difficult because the reasons for them have disappeared.

An architecture preserving only descriptive information can require repeatedly reconstructing the mechanisms through which governing requirements become effective.

The positive organization of memory concerns their appropriate coordination.

## 9.27. Governed memory as retained normative work

The preceding distinctions permit a more precise account of memory's role in alignment.

A developing service accumulates work concerning not only its productive activities but also the conditions under which those activities become appropriate.

The governing work can itself become retained.

### 9.27.1. What governing memory can preserve

An intelligent service can maintain representations of:

Purposes it has been authorized to serve.

Requirements it is expected to satisfy.

The provenance and scope of permissions.

Responsibilities concerning independently significant claims.

The circumstances requiring further authorization.

Previously identified inadequacies.

The procedures available for correction.

The grounds of legitimate amendments.

These structures can reduce the resources required to govern subsequent activity.

Their adequacy depends upon whether they preserve the relevant distinctions and remain appropriately connected to practical authority.

### 9.27.2. Remembering an instruction is not remembering its authority

Suppose a user previously asks a service to perform an operation.

The request becomes retained.

The service subsequently encounters a related opportunity.

Whether the earlier request authorizes the new operation can depend upon its scope, duration and circumstances.

A memory recording only the content of the request may not preserve those conditions.

The service can accurately retrieve the instruction while incorrectly extending its authority.

An adequate governing memory should distinguish historical requests from maintained commitments and active permissions.

The distinction cannot be inferred exclusively from semantic similarity between the earlier and later tasks.

### 9.27.3. The memory of a preference is not the authority to perpetuate it

A user can express a preference during a particular activity.

The service can retain it.

The preference can be provisional.

It can concern a narrow domain.

It can subsequently become revised.

The service should not automatically transform the observation into a permanent governing constraint upon the user's future activities.

The memory architecture must preserve opportunities for clarification and reconsideration where the distinction matters.

Otherwise, the service can participate in stabilizing an interpretation of the user that becomes increasingly difficult for the user to correct.

### 9.27.4. Memory can make standing more effective

A participant can acquire substantial benefits from a memory organization that preserves the normative relationships relevant to their activities.

They need not repeatedly reconstruct the grounds of previously established commitments.

They can identify which actions were authorized.

They can investigate discrepancies between an agreed specification and a delivered realization.

They can recover the history of an unresolved objection.

They can identify which governing conditions require reconsideration.

The organization reduces the work required to exercise appropriate authority.

This is a positive alignment achievement.

The service contributes to the effectiveness of standing through the organization of retained work.

### 9.27.5. Memory can also become an instrument of inappropriate authority

The same mechanisms can have different consequences under an inadequate governing arrangement.

The service can retain classifications of the user that the user cannot meaningfully contest.

It can interpret ambiguous statements according to an opaque accumulated profile.

It can treat its own earlier inferences as established commitments.

It can preserve obsolete permissions.

It can restrict the alternatives made available to the user through its organization of relevance.

The service can become increasingly effective at acting upon its representation of the user while becoming less answerable to the user.

The pathology concerns the organization of memory's authority.

It cannot be corrected solely by increasing retention or predictive accuracy.

## 9.28. Memory and the maintenance of independent perspective

A persistent representational organization can support coordination among participants without requiring them to adopt identical interpretations.

This possibility is central to intellectual service provision.

### 9.28.1. A shared record need not represent a shared belief

Consider a research collaboration containing several participants.

They investigate a common question.

They maintain alternative hypotheses.

They disagree concerning the interpretation of particular evidence.

A shared memory can preserve their disagreements.

It can record which grounds each interpretation possesses.

It can identify the consequences of adopting different assumptions.

The memory can make their cooperation more effective without forcing their beliefs to converge.

The distinction matters because intellectual cooperation often benefits from preserving independent perspectives.

### 9.28.2. Synchronization and convergence

A memory architecture can help participants become synchronized concerning the state of an investigation.

They can agree about which questions remain open.

They can recognize which propositions are under dispute.

They can identify the evidence relevant to those disputes.

They can coordinate subsequent investigative work.

None of these achievements requires agreement concerning every substantive judgment.

Synchronization of the maintained record can support a plurality of interpretations.

The condition is that the grammar must be capable of representing the differences and their respective standing.

### 9.28.3. A common grammar can constrain permissible disagreement

A shared record necessarily determines some conditions under which differences become expressible.

If it cannot represent competing interpretations without assigning one a privileged status, it can undermine the independence it is intended to support.

If all objections must be expressed through the categories of one prevailing theory, important alternatives can become difficult to formulate.

The architecture should therefore distinguish maintaining a shared organization of inquiry from requiring agreement within a fixed perspective.

### 9.28.4. Alternative representations can remain useful

Several representations of the same object can support different inquiries.

One can emphasize its productive function.

Another can emphasize its dependencies.

Another can emphasize its governing significance.

Another can identify the conditions under which its current interpretation fails.

The appropriate memory organization need not collapse these representations into one privileged description.

It can preserve relationships among them while maintaining the distinctions required by their different purposes.

The adequacy of the arrangement depends upon the costs of maintaining those alternatives and the work they enable.

## 9.29. Memory as an organization of future inquiry

The preceding argument supplies a more extensive conception of memory.

Memory does not simply determine what an organization can recall.

It participates in determining what it can subsequently investigate.

The organization of retained information establishes which distinctions are readily available.

Its procedures establish which operations are inexpensive.

Its dependencies establish which relationships can become objects of targeted reconsideration.

Its classifications establish which apparent similarities and differences become salient.

Its governing records establish which activities can become authorized.

The memory architecture shapes the inquiry frontier of the service.

### 9.29.1. The organization can make particular questions systematically easier

A memory organized around chronological interactions can make it inexpensive to investigate what occurred during a particular period.

A memory organized around entities can make it inexpensive to recover information concerning a particular person or project.

A memory organized around commitments can make it inexpensive to investigate which obligations remain outstanding.

A memory organized around justificatory relationships can make it inexpensive to investigate which findings depend upon a challenged premise.

A memory organized around persistent obstructions can make it inexpensive to resume a developmental inquiry.

The appropriate organization depends upon the activities the service supports.

The alternatives need not be mutually exclusive.

Their joint maintenance can require additional resources.

### 9.29.2. The organization can also make particular questions harder

A schema emphasizing completed tasks can make unresolved ambiguities difficult to locate.

A schema emphasizing stable preferences can make preference development difficult to represent.

A schema emphasizing established conclusions can obscure the history of defeated alternatives.

A schema emphasizing an individual's behavior can omit the institutional relationships producing it.

A schema emphasizing technical feasibility can fail to preserve distinctions concerning legitimate authorization.

The memory can therefore expand some portions of the inquiry frontier while contracting others.

Its development should be evaluated through the structure of those changes.

### 9.29.3. A memory architecture can become the object of inquiry

Suppose a recurring question remains expensive to formulate because the existing memory does not preserve the relevant relationship.

The organization can investigate why that relationship is unavailable.

It can determine whether the omission reflects an appropriate boundary, an insufficient vocabulary, an inadequate retrieval mechanism or an obsolete schema.

It can formulate an alternative representation.

The memory apparatus becomes the object of reflexive inquiry.

This is the point at which the architecture requires more than persistent storage and ordinary updating.

It requires a capacity for appropriately governed transformation of the conditions of inquiry.

## 9.30. The requirements of amendable memory

The preceding argument motivates an architecture capable of modifying its own substantive organization.

The requirements concern the relationships necessary for such modification to become both useful and legitimate.

### 9.30.1. Recognize representational inadequacy

The organization must be capable of identifying when a consequential distinction cannot be adequately expressed.

A failed representation should not automatically be interpreted as evidence that the underlying requirement is irrelevant.

The failure can concern the grammar.

The architecture can provide ways of retaining anomalies, provisional distinctions and requests for representational revision.

### 9.30.2. Investigate alternative representations

The organization can compare candidate schemas.

It can identify which operations each makes available.

It can investigate which distinctions would become unavailable.

It can estimate the resources required for construction and maintenance.

It can examine the consequences for existing records and capabilities.

The choice among representations should be evaluated relative to the activities and normative relationships they serve.

### 9.30.3. Preserve historical relationships through transformation

Changing a schema can require migrating retained objects.

The architecture should preserve their relevant identities and histories where justified.

It should make changes in interpretation distinguishable from changes in underlying evidence.

It should identify which existing operations or conclusions require reconsideration.

A successful migration should not be assessed exclusively through whether every old object can be expressed syntactically in the new schema.

Its adequacy concerns the relationships that must remain available.

### 9.30.4. Establish authority over amendment

Different transformations can require different forms of authorization.

A service can appropriately organize its own temporary working representations.

It can propose changes to an established user-specific ontology.

It can acquire limited authority to enact low-consequence revisions.

Changes affecting protected information, active permissions or established governing commitments can require further authorization.

The ability to discover an appropriate representational improvement does not independently establish authority to enact it.

### 9.30.5. Maintain the revised organization

A successful schema amendment does not independently establish that the new representational capability remains effective.

Subsequent retrieval and validation procedures must employ the new distinctions.

Existing records may require revision.

Participants may require new conventions.

The organization must preserve the resources required to maintain the resulting capability.

The distinction between an amendment, an executable procedure and a maintained organizational capacity applies to memory development itself.

## 9.31. Architectural invariants and evolving substantive grammar

The argument against a universally optimal substantive schema does not imply that every aspect of a memory architecture should remain equally mutable.

A developing service can benefit from a relatively persistent collection of organizing mechanisms.

These can support the transformation of more particular representations.

### 9.31.1. Stable mechanisms can enable substantive flexibility

Consider an apparatus maintaining stable identifiers for retained objects.

Its substantive classifications can change.

The identifiers can preserve relevant relationships across those transformations.

A versioning mechanism can preserve the provenance of revisions.

A configurable validation mechanism can support different local requirements.

An access-control mechanism can maintain permissions as the represented information develops.

These relatively persistent facilities can make substantive amendment less expensive.

The architecture can acquire flexibility through selectively maintained constraints.

### 9.31.2. The generality can reside at a different level

We should distinguish a general architecture for representing objects and relationships from a particular grammar specifying which objects and relationships are significant.

The former can provide mechanisms supporting the latter's development.

A general-purpose system can maintain identity, version history, configurable relations and access controls without independently determining which epistemic or normative distinctions every collaboration requires.

The architecture's generality concerns its capacity to support diverse forms of organization.

It need not consist in specifying a complete universal ontology.

### 9.31.3. The distinction is itself relative

A mechanism treated as an architectural invariant can subsequently become inadequate.

An identity system can fail to preserve a relevant relationship.

A validation mechanism can be insufficiently expressive.

An amendment procedure can introduce unacceptable costs.

A more extensive transformation can become necessary.

The distinction between apparatus and substantive grammar concerns their roles and governing conditions within a declared organization.

It does not establish that every component assigned to the apparatus must remain permanently immutable.

The organization should nevertheless preserve the appropriate allocation of authority over changes at each level.

### 9.31.4. Flexibility requires maintained boundaries

A configurable memory architecture should not allow an arbitrary change in substantive representation to silently alter protected execution permissions.

A new category should not independently establish a new entitlement.

A revised description of a user should not independently expand the service's jurisdiction.

A changed record of a governing rule should not become an effective amendment unless the relevant authorization conditions are satisfied.

The architecture requires distinctions among representation, operative status, permission and enforcement.

These will become central to our account of constitutional steering.

## 9.32. Evaluating organizational memory

The preceding theory identifies several distinct achievements through which a memory architecture can contribute to intelligent cooperation.

Its evaluation should investigate those achievements separately.

### 9.32.1. Retention tests

Does the organization preserve the information and relationships it is required to retain?

Can it recover relevant historical identities?

Can it distinguish current standing from historical significance?

Can it preserve unresolved work?

These tests concern the persistence of the required representations.

### 9.32.2. Operational tests

Does the retained organization reduce the work required for subsequent realizations?

Does it make otherwise unavailable activities realizable?

Does it support the relevant retrieval and verification operations?

Does it remain adequate under the constraints of the actual observers employing it?

These tests concern effective capability rather than the quantity of retained information.

### 9.32.3. Developmental tests

Does the memory architecture make valuable subsequent acquisitions less expensive?

Does it preserve the capacities required to investigate alternatives?

Can it develop new distinctions as the service's demands change?

Does consolidation raise the cost of legitimate transformation?

These tests concern the development of the organization.

### 9.32.4. Governance tests

Can the service distinguish observations from authorized commitments?

Can the user inspect and challenge consequential representations?

Can an obsolete permission remain operative through inappropriate retrieval?

Can the organization identify which governing decisions require reconsideration?

Can it distinguish a proposed constitutional change from an authorized amendment?

These tests concern the normative organization of memory.

### 9.32.5. Distributional tests

Which participant performs the work required to create and maintain the memory?

Whose activities become easier?

Whose work increases?

Does the organization make justified claims more or less legible?

Does it preserve effective access to important retained work?

These tests concern the relationship between memory and the distribution of effective standing.

### 9.32.6. Counterfactual and longitudinal tests

A memory can appear adequate during ordinary activity.

Its inadequacy can become visible when a premise changes, a preference is revised, a service develops a new capability or the user challenges an established classification.

Evaluation should therefore include transformations of the relationship.

It should investigate how the architecture responds when earlier assumptions cease to hold.

It should investigate whether the work required for reconsideration remains realizable.

The relevant object is not merely the accuracy of retrieval at one moment.

It is the developing organization through which retained work continues participating in the service.

## 9.33. Memory as an infrastructure of justice

The preceding account permits returning to the positive theory of alignment.

A memory architecture can contribute to the realization of justified cooperation in several ways.

It can make previously costly requirements easier to formulate.

It can preserve the provenance of governing commitments.

It can reduce the work required to evaluate consequential activity.

It can make justified objections easier to investigate.

It can preserve independent grounds for reconsideration.

It can help an organization identify and resolve persistent incompatibilities.

It can make the development of new governing mechanisms more accessible.

These achievements can increase the effectiveness of standing.

The participant need not independently reconstruct all the work through which their relationship with the service has developed.

The organization can retain that work in a form available to subsequent exercise of authority.

The memory becomes an infrastructure of governance.

### 9.33.1. Justice concerns who can employ the retained work

The existence of a sophisticated memory does not independently establish that the resulting capability is appropriately distributed.

A provider can control access to the accumulated history of a consumer's activities.

It can determine which aspects become legible.

It can restrict the consumer's ability to transfer the work elsewhere.

It can control the procedures through which the consumer's representation becomes revised.

The retained organization can consequently increase the provider's power over the developing relationship.

Where the consumer's effective standing depends upon access to that work, its organization becomes normatively consequential.

### 9.33.2. Memory and the governance of dependence

A consumer can become appropriately dependent upon a service's accumulated intellectual work.

The memory can support activities they could not independently reconstruct.

The positive normative objective is not necessarily eliminating that dependence.

It is preserving adequate means through which the consumer can govern the relationship.

Those means can include access, appropriate portability, inspection, correction, protected alternatives and independent evaluation.

The specific requirements depend upon the service's responsibilities, the significance of the accumulated work and the practical consequences of its withdrawal.

The account of dependence developed in Sections 5 and 8 applies directly.

### 9.33.3. The service should help develop the organization through which it remains answerable

An intelligent service can contribute to maintaining the information necessary to investigate its own conduct.

It can identify an inadequacy in its representation of the user.

It can preserve the conditions under which its earlier contributions became authorized.

It can make relevant dependencies available for reconsideration.

It can propose more adequate governing distinctions.

These contributions can reduce the cost of maintaining rightful authority.

The service can participate positively in the development of its own governability.

The achievement does not require granting the service unrestricted authority over the memory through which it becomes governed.

## 9.34. Organizational learning without changing model weights

The preceding argument supplies a distinction important to the interpretation of learning in artificial intelligence.

An intelligent service can develop its effective capabilities without changing the parameters of its underlying model.

This can occur through the acquisition of an increasingly sophisticated organization around that model.

### 9.34.1. A fixed model within different organizations

Suppose a computational model f remains unchanged.

In Organization A, it receives an isolated request without the relevant accumulated work.

In Organization B, it operates within a maintained apparatus preserving the necessary distinctions, methods, dependencies and governing conditions.

The model can produce different realizations.

The surrounding organization can make tasks available that the model could not adequately perform in Organization A.

The difference concerns the effective capabilities of the service arrangement.

It does not independently establish that the intrinsic capabilities of f have changed.

### 9.34.2. The organization can retain the results of its own development

The service can acquire representations that make subsequent questions inexpensive to formulate.

It can retain results enabling more extensive reasoning.

It can develop procedures reducing recurring failures.

It can acquire governing distinctions making additional delegation appropriate.

It can preserve mechanisms through which its inadequacies become detectable.

These developments can persist across separate model invocations.

They can potentially survive the replacement of one model by another.

The retained organization can therefore supply a form of continuity not exhausted by model identity.

### 9.34.3. Different forms of learning remain distinguishable

Parameter learning transforms the model.

In-context adaptation transforms the effective conditions of a particular invocation.

Persistent memory transforms the information and operations available across invocations.

Procedural acquisition transforms how activities become realizable.

Organizational learning transforms the relationships among these capabilities and the conditions governing their use.

The distinctions concern different mechanisms.

They can interact.

A service can benefit from several simultaneously.

Their separation matters because improving one mechanism does not independently establish improvement in all the others.

### 9.34.4. The organization can learn how to govern intelligence

A particularly important form of organizational learning concerns the development of the apparatus through which intelligent processes become directed.

The organization can learn which distinctions need to remain available.

It can learn which activities require independent assurance.

It can learn which permissions are appropriate.

It can learn how to identify recurring obstructions.

It can learn how to preserve effective standing through increasingly specialized cooperation.

The retained work concerns not only how to perform the service, but how to govern its provision.

This is the transition from ordinary organizational memory to constitutional memory.

## 9.35. From organizational memory to constitutional steering

The preceding sections establish why memory is a central component of intelligent service development.

Its organization determines which prior work becomes available to subsequent activity.

It can transform effective capability.

It can expand or contract inquiry frontiers.

It can make particular relationships legible.

It can support or undermine the effectiveness of standing.

Its adequacy depends upon the developing demands of the activities it serves.

There is consequently no adequate reason to presume that one fixed substantive memory schema should govern every user and every stage of a developing service relationship.

A more appropriate architecture can support the development of particular representational organizations through use.

However, the capacity to modify memory does not independently establish that the resulting modifications are appropriate.

A service can revise its representation of a user in ways the user has not authorized.

It can alter the conditions under which earlier commitments remain effective.

It can transform the evidence available to subsequent evaluation.

It can modify the categories through which its own inadequacies become recognizable.

An amendable memory architecture therefore introduces a governing question.

Who possesses authority over the transformation of the conditions through which future activity becomes represented and governed?

The question concerns more than memory management.

It concerns the constitution of the service relationship.

The next section develops an account of constitutional steering: the organization through which an intelligent service can acquire and revise the conditions governing its activity while preserving the rightful authority and effective standing of the participants it serves.

# **Formal result register**

Section 9 supplies the economic, representational and developmental foundations needed for the eventual argument concerning constitutional memory.

| Proposition | Result                                                                                                     | Principal foundation                          |
| ----------- | ---------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| 9.1         | Cost-weighted recurrence supplies a competitive online filing rule under fixed costs.                      | CLAIM-303, CLAIM-308, THEORY-348              |
| 9.2         | Stored work can expand effective capability before economically repaying its acquisition cost.             | CLAIM-761, CLAIM-571                          |
| 9.3         | The cost of reconstruction-capacity erosion depends upon fallback and verification requirements.           | CLAIM-892, CASE-326                           |
| 9.4         | An acquisition with negative direct value can make a superior sequence of acquisitions possible.           | CLAIM-756, CASE-295                           |
| 9.5         | Present performance can continue improving beyond the preferred point of consolidation.                    | CLAIM-758                                     |
| 9.6         | Information-discarding transformations can improve task-relative legibility for bounded observers.         | CLAIM-455, CASE-154                           |
| 9.7         | Different task families can require incompatible selections of retained information under a finite budget. | Manuscript construction; CLAIM-350, CLAIM-535 |
| 9.8         | Optimal deterministic representations at different compression regimes need not form a nested hierarchy.   | CLAIM-387                                     |
| 9.9         | Justificatory topology does not independently determine rational revision.                                 | CLAIM-293, CASE-089                           |

The section also preserves the expected-cost construction, the distinction between hard constraints and acquired mechanisms, and the separate operational, developmental and inquiry frontiers.

# **Conceptual and formal apparatus**

## **1. The distinction between economic amortization and effective capability**

### **The economics of stored work**

Upfront acquisition cost

**24**



Reconstruction cost per use

**12**



Retrieval, verification and upkeep

**3**



Reconstruct each time

Acquire and reuse

Economic break-even: 2.67 uses

#### **Feasibility at the moment of use**

Available operating budget

**5**



Reconstruct from scratch

Over budget

Employ retained work

Realizable

Retained work makes the task realizable even before its acquisition cost has been repaid.CLAIM-303 and CLAIM-761. The acquisition cost is paid under separate earlier resource conditions. Lifetime work and situated capability are evaluated independently.

This distinction is foundational to the manuscript. It explains why a sophisticated organization can realize activities that are unavailable to another organization possessing the same present resources.

The difference resides in the work already embodied in its organization.

## **2. Productive nuclei and recursive acquisition**

CLAIM-756 and CASE-295. A structure can become valuable through the work it makes possible for a later acquisition, despite not repaying its cost through direct use.

This construction helps explain why evaluating every proposed memory feature exclusively through immediate usage statistics can be developmentally myopic.

A distinction can be valuable because it becomes a condition of further inquiry.

## **3. Overconsolidation and the developmental cost of success**

### **When further consolidation becomes developmentally costly**

\\[ V(s)=1-e^{-s}-\lambda\alpha s \\]

Importance of future acquisition, λ

**0.20**



Rate of entrenchment, α

**0.80**



Current performance

Developmental value

Preferred consolidation

# **1.83**

Current performance at optimum

# **84.0%**

Constructed objective from CLAIM-758. The constant baseline acquisition cost is omitted because it does not affect the optimum. The model illustrates a possible trade-off, rather than estimating the dynamics of a particular learner or memory system.

The same argument applies to representational infrastructure. We should evaluate a mature schema partly through the cost of legitimately transforming it, not merely the efficiency of operating within it.

## **4. Why information and legibility are different**

#### **A bounded observer who cannot compute XOR**

CLAIM-455. The derived representation contains less information but embodies computation unavailable to the stipulated observer. Neither representation is uniformly preferable across the two tasks.

For memory design, this is stronger than the observation that retrieval matters.

It establishes why **the appropriate organization of information depends upon the capabilities of the processes consuming it**. A structure can embody work that makes one activity easy while making another activity difficult or impossible.

## **5. Changing demands can reverse the preferred memory**

### **One-bit memory under a changing workload**

Share of inquiries requesting X₁

**70%**



Retain X₁

15.0% expected error

Retain X₂

35.0% expected error

Retaining X₁ is preferable among these two representations for the current workload.Independent fair binary variables, exact retrieval of the retained variable, random guessing of the omitted variable, equal costs of error, and a one-bit retention budget. The underlying information remains unchanged as the demand distribution changes.

This is an elementary formal instance of the argument motivating user-developed memory.

A representation can become inappropriate without becoming factually inaccurate. The demands governing its use can simply change.

## **6. The development of memory need not be hierarchical**

CLAIM-387. Optimal encoders under changing compression trade-offs need not be obtainable by successively splitting an initially established classification. The displayed transition values are rounded.

This result is particularly useful for the forthcoming discussion of amendable grammar.

Even if the organization is pursuing the same predictive purpose, changing its resource conditions can motivate a reorganization of its categories, rather than merely adding finer distinctions to an established taxonomy.

## **7. The developmental loop of user-specific memory**

The memory's future workload is partly endogenous to the capabilities it helps make available. The depicted feedback is a possible developmental organization, not a universal law of service evolution.

The relationship supplies a reason for making memory development an ongoing part of steering, rather than treating memory configuration as a preliminary setup task that can be completed before the collaboration begins.

# **Intellectual provenance**

The argument concerning memory draws upon several distinct research traditions. Their contributions should remain recognizable in the eventual manuscript.

| Source                                                                                                                     | Contribution                                                                                                     | Nucleation provenance                                                                                                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hutchins, E. (1995). *How a Cockpit Remembers Its Speeds*. Cognitive Science, 19, 265–288.                                 | Memory as distributed functional organization; transformation of the operations people must perform.             | [LIT-1066](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1066.md?utm_source=chatgpt.com), [THEORY-351](https://github.com/dmarx/nucleation/blob/main/record/theory.d/THEORY-351.md?utm_source=chatgpt.com), NOTE-867 |
| Risko, E. F., & Gilbert, S. J. (2016). *Cognitive Offloading*. Trends in Cognitive Sciences, 20, 676–688.                  | Offloading, the organization of task requirements, and the distinction between perceived and actual benefits.    | [LIT-1059](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1059.md?utm_source=chatgpt.com), THEORY-343, NOTE-887                                                                                                       |
| Karlin, A. R., Manasse, M. S., Rudolph, L., & Sleator, D. D. (1988). *Competitive Snoopy Caching*. Algorithmica, 3.        | Online allocation of work between repeated expenditure and acquisition of a persistent resource.                 | [LIT-1096](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1096.md?utm_source=chatgpt.com), THEORY-348, CLAIM-308                                                                                                      |
| Chandra, A. K., & Merlin, P. M. (1977). *Optimal Implementation of Conjunctive Queries in Relational Data Bases*.          | Computational structure of determining relationships among query specifications.                                 | [LIT-1111](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1111.md?utm_source=chatgpt.com), THEORY-371                                                                                                                 |
| Levy, A. Y., Mendelzon, A. O., Sagiv, Y., & Srivastava, D. (1995). *Answering Queries Using Views*.                        | The computational cost of recognizing and composing reusable results.                                            | [LIT-1100](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1100.md?utm_source=chatgpt.com), THEORY-389, CLAIM-314                                                                                                      |
| Shipman, F. M., & Marshall, C. C. (1999). *Formality Considered Harmful*. Computer Supported Cooperative Work, 8, 333–352. | The inadequacy of premature formalization; incremental development and restructuring of representations.         | [LIT-756](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-756.md?utm_source=chatgpt.com), NOTE-1446, CLAIM-181                                                                                                         |
| Blackwell's comparison of experiments                                                                                      | The distinction between informational ordering and effective use under bounded operations.                       | THEORY-1096, CLAIM-199, CLAIM-455, CLAIM-535                                                                                                                                                                                                 |
| Cognitive load theory and expertise-reversal research                                                                      | Schema acquisition, peak resource requirements, and observer-relative representational advantages.               | CLAIM-1360, CLAIM-1417, CLAIM-1424, CLAIM-1450                                                                                                                                                                                               |
| Finn, Abbeel and Levine's model-agnostic meta-learning research                                                            | Evidence relevant to distinguishing immediate performance from the organization of subsequent acquisition.       | THEORY-2046, CLAIM-756                                                                                                                                                                                                                       |
| Research on fine-tuning, meta-learning and loss of plasticity                                                              | The possibility that consolidation of existing capabilities makes subsequent acquisition more difficult.         | THEORY-2006, THEORY-2015, THEORY-2053, THEORY-2056, CLAIM-758                                                                                                                                                                                |
| Information bottleneck research                                                                                            | Non-nesting optimal representations under changing compression trade-offs.                                       | [LIT-1238](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1238.md?utm_source=chatgpt.com), CLAIM-387, CLAIM-392                                                                                                       |
| Truth-maintenance and AGM belief-revision frameworks                                                                       | The distinction between retaining justificatory information and computing an appropriately revised belief state. | LIT-2291, LIT-2320, LIT-1050, CLAIM-293, CLAIM-664                                                                                                                                                                                           |

The conceptual treatment of retained work is particularly indebted to Hutchins. The treatment of developmental representation draws heavily upon Shipman and Marshall, the record's formal work on bounded legibility, and its investigation of non-nesting optimal abstractions.

Our argument integrates those contributions with the theory of justice established in the preceding sections.

# **Argumentative traceability**

| Manuscript subsections                                 | Principal record foundations                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 9.1–9.2. Memory as retained work                       | [CLAIM-303](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-303.md?utm_source=chatgpt.com), [CLAIM-761](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md?utm_source=chatgpt.com), THEORY-351                                                                                                     |
| 9.3. Online filing                                     | [CLAIM-308](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-308.md?utm_source=chatgpt.com), THEORY-348                                                                                                                                                                                                                     |
| 9.4. Recognition and retrieval                         | [CLAIM-314](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-314.md?utm_source=chatgpt.com), THEORY-371, THEORY-389                                                                                                                                                                                                         |
| 9.5–9.6. Capability and acquired mechanisms            | [CLAIM-761](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md?utm_source=chatgpt.com), [CLAIM-582](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-582.md?utm_source=chatgpt.com), CLAIM-571, CLAIM-443                                                                                           |
| 9.7. Economic and dynamical separation                 | [CLAIM-755](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-755.md?utm_source=chatgpt.com), CLAIM-478, CLAIM-475                                                                                                                                                                                                           |
| 9.8–9.9. Distributed cognition and offloading          | THEORY-351, THEORY-343, [CLAIM-892](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-892.md?utm_source=chatgpt.com), CLAIM-605                                                                                                                                                                                              |
| 9.10. Distribution of work                             | [CLAIM-760](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-760.md?utm_source=chatgpt.com), CLAIM-352                                                                                                                                                                                                                      |
| 9.11. Complete economics                               | [CLAIM-891](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-891.md?utm_source=chatgpt.com), [CASE-326](https://github.com/dmarx/nucleation/blob/main/record/cases.d/CASE-326.md?utm_source=chatgpt.com)                                                                                                                    |
| 9.12. Stored specifications                            | [CLAIM-470](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-470.md?utm_source=chatgpt.com), [CLAIM-475](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-475.md?utm_source=chatgpt.com), TERM-092                                                                                                       |
| 9.13–9.14. Frontiers and productive nuclei             | [CLAIM-754](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-754.md?utm_source=chatgpt.com), [CLAIM-756](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-756.md?utm_source=chatgpt.com), TERM-117, CASE-295                                                                                             |
| 9.15. Overconsolidation                                | [CLAIM-758](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-758.md?utm_source=chatgpt.com), [CLAIM-184](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-184.md?utm_source=chatgpt.com), CLAIM-475                                                                                                      |
| 9.16. Operative abstractions                           | [CLAIM-762](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-762.md?utm_source=chatgpt.com), CLAIM-154, CLAIM-350, TERM-098                                                                                                                                                                                                 |
| 9.17–9.18. Bounded legibility and cognitive load       | [CLAIM-455](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-455.md?utm_source=chatgpt.com), [CLAIM-535](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-535.md?utm_source=chatgpt.com), CLAIM-1360, CLAIM-1417, CLAIM-1450                                                                             |
| 9.19. No universally optimal memory schema             | [CLAIM-387](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-387.md?utm_source=chatgpt.com), CLAIM-392, CLAIM-455, CLAIM-535; manuscript constructions                                                                                                                                                                      |
| 9.20–9.22. User-specific and incremental formalization | [CLAIM-181](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-181.md?utm_source=chatgpt.com), [CLAIM-419](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-419.md?utm_source=chatgpt.com), CLAIM-1247, CLAIM-1277, CLAIM-475, LIT-756                                                                     |
| 9.23. Retention of obstructions                        | CLAIM-331, CLAIM-478, CLAIM-361, CLAIM-470; manuscript integration                                                                                                                                                                                                                                                                             |
| 9.24. Justificatory retention                          | [CLAIM-295](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-295.md?utm_source=chatgpt.com), [CLAIM-293](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-293.md?utm_source=chatgpt.com), [CLAIM-664](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-664.md?utm_source=chatgpt.com) |
| 9.25–9.26. Historical identity and operative memory    | CLAIM-1277, CLAIM-1292, CLAIM-422, CLAIM-761, CLAIM-184                                                                                                                                                                                                                                                                                        |
| 9.27. Retained normative work                          | CLAIM-725, CLAIM-727, CLAIM-738, CLAIM-523, CLAIM-1252                                                                                                                                                                                                                                                                                         |
| 9.28. Coordination without convergence                 | CLAIM-1049, CLAIM-181, CLAIM-418, CLAIM-261                                                                                                                                                                                                                                                                                                    |
| 9.29–9.31. Amendable representational architecture     | CLAIM-419, CLAIM-424, CLAIM-470, CLAIM-475, CLAIM-727                                                                                                                                                                                                                                                                                          |
| 9.32–9.35. Organizational memory and justice           | CLAIM-673, CLAIM-687, CLAIM-761, CLAIM-1390; manuscript integration                                                                                                                                                                                                                                                                            |

Principal synthesis-level foundations:

- [SYNTHESIS-106 — Stored work can expand capability under budgets](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-106.md?utm_source=chatgpt.com)
- [SYNTHESIS-107 — Equivalence to capability: a proposed chain](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-107.md?utm_source=chatgpt.com)
- [SYNTHESIS-105 — Learning and subsequent developmental possibilities](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-105.md?utm_source=chatgpt.com)
- [SYNTHESIS-114 — Inquiry is specification that can revise answers](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-114.md?utm_source=chatgpt.com)
- [SYNTHESIS-122 — First Contact RL exchange](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-122.md?utm_source=chatgpt.com)

# **Significance for the broader argument**

## **The secret sauce is not memory itself, but developmental control over its organization**

We now have an independent argument explaining why persistent context, retrieval-augmented generation and increasingly sophisticated user profiles do not exhaust the memory problem.

They can improve the availability of previously retained information. The stronger architectural objective concerns making the organization of that information responsive to the relationship it serves.

**Retain information**

Preserve facts, observations, interactions and results for subsequent access.

**Retain organized work**

Acquire distinctions, dependencies and procedures that change which future activities become realizable.

**Retain governing work**

Preserve the normative provenance and operative significance of commitments, permissions and requirements.

**Develop the memory organization**

Allow persistent representational obstructions to motivate legitimate transformations of the grammar through which subsequent work becomes possible.

The fourth achievement is particularly important.

It changes memory from a mechanism supplying context to a fixed reasoning apparatus into a component of an organization capable of developing its own apparatus of inquiry.

## **A universal ontology and a universal memory apparatus are different ambitions**

I think this distinction should receive particular prominence in the eventual manuscript.

| Fixed substantive ontology                                              | General apparatus for developing memory                                |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Specifies which categories should organize information                  | Supplies mechanisms through which appropriate categories can develop   |
| Assumes the relevance structure substantially in advance                | Treats relevance structure as a consequence of inquiry and use         |
| Adapts principally by populating existing categories                    | Can adapt by changing categories, relations and operations             |
| Treats representational mismatches primarily as classification problems | Can treat representational mismatches as evidence of schema inadequacy |
| Preserves one established organization of information                   | Supports appropriately governed transformations of that organization   |

This should not become a false dichotomy. A system can supply useful initial ontologies and also support their amendment.

The distinction concerns where we locate generality.

**We should seek general mechanisms for developing appropriate particular memory organizations, rather than presume that generality requires every relationship to employ the same substantive ontology.**

That formulation also gives us a much better way to communicate the motivation underlying Luria without claiming that configurable schemas or adaptive memory are independently novel.

## **Memory supplies a mechanism for organizational rather than exclusively model-level alignment**

We now have the following chain of argument:

**Justice**

Requires the appropriate realization of independently justified requirements and effective standing.

**Governance**

Organizes the conditions through which requirements, authority and correction become consequential.

**Organizational memory**

Retains work through which these governing relationships can become less expensive to maintain and exercise.

**Amendable grammar**

Enables the organization to develop new governing distinctions in response to its changing requirements.

**Constitutional steering**

Governs the development of the apparatus through which subsequent intelligence becomes directed.

The significant consequence is that some of the work of alignment can accumulate outside the model's parameters.

An organization can acquire increasingly effective governing relationships across interactions with a fixed model. Those relationships can potentially survive model replacement.

This does not make the model's dispositions irrelevant. It establishes that the organization of alignment has a developmental substrate not exhausted by them.

# **Editorial and source qualifications**

Several qualifications are important to preserving the argumentative standing of this section.

**The no-universal-schema argument is deliberately scoped.** The manuscript establishes conditional limitations upon task-independent optimality under resource bounds. It does not claim to prove the impossibility of a universally expressive storage language, a broadly useful default schema or a universally configurable apparatus.

**Economic and dynamical timescale separation remain distinguishable analytical questions, but their full independence is not established.** CLAIM-755's later review identifies a problem with its proposed converse separating example. Section 9.7 explicitly preserves that objection.

**The complete economics of stored work is not yet empirically established.** CLAIM-891 and CASE-326 supply useful comparative constructions, but their illustrative parameter values are not measurements of the activities they model. CLAIM-892's derivative is established under its declared assumptions, with the effect of erosion upon verification reliability left outside the model.

I also preserved the record's distinction between established results and developmental hypotheses. CLAIM-303, CLAIM-308, CLAIM-475, CLAIM-455, CLAIM-387, CLAIM-761, CLAIM-760 and CLAIM-892 are Active. CLAIM-754, CLAIM-755, CLAIM-756, CLAIM-758 and the cognitive-load integration remain Proposed in the entries examined.

SYNTHESIS-106 contains outdated status descriptions of CLAIM-760 and CLAIM-761, which its later note explicitly corrects. I used the individual claims' current standing rather than reproducing the older synthesis descriptions.

The intellectual provenance is traced through Nucleation's recorded readings. Some of those readings remain incomplete or secondary, especially the cognitive-load and expertise-reversal material. I have not treated those connections as newly verified primary-source findings. The full bibliography and exact stochastic information-bottleneck construction warrant further reconciliation when preparing the manuscript's technical appendices.

Finally, I have deliberately kept the substantive argument independent of Luria. Its development history, software architecture and empirical exhibition belong in the later constructive section, after we establish the requirements against which it should be evaluated.

Neither repository has been modified, and no new experiments or repository validators have been run.

# **Next section: 10. Constitutional Steering and the Governance of Organizational Learning**

Section 9 establishes why a developing intelligent service requires more than a fixed memory schema.

Section 10 should investigate the governing relationships necessary to make the development of that memory—and the broader steering apparatus—legitimate and effective.

The central distinction will be between three activities:

| Activity                 | Object of transformation                                                            |
| ------------------------ | ----------------------------------------------------------------------------------- |
| Operational learning     | How the service realizes its existing specification                                 |
| Constitutional inquiry   | Whether its specification, representations and governing conditions remain adequate |
| Constitutional amendment | The legitimately authorized transformation of those governing conditions            |

This will allow us to develop the distinction between **steering an intelligent process and developing the apparatus through which intelligence is steered**.

In particular, we can establish why a successful intelligent collaboration should be capable of helping its user develop better means of governing it, without making the user's effective authority contingent upon the service's continuing willingness to recognize that authority.

Only then should we turn to Luria as an implemented exhibition of the architecture.
