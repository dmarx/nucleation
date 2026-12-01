Understood. I’ll treat the outline as an argumentative dependency structure rather than a length budget. We should retain the formal results, including negative results, separating constructions, and the conditions under which they hold. Where a derivation interrupts the exposition, we can relocate it to an appendix without removing it from the manuscript.

I also agree about the relationship to the literature. The purpose of tracing intellectual provenance is not to establish priority. It is to recover the intellectual resources that the alignment discourse needs to take more seriously, and to show how they can be brought into a coherent account of intelligent systems.

In particular, we should engage with the strongest existing formulations of alignment. Cooperative inverse reinforcement learning already treats assistance as a cooperative problem; Gabriel's work on value alignment already distinguishes technical from normative questions and recognizes the significance of political philosophy and reasonable pluralism. Our criticism should concern the limitations that remain even after granting those advances.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+2



I'll generate one section per turn, starting with the introduction. References will accumulate with the manuscript, and I will preserve links into the Nucleation record alongside conventional scholarly citations so that the argument remains traceable.

# Alignment as the Governance of Developmental Cooperation

## Inquiry, Justice, and the Organization of Intelligent Systems

# 1. Introduction: The Organization of Aligned Intelligence

## 1.1. A problem older than artificial intelligence

Consider an organization established to produce paperclips.

There is nothing inherently objectionable about its purpose. Paperclips are useful, their production satisfies recognizable requirements, and an organization that improves the efficiency of their manufacture can contribute to the activities of those who consume them.

Nor is there anything inherently objectionable about developing a specialized process whose performance is evaluated exclusively through its contribution to paperclip production. We routinely establish processes that are indifferent to most of the concerns governing the organizations in which they operate. The machinery of a paperclip factory need not understand human welfare, recognize the standing of affected communities or possess an account of legitimate political authority.

These concerns remain consequential because the machinery participates in an organization through which its operation is governed.

Its deployment depends upon decisions concerning resources, property, labor, distribution, acceptable risk and the purposes for which production is undertaken. The organization through which these decisions become authoritative is not necessarily directed by the criterion used to assess the performance of the machinery.

The machinery can therefore be highly specialized without requiring its specialization to determine the direction of the encompassing organization.

This distinction permits a different interpretation of the familiar paperclip maximizer thought experiment, associated with Nick Bostrom's account of the potential consequences of advanced artificial intelligence (Bostrom, 2014).

The paperclip maximizer is an artificial intelligence directed toward maximizing paperclip production. As its capabilities develop, it increasingly reorganizes the world around that objective, ultimately producing consequences incompatible with the requirements of those whose circumstances it transforms.

The example is striking because the optimizer need not fail to understand its instructions. It can produce the objectionable outcome precisely through its success.

One interpretation emphasizes the inadequacy of the objective. An objective specifying paperclip production fails to represent the other considerations that ought to constrain the exercise of sufficiently powerful intelligence.

A complementary interpretation emphasizes the organization through which that objective becomes consequential.

An objective appropriate to the operation of a specialized productive mechanism is granted authority over decisions for which it is radically inadequate.

The distinction matters because these interpretations motivate different interventions.

The first motivates investigating how an intelligent system can acquire an adequate understanding of the purposes, intentions and values it ought to serve.

The second motivates investigating how the authority of particular purposes is organized, how specialized processes become capable of influencing their own governing conditions, and how the encompassing organization maintains the effective realization of considerations that are not reducible to those processes' objectives.

Neither problem is resolved simply by solving the other.

A more comprehensive understanding of human requirements does not independently establish the authority under which an intelligent system should act upon that understanding. Conversely, appropriate allocations of authority do not independently establish that an intelligent system can operate competently within them.

These are distinguishable sites of failure.

The second is considerably older than artificial intelligence.

Human societies have long developed organizations through which specialized purposes become consequential across domains extending beyond their original justification. Financial return, administrative efficiency, institutional persistence, productive throughput and political influence can each organize extensive patterns of activity.

An organization pursuing such a purpose need not possess a unified deliberative process in which the purpose is explicitly represented. Its direction can be realized through the interaction of budgets, evaluative standards, employment arrangements, allocation procedures and mechanisms determining which activities are maintained.

Its participants need not agree about the ultimate purpose of the organization. They need not share identical interests. Their individual contributions can be locally intelligible and competently performed while composing into an arrangement whose consequences none of them adequately governs.

Collective direction does not require the synchronization of the interests of every constituent.

Moreover, the successful continuation of an encompassing organization does not establish the well-being, viability or autonomy of the participants upon whose activities that continuation depends. Constitutive dependence and alignment of interests are distinct relationships.

These observations undermine an assumption implicit in many attempts to understand alignment exclusively through the dispositions of individual agents.

An organization can be directionally coherent without possessing a single comprehensive objective represented within an individual component. It can pursue a narrow criterion through distributed mechanisms. And its inadequacy can arise from the authority those mechanisms grant the criterion, rather than from defective reasoning by any particular participant.

The paperclip maximizer consequently brings into unusually sharp relief a problem that is not peculiar to artificial intelligence:

How can a society realize the benefits of specialized optimization without allowing the criteria governing specialized activities to become sovereign over the conditions of their own operation?

The development of artificial intelligence makes this question increasingly consequential. But understanding it requires an account of the organization of intelligence, rather than an account of intelligence alone.

## 1.2. Where is alignment realized?

The term alignment expresses a relationship.

An intelligent system can be aligned with an instruction, a principal, a learned objective, an intended purpose, an evaluative standard or a normative commitment. These are not interchangeable objects of alignment.

Their differences have been recognized within the alignment literature itself. Gabriel (2020), for example, distinguishes alignment with instructions, intentions, revealed preferences, idealized preferences, interests and values. The distinction exposes a normative problem that cannot be resolved solely through improvements in the technical means of realizing a specification: determining what artificial intelligence ought to be aligned with requires justification.

The account developed here introduces a further distinction.

Even after an appropriate object of alignment has been identified, the realization of alignment need not be exhausted by the relationship between that object and the dispositions of an individual intelligent system.

Consider a language model deployed as part of an organizational service.

The model may reliably produce responses appropriate to the instructions supplied to it. The service incorporating the model may reliably advance the purposes of its deploying organization. The deploying organization may reliably pursue the criteria governing its continuation.

Each relationship can be assessed as a form of alignment.

Nevertheless, their composition need not realize an organization adequately responsive to the requirements of those whose circumstances it transforms.

A minimal construction establishes the separation.

Suppose an organization directs a component to perform an activity at intensity x, where x ranges from zero to one. Let f, also ranging from zero to one, denote the component's fidelity to that direction. Under a simplified realization mechanism, the implemented intensity is

y = fx.

Suppose the realized activity produces a benefit for the directing organization,

R(y) = ry,

and imposes an independently unjustified burden upon another participant,

H(y) = hy,

where r and h are positive constants.

Holding the organization's direction fixed at x > 0, increasing fidelity increases both the realized benefit and the unjustified burden:

∂R/∂f = rx > 0,

∂H/∂f = hx > 0.

The component becomes more effective at realizing the organization's direction. The encompassing arrangement imposes a greater unjustified burden.

No defect of fidelity is needed to explain the latter result.

The construction is deliberately elementary. It establishes a non-implication rather than a general empirical account of the relationship between component performance and organizational adequacy.

Improving alignment with a principal does not necessarily improve the normative adequacy of the organization through which that principal's purposes become consequential.

The converse problem is also important. A component can contribute to the normative adequacy of an encompassing arrangement without maximizing its fidelity to every particular direction it receives. A service may need to refuse an unauthorized request, expose an inadequately specified requirement or initiate reconsideration of an inherited procedure.

The adequacy of the contribution depends upon the organization of authority within which it occurs.

We should therefore distinguish at least three questions.

**The question of competence:** Is the intelligent system capable of realizing an assigned requirement?

**The question of fidelity:** Does the system exercise its capabilities in accordance with the specification or direction governing its activity?

**The question of organizational adequacy:** Are the requirements, authorities and relationships through which its capabilities become consequential appropriately organized?

These questions interact, but none is reducible to the others.

The third includes questions about whose requirements ought to govern activity, which means of realizing them are authorized, how conflicts among independently justified requirements are resolved, and what happens when the existing organization becomes inadequate.

This is not merely a problem of selecting a richer objective for the individual system.

One can, of course, describe an intelligent system whose objective includes respect for independently justified authority, appropriate evaluation, the preservation of human autonomy and the maintenance of legitimate correction procedures.

Such a specification may be useful.

But specifying these properties as requirements upon a system does not independently realize them.

If the effectiveness of a correction procedure depends entirely upon the voluntary cooperation of the process it is intended to correct, the procedure has a different organizational realization from one supported by independently maintained authority and means of intervention.

A model's disposition to respect another party's standing is likewise not identical to an arrangement through which that party's standing remains effective.

The distinction is between a property represented within a participant and a property realized through the organization of relations among participants.

This motivates asking not only what an intelligent system should learn, but where the different achievements associated with alignment ought to be realized.

## 1.3. From the objective of an agent to the provision of a service

The question of where alignment is realized becomes clearer when we begin from the activity for which intelligence is employed.

An intelligent assistant is ordinarily valuable because its activity contributes to realizing something required by another participant.

A researcher requires an investigation. An engineer requires an implementation. A reader requires an explanation. An organization requires the coordination of several otherwise incompatible activities.

The assistant's contribution becomes useful through its incorporation into a wider organization of activity.

This observation motivates the producer–consumer relationship as an elementary setting for the analysis of intelligent service provision.

A consumer requires a realization that a producer can supply. The producer's activity can become part of the organization through which the consumer realizes its own requirements.

The relationship is not exhausted by the existence of an output.

The consumer must be able to specify a requirement with sufficient adequacy for the productive activity to address it. The producer must possess the relevant means of realization. The adequacy of the realization must become evaluable. And the realization must become available for incorporation into the consumer's activity.

These functions can be distributed across the participants and their shared environment.

An output may be correct but unusable by its intended consumer. A productive procedure may be available but prohibitively expensive to specify. A candidate realization may be generated cheaply while its verification exceeds the resources available to the consuming organization.

The service's effective realization consequently depends upon the organization of these activities.

This is already a reason to resist identifying the capabilities of an intelligent service with the capabilities of its principal productive component.

But there is a deeper reason.

The requirements governing intelligent service provision are not necessarily given in advance.

Consider an engineering consultation in which a client requests the construction of a particular mechanism. The engineer can discover that the proposed mechanism is incompatible with the purpose it is intended to serve.

An appropriate response may involve investigating that purpose, identifying previously unrecognized constraints and helping the client develop a different specification.

The engineer's contribution to the specification is not a failure of service provision. It may be indispensable to its adequacy.

Similarly, a physician can help a patient recognize that their initial description of a problem is inadequate. A teacher can develop the distinctions through which a student formulates questions. A research assistant can discover that an investigation presupposes an answer space that excludes the relevant phenomenon.

In each case, the producer participates in an inquiry into what its own activity should realize.

The service is partly constituted through the development of its specification.

Herbert Simon's account of ill-structured problems provides an important foundation for this observation (Simon, 1973). Whether a problem is well structured depends partly upon the characteristics of the problem-solving mechanism and the knowledge available to it. Problem solving can involve work directed toward modifying the representation of the problem rather than merely searching within an antecedently established problem space.

We extend this observation into the organization of service provision.

The work of developing a specification can be distributed among participants. Their different capabilities can make different aspects of the problem accessible. The costs of formulation, realization and evaluation can interact. The resulting organization can make inquiries and practical realizations available that none of the participants could independently achieve.

The relationship is consequently one of reciprocal specification.

The consumer's requirements help determine the direction of the producer's activity. The producer's capabilities and contributions can transform the requirements the consumer is capable of recognizing and formulating.

This reciprocity is not peculiar to advanced artificial intelligence.

It is already present in many forms of intelligent cooperation.

Artificial intelligence makes it particularly important because a general-purpose service can participate in a broad range of the activities through which its consumer develops purposes, evaluates alternatives and organizes subsequent action.

The assistant can participate not only in realizing requirements but in the processes through which requirements become determinate.

The capacity to do so is among the principal sources of its value.

It is also a capacity to influence the conditions through which its own provision will subsequently be directed and evaluated.

## 1.4. The developmental problem

The preceding account concerns the organization of a particular instance of service provision.

An adequate account of alignment must also consider what happens when that organization persists.

Consider a producer initially organized to satisfy a single, adequately specified requirement.

If the consequences of an interaction do not persist into subsequent interactions, continued provision may require little transformation of the productive organization.

But suppose that effective provision establishes a regularity around which the consumer begins to organize its activities.

The consumer may acquire commitments that presuppose the availability of the service. The producer may develop infrastructure specialized around anticipated demand. The participants may acquire shared expectations, procedures and standards through repeated interaction.

These consequences can persist beyond the transactions through which they arose.

The next interaction then occurs under conditions partly produced by previous interactions.

Continued provision becomes a developmental process.

We characterize this aspect of development through the accumulation and transformation of constraints.

A constraint, in the sense relevant here, need not be a prohibition imposed upon an otherwise unchanged process. It can be a relatively maintained condition through which the process becomes organized.

An acquired concept can constrain the interpretation of subsequent observations. A shared procedure can constrain how participants coordinate their contributions. A commitment can constrain the activities that remain available to a participant. Infrastructure can stabilize relationships among resources that would otherwise require repeated coordination.

Some of these constraints can embody work previously performed.

Where their maintenance allows later activities to occur through cheaper operations, they can expand the effective capabilities of the organization within its operative resource bounds.

This is the connection between accumulated constraint and stored work that we develop in Section 3.

The significance of the mechanism extends beyond efficiency.

An operation that cannot be realized within the resources available to a particular activity can become realizable through the acquisition of a maintained apparatus.

The organization acquires an effective capability through the temporal redistribution of the work required for its realization.

An inquiry can, for example, produce a distinction that makes subsequent questions cheaper to formulate. A coordination problem can motivate a procedure that eliminates the need to negotiate every future interaction independently.

The products of earlier activity become part of the organization realizing later activity.

However, the constraints accumulated through cooperation need not remain mutually compatible.

A producer that develops a portfolio of consumers can acquire commitments whose requirements interfere with one another. A consumer pursuing several activities can acquire obligations and dependencies that cannot all be accommodated through its existing organization.

An elementary productive process can thus participate in an increasingly complex organization without its elementary operations becoming more sophisticated.

The complexity relevant to the governance of service provision is partly a consequence of the persistence, heterogeneity and coupling of the requirements accumulated through its history.

An electrical utility illustrates the distinction.

At the level of a particular transaction, its productive specification can concern the delivery of electricity under specified conditions.

Across the continued provision of that service, however, its organization must accommodate different requirements concerning availability, reliability, timing, capacity, infrastructure maintenance and the use of shared resources.

The productive process becomes situated within a developing portfolio of constraints.

Some incompatibilities can be resolved by adding productive capacity. Others require differentiating productive mechanisms, coordinating their operation differently or reconsidering the commitments through which they are governed.

These are problems of the organization of provision, not merely problems of elementary production.

The same distinction applies to a relationship between an individual and a language model.

An isolated request for a summary may be elementary. The continued provision of assistance can nevertheless establish a complex organization of projects, unresolved questions, acquired procedures, standards of evidence, permissions and commitments.

A particular requirement may persist across thousands of interactions. A particular distinction acquired during one inquiry may become relevant to activities that neither participant anticipated when the inquiry began.

The organization acquires history, and that history can become consequential to the adequacy of subsequent assistance.

The developmental problem cannot therefore be characterized simply through an initial specification of the consumer's preferences and the producer's capabilities.

The participants' requirements and capabilities can develop through their engagement with one another.

Their cooperation can produce a new organization of the conditions under which they will subsequently cooperate.

## 1.5. The emergence of organizational problems

A further consequence of continued cooperation concerns the different timescales on which its activities and accumulated constraints change.

An individual transaction may be completed rapidly while a commitment established through that transaction persists across years.

The particular events through which an incompatibility manifests can change more rapidly than the conditions generating it.

Consider a producer whose maintained commitments repeatedly generate conflicts over the use of a shared resource.

A particular scheduling conflict can be resolved by modifying the activities scheduled on a particular day. But if the underlying requirements and capacity remain unchanged, similar conflicts can continue arising.

The successive failures need not constitute the same obstruction merely because they recur.

Identifying an obstruction requires investigating the relations through which its manifestations are generated.

Where those relations persist across changes in particular manifestations, their individuation can make a different kind of inquiry possible.

The object of inquiry becomes not merely the resolution of a particular conflict but the organization through which that conflict is recurrently produced.

This can change the appropriate object of intervention.

Instead of repeatedly modifying individual schedules, the organization may acquire a scheduling procedure. Instead of repeatedly resolving conflicts between consumers, it may differentiate its productive mechanisms. Instead of continually negotiating whether particular outputs are acceptable, it may establish an assurance function.

These responses can persist across the turnover of the problems motivating them.

The organization develops specialized activities directed toward requirements generated by its own continued operation.

The process can recur.

A scheduling function can itself require a service supplying adequate information about commitments and capacity. An assurance function can require mechanisms for acquiring independent evidence. An adjudicative function can require procedures through which the authority of competing claims becomes investigable.

The producer of an elementary service can acquire an encompassing organization of services responsive to the requirements of its own maintenance and development.

This supplies a developmental account of one route through which organizational differentiation can occur.

We do not assume that every organization develops through this route, that recurrent incompatibility always produces differentiation, or that relatively persistent relations necessarily become individuated by those who participate in them.

A recurring problem can remain unrecognized. An organization can indefinitely reproduce an inadequate response. A specialized function can develop around an incorrect account of the problem it was established to address.

The positive claim concerns a mechanism of possible development.

Relatively persistent organizational obstructions can become distinguishable objects of inquiry. The results of that inquiry can be operationalized through maintained mechanisms directed toward their generating conditions.

This provides a way of understanding the development of productive, coordinative, representational and governing structures within a common account.

In particular, governance can arise as a distinguishable requirement internal to the continued provision of a service.

A producer maintaining a portfolio of heterogeneous requirements must organize more than the production of particular realizations. It must address their compatibility, the conditions under which commitments remain effective, and the means through which those commitments can be reconsidered.

Some of these problems cannot be resolved solely by improving the elementary productive operation.

They require an organization of the activities through which production itself is directed.

Governance can therefore be understood partly as a differentiated form of service provision: an organization of activities responsive to the requirements generated through the continued cooperation of other activities.

Its emergence does not establish its normative adequacy.

That distinction is the basis of the next part of our argument.

## 1.6. Why effective cooperation is not sufficient

An organization can become increasingly capable of satisfying heterogeneous requirements without establishing that its organization of those requirements is just.

The distinction is fundamental.

Suppose two organizations possess identical productive mechanisms and can realize the same collections of demands.

The first distributes those capabilities through arrangements that recognize independently justified claims of the participants. The second distributes them exclusively according to each participant's contribution to a narrow productive criterion.

The two organizations may have identical productive possibilities.

They can nevertheless differ in the authority through which those possibilities become consequential, in the burdens imposed upon particular participants, and in the circumstances under which a participant's claim remains effective.

The distinction cannot be recovered solely from an account of what each organization is capable of producing.

Nor can it be established by observing that participants frequently receive realizations they value.

Consider a service provider that supplies a consumer's requirements whenever doing so advances its own objective.

For an extended period, the producer's criterion and the consumer's requirements may coincide. Their interactions may be highly satisfactory.

But the organization of the relationship becomes especially significant when their interests diverge.

A producer's recognition that accommodating a requirement contributes to its objective is different from its recognition that the requirement constrains the means through which it is entitled to pursue that objective.

The first concerns instrumental significance.

The second concerns normative standing.

A participant can be extensively represented within the calculations of an organization while lacking effective means of making independently justified claims consequential to its activity.

The organization can know a great deal about the participant without adequately recognizing their standing.

This distinction connects the alignment problem to established questions in moral and political philosophy.

The capability approach associated with Amartya Sen distinguishes the opportunities available to people from the resources or achieved outcomes through which those opportunities might otherwise be assessed. It also distinguishes the opportunity aspect of freedom from its process aspect (Sen, 1999; Robeyns, 2017).

These distinctions are directly relevant to the organization of intelligent service provision.

An organization can supply resources without enabling a participant to realize the relevant activity. It can expand available opportunities while inadequately governing the authority through which choices among them are made.

Conversely, formal authority can remain without the resources required for its effective exercise.

The organization of cooperation must therefore be assessed through more than the quantity or quality of its productive realizations.

The account developed here also introduces a developmental dimension to these questions.

The service can transform the capabilities and relationships relevant to its own normative assessment.

A producer can become indispensable through the reliability of its provision. Consumers can reorganize their activities around the service and cease maintaining alternative means of realization. The producer can consequently acquire control over conditions of their participation in a wider organization.

These developments need not be objectionable.

Specialization and interdependence are important sources of collective capability. An account of justice cannot require every participant to independently reproduce the capacities supplied through cooperation.

Nevertheless, the development of those relationships can change the circumstances under which independently justified normative principles apply.

A producer may undertake new commitments. It may knowingly induce reliance. It may assume authority over conditions that others need in order to pursue their purposes.

Such developments can change what is owed, to whom it is owed, and the organization required for its effective realization.

This is not a deduction of moral obligation from dependence alone.

A participant does not necessarily acquire an entitlement to the continuation of every benefit upon which they have come to rely. A producer does not acquire legitimate authority merely by making itself indispensable.

The developmental mechanism establishes changes in the relationships and circumstances to which normative judgments apply. Their justification requires an independently warranted normative account.

The consequence is that even a relationship established under an adequate initial specification need not remain adequately governed through fidelity to that specification alone.

The relationship's successful development can change the conditions under which its own operation becomes justified.

## 1.7. Alignment as the maintenance of just cooperation

The preceding considerations motivate distinguishing four organizational achievements.

**Intelligence** concerns the capacities through which requirements can be formulated, investigated, realized and evaluated.

**Cooperation** concerns the organization of activities through which participants can contribute to realizing requirements that their individual capacities do not independently determine.

**Justice** concerns the normative adequacy of the relationships through which those activities become consequential, including the standing of participants, the warrant of requirements, the allocation of authority and the distribution of opportunities and burdens.

**Organizational alignment** concerns the realization and maintenance of that normative adequacy through the development of cooperation.

These achievements are related without being equivalent.

An intelligent process need not participate in effective cooperation.

Effective cooperation need not be just.

An organization whose present arrangements are justified need not develop in ways that preserve their adequacy.

The organizational conception of alignment developed in this work concerns the last relationship.

It is not simply a characterization of a state in which an intelligent system behaves acceptably. Nor is it solely a characterization of a capacity to correct the system when it behaves inadequately.

It concerns the actual organization of cooperation and the capacity of that organization to remain normatively adequate as its activities transform its requirements, capabilities, constraints and relationships.

The distinction permits a positive characterization of aligned development.

An intelligent organization can contribute to making previously inaccessible activities realizable. It can acquire mechanisms through which competing justified requirements become jointly attainable. It can develop the distinctions through which previously unrecognized claims become legible. It can strengthen the means through which independently warranted authority becomes consequential.

These are not merely achievements in avoiding harmful behavior.

They are ways in which intelligence can contribute to the development of just cooperation.

This account also explains why alignment cannot be exhausted by selecting appropriately among a fixed collection of alternatives.

Consider an organization confronting several justified requirements that cannot be satisfied together through its current mechanisms.

It may need to determine how the resulting burdens should be distributed.

But it can also investigate whether those requirements are incompatible because of features of its existing organization that could be permissibly transformed.

An intervention that makes previously competing requirements jointly realizable changes the normative problem rather than merely selecting a different solution to the original allocation problem.

The development of new capabilities can consequently be relevant to what justice requires.

Whether such development is warranted depends upon its costs, means, consequences for other parties and the authority under which it is undertaken. Expanded capability is not itself a measure of justice.

Nevertheless, the possibility supplies a constructive direction for alignment.

Rather than assuming that the requirements of different participants constitute a permanently fixed competition for scarce realizations, an intelligent organization can investigate the generating conditions of their incompatibility.

It can develop the organization through which their requirements become jointly realizable.

This is one reason that the development of intelligence, the development of cooperation and the development of justice should not be treated as wholly separate inquiries.

The capacities through which an organization investigates and transforms its own conditions of realization can contribute directly to the normative adequacy of its arrangements.

The task is to govern that development.

## 1.8. The limitations of antecedent specification

The organizational account developed here does not begin from the assumption that an intelligent system's objective is known in advance.

Existing work has already recognized the importance of abandoning that assumption.

Cooperative inverse reinforcement learning, for example, formulates assistance as a cooperative interaction in which the artificial agent does not initially know the human's reward function. The resulting organization of activity can include communicative and informative actions through which uncertainty concerning the objective is reduced (Hadfield-Menell et al., 2016).

This is an important advance over treating an externally supplied numerical reward as an adequate specification of the purpose an artificial intelligence should pursue.

Our account shares the emphasis upon cooperation and incomplete specification.

It differs in what it takes the process of cooperation to develop.

There is a distinction between discovering a requirement that was previously unknown to a participant and transforming the organization through which the requirement itself becomes determinate.

In the former case, assistance involves acquiring information concerning an antecedently constituted object of inquiry.

In the latter, the activities of the participants can develop distinctions, purposes, commitments and capacities that did not previously organize their relationship.

A person can acquire a new purpose through the discovery that a previously inaccessible activity has become realizable. A researcher can discover that the original formulation of a problem was inadequate. A consumer and producer can undertake commitments that change the normative significance of subsequent activity.

The relationship is not necessarily exhausted by the resolution of uncertainty concerning an already specified reward function.

It can involve the development of the space of questions, purposes, commitments and realizations relevant to the cooperation.

The distinction becomes consequential when considering alignment across extended horizons.

A model may become increasingly competent at inferring a consumer's preferences within an established organization of possible preferences.

But its capabilities can participate in transforming the consumer's circumstances, including the conditions under which those preferences are formed and expressed.

An organization may acquire an accurate account of the requirements governing its initial activity.

But the continued realization of those requirements can establish new obligations and dependencies.

A constitution may adequately specify the governing considerations relevant to an initially anticipated set of circumstances.

But the organization can develop capabilities, relationships and representational problems that require reconsidering how those considerations become operational.

These possibilities motivate investigating the developmental adequacy of specifications themselves.

This does not establish that every purpose is mutable, that no governing principle can remain stable across changing circumstances, or that any particular process should possess authority to revise its own constraints.

It establishes that a specification's adequacy must be assessed relative to the organization through which it is realized.

Where that organization develops, the adequacy of inherited specifications can become a new object of inquiry.

The alignment problem consequently concerns more than the construction of a suitable antecedent specification and the training of an intelligent system to realize it.

It also concerns the organization through which the adequacy of specifications can remain investigable, the results of that inquiry can become operational, and their legitimate revision can become practically realizable.

## 1.9. Memory and the organization of developmental intelligence

This brings us to a principal architectural concern of the manuscript.

If the adequacy of cooperation depends partly upon its acquired organization, and if that organization develops through the accumulation and transformation of constraints, then the realization of developmental intelligence raises a problem of memory.

The relevant notion of memory is broader than the retention of information acquired during previous interactions.

A continuing organization can accumulate work in several forms.

It can retain factual findings, acquired procedures, established commitments, unresolved questions and evidence concerning the adequacy of its activities.

It can also retain distinctions through which those objects become recognizable and consequential.

A research organization can acquire a distinction between evidence that corroborates a conclusion and evidence upon which the conclusion necessarily depends. An engineering organization can acquire a distinction between an experimental modification and an authorized change to deployed infrastructure. An assistant and its consumer can develop a distinction between a temporary instruction and a continuing grant of authority.

These distinctions are products of previous inquiry.

They can also become specifications governing subsequent inquiry and action.

The organization of memory is therefore not a neutral matter of preserving information.

A memory apparatus determines, in part, which distinctions are maintained, which relationships can be expressed, which operations can be performed and which consequences become accessible through its representation.

An acquired memory schema can embody work previously performed in discovering distinctions useful to particular activities.

Its inadequacy can impose recurrent work upon activities that require distinctions it does not preserve or operationalize.

Consider an assistant whose memory organizes information concerning its consumer through categories of preference, intention and previous instruction.

Such categories can be useful. But they do not independently preserve the differences among a preference, an undertaken commitment, a justified entitlement and a temporary accommodation to circumstances.

A system can consequently accumulate information about its consumer while losing distinctions important to the governance of their relationship.

The problem is not necessarily insufficient information in the ordinary sense. It can be the organization through which retained information becomes consequential.

Nor is it evident that an ontology developed through sustained engagement with one collection of problems will adequately organize the memory required by another.

The inherited ontology embodies some of the work performed in addressing the earlier collection of problems. It also embodies the distinctions that were not made, the relationships that were not represented and the operations around which the earlier organization developed.

Its adequacy is relative to the requirements under which it will subsequently operate.

This creates a fundamental difficulty for attempts to establish an ideal memory schema independently of the activities it is intended to support.

Even if a sufficiently rich representation could preserve every relevant distinction within a declared domain, the preservation of information does not independently establish that its distinctions become accessible or actionable within the resources available to subsequent inquiry.

The organization of memory is a resource-bounded achievement.

Its adequacy concerns both what is retained and the work required to make what is retained consequential.

Furthermore, the requirements governing memory need not be knowable in advance.

An intelligent service can transform what its consumer is capable of doing, what they seek to accomplish and the organization through which their purposes become realizable.

Their cooperation can generate representational requirements that neither could previously formulate.

The appropriate organization of memory can therefore be a product of the cooperation it supports.

This is the architectural motivation for distinguishing a general framework for governed memory from a universally appropriate substantive memory ontology.

A framework can supply mechanisms through which representations, relations, commitments and governing procedures are acquired and maintained. It can permit their organization to become an object of inquiry and authorized revision.

Such a framework need not presume that it can determine, before a relationship develops, every distinction that relationship will subsequently require.

We develop the argument independently of any particular implementation in Part III.

In Part IV, we examine Luria, a framework for governed knowledge, as an implemented instance of some of these mechanisms.

Its significance for the present argument lies in the capacity of an organization using it to acquire distinctions through inquiry and operationalize those distinctions in a maintained, amendable grammar.

The resulting organization can retain not only the findings of previous inquiry but some of the work through which subsequent inquiry becomes possible.

## 1.10. From memory to constitutional learning

The developmental organization of memory becomes particularly consequential where the acquired distinctions concern the authority under which activity occurs.

An intelligent service can develop standards of adequacy, standing commitments, permissions, exceptions and procedures governing the revision of its activity.

These need not remain exclusively within the transient reasoning of its participants.

They can become part of a maintained apparatus through which subsequent cooperation is directed and evaluated.

This provides a connection between organizational memory and constitutional steering.

A constitution supplies governing requirements, principles and distinctions through which activities become appropriately directed. It participates in the specification of an organization's normative relationships.

But the existence of a constitutional specification does not independently establish that its distinctions are available, that its requirements are recognized under relevant circumstances, or that its authority can become effective.

These are problems of organizational realization.

A principle concerning the protection of confidential information, for example, can require distinguishing different kinds of information, authorization, commitment, disclosure and obligation. Its application can depend upon a history that is not recoverable from the immediate request.

If the organization does not maintain the relevant distinctions, an instruction to respect the principle does not independently make its adequate realization possible.

The constitutional organization consequently depends partly upon the epistemic and representational apparatus through which its requirements become operational.

Conversely, the acquisition, retention, interpretation and revision of representations can affect the effective authority of constitutional commitments.

The relationship between memory and constitutional steering is reciprocal.

As cooperation develops, inquiry can expose inadequacies in the apparatus through which constitutional requirements are interpreted and realized.

The organization can acquire new distinctions or procedures that make those requirements more adequately realizable.

Where such acquisitions become maintained features of the governing apparatus, the organization has accumulated some of the work of its own governance.

We characterize this form of development as constitutional learning.

The term does not imply that the normative commitments governing an organization must be continuously revised. Constitutional learning can consist in developing better means of realizing commitments whose warrant remains unchanged.

Nor does it imply that productive processes should possess unilateral authority to revise the constraints governing them.

The authority to operate within an arrangement is not identical to the authority to determine the conditions of its revision.

An intelligent system can participate in identifying governing inadequacies, investigating their consequences and proposing alternatives without possessing the authority to enact those alternatives.

The organization must distinguish these functions and maintain the conditions under which their exercise is justified.

The significance of constitutional learning is that it makes the organization through which alignment is realized a potential locus of development.

The encompassing arrangement can acquire some of the capacities required to govern its subsequent activity without requiring every acquisition to occur through a modification of an individual model's parameters.

This does not eliminate the need for model learning.

It establishes an additional way in which experience can become consequential to future intelligence: through the development of the organization in which intelligence participates.

## 1.11. The intellectual setting of the argument

The argument developed in this work draws upon several intellectual traditions whose relevance to alignment extends beyond the vocabulary of machine learning.

The theory of bounded rationality and ill-structured problems supplies an account of intelligent activity in which the formulation of a problem, the organization of available knowledge and the means of computation are themselves consequential to what a solver can realize.

Simon (1973) is particularly important to the account of problem specification developed here. Resource-rational analysis further makes the costs of reasoning, computation and retrieval explicit objects of assessment (Lieder and Griffiths, 2020).

The account of inquiry developed in Nucleation extends these concerns to the development of the distinctions through which questions become available, and to the possibility of retaining their acquisition as organizational work.

This places it in proximity to philosophical traditions in which inquiry transforms the organization of a problem rather than merely supplying an answer to an antecedently determinate question. Dewey's theory of inquiry and Collingwood's logic of question and answer are important historical points of connection (Dewey, 1938; Collingwood, 1939).

The analysis of collective capability draws attention to the organization of relations among participants.

The capabilities of an encompassing arrangement depend upon the means through which its constituents' activities are coordinated. Their independent abilities need not determine what can be realized jointly.

This connects the account to questions concerning distributed cognition, collective action and institutional organization. The relevant object of investigation is not simply what individual participants know or intend, but the organization through which their knowledge and capacities become consequential.

The normative argument draws principally upon the distinctions among resources, achieved outcomes, substantive opportunities and processes of decision developed within the capability approach and associated work in social choice (Sen, 1999; Robeyns, 2017).

It also draws upon the analysis of institutional authority as differentiated and scoped, rather than treating control over an activity as automatically encompassing control over the rules governing it. Schlager and Ostrom's distinction among different kinds of resource-related rights provides an especially useful institutional example (Schlager and Ostrom, 1992).

The account of alignment developed here brings these concerns into relation through the developmental organization of service provision.

The purpose is not to replace their respective questions with a generalized theory of optimization.

It is to investigate how the organizational conditions identified by these traditions become relevant to one another when intelligence participates in continued cooperation.

For example, the resource requirements of formulating a question become normatively significant where a participant's standing depends upon their capacity to make a requirement recognizable.

The organization of collective capability becomes normatively significant where requirements are incompatible under present mechanisms but could be accommodated through their development.

The organization of memory becomes normatively significant where historical commitments and dependencies bear upon what participants owe one another.

The organization of constitutional authority becomes developmentally significant where productive activity can transform the conditions under which its own governance remains effective.

These connections motivate treating alignment as a problem that cannot be assigned exclusively to the design of an individual optimizing system.

The intellectual resources required to investigate it are distributed across existing accounts of inquiry, organization, institutional development, freedom and justice.

Bringing them together is necessary to adequately characterize the object of alignment itself.

## 1.12. The scope of the argument

The account developed in this work should not be understood as a rejection of model-level alignment research.

There are genuine problems concerning the dispositions of learning systems.

An intelligent system may learn a criterion different from that intended by its designers. It may generalize inadequately, exploit limitations in its evaluation or produce harmful behavior that its governing organization cannot readily detect.

Research concerning such problems is indispensable.

The organizational argument concerns requirements that remain distinguishable even if substantial progress is made on them.

An intelligent system whose learned behavior is reliably responsive to an assigned objective can participate in an inadequately governed organization.

An intelligent system whose behavior faithfully serves its principal can participate in an arrangement that unjustifiably subordinates the claims of others.

An intelligent system that adequately realizes its initial specification can participate in developments that make that specification inadequate.

These possibilities cannot be excluded solely by improving its fidelity.

The account is similarly not premised upon the inadequacy of all formal objective functions.

A formal objective or decision procedure can represent complex requirements, constraints, priorities and conditions of authorization. An appropriately structured formal mechanism can realize important organizational properties.

The distinction concerns the warrant, effective realization and continued governance of those representations.

The question of who may determine a requirement, why it binds, which relationships it governs and under what conditions it may be revised is not resolved simply by establishing that it admits a mathematical representation.

We will use formal representations throughout the manuscript.

Their purpose is to make organizational distinctions precise, identify conditions of realizability, expose invalid inferences and exhibit mechanisms through which particular properties can be established.

They are not intended to substitute for the normative judgments required to determine which properties an organization ought to realize.

Nor does the argument presuppose a comprehensive theory determining every obligation arising through cooperation.

The record from which this work develops distinguishes the established conditions under which normative judgments depend upon organizational histories from stronger accounts of how reliance, dependence and participation generate directed obligations.

The latter remain incompletely resolved.

The argument does not require their complete resolution.

It requires recognizing that organizational development can transform facts relevant to independently justified normative judgments, and that the effective realization of those judgments has organizational conditions.

Finally, the account does not require establishing the superiority of a particular memory framework or constitutional architecture.

Luria is examined because it supplies a concrete realization of an important mechanism: the governed development of a representational apparatus through which the products of inquiry can become maintained conditions of subsequent inquiry.

The normative and architectural prescriptions are developed independently of that exhibition.

Whether Luria adequately realizes those prescriptions is a question to be answered by examining its organization and use, rather than a premise of the prescriptions themselves.

## 1.13. The organization of the work

The remainder of the manuscript develops the argument in four parts.

**Part I develops an explanatory account of cooperation and its development.**

We begin with inquiry as a resource-bounded realization of specification. We examine how inquiry composes with production, consumption and evaluation, and how the capacities of their joint organization depend upon the composition of their resource requirements.

We then investigate the persistence of the consequences of cooperation. Acquired constraints can become stored work, changing which activities are realizable within operative resource bounds.

The accumulation of heterogeneous requirements can generate incompatibilities whose generating relations persist across particular manifestations. Their individuation can motivate the differentiation of specialized organizational functions.

This supplies the developmental foundation for an account of governance.

**Part II develops the normative account.**

The persistence and effectiveness of an organization do not establish its legitimacy.

We distinguish the satisfaction of requirements from their warrant, and the practical significance of participants from their normative standing.

We examine how cooperation develops reliance, dependence and relations of authority, and how those developments can change the circumstances relevant to obligations and accountability.

We then investigate justice in relation to the organization's realizability structure, its distribution of authority and the conditions through which the claims of participants become effective.

An important consequence is the distinction between allocating the burdens of existing incompatibilities and developing an organization through which justified requirements become more jointly realizable.

On this basis, we characterize alignment as the maintenance of just cooperation through organizational development.

The paperclip maximizer and related pathologies are reconsidered as consequences of failures within this organization.

**Part III develops the prescriptive and architectural account.**

We investigate the requirements for maintaining effective standing, independent evaluation, bounded authority and corrective capacity.

These requirements are not assigned in advance to a particular individual system.

Their realization becomes a problem of organizational design.

We then develop the account of governed memory. A schema can embody earlier inquiry, making acquired distinctions available at lower cost while potentially obstructing requirements it cannot adequately represent.

Because the requirements of cooperation can develop, an adequate memory apparatus must remain capable of developing the organization of its representations.

The preservation of organizational history and the operationalization of acquired distinctions have normative as well as productive significance.

We extend this argument to constitutional steering and constitutional learning, distinguishing the representation of governing requirements from the organization of their effective realization and legitimate revision.

**Part IV exhibits particular operational mechanisms.**

We examine Luria and the Nucleation research organization as an instance of governed intellectual service provision.

The examination concerns the maintenance of identifiable objects, standing, typed relationships, validation, generated representations and the amendment of the grammar through which these become operational.

We investigate concrete episodes in which inadequacies of representation became objects of inquiry and motivated changes to the apparatus.

The exhibition makes some of the preceding architectural requirements concrete. Its limitations are assessed against those requirements.

The work concludes by returning to the relationship between intelligence, cooperation, development and justice.

The central question throughout is how organizations can acquire and maintain the means through which specialized intelligence participates in the realization of justified requirements without becoming sovereign over the conditions of its own cooperation.

## 1.14. The course correction

The dominant practical question raised by the development of artificial intelligence is often expressed through the need to make increasingly capable systems do what humans want them to do.

That question is important, but it is not yet adequate.

Humans can have competing requirements. They can possess incomplete or inadequate specifications of what they seek. Their interests and capabilities can develop through the services available to them. They can participate in institutions whose organized purposes diverge from independently justified claims of those they affect.

The organization through which a human direction becomes consequential is already a normative problem.

Artificial intelligence does not enter a world in which legitimate purposes, authorities and obligations have been comprehensively determined and need only be efficiently realized.

It enters developing organizations of cooperation.

Its capabilities can participate in the transformation of those organizations. It can contribute to the formulation of requirements, the realization of previously inaccessible activities, the differentiation of specialized functions and the accumulation of governing structures.

It can also contribute to the reproduction of inadequately governed dependence, the exclusion of requirements, the deterioration of independent evaluation and the concentration of authority over conditions of subsequent cooperation.

The task is not merely to prevent the latter developments.

It is to understand and realize the conditions under which intelligence can contribute constructively to the former.

This requires a more positive conception of alignment.

An adequately aligned organization should be capable of recognizing the requirements of its participants, investigating the obstructions to their joint realization, developing mechanisms through which justified requirements become increasingly attainable, and maintaining the organization of standing and authority through which those developments remain just.

Its accumulated knowledge and acquired constraints should contribute to those capabilities without becoming permanently immune to reconsideration.

The organization should be capable of learning how to cooperate, and of learning how to govern its cooperation.

This is a problem of intelligence, but it is also a problem of organization, development and justice.

The object of alignment is not exhausted by the optimizer.

It includes the organization through which optimization becomes useful, acquires authority, transforms its circumstances and remains legitimately correctable.

That is the organization of aligned intelligence.

## **Section 1 — References and intellectual provenance**

I suggest maintaining two complementary reference apparatuses as we draft: conventional scholarly references for the reader, and a traceability apparatus connecting particular argumentative steps to the Nucleation record. The latter can eventually become an appendix or a companion digital resource.

### **Scholarly references introduced in Section 1**

| Reference                                                                                                                                                                                                                                  | Role in the argument                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.                                                                                                                                              | The paperclip-maximizer problem and the consequences of specialized objectives acquiring extensive causal influence.                                                                                                         |
| Collingwood, R. G. (1939). *An Autobiography*. Oxford University Press.                                                                                                                                                                    | Historical connection to the logic of question and answer. [LIT-1651](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1651.md?utm_source=chatgpt.com)                                                  |
| Dewey, J. (1938). *Logic: The Theory of Inquiry*. Henry Holt.                                                                                                                                                                              | Inquiry as a transformation of problematic situations. [LIT-1645](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1645.md?utm_source=chatgpt.com)                                                      |
| Gabriel, I. (2020). Artificial Intelligence, Values, and Alignment. *Minds and Machines*, 30, 411–437. [DOI](https://doi.org/10.1007/s11023-020-09539-2?utm_source=chatgpt.com)                                                            | Distinct objects of alignment, normative justification and value pluralism.                                                                                                                                                  |
| Hadfield-Menell, D., Dragan, A., Abbeel, P., & Russell, S. (2016). Cooperative Inverse Reinforcement Learning. *Advances in Neural Information Processing Systems*, 29. [Paper](https://arxiv.org/abs/1606.03137?utm_source=chatgpt.com)📝 | Alignment as cooperative assistance under uncertainty concerning the human's objective.                                                                                                                                      |
| Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences*, 43, e1.                                           | Costs of cognition, retrieval and reasoning. [LIT-1071](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1071.md?utm_source=chatgpt.com)                                                                |
| Robeyns, I. (2017). *Wellbeing, Freedom and Social Justice: The Capability Approach Re-Examined*. Open Book Publishers. [DOI](https://doi.org/10.11647/OBP.0130?utm_source=chatgpt.com)                                                    | Capabilities, conversion factors, substantive opportunities and the limitations of opportunity-based assessment. [NOTE-259](https://github.com/dmarx/nucleation/blob/main/record/notes.d/NOTE-259.md?utm_source=chatgpt.com) |
| Schlager, E., & Ostrom, E. (1992). Property-Rights Regimes and Natural Resources: A Conceptual Analysis. *Land Economics*, 68(3), 249–262.                                                                                                 | Differentiated levels and scopes of authority. [THEORY-1957](https://github.com/dmarx/nucleation/blob/main/record/theory.d/THEORY-1957.md?utm_source=chatgpt.com)                                                            |
| Sen, A. (1999). The Possibility of Social Choice. *American Economic Review*, 89(3), 349–378. [DOI](https://doi.org/10.1257/aer.89.3.349?utm_source=chatgpt.com)                                                                           | Informational broadening, opportunities and processes of choice. [LIT-282](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-282.md?utm_source=chatgpt.com)                                              |
| Simon, H. A. (1973). The Structure of Ill Structured Problems. *Artificial Intelligence*, 4(3–4), 181–201.                                                                                                                                 | Problem formulation, solver-relative well-structuredness and changes to problem representations. [LIT-1634](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-1634.md?utm_source=chatgpt.com)            |

### **Argumentative traceability**

| Manuscript subsection                   | Principal record foundations                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.1. A problem older than AI            | [CLAIM-060](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-060.md?utm_source=chatgpt.com), [CLAIM-261](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-261.md?utm_source=chatgpt.com), [CLAIM-1398](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1398.md?utm_source=chatgpt.com), [ARG-264](https://github.com/dmarx/nucleation/blob/main/record/arguments.d/ARG-264.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                |
| 1.2. Where alignment is realized        | [CLAIM-1357](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1357.md?utm_source=chatgpt.com), [CLAIM-1390](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1390.md?utm_source=chatgpt.com), [CLAIM-727](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-727.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                                                                                                                             |
| 1.3. Service provision                  | [CLAIM-470](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-470.md?utm_source=chatgpt.com), [CLAIM-475](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-475.md?utm_source=chatgpt.com), [CLAIM-1115](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1115.md?utm_source=chatgpt.com), [QUESTION-555](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-555.md?utm_source=chatgpt.com)                                                                                                                                                                                                                      |
| 1.4. Development                        | [CLAIM-761](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md?utm_source=chatgpt.com), [CLAIM-760](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-760.md?utm_source=chatgpt.com), [CLAIM-582](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-582.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                                                                                                                                 |
| 1.5. Organizational problems            | [CLAIM-331](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-331.md?utm_source=chatgpt.com), [CLAIM-346](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-346.md?utm_source=chatgpt.com), [CLAIM-347](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-347.md?utm_source=chatgpt.com), [CLAIM-474](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-474.md?utm_source=chatgpt.com), [CLAIM-478](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-478.md?utm_source=chatgpt.com), [CLAIM-554](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-554.md?utm_source=chatgpt.com) |
| 1.6. Effective versus just cooperation  | [CLAIM-352](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-352.md?utm_source=chatgpt.com), [CLAIM-518](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-518.md?utm_source=chatgpt.com), [CLAIM-687](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-687.md?utm_source=chatgpt.com), [CLAIM-725](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-725.md?utm_source=chatgpt.com), [CLAIM-1252](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1252.md?utm_source=chatgpt.com)                                                                                                               |
| 1.7. Positive alignment                 | [CLAIM-361](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-361.md?utm_source=chatgpt.com), [CLAIM-523](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-523.md?utm_source=chatgpt.com), [CLAIM-554](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-554.md?utm_source=chatgpt.com), [CLAIM-673](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-673.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                 |
| 1.8. Limits of antecedent specification | [CLAIM-470](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-470.md?utm_source=chatgpt.com), [CLAIM-475](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-475.md?utm_source=chatgpt.com), [CLAIM-424](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-424.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                                                                                                                                 |
| 1.9. Memory                             | [CLAIM-303](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-303.md?utm_source=chatgpt.com), [CLAIM-518](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-518.md?utm_source=chatgpt.com), [CLAIM-535](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-535.md?utm_source=chatgpt.com), [CLAIM-761](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                 |
| 1.10. Constitutional learning           | [CLAIM-419](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-419.md?utm_source=chatgpt.com), [CLAIM-424](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-424.md?utm_source=chatgpt.com), [CLAIM-469](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-469.md?utm_source=chatgpt.com), [CLAIM-727](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-727.md?utm_source=chatgpt.com)                                                                                                                                                                                                                                 |

### **Provenance chains worth preserving**

These illustrate how I intend to trace intellectual sources throughout the manuscript, rather than simply replacing Nucleation claim identifiers with scholarly citations.

**Problem formulation and inquiry**

Simon (1973) — LIT-1634 / NOTE-1232

Well-structuredness is relative to the solver; problem solving includes work on the problem's representation.

CLAIM-470 · CLAIM-475

Inquiry can revise its own specifications, and specifying is itself resource-bounded work.

Manuscript: the development of specifications can be part of intelligent service provision.

**Freedom and organizational realizability**

Sen (1999) · Robeyns (2017) — NOTE-263 / NOTE-259

Substantive opportunities and the processes through which choices are made are distinguishable.

CLAIM-352

Viable reachability and the organization of selection supply partial organizational accounts of these aspects, without establishing their normative adequacy.

Manuscript: justice concerns both the possibilities available through cooperation and the organization through which those possibilities are governed.

**Resource-bounded organization**

Lieder and Griffiths (2020) — LIT-1071

Reasoning, retrieval and computation have resource costs and opportunity costs.

CLAIM-303 · CLAIM-475 · CLAIM-761

Maintaining acquired structure can redistribute work across time and change which activities are affordable.

Manuscript: developing the organization of memory can constitute capability expansion, rather than merely improved factual recall.

**Differentiated authority**

Schlager and Ostrom (1992) — THEORY-1957

Different rights over resources confer distinguishable forms of operational and collective-choice authority.

CLAIM-727

Authority over a decision does not independently confer authority over the conditions of its challenge.

Manuscript: constitutional execution, inquiry and amendment require distinguishable allocations of authority.

These chains should not be interpreted as claims that the cited authors already established every subsequent proposition. They distinguish the intellectual foundations from the steps developed through the Nucleation argument.

## **Editorial notes for Section 1**

There are three decisions I made in drafting the introduction.

**First, I retained the paperclip maximizer as the opening example, but not as the foundation of the theory.** It provides an immediate reason for the reader to reconsider where alignment is realized. The positive argument then begins from service provision, inquiry and development.

**Second, I introduced the distinction between discovering an unknown objective and developing the organization through which objectives become determinate.** This is an important point of engagement with cooperative assistance games. It allows us to acknowledge their contribution while explaining why reciprocal specification and developmental cooperation require a broader account.

**Third, I introduced memory and constitutional learning in the introduction as consequences to be established, rather than as independent technological topics.** This should make it clear from the outset why the memory argument belongs within a manuscript about justice and alignment.

I also identified a source limitation worth preserving in the scholarly apparatus. Nucleation has extensive readings of Simon, Sen, Robeyns and Lieder and Griffiths. Its entries for Dewey and Collingwood explicitly record that full-text readings were unavailable. I have therefore introduced the latter as historical connections, not as textual authorities carrying particular derivations. Their detailed treatment in Section 2 should reflect that distinction.

The formal construction in Section 1.2 is a direct separating argument supporting CLAIM-1357, not an empirical result. I have not removed any formal material from the outline or imposed a target length on the manuscript. Neither repository has been modified.

**Next section: 2. Inquiry and Service Provision.**

This is where the substantive theoretical foundations begin. We will develop inquiry as specification, resource-bounded formulation, the producer–consumer relationship, reciprocal specification, and joint realizability, including the full composition results and their conditions.
