<!-- scratch/manuscripts/capability-restraint-relational-freedom/motivating/A57-addition-remedies.md — exchange "Assess Depp Heard Abuse", share https://chatgpt.com/share/6afcb46d-83a8-83e9-9c85-4a0c3604405b, turn A57 (offered for the manuscript: §8, remedial externalization and remedial capture; ADR-104). Verbatim from the decoded transcript; nothing trimmed or paraphrased inside the turn. -->

===== A57 (assistant) 2026-11-16 16:10 UTC =====
Yes—and there's a remarkably direct connection in legal theory.

Guido Calabresi and A. Douglas Melamed's 1972 article, **“Property Rules, Liability Rules, and Inalienability: One View of the Cathedral,”** was explicitly designed to bring property law and tort law into a common framework. Its central distinction is between **who holds an entitlement** and **how that entitlement is protected**. <Cite ref="turn670131search45"/>

Our discussion adds another dimension: **can an actor change the practical protection of someone else's entitlement by violating it before the entitlement holder can intervene?**

That is where tort theory, game theory, and mechanism design converge.

## 1. The crucial distinction: Consent versus compensation

Suppose B has a legally protected interest that A wants to override.

Calabresi and Melamed distinguish three basic ways the legal system might organize the relationship.

| Protection | What A must do | What B controls |
|---|---|---|
| **Property rule** | Obtain B's voluntary agreement | Whether to transfer the entitlement and at what acceptable price |
| **Liability rule** | Pay compensation assessed under a legally established standard if the entitlement is taken or harmed | A claim to compensation, but not necessarily a veto |
| **Inalienability rule** | Refrain from the prohibited transfer, even if both parties agree | The entitlement cannot simply be bought or sold |

The difference between a property rule and a liability rule is especially important.

Under a property rule, A must negotiate before taking B's entitlement.

Under a liability rule, the legal framework may permit an involuntary taking subject to an externally determined payment.

**The difference is not just the amount of money exchanged. It's who controls whether the exchange takes place.**

Imagine that B values retaining a historic building at $500,000.

A would gain $200,000 from demolishing it.

Under a robust property rule, A cannot ordinarily buy the right to demolish without B's agreement.

Under a liability-rule arrangement, B may instead receive legally determined compensation for a permitted involuntary taking.

Now introduce a fait accompli.

A demolishes first and forces the dispute into a setting where only monetary or substitute remedies remain practically available.

A may have achieved, through wrongful conduct, something resembling a **de facto conversion of consent-based control into compensation-based protection**.

That is not necessarily how the law treats the violation. A may still face injunctions, punitive consequences, restitutionary remedies, or other sanctions, depending on the circumstances.

But it describes a possible shift in *effective power*.

The original entitlement gave B a say over what would happen.

After the irreversible action, B may possess only a claim concerning what A must do to remedy it.

**The right to decide whether something happens and the right to compensation after it happens are not equivalent capabilities.**

That may be the most important legal-theoretic articulation of our entire discussion.

## 2. Tort law as a mechanism for governing harmful capabilities

Tort law introduces an important change from contract theory.

Contract theory often begins with parties who have voluntarily entered a relationship.

Tort law must also address situations in which **one person's exercise of a capability imposes losses on someone who never agreed to participate**.

A factory emits pollution affecting nearby residents.

A company negligently exposes people to dangerous conditions.

A person damages property belonging to someone else.

The injured parties need not have bargained with the actor beforehand.

Economic analysis of tort law examines how rules of negligence, strict liability, and damages change incentives to undertake risky activities and take precautions. But tort philosophy also includes approaches centered on corrective justice and the wrong done by one party to another. <Cite refs={["turn670131search5","turn395269search1"]}/>

That creates three distinct questions:

- **Allocation:** Who possesses the initial entitlement?
- **Incentives:** Which actions will the liability rules encourage?
- **Legitimacy:** Does the mechanism appropriately respect the parties' rights, standing, and authority?

Auction theory and mechanism design are most directly concerned with the second question, given a specified objective.

Tort theory cannot simply assume that answering the second settles the third.

### The expected price of doing harm

Consider a deliberately simplified choice confronting actor A.

A can perform an action yielding a private benefit \(g\).

The action causes harm \(h\) to B.

If A is found liable with probability \(p\), and the resulting payment is \(D\), A's expected financial payoff from acting is:

\[
\Pi_A = g-pD.
\]

This assumes monetary payoffs, risk neutrality, and no other sanctions or costs.

A has a financial incentive to proceed when:

\[
g>pD.
\]

But the action could still be socially harmful when:

\[
g<h.
\]

Both conditions can hold.

For example, if:

\[
g=40,\quad h=100,\quad p=0.2,\quad D=100,
\]

then A expects a benefit of 40 against an expected liability payment of 20.

The action is privately profitable despite causing more harm than benefit.

<box border radius="lg" padding={3} gap={2}>
  <text weight="medium">The gap between private incentives and social consequences</text>
  <grid columns={3} gap={2}>
    <grid-item>
      <text color="secondary" size="xs">Private gain</text>
      <title size="xl" tabularNums>40</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Expected liability</text>
      <title size="xl" tabularNums>20</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Harm imposed</text>
      <title size="xl" tabularNums>100</title>
    </grid-item>
  </grid>
  <divider color="subtle"/>
  <row justify="between" align="center">
    <text size="sm">A's expected private net gain</text>
    <text weight="medium" color="success" tabularNums>+20</text>
  </row>
  <row justify="between" align="center">
    <text size="sm">Net social loss, before enforcement costs</text>
    <text weight="medium" color="danger" tabularNums>−60</text>
  </row>
  <caption>Hypothetical model. Liability depends on actual legal rules; this is not a claim that paying damages makes a wrongful action permissible.</caption>
</box>

This is familiar territory in the economic analysis of tort law. Kaplow and Shavell discuss how liability rules, compensation levels, and expected enforcement affect incentives to take care and engage in risky activities. <Cite ref="turn670131search46"/>

But our theory adds something beyond the usual comparison of private and social costs.

**A's exercise of the capability may change B's future capacity to make A answer for the harm.**

For instance, the harm might destroy evidence, reduce B's financial capacity to sue, impair a business's viability, or make preventive relief impossible.

Then \(p\), \(D\), and B's effective remedies are not necessarily independent of A's conduct.

The actor may be changing the conditions under which liability itself becomes enforceable.

That is the recursive problem.

## 3. A fait accompli can change the mechanism of exchange

Here's the strongest connection to auction theory.

Consider a protected entitlement that B is unwilling to sell at the price A offers.

Under a voluntary bargaining arrangement, B can refuse.

A must either improve its offer or abandon the contemplated action.

But suppose A can act first and leave B to seek compensation afterward.

The effective mechanism has changed.

<box gap={3}>
  <box border radius="lg" padding={3} gap={2}>
    **Before unilateral action**

    B possesses a consent-based power over the entitlement.

    A must obtain agreement or satisfy an independently authorized exception.
  </box>
  <box border radius="lg" padding={3} gap={2}>
    **After an irreversible fait accompli**

    B may no longer be able to exercise that power.

    A and B instead bargain over remedies, compensation, or accommodation to the new state of affairs.
  </box>
</box>

The critical point is not simply that A has acquired something without paying enough.

**A has potentially changed the procedure by which the entitlement is allocated.**

Beforehand, B controlled whether the transaction could occur.

Afterward, the governing questions may be how much A must pay, what substitute remedies exist, and whether the parties can agree on a settlement.

This resembles the difference between a property rule and a liability rule, though a wrongdoer cannot legally convert one into the other merely by violating it.

In fact, legal scholarship discusses liability rules as mechanisms that can approximate exchange when voluntary bargaining is difficult or impossible. Segal and Whinston emphasize how the choice between property and liability protection affects bargaining over entitlements. <Cite ref="turn670131search12"/>

Our additional concern is what happens when the actor seeking the entitlement can deliberately alter the circumstances in which this choice of protective mechanism operates.

We might call that **endogenous mechanism selection through unilateral action**.

The actor doesn't necessarily possess legal authority to choose the mechanism.

But by acting irreversibly, the actor can sometimes make the practical consequences resemble those of a different mechanism.

This is an especially powerful type of second-order control.

## 4. Why the auction analogy is useful—and where it stops

Strictly speaking, a bilateral tort dispute is not necessarily an auction.

An auction ordinarily involves an allocation rule and bids, potentially from multiple competing participants.

Our contractor-demolition example is better modeled as a sequential game involving unauthorized action, enforcement, and bargaining.

The broader relevant field is **mechanism design**, of which auction theory is an important part.

That distinction helps identify where the auction perspective adds something new.

### The designer decides what participants must compete over

Imagine three institutional arrangements for allocating access to a scarce resource.

In the first, access is governed by need.

In the second, access is allocated to whoever can pay the most.

In the third, access is allocated to whoever is willing to accept the greatest personal burden.

Each produces different behavior from participants.

The people may have identical underlying preferences.

But the allocation rule changes which capabilities become strategically advantageous.

Now suppose the scarce resource is not a luxury good but access to a legal remedy.

If a person must expend substantial time, money, or risk to stop someone from violating an entitlement, their ability to prevent the violation depends partly on their capacity to compete in that process.

In an extreme case, the affected party must effectively spend resources to preserve something they were already entitled to retain.

This is not literally an auction unless an actual bidding mechanism exists.

But it exposes the institutional design question:

**Why does one participant have to incur substantial costs to prevent another from acting contrary to a preexisting obligation?**

Those costs may sometimes be justified by the need for reliable adjudication or to protect against wrongful injunctions.

Yet they also affect the distribution of practical authority.

If the actor taking unilateral action has much greater resources or speed, the procedural arrangement may systematically favor acting first.

That connects back to Nucleation's account of resource-bounded correction.

## 5. Tort theory also provides a challenge to our economic framing

The economic account is valuable, but it risks treating wrongful conduct as merely an inefficient transaction.

Suppose A deliberately destroys B's cherished object and later pays an amount deemed adequate compensation.

The law may provide a monetary remedy.

But B's complaint may not be exhausted by the proposition that the object was worth more than the amount paid.

B may also object that **A had no authority to decide that B's object should be sacrificed for A's benefit**.

This is precisely where non-economic theories of tort law become important.

Corrective justice theory examines obligations arising from one person's wrong against another.

Civil recourse theory, associated with John Goldberg and Benjamin Zipursky, emphasizes the injured person's standing to demand redress from the wrongdoer rather than treating tort liability solely as a system for optimizing incentives. The two traditions disagree about the nature and purpose of remedies, but both resist reducing tort to an abstract calculation of aggregate welfare. <Cite ref="turn395269search0"/>

Our theory needs both perspectives.

The game-theoretic perspective explains how an actor may gain from the way remedies are organized.

The relational perspective explains why the actor's unilateral assumption of authority might remain objectionable even if an ex-post payment produces an economically efficient allocation.

That is a crucial distinction.

**A damages award may address a loss without retroactively establishing that the defendant had legitimate authority to impose that loss.**

It also helps explain why some entitlements are subject to strong consent requirements or are not freely alienable.

There are relationships in which granting one actor the power to decide unilaterally, subject only to a later payment, would undermine the normative point of the entitlement.

---

## 6. A unified model: The endogenous-remedy game

I think we can construct a particularly useful thought experiment around the following sequence.

<box border radius="xl" padding={3} gap={2}>
  <list marker="number" connector="solid" gap={3}>
    <list-item>
      **Initial entitlement**

      B possesses a protected interest. A has some capacity to interfere with it.
    </list-item>
    <list-item>
      **Choice of action**

      A may seek consent, refrain, take precautions, or interfere without authorization.
    </list-item>
    <list-item>
      **State transformation**

      A's action may alter B's assets, outside options, information, practical remedies, or available time.
    </list-item>
    <list-item>
      **Enforcement and response**

      B chooses whether and how to seek relief, subject to the altered institutional and resource conditions.
    </list-item>
    <list-item>
      **Post-action bargaining**

      The parties may negotiate in light of the remedies and disagreement outcomes that remain feasible.
    </list-item>
  </list>
</box>

The key departure from a conventional bargaining model is that **the actor whose conduct is disputed may have already influenced the other party's disagreement point and remedial capacity**.

Let \(a\) be A's initial action and \(s(a)\) the resulting state.

Let \(R_B(s(a))\) represent the corrective outcomes practically reachable by B.

Then B's feasible remedies are endogenous to A's prior conduct:

\[
R_B = R_B(s(a)).
\]

If A's wrongful action changes \(R_B\), the process is not simply an exchange between agents whose options are fixed.

It's a game in which one actor can change the other actor's future bargaining position before bargaining begins.

For a fait accompli, one particularly important possibility is:

\[
R_B(s(a))
\subsetneq
R_B(s(0)).
\]

Some options available without A's action are no longer available afterward.

More generally, the remedial sets need not be nested. The breach can create new remedies while destroying others. The critical point is whether an important entitlement-protecting outcome is lost or becomes materially harder to obtain.

This is close to Nucleation's [CLAIM-464](https://github.com/dmarx/nucleation/blob/main/record/claims.d/CLAIM-464.md) on interventions that increase the cost of their own correction, and [TERM-085](https://github.com/dmarx/nucleation/blob/main/record/terms.d/TERM-085.md) on resource-bounded correctability.

The distinctly tort-theoretic addition is that the parties' positions are not merely different after the action.

**They may be different because one party has wrongfully interfered with the other's protected interest.**

That historical relationship between wrongdoer and injured party matters to the justification of any subsequent allocation.

## 7. The most consequential normative question: Who should bear the burden of irreversibility?

Consider two situations.

**Case A: Innocent disruption.** A natural disaster destroys an object that both parties had an interest in preserving. They must negotiate how to divide the remaining losses and responsibilities.

**Case B: Wrongful disruption.** A deliberately destroys the object contrary to B's protected entitlement. They now confront the same practical question of how to divide the remaining losses.

Suppose the post-event states are materially identical.

The same remedies are available.

The same resources remain.

Yet our normative assessment may differ.

In Case B, A created the condition generating the loss.

That does not mean every consequence should automatically fall on A regardless of circumstances, causation, or proportionality.

But it supplies an important reason not to treat the post-event bargaining baseline as morally neutral.

This suggests a principle:

> **Where an actor wrongfully creates the conditions that make an entitlement difficult or impossible to restore, the resulting constraints should not automatically confer additional legitimate bargaining authority on that actor.**

Importantly, this is not a claim that courts should disregard the new physical reality.

The costs and risks of remedying a harm can be entirely real.

The question is how responsibility for creating those costs should affect the permissible distribution of subsequent burdens.

That's where corrective justice, economic incentives, and our theory of capability governance meet.

---

## 8. What I think this adds to the manuscript

We can now identify a more general pattern connecting contracts, torts, labor, and auction-like mechanisms.

| Framework | Fundamental question |
|---|---|
| **Labor theory** | Who produces value and who bears the costs? |
| **Contract theory** | Who has authority over terms, contingencies, and renegotiation? |
| **Mechanism design / auction theory** | Which rules induce which choices, revelations, and allocations? |
| **Tort theory** | When one actor wrongfully imposes a cost on another, what obligations and forms of recourse arise? |
| **Our relational theory** | Can an actor use its capabilities to change the conditions under which its own obligations will be enforced or contested? |

This fifth question is distinctive.

It identifies a form of power that is not captured by looking only at productive contribution, agreed contractual terms, equilibrium strategies, or compensation for harm.

It's concerned with **who controls the transition from the pre-violation relationship to the post-violation relationship**.

I would propose two related concepts for the manuscript.

**Remedial externalization:** An actor exercises a capability while shifting the costs of discovering, contesting, reversing, or compensating for its consequences onto others.

**Remedial capture:** An actor's conduct changes the organization of enforcement or bargaining so that the actor acquires practical leverage over the resolution of its own disputed or wrongful conduct.

They need not coincide. An accidental injury might externalize substantial costs without granting the injurer bargaining leverage. A strategic fait accompli may produce both.

These distinctions preserve our methodological commitment: describe the organizational mechanism first, then ask what makes its use wrongful under a specified normative standard.

## The deeper synthesis

I think we're approaching an account of **the political economy of wrongful unilateral action**.

Auction theory and mechanism design explain how rules can induce actors to behave strategically.

Contract theory explains how commitments, residual authority, and future bargaining positions are organized.

Tort theory explains how wrongful interference generates claims between parties who need not have consented to the interaction.

Our developing theory identifies a special recursive possibility:

> **An actor can exercise a capability in ways that alter the mechanisms through which that capability is subsequently evaluated, constrained, or remedied.**

Sometimes this amounts to an ordinary risk that legal institutions appropriately manage.

Sometimes it produces a harmful but compensable accident.

And sometimes it permits an actor to profit from changing the circumstances under which the injured party must bargain for relief.

The strongest normative question is therefore not merely whether damages are sufficient.

It is:

**When should an actor be prevented from unilaterally converting another person's protected authority over an outcome into a claim for compensation after that outcome has already been foreclosed?**

That question connects Calabresi and Melamed's theory of entitlements almost directly to Nucleation's concerns with resource-bounded correctability, temporal asymmetry, and the governance of governability.

And it gives us a much more precise way to distinguish an ordinary compensated breach from the particular wrong of manufacturing a fait accompli.

----- A57 · reasoning (not shown on the share page) -----
Searched 13 websites

----- A57 · reasoning (not shown on the share page) -----
Developing the framework: I’m connecting auction theory with tort remedies as mechanism design, not literal auctions. The key tension is that damages can price harm without creating permission, while private information, nonconsent, enforcement limits, and irreplaceable interests complicate efficiency.

Developed the framework

----- A57 · reasoning (not shown on the share page) -----
Searched repository for Calabresi–Melamed and tort law references

----- A57 · reasoning (not shown on the share page) -----
Extending the comparison: I’m separating negligence, strict liability, and accidental harm from deliberate “pricing.” The auction lens helps most when parties compete over waivers, remedies, or compliance, but ordinary tort usually lacks competing bidders and consent.

Refining remedy dynamics: I’m examining how enforcement probabilities and remedy costs can make wrongful gains attractive, even when harm exceeds benefit. Tort therefore remains more than ex post pricing: it protects entitlements, supports redress, and may reject monetary substitutability altogether.

Extended the comparison and refined remedy dynamics

----- A57 · reasoning (not shown on the share page) -----
Searched 1 website

----- A57 · reasoning recap (not shown on the share page) -----
Worked for 1m 56s
