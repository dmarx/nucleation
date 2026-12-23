<!-- scratch/manuscripts/theory-of-distinctions/02-budgets-and-incomparability.md -->

# Part II. Budgets, and the plurality of adequate representations

## 4. Observing splits, acting merges

This is the section the record attests as §3 of the prospectus (ADR-169). Its member claim, CLAIM-557, is Active and demonstrated.

### 4.1 Two partitions of one system

Section 3 asked when a representation preserves what a requirement needs, with the representation given. Real systems do not have a representation given. They have resources, and what they can tell apart, and what they can do, depends on what they spend. The member claim says that the two depend on resource in opposite directions:

> More resource for observing splits what can be told apart, and more resource for acting merges what can be turned into one another, so a system's budgeted individuation runs in opposite directions from outside and from inside and is indexed by a pair of budgets, not one (CLAIM-557)

Fix a set of configurations of one system, and define two relations on it (CLAIM-557):

- **From outside.** Let o be an observing budget and ~_o the relation "no probe affordable at o distinguishes them". Under nested probe families, larger o only splits classes: o ≤ o′ implies that ~_o′ refines ~_o.
- **From inside.** Let a be an acting budget and ≈_a the relation "each can be turned into the other within a". Under peak costs and reversible moves, larger a only merges classes: a ≤ a′ implies that ≈_a refines ≈_a′.

"So with more resource the outside partition gets finer and the inside partition gets coarser. Neither is the system's individuation; the pair is" (CLAIM-557). The claim is demonstrated, and its two halves rest on two further demonstrated claims, which the next two subsections state with their conditions.

### 4.2 From outside: distinctions grow with the probes

> Distinctions drawn by restricted Yoneda profiles only grow as nested probe families grow: a natural isomorphism of profiles on a probe subcategory restricts to one on every subcategory of it, so objects equivalent under a larger family are equivalent under each smaller one and objects told apart at a lower budget stay apart at every higher one; an equivalence a richer regime breaks was relative to its regime, not false; and the monotonicity needs an every-probe comparison, which an averaged distortion is not (CLAIM-574)

The argument is restriction: if two objects' profiles agree on every probe in a larger family, they agree on every probe in any subfamily. The clause "an equivalence a richer regime breaks was relative to its regime, not false" is the observing form of section 2.3's point that relative is not arbitrary.

Two conditions are load-bearing, and CLAIM-574 states both.

- **Nesting.** "If a larger budget buys some probes by giving up others, as when a measurement disturbs what a later one would see, the families are not nested and distinctions can be lost as well as gained" (CLAIM-574).
- **Every-probe comparison.** "A comparison by average is not monotone: with tolerance ε = 0.6, a pair whose distortion is 1 on probe p₁ is told apart under {p₁}, and adding a probe p₂ on which the distortion is 0 makes the mean 0.5 and the pair equivalent under {p₁, p₂}. The supremum stays 1" (CLAIM-574). So a probe-weighted distortion can lose a distinction as probes are added.

Agreement under a probe family is in any case coarser than identity unless the family is rich enough: "Two objects can agree on every probe in a restricted family without being isomorphic" (CLAIM-264), and the record's term for the resulting relation is observational equivalence, one that, "when probes are run one at a time, [is] weaker on their marginals than on the joint law across them" (TERM-069). And feasibility can make the outside partition far coarser than the statistical one: "there are ensembles almost disjoint from uniform that no polynomial-size test tells apart from it, and efficiently samplable ensembles of this kind exist if pseudorandom generators do" (CLAIM-302). CLAIM-302's limit is the theory's in miniature: "Not that a distinction no efficient test sees is unreal" (CLAIM-302, quoting A15: "The distributions are not identical").

### 4.3 From inside: reachable classes nest into a tree

> Under peak-capacity costs on reversible moves, the transition threshold between configurations is an extended pseudo-ultrametric, so identifying configurations reachable within a budget is an equivalence relation at every budget and the identifications nest into one tree as the budget grows; under additive costs the threshold is only an extended pseudometric, budgeted identification need not be transitive, and no such tree exists (CLAIM-581)

The reason is the ultrametric inequality: under peak costs, a path from x to z through y costs the larger of its two legs, so d(x, z) ≤ max(d(x, y), d(y, z)), and "reachable within b" is transitive at every b. Under additive costs the legs add, and two states each within b of a third need not be within b of each other.

Again the conditions are part of the claim. With one-way moves the threshold is not symmetric, and "≈_b must be replaced by mutual reachability within b, which is still transitive but coarser than either direction alone" (CLAIM-581); connectivity of the affordable configurations then does not settle reachability among them (CLAIM-591). With several resources a budget is a vector, and "the classes then form a multiparameter structure, not a tree" (CLAIM-581). And whether a budget closes under composition depends on how costs compose: the processes costing at most b are closed under composition when b composed with itself is at most b, which holds "at every budget for a peak capacity composed by maximum, and for a cumulative expenditure composed by sum only at budgets 0 and infinity" (CLAIM-563).

### 4.4 Which category is chosen decides what is the same

A demonstrated example shows that the inside partition depends on what is counted as a cost, and not only on the mechanism:

> Which category is chosen changes which configurations count as the same: in the fundamental groupoid of a degree-4 vertex's configuration space every two configurations are uniquely isomorphic, while in the category enriched in peak footprint under maximum its two folded states are 1.866 apart in each direction and each is 0 from itself, a distance the enriched Yoneda embedding keeps, so equivalence of possibilities is not equivalence of resource-bounded capabilities (CLAIM-590)

"Both are legitimate; they answer different questions. The groupoid asks what is possible, the enriched category what is possible at what peak" (CLAIM-590). And the distances are "the declared footprint's", not the vertex's (CLAIM-590). So the inside partition is relative to a declared resource as the outside one is relative to a declared probe family. This is TERM-065's regime at work: the resource bounds ℬ are a component of the question, not a feature of the system.

### 4.5 Where the two partitions meet

The pair of partitions is a two-parameter object, monotone in opposite directions in its two arguments, "a bifiltration", and CLAIM-557 records the warning of the multiparameter readings filed with it (Vipond, Botnan and Lesnick, as CLAIM-557 names them) that "such objects lack complete discrete invariants in general" (CLAIM-557). Three results describe how the two partitions relate.

**They agree only at shared levels.** "Whether a system's own reachable classes ever coincide with what an observer can tell apart depends on the order of the observer's probe costs as well as on the mechanism: the two partitions agree exactly at partitions common to the observer's refinement chain and the system's merge tree", and "the cost order decides which of those levels actually appear" (CLAIM-592). CLAIM-570 makes the region exact: with indistinguishability refining in o and mutual reachability coarsening in a, the budget pairs at which everything indistinguishable is mutually reachable form an up-set, and those at which everything mutually reachable is indistinguishable form a down-set (CLAIM-570). Its worked case reports that on a degree-4 vertex the partitions agree non-trivially in one window, and "with the costs of the side and depth probes swapped the window disappears. So a non-trivial agreement is a fact about the mechanism and the cost of observing it together, not about either alone" (CLAIM-570).

**The two budgets move separately.** CLAIM-557 gives the two limits. Under a spend-matching budget rule the acting budget shrinks while the observing budget is untouched: "the organization loses transitions, its inside classes fragment, and nothing an outside observer could afford to check need change" (CLAIM-557, citing CLAIM-577). The rule is demonstrated: "A budget set each period to the peak resource spent the period before never rises, so the configurations an organization can reach shrink monotonically" (CLAIM-577). The converse limit is pseudorandomness: "inside, the two ensembles are as different as can be; outside, at polynomial budget, they are one class" (CLAIM-557, citing CLAIM-302).

**The disagreements are where the hazards are.** CLAIM-557's body, which the outline calls nearly draft prose, names the two kinds of configuration where the partitions disagree: "A configuration merged with others both from outside and from inside is one the system can leave for them without anyone noticing; one that is merged from outside but alone from inside is one the system cannot leave though observers cannot tell it from others" (CLAIM-557). CASE-210's two departments are the second kind: neither performs an extrication in ordinary operation, "but only one can satisfy a deadline-constrained extrication demand under intervention" (CASE-210). An observer who cannot tell them apart cannot tell which one can do what is needed.

The general reading follows, and the record states it. **What an organization can tell apart and what it can do are both budgeted, and governance that funds only one of them can lose the other without seeing it.** In CLAIM-557's model, with a discrepancy's legibility read as the observer's ability to tell the present configuration from every one that meets the norm and its correctability as such a configuration's reachability within the acting budget, "the discrepancies that are legible and not correctable form a set that grows with the observing budget and shrinks as the acting budget grows; so an organization whose observing budget rises while its acting budget falls becomes more legible and less correctable at once, and the first is no evidence of the second" (CLAIM-1619, Active, demonstrated). An organization that funds observation and lets its acting budget decay by spend-matching (CLAIM-577) is CLAIM-1619's case. One that funds action and not observation will be able to move among configurations it cannot tell apart, which is CLAIM-557's first kind of disagreement: it can change state without anyone noticing. The draft listed this as its join J2; the gap check of 2026-12-23 found it filed, and section 11 no longer lists it.

The empirical support is for the observing half only. Two readings of DNA origami studies recorded in CLAIM-557's note of 2026-11-05 support it: extra spending on a defect label "splits samples that TEM averaging and gel mobility merge" (LIT-2128, read in NOTE-1637), and bulk methods cannot single out one staple fold where a designed reporter can (LIT-2117, read in NOTE-1632). The note is explicit that both leave the acting half untouched (CLAIM-557).

The open question the section advances is the record's: "Under which computational, observational and architectural conditions does a relational structure suffice to individuate an object, and which transformations, of budget, of probes, of time and of the category itself, preserve that individuation?" (QUESTION-393). The outline's gap is the inside monotonicity's dependence on peak costs and reversible moves; the general case is open, and the draft leaves it so.

### 4.6 Legibility: what a bounded observer can use

The outside partition is what probes can distinguish in principle. What a particular observer can use is a further restriction. The record's term:

> legibility, of a distinction to an observer for a task: whether the observer, with the rules, categories and resources it actually has, can recover the distinction from what it is given and bring it to bear on the task; a relation among a representation, an observer's rule class, its resources and a task, bounded above by what the source makes possible for an ideal receiver, and directed, since what is legible to a governing institution and what of its governing is legible to others are different relations (TERM-064)

The upper bound is Blackwell's: "Blackwell's order bounds what a rendering makes possible for any receiver, and a given receiver's access is usable information relative to the rules it can apply, which a garbling can raise for that receiver but never above what the source makes possible" (CLAIM-199). Below the bound, the order of representations depends on the task. CASE-154 is the smallest case: with two fair bits and an observer that reads one coordinate and cannot compute XOR, the raw pair gives 50 per cent error on the XOR task and 0 on the first-bit task, and the compressed XOR gives the reverse (CASE-154). The claim drawn from it is demonstrated:

> For one bounded observer, a transformation of a representation can make one task's distinction legible and another's illegible at once, so legibility regimes are ordered only relative to a task, and a regime that improves one perspective's competence can disable another's (CLAIM-455)

So the fourth limit of section 3.3, that the lemma says nothing about bounded judges, has teeth: for a bounded observer there is no task-independent sense in which one representation is better. CLAIM-455's limits put the normative question where this work puts it: "Choosing a regime is choosing whose distinction counts, a normative question the construction does not touch" (CLAIM-455, citing CLAIM-348).

### 4.7 Optimal categories need not nest

One more way the tidy picture breaks belongs here, because it concerns budgets, and section 8 develops it. What can be told apart only splits as nested probes grow. What is *optimal to keep* at a budget is a different object, and it can re-carve:

> Optimal deterministic information-bottleneck partitions at two budgets need not be nested: with X uniform on four states and binary Y with P(Y=1|x) = (0, 0, 1/8, 3/8), the optimum is {0,1,2 | 3} for 6.91 < β < 9.26 and {0,1 | 2,3} for 9.26 < β < 16.06, two partitions neither of which refines the other (CLAIM-387)

The same holds with noisy encoders: "the unique optima at β = 8 and β = 12 admit no Markov chain X → T₂ → T₁" (CLAIM-392), certified by a fine grid and local search, not interval arithmetic, and at a small price in unique information, "4.7 × 10⁻³ bits for β = 8 against 12" (CLAIM-392). Nesting is guaranteed in some cases: "The information bottleneck is successively refinable between every pair of budgets when Y is a function of X ... and when X and Y are both binary" (THEORY-757). So refinement as budgets grow is one case with conditions of its own, and not the general one. FOR §2.3 states the second principle of the theory on this ground, and the draft adopts it as FOR's: "As a learning system's resources grow, its categories may need to split, merge, or be re-carved" (FOR §2.3).

---

## 5. Incomparable adequate representations

### 5.1 Equally adequate, incomparably discerning

The policy test of section 3.5 had a consequence that the deterministic lemma lacks: where acceptable actions overlap, the coarsest sufficient observations are several and incomparable. The record holds the consequence for perspectives as a demonstrated claim:

> Two organizations facing the same circumstances with the same acceptable actions can each be minimally adequate while telling apart different and incomparable sets of circumstances, so a difference in the distinctions two perspectives draw is not by itself evidence that either is deficient; which is deficient can be judged only against the policy each commits to (CLAIM-622)

The construction is CLAIM-535's. With W = {1, 2, 3}, A(1) = {a}, A(2) = {a, b}, A(3) = {b}: "An organization committed to a in circumstance 2 must tell 2 from 3 and may merge 1 and 2. One committed to b in 2 must tell 1 from 2 and may merge 2 and 3. Each is blind to the distinction the other draws, and neither is deficient: each draws as few distinctions as its policy needs" (CLAIM-622). A put the reading the claim was filed from: "This is a candidate explanation for why different agents can develop different perspectives on the same circumstances without either perspective necessarily being defective", and "Their practices, commitments, and capacities may require different partitions of the world" (CLAIM-622, quoting A58 §3).

What CLAIM-622 adds to CLAIM-455 is exact: CLAIM-455 varies the task and holds the observer fixed; CLAIM-622 "holds the task and the acceptable sets fixed and varies only the policy. Perspectives, too, are ordered only relative to the policy each commits to" (CLAIM-622). And it draws a methodological rule the draft adopts: "A design has to fix the policy before it reads a difference in distinctions as an error" (CLAIM-622, the reader's).

The claim's limits are three, and they keep it from becoming relativism. It does not say the acceptable sets are right: "The theorem doesn't justify those sets, and whoever controls that standard can influence which distinctions the organization is required to recognize" (CLAIM-622, quoting A). It does not say any two differing perspectives are both adequate, only that the difference alone does not show which falls short. And it does not say real perspectives are individuated by such partitions (CLAIM-622).

### 5.2 Incomparable profiles are trade-offs

Where adequacy is measured by several components of distortion rather than a yes-or-no test, incomparability takes a second form:

> Under the componentwise order on distortion profiles, two profiles are incomparable exactly when they trade off, and then positive weightings can rank them either way, while every positive weighting agrees with a dominance (CLAIM-371)

So incomparability is not a failure of measurement. It is the presence of a trade-off, and any scalar ranking of trade-offs imports a weighting the profiles do not supply. The record's interpretive claim that no single ranking of translations holds across tasks, because "only a task's priorities rank them, and the theory of fidelity fixes no weighting", is Proposed (CLAIM-128). CLAIM-371 itself does not say that no weighting is right; it says the components do not choose one (CLAIM-371).

### 5.3 Incomparable views of one record

The outline lists a Proposed application of the policy test to evaluation: "Two evaluators of one research record facing the same decision can need incomparable views of it: the coarsest observations sufficient for a decision can be several and incomparable, so which view suffices depends on which acceptable action an evaluator commits to and not on the decision alone" (CLAIM-1325, Proposed). Its own limit is the right one: the construction shows that real evaluation decisions *can* have overlapping acceptable actions of the needed shape, and whether a tenure or a grant decision does is the defeat condition (CLAIM-1325). The draft cites it as a candidate application, not as a result.

A different route to plurality removes the conflict instead of explaining it. "A fixed number of bins realizes one partition only when each item is stored once: with copies, overlapping partitions coexist, as hashing-based similarity search stores each item in many partitions and pays for it in space" (CLAIM-313). FOR §17.2 records an instance in the research record: making a field many-valued "did exactly that", meeting pressure to split by allowing more than one value (FOR §17.2). So incomparable adequate representations need not compete when representations are cheap to copy. They compete when one must be chosen: one set of bins, one form, one procedure, one official description.

### 5.4 What governs a choice among adequate representations

The outline names the gap: what governs a choice among incomparable adequate representations "is not stated anywhere". The draft states it, as the drafter's argument, and lists it as join J3 in section 11.

If two representations are each adequate for a requirement and neither refines the other, the requirement does not choose between them. Something else must, and there are exactly three kinds of thing it can be, given the theory so far.

1. **A further requirement.** Add a judgment the two representations treat differently, and at most one of them may still be adequate. By the corollary of section 3.2, the coarsest representation adequate for both requirements is the common refinement of their partitions, so a further requirement resolves the choice only by making the representation finer. In CLAIM-535's example, requiring both {1, 2} | {3} and {1} | {2, 3} to be available gives the identity partition, which tells every circumstance apart and costs most.
2. **A cost.** Two adequate representations can differ in what they cost to draw, keep and use. Section 6 says what the record holds about that cost, and it is less than the choice would need: one construction prices partitions against the information they keep (CLAIM-387's objective, section 6.6), and none prices them against a family of judgments. The record holds this option as A's open question: "Under what structural conditions does one organization of distinctions confer a resource advantage over others that are equally sufficient for the same task and budget?" (QUESTION-612, Open). It also holds a result that moves the cost from use to amendment: "a schema that serves its present demands on a smaller budget than an alternative can need a larger budget than the alternative to be amended, with service kept, to serve demands that arise later through its use, so ... present adequacy does not rank schemas" (CLAIM-1639, Active, demonstrated). On the drafter's reading that is a cost under a further requirement not yet arrived, so it combines the first two options and does not add a fourth.
3. **A commitment, made by someone.** In CLAIM-535's example the choice is between committing to a or to b in circumstance 2. That is a choice of policy, and CLAIM-622 says that adequacy can be judged only against it. Who makes it is a question of authority, which the record's Proposed term for it names: "representational jurisdiction: authority over which distinctions become operational in an organization's representations, for what purposes, and under which forms of challenge" (TERM-243, Proposed).

The drafter's reading is that these three exhaust the options within the theory, and that they map onto the work's last three themes: further requirements are how distinctions develop (section 8), cost is section 6, and commitment is where standing enters (section 9). So the incomparability result is not a dead end. It is the point at which a theory of distinctions has to hand over to a theory of cost and a theory of authority, and it says what each would have to supply.
