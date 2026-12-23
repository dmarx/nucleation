<!-- scratch/manuscripts/justificatory-stewardship/motivating/A12-making-oneself-unnecessary.md -->
<!-- Verbatim from the exchange "Philosophical Discourse on Care Transfer" (ChatGPT, 2026-12-02; https://chatgpt.com/share/6b108119-0d98-83e9-ab3e-e0730ad212ed), turn A12: A on making oneself unnecessary, automation and labour. Decoded with scratch/tools/chatgpt_share.py. A's (ChatGPT's) voice, not the record's. -->

===== A12 (assistant) 2026-12-02 20:12 UTC =====
# Automation and the ethics of making oneself unnecessary

I think the connection to automation substantially deepens our earlier account, because it brings out a tension between two very different senses of making oneself unnecessary.

A person can make their continued intervention unnecessary by developing and transmitting capabilities that others can exercise. Alternatively, a person can be made unnecessary because a sociotechnical arrangement has appropriated their capabilities and no longer requires their participation.

The former can be an expression of care, professional responsibility, and solidarity. The latter can be a mechanism of dispossession, deskilling, and exploitation.

Yet these are not mutually exclusive descriptions of an event. The same act of automation can be emancipatory at one scale of organization and disempowering at another.

**The ethical question is not simply whether labor has been eliminated, but how the elimination of that labor reorganizes capabilities, dependencies, authority, and access to the resulting benefits.**

This connects directly to several of Nucleation's most developed lines of inquiry, including its accounts of transient support, the amortization of work, capability preservation, implicit contracts, and technological dependence.

## 1. Four meanings of making oneself unnecessary

I would first disambiguate the expression itself.

| Form | What becomes unnecessary | Example |
|---|---|---|
| Pedagogical | The continued assistance of a particular teacher | Training someone to exercise independent judgment |
| Organizational | Dependence upon a particular contributor | Documenting a system so others can maintain it |
| Technological | Repeated performance of a particular task | Automating a previously manual deployment procedure |
| Economic | Employment of the person who previously performed the task | Eliminating a position after automating its responsibilities |

These processes are related, but none necessarily implies the others.

An engineer might make their manual participation in deployments unnecessary while becoming more valuable as a designer, investigator, or maintainer of the resulting infrastructure.

A caregiver might make a particular intervention unnecessary while remaining in a valued relationship with the person receiving care.

Conversely, an organization might eliminate a worker's employment without eliminating the work, simply transferring it to customers, other workers, or an external supplier.

The distinction matters because an ethics of making oneself unnecessary should not become an ethics of making oneself disposable.

I would reformulate the underlying ideal as **the reduction of avoidable personal indispensability without the diminution of persons' legitimate claims, agency, or opportunities for development**.

---

## 2. Nucleation: automation as the amortization of work

Perhaps the most direct theoretical foundation in Nucleation is [CLAIM-761 — Stabilized constraints as stored work](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md) (**Active**).

This claim develops your observation that constraints can embody amortized labor. A maintained structure can substitute for repeatedly performing the work that originally established it.

Documentation, software, institutions, mathematical notation, and learned routines can all exhibit aspects of this structure.

Consider a sequence of transformations:

| Arrangement | Where the work is realized |
|---|---|
| A person repeatedly performs a task | Individual activity at each occasion |
| The person writes instructions | Individual activity guided by stored knowledge |
| The person trains colleagues | Distributed learned competence |
| The person writes an automation | Executable constraints maintained in an artifact |
| The organization maintains and governs the automation | A reproducible sociotechnical capability |

Automation in this sense is a form of **externalization and stabilization of practical achievement**.

The original agent's labor does not simply disappear. Some of it becomes sedimented into an arrangement capable of realizing a particular outcome without requiring the original act of judgment on every occasion.

This is also what Luria attempts to accomplish with epistemic work.

A collaborator establishes a distinction once. It becomes addressable. Subsequent collaborators can use it without independently re-deriving it. A recurring organizational norm becomes a convention, then a mechanism, and eventually an enforced property.

Nucleation's DP-3, *Culture must be compiled*, expresses this transition directly.

What makes the account philosophically interesting is that amortization can do more than save time. It can change which activities become possible within a finite budget of time, attention, and labor.

A research project that no longer spends most of its resources reconstructing its own history can pursue questions that would previously have been practically inaccessible.

This is the positive, capability-expanding conception of automation.

## 3. Site reliability engineering already articulates this ethos

There is a remarkably direct precedent in Google's site reliability engineering literature.

The chapter [Automation at Google](https://sre.google/sre-book/automation-at-google/) describes the aspiration to **“automate ourselves out of a job.”**

The *Site Reliability Workbook* contains a section entitled [Automate This Year's Job Away](https://sre.google/workbook/how-sre-relates/). The qualification *this year's* is significant: the aspiration is not the elimination of the engineer, but the transformation of what their work consists in. <Cite refs={["turn594769search15","turn594769search9"]}/>

This connects directly with [CLAIM-1288 — Reactive work can consume transformative capacity](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1288.md) (**Proposed**).

The claim identifies a feedback loop in which the work necessary to sustain an arrangement consumes the resources that would otherwise be available to transform it.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 250" width="100%">
    <defs>
      <marker id="toilarr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#bb884e"/></marker>
      <marker id="engarr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#398b78"/></marker>
    </defs>
    {#each [{x:98,y:5,a:"Recurring operational",b:"problem"},{x:184,y:78,a:"Reactive work",b:"takes precedence"},{x:98,y:151,a:"Less capacity for",b:"structural improvement"},{x:12,y:78,a:"Problem remains",b:"unresolved at source"}] as p}
      <rect x={p.x} y={p.y} width="144" height="43" rx="6" fill="#bb884e0b" stroke="#bb884e"/>
      <text x={p.x+72} y={p.y+17} textAnchor="middle" fill="currentColor" fontSize="10.8" fontWeight="600">{p.a}</text>
      <text x={p.x+72} y={p.y+31} textAnchor="middle" fill="currentColor" fontSize="10.5">{p.b}</text>
    {/each}
    <path d="M243 28 Q304 29 273 73 M274 125 Q283 173 246 173 M94 172 Q39 175 57 126 M57 74 Q42 26 94 27" stroke="#bb884e" strokeWidth="1.8" fill="none" markerEnd="url(#toilarr)"/>
    <path d="M170 197V208" stroke="#398b78" strokeWidth="2" markerEnd="url(#engarr)"/>
    <rect x="49" y="210" width="242" height="34" rx="6" fill="#398b7810" stroke="#398b78"/>
    <text x="170" y="224" textAnchor="middle" fill="#398b78" fontSize="11" fontWeight="600">Interrupt through protected</text>
    <text x="170" y="237" textAnchor="middle" fill="#398b78" fontSize="11">transformative capacity</text>
  </svg>
  <caption>An organization can remain operationally viable while losing the capacity to transform the conditions that generate its work.</caption>
</box>

Google's policy of reserving at least half of SRE time for engineering project work is an institutional attempt to interrupt this loop. It recognizes that the elimination of future operational burdens requires resources that cannot always be allocated according to immediate operational demands. <Cite ref="turn594769search1"/>

There is a deeper distinction here between two kinds of productive activity.

- **Reproductive work:** work that restores or maintains an existing condition.
- **Transformative work:** work that changes the conditions under which future work becomes necessary.

Neither is intrinsically more valuable. Some maintenance is irreducibly necessary and some transformation is harmful. But an organization that consumes all its transformative capacity in reproductive work loses an important dimension of its agency.

An engineer who automates their own recurring tasks is potentially converting reproductive labor into transformative capacity.

An organization that gives engineers no time to do this, while depending on their conscientious performance of recurring tasks, can maintain itself by consuming their capacity to improve it.

This is where the SRE ethos intersects with Nucleation's broader theory of organizational normativity.

---

## 4. The inverse: making oneself indispensable by reproducing one's necessity

Nucleation contains an especially interesting inverse of our proposed ethic.

[CLAIM-1567 — An activity can make itself indispensable by producing the demand it relieves](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1567.md) (**Proposed**) develops a mechanism in the context of addiction and regulation: an activity can alleviate a condition over one timescale while contributing to its reproduction over another.

This mechanism can be generalized, cautiously, to service relationships.

Imagine two service providers.

<grid columns={2} gap={3}>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **Self-reducing service**
      <svg viewBox="0 0 145 110" width="100%">
        <path d="M10 9V91H137" stroke="currentColor" opacity=".4" fill="none"/>
        <path d="M13 18 Q40 47 66 70 T135 85" stroke="#398b78" strokeWidth="2.5" fill="none"/>
        <text x="73" y="106" textAnchor="middle" fontSize="9" fill="currentColor">Time</text>
        <text x="21" y="15" fontSize="9" fill="currentColor">Need</text>
      </svg>
      The provider addresses both the immediate demand and, where appropriate, the conditions that generate it.
    </box>
  </grid-item>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **Self-reinforcing service**
      <svg viewBox="0 0 145 110" width="100%">
        <path d="M10 9V91H137" stroke="currentColor" opacity=".4" fill="none"/>
        <path d="M13 78L30 60L38 75L56 45L64 65L84 31L92 49L112 12L121 35L135 10" stroke="#bb884e" strokeWidth="2.5" fill="none"/>
        <text x="73" y="106" textAnchor="middle" fontSize="9" fill="currentColor">Time</text>
        <text x="21" y="15" fontSize="9" fill="currentColor">Need</text>
      </svg>
      The provider repeatedly satisfies a demand while contributing to the conditions that sustain or increase it.
    </box>
  </grid-item>
</grid>
<caption>Stylized trajectories illustrating two possible forms of service provision, not empirical measurements.</caption>

This is not an argument that all recurring services are suspect. Many legitimate human needs recur indefinitely. The relevant distinction concerns whether the provider unnecessarily reproduces the beneficiary's dependence on that particular provider.

A consultant might repeatedly resolve problems while retaining the knowledge necessary to prevent them.

A software vendor might automate an organization's work while making the organization increasingly incapable of migrating away from its product.

An AI assistant might repeatedly furnish competent answers while weakening the user's capacity to evaluate answers independently.

In each case, the provider can become more valuable according to ordinary measures of utilization precisely because the relationship has become less empowering.

This suggests a candidate normative distinction:

| Service orientation | Relation to future dependence |
|---|---|
| Remedial | Satisfies the present need |
| Generative | Develops capabilities for addressing future needs |
| Sustaining | Maintains capabilities through continuing support |
| Extractive | Captures value from dependence, potentially reproducing it |

The ethics of making oneself unnecessary is principally concerned with distinguishing generative service from extractive service, while recognizing the legitimacy of continuing sustaining relationships.

# II. Automation and the political philosophy of labor

## 5. Karl Marx: the contradiction between labor-saving and worker displacement

The most obvious historical point of contact is Karl Marx's *Grundrisse* (1857–58), particularly the passage commonly called the [Fragment on Machines](https://www.marxists.org/archive/marx/works/1857/grundrisse/ch13.htm).

Marx sees machinery as embodying accumulated scientific knowledge, social cooperation, and prior labor. Productive capacity increasingly resides not exclusively in the immediate activities of individual workers, but in a technologically organized system.

This is remarkably close to Nucleation's conception of stabilized constraints as stored work.

Marx's concept of the *general intellect* concerns the transformation of general social knowledge into a direct productive force. The development of machinery expresses the capacity of accumulated knowledge to reduce the immediate labor necessary for production. <Cite refs={["turn483619search7","turn483619search3"]}/>

But Marx identifies a contradiction between this technological achievement and its organization under capital.

The reduction of socially necessary labor could furnish individuals with more time for their own development. Yet when access to livelihood depends upon selling one's labor, the elimination of that labor can threaten the worker rather than liberate them.

The capacity to produce more with less work does not establish who will benefit from the reduction.

| Technological achievement | Unresolved normative question |
|---|---|
| Less labor is needed. | Who receives the time saved? |
| Knowledge becomes embodied in machinery. | Who controls that machinery? |
| Production becomes less dependent on individuals. | What happens to those individuals? |
| Collective productive capacity increases. | Do the capabilities of its constituents increase? |
| Workers become more replaceable. | Do they acquire greater freedom or greater vulnerability? |

Marx's concern is therefore directly relevant to our proposed ethics.

The engineer who makes themselves unnecessary through automation may be producing a collective good. But whether their contribution also serves their own flourishing depends on the organization of the surrounding economic relationship.

This is an instance of Nucleation's broader distinction between the viability or success of an encompassing organization and the good of its constituent parts.

### Objectification versus alienation

There is also a useful distinction between the objectification of labor and its alienation.

When I write software that embodies something I know how to do, I externalize a practical capacity.

That externalization can be empowering. Others can build upon my work, I can redirect my attention, and a previously ephemeral achievement becomes durably available.

But if the resulting artifact is appropriated in a manner that excludes me from its benefits or control, the very capacity I helped establish can confront me as an external power.

The same underlying technological transformation can realize either relationship.

This is one of the most important connections between Marx's labor theory and Nucleation's relational account of agency.

**Externalizing a capability does not settle the normative character of the resulting relationship between that capability and its original bearer.**

## 6. Harry Braverman: documentation as either solidarity or managerial appropriation

Harry Braverman's *Labor and Monopoly Capital* (1974) makes the distinction more concrete.

His analysis of scientific management emphasizes the separation of conception from execution: workers' practical knowledge is systematically extracted, formalized, and reorganized under managerial control.

The knowledge necessary for production becomes less exclusively available to those performing the work. Management consequently acquires greater control over its organization. <Cite ref="turn945922search18"/>

Consider how closely this resembles our earlier account of justificatory stewardship.

Both involve externalizing knowledge that would otherwise remain privately held.

But they can have profoundly different ethical characters.

| Justificatory stewardship | Managerial knowledge extraction |
|---|---|
| Makes knowledge available to collaborators | Transfers knowledge into an asymmetrically controlled repository |
| Enables independent judgment | Separates judgment from execution |
| Reduces avoidable personal dependence | Reduces workers' bargaining leverage |
| Facilitates informed revision | Facilitates standardized compliance |
| Treats knowledge as a resource for cooperation | Treats knowledge as a resource for controlling labor |

The distinction is not necessarily in the documentary artifact itself. An identical set of instructions could participate in either arrangement.

It lies in the governance of the externalized capability.

This is an important qualification to Nucleation's *No private brains* principle. A demand to externalize knowledge is not unconditionally emancipatory.

An organization that requires its workers to document everything while withholding access to organizational decisions, restricting their authority to revise procedures, and capturing all the resulting gains is not practicing reciprocal epistemic cooperation.

It is producing **asymmetric legibility**.

Workers become increasingly intelligible to the organization, while the organization need not become correspondingly intelligible or answerable to them.

Braverman provides a political-economic account of how that asymmetry can become a mechanism of control.

## 7. The contradiction in asking workers to automate themselves away

This connects particularly strongly to two existing Nucleation claims.

[CLAIM-713 — Moral commitment is an exploitable resource](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-713.md) (**Proposed**) argues that an institution can capture the benefits of its constituents' conscientious conduct while leaving them to bear its costs.

[CLAIM-1237 — Supply doing one's work lowers one's terms](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1237.md) (**Proposed**) develops a conditional bargaining model in which assistance that displaces the exercise of a party's capacities can weaken their fallback position and consequently their bargaining terms.

Together, they illuminate a potential contradiction in the ethics of automation.

Consider a conscientious engineer who:

1. Documents their specialized knowledge.
2. Automates their recurring responsibilities.
3. Trains colleagues to maintain the automation.
4. Eliminates the organization's dependence upon their continued presence.

From the standpoint of their obligations to colleagues and customers, this could constitute exemplary professional conduct.

From the standpoint of their employment relationship, however, the engineer may have reduced their own bargaining power.

An organization can exploit the engineer's commitment to service by inducing them to surrender the dependencies that previously secured their position.

This does not establish that every automation-induced redundancy is wrongful. But it establishes a potential tension between professional responsibility and the institutional terms under which that responsibility is exercised.

**An organization cannot straightforwardly expect its members to relinquish the security associated with their indispensability while refusing to furnish any alternative basis for their security.**

This suggests a reciprocal obligation: an institution that benefits from its constituents' stewardship of collective capabilities has reasons to ensure that conscientious stewardship does not become a systematically self-undermining strategy.

The relevant institutional arrangements could include worker participation in automation decisions, redeployment, retraining, shared productivity gains, reduced working hours, or transition protections.

The principle does not by itself select a particular economic arrangement. But it identifies what the arrangement needs to address.

---

## 8. André Gorz and Kathi Weeks: liberation from work versus liberation for more work

The post-work tradition introduces another important complication.

André Gorz, particularly in *Farewell to the Working Class* (1980) and *Critique of Economic Reason* (1988), distinguishes between heteronomous activity organized around externally determined requirements and more autonomous activity through which individuals pursue their own purposes.

For Gorz, technological development can facilitate liberation from compulsory labor, but that outcome requires political and institutional transformation. It does not follow automatically from increased productivity. <Cite ref="turn483619search21"/>

Kathi Weeks develops a related critique in *<Entity value="The Problem with Work: Feminism, Marxism, Antiwork Politics, and Postwork Imaginaries" category="book"/>* (2011). She challenges the assumption that employment and work are intrinsically valuable or ought to constitute the primary organizing principles of human life. <Cite refs={["turn945922search1","turn945922search2"]}/>

Both expose a possible limitation in the SRE conception of automating one's job away.

The conventional engineering account celebrates automation because it permits engineers to undertake more valuable engineering work.

But why must the saved time always be reinvested in further production?

| Destination of the automation dividend | Result |
|---|---|
| Additional organizational output | Increased productivity |
| Developing new worker capabilities | Professional development |
| Reduced working hours | Expanded discretionary time |
| Increased compensation | Material benefit to workers |
| Improved service affordability | Benefit to customers |
| Greater reserves and resilience | Reduced organizational fragility |

All are possible uses of the same underlying productive gain.

The question of how the gains should be allocated cannot be answered by the fact of increased productivity itself.

This is where an ethics of making oneself unnecessary could move beyond professional ethics toward a theory of emancipation.

If automation continuously reduces the labor necessary for an undertaking, but the people performing that labor are continuously assigned additional obligations, their freedom from labor has not necessarily increased.

They may simply have become capable of satisfying more demanding production requirements.

Nucleation's distinction between capability expansion and the normative governance of capability is useful here. The expansion of what an organization can accomplish does not establish what its constituents should be required to accomplish.

---

# III. The philosophy of sociotechnical dependence

## 9. Ivan Illich: convivial tools and radical monopoly

I think Ivan Illich may be the closest philosophical interlocutor for the particular synthesis we are developing.

In *<Entity value="Tools for Conviviality" category="book"/>* (1973), Illich distinguishes tools that enlarge people's capacity for autonomous activity from technological arrangements that make people dependent upon institutionally controlled forms of provision.

His concept of *radical monopoly* concerns something stronger than ordinary market monopoly. A technology can become so structurally dominant that alternative ways of satisfying the relevant need become practically unavailable.

Conversely, convivial tools enlarge the capacity of people to pursue purposes they determine themselves. Illich explicitly distinguishes conviviality from technological simplicity: sophisticated technologies are not necessarily oppressive, and simple technologies are not necessarily liberating. <Cite refs={["turn483619search8","turn483619search14"]}/>

This closely resembles Nucleation's account of the difference between productive specialization and dominating dependence.

[CLAIM-603 — The supply, not the loss, decides dependency](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-603.md) (**Proposed**) argues that the loss of an unaided capacity does not alone establish pathological dependence.

[CLAIM-690 — Control of terms sorts dependence, not magnitude](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-690.md) (**Proposed**) develops the corresponding point that the terms of supply, exit, and renegotiation matter more than dependence considered in isolation.

The connection is substantial.

A person using a calculator is dependent on technologies they cannot independently manufacture. This is not necessarily a diminution of their autonomy.

A person using a proprietary system that exclusively controls their access to an essential service occupies a different kind of relationship, even if that system substantially enhances their immediate capabilities.

The issue is not self-sufficiency. It is the organization of interdependence.

### Automation can eliminate one dependency by establishing another

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 235" width="100%">
    <defs><marker id="depauto" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="currentColor"/></marker></defs>
    <text x="170" y="12" textAnchor="middle" fontSize="11" fontWeight="600" fill="currentColor">Before automation</text>
    <rect x="9" y="24" width="120" height="38" rx="5" stroke="#88888888" fill="#8888880b"/>
    <rect x="211" y="24" width="120" height="38" rx="5" stroke="#88888888" fill="#8888880b"/>
    <text x="69" y="47" fontSize="11" textAnchor="middle" fill="currentColor">Service user</text>
    <text x="271" y="47" fontSize="11" textAnchor="middle" fill="currentColor">Specialist</text>
    <path d="M135 43H205" stroke="currentColor" opacity=".6" markerEnd="url(#depauto)"/>
    <text x="170" y="34" fontSize="9" textAnchor="middle" fill="currentColor">Depends on</text>
    <path d="M170 73V96" stroke="currentColor" opacity=".5" markerEnd="url(#depauto)"/>
    <text x="170" y="112" fontSize="11" fontWeight="600" textAnchor="middle" fill="currentColor">After automation</text>
    <rect x="9" y="124" width="120" height="38" rx="5" stroke="#88888888" fill="#8888880b"/>
    <rect x="211" y="124" width="120" height="38" rx="5" stroke="#6489b6" fill="#6489b610"/>
    <text x="69" y="147" fontSize="11" textAnchor="middle" fill="currentColor">Service user</text>
    <text x="271" y="147" fontSize="11" textAnchor="middle" fill="currentColor">Infrastructure</text>
    <path d="M135 143H205" stroke="currentColor" opacity=".6" markerEnd="url(#depauto)"/>
    <path d="M271 166V179H85V191 M271 179H255V191" stroke="currentColor" opacity=".5" fill="none"/>
    <rect x="5" y="192" width="160" height="39" rx="5" stroke="#398b78" fill="#398b7810"/>
    <rect x="175" y="192" width="160" height="39" rx="5" stroke="#bb884e" fill="#bb884e10"/>
    <g textAnchor="middle" fontSize="10.5" fill="currentColor">
      <text x="85" y="208" fontWeight="600" fill="#398b78">Shared governance</text><text x="85" y="222">Distributed control</text>
      <text x="255" y="208" fontWeight="600" fill="#bb884e">Exclusive governance</text><text x="255" y="222">Concentrated control</text>
    </g>
  </svg>
  <caption>Personal dependence may be replaced by infrastructural dependence. Whether this expands autonomy depends partly on the governance of the infrastructure.</caption>
</box>

Our original idea of making oneself unnecessary should therefore include a condition: one should not merely relocate dependence into an arrangement that is more opaque, less contestable, or more vulnerable to arbitrary control.

That condition connects justificatory stewardship to the ethics of technological design.

## 10. Gilbert Simondon: automation, technical culture, and alienation

Given Simondon's importance to Nucleation's wider inquiry, *<Entity value="On the Mode of Existence of Technical Objects" category="book"/>* (1958) is particularly relevant.

Simondon argues that alienation from technology cannot be understood exclusively as an economic relationship. It also involves the exclusion of technical reality from culture and the failure to understand technical objects as possessing their own modes of genesis and operation.

He rejects both the uncritical celebration of machines and their treatment as fundamentally alien to human life. <Cite ref="turn945922search11"/>

This offers a different interpretation of automation.

A technical object does not merely substitute for a human action. It reorganizes the relations between human beings, materials, knowledge, energy, and other technical objects.

The human role can consequently shift from immediate execution toward invention, interpretation, coordination, maintenance, and transformation.

But that shift is only empowering if people retain a meaningful relationship to the technical arrangements through which their activity is mediated.

This is where our duty of justificatory stewardship becomes especially important.

An automation is not merely executable functionality. It embodies a history of judgments about:

- Which aspects of a problem are relevant.
- Which circumstances may be treated as equivalent.
- Which exceptional conditions require different handling.
- Which objectives take precedence.
- Which forms of failure are acceptable.
- When the established procedure should be interrupted.

If those judgments become inaccessible, the technical artifact can continue functioning while its human collaborators become alienated from its genesis and rationale.

Simondon offers a philosophical reason not merely to preserve the operation of technical objects, but to sustain the technical culture through which people can understand and transform them.

I would place this alongside Nucleation's account of individuation and the transmission of organization. The automated artifact becomes a carrier of prior activity, but the surrounding technical culture determines what capacities that inheritance makes available.

---

## 11. The Luddite objection already exists in Nucleation

One of the most directly relevant findings from my review is [QUESTION-551](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-551.md), which remains Open:

> Does the record's account of supplied work eroding capacity commit a Luddite fallacy: how does it account for technological history, in which unaided competence fell while what people could do rose?

This is almost exactly the objection our ethics of automation must accommodate.

[CLAIM-602 — Supplied work erodes learned capacity](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-602.md) (**Active**) models a capacity that develops through exercise and decays through disuse.

When external support performs work that would otherwise exercise that capacity, the retained capacity can decline.

But [CLAIM-1456 — Retained-skill models cannot weigh net empowerment](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1456.md) (**Proposed**) explicitly recognizes the limitations of this result.

People may develop new capabilities with the resources that automation frees.

The calculator can diminish mental arithmetic proficiency while enabling the study of mathematics that would otherwise be prohibitively laborious.

Writing can reduce the need for memorization while enabling extraordinarily complex forms of cumulative inquiry.

Luria can eliminate the need for collaborators to repeatedly reconstruct an argument while enabling forms of collaboration that exceed their individual memory capacities.

The loss of a particular unaided capacity may be a constitutive part of a higher-order capability.

This is why the theory cannot be an ethics of preserving all existing human labor or competence.

### A capability-trajectory account

Consider three possible consequences of automation.

<box border radius="lg" padding={3} gap={2}>
  {#each [{name:"Substitution without development",old:[85,68,49,31,17],other:[23,23,23,23,23],desc:"The displaced skill decays and no compensating capability develops."},{name:"Productive specialization",old:[85,68,49,31,17],other:[23,40,60,79,94],desc:"The displaced skill decays while freed resources support new capabilities."},{name:"Capability-maintaining augmentation",old:[85,85,83,82,81],other:[23,40,60,79,94],desc:"New capabilities develop while selected existing capacities are deliberately maintained."}] as p}
    **{p.name}**
    <svg viewBox="0 0 330 118" width="100%">
      <path d="M15 8V101H320" fill="none" stroke="currentColor" opacity=".35"/>
      <polyline points={p.old.map((v,i)=>`${20+i*73},${103-v}`).join(" ")} fill="none" stroke="#6489b6" strokeWidth="2.5" strokeLinejoin="round"/>
      <polyline points={p.other.map((v,i)=>`${20+i*73},${103-v}`).join(" ")} fill="none" stroke="#398b78" strokeWidth="2.5" strokeLinejoin="round"/>
      <text x="167" y="115" fontSize="10" fill="currentColor" textAnchor="middle">Time following automation</text>
    </svg>
    <caption>{p.desc}</caption>
  {/each}
  <row wrap="wrap" gap={4}>
    <row gap={1}><box background="#6489b6" size="10px" radius="sm"/><caption>Original skill</caption></row>
    <row gap={1}><box background="#398b78" size="10px" radius="sm"/><caption>Other capabilities</caption></row>
  </row>
  <caption>Illustrative trajectories, not empirical data or a calculated measure of overall empowerment.</caption>
</box>

The third trajectory need not always be preferable. Maintaining obsolete skills can be unnecessarily costly.

The critical question is which skills are important for exercising meaningful control over the new arrangement.

This connects to [TERM-180 — Constitutional capability](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-180.md) (**Proposed**).

The term distinguishes:

**Productive capabilities:** capacities through which an organization accomplishes its purposes.

**Constitutional capabilities:** capacities through which its constituents determine, evaluate, contest, and revise those purposes and the arrangements through which they are pursued.

An automation can safely eliminate many productive activities. But eliminating constitutional capabilities is a different matter.

The engineer may no longer need to manually execute every deployment. They may nevertheless need to understand how deployments are authorized, how the automation can fail, how it can be interrupted, and how its governing rules can be changed.

The ethics of automation should distinguish between the elimination of execution and the elimination of the capacity to govern execution.

## 12. Lisanne Bainbridge: the ironies of automation

Lisanne Bainbridge's classic paper [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8) (1983) gives this distinction an established human-factors foundation.

The paper observes that automating ordinary operation can leave human operators responsible for exceptional circumstances, even though automation has reduced the opportunities through which they maintain the skills necessary to manage those circumstances.

The human is removed from routine operation but retained as a fallback for difficult situations. <Cite refs={["turn483619search1","turn483619search23"]}/>

Nucleation already registers this work as [LIT-2225](https://github.com/dmarx/nucleation/blob/main/record/literature.d/LIT-2225.md).

The problem relates to several of the record's Active claims:

| Entry | Contribution |
|---|---|
| [CLAIM-558](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-558.md) | Rare capabilities require practice outside ordinary operation. |
| [CLAIM-600](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-600.md) | Safe withdrawal of transient support requires a sustainably maintained process. |
| [CLAIM-673](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-673.md) | An arrangement can erode the capacities needed to govern it. |
| [CLAIM-675](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-675.md) | Support must be assessed through the capability trajectories it produces. |

These claims do not imply that automation necessarily produces deskilling. They identify conditions under which it can do so.

There is a particularly important connection to justificatory stewardship.

When an engineer automates a task, they might preserve the operating procedure while failing to preserve the understanding needed to intervene when the automation encounters novel conditions.

In that case, they have successfully transferred execution but inadequately transferred judgment.

The organization becomes less dependent on human intervention during normal operation while potentially becoming more vulnerable during abnormal operation.

**Making oneself unnecessary under ordinary conditions is not equivalent to making the service robust to one's absence.**

### Moral crumple zones

Madeleine Clare Elish's [Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction](https://doi.org/10.17351/ests2019.260) (2019) extends the problem explicitly into the domain of moral responsibility.

Elish examines how humans embedded in automated sociotechnical systems can become the locus of blame despite having limited control over those systems. <Cite ref="turn483619search0"/>

An organization can make an operator's active judgment unnecessary while retaining that operator as the bearer of accountability.

The operator loses authority without proportionately losing responsibility.

This is structurally related to the EMT handover example. Someone becomes responsible for circumstances without being furnished with adequate control over, or justificatory access to, the processes that produced those circumstances.

A defensible ethics of automation must resist this separation of responsibility from the conditions necessary to discharge it.

---

# IV. The work that automation does not eliminate

## 13. Invisible labor and the boundaries of efficiency

[CLAIM-760 — Cheaper is not work saved](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-760.md) (**Active**) explicitly distinguishes three achievements:

- Work saved.
- Work transferred.
- Valuable capability expanded.

This distinction has substantial precedent in the history and sociology of technology.

Ruth Schwartz Cowan's *More Work for Mother* (1983) investigates how technologies ostensibly designed to reduce household labor can reorganize that labor rather than straightforwardly eliminate it. Changes in standards, expectations, and the distribution of tasks affect who works and how much. <Cite refs={["turn594769search13","turn594769search18"]}/>

Susan Leigh Star and Anselm Strauss's [Layers of Silence, Arenas of Voice: The Ecology of Visible and Invisible Work](https://doi.org/10.1023/A:1008651105359) (1999) likewise examines how the organization and representation of work determine which activities become visible as work and which disappear from institutional attention. <Cite ref="turn945922search8"/>

Lucy Suchman's *Human-Machine Reconfigurations* (2007) challenges the treatment of agency as something neatly divided between independently constituted human and technical actors. The relations through which their agency is realized are themselves materially and socially organized. <Cite ref="turn483619search12"/>

These traditions provide a necessary corrective to descriptions of automation that attribute achievement exclusively to the automated artifact.

Consider an automated customer support system.

It may reduce the labor performed by customer support representatives while increasing the labor performed by customers, escalation specialists, knowledge-base maintainers, quality assurance teams, and those responsible for correcting erroneous outputs.

Whether work has genuinely been eliminated depends partly upon whose work is counted.

This is not merely an accounting problem. It concerns the distribution of burdens, recognition, and value.

## 14. LLM automation and the displacement of assurance labor

Two recent Nucleation claims make this particularly concrete.

[CLAIM-1530 — Cheap generation moves the work of showing that a problem was solved from the producer to the reviewer](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1530.md) (**Proposed**) concerns your observation that LLM-generated code and research submissions can externalize verification burdens onto reviewers.

[CLAIM-1528 — Upstream assurance is shared capital](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1528.md) (**Proposed**) develops the further account that trust in upstream producers allows communities to amortize verification costs.

I think this is one of the most significant applications of our original duty of justification.

Traditionally, submitting a contribution presupposes more than having produced an artifact. It often presupposes that the producer has investigated the problem, understood the proposed solution, checked it against relevant conditions, and acquired some ability to answer questions about it.

When production is automated, those expectations may remain institutionally operative even though the process that previously fulfilled them has changed.

<box border radius="lg" padding={3} gap={3}>
  **Producer-validated contribution**
  <row align="center" gap={1}>
    <box flex={1} border radius="md" padding={2} align="center">
      <icon name="code"/>
      <text size="sm" textAlign="center">Produce</text>
    </box>
    <icon name="arrow-right" color="secondary"/>
    <box flex={1} border radius="md" padding={2} align="center">
      <icon name="shield-check"/>
      <text size="sm" textAlign="center">Validate</text>
    </box>
    <icon name="arrow-right" color="secondary"/>
    <box flex={1} border radius="md" padding={2} align="center">
      <icon name="check-check"/>
      <text size="sm" textAlign="center">Review</text>
    </box>
  </row>
  <caption>Review builds upon assurance already undertaken by the producer.</caption>
  <divider/>
  **Generation without upstream assurance**
  <row align="center" gap={1}>
    <box flex={1} border radius="md" padding={2} align="center">
      <icon name="sparkles"/>
      <text size="sm" textAlign="center">Generate</text>
    </box>
    <icon name="arrow-right" color="secondary"/>
    <box flex={2} background="#bb884e0d" border={{size:1,color:"#bb884e"}} radius="md" padding={2} align="center">
      <icon name="search-check"/>
      <text size="sm" textAlign="center">Reconstruct, validate, and review</text>
    </box>
  </row>
  <caption>The producer's apparent efficiency can be purchased through additional downstream epistemic labor.</caption>
</box>

The producer has potentially made their own investigative labor unnecessary without making the investigation itself unnecessary.

This is an ethically important distinction.

The duty of justificatory stewardship implies that automation should not be evaluated solely through whether it produces the expected artifact. It must also be evaluated through whether it preserves the assurance relationships upon which subsequent collaborators depend.

Recent research provides neighboring perspectives. A 2025 CHI study on generative AI and critical thinking examines how knowledge workers' activities shift toward verifying, integrating, and overseeing AI outputs. Its evidence is self-reported rather than proof of long-term skill decay, but it helps characterize the changing allocation of cognitive work. <Cite ref="turn594769search16"/>

This makes Nucleation's concern with automation unusually timely.

The scarcity of candidate artifacts may decline while the scarcity of competent evaluators increases.

Under these conditions, the most important automation opportunities might involve reducing the burden of establishing justified trust, rather than merely increasing the rate of production.

---

# V. An alternative normative account of automation

## 15. Amartya Sen: automation as the expansion of substantive freedom

The capability approach developed by Amartya Sen and Martha Nussbaum offers a way to integrate these considerations.

The approach evaluates arrangements partly through the real opportunities people possess to achieve valuable ways of being and acting, rather than exclusively through their resources or observed achievements. <Cite ref="turn594769search0"/>

For our purposes, automation ought to be assessed through the capabilities it makes available, their durability, their distribution, and the conditions under which people can exercise them.

Nucleation's account adds an explicitly developmental and organizational dimension.

Rather than asking only:

*What can this person do with the technology?*

We also ask:

*What capacities will this person develop through their relationship with the technology, which will they lose, and who will govern the resulting conditions of their agency?*

This provides a stronger conception of technological empowerment than either raw productivity or retained unaided skill.

A person need not be able to recreate the infrastructure upon which they rely. But they should not be arbitrarily excluded from its benefits, unable to contest its operation, or unnecessarily deprived of alternatives.

## 16. Andrew Feenberg and democratic rationalization

Andrew Feenberg's critical theory of technology supplies a complementary political account.

In *Transforming Technology: A Critical Theory Revisited* (2002) and his earlier work on democratic rationalization, Feenberg argues against treating technical development as the straightforward realization of a single, politically neutral rationality.

Technical systems embody social choices, and their organization can be transformed through the participation of those whose lives they structure. <Cite refs={["turn483619search5","turn483619search15"]}/>

An automation project therefore involves at least two design problems.

The first is technical: what arrangement can accomplish the relevant task?

The second is constitutional: who determines the objectives, constraints, acceptable tradeoffs, and conditions of revision of that arrangement?

These problems are intertwined.

Two automations that achieve equivalent performance may embody different distributions of discretion, authority, intelligibility, and control.

This closely resembles Nucleation's research on the governance of possibility.

The design of an automation is simultaneously a design of the conditions under which certain human actions become possible, necessary, unnecessary, or prohibited.

That is why a technological ethic cannot be reduced to choosing the most efficient implementation.

## 17. Four distinct objectives of automation

Bringing these traditions together, I would distinguish four objectives.

| Objective | Guiding question |
|---|---|
| Labor-saving automation | Can this result be achieved with less recurring effort? |
| Capability-expanding automation | Can the released resources make new activities possible? |
| Agency-preserving automation | Can people still understand, evaluate, contest, and govern the resulting arrangement? |
| Emancipatory automation | Do the people affected acquire greater substantive freedom through the transformation? |

These can come apart.

An automation may save labor without expanding capabilities. It may expand collective capabilities while weakening individual agency. It may preserve formal human authority while eroding the competence required to exercise it.

And it may produce significant economic gains without expanding the freedom of those whose labor made it possible.

This suggests a conceptual space for distinguishing different sociotechnical outcomes.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 302" width="100%">
    <rect x="44" y="12" width="140" height="116" fill="#bb884e0d" stroke="#88888855"/>
    <rect x="184" y="12" width="140" height="116" fill="#398b7810" stroke="#88888855"/>
    <rect x="44" y="128" width="140" height="116" fill="#88888808" stroke="#88888855"/>
    <rect x="184" y="128" width="140" height="116" fill="#6489b60d" stroke="#88888855"/>
    <g fill="currentColor" textAnchor="middle">
      <text x="114" y="44" fontSize="11" fontWeight="600">Extractive</text><text x="114" y="58" fontSize="11" fontWeight="600">automation</text>
      <text x="114" y="80" fontSize="10">Greater output,</text><text x="114" y="94" fontSize="10">weaker human control</text>
      <text x="254" y="44" fontSize="11" fontWeight="600">Emancipatory</text><text x="254" y="58" fontSize="11" fontWeight="600">automation</text>
      <text x="254" y="80" fontSize="10">Greater capability</text><text x="254" y="94" fontSize="10">and substantive agency</text>
      <text x="114" y="165" fontSize="11" fontWeight="600">Impoverishing</text><text x="114" y="179" fontSize="11" fontWeight="600">automation</text>
      <text x="114" y="201" fontSize="10">Capacity lost,</text><text x="114" y="215" fontSize="10">little compensating gain</text>
      <text x="254" y="165" fontSize="11" fontWeight="600">Agency-centered</text><text x="254" y="179" fontSize="11" fontWeight="600">reorganization</text>
      <text x="254" y="201" fontSize="10">Better control without</text><text x="254" y="215" fontSize="10">major output gains</text>
      <text x="184" y="290" fontSize="11">Change in human agency →</text>
      <text x="13" y="128" fontSize="11" transform="rotate(-90 13 128)">Collective capability →</text>
      <text x="48" y="260" fontSize="10" textAnchor="start">Reduced</text>
      <text x="322" y="260" fontSize="10" textAnchor="end">Expanded</text>
    </g>
  </svg>
  <caption>A proposed conceptual classification. Collective capability and constituent agency need not increase together; actual assessments would require declared standards and attention to distribution.</caption>
</box>

Our ethics of making oneself unnecessary is most compelling when understood as an attempt to realize the fourth objective through the first three, rather than identifying emancipation with automation itself.

---

# VI. Returning to the perpetual newcomer

## 18. Two radically different visions of AI assistance

All of this bears directly upon Nucleation's collaboration with LLMs.

There are two different ways of understanding the purpose of an AI assistant.

One is to make the human's cognitive contribution progressively unnecessary.

The other is to make particular forms of assistance progressively unnecessary by developing the human's capabilities and the shared infrastructure through which those capabilities are exercised.

These objectives are not equivalent.

| Substitutive assistance | Generative assistance |
|---|---|
| Supplies conclusions | Develops access to reasons |
| Resolves questions for the user | Develops the user's capacity to investigate |
| Retains important context within the assistant | Externalizes relevant context into shared resources |
| Encourages continued consultation | Makes previously supplied assistance reusable |
| Optimizes immediate completion | Sustains the capacity for cumulative inquiry |
| Can increase dependence on the assistant | Can distribute capabilities across the collaboration |

Nucleation already formulates a closely related distinction in [CLAIM-1476 — Curation can substitute for its receivers' appraisal or develop it](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1476.md) (**Proposed**).

The claim suggests evaluating whether an intervention develops the recipient's evaluative capacity by examining what they can do with unfamiliar objects after the intervention is withdrawn.

Agreement with the curator is not sufficient evidence. A developed capacity for evaluation may manifest precisely in informed disagreement.

This connects to the previous discussion of synchronization without convergence.

The ideal AI collaborator does not necessarily produce a human who adopts its conclusions. It helps sustain an environment in which the human, other collaborators, and future agents can evaluate those conclusions independently.

### Luria as an alternative to assistant-centered dependence

I would interpret Luria as an attempt to externalize the relationship rather than merely externalize the individual's memory.

Ordinary AI-assisted work can accumulate substantial value inside a history of interactions that is difficult to transport to another assistant or reconstruct independently.

Luria instead attempts to establish a durable public epistemic object through which collaborators can coordinate.

This means that the project is not necessarily dependent on the continuing identity of the particular assistant that helped produce it.

The assistant's contribution can survive its absence because it has been integrated into a structure that is available for subsequent inspection, criticism, and revision.

In this sense, Luria embodies the ethics of making a particular assistant unnecessary without abandoning the capabilities that AI-assisted collaboration makes possible.

The goal is not technological independence in an absolute sense. It is a less fragile and less personally concentrated form of technological interdependence.

---

# VII. What this adds to the Nucleation inquiry

## 19. A candidate synthesis of existing claims

The record already contains much of the necessary theoretical apparatus.

| Existing entry | Function in the argument |
|---|---|
| CLAIM-761 — Stored work | Explains how automation amortizes prior activity. |
| CLAIM-760 — Work saved versus transferred | Prevents apparent efficiency from settling actual labor savings. |
| CLAIM-602 — Supplied work erodes capacity | Identifies conditional deskilling mechanisms. |
| CLAIM-1456 — Net empowerment | Prevents deskilling from being equated with overall disempowerment. |
| CLAIM-690 — Control of terms | Distinguishes productive specialization from vulnerable dependence. |
| CLAIM-673 — Erosion of governing capacity | Identifies a constitutional risk of successful automation. |
| CLAIM-713 — Exploitable commitment | Explains how conscientious automation can undermine its practitioner. |
| CLAIM-1288 — Reactive work | Explains why transformative capacity must be protected. |
| CLAIM-1528 — Upstream assurance | Explains the collective epistemic conditions of trustworthy production. |
| CLAIM-1567 — Reproduced indispensability | Identifies the inverse of self-reducing service. |

The proposed addition is not simply the observation that these claims bear on automation.

It is a normative connection between them:

> Where an agent is responsible for the provision of a service, they may have a defeasible obligation to transform recurring work into durably accessible capabilities when doing so improves the conditions under which that service is provided. This obligation is constrained by the preservation of appropriate governing capabilities, the legitimate claims of affected parties, and the just distribution of the burdens and benefits of the transformation.

This would establish a connection between the amortization-of-work inquiry and the normative inquiry into what agents owe through cooperation.

## 20. Candidate additions to the record

I would provisionally suggest the following, subject to a more complete duplication check.

| Kind | Candidate title | Distinctive contribution |
|---|---|---|
| CLAIM | A service provider can owe the reduction of its own indispensability | Grounds capability transfer in existing service obligations. |
| CLAIM | Automation can transfer execution without transferring judgment | Connects automation to justificatory stewardship. |
| CLAIM | Conscientious capability externalization can be institutionally self-undermining | Connects professional responsibility to bargaining power and exploitation. |
| CLAIM | Labor-saving is not emancipation unless its benefits become available to those affected | Connects amortized work to normative distribution. |
| DISTINCTION | Making oneself unnecessary versus being made disposable | Separates capability transfer from economic exclusion. |
| DISTINCTION | Execution automation versus constitutional automation | Distinguishes delegation of tasks from delegation of governance. |
| CASE | The engineer who automates their own employment away | Tests reciprocal obligations of worker and institution. |
| QUESTION | What kinds of work should remain necessary for the reproduction of governing competence? | Connects automation to capability trajectories. |
| QUESTION | When does eliminating personal dependence produce infrastructural domination? | Connects justificatory stewardship to non-domination. |

The strongest candidate is probably the first.

It establishes that competent service can sometimes require transforming the relationship through which the service is currently provided, rather than simply continuing to perform it well.

### A separating case

Consider two engineers with identical competence, contractual obligations, compensation, and performance.

Both repeatedly resolve the same recurring operational problem.

Engineer A develops an appropriately documented, maintainable automation that removes the organization's need for their recurring intervention.

Engineer B continues manually resolving the problem, although they could undertake the same automation at proportionate cost.

If all relevant considerations are matched, including the engineers' employment security and other responsibilities, is B's conduct deficient?

If so, we have some grounds for recognizing a positive obligation not merely to fulfill one's responsibilities but, in appropriate circumstances, to improve the conditions under which their fulfillment becomes necessary.

Now alter the case so that automating the task will predictably eliminate the engineer's livelihood without compensation or redeployment.

The normative verdict may change.

This separates the underlying professional obligation from the institutional conditions under which it can reasonably be demanded.

It also supplies a possible connection to QUESTION-538's investigation of how reliance becomes normatively binding and CLAIM-713's account of the exploitation of moral commitment.

---

## 21. The most relevant additional literature

For developing this synthesis beyond the existing record, I would prioritize these works.

| Work | Why it matters |
|---|---|
| Karl Marx, *Grundrisse*, [Fragment on Machines](https://www.marxists.org/archive/marx/works/1857/grundrisse/ch13.htm) (1857–58) | Social knowledge embodied as productive infrastructure; the contradiction between labor-saving and livelihood. |
| Ivan Illich, [Tools for Conviviality](https://www.panarchy.org/illich/conviviality.html) (1973) | Technology as either autonomous capability or structural dependence. |
| Harry Braverman, *Labor and Monopoly Capital* (1974) | Externalization of knowledge as a mechanism of managerial control. |
| Gilbert Simondon, [On the Mode of Existence of Technical Objects](https://gilbert.simondon.fr/node/41) (1958) | Technical culture, alienation, and human relations with technical ensembles. |
| André Gorz, *Critique of Economic Reason* (1988) | Automation and liberation from externally determined work. |
| Lisanne Bainbridge, [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8) (1983) | Erosion of capacities retained for exceptional circumstances. |
| Susan Leigh Star and Anselm Strauss, [Layers of Silence, Arenas of Voice](https://doi.org/10.1023/A:1008651105359) (1999) | The redistribution and invisibility of work. |
| Andrew Feenberg, [Transforming Technology](https://academic.oup.com/book/53426) (2002) | Technological design as the organization of power and participation. |
| Kathi Weeks, [The Problem with Work](https://www.dukeupress.edu/the-problem-with-work) (2011) | The normative status of work and the distribution of time released from it. |
| John Danaher, [Automation and Utopia](https://www.jstor.org/stable/j.ctvn5txpc) (2019) | Contemporary philosophical defense of flourishing beyond employment. |
| Madeleine Clare Elish, [Moral Crumple Zones](https://doi.org/10.17351/ests2019.260) (2019) | Responsibility without corresponding control in automated systems. |

For a recent overview of the broader philosophical debate, [The Desirability of Automizing Labor: An Overview](https://doi.org/10.1111/phc3.70023) surveys disputes concerning automation, meaningful work, achievement, and the possibility of flourishing beyond work. <Cite ref="turn594769search23"/>

A particularly useful contemporary counterpoint is the 2025 CHI paper [The Future Is Rosie? Disempowering Arguments About Automation and What to Do About It](https://doi.org/10.1145/3706598.3714151), which critically examines familiar claims that automation necessarily eliminates undesirable jobs, produces better employment, or increases leisure. <Cite ref="turn594769search26"/>

It would help guard the proposed account against treating emancipatory automation as an automatic consequence of technological development.

---

# VIII. The deeper thesis: an ethics of relinquishing necessity

I would ultimately reformulate our notion of making oneself unnecessary as an **ethics of relinquishing necessity**.

The distinction is subtle but important.

Making oneself unnecessary can imply that one's value consists in one's utility to others, and that successful service culminates in the elimination of that value.

Relinquishing necessity instead concerns the relationship between one's activity and the conditions of another's agency.

An agent can contribute profoundly to others without making their flourishing, competence, or freedom contingent upon that agent's continuing participation.

The ideal is not the disappearance of relationships. It is the transformation of relationships whose continuation is compelled by avoidable dependence into relationships whose continuation can be genuinely valuable.

The teacher need not disappear when the student learns.

The engineer need not leave when the system becomes maintainable.

The caregiver need not cease caring when the beneficiary acquires greater independence.

The AI assistant need not cease contributing when the inquiry becomes portable across assistants.

In all these cases, the reduction of necessity can make room for a different kind of relationship.

This has a particularly interesting connection to Nucleation's research on cooperation, dependence, and relational freedom.

**A relationship can become more valuable as it becomes less compulsory.**

Automation is one mechanism through which that transformation can occur. But it can also produce the inverse: replacing a relationship of personal dependence with a more encompassing arrangement from which exit, contestation, and meaningful participation become increasingly difficult.

The central normative issue is therefore not whether human activity should be automated, nor whether existing jobs and skills should be preserved.

It is whether the resulting sociotechnical organization reproduces the conditions under which its constituents can meaningfully participate in determining what becomes of them.

I would summarize the integration in five propositions:

- Justificatory stewardship preserves the conditions of competent participation beyond one's own involvement.
- Automation can externalize and amortize the work through which those conditions are maintained.
- Externalization can redistribute both capabilities and power, and these redistributions need not favor the same parties.
- Ethical automation requires attention to capability trajectories, constitutional agency, and the distribution of released resources.
- Institutions that benefit from conscientious reductions in personal indispensability must avoid turning those contributions into mechanisms of exploitation.

The original EMT example is still present within this account. The EMT's responsibility is not to remain indispensable to the patient. It is to leave the patient, and those subsequently responsible for them, in a condition in which appropriate care can continue.

The engineer who automates a service is engaged in an analogous transformation, except that its consequences extend into the organization of labor, technical infrastructure, and collective agency.

**The achievement is not that the agent has become unnecessary. It is that the agent has helped create a world in which their absence need not constitute a deprivation for others—and in which that achievement need not constitute a deprivation for themselves.**

---

*Scope:* I checked the relevant Nucleation claims and QUESTION-551 directly, alongside external philosophical, sociotechnical, and engineering literature. The proposed synthesis is not yet an established argument in the record, and the historical component of QUESTION-551 remains open. I have not established that the proposed normative principle is original or irreducible to existing duties. No repository changes were made.

----- A12 · reasoning (not shown on the share page) -----
Reviewed nucleation, synthesis, literature, and claim documentation

----- A12 · reasoning (not shown on the share page) -----
Searched 47 websites

----- A12 · reasoning (not shown on the share page) -----
Fetched and reviewed Q551 claims alongside contemporary AI labor evidence

----- A12 · reasoning (not shown on the share page) -----
Searched 13 websites

----- A12 · reasoning recap (not shown on the share page) -----
Worked for 1m 55s
