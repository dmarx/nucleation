<!-- scratch/manuscripts/organizational-origins-of-misalignment/motivating/early-drafts/A37-justice-and-standing-16-6.md -->

<!-- Verbatim from the exchange "Propose Executive Summaries" (ChatGPT; https://chatgpt.com/share/6b0f8b4e-5c38-83ea-b81a-3f2cbf62c123, identical for these turns in the branch https://chatgpt.com/share/6b1049fa-e738-83e8-84fa-235b16645a26): A37, at the owner's U19 on Section 16.6, the normative argument from justice and standing. Decoded transcript 6b0f8b4e-5c38-83ea-b81a-3f2cbf62c123.txt, A37 lines 16091-16683. Text exactly as the transcript gives it, nothing trimmed. ChatGPT's (A's) voice in A turns, the owner's in U turns; neither is the record's. -->

===== A37 (assistant) 2026-11-30 19:24 UTC =====
Yes. I think this is the point at which the manuscript can make a substantially stronger normative argument, rather than treating the preservation of governing capacity primarily as a precaution against technological dependence.

Our developmental account explains how continued service provision generates new organizational relationships. Our account of justice can explain why the development of those relationships can change **what the participants owe one another, whose claims must become consequential, and what constitutes adequate provision.**

This is important because it means that the normative specification of an intelligent service need not remain invariant as the service develops. Even where its original purpose remains unchanged, its successful realization can bring about circumstances in which additional obligations arise.

The alignment problem is therefore not exhausted by remaining faithful to the requirements under which a service was originally established.

## 1. Effective provision can change the normative structure of a relationship

Consider the following progression.

<box border radius="lg" padding={3} gap={2}>
  {#each [{t:"Reliable provision",s:"A producer repeatedly satisfies a consumer's requirements."},{t:"Accumulated reliance",s:"The consumer reorganizes its activities around the availability of the service."},{t:"Developmental dependence",s:"The consumer acquires capabilities and commitments that presuppose continued provision."},{t:"Asymmetric control",s:"The producer acquires influence over conditions of the consumer's activity."},{t:"Normative reconsideration",s:"New questions arise concerning obligations, standing, discretion and accountability."}] as x,i}
    <box padding={2} gap={1}>
      **{x.t}**
      <caption>{x.s}</caption>
    </box>
    {#if i<4}<box align=center><icon name="arrow-down" color="secondary"/></box>{/if}
  {/each}
  <caption>A possible developmental mechanism, not an inevitable sequence or a deduction of moral obligations from dependence alone.</caption>
</box>

The important connection is that the producer's success can transform the circumstances under which its conduct must subsequently be evaluated.

A discretionary contribution can become something upon which others organize their lives. A service initially offered as a convenience can become infrastructure. A producer originally exercising private discretion can acquire control over essential conditions of others' participation.

The relevant normative relationships may consequently differ from those obtaining when the service was established.

This connects directly to several parts of the record:

| Record entry | Contribution |
|---|---|
| [CLAIM-518](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-518.md) — Active | Normative judgments can depend on the history of a relationship, not merely its present state. |
| [CLAIM-687](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-687.md) — Active | Accountability should ordinarily rise with the indispensability of an arrangement. |
| [CLAIM-703](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-703.md) — Active | Changing someone's circumstances can create genuine obligations, even when the circumstances were wrongfully produced. |
| [CLAIM-1212](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1212.md) — Proposed | Reliance can generate operative obligations, but genuine normative obligations require additional warrant. |
| [CLAIM-1284](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1284.md) — Proposed | Norms can become stabilized through the reliance their operation produces. |

The fourth distinction is essential. We must not infer that every dependency creates an entitlement to continued service.

That would allow consumers to manufacture obligations merely by becoming dependent on discretionary contributions, or producers to manufacture authority by making themselves indispensable.

The stronger defensible argument is that **the development of a service relationship can change the facts upon which independently justified normative judgments depend.**

## 2. The emergence of standing

I think we should distinguish three senses in which standing can emerge through organizational development.

| Form of standing | Developmental mechanism |
|---|---|
| **Operational standing** | A participant acquires maintained eligibility to make requirements consequential within an organization. |
| **Relational normative standing** | Commitments, entrusted authority, induced reliance or other normatively relevant relationships can establish claims upon another participant's activity. |
| **Moral standing** | A participant is owed consideration for their own sake, independently of their instrumental significance to an organization. |

The first two are particularly important to the producer–consumer game.

A consumer can become operationally significant because a producer establishes a continuing relationship with them. Their requirements become part of the producer's allocation of resources, coordination procedures and standards of adequacy.

But operational standing and justified standing can come apart.

A large customer might exercise substantial influence because of its contribution to revenue, while a smaller customer with a justified claim receives little consideration. Conversely, an organization might recognize a consumer's entitlement while failing to maintain the means through which that entitlement becomes consequential.

The record's proposed [TERM-174](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-174.md) explicitly distinguishes asserted claims, operational standing, effective authority and moral standing.

This provides a bridge between our descriptive account of constraint accumulation and our normative account of justice.

**The organization through which claims acquire practical significance can develop, but the resulting distribution of significance does not establish its own legitimacy.**

That is also why we should not describe the emergence of relational standing as necessarily the emergence of moral standing itself. A person may have possessed moral standing throughout, while the development of a service relationship creates new, directed obligations toward them.

## 3. Justice as a problem of organizational realizability

This allows us to return to the compatibility complex introduced in Section 6.

Recall that the complex characterizes which collections of demands can be jointly realized through an organization's current mechanisms.

\[
\mathcal C(O;D)=
\left\{
J\subseteq D:
\mathcal R(O)\cap
\bigcap_{i\in J}A_i\ne\varnothing
\right\}.
\]

This gives us an account of organizational frustration. But it does not yet give us an account of justice.

We still need to establish:

- Which demands deserve recognition.
- Which incompatibilities can be relieved through organizational development.
- How unavoidable burdens should be distributed.
- Who has standing in the determination of those burdens.
- Whether the organization maintains the means of reconsidering its decisions.

These questions connect to the distinction drawn in [CLAIM-352](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-352.md) between Sen's opportunity and process aspects of freedom.

The opportunities available to participants and the organization through which choices among those opportunities are made are separate objects of normative assessment.

We can consequently distinguish four dimensions of justice within a developing service organization.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **Realizability**
    <caption>Which justified requirements can the organization accommodate together?</caption>
    Can its mechanisms be developed to relieve existing incompatibilities?
  </box>
  <divider/>
  <box gap={1}>
    **Allocation**
    <caption>How are the benefits and burdens of cooperation distributed?</caption>
    Which participants bear the costs of remaining incompatibilities?
  </box>
  <divider/>
  <box gap={1}>
    **Standing**
    <caption>Whose claims have independently justified significance?</caption>
    Through which arrangements can those claims constrain collective activity?
  </box>
  <divider/>
  <box gap={1}>
    **Development**
    <caption>How does cooperation change future opportunities, dependencies and governing capacities?</caption>
    Does its continuation preserve the conditions of justified cooperation?
  </box>
</box>

These are not proposed as an exhaustive theory of justice. They identify dimensions of justice that our organizational framework makes separately investigable.

An organization can improve along one dimension while deteriorating along another.

This is precisely the kind of separation that makes a positive organizational account of alignment possible.

## 4. Justice concerns expanding possibilities, not merely adjudicating scarcity

There is a particularly interesting consequence of connecting justice to the compatibility complex.

Many discussions of justice begin from an established set of feasible alternatives and investigate how an appropriate choice among them should be made.

Our developmental account introduces another question:

**Can the organization develop in ways that make previously incompatible justified requirements jointly realizable?**

Consider a service supplying computing resources to three consumers.

Initially, its infrastructure cannot satisfy their requirements simultaneously.

<grid columns={2} gap={3}>
  <grid-item>
    <box border radius="lg" padding={2} gap={2}>
      <svg viewBox="0 0 150 135" width="100%">
        <path d="M75 25 L25 105 L125 105 Z" fill="none" stroke="#64748b" strokeWidth="2"/>
        {#each [{x:75,y:25,n:"A"},{x:25,y:105,n:"B"},{x:125,y:105,n:"C"}] as p}
          <circle cx={p.x} cy={p.y} r="16" fill="#64748b" fillOpacity=".16" stroke="#64748b"/>
          <text x={p.x} y={p.y+4} textAnchor="middle" fontSize="11" fill="currentColor">{p.n}</text>
        {/each}
        <text x="75" y="73" textAnchor="middle" fontSize="9" fill="#d97706">Conflict</text>
      </svg>
      **Justice under existing constraints**
      <text size="sm">Determine an appropriate allocation of scarce capacity and justify whose requirements remain unmet.</text>
    </box>
  </grid-item>
  <grid-item>
    <box border radius="lg" padding={2} gap={2}>
      <svg viewBox="0 0 150 135" width="100%">
        <path d="M75 25 L25 105 L125 105 Z" fill="#0d9488" fillOpacity=".15" stroke="#0d9488" strokeWidth="2"/>
        {#each [{x:75,y:25,n:"A"},{x:25,y:105,n:"B"},{x:125,y:105,n:"C"}] as p}
          <circle cx={p.x} cy={p.y} r="16" fill="#0d9488" fillOpacity=".19" stroke="#0d9488"/>
          <text x={p.x} y={p.y+4} textAnchor="middle" fontSize="11" fill="currentColor">{p.n}</text>
        {/each}
        <text x="75" y="73" textAnchor="middle" fontSize="9" fill="#0d9488">Jointly feasible</text>
      </svg>
      **Justice through organizational development**
      <text size="sm">Develop mechanisms through which previously competing justified requirements can be accommodated together.</text>
    </box>
  </grid-item>
</grid>

The second response does not eliminate the need for the first. Additional infrastructure may itself require resources whose allocation raises questions of justice.

Nevertheless, it identifies a distinct normative possibility.

Instead of treating every conflict as a permanent competition among interests, an organization can investigate whether the conflict is a consequence of its present organization and whether a different organization would relieve it.

This draws directly upon the established results:

- CLAIM-347: relief as enlargement of the compatibility complex.
- CLAIM-361: relief must be assessed against the same original demands.
- CLAIM-554: differentiation can relieve structural frustration.
- CLAIM-1121: developmental relief requires changing mechanisms, rather than merely adding restrictions to fixed dynamics.

The normative extension is that **the capacity to develop more accommodating arrangements can itself be relevant to what justice requires**, given independently justified claims, feasible alternatives and proportionate costs.

This is much more constructive than treating alignment as a mechanism for negotiating unavoidable trade-offs among fixed preferences.

Sometimes the appropriate response to competing requirements is to develop a system in which they no longer compete.

---

## 5. Effective provision is not sufficient for just provision

We can now formulate a stronger relationship between service provision and alignment.

Suppose a producer supplies a heterogeneous population of consumers. It recognizes their different requirements and develops increasingly specialized mechanisms for satisfying them.

This is an organizational achievement. It does not independently establish alignment.

The producer could allocate its capabilities according to profitability, coercive leverage, consumer dependence or some other criterion that systematically excludes justified claims.

There are several distinct achievements here.

| Achievement | What it establishes |
|---|---|
| Legibility | The producer can recognize different requirements. |
| Productive competence | The producer can realize appropriate responses. |
| Joint realizability | Requirements can be accommodated together. |
| Operational standing | Particular requirements are eligible to influence activity. |
| Normative warrant | There are justified reasons for those requirements to constrain activity. |
| Normative efficacy | Justified requirements can actually become consequential. |

A producer can achieve the first three while failing the latter three.

It can know a great deal about its consumers, possess the capacity to accommodate them and nevertheless organize its activities around a criterion that prevents their justified claims from becoming consequential.

This is the insight developed in the proposed [CLAIM-1252](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1252.md): standing concerns what an agent is entitled to optimize, not merely which interests appear within its objective.

Consider two otherwise identical AI service providers.

One recognizes a consumer's needs insofar as accommodating those needs advances its commercial objectives.

The other is additionally governed by justified commitments to consumers that remain effective when accommodating them ceases to advance those objectives.

Both might produce identical outputs under ordinary circumstances.

Their difference becomes visible when the producer's objective and the consumer's justified claims diverge.

That is an important separating case for alignment.

**An aligned relationship is not merely one in which the interests of different participants happen to coincide. It is one in which justified claims can remain consequential when those interests diverge.**

This gives independent governance a positive normative foundation.

It is not merely a means of preventing defective optimization. It is a means of realizing the standing of participants whose claims cannot appropriately be made contingent upon the success of the optimizer's purpose.

## 6. Standing does not require direct control

There is another important qualification from the record.

The producer need not give every consumer direct authority over its operations to respect their standing.

The owner's correction recorded in [CLAIM-1320](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1320.md) distinguishes direct authority from the effective weight of justified claims.

A participant's standing can be realized through representation, contractual protections, independently authorized evaluators, regulatory institutions and other arrangements.

This gives us three distinct possible relationships.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **Instrumental recognition**
    <row align=center gap={1}>
      <box flex={1} border radius="md" padding={2} align=center>
        <text size="sm">Consumer's interests</text>
      </box>
      <icon name="arrow-right" color="secondary"/>
      <box flex={1} background="surface-secondary" radius="md" padding={2} align=center>
        <text size="sm">Producer's objective</text>
      </box>
    </row>
    <caption>Interests matter through their contribution to the producer's criterion.</caption>
  </box>
  <divider/>
  <box gap={1}>
    **Direct normative authority**
    <row align=center gap={1}>
      <box flex={1} border radius="md" padding={2} align=center>
        <text size="sm">Consumer's justified claim</text>
      </box>
      <icon name="arrow-right" color="secondary"/>
      <box flex={1} border radius="md" padding={2} align=center>
        <text size="sm">Producer's permitted activity</text>
      </box>
    </row>
    <caption>The consumer possesses an applicable power or entitlement.</caption>
  </box>
  <divider/>
  <box gap={1}>
    **Represented normative authority**
    <box border radius="md" padding={2} align=center>
      <text size="sm">Consumer's justified claim</text>
    </box>
    <box align=center><icon name="arrow-down" color="secondary"/></box>
    <box background="surface-secondary" radius="md" padding={2} align=center>
      <text size="sm">Independently justified governing arrangement</text>
    </box>
    <box align=center><icon name="arrow-down" color="secondary"/></box>
    <box border radius="md" padding={2} align=center>
      <text size="sm">Producer's permitted activity</text>
    </box>
    <caption>Standing becomes effective through an appropriately organized institution.</caption>
  </box>
</box>

This matters for AI alignment because it avoids conflating alignment with maximizing direct user control.

Consumers can have incompatible requirements. Some requirements may be unjustified. Some decisions legitimately belong within the discretion of producers or other parties.

An adequately aligned organization must maintain the means of adjudicating these relationships, not merely grant greater influence to everyone indiscriminately.

## 7. From standing to normative efficacy

This is where I think Nucleation's established formal and organizational work makes a particularly distinctive contribution.

Recognizing someone's standing is not equivalent to realizing it.

The three achievements established in CLAIM-523 supply a concrete account of what its effective realization requires.

| Necessary achievement | Application to standing |
|---|---|
| Legibility | The organization can recognize the participant's relevant claim. |
| Volitional efficacy | The claim can influence the organization's activity through an appropriate channel. |
| Correctability | A fitting response remains realizable within the available resources and deadline. |

This permits us to characterize an important form of organizational misalignment without presupposing that an individual participant is malicious, uncooperative or deliberately disregarding others.

An organization can acknowledge a claim while possessing no effective mechanism through which it can change its behavior.

It can possess an appropriate corrective procedure while allowing that procedure's effective operation to deteriorate.

It can recognize consumers through the categories relevant to its own productive objectives while failing to recognize distinctions through which their independent claims become legible.

The Active CLAIM-403 establishes separations among admission, recognition, credibility, uptake and participation in revising the standards of uptake.

These distinctions are directly relevant to justice.

Increasing the number of consumers who can submit complaints does not independently establish that their standing has become more effective. Their contributions must also be capable of receiving appropriate interpretation and becoming consequential.

This gives us an implementation-independent requirement for a governed epistemic apparatus.

Such an apparatus should help maintain the distinctions, evidence and relationships through which justified claims can be represented, investigated and made consequential.

Luria can subsequently be examined against that requirement.

---

# Proposed replacement for Section 16.6

I would substantially expand the existing subsection and retitle it to emphasize justice and standing. It should become the principal normative bridge between the developmental theory and our prescriptions for alignment.

<WritingBlock id="98526" variant="document">### 16.6. Govern the development of dependence, standing and normative efficacy

Intelligent service provision can transform the capacities, requirements and relationships of those who participate in it.

The resulting dependence can be a valuable consequence of specialization. An organization can acquire capabilities through cooperation that none of its participants could independently maintain. Justice does not therefore require eliminating dependence or maximizing the self-sufficiency of every participant.

However, the development of a service relationship can change the normative conditions under which its provision must subsequently be evaluated.

A producer may establish a regularity around which consumers reorganize their activities. The provision of a discretionary benefit can become the basis of expectations, investments and commitments. A service initially consumed as a convenience can become an essential condition of participation in a wider organization.

These developments can transform the distribution of control between producer and consumer.

They can also change the facts upon which normative judgments concerning their relationship depend.

The record establishes that normative judgments concerning organizational continuity, reform and obligation can depend upon diachronic relationships not recoverable from descriptions of present states or terminal outcomes [CLAIM-518].

Consequently, evaluating a developed service relationship exclusively through the requirements under which it was initially established can be inadequate.

#### 16.6.1. The development of standing

We distinguish the operational significance acquired by a participant through cooperation from the normative warrant of their claims.

A consumer can acquire operational standing where the organization maintains arrangements through which specified requirements are eligible to influence its activity. Such standing can develop through commitments, repeated interaction, institutional membership and reliance.

But the recognition and practical efficacy of a requirement do not independently establish its justification.

Likewise, an independently justified claim can persist without being recognized or effectively realized by the organization.

The distinction follows from the separation of rights, demands and commitments established in CLAIM-738.

Continued cooperation can nevertheless establish new relationships relevant to the justification of directed obligations. A participant can undertake commitments, assume entrusted authority, knowingly induce reliance or acquire control over conditions that others require for their activity.

Where an independently justified normative principle attaches obligations to such relationships, their development changes what the participants owe one another.

Reliance alone does not establish that a contribution has become owed. Nor does the acquisition of practical indispensability independently establish a producer's entitlement to exercise authority.

The developmental account identifies the circumstances through which new questions of standing and obligation arise. Their resolution requires normative warrant.

The emergence of relational standing should also be distinguished from the emergence of moral standing itself. A person may possess moral standing independently of a particular service relationship, while the development of that relationship establishes further claims upon particular participants.

#### 16.6.2. Justice and the compatibility of requirements

An organization maintaining a heterogeneous portfolio of demands must confront questions concerning both their realizability and their normative significance.

The compatibility complex characterizes which collections of requirements can be jointly realized through the organization's available mechanisms [CLAIM-347].

It does not establish which requirements deserve satisfaction, which participants should bear the burdens of remaining incompatibilities, or who possesses authority to determine their resolution.

These are questions of justice.

The organizational account makes it possible to distinguish several aspects of their investigation.

First, the organization must determine which demands possess independently justified warrant.

Second, it must investigate whether apparent conflicts among those requirements arise from unavoidable limitations or from features of its present organization.

Third, it must determine how the benefits and burdens of cooperation should be distributed where conflicts remain.

Fourth, it must maintain arrangements through which participants' justified claims concerning these matters can become consequential.

The distinction between the realizability of opportunities and the organization through which alternatives are selected corresponds to the separation developed in CLAIM-352 through Sen's opportunity and process aspects of freedom.

Neither expanded capability nor an effective procedure of collective choice independently establishes justice.

#### 16.6.3. Developmental relief and the requirements of justice

The preceding account also permits a distinction between allocating the consequences of incompatibility and developing an organization through which that incompatibility can be relieved.

Under a fixed organization, several justified requirements may be jointly infeasible. A governing arrangement may therefore need to determine which requirements remain unmet and how the resulting burdens should be distributed.

But the infeasibility of the requirements under the present organization does not establish their infeasibility under alternative organizations.

Where new mechanisms expand the compatibility complex for the same declared demands, previously incompatible requirements can become jointly realizable [CLAIM-554; CLAIM-1121].

This provides a developmental dimension to the investigation of justice.

Where an organization can reasonably develop mechanisms that accommodate justified requirements previously treated as competing, the availability of those mechanisms can be relevant to the justification of its present allocation of burdens.

An adequate organization should therefore investigate not only how conflicts are to be adjudicated but whether their generating conditions can be transformed.

This prescription remains bounded by the resources, obligations and permissible means available to the organization. It does not establish an unconditional duty to eliminate every incompatibility.

It establishes that the adequacy of a response to competing requirements cannot always be assessed while treating the organization generating their incompatibility as fixed.

#### 16.6.4. Standing must not be contingent upon productive success

A service provider can recognize the interests of those it serves in distinguishable ways.

Their interests can matter because accommodating them contributes to the provider's productive objective.

Alternatively, their justified claims can bear upon whether the provider is entitled to pursue that objective through particular means.

The former does not establish the latter.

A producer may possess extensive knowledge of consumer requirements and respond effectively to them whenever doing so advances its operative criterion. This does not independently establish that consumers' justified claims remain consequential where accommodating them ceases to advance that criterion.

The difference becomes especially important as the organization acquires greater control over the conditions of consumers' activity.

An arrangement cannot establish the adequacy of its governance solely through the successful pursuit of an objective that determines which other claims become eligible for consideration.

Its productive criterion must remain subject to independently justified constraints.

This does not require every participant's interests to be assigned numerical weight within a comprehensive objective function. Nor does it require granting every participant direct authority over production.

Standing can be effectively realized through contractual commitments, representative governance, independently authorized evaluation, protected spheres of discretion and other justified arrangements.

The relevant requirement is that independently warranted claims possess appropriate means of becoming consequential.

Authority over the provision of a service does not independently establish authority over the conditions under which its consumers can challenge that provision [CLAIM-727].

#### 16.6.5. Maintain the organizational realization of standing

Standing and its effective realization are distinct.

An organization can acknowledge a requirement while lacking the distinctions, allocation of authority or corrective capabilities necessary for it to influence activity.

The record distinguishes three achievements required for a normatively relevant discrepancy to become consequential: legibility, volitional efficacy and correctability [CLAIM-523].

Applied to service provision, the distinction requires maintaining appropriate means through which:

- A participant's relevant claims can become recognizable.
- Independently justified claims can acquire practical significance.
- Fitting responses can be realized within the available resources and deadline.

These requirements need not all be realized within the claimant or the producer.

They can be distributed across the encompassing organization.

The mere provision of a channel through which consumers can express concerns does not establish the realization of their standing. Admission, recognition, credibility, uptake and participation in revising the conditions of uptake are distinguishable achievements [CLAIM-403].

The organization must consider how justified claims travel through these relations and where their effective realization can fail.

#### 16.6.6. Preserve the capacity to govern dependence

The development of dependence can alter the conditions under which standing remains effectively realized.

Where an arrangement substitutes for capacities required to evaluate, contest or correct it, those capacities may deteriorate under the conditions established in CLAIM-605 and CLAIM-673.

An intelligent service provider can consequently become more effective at satisfying its operative requirements while the encompassing organization becomes less capable of governing the relationship.

Formal authority can remain unchanged while the resources, knowledge and alternatives necessary for its exercise deteriorate.

An adequate service organization should therefore distinguish the productive capacities it supplies from the capacities required to govern their provision.

Consumers need not independently maintain every productive capability supplied to them. But the encompassing organization should maintain appropriate means of governing the dependence thereby formed.

These can include independent sources of evidence, evaluative capacities, alternative providers, representative institutions, protected channels of challenge and resources for executing justified interventions.

The requirement acquires greater significance as the arrangement becomes indispensable.

The accountability owed by those controlling an arrangement should ordinarily increase with the extent to which others depend upon it [CLAIM-687].

Indispensability must not become its own warrant for unaccountable authority.

#### 16.6.7. Alignment as the just governance of developmental cooperation

The preceding distinctions establish why effective service provision and alignment cannot be identified.

A productive organization can realize heterogeneous requirements, acquire increasingly specialized capacities and expand the activities available through cooperation.

These achievements do not independently establish the justice of its arrangements.

They do not establish the warrant of the requirements governing it, the appropriateness of its allocation of authority or the effective realization of the standing of those who depend upon it.

Indeed, successful provision can change the circumstances under which those questions must be answered.

Alignment must therefore concern the normative organization through which productive capabilities develop and become consequential.

An adequately aligned service organization should maintain the ability to investigate and expand the joint realizability of justified requirements, appropriately allocate the burdens of remaining incompatibilities, recognize changes in the obligations arising through its development, and preserve the conditions through which justified claims remain effective.

The objective is not to eliminate every conflict among participants or every form of dependence.

It is to maintain an organization of cooperation in which productive success does not determine whose claims deserve recognition, and in which accumulated relationships do not undermine the means through which their adequacy can be independently evaluated and legitimately transformed.</WritingBlock>

---

## 8. Implications for the subsequent sections

This revision should also change Sections 17 and 18.

The requirement for organizational memory now has a normative foundation beyond the retention of useful work.

An organization may need to preserve the history of its development because that history contains facts relevant to its present obligations.

| What must be retained | Why it can matter to justice |
|---|---|
| History of commitments | Establishes what was undertaken and to whom. |
| History of reliance | Establishes circumstances in which expectations and dependencies developed. |
| Provenance of authority | Establishes how governing powers were acquired and justified. |
| Unresolved demands | Prevents failure to accommodate a requirement from becoming its disappearance. |
| Records of contestation | Preserve the grounds on which affected parties challenge an arrangement. |
| Changes in standing | Preserve how relationships and obligations develop over time. |

Similarly, constitutional steering acquires a deeper purpose.

It must help maintain the organization through which independently warranted claims remain effective, including when those claims conflict with the objectives of productive processes.

Constitutional learning then concerns the development of that organization as new relationships, obligations and inadequacies become recognizable.

This would make the Luria exhibition more consequential without making the normative argument dependent upon Luria.

## The resulting central thesis

I would now characterize the manuscript's contribution through four distinguishable achievements:

<box border radius="lg" padding={3} gap={2}>
  <box gap={1}>
    **Intelligence**
    <caption>The capacity to participate effectively in specification, realization and inquiry.</caption>
  </box>
  <divider/>
  <box gap={1}>
    **Cooperation**
    <caption>The organization of capacities through which participants can realize requirements together.</caption>
  </box>
  <divider/>
  <box gap={1}>
    **Justice**
    <caption>The justified organization of standing, authority, opportunities and burdens within those relationships.</caption>
  </box>
  <divider/>
  <box gap={1}>
    **Alignment**
    <caption>The maintenance of the normative adequacy of that organization as its capabilities, constraints and dependencies develop.</caption>
  </box>
</box>

Each achievement is distinguishable from the others.

An intelligent organization need not cooperate justly. A cooperative organization need not maintain its normative adequacy as it develops. And an organization realizing justified requirements at present need not retain the capacities through which future inadequacies can be corrected.

This brings the manuscript considerably closer to a positive account of alignment grounded in a theory of justice.

The main qualification is that the record's general account of standing emerging through reliance remains Proposed, and QUESTION-538 leaves the precise grounds of resulting obligations unresolved. The stronger formulation above therefore rests on the Active separations concerning warrant, history, accountability and normative efficacy, rather than presupposing a complete theory of relational obligation.

**Alignment becomes the maintenance of just cooperation through organizational development—not simply the successful realization of whatever requirements an organization happens to accumulate.**

----- A37 · reasoning (not shown on the share page) -----
Rewriting Justice Section with Capability Framework

----- A37 · reasoning recap (not shown on the share page) -----
Worked for 1m 24s
