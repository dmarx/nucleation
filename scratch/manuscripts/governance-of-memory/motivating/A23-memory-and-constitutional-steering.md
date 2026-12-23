<!-- scratch/manuscripts/governance-of-memory/motivating/A23-memory-and-constitutional-steering.md -->
<!-- Verbatim from the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30; https://chatgpt.com/share/6b0f8b4e-5c38-83ea-b81a-3f2cbf62c123), turn A23: A's answer: memory as the retention of distinctions, learning as a change in the environment of learning, Luria as an operational constitutional memory, and a candidate thesis. Decoded with scratch/tools/chatgpt_share.py; the same turn is identical in the later branch 6b1049fa-e738-83e8-84fa-235b16645a26. A's (ChatGPT's) voice, not the record's. -->

===== A23 (assistant) 2026-11-30 17:26 UTC =====
I think the amendable grammar is where Luria most directly embodies Nucleation's theory of inquiry, and where it potentially offers something beyond conventional LLM memory architectures and constitutional steering.

The central idea is that **inquiry does not merely produce answers within an established space of possibilities. It can transform the space in which questions and answers become possible.**

If we take that seriously, an adequate memory system must do more than retain the products of inquiry. It must also retain, develop and permit reconsideration of the apparatus through which inquiry operates.

# 1. Inquiry changes what can be inquired into

Our argument rests on four relatively well-established components of the record.

| Claim | Contribution |
|---|---|
| [CLAIM-470](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-470.md) | Inquiry is a form of specification, but can revise what counts as an answer. |
| [CLAIM-475](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-475.md) | Formulating a question is itself resource-bounded work. |
| [CLAIM-761](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-761.md) | Stabilized constraints can embody prior work and expand subsequent capabilities. |
| [CLAIM-419](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-419.md) | Representational misfits can motivate revisions of the grammar itself. |

All four are Active.

The first is especially consequential. When we ask a question, we partially specify:

- What objects and distinctions are relevant.
- What would count as an admissible answer.
- Which observations could discriminate among answers.
- What standards would establish that the question has been answered.

But these specifications are not necessarily adequate at the beginning of inquiry.

Consider the record's example of asking which equilibrium a dynamical system occupies, only to discover that its dynamics are organized around a limit cycle.

The inquiry has not merely discovered an unexpected answer. It has discovered that its original answer space was inadequate.

<box border radius="lg" padding={3} gap={2}>
  <grid columns={2} gap={3}>
    <grid-item>
      <svg viewBox="0 0 150 125" width="100%">
        <path d="M12 63 H138 M75 9 V116" stroke="currentColor" strokeOpacity=".18"/>
        {#each [0,1,2,3,4,5,6,7] as i}
          <path d={`M${75+55*Math.cos(i*Math.PI/4)} ${63+46*Math.sin(i*Math.PI/4)} Q${75+24*Math.cos(i*Math.PI/4+.4)} ${63+24*Math.sin(i*Math.PI/4+.4)} 75 63`} stroke="#64748b" strokeWidth="1.4" fill="none"/>
        {/each}
        <circle cx="75" cy="63" r="4" fill="#0d9488"/>
      </svg>
      **Original question**
      <text size="sm">Which stable point describes the system?</text>
    </grid-item>
    <grid-item>
      <svg viewBox="0 0 150 125" width="100%">
        <path d="M12 63 H138 M75 9 V116" stroke="currentColor" strokeOpacity=".18"/>
        <ellipse cx="75" cy="63" rx="38" ry="32" stroke="#0d9488" strokeWidth="2.5" fill="none"/>
        <path d={Array.from({length:180},(_,i)=>{let t=i/179*6*Math.PI,r=5+33*(1-Math.exp(-t*.26));return `${i===0?"M":"L"}${75+r*Math.cos(t)} ${63+r*.84*Math.sin(t)}`}).join(" ")} stroke="#64748b" strokeWidth="1.4" fill="none"/>
        <path d="M66 31 L78 31 L72 25" stroke="#0d9488" strokeWidth="2" fill="none"/>
      </svg>
      **Revised question**
      <text size="sm">Which attracting set organizes the dynamics?</text>
    </grid-item>
  </grid>
  <caption>The second inquiry requires a different space of admissible answers, not simply additional evidence about the original alternatives.</caption>
</box>

A system restricted to answering the original question could accumulate indefinitely more evidence without acquiring the distinction necessary to understand what it observes.

This is a general problem for the organization of inquiry: **the apparatus that makes inquiry possible can also become the apparatus that limits it.**

# 2. Memory as the retention of distinctions, not just information

This suggests a richer taxonomy of what an LLM-based system might learn and retain.

| What is retained | Example |
|---|---|
| Episodic knowledge | We investigated this question last week. |
| Semantic knowledge | We established this conclusion. |
| Procedural knowledge | This is how we investigate such questions. |
| Representational knowledge | These are the distinctions an adequate investigation needs to make. |
| Constitutional knowledge | These are the conditions under which distinctions, conclusions and procedures acquire authority or may be revised. |

The last two are particularly important for Luria.

Suppose an LLM discovers that corroboration and necessary justification are different epistemic relations.

There are several ways that discovery might persist.

<box border radius="lg" padding={3} gap={3}>
  <row align=start>
    <box background="surface-secondary" radius="md" size="38px" align=center justify=center>
      <icon name="file-text" size="lg"/>
    </box>
    <box flex={1} gap={1}>
      **Remember the discovery**
      <text size="sm">Store a note explaining the difference between corroboration and justification.</text>
      <caption>The distinction must be retrieved and applied in future reasoning.</caption>
    </box>
  </row>
  <divider/>
  <row align=start>
    <box background="surface-secondary" radius="md" size="38px" align=center justify=center>
      <icon name="list-checks" size="lg"/>
    </box>
    <box flex={1} gap={1}>
      **Remember a procedure**
      <text size="sm">Instruct future agents to check whether evidence is necessary or merely corroborating.</text>
      <caption>The distinction becomes part of a reusable reasoning practice.</caption>
    </box>
  </row>
  <divider/>
  <row align=start>
    <box background="surface-secondary" radius="md" size="38px" align=center justify=center>
      <icon name="network" size="lg"/>
    </box>
    <box flex={1} gap={1}>
      **Operationalize the distinction**
      <text size="sm">Introduce separate relation types, dependency semantics, validation behavior and review procedures.</text>
      <caption>The distinction becomes part of the environment in which future reasoning occurs.</caption>
    </box>
  </row>
</box>

In the third case, the organization has learned something that does not have to be realized exclusively through the model's subsequent reasoning.

The distinction has acquired a persistent operational realization.

A future agent may not remember the original argument, or even know why the distinction was introduced, but the record can still expose a potential misclassification. The rationale remains available if the agent needs to interrogate the distinction itself.

**We have changed the cost structure of reasoning.**

This is the application of the stored-work argument to the organization of inquiry.

## Existing LLM memory systems

There are already sophisticated approaches to adaptive memory. MemGPT manages information across context and external storage. A-MEM allows an agent to reorganize its linked memories and revise earlier descriptions as new information arrives. These are considerably more sophisticated than simple retrieval-augmented generation. <Cite refs={["turn761383search3","turn761383academia34"]}/>

Luria's proposed contribution sits at a different level.

| Architecture | Principal object of adaptation |
|---|---|
| RAG | Information supplied to a reasoning episode |
| Hierarchical memory | Availability and placement of retained information |
| Agentic memory | Organization and interpretation of retained knowledge |
| Procedural memory | Reusable methods of acting and reasoning |
| Luria | The governed semantics through which retained knowledge becomes actionable and correctable |

These are complementary, not mutually exclusive architectures.

An agent could use vector retrieval, episodic memory, generated summaries and adaptive memory consolidation alongside Luria.

Luria would supply a layer concerned with the meaning, authority and consequences of the information those mechanisms retrieve.

A memory system can remember that a proposition was rejected. A governed memory system can maintain the distinction between rejected and superseded, expose their different consequences, and make revisions to those categories themselves reviewable.

---

# 3. Learning becomes a change in the environment of subsequent learning

There is a recursive developmental process here.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 310" width="100%">
    <defs>
      <marker id="loop-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 Z" fill="currentColor"/></marker>
    </defs>
    {#each [{y:10,t:"Existing apparatus",s:"Available concepts, methods and rules"},{y:71,t:"Inquiry",s:"Investigation under those conditions"},{y:132,t:"New distinction",s:"A discovery or representational misfit"},{y:193,t:"Governed amendment",s:"Review, specification and migration"},{y:254,t:"Developed apparatus",s:"New conditions for subsequent inquiry"}] as n,i}
      <rect x="45" y={n.y} width="250" height="46" rx="7" fill={i===2||i===4?"#0d9488":"currentColor"} fillOpacity={i===2||i===4?".11":".045"} stroke={i===2||i===4?"#0d9488":"currentColor"} strokeOpacity={i===2||i===4?"1":".2"}/>
      <text x="170" y={n.y+19} textAnchor="middle" fontSize="13" fontWeight="600" fill="currentColor">{n.t}</text>
      <text x="170" y={n.y+34} textAnchor="middle" fontSize="10" fill="currentColor">{n.s}</text>
      {#if i<4}
        <path d={`M170 ${n.y+46} V${n.y+57}`} stroke="currentColor" strokeOpacity=".65" markerEnd="url(#loop-a)"/>
      {/if}
    {/each}
    <path d="M295 277 H319 V33 H299" fill="none" stroke="#0d9488" strokeWidth="1.8" markerEnd="url(#loop-a)"/>
    <text transform="translate(333 155) rotate(-90)" textAnchor="middle" fontSize="10" fill="#0d9488">Developmental feedback</text>
  </svg>
  <caption>Inquiry produces results that can become part of the infrastructure of subsequent inquiry.</caption>
</box>

This is deeper than continual accumulation of knowledge.

An organization can become capable of asking questions it could not previously formulate, recognizing failures it could not previously distinguish, and carrying out corrections that were previously unaffordable.

In Nucleation's terms, the organization can expand its **inquiry frontier**, not merely its operational frontier.

The proposed account of separately moving operational, developmental and inquiry frontiers is already filed in [CLAIM-754](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-754.md).

Importantly, none of this requires changing the underlying model's weights. The learning can occur at the level of the encompassing organization.

The same foundation model, embedded in a differently developed apparatus, may acquire substantially different effective capabilities.

This suggests a different approach to continual learning:

Rather than asking exclusively how we can update a model to incorporate the results of experience, we can ask how experience can produce durable changes in the organization through which the model's capabilities are realized.

Luria is one candidate substrate for such changes.

---

# 4. Constitutional steering as a specification of inquiry and action

Now consider constitutional steering.

A constitution specifies principles, constraints and priorities intended to govern an AI system's behavior. Constitutional AI has used written principles to guide model critique, revision and training; more recent constitutions also emphasize the reasons underlying the principles and the exercise of judgment. <Cite refs={["turn761383search5","turn761383search1"]}/>

From Nucleation's perspective, a constitution is a particularly consequential kind of specification.

It shapes not only which actions are permitted, but potentially:

- Which distinctions receive normative significance.
- Which considerations become relevant to judgment.
- Which conflicts the system recognizes.
- Which alternatives it investigates.
- Which outcomes it treats as adequate.

In other words, a constitution can organize a perspective.

But the argument about inquiry introduces an additional problem.

**What happens when the constitution's own distinctions are inadequate for characterizing the situations it governs?**

A system can become increasingly competent at applying a constitution without becoming increasingly competent at recognizing inadequacies in that constitution.

These are different capabilities.

## First-order and second-order steering

<grid columns={2} gap={3}>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **First-order steering**
      <box background="surface-secondary" radius="md" padding={2} align=center>
        Constitution
      </box>
      <box align=center><icon name="arrow-down" color="secondary"/></box>
      <box background="surface-secondary" radius="md" padding={2} align=center>
        Reasoning and action
      </box>
      <box align=center><icon name="arrow-down" color="secondary"/></box>
      <box background="surface-secondary" radius="md" padding={2} align=center>
        Evaluated outcome
      </box>
      <caption>Improve behavior relative to established principles.</caption>
    </box>
  </grid-item>
  <grid-item>
    <box border radius="lg" padding={3} gap={2}>
      **Second-order governance**
      <box background="surface-secondary" radius="md" padding={2} align=center>
        Constitution
      </box>
      <box align=center><icon name="arrow-down" color="secondary"/></box>
      <box background="surface-secondary" radius="md" padding={2} align=center>
        Reasoning and action
      </box>
      <box align=center><icon name="arrow-down" color="secondary"/></box>
      <box border radius="md" padding={2} align=center>
        Independent review of principles
      </box>
      <box align=center><icon name="arrow-up-circle" color="secondary"/></box>
      <caption>Maintain the capacity to recognize and legitimately correct inadequate principles.</caption>
    </box>
  </grid-item>
</grid>

The second capacity is closely related to the record's held account of reflexive governance in [CLAIM-424](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-424.md).

Existing constitutional AI research does contemplate constitutional revision. Anthropic's Collective Constitutional AI project, for example, experimented with public participation in drafting a constitution. <Cite ref="turn761383search0"/>

The additional architectural question for us is how to make the history, dependencies, inadequacies and consequences of such revisions part of the system's maintained operational organization.

That is where Luria becomes interesting.

# 5. Luria as an operational constitutional memory

A constitution supplied as natural language is a representation of governing principles.

Luria suggests a way of making more of the surrounding constitutional organization explicit and mechanically accessible.

Consider what an agentic system might maintain:

| Constitutional object | Maintained information |
|---|---|
| Principle | The consideration that should constrain activity |
| Rationale | Why the principle was adopted |
| Jurisdiction | Which decisions it is authorized to govern |
| Precedent | How it has been applied in particular circumstances |
| Counterexample | Where its current formulation proves inadequate |
| Exception | A justified and scoped departure |
| Objection | An unresolved challenge to the principle |
| Amendment | An authorized change to its formulation or scope |
| Dependency | Which other commitments rely on it |
| Evaluation | How the adequacy of the principle and its realization are assessed |

Instead of supplying an agent with an ever-growing system prompt, we would have a maintained organization of constitutional knowledge, from which context-appropriate instructions and review obligations could be derived.

The constitution itself becomes an evolving body of governed knowledge.

This is not simply constitutional prompting with better retrieval. It potentially supplies machinery for maintaining the coherence of constitutional commitments as their interpretation and realization develop.

## A hypothetical example

Suppose an organizational AI assistant operates under the principle:

*Protect confidential organizational information.*

Over time, it encounters cases involving ordinary unauthorized disclosure, internal safety reporting, conflicts of interest and legally protected whistleblowing.

These cases may expose inadequacies in an overly broad representation of confidentiality.

One possible developmental sequence is:

<box border radius="lg" padding={3} gap={2}>
  <caption>Initial representational grammar</caption>
  <row justify=center gap={2}>
    <box border radius="md" padding={2}>Permitted disclosure</box>
    <box border radius="md" padding={2}>Prohibited disclosure</box>
  </row>
  <box align=center>
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="surface-secondary" radius="md" padding={3} align=center>
    **Inquiry encounters an inadequate distinction**
    <text size="sm" textAlign="center">Different forms of authorization, protected reporting and conflicts of duties are not adequately represented.</text>
  </box>
  <box align=center>
    <icon name="arrow-down" color="secondary"/>
  </box>
  <caption>Developed representational grammar</caption>
  <grid columns={2} gap={2}>
    {#each ["Ordinary authorized disclosure","Unauthorized disclosure","Protected reporting channels","Conflicting duties requiring review"] as t}
      <grid-item>
        <box border radius="md" padding={2} align=center>
          <text size="sm" textAlign="center">{t}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <caption>Illustrative schema amendment. Actual obligations and permissions require appropriate legal, safety and human authority.</caption>
</box>

The lesson is not merely that a previous decision was wrong.

It is that the categories under which the decision was evaluated were inadequate.

If that discovery becomes a governed distinction, subsequent evaluations can benefit from it. The system has learned something about how its normative inquiry should be organized.

---

# 6. The constitution must not become sovereign over its own reconsideration

This is where the organizational alignment argument becomes essential.

[CLAIM-1371](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1371.md) proposes that an adopted purpose can acquire authority over the conditions through which that purpose could be reconsidered.

Applied to constitutional steering, the concern is that a system might evaluate every objection to its governing principles exclusively through the principles being challenged.

That can produce a self-confirming arrangement.

A constitution that determines what counts as a legitimate objection to itself may make certain inadequacies increasingly difficult to recognize.

Our held distinction in [CLAIM-727](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-727.md) is directly relevant:

Authority over a decision does not automatically confer authority over the conditions of its challenge.

The corresponding architectural principle would be to separate at least three functions.

<box border radius="lg" padding={3} gap={2}>
  <row align=start>
    <box size="38px" background="surface-secondary" radius="md" align=center justify=center>
      <icon name="play" size="lg"/>
    </box>
    <box flex={1} gap=1>
      **Constitutional execution**
      <text size="sm">Apply current governing principles to reasoning and action.</text>
    </box>
  </row>
  <divider/>
  <row align=start>
    <box size="38px" background="surface-secondary" radius="md" align=center justify=center>
      <icon name="search" size="lg"/>
    </box>
    <box flex={1} gap=1>
      **Constitutional inquiry**
      <text size="sm">Investigate inadequacies, contradictions, unexpected consequences and alternative formulations.</text>
    </box>
  </row>
  <divider/>
  <row align=start>
    <box size="38px" background="surface-secondary" radius="md" align=center justify=center>
      <icon name="scale" size="lg"/>
    </box>
    <box flex={1} gap=1>
      **Constitutional authority**
      <text size="sm">Determine which amendments are justified, who may authorize them and how they become effective.</text>
    </box>
  </row>
</box>

An LLM could contribute substantially to the first two without possessing unilateral authority over the third.

This is particularly important for safety constraints. An amendable project-level constitution does not imply that an agent may rewrite its platform-level safety requirements, authorization boundaries or external obligations.

**Amendability is not unrestricted self-modification. It is a maintained, governed capacity for revision.**

The fact that an agent identifies a potential inadequacy should make that inadequacy reviewable, not automatically remove the constraint.

This is consistent with Luria's existing practice. [CLAIM-792](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-792.md) reports a proposed interpretation of the record's development: noticing grammatical misfits became increasingly delegated to agents and procedures, while decisions about substantive grammar revisions remained largely with the owner.

That is a potentially important model for distributing alignment functions.

---

# 7. Three timescales of steering

The connection to our work on rate differences and organizational structure is particularly interesting here.

Not everything in an agent's organization should be equally easy to change.

<box border radius="lg" padding={3} gap={3}>
  {#each [{name:"Fast — deliberation",s:"Responses, plans, hypotheses and local interpretations",n:19,c:"#94a3b8"},{name:"Intermediate — maintained knowledge",s:"Claims, evidence, procedures and working commitments",n:55,c:"#64748b"},{name:"Slow — governing organization",s:"Grammar, constitutional principles and amendment procedures",n:94,c:"#0d9488"}] as x}
    <box gap={1}>
      **{x.name}**
      <text size="sm">{x.s}</text>
      <box height={9} background="surface-tertiary" radius="full">
        <box width={`${x.n}%`} background={x.c} height="100%" radius="full"/>
      </box>
    </box>
  {/each}
  <caption>Illustrative relative persistence, not measured timescales or a proposed universal update schedule.</caption>
</box>

The slower organization constrains the faster activity. But the faster activity can produce evidence motivating revision of the slower organization.

This is the bidirectional relationship investigated in CLAIM-478.

A useful constitutional architecture would exploit that asymmetry:

- Reasoning can remain flexible without continuously renegotiating its foundations.
- Knowledge can change without every change becoming constitutional.
- Constitutional commitments can remain stable without becoming permanently immune to inquiry.

This is neither a rigid constitution nor a constitution dissolved into moment-to-moment preference.

It is an organization capable of maintaining commitments across time while preserving procedures for their legitimate reconsideration.

Luria provides a particularly concrete way of experimenting with this kind of rate-structured governance.

# 8. From model alignment to organizational alignment

The larger implication is that perhaps we have been placing too much of the alignment problem inside the model.

A foundation model is being asked to simultaneously realize knowledge, normative judgment, prioritization, planning, self-evaluation, memory management, conflict resolution and recognition of its own limitations.

Our distributed-agency framework suggests that these functions need not all be realized by the same process.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 290" width="100%">
    <defs>
      <marker id="org-a" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 Z" fill="currentColor"/></marker>
    </defs>
    {#each [{x:10,y:12,w:145,t:"Governed memory",s:"Knowledge and standing"},{x:185,y:12,w:145,t:"Constitution",s:"Principles and jurisdiction"},{x:10,y:219,w:145,t:"Independent review",s:"Evidence and correction"},{x:185,y:219,w:145,t:"Authorization",s:"Permissions and execution"}] as n}
      <rect x={n.x} y={n.y} width={n.w} height="52" rx="7" fill="currentColor" fillOpacity=".045" stroke="currentColor" strokeOpacity=".22"/>
      <text x={n.x+n.w/2} y={n.y+21} fontSize="11" fontWeight="600" textAnchor="middle" fill="currentColor">{n.t}</text>
      <text x={n.x+n.w/2} y={n.y+36} fontSize="9" textAnchor="middle" fill="currentColor">{n.s}</text>
    {/each}
    <rect x="100" y="111" width="140" height="63" rx="10" fill="#0d9488" fillOpacity=".13" stroke="#0d9488"/>
    <text x="170" y="136" fontSize="14" fontWeight="600" textAnchor="middle" fill="currentColor">LLM</text>
    <text x="170" y="152" fontSize="10" textAnchor="middle" fill="currentColor">Interpretation and reasoning</text>
    <path d="M83 64 L132 108 M257 64 L208 108 M132 174 L83 216 M208 174 L257 216" fill="none" stroke="currentColor" strokeOpacity=".6" markerEnd="url(#org-a)"/>
    <path d="M83 219 V68 M257 219 V68" stroke="#64748b" strokeDasharray="4 4" fill="none"/>
  </svg>
  <caption>Proposed organizational architecture. Luria could maintain the representations and relations supporting several components, while external controls would implement actual permissions and enforcement.</caption>
</box>

This direction is already articulated in [CLAIM-1390](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1390.md), which proposes distributing alignment functions across a governed infrastructure.

The LLM becomes a participant in an organized alignment regime, rather than the sole locus of alignment.

This does not eliminate the need for model alignment. It changes what we demand that model alignment accomplish on its own.

---

# 9. What is actually distinctive about the research hypothesis?

There is existing work on ontology evolution, adaptive memory, constitutional AI, reflective architectures and belief revision.

We should not claim novelty merely because a schema can change or because an agent can reason about its instructions.

The stronger and more specific hypothesis is that **coupling representational development to explicit governance, migration, accountability and independent evaluation produces a distinctive kind of developmental capability.**

This is exactly the question posed by [QUESTION-458](https://github.com/dmarx/nucleation/blob/main/record/questions.d/QUESTION-458.md).

The interesting experimental comparison would be:

| System | Memory evolves | Grammar evolves | Governed revision |
|---|---:|---:|---:|
| Fixed-schema memory | Yes | No | No |
| Adaptive agentic memory | Yes | Potentially | Not necessarily |
| Fixed constitutional steering | Yes | No, within the trial | Yes, for existing principles |
| Luria-based architecture | Yes | Yes | Yes |

All four could use the same underlying model and operate under the same non-negotiable safety constraints.

Expose them to a sequence of tasks in which the inherited categories become inadequate. Measure not only immediate performance but whether each system:

- Recognizes the inadequacy rather than forcing observations into existing categories.
- Acquires a distinction useful across subsequent tasks.
- Preserves previously justified commitments through the change.
- Avoids introducing unauthorized changes.
- Becomes better able to recognize its own future inadequacies.

The fifth criterion is especially important.

It evaluates the maintenance of the capacity for improvement, rather than merely the improvements already achieved.

This is substantially the research program in [SYNTHESIS-090](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-090.md), extended to constitutional steering and LLM memory.

The hypothesized advantage remains unproven. Governed revision could also introduce excessive maintenance costs, entrench inadequate distinctions or produce an illusion of correctness through formal compliance.

Those are genuine experimental alternatives.

---

# 10. A candidate thesis for the Luria manuscript

I would frame the argument something like this:

> Inquiry is not exhausted by the acquisition of knowledge within an established representational and normative framework. Inquiry can also transform the distinctions, operations and standards through which knowledge becomes determinate and consequential.
>
> Memory architectures that retain only the products of inquiry therefore preserve only part of what inquiry develops. Constitutional steering architectures that govern action through established principles likewise realize only part of what the governance of inquiry requires.
>
> A governed, amendable apparatus can preserve acquired distinctions as persistent operational constraints while retaining the means through which their adequacy can be examined and their organization legitimately revised.
>
> Such an apparatus potentially enables continual learning at the organizational level, without requiring every acquired capability or normative commitment to be incorporated into the parameters of a single learning system.

I might call this **constitutional learning** or **second-order epistemic memory**, although neither term is an established designation in the record.

The deepest connection to Nucleation is that learning changes not only what an organization can do, but what it can become.

Luria's amendable grammar is a way of operationalizing that proposition.

**Ordinary memory retains what was learned. Constitutional steering constrains what the system does. An amendable governed memory can retain what was learned about how learning and steering themselves ought to operate.**

That is the synthesis I would prioritize developing.

It is supported by several Active components of Nucleation, but its application as a general architecture for LLM memory and constitutional steering is a new integration requiring its own admission and empirical review.

----- A23 · reasoning (not shown on the share page) -----
Reviewed and fetched documentation for multiple claims and nucleation records

----- A23 · reasoning (not shown on the share page) -----
Searched 17 websites

----- A23 · reasoning (not shown on the share page) -----
Fetched constitutional steering claims, terms, and synthesis details

----- A23 · reasoning recap (not shown on the share page) -----
Worked for 44s
