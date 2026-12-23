<!-- scratch/manuscripts/justificatory-stewardship/motivating/A15-synthesis-relinquishing-necessity.md -->
<!-- Verbatim from the exchange "Philosophical Discourse on Care Transfer" (ChatGPT, 2026-12-02; https://chatgpt.com/share/6b108119-0d98-83e9-ab3e-e0730ad212ed), turn A15: A's synthesis 'The ethics of relinquishing necessity', with an abstract and working title. Decoded with scratch/tools/chatgpt_share.py. A's (ChatGPT's) voice, not the record's. -->

===== A15 (assistant) 2026-12-02 20:23 UTC =====
# The ethics of relinquishing necessity
### Justificatory stewardship, automation, repair, and the governance of becoming

I think the discussions we have been having converge on a general normative theory concerning **what agents owe to others when their activities constitute the conditions of those others' future agency**.

The motivating insight is that an agent does not merely act within a world shared with others. Through acting, they participate in producing the world within which others must subsequently act.

They establish constraints, create dependencies, eliminate possibilities, sediment knowledge into artifacts, and transform the distribution of practical capabilities.

These transformations are themselves objects of moral evaluation.

The question is not merely whether an agent has acted well, but whether they have left others appropriately equipped to act well within the circumstances their action has produced.

This provides a common philosophical foundation for the duty to justify a clinical intervention, the duty to document an engineering decision, the ethics of automation, the right to repair, and the organization of collaboration with perpetual newcomers.

---

# I. The central normative principle

I would distinguish three dimensions of responsible action.

| Dimension | Governing question |
|---|---|
| Substantive responsibility | Have I acted appropriately toward those to whom I owe something? |
| Cooperative responsibility | Have I enabled others to discharge their corresponding responsibilities? |
| Constitutive responsibility | What conditions of future agency have I produced through my actions? |

The third is the most general concern of our inquiry.

It encompasses not only the immediate consequences of an action, but also its effects upon what other agents will subsequently be capable of understanding, determining, maintaining, and transforming.

A candidate principle would be:

> Where an agent exercises a capability that transforms the conditions under which others must pursue legitimate purposes or discharge independently justified responsibilities, the agent may acquire obligations concerning the preservation and development of those others' capacities for agency within the resulting conditions.

Call this **constitutive responsibility**.

I use *constitutive* because the agent's responsibility concerns their participation in constituting another's practical environment, rather than merely influencing the outcomes of that person's actions.

This is a proposed unifying concept, not a claim that the terminology or principle is established in the philosophical literature.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 324" width="100%">
    <rect x="50" y="5" width="240" height="48" rx="6" fill="#8888880b" stroke="#88888888"/>
    <text x="170" y="24" textAnchor="middle" fill="currentColor" fontSize="13" fontWeight="600">Constitutive responsibility</text>
    <text x="170" y="40" textAnchor="middle" fill="currentColor" fontSize="10">Responsibility for conditions of agency</text>
    <path d="M170 53V67H85V81 M170 67H255V81" fill="none" stroke="currentColor" opacity=".45"/>
    {#each [{x:5,y:82,a:"Justificatory stewardship",b:"Preserve access to reasons"},{x:175,y:82,a:"Capability stewardship",b:"Preserve means of action"},{x:5,y:158,a:"Ethics of automation",b:"Transform necessary labor"},{x:175,y:158,a:"Right to repair",b:"Preserve intervention paths"}] as p}
      <rect x={p.x} y={p.y} width="160" height="53" rx="6" fill="#6489b60c" stroke="#6489b680"/>
      <text x={p.x+80} y={p.y+20} textAnchor="middle" fontSize="11.2" fontWeight="600" fill="currentColor">{p.a}</text>
      <text x={p.x+80} y={p.y+36} textAnchor="middle" fontSize="10" fill="currentColor">{p.b}</text>
    {/each}
    <path d="M85 135V157 M255 135V157 M85 211V226H170V240 M255 211V226H170" stroke="currentColor" opacity=".45" fill="none"/>
    <rect x="39" y="240" width="262" height="46" rx="6" fill="#398b7810" stroke="#398b78"/>
    <text x="170" y="258" textAnchor="middle" fontSize="13" fontWeight="600" fill="currentColor">Ethics of relinquishing necessity</text>
    <text x="170" y="274" textAnchor="middle" fontSize="10" fill="currentColor">Reduce compulsory dependence</text>
    <path d="M170 286V297" stroke="currentColor" opacity=".45"/>
    <text x="170" y="313" textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">Governance of becoming</text>
  </svg>
  <caption>A proposed organization of the concepts developed throughout our discussion.</caption>
</box>

The different inquiries concern different aspects of this responsibility.

Justificatory stewardship concerns its epistemic dimension. Repairability concerns its material and institutional dimensions. Automation concerns the transformation of labor and capabilities. The ethics of relinquishing necessity concerns the relationships of dependence that result.

---

# II. The service triad as the elementary normative structure

Our original EMT example remains important because it supplies a relatively uncomplicated ground for these obligations.

An EMT administers oxygen to a patient and subsequently transfers responsibility to a nurse. Both have obligations toward the patient. The nurse's ability to discharge those obligations depends partly upon knowledge possessed by the EMT.

The EMT's responsibility consequently extends to furnishing the nurse with the grounds of the intervention.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 230" width="100%">
    <defs>
      <marker id="serva" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#398b78"/></marker>
      <marker id="servb" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#6489b6"/></marker>
    </defs>
    <rect x="7" y="7" width="119" height="43" rx="5" fill="#8888880b" stroke="#88888888"/>
    <rect x="214" y="7" width="119" height="43" rx="5" fill="#8888880b" stroke="#88888888"/>
    <rect x="111" y="180" width="118" height="43" rx="5" fill="#398b7810" stroke="#398b78"/>
    <g textAnchor="middle" fill="currentColor">
      <text x="66" y="25" fontSize="12" fontWeight="600">Provider A</text>
      <text x="66" y="39" fontSize="10">Prior contribution</text>
      <text x="273" y="25" fontSize="12" fontWeight="600">Provider B</text>
      <text x="273" y="39" fontSize="10">Later contribution</text>
      <text x="170" y="198" fontSize="12" fontWeight="600">Beneficiary C</text>
      <text x="170" y="212" fontSize="10">Legitimate claim</text>
    </g>
    <path d="M131 29H209" stroke="#6489b6" strokeWidth="2" markerEnd="url(#servb)"/>
    <path d="M66 56L137 175 M273 56L203 175" stroke="#398b78" strokeWidth="2" markerEnd="url(#serva)"/>
    <g textAnchor="middle" fontSize="10" fill="currentColor">
      <text x="170" y="18" fill="#6489b6">Stewardship</text>
      <text x="45" y="106">Antecedent</text><text x="45" y="119">obligation</text>
      <text x="295" y="106">Antecedent</text><text x="295" y="119">obligation</text>
      <text x="170" y="91" fontSize="11" fontWeight="600">Maintain the conditions</text>
      <text x="170" y="106" fontSize="11" fontWeight="600">of competent service</text>
      <text x="170" y="144" opacity=".75">A responsibility fulfilled</text>
      <text x="170" y="157" opacity=".75">through enabling another</text>
    </g>
  </svg>
</box>

The crucial normative move is that **one way of fulfilling an obligation toward someone is to enable another agent to fulfill their obligations toward that person**.

This gives us a ground for cooperative obligations without assuming that cooperation itself generates moral obligations.

That distinction is particularly important given Nucleation's existing positions:

- [CLAIM-1316 — Morality is not cooperation](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1316.md).
- [CLAIM-1212 — Reliance alone does not make something owed](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1212.md).
- [CLAIM-738 — Rights, demands and commitments are distinct](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-738.md).

We begin with an independently warranted obligation, rather than attempting to derive normativity from the existence of interdependence.

The interdependence helps determine what fulfilling the obligation requires.

This supplies a partial answer to [QUESTION-480](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-480.md), concerning when answerability is owed, to whom, and why.

A colleague can have standing to inquire into the reasons for another's conduct because they are responsible for circumstances that conduct has helped produce.

They need not be a superior, regulator, victim, or adjudicator.

They may simply be another person trying to fulfill a legitimate responsibility.

---

# III. Action produces epistemic environments

The clinical example also reveals something more general about the relationship between action and knowledge.

A successful intervention can destroy or obscure the evidence of its own necessity.

The oxygen administration changes the patient's oxygen saturation. The engineering workaround eliminates the observable failure. The organizational policy resolves the conflict that originally warranted it.

The successor encounters a transformed world in which the original grounds of transformation may no longer be directly observable.

This is what we called *action-generated epistemic dependence*.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 236" width="100%">
    {#each [{y:4,a:"Encounter a condition",b:"Evidence and reasons are available"},{y:62,a:"Transform the condition",b:"Intervention changes the observable world"},{y:120,a:"Relinquish the condition",b:"Another agent inherits its present state"}] as p}
      <rect x="24" y={p.y} width="292" height="43" rx="5" fill="#8888880b" stroke="#88888866"/>
      <text x="170" y={p.y+17} textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">{p.a}</text>
      <text x="170" y={p.y+31} textAnchor="middle" fontSize="10" fill="currentColor">{p.b}</text>
      <path d={`M170 ${p.y+44}v10 m-3 -3 l3 3 3 -3`} stroke="currentColor" opacity=".55" fill="none"/>
    {/each}
    <path d="M170 174V179H83V188 M170 179H257V188" stroke="currentColor" opacity=".5" fill="none"/>
    <rect x="5" y="189" width="156" height="42" rx="5" fill="#398b7810" stroke="#398b78"/>
    <rect x="179" y="189" width="156" height="42" rx="5" fill="#bb884e10" stroke="#bb884e"/>
    <text x="83" y="205" fontSize="11" fontWeight="600" textAnchor="middle" fill="#398b78">Reasons transmitted</text>
    <text x="83" y="220" fontSize="10" textAnchor="middle" fill="currentColor">Informed judgment</text>
    <text x="257" y="205" fontSize="11" fontWeight="600" textAnchor="middle" fill="#bb884e">Reasons lost</text>
    <text x="257" y="220" fontSize="10" textAnchor="middle" fill="currentColor">Epistemic dependence</text>
  </svg>
</box>

Nucleation already has formal and conceptual resources for characterizing this phenomenon.

[CLAIM-294 — Current belief is not sufficient for updating](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-294.md) establishes that different histories can produce identical present conclusions while requiring different subsequent revisions.

[CLAIM-300 — Sufficiency voids history until it lapses](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-300.md) establishes the conditional nature of sufficiency.

[CLAIM-299 — Sufficiency, accountability, correctness split](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-299.md) prevents us from confusing the preservation of information necessary for decision-making with the preservation of historical accountability.

Our normative inquiry supplies a bridge from these results to the responsibilities of agents.

If another agent must competently revise an inherited state, and doing so requires distinctions that one's own intervention has rendered inaccessible, one may have a duty to preserve those distinctions.

This is the essence of justificatory stewardship.

Its object is not historical preservation for its own sake. It is the preservation of relevant epistemic capabilities, including historical provenance where accountability independently requires it.

### Philosophical foundations

Several established traditions contribute different parts of this account.

| Thinker | Contribution |
|---|---|
| John Hardwig | Epistemic dependence and the division of intellectual labor |
| Sanford Goldberg | Legitimate expectations as grounds of social epistemic responsibility |
| Angela Smith | Responsibility as answerability |
| Robert Brandom | Commitments, entitlements, and the articulation of reasons |
| Alison Hills | Understanding as a capacity extending beyond possession of conclusions |
| Rainer Forst | The normative standing of persons within justificatory practices |
| Margaret Urban Walker | Morality as the distribution and negotiation of responsibility |

The proposed synthesis moves from responsibility for one's own reasoning to responsibility for the conditions of another's reasoning.

---

# IV. Automation and documentation are transformations of the same kind

Documentation and automation are ordinarily considered different engineering activities.

At a deeper level, however, both can externalize and stabilize the products of prior work.

An agent does something that would otherwise need to be done again. They establish a structure that preserves some practically useful consequence of having done it.

Nucleation's [CLAIM-761 — Stabilized constraints as stored work](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md) provides the general account.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 241" width="100%">
    <rect x="84" y="5" width="172" height="40" rx="5" fill="#8888880c" stroke="#88888888"/>
    <text x="170" y="21" fontSize="12" fontWeight="600" textAnchor="middle" fill="currentColor">Situated human work</text>
    <text x="170" y="35" fontSize="10" textAnchor="middle" fill="currentColor">Judgment · Experience · Effort</text>
    <path d="M170 45V60H56V77 M170 60V77 M170 60H284V77" stroke="currentColor" fill="none" opacity=".45"/>
    {#each [{x:4,a:"Documentation",b:"Stores reasons"},{x:118,a:"Training",b:"Transfers skill"},{x:232,a:"Automation",b:"Stores execution"}] as p}
      <rect x={p.x} y="78" width="104" height="43" rx="5" fill="#6489b612" stroke="#6489b6"/>
      <text x={p.x+52} y="95" textAnchor="middle" fill="currentColor" fontSize="11" fontWeight="600">{p.a}</text>
      <text x={p.x+52} y="109" textAnchor="middle" fill="currentColor" fontSize="10">{p.b}</text>
      <path d={`M${p.x+52} 121V137H170`} stroke="currentColor" opacity=".45" fill="none"/>
    {/each}
    <path d="M170 137V150" stroke="currentColor" opacity=".45"/>
    <rect x="50" y="151" width="240" height="40" rx="5" fill="#398b7810" stroke="#398b78"/>
    <text x="170" y="167" fontSize="12" fontWeight="600" fill="currentColor" textAnchor="middle">Durable collective capability</text>
    <text x="170" y="181" fontSize="10" fill="currentColor" textAnchor="middle">Achievement persists beyond its producer</text>
    <path d="M170 191V203" stroke="currentColor" opacity=".45"/>
    <text x="170" y="218" fontSize="11" fontWeight="600" textAnchor="middle" fill="currentColor">New possibilities within finite budgets</text>
    <text x="170" y="233" fontSize="10" textAnchor="middle" fill="currentColor" opacity=".7">Conditional on maintenance and access</text>
  </svg>
</box>

Different forms of externalization preserve different aspects of the original activity.

| Medium | What is amortized |
|---|---|
| Documentation | The work of recovering knowledge and reasons |
| Training | The work of developing a capability from scratch |
| Software automation | The work of repeatedly executing a procedure |
| Institutional rules | The work of repeatedly negotiating arrangements |
| Mathematical notation | The work of reconstructing conceptual and inferential relationships |
| Shared research records | The work of re-establishing the identity and standing of prior contributions |

This offers a general account of how cumulative technological and cultural development becomes possible.

Humans continually reorganize their environments so that subsequent activity need not begin from the same conditions as prior activity.

But this introduces a normative ambiguity.

The externalization of work can either make a capability more widely available or concentrate control over that capability in a new location.

The accomplishment of externalization does not settle the legitimacy of the resulting arrangement.

---

# V. The perpetual newcomer reveals what organizations actually maintain

Nucleation's collaboration with LLM agents is a particularly revealing instance of this general process.

The perpetual newcomer arrives possessing general competence but lacking the accumulated historical context necessary for situated competence.

Without an externalized epistemic environment, they must repeatedly reconstruct what other collaborators already established.

This produces the failures documented in [CLAIM-177 — Memoryless collaboration loses the argument](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-177.md).

Luria attempts to transform this situation by establishing a governed, addressable shared epistemic state.

Its object is not merely the preservation of conclusions. It is the preservation of the identity, grounds, standing, dependencies, objections, and revision conditions of contributions.

This makes Luria an instance of **automation of the reproduction of situated competence**.

It reduces the amount of historical reconstruction necessary before a collaborator can begin contributing meaningfully.

The perpetual newcomer therefore supplies a practical test of whether a capability has been durably externalized.

> Can someone who possesses the relevant general competence, but who did not participate in the undertaking's genesis, acquire the situated competence necessary to continue and transform it?

This question applies equally to:

- Engineers maintaining inherited infrastructure.
- Clinicians receiving responsibility for patients.
- Citizens entering inherited institutions.
- Independent technicians repairing manufactured products.
- Researchers evaluating another person's argument.
- LLM agents entering an established collaborative inquiry.

The difference between these cases lies in the relevant competencies, rights, risks, and responsibilities—not in the basic structure of inheritance.

### A reflexive property of the undertaking

Every collaborator is simultaneously a recipient and a producer of the shared epistemic environment.

They inherit the conditions of participation established by others and, through their own contributions, alter the conditions that subsequent collaborators inherit.

Nucleation's *No private brains* principle can therefore be interpreted as more than a knowledge-management convention.

It is a practical norm of reciprocal epistemic accommodation.

The recent [ADR-156 — Executive summaries](https://github.com/dmarx/nucleation/blob/main/record/decisions.d/ADR-156.md) makes this reciprocity explicit: the human must not be the only collaborator who accommodates their mode of thinking to the needs of the other.

The LLM's contributions must also be legible to the human.

Shared agency does not require identical cognitive architectures. It requires that the products of heterogeneous cognition remain mutually accessible in appropriate forms.

This does not require assuming that LLMs possess independent moral standing. The obligations can be grounded in the interests and legitimate purposes of the humans participating in and benefiting from the undertaking.

---

# VI. From individual dependence to infrastructural dependence

The ethical ambition behind documentation, training, and automation is often to eliminate the necessity of repeatedly consulting or employing a particular individual.

But eliminating one dependency rarely eliminates dependence as such.

Instead, it reorganizes it.

A person who no longer depends on a particular engineer may now depend upon software, its maintainers, a hosting provider, a licensing arrangement, or a community of practitioners.

This is where Nucleation's account of dependence becomes indispensable.

[CLAIM-603 — The supply, not the loss, decides dependency](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-603.md) and [CLAIM-690 — Control of terms sorts dependence, not magnitude](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-690.md) distinguish productive interdependence from vulnerable dependence.

The distinction allows us to avoid both technological romanticism and technological pessimism.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 260" width="100%">
    <rect x="70" y="5" width="200" height="40" rx="5" fill="#8888880c" stroke="#88888888"/>
    <text x="170" y="22" textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">Personal dependence</text>
    <text x="170" y="35" textAnchor="middle" fontSize="10" fill="currentColor">A particular agent is necessary</text>
    <path d="M170 45V65" stroke="currentColor" opacity=".5"/>
    <rect x="70" y="65" width="200" height="40" rx="5" fill="#6489b610" stroke="#6489b6"/>
    <text x="170" y="82" textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">Capability externalization</text>
    <text x="170" y="96" textAnchor="middle" fontSize="10" fill="currentColor">Documentation · Tools · Automation</text>
    <path d="M170 105V122H85V136 M170 122H255V136" stroke="currentColor" opacity=".5" fill="none"/>
    <rect x="4" y="136" width="162" height="77" rx="6" fill="#398b7810" stroke="#398b78"/>
    <rect x="174" y="136" width="162" height="77" rx="6" fill="#bb884e10" stroke="#bb884e"/>
    <g textAnchor="middle" fill="currentColor">
      <text x="85" y="154" fontSize="12" fontWeight="600" fill="#398b78">Interdependence</text>
      <text x="85" y="172" fontSize="10">Accessible capabilities</text>
      <text x="85" y="186" fontSize="10">Negotiable terms</text>
      <text x="85" y="200" fontSize="10">Independent recourse</text>
      <text x="255" y="154" fontSize="12" fontWeight="600" fill="#bb884e">Enclosure</text>
      <text x="255" y="172" fontSize="10">Restricted capabilities</text>
      <text x="255" y="186" fontSize="10">Unilateral terms</text>
      <text x="255" y="200" fontSize="10">Costly or impossible exit</text>
    </g>
    <text x="85" y="234" fontSize="11" fontWeight="600" fill="#398b78" textAnchor="middle">Agency expanded</text>
    <text x="255" y="234" fontSize="11" fontWeight="600" fill="#bb884e" textAnchor="middle">Control relocated</text>
    <text x="170" y="254" fontSize="10" textAnchor="middle" fill="currentColor" opacity=".7">The same technical achievement can realize either relation.</text>
  </svg>
</box>

This is the common ground between Illich's conviviality, Simondon's technical culture, republican non-domination, and Nucleation's inquiry into governing possibility.

The appropriate aspiration is not autarky.

Civilization depends upon specialization, mutual reliance, and the accumulation of capabilities that no individual could independently reproduce.

The appropriate aspiration is **governable interdependence**.

Agents should be able to benefit from capabilities they do not themselves possess without thereby becoming unjustifiably subordinate to those who supply them.

---

# VII. The right to repair is the recipient-side expression of stewardship

The right to repair makes this relationship particularly concrete.

An artifact's original producer exercises authority over its initial constitution.

But that authority does not necessarily establish exclusive authority over its subsequent maintenance, modification, or development.

This corresponds to Nucleation's [CLAIM-727 — Authority over decision is not over challenge](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-727.md).

The authority to determine an initial state does not automatically confer the authority to determine every condition under which that state may subsequently be changed.

The right to repair consequently protects a particular kind of future possibility: the possibility of intervening in an inherited arrangement without being compelled to obtain the discretionary cooperation of its original producer.

Justificatory stewardship and repairability are complementary.

| Producer-side obligation | Recipient-side entitlement |
|---|---|
| Preserve relevant reasons | Access decision-relevant knowledge |
| Maintain documentation | Acquire situated understanding |
| Avoid unjustified restrictions | Undertake or commission maintenance |
| Preserve viable intervention pathways | Exercise meaningful control over inherited arrangements |
| Permit informed revision | Participate in determining what the arrangement becomes |

The positive obligations are especially important.

The recipient of an artifact may have formal permission to repair it while lacking the materials, information, tools, skills, or infrastructure necessary to do so.

A defensible account must therefore distinguish a right's formal recognition from the effective capacity to exercise it.

This is consistent with Sen's capability approach and Nucleation's conception of legibility and practical possibility.

### The right to reopen abstractions

Technological and intellectual development both rely upon hiding complexity.

We cannot investigate the entire inferential history of every proposition we use, nor can we inspect the internal operation of every tool we employ.

Abstraction saves work by allowing us to treat established achievements as units.

But **abstraction and enclosure are different accomplishments**.

A well-designed abstraction hides complexity when it is irrelevant while preserving appropriate means of recovering it when circumstances demand.

An enclosure prevents access even when recovery becomes necessary.

This is the significance of the right to repair for the broader inquiry into amortized work.

The problem is not that prior work has been compressed, stabilized, or delegated. The problem arises when doing so unnecessarily eliminates the capacity to reopen the arrangement.

Luria can be understood as an attempt to maintain reopenable epistemic abstractions.

A well-designed technical artifact can be understood as a reopenable material abstraction.

An answerable institution can be understood as a reopenable normative arrangement.

In each case, the objective is to obtain the benefits of consolidation without necessarily sacrificing the possibility of informed transformation.

---

# VIII. Productive agency and constitutional agency

This brings us to what may be the most important distinction for the general theory.

Nucleation's [TERM-180 — Constitutional capability](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-180.md) distinguishes capabilities that enable an organization to accomplish its purposes from capabilities that enable its constituents to participate in determining and revising those purposes.

The distinction extends naturally to individuals and technological systems.

| Productive agency | Constitutional agency |
|---|---|
| Execute a procedure | Determine whether the procedure remains appropriate |
| Use a technology | Govern the terms of its use |
| Accept a recommendation | Evaluate how recommendations are generated |
| Maintain a system | Determine what the system ought to become |
| Participate in an institution | Contest and revise its governing arrangements |
| Develop an argument | Determine which commitments and standards govern its development |

Automation can enlarge the former while diminishing the latter.

This is the technological civilization problem identified in [CLAIM-673 — An arrangement can erode the capacity to govern it](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-673.md).

People become increasingly capable of acting through a technological arrangement while becoming decreasingly capable of determining the conditions under which that arrangement operates.

The distinction is essential for answering [QUESTION-551](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-551.md), the Luddite objection.

It is not necessarily problematic for a person to lose the unaided ability to perform a task that a reliable technological infrastructure now performs.

It becomes particularly concerning when the lost capabilities are those upon which their ability to evaluate, contest, redirect, or leave that infrastructure depends.

The goal is not to preserve all prior labor.

It is to preserve the appropriate conditions of governance.

### Four dimensions of technological success

<box border radius="lg" padding={3} gap={3}>
  {#each [{a:"Operational",b:"Can the arrangement accomplish its intended purposes?",i:"settings"},{a:"Developmental",b:"Can it develop new capabilities and adapt to changing circumstances?",i:"trending-up"},{a:"Constitutional",b:"Can affected agents meaningfully govern and revise it?",i:"scale"},{a:"Reproductive",b:"Can it sustain these capacities across failures, withdrawal, and turnover?",i:"refresh-cw"}] as item,i}
    <row align="start" gap={3}>
      <box background="surface-tertiary" size="42px" radius="md" align="center" justify="center">
        <icon name={item.i} size="lg"/>
      </box>
      <box flex={1} gap=1>
        **{item.a} adequacy**

        {item.b}
      </box>
    </row>
    {#if i!==3}<divider/>{/if}
  {/each}
</box>

An arrangement can excel operationally while failing in the other three dimensions.

The ethics of relinquishing necessity concerns especially the reproductive and constitutional conditions of successful technological development.

---

# IX. Labor, emancipation, and the danger of exploited stewardship

The political philosophy of labor introduces a further issue that a provider-centered ethics cannot neglect.

If agents owe others the reduction of avoidable dependence upon their continued participation, what do those others owe the agents who undertake that work?

A conscientious engineer might eliminate a substantial recurring burden through automation, transfer their expertise to colleagues, and make the resulting system independently maintainable.

They have produced a collective capability.

But they may simultaneously have eliminated the dependence that secured their own employment or bargaining power.

This is the contradiction identified through Marx and Braverman.

The externalization of human capacities can produce greater collective freedom while diminishing the freedom of the individuals whose labor made that achievement possible.

Nucleation's [CLAIM-713 — Moral commitment is an exploitable resource](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-713.md) provides a particularly precise account of the danger.

An institution can exploit the reliability of conscientious agents by arranging circumstances in which their independently legitimate commitments predictably induce conduct whose benefits the institution captures.

The ethics of making oneself unnecessary would become morally perverse if it simply supplied institutions with a stronger means of demanding their workers' disposability.

### Two reciprocal requirements

The account must therefore include obligations in both directions.

<grid columns={2} gap={3}>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **The contributor's responsibility**

      Avoid unnecessarily monopolizing the knowledge and capabilities others require.

      Preserve the conditions of competent service beyond one's involvement.

      Reduce avoidable burdens on subsequent collaborators.
    </box>
  </grid-item>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **The institution's responsibility**

      Do not exploit conscientious reductions in personal indispensability.

      Maintain resources for learning, maintenance, and transformation.

      Distribute the gains of externalization on justifiable terms.
    </box>
  </grid-item>
</grid>

This is where the post-work literature of André Gorz and Kathi Weeks becomes significant.

The time released through technological development need not be reinvested exclusively in further production.

It may also become time for education, care, leisure, creativity, political participation, or other independently valued activities.

The automation dividend is not merely an increase in what the organization can demand.

Its distribution is a normative question.

**The ethical ideal is not that people should make themselves economically unnecessary, but that their security and flourishing should not depend upon preserving avoidable burdens for others.**

An institution capable of rewarding people for eliminating the need for particular forms of labor, rather than rewarding them for remaining indispensable to those forms of labor, is differently organized at a fundamental level.

---

# X. The maintenance of possibilities

The conceptual bridge between our entire discussion and Nucleation's larger publication programme is the preservation of possibilities.

When someone makes a decision, develops an artifact, automates a procedure, or establishes an institution, they modify the space of possibilities available to subsequent agents.

Some possibilities become cheaper.

Some become accessible for the first time.

Some become prohibitively expensive.

Some disappear.

Nucleation's work on the cost structure of possibility provides a descriptive apparatus for characterizing these transformations.

Suppose an arrangement changes from \(S\) to \(S'\), and an agent has a finite resource budget \(B\).

We can schematically define their feasible possibilities as

\[
\mathcal{P}_i(S,B)
=
\{g : c_i(g\mid S)\leq B\}.
\]

Here, \(c_i(g\mid S)\) represents the cost to agent \(i\) of realizing a goal \(g\) within arrangement \(S\).

Automation, documentation, training, and institutional development can all alter this cost structure.

But the resulting transformation need not enlarge everyone's possibility space in the same way.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 220" width="100%">
    <text x="170" y="15" fontSize="11" fontWeight="600" textAnchor="middle" fill="currentColor">Possible effect of a technological intervention</text>
    <ellipse cx="132" cy="112" rx="94" ry="70" fill="#6489b61c" stroke="#6489b6" strokeWidth="1.5"/>
    <ellipse cx="206" cy="99" rx="112" ry="81" fill="#398b781c" stroke="#398b78" strokeWidth="1.5"/>
    <g textAnchor="middle" fill="currentColor" fontSize="11">
      <text x="71" y="99" fontWeight="600">Lost</text><text x="71" y="113">possibilities</text>
      <text x="166" y="99" fontWeight="600">Retained</text><text x="166" y="113">possibilities</text>
      <text x="263" y="84" fontWeight="600">Newly</text><text x="263" y="98">accessible</text><text x="263" y="112">possibilities</text>
    </g>
    <g fontSize="10" fill="currentColor">
      <rect x="30" y="192" width="11" height="11" rx="2" fill="#6489b6"/><text x="47" y="201">Before intervention</text>
      <rect x="186" y="192" width="11" height="11" rx="2" fill="#398b78"/><text x="203" y="201">After intervention</text>
    </g>
  </svg>
  <caption>Conceptual illustration of a transformation that both enables and forecloses possibilities.</caption>
</box>

A mere increase in the number of possibilities would not establish that the transformation is beneficial.

The lost possibilities might be especially important: the ability to withdraw, to challenge an authority, to independently diagnose a failure, or to change the arrangement's purposes.

This is where the descriptive apparatus must be supplemented by normative standards.

We need to know not merely what possibilities exist, but which possibilities matter, to whom, why, and who legitimately determines the terms of their availability.

That is the transition from the *cost structure of possibility* to the *governance of possibility*.

The duty of stewardship can then be understood as a duty concerning the preservation of certain normatively significant possibilities through transformations of organization.

---

# XI. The right kind of continuity

There is another unifying distinction that runs throughout our discussion.

We want continuity, but continuity of what?

| Domain | What should not necessarily be preserved | What should be preserved |
|---|---|---|
| Clinical care | The original intervention | The capacity for appropriate care |
| Engineering | The original implementation | The capacity to provide and govern the service |
| Research | The original conclusion | The capacity for cumulative, accountable inquiry |
| Organizations | The original structure | Legitimate purposes and the capacity for revision |
| Automation | Existing distributions of work | Valuable capabilities and substantive agency |
| Repair | Every original component | Functionality and legitimate possibilities of transformation |
| Cooperation | The continuing necessity of particular participants | The conditions of worthwhile participation |

This distinction connects directly to Nucleation's [CLAIM-250 — Preserve accountability, not propositions](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-250.md).

It also develops [CLAIM-1198 — Conserve capabilities, not current performers](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1198.md).

The object of ethical stewardship is not necessarily the persistence of an arrangement in its present form.

Sometimes preserving what is valuable requires changing the arrangement itself.

A system that cannot alter itself without losing its identity may have achieved persistence at the expense of developmental freedom.

A service provider who cannot relinquish their monopoly without losing their livelihood may occupy an arrangement that sets their interests against their responsibilities.

An argument that cannot survive the replacement of any of its claims without becoming unintelligible has not adequately preserved its structure of justification.

The more general aspiration is **continuity through accountable transformation**.

This is particularly consonant with Nucleation's conception of becoming.

---

# XII. A philosophical map of the synthesis

The traditions we have discussed address different portions of the resulting theory.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 350 360" width="100%">
    {#each [{x:4,y:5,a:"Social epistemology",b:"Hardwig · Goldberg",c:"Hills · Longino"},{x:180,y:5,a:"Normative ethics",b:"Forst · Smith",c:"Darwall"},{x:4,y:93,a:"Care ethics",b:"Tronto · Walker",c:"Puig de la Bellacasa"},{x:180,y:93,a:"Collective agency",b:"Bratman · Gilbert",c:"Brandom's inferentialism"},{x:4,y:287,a:"Labor and technology",b:"Marx · Braverman",c:"Gorz · Weeks"},{x:180,y:287,a:"Sociotechnical agency",b:"Illich · Simondon",c:"Feenberg · Sen"}] as p}
      <rect x={p.x} y={p.y} width="166" height="66" rx="5" fill="#8888880a" stroke="#88888877"/>
      <text x={p.x+83} y={p.y+18} fontSize="11.5" fontWeight="600" textAnchor="middle" fill="currentColor">{p.a}</text>
      <text x={p.x+83} y={p.y+36} fontSize="10" textAnchor="middle" fill="currentColor">{p.b}</text>
      <text x={p.x+83} y={p.y+50} fontSize="10" textAnchor="middle" fill="currentColor">{p.c}</text>
    {/each}
    <path d="M87 71V82H175 M263 71V82H175 V177 M87 159V169H140V177 M263 159V169H210V177 M87 287V273H140V252 M263 287V273H210V252" fill="none" stroke="currentColor" opacity=".35"/>
    <rect x="31" y="177" width="288" height="75" rx="7" fill="#6489b610" stroke="#6489b6"/>
    <text x="175" y="197" fontSize="14" fontWeight="600" textAnchor="middle" fill="currentColor">Constitutive responsibility</text>
    <text x="175" y="214" fontSize="10.5" textAnchor="middle" fill="currentColor">Epistemic stewardship · Capability transfer</text>
    <text x="175" y="228" fontSize="10.5" textAnchor="middle" fill="currentColor">Non-domination · Repairability</text>
    <text x="175" y="242" fontSize="10.5" textAnchor="middle" fill="currentColor">Governance of becoming</text>
  </svg>
  <caption>The proposed synthesis draws on these traditions without identifying their respective normative commitments as equivalent.</caption>
</box>

| Tradition | Central question contributed to the synthesis |
|---|---|
| Social epistemology | What do we owe those whose knowledge depends upon us? |
| Answerability | Who has standing to demand reasons, and why? |
| Care ethics | What responsibilities arise through the maintenance of others' lives and capabilities? |
| Collective agency | What must be maintained for distributed contributions to constitute coherent activity? |
| Marxist labor theory | Who controls the capabilities into which prior labor becomes sedimented? |
| Post-work philosophy | Who benefits from the elimination of necessary labor? |
| Republican freedom | Under what terms is dependence compatible with freedom? |
| Capability theory | What substantive possibilities are actually available to people? |
| Philosophy of technology | How do technical arrangements transform human agency? |
| Repair and maintenance studies | Who participates in sustaining and transforming inherited worlds? |

Nucleation's distinctive resources concern the organization, reproduction, costs, transmission, and governance of capabilities.

The philosophical synthesis would bring those resources into contact with an account of the obligations generated by their transformation.

---

# XIII. The general argument

I would not attempt to establish constitutive responsibility as an entirely new fundamental moral principle at the outset.

A more defensible strategy would be to establish a distinctive class of derivative obligations.

The argument could proceed as follows.

**Premise 1: Antecedent responsibility.** Agents can possess independently warranted obligations toward other agents or beneficiaries.

**Premise 2: Distributed realization.** The fulfillment of these obligations frequently depends upon capabilities distributed across multiple people, artifacts, and institutions.

**Premise 3: Constitutive action.** An agent's contribution can transform the epistemic, material, and institutional conditions under which others exercise those capabilities.

**Premise 4: Temporal extension.** The adequacy of those conditions cannot always be assessed through present performance; their importance may emerge during revision, failure, succession, or withdrawal.

**Premise 5: Enabling responsibility.** Where reasonably necessary and proportionate to fulfilling independently justified obligations, agents can owe the preservation or development of conditions through which others discharge their responsibilities.

**Premise 6: Normative independence.** The successful maintenance of a collective activity does not establish the legitimacy of its purposes, the justice of its internal arrangements, or the adequacy of the possibilities it leaves to its constituents.

**Conclusion:** Agents and appropriately constituted institutions can possess defeasible obligations of stewardship over the conditions of others' agency, including the preservation of justificatory access, effective intervention pathways, and the legitimate governability of dependencies their activities produce.

The sixth premise is particularly important.

Without it, the account would collapse into a functionalist ethics of maintaining and improving organizations.

But our interest is not in ensuring that every organization continues to exist or accomplish its purposes.

It is in evaluating the conditions of agency that organizations produce.

Sometimes the ethically appropriate outcome is repair. Sometimes it is transformation. Sometimes it is withdrawal, dissolution, or refusal.

---

# XIV. A common test for the different domains

We can now formulate a series of diagnostic questions that apply across clinical care, engineering, automation, institutional governance, and collaborative inquiry.

{@body const tests=[["Legitimate purpose","Whose interests and responsibilities justify the undertaking?"],["Intelligibility","Can subsequent agents recover the reasons relevant to their conduct?"],["Revisability","Can inherited decisions be challenged and intelligently altered?"],["Transmission","Can valuable capabilities survive the departure of their original bearers?"],["Dependency","Who controls the terms on which necessary capabilities remain available?"],["Development","What capacities does the arrangement cultivate or erode over time?"],["Distribution","Who bears the costs and receives the benefits of externalization?"],["Recourse","Can affected agents obtain protection, correction, or justified withdrawal?"],["Reciprocity","Are contributors protected against the exploitation of their conscientiousness?"],["Proportionality","Are the demands of preservation justified relative to their costs and competing obligations?"]]}
{@body const [checked,setChecked]=DIL.useState([])}
<card gap={3}>
  <row align="center">
    <title size="lg">Constitutive responsibility audit</title>
    <spacer/>
    <caption>{checked.length} of {tests.length} considered</caption>
  </row>
  <box height="5px" radius="full" background="surface-tertiary" clip>
    <box height="5px" radius="full" background="#398b78" width={`${checked.length/tests.length*100}%`}/>
  </box>
  {#each tests as t,i}
    <checkbox key={i} checked={checked.includes(i)} onChange={v=>setChecked(old=>v?[...old,i]:old.filter(x=>x!==i))}>
      <box gap=1>
        **{t[0]}**
        <text size="sm" color="secondary">{t[1]}</text>
      </box>
    </checkbox>
  {/each}
  <caption>A diagnostic framework, not a quantitative measure of ethical adequacy.</caption>
  <button variant="outline" color="secondary" size="sm" onClick={()=>GenUI.copy(tests.map((t,i)=>`${checked.includes(i)?"[x]":"[ ]"} ${t[0]}: ${t[1]}`).join("\n"))}><icon name="copy" size="sm"/> Copy framework</button>
</card>

The value of such a framework is that it moves evaluation beyond whether a system currently works.

It asks what kinds of agents, relationships, dependencies, and future possibilities its continued operation produces.

---

# XV. What would actually be new in Nucleation?

Much of the conceptual apparatus is already present.

The contribution is not the invention of a new vocabulary for dependence, repair, or cooperation. It is the assembly of an argument across the existing lines.

| Existing Nucleation inquiry | Role in the unified argument |
|---|---|
| Records of inquiry | Preservation of revision-relevant distinctions |
| Pragmatic transport | Continuity of identity across transmission |
| Nucleating arguments | Externalization of cumulative inquiry |
| Distributed agency | Organization and reproduction of collective capabilities |
| Transient support | Conditions of responsible withdrawal |
| Amortization of work | Stabilization of prior activity into durable constraints |
| Capability trajectories | Developmental effects of technological arrangements |
| Dependence and domination | Governance of the terms of reliance |
| Rightful power | Standing, answerability, and authority |
| Cooperation and obligation | Independent normative grounds of enabling duties |
| Governance of becoming | Evaluation of transformations of agency |

I would locate the argument primarily within the cooperation-and-obligation component of *Governance of Becoming*, while treating Luria, automation, and right to repair as three complementary domains of application.

The central candidate claim would be:

> **Independently justified responsibilities can generate duties to preserve the conditions of others' agency.** Where the fulfillment of an agent's responsibilities depends upon the situated capabilities of others, and the agent's conduct transforms the conditions of those capabilities, the agent can acquire a defeasible obligation to maintain or develop the relevant conditions of competent participation, informed revision, and legitimate intervention.

Several subsidiary claims follow as candidates, rather than established deductions:

| Candidate claim | Distinctive content |
|---|---|
| Justificatory stewardship | The duty can concern the preservation of decision-relevant reasons. |
| Enabling answerability | Reasons can be owed for facilitating conduct, independently of identifying wrongdoing. |
| Maintained onboardability | A practice's capacity to admit competent newcomers must itself be reproduced. |
| Relinquishing necessity | Responsible service can require reducing avoidable dependence on a particular provider. |
| Repairable abstraction | Amortization can preserve future intervention pathways rather than foreclose them. |
| Reciprocal automation ethics | Institutions must not systematically exploit contributors' efforts to reduce their own indispensability. |
| Constitutive responsibility | The conditions of agency produced through action are themselves normatively evaluable. |

The main unresolved issue is the passage from descriptive dependence to genuine obligation.

That passage must not be smuggled into the argument by defining a service relationship as cooperative, a technology as empowering, or a dependency as legitimate.

The necessary normative bridge is what our original triadic example begins to supply.

A second unresolved issue is whether the recipient's standing to access reasons and exercise intervention has moral significance independently of its effects on outcomes. The matched cases we developed around repair rights and justificatory access offer a route for investigating that question.

---

# XVI. The deepest philosophical implication: relationships beyond necessity

The most interesting consequence of the entire discussion may concern the relationship between freedom and cooperation.

One might initially suppose that the strongest relationships are those in which the participants most profoundly need one another.

But there is a difference between the value of a relationship and the costs of being deprived of it.

A person can become indispensable by withholding knowledge.

An institution can become indispensable by eliminating alternatives.

A technology can become indispensable by eroding the capabilities necessary to govern it.

A service can become indispensable by reproducing the conditions that generate its demand.

None of these establishes that the relationship has become more valuable.

Conversely, a person can reduce others' dependence upon them while making an extraordinarily valuable contribution to their lives.

The teacher develops the student's understanding.

The caregiver supports the beneficiary's agency.

The engineer makes a system maintainable.

The manufacturer preserves independent repair pathways.

The researcher leaves their argument open to informed criticism.

The AI collaborator integrates its contributions into a shared record that does not require its continued presence.

These are different ways of relinquishing unnecessary control over the future of something one has helped constitute.

They are not necessarily withdrawals from relationships.

They can be transformations of relationships from ones sustained by necessity toward ones sustained by their positive value.

This offers a more substantial conception of solidarity than the simple willingness to assist others.

**Solidarity can consist in helping constitute the conditions under which others need not remain dependent upon one's solidarity.**

It offers a conception of care that does not confuse successful care with the reproduction of the caregiver's necessity.

It offers a conception of technological progress that does not confuse the elimination of labor with the elimination of persons' claims.

It offers a conception of collaboration in which making knowledge shared does not mean making perspectives identical.

And it offers a conception of institutional persistence in which fidelity to an undertaking does not require fidelity to every arrangement through which it has historically been pursued.

---

# XVII. A concluding formulation

I would give the broader project the working title:

<box gap={1}>
  <title size="2xl">The Ethics of Relinquishing Necessity</title>
  <text color="secondary">Justificatory Stewardship and the Governance of Inherited Possibility</text>
</box>

Its thesis could be summarized in the following abstract.

<WritingBlock id="83416" variant="document">The exercise of agency transforms not only the states of affairs toward which it is directed, but also the conditions under which other agents subsequently exercise their own agency. In practices of distributed service provision, technological production, and collective inquiry, the products of prior judgment become part of the epistemic and material environments inherited by subsequent participants. This gives rise to a distinctive class of obligations concerning the maintenance of those environments.

I develop an account of justificatory stewardship according to which agents can owe the preservation of the grounds, dependencies, and revisability of consequential decisions where others require access to them in discharging independently justified responsibilities. Generalized beyond reason-giving, this account concerns the preservation and development of the conditions of competent participation, independent intervention, and legitimate governance.

Documentation, education, automation, and repair are examined as related practices through which capabilities are externalized, transmitted, and reorganized across persons and time. While such practices can reduce avoidable dependence and expand collective possibilities, they can also concentrate authority, erode governing competencies, displace labor, and expose conscientious contributors to exploitation. Their ethical character therefore depends not simply upon the capabilities they produce, but upon the developmental trajectories, distributions of responsibility, and terms of dependence they establish.

The resulting ethics of relinquishing necessity does not prescribe self-sufficiency, universal transparency, or the abolition of sustained relationships of care. Rather, it identifies the reduction of unjustified compulsory dependence, alongside the preservation of constitutional agency, as a potential achievement of responsible cooperation. Its institutional counterpart is an obligation to ensure that those who contribute to the reduction of necessary labor and personal indispensability are not thereby made disposable.

The object of stewardship is ultimately not the persistence of particular judgments, artifacts, agents, or organizational forms. It is the continuity of the conditions under which their legitimate beneficiaries and successors can participate in determining what those arrangements become.</WritingBlock>

The proposed account remains a philosophical synthesis rather than an established theorem of Nucleation. Its normative premises require further defense, and its novelty requires comparison against the full literature and record.

But I think its underlying concern is now sufficiently distinct to articulate in a single sentence:

**We are responsible not only for what we make possible through our presence, but also, within the limits of our legitimate responsibilities, for what remains possible for others in our absence.**

---

If you want, I can:

- Expand on ethics of relinquishing necessity
- Discuss practical implications for LLM collaboration
- Elaborate on the role of justificatory stewardship

----- A15 · reasoning recap (not shown on the share page) -----
Worked for 10s

[omitted from this file, counted: empty model context: 2; empty text: 4; hidden copies wholly contained in visible turns: 16; redacted plugin output: 126; tool calls without text (functions.exec): 18; tool calls without text (web.run): 18; tool results (api_tool.call_tool): 251; tool results (functions.exec): 18; tool results (web.run): 24]
