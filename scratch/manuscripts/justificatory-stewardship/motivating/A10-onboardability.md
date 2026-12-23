<!-- scratch/manuscripts/justificatory-stewardship/motivating/A10-onboardability.md -->
<!-- Verbatim from the exchange "Philosophical Discourse on Care Transfer" (ChatGPT, 2026-12-02; https://chatgpt.com/share/6b108119-0d98-83e9-ab3e-e0730ad212ed), turn A10: A on the perpetual newcomer and onboardability. Decoded with scratch/tools/chatgpt_share.py. A's (ChatGPT's) voice, not the record's. -->

===== A10 (assistant) 2026-12-02 20:08 UTC =====
Yes—and I think this connection is more foundational than treating Nucleation as an example of good documentation practice.

**The perpetual newcomer is a limiting case of the distributed service relationship we have been examining.** It makes explicit a dependence that ordinarily remains partially concealed by the accumulated experience, personal relationships, and tacit knowledge of established collaborators.

Working with an LLM agent that does not retain reliable memory across sessions forces us to confront a question that applies to organizations generally:

> What must be maintained outside the individual collaborator for them to participate competently in an ongoing collective undertaking?

The engineering organization, the clinical handover, and the collaborative philosophical inquiry are instances of the same underlying problem: sustaining competent participation across discontinuities in individual epistemic access.

## 1. The perpetual newcomer as a revealing case

The closest existing entry is [CLAIM-177 — Memoryless collaboration loses the argument](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-177.md) (**Active**).

The record identifies several recurrent failures in its own collaboration with LLMs:

- Previously established concepts are silently redefined.
- Previously considered objections are rediscovered.
- Rejected analogies are reintroduced.
- The thesis changes without an argument for changing it.

Importantly, the claim does not attribute these failures to a lack of intelligence or diligence on the collaborator's part. They arise in part from the conditions under which the collaborator is expected to exercise its capacities.

The agent can reason competently about what is presented to it while being unable to recognize the historical identity of what it is reasoning about.

This is structurally similar to the engineer who encounters an undocumented workaround. Both agents inherit the products of previous reasoning without necessarily inheriting the grounds, identity, and standing of those products.

| Engineering organization | Collaborative inquiry |
|---|---|
| Inherited configuration | Inherited thesis |
| Undocumented design rationale | Unrecorded inferential history |
| Reintroducing a resolved defect | Reintroducing a defeated objection |
| Accidentally removing a necessary workaround | Silently abandoning an established distinction |
| Repeated debugging | Repeated derivation |
| Decision record | Addressable claim and its provenance |

The LLM simply makes the underlying condition more severe and more recurrent.

With a human colleague, the cost of inadequate externalization may remain hidden for years. With a perpetual newcomer, it can become apparent in every session.

## 2. The rediscovery tax as a failure of justificatory stewardship

[QUESTION-037](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-037.md) (**Open**) explicitly connects Nucleation's difficulties to Luria's original motivation: eliminating the *rediscovery tax* in software projects.

I would now distinguish three related forms of organizational debt.

| Form of debt | What subsequent collaborators must recover |
|---|---|
| Technical debt | Functional adequacy |
| Epistemic debt | Previously acquired knowledge |
| Justificatory debt | The grounds, standing, and dependencies of previous judgments |

The rediscovery tax is one way in which the latter two debts become payable.

What our present inquiry adds is an explicitly normative account of their allocation.

If I repeatedly require a collaborator to reconstruct knowledge that I could reasonably have preserved and made accessible, I am not merely working inefficiently. In a legitimate shared service practice, I am potentially failing an obligation to sustain the conditions of competent participation.

The perpetual newcomer's repeated rediscovery is therefore a symptom of an inadequately maintained epistemic environment.

This shifts the locus of evaluation from the collaborator to the relationship between the collaborator and their environment.

## 3. Onboarding as a continuously maintained organizational capacity

Ordinarily, organizations treat onboarding as an exceptional process associated with the arrival of a new employee.

But the perpetual newcomer makes onboarding a continuous requirement.

<box border radius="lg" padding={3} gap={3}>
  **Conventional collaboration**
  <svg viewBox="0 0 330 110" width="100%">
    <path d="M15 85 H315 M15 85V8" stroke="currentColor" opacity=".35" fill="none"/>
    <path d="M18 81 C48 80 58 51 100 33 S220 15 312 12" stroke="#398b78" strokeWidth="2.5" fill="none"/>
    <text x="12" y="103" fontSize="10" fill="currentColor">Entry</text>
    <text x="310" y="103" textAnchor="end" fontSize="10" fill="currentColor">Tenure</text>
    <text x="304" y="29" textAnchor="end" fontSize="10" fill="#398b78">Accumulated context</text>
  </svg>
  <divider/>
  **Perpetual newcomer without externalized context**
  <svg viewBox="0 0 330 110" width="100%">
    <path d="M15 85 H315 M15 85V8" stroke="currentColor" opacity=".35" fill="none"/>
    {#each [15,115,215] as x}
      <path d={`M${x} 81 Q${x+30} 38 ${x+96} 18 L${x+96} 81`} stroke="#c38b49" strokeWidth="2" fill="none"/>
    {/each}
    <g fontSize="10" fill="currentColor" textAnchor="middle"><text x="64" y="103">Session 1</text><text x="164" y="103">Session 2</text><text x="264" y="103">Session 3</text></g>
  </svg>
  <divider/>
  **Perpetual newcomer with maintained project memory**
  <svg viewBox="0 0 330 110" width="100%">
    <path d="M15 85 H315 M15 85V8" stroke="currentColor" opacity=".35" fill="none"/>
    <path d="M15 60 H315 V85 H15Z" fill="#6489b61a"/>
    <path d="M15 60 H315" stroke="#6489b6" strokeDasharray="4 3"/>
    {#each [15,115,215] as x}
      <path d={`M${x} 60 Q${x+30} 24 ${x+96} 12 L${x+96} 60`} stroke="#398b78" strokeWidth="2" fill="none"/>
    {/each}
    <text x="165" y="76" fontSize="10" textAnchor="middle" fill="#6489b6">Recoverable organizational context</text>
    <g fontSize="10" fill="currentColor" textAnchor="middle"><text x="64" y="103">Session 1</text><text x="164" y="103">Session 2</text><text x="264" y="103">Session 3</text></g>
  </svg>
  <caption>Conceptual illustration of accessible context across sessions, not measured learning curves. Externalization can raise the starting point for each new collaborator.</caption>
</box>

The perpetual newcomer reveals that onboarding is not fundamentally an event in the life of an employee. It is a capacity of an organization to render itself intelligible to someone who does not already understand it.

That capacity must be reproduced as the organization changes.

Every significant contribution changes what a newcomer would need to know. Consequently, every contributor participates, however minimally, in determining the future conditions of onboarding.

Documentation is the incremental maintenance of that capacity.

This suggests a candidate claim for Nucleation:

> **Onboardability is a maintained organizational capability, not merely a property of an onboarding procedure.**

A well-organized practice should not require a collaborator to have participated in its entire historical development in order to participate competently in its present development.

## 4. From shared memory to shared epistemic state

Nucleation already has a more sophisticated account of what must be externalized than the ordinary engineering discourse surrounding documentation.

[TERM-119 — Shared epistemic state](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-119.md) (**Proposed**) distinguishes retained information from the publicly inspectable structure of an inquiry.

The latter includes identities, standing, inferential relationships, provenance, and procedures for revision.

This distinction is indispensable for justificatory stewardship.

Consider what a newcomer needs to know about an organizational decision.

| Information | Question it enables the newcomer to answer |
|---|---|
| Identity | Which decision are we discussing? |
| Content | What was decided? |
| Justification | Why was it decided? |
| Standing | Is it authoritative, provisional, disputed, or superseded? |
| Dependencies | What else relies upon it? |
| Provenance | Whose judgment was it, and under what circumstances? |
| Defeat conditions | What would warrant reconsideration? |
| Governance | How may it legitimately be revised? |

The important object is not simply a knowledge base. It is a representation of the organization's evolving practical and epistemic commitments.

This extends Brandom's account of commitments and entitlements in an interesting direction. A shared record can furnish a newcomer with access to the normative statuses of claims without requiring them to have witnessed the discursive acts through which those statuses arose.

The record functions as infrastructure for participation in a historically extended space of reasons.

## 5. Addressability as an ethical requirement

[CLAIM-182 — Addressability, not storage, anchors](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-182.md) (**Proposed**) makes an important contribution to the practical specification of the duty.

Nucleation's original conversations were already stored. Their participants could theoretically recover the relevant reasoning. Nevertheless, rediscovery and conceptual drift continued.

Giving recurring arguments stable identifiers made it possible to refer to them rather than reconstruct them.

This illustrates why a duty of justificatory stewardship cannot ordinarily be satisfied merely by retaining information somewhere.

Consider an engineer responding to a request for justification by saying that the rationale can be found somewhere in six months of Slack messages.

The information might genuinely be there. But the engineer has transferred the burden of identifying, interpreting, and contextualizing it to the recipient.

The distinction is between four increasingly demanding forms of preservation:

<box border radius="lg" padding={3} gap={2}>
  <row align="start">
    <box background="surface-tertiary" radius="md" size="36px" align="center" justify="center"><icon name="archive"/></box>
    <box flex={1} gap=1>
      **Persistence**

      The information has not been destroyed.
    </box>
  </row>
  <divider/>
  <row align="start">
    <box background="surface-tertiary" radius="md" size="36px" align="center" justify="center"><icon name="search"/></box>
    <box flex={1} gap=1>
      **Discoverability**

      The relevant information can be located.
    </box>
  </row>
  <divider/>
  <row align="start">
    <box background="surface-tertiary" radius="md" size="36px" align="center" justify="center"><icon name="link"/></box>
    <box flex={1} gap=1>
      **Addressability**

      Particular decisions and reasons can be referenced reliably.
    </box>
  </row>
  <divider/>
  <row align="start">
    <box background="surface-tertiary" radius="md" size="36px" align="center" justify="center"><icon name="network"/></box>
    <box flex={1} gap=1>
      **Practical intelligibility**

      The collaborator can bring the relevant reasons to bear on their own judgment.
    </box>
  </row>
</box>

The last is the normative objective. The others are possible enabling conditions.

This brings CLAIM-182 into direct contact with CLAIM-1405's account of the allocation of cognitive labor.

Addressability is a way of reducing the cost that future collaborators must pay to participate in an existing practice.

## 6. The reciprocal nature of accommodation

Perhaps the most direct expression of our developing ethics is actually the recent revision of Nucleation's DP-5, **No private brains**.

In [ADR-156 — Executive summaries](https://github.com/dmarx/nucleation/blob/main/record/decisions.d/ADR-156.md) (**Active**), you explicitly argued that externalization cannot exclusively consist in the human accommodating their thinking to the LLM.

The LLM's contributions must also presume a human audience.

The resulting design decision preserves the detailed synthesis documents useful to agents while adding executive summaries suited to human readers.

This is an unusually good case of the normative issue we have been discussing.

The human and LLM possess different capacities for consuming representations. They experience different costs when accessing the same shared epistemic state.

What counts as effective documentation for one may be practically inaccessible to the other.

| Human collaborator | LLM collaborator |
|---|---|
| Retains considerable tacit historical context | May begin each session without that context |
| Benefits from narrative integration | Benefits from explicit, addressable relationships |
| Experiences fatigue reading exhaustive records | Can process structured records, subject to context and retrieval limits |
| May communicate intentions incompletely | Must interpret intentions without silently substituting its own |
| Needs summaries and conceptual orientation | Needs explicit provenance, standing, and constraints |

These are tendencies rather than essential properties of humans and LLMs.

Nevertheless, the case illustrates that **shared intelligibility does not require identical representations for every collaborator.**

It requires appropriately coordinated representations of a shared object.

The ethical implication is reciprocal accommodation: each participant's contribution should be organized with some regard for the epistemic conditions under which other participants operate.

This also prevents the principle of justificatory stewardship from becoming an unrestricted demand that the human formalize every aspect of their thinking for the machine.

The machine's contribution includes absorbing some of that interpretive labor and furnishing representations that are useful to the human.

## 7. Perpetual newcomers and the division of epistemic labor

There is an interesting extension of Hardwig and Goldberg here.

The traditional problem of epistemic dependence arises because individuals possess different expertise or evidence.

The perpetual newcomer introduces another kind of asymmetry: **differential access to the historical development of a collective undertaking.**

Two collaborators may possess equivalent general competence while differing dramatically in their ability to participate in a particular project.

We can distinguish:

| Form of competence | Description |
|---|---|
| General competence | The ability to reason, design, investigate, or perform a task. |
| Situated competence | The ability to exercise those capacities appropriately in a particular ongoing practice. |
| Collective competence | The capacity realized through the organization of multiple situated contributors. |

A highly capable LLM might possess substantial general competence while lacking situated competence.

A well-maintained external record may improve its situated competence without altering its underlying model.

This supplies another concrete application of [QUESTION-533](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-533.md), concerning transactive organizational capacities.

The collective can become more capable without any of its individual components becoming intrinsically more capable.

What changes is the organization of their epistemic access.

And crucially, that access is itself the product of previous contributions. Today's collaborator helps constitute the environment within which tomorrow's collaborator will exercise their competence.

## 8. A repeated handover without a stable individual custodian

Our original clinical example involved one transfer of care.

The perpetual newcomer generalizes this to a succession of transfers in which the continuity of the undertaking cannot reside in the continuing identity of an individual participant.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 200" width="100%">
    <defs><marker id="pcarr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#6489b6"/></marker></defs>
    {#each [57,170,283] as x,i}
      <rect x={x-49} y="8" width="98" height="40" rx="6" fill="#8888880c" stroke="#88888877"/>
      <text x={x} y="24" textAnchor="middle" fontSize="11" fill="currentColor" fontWeight="600">Collaborator {i+1}</text>
      <text x={x} y="38" textAnchor="middle" fontSize="9" fill="currentColor">Session {i+1}</text>
      <path d={`M${x-10} 51V91`} stroke="#6489b6" strokeWidth="1.8" markerEnd="url(#pcarr)"/>
      <path d={`M${x+10} 91V51`} stroke="#6489b6" strokeWidth="1.8" markerEnd="url(#pcarr)"/>
    {/each}
    <rect x="8" y="96" width="324" height="46" rx="6" fill="#6489b610" stroke="#6489b6"/>
    <text x="170" y="114" textAnchor="middle" fontSize="13" fill="currentColor" fontWeight="600">Persistent shared epistemic state</text>
    <text x="170" y="130" textAnchor="middle" fontSize="10" fill="currentColor">Decisions · Reasons · Objections · Revisions</text>
    <path d="M170 145V159" stroke="#398b78" strokeWidth="2"/>
    <rect x="55" y="160" width="230" height="34" rx="6" fill="#398b7810" stroke="#398b78"/>
    <text x="170" y="181" textAnchor="middle" fill="currentColor" fontSize="12" fontWeight="600">Continuing collective undertaking</text>
  </svg>
  <caption>Each collaborator inherits the record and contributes to the conditions inherited by subsequent collaborators.</caption>
</box>

Each session can be understood as involving three activities: inheriting the epistemic state of the project, transforming it through a contribution, and relinquishing it in a condition suitable for subsequent participation.

This reconnects directly to our initial discussion of transfer of custody.

The relevant object of custody is no longer simply the patient, the engineered artifact, or the manuscript. It is also the justificatory structure of the ongoing undertaking.

A collaborator becomes a temporary custodian of part of that structure.

Their responsibility includes how they leave it.

## 9. Synchronization without convergence

There is a danger, however, in interpreting the goal as making every newcomer think like the established participants.

Nucleation already addresses this in [QUESTION-519](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-519.md) and its candidate answer, [CLAIM-1049 — A governed record syncs without converging](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1049.md) (**Proposed**).

The claim separates three effects:

| Effect | What is maintained |
|---|---|
| Stabilization | The identity and history of contributions |
| Synchronization | Coordination on shared objects and their standing |
| Convergence | Increasing similarity of beliefs or perspectives |

Justificatory stewardship requires some degree of the first two. It does not necessarily require the third.

Indeed, there are reasons to preserve the perpetual newcomer's status as a newcomer.

They may be less habituated to an organization's assumptions, more willing to question established practices, or capable of identifying distinctions that its existing vocabulary obscures.

The objective should be to preserve the advantages of a fresh perspective while reducing the costs of historical ignorance.

This suggests a distinction between:

**Epistemic discontinuity**, in which a newcomer cannot access the grounds of earlier judgments;

and **perspectival discontinuity**, in which a newcomer approaches those judgments differently.

The first can undermine cumulative inquiry. The second can enrich it.

A good justificatory infrastructure should reduce epistemic discontinuity without unnecessarily eliminating perspectival discontinuity.

This also connects with [CLAIM-1001 — A governed record can build epistemic niches](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1001.md) (**Proposed**), particularly its qualification that a record sustains an ecology of perspectives only if those perspectives can participate in revising its structure.

The newcomer must be able to challenge not merely the contents of the inherited record, but also the categories through which those contents have been organized.

## 10. Does the duty extend to artificial collaborators?

This is where the analogy to clinical handover requires some care.

Our earlier account recognized both a direct obligation toward the receiving nurse and an obligation toward the patient mediated by the nurse's work.

With an LLM collaborator, we should distinguish these grounds.

| Ground of obligation | Requires the LLM to possess moral standing? |
|---|---|
| Maintaining service to human beneficiaries | No |
| Protecting the time and labor of human collaborators | No |
| Sustaining the collective capacity for inquiry | No |
| Respecting the LLM's own claims or interests | Yes, or some account of its relevant normative standing |

The beneficiary-mediated argument therefore survives even if we make no commitment whatsoever regarding the moral status of contemporary LLMs.

A human engineer can have a moral obligation to maintain documentation that enables an automated system to perform its role adequately, because of what they owe the humans who depend upon that system.

Similarly, an LLM can occupy a functional role within an arrangement of responsibilities without our having established that it is itself a bearer of moral obligations in the full interpersonal sense.

This bears upon Nucleation's existing dispute between CLAIM-876 and CLAIM-877 concerning the bearers of organizational duties.

We must distinguish the organization of normatively required conduct from the moral standing of every component through which that conduct is realized.

The perpetual newcomer case is particularly useful because it allows those questions to be investigated independently.

## 11. The ideal of an organization of perpetual newcomers

I think there is a stronger organizational principle latent in your observation.

Instead of treating the perpetual newcomer as an unusual collaborator to accommodate, we could use them as a **design test for organizational legibility**.

Imagine assessing an engineering organization through the following counterfactual:

> If its existing members were replaced by equally competent individuals who lacked its historical context, which of its capacities could be recovered from the arrangements and records it maintains?

This is not a proposal that organizations should literally replace their personnel. Nor does it imply that all tacit knowledge can or ought to be externalized.

It is a diagnostic for distinguishing capabilities that the organization has durably constituted from capabilities whose continued availability depends on the memory and presence of particular individuals.

That distinction has implications for organizational resilience, dependence, control, and succession.

It might also reveal two different senses in which a capability can belong to an organization.

| Sense | Character |
|---|---|
| Presently realized organizational capability | The current arrangement of members can perform it. |
| Reproductively maintained organizational capability | The arrangement can transmit or reconstitute it across ordinary changes in membership. |

The first does not establish the second.

This would complement CLAIM-329's account of organizational persistence through transmission, while shifting attention from the continuity of organizational identity to the continuity of particular capabilities.

### The perpetual newcomer as an experimental instrument

LLM agents offer a potentially useful way of investigating this distinction.

Because a new session can approximate a collaborator without project-specific historical memory, it becomes possible to repeatedly test what a project's externalized epistemic infrastructure actually enables.

For example, a study could compare collaborators given different inherited states:

| Condition | Available context |
|---|---|
| A | Current artifact only |
| B | Artifact and complete historical transcripts |
| C | Artifact and conventional documentation |
| D | Addressable, governed justificatory record |
| E | Governed record with audience-appropriate summaries |

The relevant outcomes would not be limited to successful task completion. They could include rediscovery rates, appropriate preservation of distinctions, recognition of defeated assumptions, ability to revise inherited decisions, and preservation of legitimate disagreement.

This would connect directly to the record's existing investigation of Luria as an experimental intervention.

It would also give us a way to investigate whether particular practices of justificatory stewardship fulfill their intended function, rather than merely looking like responsible documentation.

---

## 12. The broader synthesis: an ethics of making oneself unnecessary

There is a further philosophical implication that I think deserves particular attention.

In many professional practices, an agent can increase their personal indispensability by retaining exclusive access to decision-relevant knowledge.

Their competence becomes a bottleneck through which other agents must pass.

Justificatory stewardship can operate in the opposite direction.

It asks the agent to make the products of their judgment intelligible and usable independently of their continuing presence.

In this limited sense, it is an **ethics of making oneself unnecessary**.

Not because the individual is dispensable or their continued contribution lacks value, but because the people they serve should not be unnecessarily vulnerable to their absence.

This connects several of Nucleation's concerns:

- Dependence need not be eliminated, but its terms can be governed.
- Capabilities can be transmitted without preserving the identity of their original bearers.
- Organizational persistence need not require the perpetuation of particular judgments.
- Cooperative arrangements can be evaluated by the conditions of agency they produce for their participants.
- A shared epistemic infrastructure can support coordination without suppressing plurality.

It also resonates with care ethics. Successful care can involve cultivating another's capacity to act without one's continued intervention. The caregiver's success is not always measured by how necessary they remain.

Likewise, successful engineering stewardship need not be measured by how frequently others must consult the engineer.

## 13. What I would add to the Nucleation record

I would treat these as candidate contributions, subject to checking their novelty against the wider record.

| Candidate | Content |
|---|---|
| **CLAIM: The perpetual newcomer exposes latent epistemic dependence** | Collaboration without retained historical context makes otherwise concealed dependencies on individual memory observable. |
| **CLAIM: Onboardability is a maintained capability** | Every contribution can alter the conditions under which subsequent collaborators become competent participants. |
| **CLAIM: Shared service entails stewardship of onboarding conditions** | Legitimate obligations toward beneficiaries can require preserving the situated competence of subsequent providers. |
| **DISTINCTION: Epistemic and perspectival discontinuity** | Historical ignorance and interpretive novelty have different consequences for collective inquiry. |
| **DISTINCTION: Realized and reproductively maintained capability** | Present collective competence does not establish its recoverability across membership changes. |
| **CASE: The perpetual newcomer** | Matched collaborators operating with different inherited epistemic environments. |
| **QUESTION: When is accommodation owed across heterogeneous collaborators?** | Investigates the justifiable distribution of interpretive labor between participants with different epistemic capacities. |

The third claim is the most significant normative addition. The others supply descriptive distinctions and possible empirical support for it.

## 14. The unifying principle

I would now refine our original principle of justificatory stewardship:

> Participants in a legitimate, temporally extended practice have a defeasible obligation to maintain the epistemic conditions under which other participants, including those who did not witness the practice's prior development, can competently discharge their responsibilities. This includes preserving the identities, grounds, dependencies, and revisability of consequential judgments in forms accessible to their foreseeable recipients.

The EMT, the engineer, the institutional successor, the philosophical collaborator, and the newly instantiated LLM agent all confront variants of the same problem.

They arrive in a world already shaped by decisions whose grounds may not be apparent from its present configuration.

The preceding collaborators have participated in producing not only that world, but also its intelligibility to those who inherit it.

**The perpetual newcomer makes visible an obligation that is otherwise easily obscured by familiarity: the duty to leave behind a practice that another competent agent can enter without having lived its history.**

That may be one of the strongest connections between our present normative inquiry and the original motivation for Luria and Nucleation.

Luria can be understood not merely as a memory system for stateless agents, but as an experiment in externalizing the conditions of cumulative, accountable collaboration.

And justificatory stewardship would supply part of the ethical theory explaining why maintaining those conditions matters.

*I checked the relevant memoryless-collaboration claims, shared-epistemic-state entries, and ADR-156 directly. The characterization of onboardability as an organizational capability and its associated duty are my proposed extensions of the record, not established findings. Nothing was filed or modified.*

----- A10 · reasoning (not shown on the share page) -----
Reviewing ADR-156 and Related DP Records

----- A10 · reasoning recap (not shown on the share page) -----
Worked for 35s
