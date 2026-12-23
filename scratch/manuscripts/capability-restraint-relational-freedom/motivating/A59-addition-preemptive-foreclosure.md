<!-- scratch/manuscripts/capability-restraint-relational-freedom/motivating/A59-addition-preemptive-foreclosure.md — exchange "Assess Depp Heard Abuse", share https://chatgpt.com/share/6afcb46d-83a8-83e9-9c85-4a0c3604405b, turn A59 (offered for the manuscript: preemptive agency foreclosure; ADR-104). Verbatim from the decoded transcript; nothing trimmed or paraphrased inside the turn. -->

===== A59 (assistant) 2026-11-16 16:19 UTC =====
# Toward a formal theory of wrongful unilateral imposition

Yes. I think this is one of the most promising formulations we've reached, with one important adjustment:

**The fundamental wrong may not be acting without consent. It may be acting in a way that defeats another party's legitimate authority to determine, constrain, or contest what happens to them.**

Consent is one form of that authority. But there are others: a right to notice, a right to refuse, a right to negotiate, a power to suspend an action, or a recognized entitlement to obtain independent review before something becomes irreversible.

What you're identifying is a violation at the level of **who gets to participate in determining what happens**.

And the particularly troubling case is when one actor deliberately takes advantage of an asymmetry in speed, resources, or effective control to bypass another actor's legitimate participation.

That is a plausible common structure beneath certain forms of bullying, coercion, abuse of authority, and faits accomplis.

## 1. A useful distinction: Three different wrongs

Imagine A has arranged to renovate a building belonging to B. The agreement requires B's approval before demolishing a particular wall.

Consider three scenarios.

| Scenario | What A does | Nature of the wrong |
|---|---|---|
| **Unauthorized action** | Demolishes without seeking required approval | Violates B's decision-making authority |
| **Disregarded refusal** | B explicitly refuses; A demolishes anyway | Overrides B's exercised authority |
| **Preemptive foreclosure** | A demolishes overnight, knowing B would have an opportunity to object the next morning | Prevents B's authority from becoming effective |

These all may be wrongful, but the third adds something distinctive.

A has not merely disregarded an objection.

**A has arranged events so that an objection cannot arrive in time to matter.**

That suggests the concept of *preemptive dispossession of agency*: an actor changes the situation so that another person's legitimate decision-making powers are rendered ineffective before they can be exercised.

I wouldn't adopt that label as settled terminology. But I think the underlying structure is worth developing.

The key point is that **absence of an objection and absence of an effective opportunity to object are different facts**.

That gives us an immediate link to the legal notion of procedural due process. In *Fuentes v. Shevin* (1972), the U.S. Supreme Court emphasized that a later hearing or damages cannot undo the fact of a deprivation that occurred without the process constitutionally required beforehand. The scope of any actual pre-deprivation hearing requirement depends on the protected interest and applicable law; it is not universal. <Cite refs={["turn509283search4","turn509283search3"]}/>

Our theory generalizes the underlying distinction beyond state action:

**A subsequent opportunity to complain is not necessarily an adequate substitute for a prior opportunity to govern whether an action occurs.**

## 2. Why I would not define this simply as a consent violation

Suppose B has no legitimate veto over A's action.

Perhaps A is exercising a lawful authority. Or perhaps B's interests deserve consideration but do not justify B's permission being required.

Then A's failure to obtain B's consent isn't automatically wrongful.

Conversely, suppose B is entitled to decide whether A may act.

Then A's conduct can violate B's authority even if B never actually objects.

In that situation, silence is not necessarily authorization.

We therefore need to distinguish:

- **Consent authority:** B must authorize the action.
- **Intervention authority:** B is entitled to challenge, suspend, constrain, or seek review of the action, but need not have a final veto.
- **Consultative standing:** B is entitled to participate meaningfully in the decision, without necessarily possessing either authorization or suspension power.

These are distinct kinds of standing.

The relevant violation depends on which kind of standing exists.

That means your proposed criterion—*acting before a recognized opportunity for intervention can take effect*—is especially well suited to a subtype of the problem.

I would call it **preemptive circumvention of intervention rights**.

It is narrower than all consent violations, but more precise about the organizational mechanism.

And in some ways, it is more interesting.

## 3. Formalizing the wrong: The defeat of a protected intervention opportunity

Let's define a few objects.

Let \(A\) be the actor proposing or undertaking an action \(a\), and \(B\) the party affected by it.

Let \(N\) be the normative standard governing their relationship: a contract, justified institutional rule, legal entitlement, or independently defended moral principle.

Let \(G\) describe the practical organization of the relationship, including permissions, information channels, resources, and enforcement mechanisms.

Under \(N\), B may possess a set of protected interventions:

\[
\mathcal I_B^N(a)
\]

These might include refusing authorization, requiring a pause, obtaining an injunction, requesting a safety review, or exercising a contractually protected opportunity to renegotiate.

The crucial word is **protected**.

B's desire to prevent A from acting does not automatically create a right to prevent it. We first have to establish that the relationship gives B the relevant standing.

Now introduce two times:

\[
T_{\text{opportunity}}(B,a)
\]

The earliest time at which B could meaningfully exercise an authorized intervention, under appropriately functioning procedures.

\[
T_{\text{foreclosure}}(a)
\]

The time at which A's action makes that intervention ineffective at preserving its intended object.

A basic temporal asymmetry exists where:

\[
T_{\text{foreclosure}}(a)
<
T_{\text{opportunity}}(B,a)
\]

This means the protected possibility disappears before B can exercise it.

But **the inequality alone does not establish wrongdoing**. A medical emergency, for instance, may justify immediate intervention without awaiting normal review.

So I would propose four conditions for the specific wrong of *preemptive intervention circumvention*:

1. **Protected standing:** B has a justified claim to authorization, prior intervention, or meaningful participation before the consequential change.
2. **Foreclosure:** A acts so that B's protected intervention cannot become effective before the relevant possibility is lost or materially impaired.
3. **Attributable circumvention:** A's conduct, timing, withholding of notice, or control over execution causes or materially contributes to the loss of that opportunity.
4. **Lack of adequate justification:** There is no overriding reason or properly authorized exception justifying proceeding without the protected intervention.

This is a candidate normative definition, not a legal test already recognized by courts.

It captures the intuition that an actor may violate another's agency **by disabling the exercise of a decision-making power that the other actor legitimately possesses**.

And it identifies a wrong even where the eventual substantive decision might have gone the same way.

If B had a genuine right to be heard before action, A cannot necessarily justify bypassing it by saying, “Your objection wouldn't have changed anything.”

The process may protect B's standing as a participant in the decision, not merely improve the probability of a different outcome.

## 4. A stronger model: The action changes the possibility of resisting it

Our timing condition describes a missed intervention opportunity.

Nucleation's resource-bounded framework lets us characterize something deeper: **the action can destroy the capacity to intervene**.

Let

\[
\mathcal R_B(s;H,K,G)
\]

be the set of remedial outcomes B can effectively reach from state \(s\), given time \(H\), resources \(K\), and institutional arrangement \(G\).

Consider an outcome \(J\): preservation of the contested object, protection of a contractual entitlement, or prevention of an irreversible transfer.

Before A acts:

\[
J \in \mathcal R_B(s;H,K,G)
\]

After A's unilateral action:

\[
J \notin \mathcal R_B(s^a;H,K,G)
\]

The specific remedy has become unreachable.

This derives naturally from Nucleation's Active [CLAIM-464](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-464.md), which examines interventions that make their own correction more costly or impossible.

But our proposed extension adds something new.

**What if J's reachability was not merely useful to B, but part of a protected power B was entitled to exercise?**

Then A has arguably done two things:

- Violated a first-order obligation concerning some action or outcome.
- Interfered with the second-order capability through which B could make that obligation binding in practice.

The second is a separate dimension of the wrong.

We could call it **an agency-foreclosing violation**.

The label captures an important feature: the object of the violation is partly the other party's practical authority over what happens next.

## 5. Where bullying enters the model

I think this gives us an account of one particularly recognizable bullying tactic.

Imagine a manager who repeatedly changes employees' schedules without the notice required by organizational policy.

The manager knows that employees need time to make childcare arrangements and that last-minute changes are difficult to refuse.

An employee objects.

The manager responds:

*The schedule is already published. Everyone else has rearranged their plans. Are you really going to cause problems for the team?*

The act accomplishes several things at once.

First, the manager changes the schedule.

Second, the manager makes reversing the change costly.

Third, the manager positions the employee's objection as the cause of disruption, even though the manager created the situation.

Fourth, the manager may invoke the employee's legitimate commitments to coworkers as a reason to accept the outcome.

This resembles the pattern we've described as moral exploitation, but the temporal mechanism gives it a sharper structure.

**The manager acts first, creates dependencies on the new arrangement, and then uses those dependencies to make resistance appear irresponsible.**

Repeated instances can teach employees that objection is futile or personally costly.

And as employees adapt, the manager may acquire increasing power over their practical alternatives.

That is recognizably bullying-like.

However, I'd keep *bullying* distinct from the formal category we're developing. Common research and public-health definitions of bullying include unwanted aggression, a power imbalance, and repetition or the likelihood of repetition. A single fait accompli may be wrongful without satisfying those characteristics. <Cite refs={["turn509283search0","turn509283search1"]}/>

So I wouldn't define bullying as wrongful unilateral action.

Instead, I would propose:

> **One mechanism of bullying is the repeated use of asymmetric capabilities to impose consequential changes while making the target's resistance ineffective, costly, or socially punishable.**

This is more precise.

It also explains why bullying needn't always involve overt threats.

Sometimes the relevant power consists in **repeatedly deciding what the target must now accommodate**.

The aggressor does not need to issue an explicit command if they can continually alter the environment until compliance becomes the easiest available response.

## 6. The game-theoretic structure: Action first, objections second

The connection to game theory becomes especially clear if we compare two extensive-form games.

<box border radius="xl" padding={3} gap={3}>
  <box gap={2}>
    **Game A: Authority-respecting interaction**
    <row align="center" gap={2}>
      <box flex="1" background="surface-secondary" radius="md" padding={2} align="center"><text size="xs" weight="medium">A proposes</text></box>
      <icon name="arrow-right" color="tertiary" size="xs"/>
      <box flex="1" border radius="md" padding={2} align="center"><text size="xs" weight="medium">B consents or objects</text></box>
      <icon name="arrow-right" color="tertiary" size="xs"/>
      <box flex="1" background="surface-secondary" radius="md" padding={2} align="center"><text size="xs" weight="medium">Authorized outcome</text></box>
    </row>
    <text size="sm" color="secondary">B's protected decision-making power is exercised before the consequential transition.</text>
  </box>
  <divider color="subtle"/>
  <box gap={2}>
    **Game B: Fait accompli**
    <row align="center" gap={2}>
      <box flex="1" background="surface-secondary" radius="md" padding={2} align="center"><text size="xs" weight="medium">A executes</text></box>
      <icon name="arrow-right" color="tertiary" size="xs"/>
      <box flex="1" border radius="md" padding={2} align="center"><text size="xs" weight="medium">Alternatives foreclosed</text></box>
      <icon name="arrow-right" color="tertiary" size="xs"/>
      <box flex="1" background="surface-secondary" radius="md" padding={2} align="center"><text size="xs" weight="medium">B objects or settles</text></box>
    </row>
    <text size="sm" color="secondary">B can respond, but only after A has changed what the response can accomplish.</text>
  </box>
</box>

The difference is a change in the **order of moves**.

And the order of moves is not morally neutral when one participant possesses a protected power that must be exercised before another participant's action.

The strategic benefit of moving first is familiar in game theory.

But in our case, the actor's ability to move first may itself be subject to a normative constraint.

So we must distinguish *strategic first-mover advantage* from *wrongfully appropriated first-mover advantage*.

This also connects to Calabresi and Melamed's distinction between property rules and liability rules.

If B is entitled to refuse a transfer, then A's irreversible action can effectively replace B's ex-ante control with an ex-post claim for compensation. <Cite ref="turn509283search50"/>

Again, that practical transformation does not necessarily alter B's legal rights. But it can alter what B can now make happen.

**The violation changes the game in which the violation will subsequently be judged.**

That's the recursive feature.

---

## 7. An even stronger version: The wrongdoer controls the costs of resistance

Your suggestion also points toward something beyond temporal preemption.

Suppose B is given adequate notice and enough time to object.

But A controls the cost of objecting.

For example, a worker can challenge a unilateral policy change, but doing so risks losing favorable assignments.

A customer can dispute a wrongful charge, but the dispute process requires more time and money than the charge is worth.

An employee can refuse a coercive demand, but the refusal will harm vulnerable coworkers.

Here B may technically possess a meaningful temporal opportunity.

The relevant intervention is simply made prohibitively costly.

So we should not define the entire phenomenon through speed.

Instead, we can generalize:

> **Wrongful unilateral imposition occurs when an actor exercises consequential power over another's protected interests while unjustifiably bypassing, overriding, or impairing the other party's legitimate capacity to determine or contest that exercise.**

Preemptive action is one mechanism.

Resource exhaustion is another.

Retaliation is another.

Manipulating information is another.

And creating moral obligations through unilateral action can be another.

Nucleation already distinguishes several of these mechanisms:

| Nucleation connection | Relevance |
|---|---|
| [CLAIM-523](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-523.md) | A justified objection requires legibility, volitional efficacy, and correctability to affect action |
| [CLAIM-464](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-464.md) | An intervention can make its own correction more costly or unreachable |
| [CLAIM-619](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-619.md) | An organization can respond to challenges by reducing the challenger's future ability to challenge |
| [TERM-124](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-124.md) | Domination concerns inadequately answerable power to determine another party's terms of action and contestation |

I think the genuinely new contribution is to identify a **common normative structure** connecting them: the unjustified exercise of a power that defeats another actor's protected capacity to influence the exercise of that power.

## 8. The counterexamples we need

Before adopting the concept, I'd challenge it with four cases.

**The emergency override.** A doctor acts immediately to prevent an unconscious patient's death without obtaining consent. This is not automatically wrongful, because emergency necessity and the patient's prior wishes may justify an exception. The analysis must distinguish the absence of consent from the absence of valid authority.

**The futile objection.** An institution denies someone an opportunity to be heard, but the decision would have been identical. If the person was entitled to prior participation, the procedural wrong may remain even without a different outcome. Thus effective participation cannot be defined solely by successful veto.

**The unauthorized veto.** B objects to A's legitimate exercise of a right, but B has no authority to prevent it. A's proceeding despite the objection is not thereby wrongful. We need an independent account of B's standing.

**The justified unilateral restriction.** A parent prevents a young child from entering immediate danger despite the child's protest. The child's wishes matter, but the parent's justified authority may permit intervention. The theory cannot require symmetrical decision power in every relationship.

These cases show why **unilateralism alone is not the wrong**.

What matters is the interaction of standing, justification, authority, and the practical effects of action.

And this returns us to the normative-morphology method you've been advocating: start with cases whose moral significance we provisionally understand, then investigate their relational structure.

---

## 9. A proposed taxonomy of wrongful unilateral imposition

I think it would be useful to distinguish the following forms conceptually.

**Unauthorized imposition:** Acting within another's protected decision domain without the required authorization.

**Overriding:** Proceeding despite an authoritative refusal, suspension, or prohibition.

**Preemptive foreclosure:** Acting before another's protected intervention opportunity can become effective, thereby defeating its purpose.

**Remedial hold-up:** Changing the situation so that the affected party must bargain from a worse position to obtain relief.

**Counter-corrective domination:** Responding to challenge by weakening the channels through which later challenges could succeed.

**Bullying by fait accompli:** Repeatedly or foreseeably imposing changes through asymmetric power, then making the target absorb the consequences or bear the costs of objection.

These can overlap.

One episode might involve unauthorized action, preemptive foreclosure, and remedial hold-up simultaneously.

But their distinctions matter because a different institutional response may be appropriate for each.

A lack of authorization may require consent protections.

Preemptive foreclosure may require advance notice, standstill obligations, or suspension mechanisms.

Remedial hold-up may require stronger preventive remedies or rules addressing gains obtained through wrongful action.

Counter-corrective behavior may require independent enforcement and protections against retaliation.

And repeated bullying may require altering the relationship's underlying distribution of discretionary power rather than merely correcting one incident.

## 10. The deepest formulation: Protection against unilateral revision of the terms of agency

I think this is where the theory becomes most interesting.

Suppose two people agree to cooperate under a certain arrangement.

Each possesses capabilities, obligations, and protected opportunities to influence the relationship.

Now one party unilaterally changes those conditions.

The change may be beneficial or harmful.

It may even improve the total productivity of the relationship.

But perhaps the fundamental objection is not the substantive outcome.

It's that **the actor has exercised authority over the relationship that the relationship did not legitimately grant them**.

This is particularly clear where the actor's action alters the other person's ability to object or withdraw.

The wrong is then not just a violation of the rules.

It is a unilateral change to *the conditions under which the rules can be enforced*.

That is a very specific form of domination.

And it helps explain the intuition behind calling some such conduct bullying.

The bully's characteristic assertion is not necessarily, “I have a legitimate right to decide this.”

It is closer to:

*I can make it happen, and then you will have to deal with what I've done.*

The difference between **having the capability to impose an outcome** and **having the legitimate authority to impose it** is being resolved through practical force rather than justified agreement.

The affected party's entitlement is not necessarily denied in words.

It is bypassed in action.

---

## A candidate central proposition for the manuscript

I would state the new proposal this way:

> **Preemptive agency foreclosure.** An actor wrongfully forecloses another's agency when, without adequate justification, it exercises a capability that makes a consequential change before an affected party can exercise a protected power to authorize, constrain, or contest that change, and the action thereby defeats or materially impairs the practical efficacy of that power.

And a broader parent claim:

> **Wrongful unilateral imposition.** An actor wrongfully imposes an outcome when it exercises consequential power over another's protected interests in a manner that unjustifiably bypasses, overrides, or undermines the affected party's legitimate authority over the action or the conditions governing their participation.

These are **proposed definitions**, not established Nucleation claims or general statements of existing law.

The first provides a relatively sharp, temporally grounded subtype.

The second identifies a family of normatively related mechanisms.

And a bullying-like pattern emerges when these wrongs are repeated or predictably repeatable under asymmetric power, so that the affected party's capacity to resist is persistently disadvantaged.

### One final distinction worth preserving

I think we should separate **the wrongful act** from **the wrong of constructing a relationship in which such acts can routinely prevail**.

A manager who makes an unauthorized scheduling change commits one kind of wrong.

An organization that gives managers effective power to make these changes repeatedly, while disabling employee objections and shifting the resulting burdens to workers, may commit another.

Nucleation's proposed [CLAIM-624](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-624.md) is especially relevant to this second-order wrong: the maintenance of arrangements that prevent justified normative constraints from affecting organizational behavior.

That gives us a particularly strong synthesis:

**An institution can wrong someone not only by disregarding their decision-making authority, but by organizing consequential action so that the authority they legitimately possess cannot become effective.**

I think this is the concept we've been moving toward.

And it suggests that a central task of legitimate institutional design is to protect participants not merely against wrongful outcomes, but against **having the effective opportunity to govern consequential outcomes taken away by the very actions they were entitled to challenge**.

----- A59 · reasoning (not shown on the share page) -----
Analyzed coercive fait accompli, procedural foreclosure, and consent violations

----- A59 · reasoning (not shown on the share page) -----
Formalizing procedural rights: I’m separating veto rights from meaningful voice, emphasizing that a hearing matters independently of its likely outcome. I’ll define authorized interventions, notice, feasible timing, and counterfactual foreclosure relative to a compliant baseline.

Distinguishing preemption: I’m framing the wrong as preemptive interference with decisional standing: bypassing a protected opportunity, foreclosing effective intervention, and lacking overriding justification. “Bullying” additionally requires coercive leverage, repeated disregard, or imposed objection costs—not every unilateral action.

Formalized procedural rights and distinguished preemption

----- A59 · reasoning (not shown on the share page) -----
Sharpening the test: I’m adding a causation requirement: the actor must make a protected intervention unavailable, not merely act before an objection occurs. The framework should also address notice, standstill duties, anti-circumvention, emergencies, and burdens that unfairly require constant vigilance.

Sharpened the test

----- A59 · reasoning (not shown on the share page) -----
Searched 14 websites

----- A59 · reasoning recap (not shown on the share page) -----
Worked for 2m 7s
