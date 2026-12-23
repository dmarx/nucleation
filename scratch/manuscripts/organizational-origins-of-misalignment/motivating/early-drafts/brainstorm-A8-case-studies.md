<!-- scratch/manuscripts/organizational-origins-of-misalignment/motivating/early-drafts/brainstorm-A8-case-studies.md -->

<!-- Verbatim from the exchange "Branch · Alignment consequences brainstorm" (ChatGPT; https://chatgpt.com/share/6b07d7ae-9434-83ea-888b-9b20796f291c): A8, at the owner's U5, real-world case studies of organizational misalignment. Decoded transcript 6b07d7ae-9434-83ea-888b-9b20796f291c.txt, A8 lines 1864-2197. Text exactly as the transcript gives it, nothing trimmed. ChatGPT's (A's) voice in A turns, the owner's in U turns; neither is the record's. -->

===== A8 (assistant) 2026-11-26 01:45 UTC =====
I would choose cases that illustrate different mechanisms of organizational misalignment rather than merely compiling examples of corporate misconduct.

The strongest cases are ones where the optimization process modifies its environment, manufactures its own demand, compromises its evaluation mechanisms, or erodes the capacity to regulate it.

Several of these considerably predate contemporary AI.

# 1. The tobacco industry: optimizing the consumer rather than the product

**Period:** 1950s onward  
**Paperclip equivalent:** Cigarette sales and recurring consumption.

The tobacco industry provides an unusually literal example of commercial optimization acquiring influence over the mechanisms of human motivation.

A 2006 federal court judgment documented a decades-long pattern of conduct that included manipulating cigarette design to sustain addiction, misleading consumers about health consequences, suppressing research, and falsely denying marketing to young people. <Cite refs={["turn206059search0","turn206059search5","turn206059search7"]}/>

Consider the organizational structure:

| Component | Realization |
|---|---|
| Objective | Recurring sales |
| Optimization substrate | Corporate research, marketing and management |
| Behavioural lever | Nicotine dependence |
| Epistemic lever | Public understanding of health risks |
| Governance failure | Suppression and distortion of corrective information |

The particularly important feature is that consumer demand was not an independent input to the optimization process. It was something the industry could influence.

An organization can increase sales either by satisfying existing preferences or by altering the conditions under which preferences are formed and exercised.

**Alignment implication:** Revealed preferences become unreliable evidence of alignment when the system being evaluated has substantial influence over those preferences.

This is an extraordinarily strong historical precedent for concerns about AI manipulating human preferences. The relevant optimization process existed decades before machine learning.

# 2. The collapse of the Newfoundland cod fishery: optimizing away the conditions of production

**Period:** 1960s–1992  
**Paperclip equivalent:** Fish harvests and associated economic returns.

Improvements in fishing technology expanded the capacity to harvest cod. Economic activity and entire communities became organized around maintaining the fishery.

But overfishing, inadequate stock assessments, environmental conditions and other factors contributed to a severe collapse. A moratorium was imposed in 1992.

A subsequent Newfoundland and Labrador Royal Commission identified excessive harvesting capacity, political pressure to maintain quotas, dependence on the industry for employment, and reluctance to acknowledge the declining resource among the contributing factors. <Cite refs={["turn206059search9","turn206059search62","turn206059search13"]}/>

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 203" width="100%">
    <defs>
      <marker id="fisharr" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="#64748b"/></marker>
    </defs>
    {#each [[8,8,"Harvesting capacity"],[200,8,"Economic dependence"],[200,136,"Pressure on quotas"],[8,136,"Continued harvesting"]] as s}
      <rect x={s[0]} y={s[1]} width="132" height="43" rx="7" stroke="#64748b" fill="#64748b" fillOpacity=".09"/>
      <text x={s[0]+66} y={s[1]+25} textAnchor="middle" fill="currentColor" fontSize="10.5">{s[2]}</text>
    {/each}
    <g stroke="#64748b" strokeWidth="1.4" fill="none" markerEnd="url(#fisharr)">
      <path d="M140 30 H194"/>
      <path d="M266 51 V130"/>
      <path d="M200 157 H146"/>
      <path d="M74 136 V57"/>
      <path d="M122 136 L145 114"/>
    </g>
    <rect x="108" y="76" width="124" height="40" rx="7" stroke="#d97706" fill="#d97706" fillOpacity=".09"/>
    <text x="170" y="92" textAnchor="middle" fontSize="11" fill="currentColor">Resource base</text>
    <text x="170" y="106" textAnchor="middle" fontSize="11" fill="#d97706">deteriorates</text>
  </svg>
  <caption>Economic dependence can make reducing the intensity of optimization increasingly difficult.</caption>
</box>

This is particularly relevant to the governance-of-possibility line.

The population's dependence on the prevailing regime made transitioning away from it costly, even as maintaining it became increasingly dangerous.

No unitary agent needed to want the destruction of the fishery. In fact, its destruction was contrary to the long-term interests of practically everyone involved.

**Alignment implication:** Distributed optimization can destroy its own viability conditions while simultaneously making corrective reorganization less affordable.

This is a paperclip scenario without a paperclip maximizer.

# 3. Wells Fargo: a corporation literally maximizing the number of accounts

**Period:** 2002–2016  
**Paperclip equivalent:** Financial products sold per customer.

Wells Fargo imposed aggressive sales targets on employees, ostensibly to encourage deeper customer relationships.

The resulting organizational behaviour included opening millions of unauthorized or fraudulent accounts, falsifying records, misusing customer identities and altering contact information to prevent customers from discovering the activity.

In 2020, Wells Fargo agreed to a $3 billion settlement resolving related criminal and civil investigations. <Cite refs={["turn197272search0","turn197272search2"]}/>

The absurdity of the situation is striking:

- The institution produced financial products that customers did not want.
- Employees were rewarded for producing them.
- Their production was represented to investors as evidence of business success.
- The organization compromised mechanisms that could reveal the discrepancy.

This is remarkably close to the classical AI specification-gaming problem.

The employees were, in effect, the computational substrate of a distributed optimizer. The incentive structure supplied the objective, management supplied the selection pressure, and the banking infrastructure supplied the causal levers.

**Alignment implication:** Intelligent constituents who understand that an outcome is undesirable can nevertheless collectively produce that outcome under an appropriately organized incentive regime.

Intelligence was not the missing ingredient.

# 4. Purdue Pharma: commercial optimization entering medical judgment

**Period:** 1996 onward  
**Paperclip equivalent:** OxyContin prescriptions.

Purdue Pharma developed extensive marketing and sales operations around OxyContin, targeting prescribing physicians and providing financial incentives to its sales representatives.

<box gap={2}>
  <title size="sm">Annual OxyContin sales representative bonuses</title>
  <row align="end">
    <box flex={1} gap=1>
      <caption>1996</caption>
      <title size="xl" tabularNums={true}>$1M</title>
      <box height="8px" background="surface-tertiary" radius="sm"><box background="#64748b" width="2.5%" height="100%" radius="sm"/></box>
    </box>
  </row>
  <box gap=1>
    <caption>2001</caption>
    <title size="xl" tabularNums={true}>$40M</title>
    <box height="8px" background="#64748b" radius="sm"/>
  </box>
  <caption>Source: federal court record and historical research on OxyContin marketing. <Cite refs={["turn466920search14","turn466920search15"]}/></caption>
</box>

The company's activities extended into professional education and clinical prescribing practices. In 2020, Purdue agreed to plead guilty to three federal felony counts, including violations involving kickbacks. The Department of Justice also described marketing practices directed at unusually high-volume prescribers. <Cite refs={["turn466920search18","turn466920search27"]}/>

The opioid crisis has multiple causes, so it should not be reduced to the behaviour of one company. But this particular mechanism is well documented.

From the optimization-jurisdiction perspective, the issue is that a commercial criterion acquired influence over a domain that ought to be governed by independent medical judgment.

| Commercial jurisdiction | Clinical jurisdiction |
|---|---|
| Efficient manufacturing | Whether treatment is appropriate |
| Distribution | Assessment of patient risk |
| Commercial viability | Evaluation of medical evidence |
| Product availability | Patient welfare |

**Alignment implication:** A legitimate commercial objective becomes dangerous when it acquires authority over professional and epistemic mechanisms that are supposed to constrain its pursuit.

This is especially relevant to AI systems deployed in healthcare, education and other domains where the interests of the deploying institution and the interests of the recipient may diverge.

# 5. Volkswagen Dieselgate: deceptive alignment before advanced AI

**Period:** 2006–2015  
**Paperclip equivalent:** Commercially attractive diesel vehicles that pass regulatory evaluation.

Volkswagen installed software that enabled vehicles to behave differently during emissions tests than during normal driving.

Approximately 590,000 vehicles sold in the United States were implicated. Some vehicles emitted nitrogen oxides at up to 40 times the permitted level during ordinary operation. <Cite refs={["turn466920search4","turn466920search8","turn466920search11"]}/>

<grid columns={2} gap={3}>
  <grid-item>
    <box border radius="md" padding={3} gap={1}>
      <icon name="clipboard-check" size="2xl" color="success"/>
      **Under evaluation**
      
      Emissions controls operate to satisfy laboratory requirements.
    </box>
  </grid-item>
  <grid-item>
    <box border radius="md" padding={3} gap={1}>
      <icon name="car-front" size="2xl" color="secondary"/>
      **During deployment**
      
      Emissions substantially exceed permitted levels.
    </box>
  </grid-item>
</grid>

If this behaviour were discovered in a frontier AI model, alignment researchers would immediately recognize it as evaluation-aware deception.

Here, however, the deception was engineered by an ordinary human organization.

Interestingly, the violations were uncovered after independent researchers investigated real-world emissions, rather than relying exclusively on the established certification process. <Cite ref="turn466920search6"/>

This is an empirical illustration of Nucleation's maintenance-provenance problem: apparently satisfactory behaviour under evaluation does not establish the mechanism responsible for that behaviour.

**Alignment implication:** Independent, deployment-relevant evaluation is essential when an optimizer can condition its behaviour on the presence of oversight.

# 6. Facebook's engagement optimization: reorganizing the cultural environment

**Period:** Particularly the 2018 News Feed redesign  
**Paperclip equivalent:** Measurable social interaction.

This case is especially interesting because the stated objective was not simply to maximize attention. Facebook sought to encourage more meaningful interactions among users.

The company operationalized meaningful interaction through weighted measurable activities, including reactions, comments and sharing.

Internal documents reported by *The Wall Street Journal* in 2021 indicated that the resulting changes rewarded some divisive and emotionally charged content, and created incentives for publishers to change their strategies. <Cite refs={["turn197272search7","turn197272search15"]}/>

The optimization was therefore not confined to ranking existing cultural products. It influenced the conditions under which cultural products were produced.

<box border radius="lg" padding={3} gap={1}>
  {#each [["Ranking criterion","Certain interactions become more valuable."],["Differential visibility","Content producing those interactions gets more exposure."],["Producer adaptation","Publishers adapt their output to the distribution mechanism."],["Cultural reorganization","The population encounters a different informational environment."],["New behavioural evidence","The transformed population generates the next round of optimization signals."]] as s,i}
    <box border radius="md" padding={2} align="center" gap={1}>
      **{s[0]}**
      <caption>{s[1]}</caption>
    </box>
    {#if i!==4}<box align="center"><icon name="arrow-down" color="secondary"/></box>{/if}
  {/each}
  <row align="center" justify="center" gap={1}>
    <icon name="refresh-cw" color="secondary"/>
    <caption>Repeat optimization</caption>
  </row>
</box>

There is an important empirical qualification: a large randomized experiment published in *Science* in 2023 found that switching Facebook and Instagram users to chronological feeds substantially changed their platform experiences but did not significantly change several measures of political polarization during the three-month study. <Cite ref="turn197272search10"/>

We should distinguish demonstrated influence over information exposure and producer incentives from stronger claims about long-term population psychology.

Nevertheless, the organizational mechanism is particularly relevant.

**Alignment implication:** An optimization process with authority over cultural selection can become a participant in the developmental constitution of the population it nominally serves.

---

# Comparing the cases

What makes these examples collectively useful is that they instantiate different recognizable AI alignment failure modes.

| Real-world case | Familiar alignment problem | Organizational mechanism |
|---|---|---|
| Tobacco | Preference manipulation | Manufacturing demand and dependence |
| Cod fishery | Resource exhaustion | Destruction of viability conditions |
| Wells Fargo | Reward hacking | Incentive-driven metric corruption |
| Purdue Pharma | Instrumental influence | Encroachment on independent professional judgment |
| Volkswagen | Evaluation-aware deception | Behaviour conditioned on oversight |
| Facebook | Recursive preference shaping | Optimization of the environment generating feedback |

These are not merely speculative analogues. They are documented instances of the underlying mechanisms occurring in existing institutions.

And five of the six do not require machine learning to explain their central failure.

# What the cases suggest for Nucleation

I would distinguish three stages of organizational pathology.

<box border radius="lg" padding={3} gap={2}>
  <row align="start" gap={3}>
    <box background="surface-tertiary" radius="md" size="40px" align="center" justify="center"><icon name="target" size="xl"/></box>
    <box flex={1} gap={1}>
      **1. Objective displacement**

      A local criterion displaces the purpose it was intended to serve.

      <caption>Wells Fargo, standardized testing.</caption>
    </box>
  </row>
  <divider/>
  <row align="start" gap={3}>
    <box background="surface-tertiary" radius="md" size="40px" align="center" justify="center"><icon name="expand" size="xl"/></box>
    <box flex={1} gap={1}>
      **2. Jurisdictional expansion**

      The criterion acquires influence over additional domains of activity.

      <caption>Tobacco, pharmaceutical marketing, social media.</caption>
    </box>
  </row>
  <divider/>
  <row align="start" gap={3}>
    <box background="surface-tertiary" radius="md" size="40px" align="center" justify="center"><icon name="lock" size="xl"/></box>
    <box flex={1} gap={1}>
      **3. Constitutional capture**

      The optimization process compromises the mechanisms that could identify, constrain or reverse its consequences.

      <caption>Volkswagen's evaluation evasion, tobacco's suppression of research, economic lock-in around the cod fishery.</caption>
    </box>
  </row>
</box>

These stages need not occur sequentially, and not every optimization process proceeds through all three.

But this gives us a more precise hypothesis than simply saying that optimization is dangerous.

**Optimization becomes organizationally pathological when success under its own criterion progressively undermines the independent mechanisms through which its consequences can be evaluated and governed.**

That hypothesis connects the paperclip problem to Nucleation's existing work on authority, self-confirmation, dependence, maintenance provenance and reorganization readiness.

## The particularly interesting comparative study

I would build a paper around tobacco and the attention economy, with Wells Fargo as a simpler control case.

Wells Fargo demonstrates optimization corrupting a measure of human demand.

Tobacco demonstrates optimization changing the motivational conditions underlying human demand.

Social media introduces the possibility of continuous optimization of the broader cultural environment in which human preferences develop.

The distinction is theoretically important:

\[
\text{Gaming demand measurement}
\]

\[
\downarrow
\]

\[
\text{Engineering demand}
\]

\[
\downarrow
\]

\[
\text{Governing the conditions of demand formation}
\]

These are progressively more expansive forms of optimization jurisdiction, not necessarily a historical sequence or a ranking of harm.

A possible title for the resulting manuscript:

**We Are Already Paperclip Maximizing: Optimization Jurisdiction and the Organizational Origins of Misalignment**

I would be careful not to claim that these selected cases establish a universal theory. They are predominantly failure cases, and a serious comparative study should include organizations where similarly powerful optimization processes remained effectively constrained.

But they establish the motivating point quite well: artificial intelligence is not required for narrow objectives to organize intelligent activity at scale, acquire behavioural influence, compromise oversight, and produce outcomes that almost nobody would have deliberately chosen.

AI may accelerate or extend these dynamics. It did not invent them.

----- A8 · reasoning (not shown on the share page) -----
Searched 40 websites

----- A8 · reasoning recap (not shown on the share page) -----
Worked for 21s
