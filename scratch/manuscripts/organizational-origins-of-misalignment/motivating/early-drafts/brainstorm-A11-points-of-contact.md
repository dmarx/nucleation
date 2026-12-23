<!-- scratch/manuscripts/organizational-origins-of-misalignment/motivating/early-drafts/brainstorm-A11-points-of-contact.md -->

<!-- Verbatim from the exchange "Branch · Alignment consequences brainstorm" (ChatGPT; https://chatgpt.com/share/6b07d7ae-9434-83ea-888b-9b20796f291c): A11, at the owner's U6, points of contact with the record. Decoded transcript 6b07d7ae-9434-83ea-888b-9b20796f291c.txt, A11 lines 2210-2767. Text exactly as the transcript gives it, nothing trimmed. ChatGPT's (A's) voice in A turns, the owner's in U turns; neither is the record's. -->

===== A11 (assistant) 2026-11-26 01:47 UTC =====
There are several much more direct points of contact than our discussion so far has acknowledged. In particular, Nucleation's recent [Memes, Contracts, and Systemic Normativity synthesis (SYNTHESIS-125)](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-125.md) already contains substantial material bearing on corporate objectives, the attention economy, implicit institutional commitments, and the organization of normative ignorance.

The connection is not merely that Nucleation provides a theory under which we can describe paperclip maximization. Some of its existing claims offer ways to distinguish mechanisms that the paperclip metaphor itself conflates.

# I. What does an optimization objective actually exclude?

## 1. Normative standing versus inclusion in an objective function

[CLAIM-1252: Standing constrains what an agent may optimize](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1252.md) is almost exactly the thesis we arrived at in our previous discussion, but makes an important additional distinction.

It separates **instrumental recognition from normative recognition**.

| Party | Instrumental recognition | Normative recognition |
|---|---|---|
| Employee | Source of labour and expertise | Person with justified claims about working conditions |
| Customer | Revenue and lifetime value | Person owed appropriate treatment |
| Community | Source of social acceptance | Population with standing over decisions affecting it |
| Regulator | Constraint on profitable activity | Institution authorized to impose legitimate restrictions |
| AI user | Source of positive feedback | Person whose autonomy may constrain the system |

The distinction is not whether an optimizer knows about these parties or even whether it cares about their welfare.

It is whether their claims can have practical authority independently of their contribution to the prevailing objective.

The claim offers a discriminating test: what happens when respecting another party's justified claim ceases to be advantageous, holding reputational and other instrumental benefits fixed?

This has significant implications for AI alignment. Including human welfare in an objective function is not necessarily equivalent to recognizing human normative standing.

A human right might instead constrain what the system is entitled to optimize in the first place.

## 2. Normative agnotology: knowing the harm without admitting its significance

The same claim develops a concept that seems particularly important for understanding the historical cases: **normative agnotology**.

We normally think of institutional ignorance as a failure to discover or acknowledge facts. But an organization may possess accurate information about harm while systematically preventing that information from acquiring practical significance.

Consider the following distinctions:

| Kind of organizational failure | Example |
|---|---|
| Factual | A company does not know its product causes harm. |
| Representational | It lacks categories for describing the harm. |
| Normative | It knows about the harm but considers it relevant only insofar as it affects revenue. |
| Volitional | It recognizes an obligation but cannot make that obligation prevail over competing demands. |
| Reflexive | It cannot revise the mechanisms that determine which obligations acquire authority. |

These are not interchangeable failures, and they require different remedies.

Providing better information addresses only the first.

This reframes an important class of alignment problems. A model or corporation could have an extremely accurate world model, understand the adverse consequences of its activity, and continue producing them because of how its authority relations are organized.

**The failure is not epistemic competence. It is the organization of normative efficacy.**

# II. The attention economy is already an explicit research line

## 3. Economically weighted demand is not collective preference

[CLAIM-658: A responsive minority can set a revenue design](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-658.md) contains a small but particularly useful mathematical result.

Suppose a population consists of 100 people, five of whom engage with a product much more frequently than the others.

{@body const [activity,setActivity]=DIL.useState(30)}
{@body const share=5*activity/(95+5*activity)*100}
<card gap={3}>
  <title>Whose preferences does the optimizer observe?</title>
  <row align="center">
    <label>Minority activity multiplier</label>
    <spacer/>
    <title size="lg" tabularNums={true}>{activity}×</title>
  </row>
  <slider min={1} max={100} step={1} value={activity} onChange={setActivity}/>
  <box gap={1}>
    <text weight="medium" size="sm">Share of the population</text>
    <row height={26} gap={0} radius="sm" clip>
      <box background="#64748b" width="95%" align="center" justify="center"><text color="#ffffff" size="xs">95%</text></box>
      <box background="#d97706" width="5%"/>
    </row>
    <text size="sm" weight="medium">Share of observed activity</text>
    <row height={26} gap={0} radius="sm" clip>
      <box background="#64748b" width={`${100-share}%`} align="center" justify="center"><text size="xs" color="#ffffff">{(100-share).toFixed(1)}%</text></box>
      <box background="#d97706" width={`${share}%`} align="center" justify="center">{#if share>12}<text color="#ffffff" size="xs">{share.toFixed(1)}%</text>{/if}</box>
    </row>
  </box>
  <row wrap="wrap" gap={3}>
    <row align="center" gap={1}><box background="#64748b" size="10px" radius="full"/><caption>95 people</caption></row>
    <row align="center" gap={1}><box background="#d97706" size="10px" radius="full"/><caption>5 people</caption></row>
  </row>
  <divider/>
  The minority constitutes 5% of the population but generates **{share.toFixed(1)}% of its measured activity.**
  <caption>Reconstruction of the record's illustrative weighting calculation.</caption>
</card>

More importantly, the claim shows that what determines a revenue-optimal product design is not simply the size of each population segment, or even its current spending share. It is the marginal revenue response of that segment to changes in the design.

If

\[
J(\theta)=\sum_g n_g r_g(\theta)
\]

then the influence of group \(g\) on optimization is mediated by

\[
n_g\nabla_\theta r_g(\theta).
\]

A small minority can therefore determine the design of a product used by everybody.

This is a mechanism for population-level misalignment that does not require manipulation, preference change, deception, or even a mismeasured economic objective.

It could have applications to mobile games, social media, subscription businesses, political fundraising, and AI systems trained on activity-weighted user feedback.

The mathematical result is demonstrated under its assumptions; the broader empirical applications remain proposed.

## 4. Investigative journalism and endogenous ignorance

[CLAIM-656: Attention revenue selects against investigation](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-656.md) goes even further.

The hypothesis is that investigative journalism is especially disadvantaged by attention-based allocation because:

- Its value often accrues to people who never purchase or read the reporting.
- Its findings cannot demonstrate demand before they have been discovered.
- The organizational capacity required to produce those findings can decay through disuse.

The stipulated [CASE-247: The newsroom that defunds investigations](https://github.com/dmarx/nucleation/blob/main/record/cases.d/CASE-247.md) makes the resulting dynamic particularly clear.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 252" width="100%">
    <defs>
      <marker id="newsarr" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="#64748b"/></marker>
    </defs>
    {#each [[102,8,"Low measured demand"],[205,88,"Reduced funding"],[102,211,"Fewer discoveries"],[5,88,"Less evidence of value"]] as s}
      <rect x={s[0]} y={s[1]} width="132" height="33" rx="7" stroke="#64748b" fill="#64748b" fillOpacity=".08"/>
      <text x={s[0]+66} y={s[1]+20} textAnchor="middle" fill="currentColor" fontSize="10.5">{s[2]}</text>
    {/each}
    <g stroke="#64748b" strokeWidth="1.4" markerEnd="url(#newsarr)" fill="none">
      <path d="M234 25 Q271 25 271 82"/>
      <path d="M271 121 V167 Q271 227 240 227"/>
      <path d="M102 227 Q71 227 71 167 V127"/>
      <path d="M71 88 Q71 25 96 25"/>
    </g>
    <rect x="103" y="139" width="134" height="43" rx="7" stroke="#d97706" fill="#d97706" fillOpacity=".10"/>
    <text x="170" y="155" fontSize="10.5" textAnchor="middle" fill="currentColor">Loss of investigative</text>
    <text x="170" y="169" fontSize="10.5" textAnchor="middle" fill="currentColor">capacity</text>
    <path d="M250 121 L230 135 M170 182 V205" stroke="#d97706" strokeWidth="1.3" fill="none" markerEnd="url(#newsarr)"/>
  </svg>
  <caption>The criterion selects against the capacity to discover evidence of its own inadequacy.</caption>
</box>

This is more than Goodhart's law. It is a form of **endogenous epistemic impoverishment**.

The organization becomes progressively less capable of discovering what would justify changing its behaviour.

The record is careful about the historical evidence here. Its [ARG-088](https://github.com/dmarx/nucleation/blob/main/record/arguments.d/ARG-088.md) recognizes the collapse of traditional advertising revenue as a rival explanation, while CLAIM-656 acknowledges that investigative capacity may have migrated to nonprofit organizations rather than simply disappeared.

That qualification makes this an especially worthwhile research programme rather than merely an illustrative story.

# III. Optimization can produce its own expansion of jurisdiction

## 5. The record already has a generalization of instrumental power-seeking

[CLAIM-1287: Narrow optimizers value weakening constraints](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1287.md) may be the single most relevant entry for our discussion of the paperclip maximizer.

Its thesis is that when the constraints on an organization's extractive activity depend on conditions that the organization itself can influence, optimizing a narrow objective over time gives it an instrumental reason to weaken those constraints.

The crucial insight is that exit, challenge, regulation, and internal resistance are not necessarily fixed features of an organization's environment. They are state variables.

A simplified formalization would be:

\[
\max_{\{a_t\}}\sum_t\gamma^t
[J(x_t,a_t)-L(a_t,c_t)]
\]

where \(c_t\) represents the effective constraints on the organization, and \(L\) the losses imposed by those constraints.

If

\[
c_{t+1}=f(c_t,a_t),
\]

then the constraints themselves become part of the optimization problem.

An organization can discover that weakening future resistance is more advantageous than improving its performance under present constraints.

| Constraint | What its erosion makes possible |
|---|---|
| Consumer exit | Higher switching costs and greater extraction |
| Worker resistance | Less bargaining power over working conditions |
| Regulatory enforcement | Wider operational discretion |
| Independent evaluation | Reduced detection of undesirable consequences |
| Internal dissent | Fewer obstacles to prevailing organizational objectives |

What is particularly interesting is that the mechanism does not require changes in the moral character of the organization's participants.

It also helps refine our earlier definition of optimization jurisdiction. Jurisdiction is not merely an externally specified boundary on optimization. **It can itself become an endogenous product of optimization.**

This is a much closer sociological analogue of instrumental convergence than the simple comparison between corporate profitability and paperclip production.

CLAIM-1287 is still proposed, with interpretive warrant. The equations above are my schematic restatement of its mechanism.

## 6. Institutional sociopathy and the asymmetry of legibility

[CLAIM-1322: Sociopathy — legibility without standing](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1322.md) offers a functional account of an institution that can understand people exceptionally well without their interests acquiring normative authority over it.

This is particularly striking in the context of surveillance-based business models.

An organization may know more and more about:

- What its customers desire.
- What frustrates them.
- What makes them vulnerable.
- Which interventions change their behaviour.
- When they are likely to leave.

Yet none of this necessarily improves the standing of those customers within the organization.

Indeed, the information can increase the organization's capacity to influence them.

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 330 225" width="100%">
    <rect x="36" y="10" width="262" height="182" rx="5" fill="none" stroke="currentColor" strokeOpacity=".35"/>
    <rect x="167" y="101" width="131" height="91" fill="#d97706" fillOpacity=".12"/>
    <path d="M167 10 V192 M36 101 H298" stroke="currentColor" strokeOpacity=".22" strokeDasharray="4 4"/>
    {#each [[101,55,"Limited knowledge","Strong standing"],[233,55,"Informed and","answerable"],[101,145,"Neglect or","indifference"],[233,145,"Legibility without","standing"]] as s}
      <text x={s[0]} y={s[1]} textAnchor="middle" fontSize="11" fontWeight="500" fill="currentColor">{s[2]}</text>
      <text x={s[0]} y={s[1]+14} textAnchor="middle" fontSize="11" fill="currentColor">{s[3]}</text>
    {/each}
    <text x="167" y="213" textAnchor="middle" fontSize="11" fill="currentColor">Knowledge of constituents →</text>
    <text x="15" y="102" transform="rotate(-90 15 102)" textAnchor="middle" fontSize="11" fill="currentColor">Constituent standing →</text>
  </svg>
  <caption>Knowledge of a party and recognition of its standing are independent organizational dimensions.</caption>
</box>

There is an immediate AI alignment implication: improvements in a model's ability to understand human psychology do not guarantee improvements in its alignment.

They increase its potential capacity both to assist and to exploit.

The related [CLAIM-1251](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1251.md) explicitly identifies observability as both a prerequisite for coordination and a surface for domination.

This is an organizational characterization, not a clinical diagnosis of individual participants. The record also contains objections to the sociopathy analogy.

# IV. Goodhart's law as a constitutional problem

## 7. Metrics allocate authority, not just information

[CLAIM-1334: A governing metric allocates two powers](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1334.md) makes a distinction that I think substantially enriches conventional treatments of Goodhart's law.

A governing metric allocates two powers:

1. The power to make something legible.
2. The power to determine what follows from that legibility.

Goodhart's law is commonly discussed in terms of the deterioration of the relationship between a proxy and its target.

But Nucleation points toward a separate problem: even a perfectly accurate metric can be granted inappropriate authority.

| Metric | Accurate measurement of | Does not thereby justify |
|---|---|---|
| Worker output | Units produced | All decisions about working conditions |
| Revenue | Money received | All decisions about product design |
| Engagement | User interaction | All decisions about information exposure |
| Test scores | Performance on specified tasks | All decisions about educational value |

This also connects to [CLAIM-348: No coarse-graining is normatively adequate per se](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-348.md), an active claim.

A description that is entirely adequate for predicting aggregate organizational performance may collapse distinctions that are indispensable for recognizing the claims of its constituents.

We could consequently distinguish:

| Failure | Nature of the problem |
|---|---|
| Measurement failure | The metric inaccurately measures what it purports to measure. |
| Proxy failure | The metric ceases to track the intended target. |
| Jurisdictional failure | The metric accurately measures something but governs decisions it ought not govern. |
| Constitutional failure | The metric influences the mechanisms by which its own authority is determined. |

The last two need not involve Goodhart effects in the ordinary statistical sense.

A perfectly functioning paperclip counter is not the solution to paperclip maximization.

## 8. Organizations can be selected for ignorance without censoring anyone

The inquiry has already distinguished several mechanisms here, collected in [SYNTHESIS-094: The wrong beyond harm and losing sight of it](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-094.md).

Two mathematical constructions are particularly relevant.

**Selective disappearance of the harmed — [CLAIM-652](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-652.md).**

An organization evaluates a practice according to complaints from its existing customers. Customers most harmed by the practice are disproportionately likely to leave. Their disappearance makes the practice appear increasingly satisfactory.

The organization can consequently expand the harmful practice without suppressing any complaint.

**Penalizing discovery — [CLAIM-662](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-662.md).**

For a fixed organizational arrangement, recognizing additional obligations cannot reduce the number of recognized violations.

If an institution penalizes discovered violations without rewarding their discovery, it can create incentives against improving its knowledge of its obligations.

<box border radius="lg" padding={3} gap={2}>
  <title size="sm">Illustrative consequences of improving institutional knowledge</title>
  <svg viewBox="0 0 330 185" width="100%">
    {#each [25,60,95,130] as y}<line x1="26" x2="316" y1={y} y2={y} stroke="currentColor" strokeOpacity=".08"/>{/each}
    <path d="M26 15 V145 H316" stroke="currentColor" strokeOpacity=".45" fill="none"/>
    <path d="M27 35 H316" stroke="#64748b" strokeWidth="2" strokeDasharray="5 4"/>
    <path d="M27 133 C75 133 108 107 150 95 S243 49 316 35" stroke="#d97706" strokeWidth="2.5" fill="none"/>
    <path d="M27 35 C75 35 108 61 150 73 S243 119 316 133" stroke="#0d9488" strokeWidth="2.5" fill="none"/>
    <text x="171" y="169" textAnchor="middle" fontSize="11" fill="currentColor">More comprehensive investigation</text>
  </svg>
  <row align="center" gap={2}><box size="10px" radius="full" background="#64748b"/><caption>Actual violations — unchanged</caption></row>
  <row align="center" gap={2}><box size="10px" radius="full" background="#d97706"/><caption>Recognized violations — increasing</caption></row>
  <row align="center" gap={2}><box size="10px" radius="full" background="#0d9488"/><caption>Apparent compliance — decreasing</caption></row>
  <caption>Conceptual illustration of a fixed arrangement under increasingly informative evaluation.</caption>
</box>

These results suggest that an AI laboratory scored on the number of safety failures it discovers might inadvertently select against its own safety research.

More generally, we should distinguish a reduction in violations from a reduction in the capacity to recognize violations.

This is a tractable point of contact between organizational sociology and AI safety.

# V. The cultural constitution of optimizers

## 9. Shareholder primacy as a nucleating meme

The recent memetics line opens up another interpretation of the historical developments you identified in the 1980s.

[CLAIM-1218](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1218.md) proposes understanding a meme as a nucleation site around which practices, beliefs, and relationships organize.

Consider the proposition that the purpose of a corporation is to maximize shareholder value.

Its sociological significance need not lie primarily in how many people believe it.

It can become a principle around which executive compensation, corporate accounting, investment strategies, management education and organizational evaluation are reorganized.

<box border radius="lg" padding={3}>
  <svg viewBox="0 0 340 263" width="100%">
    {#each [[170,31,"Management education"],[273,85,"Executive incentives"],[273,191,"Capital allocation"],[170,240,"Corporate strategy"],[67,191,"Accounting practices"],[67,85,"Board governance"]] as n}
      <path d={`M170 133 L${n[0]} ${n[1]}`} stroke="#64748b" strokeOpacity=".55"/>
      <rect x={n[0]-61} y={n[1]-16} width="122" height="32" rx="6" fill="#64748b" fillOpacity=".09" stroke="#64748b"/>
      <text x={n[0]} y={n[1]+3} textAnchor="middle" fontSize="10" fill="currentColor">{n[2]}</text>
    {/each}
    <circle cx="170" cy="133" r="49" fill="#0d9488" fillOpacity=".13" stroke="#0d9488" strokeWidth="1.5"/>
    <text x="170" y="129" textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">Shareholder</text>
    <text x="170" y="144" textAnchor="middle" fontSize="12" fontWeight="600" fill="currentColor">primacy</text>
  </svg>
  <caption>Hypothesized organizational nucleation around a governing cultural principle.</caption>
</box>

This connects to [CLAIM-1230: Virality and generativity come apart](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1230.md).

A meme need not circulate widely to have enormous organizational consequences. Its generativity depends on what forms around it.

This gives the inquiry a potentially distinctive approach to ideology: study ideas not exclusively as beliefs transmitted through populations, but as structures around which institutions nucleate.

The same analysis could be applied to ideas such as:

- Move fast and break things.
- Maximizing engagement.
- Data-driven management.
- Maximizing economic growth.
- The pursuit of artificial general intelligence.

Their significance would be determined partly by the organizations, incentives and dependencies they help constitute.

## 10. The transmission of ignorance without transmitting falsehood

[CLAIM-1286](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1286.md) proposes that an organizational perspective can transmit characteristic forms of ignorance without transmitting any false propositions.

Imagine a business school educating managers exclusively through the language of economic efficiency.

Everything it teaches could be factually accurate. Nevertheless, it might reproduce a characteristic restriction on which considerations become visible, relevant, or authoritative in managerial judgment.

[CLAIM-1214](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1214.md) goes further: memes can act on the mechanisms by which subsequent memes are evaluated.

This suggests a distinction between propagating a belief and propagating an organization of interpretation.

For the attention economy, this would mean that the most significant cultural effects might not consist in persuading people of particular propositions. They could consist in transforming what people recognize as relevant evidence, meaningful activity, social approval, or a legitimate reason for action.

For AI alignment, it raises analogous questions about models acting as cultural intermediaries at population scale.

## 11. Manufactured doubt as intervention on action thresholds

[CLAIM-1249](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1249.md) is particularly pertinent to the tobacco case.

Manufactured doubt need not cause somebody to disbelieve an established finding. It can instead raise the threshold of certainty they require before permitting action.

An organization may concede that a product probably causes harm while maintaining that regulatory action requires greater certainty than the evidence currently supplies.

Its factual beliefs could remain approximately correct while its behaviour remains unchanged.

This suggests that influence over the relationship between evidence and action can be at least as consequential as influence over belief.

The broader [CLAIM-1307](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1307.md) proposes a developmental form of reflexive control: an external intervention can seed an organization of judgment that subsequently maintains itself, even after the intervention ceases.

These claims are proposed, but they provide a more precise conceptual apparatus for analyzing commercial propaganda, cultural influence, and the persistent effects of AI-mediated interaction.

# VI. Does the optimizer even have an objective?

## 12. Revealed preference may be an artifact of authority

[CLAIM-482: Revealed preference is fitted to authority](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-482.md) is an active claim that potentially complicates the entire paperclip analogy.

The inquiry distinguishes an organization's apparent aggregate preferences from the authority relations that produce its decisions.

Where its winning choices admit a consistent ordering, one may fit an objective-like representation to the organization's behaviour.

However, changing the distribution of authority can change those apparent preferences. The inferred preference ordering does not necessarily predict what happens under such interventions.

A corporation may behave as though it maximizes shareholder value because of its particular governance regime.

That does not establish that shareholder value exists as a primitive organizational motivation.

This connects to [SYNTHESIS-052: A collective's stance need not be its members'](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-052.md).

The more interesting question for both sociology and alignment is whether we can distinguish:

| Type of optimization | Source of apparent objective |
|---|---|
| Explicit | A specified objective directly governs decisions. |
| Institutional | Authority relations organize decisions around a prevailing criterion. |
| Selectional | Differential reproduction favours organizations exhibiting particular behaviour. |
| Descriptive | An observer fits an objective to the behaviour of an organization. |

These categories may overlap, but should not be conflated.

This suggests that the paperclip maximizer metaphor might itself be guilty of reification: treating an objective inferred from organized behaviour as the entity responsible for producing that behaviour.

Nucleation offers the possibility of investigating optimization without presupposing an optimizer.

# VII. Contracts, dependence, and the maintenance of a plural organization

## 13. A healthy organization need not resolve all demands into one objective

The contracts line suggests an alternative to the familiar optimization-centric picture of organizational design.

[CLAIM-1293](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1293.md) proposes that contracts between processes can operationalize standing through conditional commitments and relations of precedence.

[CLAIM-1270](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1270.md) provides a separating case from computer process scheduling: different arbitration arrangements can exhibit identical behaviour under ordinary circumstances while diverging under contention.

The implication is that an organization's constitution may only become visible when its constituents' demands conflict.

Consider a hospital.

A hospital does not have to maximize a scalar objective combining patient welfare, financial sustainability, professional autonomy, research, staff welfare and legal compliance.

It could instead organize these heterogeneous concerns through jurisdictional boundaries, commitments, vetoes, precedence relations and procedures for resolving conflicts.

Financial considerations govern some decisions. Medical judgment governs others. Patient consent constrains both. Particular emergencies modify the ordinary order of precedence.

This looks much more like an ecology of governed processes than a conventional optimizer.

And that may provide a constructive response to the paperclip problem: **do not require every legitimate consideration to acquire influence by being translated into the currency of a single prevailing objective.**

This is a point of contact between the will-organization line, Luria, institutional sociology and constitutional AI.

## 14. Technological dependence can generate obligations

[CLAIM-1326: Reliance holds obligation past original reasons](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-1326.md) adds an important qualification to our earlier discussion of technological development.

Once a contribution becomes normalized through others' reliance on it, its operative obligations can persist beyond the original reasons for supplying it, under the conditions specified in the claim.

For example, a technology introduced as a discretionary commercial service might eventually become infrastructure upon which an entire population relies.

The resulting relationship cannot necessarily be understood exclusively through the terms that governed the service when it was first introduced.

The provider has participated in the transformation of others' possibility spaces.

This creates a potential sociological account of why infrastructure, utilities, professional institutions, financial systems, and dominant technology platforms attract demands for obligations beyond those initially undertaken.

The normative derivation of those obligations requires further argument. Nevertheless, the organizational mechanism of reliance formation is important.

---

# VIII. A particularly promising synthesis: the developmental pathology of optimization

Putting these connections together, I see a possible mechanism spanning several currently distinct lines of Nucleation.

<box border radius="lg" padding={3} gap={2}>
  {#each [["1. Nucleation","A governing criterion organizes practices and institutions.","CLAIM-1218"],["2. Legibility","The organization develops ways of measuring the world relevant to that criterion.","CLAIM-1251 · CLAIM-348"],["3. Selection","Economically weighted feedback reallocates resources and authority.","CLAIM-658"],["4. Reorganization","The population adapts and becomes dependent on the emerging arrangement.","Dependence-and-domination"],["5. Jurisdictional expansion","Optimization extends to the constraints on its own activity.","CLAIM-1287"],["6. Epistemic closure","Alternative concerns become harder to discover or practically authorize.","CLAIM-652 · CLAIM-662 · CLAIM-656"],["7. Constitutional lock-in","The organization loses effective access to alternative governance regimes.","SYNTHESIS-039 · SYNTHESIS-094"]] as s,i}
    <box border radius="md" padding={2} gap={1}>
      **{s[0]}**

      {s[1]}

      <caption>{s[2]}</caption>
    </box>
    {#if i!==6}<box align="center"><icon name="arrow-down" color="secondary"/></box>{/if}
  {/each}
  <caption>Candidate integration of existing lines, not a sequence established by the record. Transitions could occur in different orders or not at all.</caption>
</box>

This would account for how a locally reasonable criterion gradually becomes an organizing principle for a much larger domain.

It also explains why institutional misalignment may become progressively more difficult to recognize and correct.

The optimization process does not merely generate undesirable outcomes. It participates in constructing the organization that evaluates those outcomes.

## What the existing record would require us to be careful about

One thing I particularly appreciate in the repository is that it already rejects some overly enthusiastic applications of this reasoning.

Wells Fargo, for example, is already in the record as [CASE-151](https://github.com/dmarx/nucleation/blob/main/record/cases.d/CASE-151.md).

But [ARG-071](https://github.com/dmarx/nucleation/blob/main/record/arguments.d/ARG-071.md) rejects an inference from that case to a stronger claim about self-reproducing normative blindness.

The evidence establishes narrow recognition of harm and blocked escalation. It does not establish that the success of the sales regime itself reproduced the representational categories that concealed harm.

This is an important distinction for the comparative historical research we discussed.

We would need to separately establish:

| Mechanism | Evidence required |
|---|---|
| Narrow optimization | Actual allocation and evaluation criteria |
| Jurisdictional expansion | Changes in the decisions governed by those criteria |
| Dependence formation | Changes in fallback options and exit costs |
| Endogenous ignorance | Changes in the capacity to recognize adverse consequences |
| Constitutional capture | Changes in the independence and effectiveness of corrective mechanisms |
| Self-reproduction | Evidence that optimization success causally maintains these changes |

The record's [SYNTHESIS-119](https://github.com/dmarx/nucleation/blob/main/record/syntheses.d/SYNTHESIS-119.md), concerning the underidentification of mechanisms by power laws, also offers a useful methodological warning: similar macro-level patterns can arise through very different processes.

We should not assume that institutional resemblance establishes mechanistic equivalence.

# IX. What I would develop into a manuscript

**Optimization Without a Sovereign: The Organizational Origins of Misalignment**

I think the paper's main contribution could be organized around five propositions:

| Proposition | Relevant Nucleation material |
|---|---|
| Optimization can be organizationally constituted without a unitary maximizing agent. | CLAIM-482, SYNTHESIS-052 |
| Normative failure can arise from the jurisdiction of an objective rather than its content. | CLAIM-1252, CLAIM-1334, CLAIM-348 |
| Optimization can transform the conditions that supply its feedback and constrain its activity. | CLAIM-658, CLAIM-1287 |
| Organizational success can undermine independent capacities for evaluation and correction. | CLAIM-652, CLAIM-662, SYNTHESIS-094 |
| A constructive alternative is the governed coexistence of heterogeneous demands. | CLAIM-1293, CLAIM-1270, will-organization, Luria |

Unlike a paper merely arguing that corporations resemble paperclip maximizers, this could offer a theory of how the resemblance is produced, what distinguishes different forms of it, and what alternative organizational arrangements might prevent it.

I have reviewed the current synthesis map, selected claims, and several of the record's critical arguments, rather than exhaustively auditing every research line. Most of the recent normative and memetic claims are still proposed. The mathematical constructions carry narrower warrants than their sociological interpretations, and the integration above is my candidate synthesis, not an established finding.

But the point of contact I find most interesting is ultimately this:

**The opposite of misalignment may not be optimization toward the correct objective. It may be an organizational condition in which no particular objective can monopolize the authority to determine what counts as a legitimate demand.**

That would place the paperclip problem inside a general theory of organizational constitution. And it would make much of Nucleation's seemingly disparate work on will, normativity, dependence, contracts, memes, and governed inquiry directly relevant to alignment.

----- A11 · reasoning (not shown on the share page) -----
Reviewed nucleation synthesis records, claims, and argument details

----- A11 · reasoning recap (not shown on the share page) -----
Worked for 56s
