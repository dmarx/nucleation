<!-- scratch/manuscripts/capability-restraint-relational-freedom/motivating/A55-addition-fait-accompli.md — exchange "Assess Depp Heard Abuse", share https://chatgpt.com/share/6afcb46d-83a8-83e9-9c85-4a0c3604405b, turn A55 (offered for the manuscript: a principle on fait accompli breach; ADR-104). Verbatim from the decoded transcript; nothing trimmed or paraphrased inside the turn. -->

===== A55 (assistant) 2026-11-16 15:58 UTC =====
# Fait accompli breach: Turning a contract violation into bargaining power

Our developing theory can model a *fait accompli* contract violation as something more consequential than a failure to perform a promise.

**It is a breach that changes the conditions under which the injured party can enforce the original agreement, obtain a remedy, or negotiate what happens next.**

An ordinary breach violates an obligation within an existing contractual relationship. A fait accompli breach can also transform the relationship itself.

The central mechanism is:

> **One party acts contrary to an existing obligation, then uses the new circumstances created by that action to constrain the other party's practical choices.**

This is an especially interesting intersection of incomplete-contract theory, bargaining theory, resource-bounded correction, and our account of second-order agency.

## 1. A simple example: The demolition contractor

Imagine a property owner, B, hires contractor A to renovate a historic building.

The agreement explicitly requires preserving a particular original structure.

A believes demolishing it would make the renovation cheaper and more profitable.

Rather than seeking authorization, A demolishes it before B can intervene.

Afterward, A says:

*The structure is already gone. We can spend months litigating, or agree on a revised design and finish the project.*

A hasn't merely failed to comply with the contract.

A has changed what contractual compliance can now mean.

<box border radius="xl" padding={3} gap={2}>
  <text weight="medium">How unilateral action transforms the dispute</text>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    **Before breach**

    <text size="sm">B can insist on preservation, negotiate a different plan, or seek to prevent unauthorized demolition.</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box border radius="lg" padding={3} gap={1}>
    **A demolishes without authorization**

    <text size="sm">The action violates the stipulated preservation obligation and changes the physical state of the property.</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    **After breach**

    <text size="sm">B can demand damages, potentially seek reconstruction, terminate or renegotiate—but can no longer preserve the original structure as it was.</text>
  </box>
</box>

The critical difference is that **the original performance is no longer among the options available to B**, even though B's contractual entitlement to that performance may remain legally relevant.

Contract law generally uses monetary damages to protect the injured party's expectation interest. Specific performance may be available when damages are inadequate, but it cannot literally restore every lost opportunity or irreproducible object. <Cite refs={["turn785599search2","turn785599search6","turn785599search7"]}/>

This reveals two distinct ways a breach can matter:

1. **First-order violation:** A fails to perform what was promised.
2. **Second-order transformation:** A changes the conditions under which B can enforce the promise or decide what substitute performance to accept.

The second feature is what makes the breach a fait accompli in the sense we're investigating.

---

## 2. The central distinction: Authority over the contract versus control over reality

Incomplete-contract theory emphasizes that agreements cannot specify every possible future contingency. When terms are incomplete, residual control rights determine who may make decisions left unspecified by the agreement. Hart's work examines how those rights shape bargaining power and organizational boundaries. <Cite ref="turn785599search36"/>

But a fait accompli breach presents a different situation.

Here, the obligation may be perfectly clear.

A simply acts contrary to it.

That means we should distinguish **residual authority** from **effective control acquired through violation**.

| | Residual control under an incomplete contract | Fait accompli contract violation |
|---|---|---|
| Source of decision power | Authority over matters left unspecified | Practical consequences of acting contrary to an existing obligation |
| Contractual status | May be permitted by the agreement | Breaches a stipulated duty |
| Effect on bargaining | Determines who can decide unresolved questions | Can alter what remedies and alternatives remain available |
| Central question | Who had authority when the contract was silent? | Can unauthorized action create a new bargaining position? |

The connection is not that breaching a contract legally grants the breacher residual rights.

It doesn't.

The connection is that **a party may acquire practical bargaining advantages resembling control rights without legitimately acquiring the authority those rights would require**.

This is a form of de facto power arising in conflict with a de jure obligation.

And the gap between those two is central to our developing theory.

The contract allocates authority and obligation.

The breach alters the world.

The world altered by the breach determines which exercises of contractual authority remain effective.

## 3. Formalizing the mechanism: Breach-induced changes in bargaining power

The crucial economic insight is that bargaining depends not only on what each party wants, but on what happens if they fail to reach an agreement.

In bargaining theory, this is the *disagreement point* or *outside option*.

Let's represent B's practical payoff from refusing a proposed settlement as \(d_B(s)\), where \(s\) is the state of the world.

Before the violation, B may be able to obtain the promised performance or prevent A from acting contrary to the agreement.

After the violation, B may face litigation, incomplete compensation, reconstruction costs, or a delay that makes the original performance worthless.

Thus:

\[
d_B(s_{\mathrm{after}})
<
d_B(s_{\mathrm{before}})
\]

The inequality is a possible consequence of the breach, not a universal property of breaches.

Now suppose A offers a new agreement.

B will have a practical incentive to accept if:

\[
U_B(\text{settlement}\mid s_{\mathrm{after}})
\geq
d_B(s_{\mathrm{after}})
\]

But that doesn't mean B would have accepted the same arrangement before A's violation.

The important feature is that **A has changed B's disagreement point by violating the agreement that was supposed to govern their relationship**.

This is closely related to the hold-up problem in incomplete-contract theory, where specific investments and the distribution of control rights affect subsequent bargaining. However, the strategic move here is different: the breacher creates a new bargaining position through an unauthorized action rather than simply exercising a residual right over an unspecified contingency. <Cite refs={["turn785599search5","turn785599search36"]}/>

### A numerical illustration

Suppose preserving a contractual entitlement is worth $100,000 to B.

A can obtain a private gain of $40,000 by breaching.

After the irreversible breach, B expects to recover only $20,000 net through the realistically available enforcement process—because of evidentiary uncertainty, legal expense, collection risk, or remedial limits.

A then offers a $25,000 settlement.

<box border radius="xl" padding={3} gap={2}>
  <text weight="medium">Illustrative post-breach bargaining</text>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1}>
        <text color="secondary" size="xs">A's gain from breach</text>
        <title size="xl" color="default" tabularNums>$40,000</title>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1}>
        <text color="secondary" size="xs">B's expected net recovery</text>
        <title size="xl" color="default" tabularNums>$20,000</title>
      </box>
    </grid-item>
  </grid>
  <box border radius="lg" padding={3} gap={2}>
    <text color="secondary" size="xs">Proposed settlement</text>
    <title size="2xl" tabularNums>$25,000</title>
    <text size="sm">B can rationally prefer the settlement to pursuing a claim expected to yield $20,000.</text>
    <divider color="subtle"/>
    <grid columns={2} gap={2}>
      <grid-item>
        <text color="secondary" size="xs">A's remaining gain</text>
        <title size="lg" color="success">+$15,000</title>
      </grid-item>
      <grid-item>
        <text color="secondary" size="xs">B's uncompensated loss</text>
        <title size="lg" color="danger">−$75,000</title>
      </grid-item>
    </grid>
  </box>
  <caption>Hypothetical payoffs, assuming no additional costs or sanctions for A. This illustrates a possible mechanism, not an estimate of typical contractual enforcement or legally recoverable damages.</caption>
</box>

The fascinating feature is that B's subsequent agreement can be a rational choice.

A may even point to the agreement as evidence that B accepted the outcome.

But the settlement arose after A had changed the alternatives against which B was choosing.

This connects to our discussion of manufactured moral traps:

**The breacher can create the conditions that make accepting an otherwise unacceptable arrangement the injured party's best remaining option.**

The injured party's rationality becomes part of the mechanism through which the original violation is consolidated.

That doesn't automatically mean the settlement is legally void for duress. Contractual doctrines of duress and enforceability have their own requirements.

The philosophical point is that the injured party's ex-post willingness to settle cannot, by itself, establish the legitimacy of the process that produced the settlement.

---

## 4. Nucleation already has the machinery for modeling this

The closest existing concept is [CLAIM-464](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-464.md).

It proposes that an intervention can change the distribution of resources, control, information, and enforcement capabilities in ways that make subsequent correction more costly or infeasible.

For corrective objective \(J\), it defines the change in minimum correction cost caused by action \(a\):

\[
\Delta C_J(a,t)
=
C_J(s_t^a)-C_J(s_t^0)
\]

Here \(s_t^a\) is the world after the disputed action and \(s_t^0\) is the counterfactual world without it, evaluated at the same later time.

For our contractor example, let \(J\) be preservation of the original structure.

Before demolition, preservation is feasible.

After demolition, literal preservation is impossible.

So the breach doesn't merely increase the cost of reaching \(J\). It removes \(J\) from the reachable outcomes.

Other corrective objectives may remain feasible: financial compensation, reconstruction, termination, or some new agreement.

But these are different objectives.

That distinction is central to the model.

**A substitute remedy is not necessarily the restoration of the entitlement originally protected by the contract.**

Nucleation's [CLAIM-462](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-462.md) distinguishes four capacities: action, restraint, correction, and reconstruction. The contractor can possess the capacity to act while the broader legal and contractual arrangement lacks the capacity to undo the action.

Its [TERM-085](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-085.md) adds resource-bounded correctability: a remedy must be discovered, authorized, coordinated, and implemented within the available resources and time.

Combining these gives us a more exact formulation:

> **A fait accompli contract violation occurs when an actor breaches an existing obligation through an action that changes the injured party's resource-bounded corrective possibilities, so that subsequent enforcement or renegotiation takes place from a position materially altered by the breach itself.**

To identify an *opportunistic* fait accompli, we need a further element: the breaching actor exploits or intentionally seeks the resulting change in the injured party's position.

The structural effect and the intention must remain separate.

## 5. The temporal dimension: Breach can defeat restraint without defeating legal authority

Consider the sequence:

<box border radius="xl" padding={3} gap={2}>
  <list marker="number" connector="solid" gap={3}>
    <list-item>
      **Contractual obligation exists**

      B possesses an entitlement to a particular form of performance.
    </list-item>
    <list-item>
      **A initiates unauthorized action**

      Execution proceeds faster than B can obtain effective restraint.
    </list-item>
    <list-item>
      **An important alternative disappears**

      Some original performance, property, or opportunity can no longer be preserved.
    </list-item>
    <list-item>
      **B seeks enforcement**

      The legal obligation remains relevant, but the practical objective of enforcement has changed.
    </list-item>
    <list-item>
      **A proposes new terms**

      B must evaluate them against a post-breach disagreement point.
    </list-item>
  </list>
</box>

The asymmetry is not simply that A acted quickly.

It's that A's action changed the circumstances within which B's slower enforcement rights would become effective.

That is exactly the distinction we've been developing between **formal authority** and **the temporal organization of effective authority**.

Contract law has preventive remedies aimed at this problem. Temporary restraining orders and preliminary injunctions can preserve the status quo where their legal requirements are satisfied, including circumstances involving irreparable harm. <Cite refs={["turn351289search0","turn351289search11"]}/>

But whether a preventive remedy is actually usable depends on notice, evidence, resources, judicial availability, and the time before execution.

A party who can irreversibly breach within hours may acquire practical advantages against a party whose remedy requires days.

In that sense, the capacity to create a fait accompli is a second-order power over the other party's enforcement options.

---

## 6. The economic complication: What about efficient breach?

Here the theory needs to confront an important objection.

Law-and-economics scholarship recognizes that breaching a contract and paying damages can sometimes produce an economically preferable result.

For example, if performance becomes much more costly than its value to the promisee, breach accompanied by adequate compensation may avoid waste.

The doctrine of expectation damages is often analyzed in these terms. But efficient breach remains controversial, and scholars distinguish the simple model from the more complicated effects of incentives, transaction costs, bargaining, and institutional practice. <Cite refs={["turn785599search0","turn351289search12","turn351289search7"]}/>

Our theory should therefore avoid saying:

*Every breach that changes bargaining options is coercive.*

That would be too broad.

Instead, compare three cases.

| Case | What happens | Relational significance |
|---|---|---|
| **Compensated breach** | A fails to perform, but B receives an adequate, reliably enforceable substitute remedy | A breach need not deprive B of the legally protected value of performance |
| **Fait accompli with residual loss** | A's breach removes an important possibility, and available remedies do not adequately restore or compensate it | The breach changes B's effective options |
| **Strategic remedial hold-up** | A anticipates or exploits B's reduced alternatives to obtain favorable new terms | A uses wrongful action as a source of bargaining leverage |

These aren't three mutually exclusive legal classifications. They're analytical distinctions.

The strongest form of our concern arises in the third case.

A does not merely discover that breaching is profitable.

A profits partly because the breach makes B less capable of obtaining the terms or remedies to which B was previously entitled.

That is a distinctive mechanism of exploitation.

And there's a subtle normative issue even in the first case: a system of full monetary compensation may protect the promisee's economic interest without preserving their authority to insist on actual performance. Whether that substitution is justified depends on the kind of agreement and the standard governing it.

Our theory doesn't settle that dispute automatically.

It makes clear what the dispute concerns.

---

## 7. The especially troubling version: Self-created obstacles become arguments against correction

Now consider a stronger version of the contractor example.

A demolishes part of the building and begins construction of its replacement.

B obtains a favorable judicial ruling.

A argues that reconstruction would now be extremely expensive, delay the project, threaten structural safety, or impose substantial costs on third parties.

Some of these concerns may be genuine.

The court cannot simply ignore them because A caused the situation.

But there's an asymmetry:

**The actor responsible for creating the remedial difficulty now invokes that difficulty as a reason to limit the remedy.**

Nucleation's CLAIM-464 expressly separates two questions here.

One is causal: what risks and costs would correction now actually involve?

The other is normative: what weight should those risks and costs carry when they were produced by the conduct being challenged?

Our theory can describe the causal mechanism without pretending to settle the second question.

This gives us a deeper form of fait accompli.

The breacher doesn't only change B's options.

The breacher also changes the considerations that subsequently make certain remedies appear unreasonable.

The breach can therefore reshape the standards' practical application without changing their formal content.

That is very close to reflexive control.

The actor creates a new situation, then appeals to the genuine constraints of that situation.

An institution that wishes to prevent this mechanism may need to restrict certain execution capabilities in advance, rather than relying entirely on post-breach correction.

But such preventive restrictions also require justification. Not every irreversible act is wrongful, and excessive suspension powers can themselves become coercive.

---

## 8. This is also a theory of ex-post consent under manufactured constraints

A particularly important connection to our earlier discussions is the treatment of consent.

Suppose B agrees to a revised contract after A's violation.

What should we conclude?

We should distinguish three propositions:

**B chose the settlement.** This may be entirely true.

**The settlement was B's best available option.** This may also be true.

**The circumstances making that settlement B's best available option were legitimate.** This does not follow.

This is the same logical distinction we encountered in coercive control, moral exploitation, controlled opposition, and the marshmallow test.

Rational choice within a constrained environment does not justify how the environment was constructed.

Nor does a party's willingness to accept a burden establish that the burden was fairly imposed.

The new contractual agreement may settle the legal dispute without retroactively justifying the original violation.

That is why the provenance of the bargaining position matters.

An externally imposed constraint and a voluntarily authorized commitment can produce similar immediate behavior while constituting different relationships.

Similarly, an agreement reached after an independently occurring emergency and an agreement reached after one party intentionally creates the emergency need not have the same normative character.

---

## 9. A candidate extension to Nucleation: Breach-induced remedial hold-up

I'd introduce a proposed concept—not as a new legal doctrine, but as a mechanism for the organizational theory.

**Breach-induced remedial hold-up** occurs where:

- A party subject to an existing obligation takes action contrary to it.
- That action changes the injured party's feasible remedies, enforcement costs, or bargaining alternatives.
- The changed circumstances give the breaching party practical leverage over the subsequent resolution.
- The leverage derives at least partly from the consequences of the violation itself.

We can describe its effect through the injured party's corrective possibilities.

Let \(\mathcal R_B(s;H,K,G)\) denote B's practically reachable remedial outcomes from state \(s\), under time horizon \(H\), resource budget \(K\), and institutional arrangement \(G\).

After breach \(a\), there may be a loss of important corrective possibilities:

\[
J \in \mathcal R_B(s_t^0;H,K,G)
\]

but

\[
J \notin \mathcal R_B(s_t^a;H,K,G)
\]

Here \(J\) is a particular remedial objective, such as preserving a unique structure or preventing a transfer of control.

This does not mean all remedies have disappeared.

It means that **a particular entitlement-protecting outcome has become unreachable within the relevant constraints because of the disputed action**.

For strategic hold-up, add the change in bargaining leverage:

\[
d_B(s_t^a)<d_B(s_t^0)
\]

along with evidence that A exploits or sought to exploit that change.

The first pair of conditions describes a potential loss of remedial reachability.

The second identifies a possible redistribution of bargaining power.

Neither alone establishes legal liability, intent, or the ultimate moral judgment.

Those require the contract's actual terms, the law governing it, and an independently articulated normative standard.

---

## 10. Why this matters beyond ordinary contracts

The mechanism generalizes in a revealing way.

A company can violate a contractual commitment and then argue that reversing the decision would endanger operations.

An employer can unilaterally change working conditions, allow employees to become dependent on the new arrangement, and then negotiate from that altered baseline.

A platform can change access conditions after users have invested in its ecosystem.

A government can take action before institutional review and subsequently argue that undoing it would be disruptive or dangerous.

And an organization can impose a technological transition whose completion makes the previously available alternatives prohibitively costly to restore.

These situations are not legally equivalent.

But their common structure is the interaction of **unauthorized or disputed action, changed practical alternatives, and subsequent bargaining or review**.

They reveal an additional capability that may warrant restriction:

**The capacity to unilaterally alter the baseline against which one's own obligations will subsequently be enforced or renegotiated.**

This is a narrower and more powerful formulation than merely restricting the capability to breach.

It directs attention to what the actor's action does to the other party's remaining authority.

---

## The central insight

I think fait accompli breach exposes a limitation of contract theory understood purely in terms of promises, incentives, and ex-post compensation.

A contract doesn't merely specify what the parties owe one another.

It can also constitute a relationship in which they possess particular powers to decide, refuse, demand performance, and challenge departures from the agreement.

A fait accompli violation threatens that organization when one party can transform the world before those powers can be effectively exercised.

The resulting problem isn't necessarily just an unpaid debt or an uncompensated loss.

It may be a **unilateral appropriation of authority over the future course of the relationship**.

The breacher effectively determines which parts of the original agreement remain achievable and which must now be renegotiated.

That suggests a candidate principle for our manuscript:

> **A contractual restriction may deserve special protection against unilateral circumvention when its purpose is to preserve another party's authority over consequential decisions, and when violating it would foreclose the practical exercise of that authority before an adequate remedy could become effective.**

And the corresponding account of wrongful conduct:

> **A fait accompli breach is especially objectionable when a party uses the consequences of its own violation to transform another party's contractual entitlement into a weaker bargaining position, thereby acquiring practical control over terms it lacked authority to determine.**

That connects everything we've been developing: second-order agency, reflexive control, resource-bounded correction, temporal asymmetry, exploitation, contractual commitment, and the legitimate restriction of capabilities.

Perhaps most importantly, it introduces a distinction between **breaching a rule** and **using the breach to change who effectively governs the relationship**.

The latter is where ordinary contractual nonperformance can become a mechanism of domination.

----- A55 · reasoning (not shown on the share page) -----
Modeled fait accompli contract violations and renegotiation leverage

----- A55 · reasoning (not shown on the share page) -----
Developing the model: I’m representing the breach as a timing problem: an irreversible act changes the parties’ fallback positions, lowers effective recovery, and may make settlement appear voluntary while reflecting sharply reduced alternatives.

Developed the model

----- A55 · reasoning (not shown on the share page) -----
Clarifying coercion: I’m separating strategic exploitation from ordinary breach: the crucial mechanism is that one party acts quickly, reduces the other’s practical remedies, and then negotiates from the newly altered position—not necessarily through legally recognized coercion.

Refining the framework: I’m distinguishing legal ownership from practical control. The central concern is “remedy capture”: a party creates the difficulty of restoration, then uses that self-created hardship to justify a weaker settlement.

Testing the theory: I’m adding boundary conditions: the theory weakens when damages are fully enforceable, termination was authorized, consent was genuine, or intervention remained practical. Otherwise, the breach can reset bargaining around a self-created disadvantage.

Refined and tested the coercion framework

----- A55 · reasoning (not shown on the share page) -----
Searched 15 websites

----- A55 · reasoning recap (not shown on the share page) -----
Worked for 2m 9s
