<!-- scratch/manuscripts/what-survives-translation/motivating/A103-theses.md
     Exchange: "Branch · Branch · Branch · Branch · Branch · Find Hofstadter Podcast"
     Share: https://chatgpt.com/share/6acabee1-9c70-83ea-bb39-3d6ec8b0ee6c
     Turn: A103 of the decoded transcript (2026-10-10 22:38 UTC); the record's A240, the six theses (workbench 2026-10-10 225718)
     Verbatim: the turn's text exactly as the decoded transcript gives it, including its code and reasoning blocks; nothing trimmed. -->

I would make one substantial change to the architecture of the theses: **stop asking a single overarching thesis to carry the ontology, the theory of translation, the account of fidelity, and the empirical prediction.**

PR #121 has shown that these claims can succeed or fail independently. That is a strength we should preserve in Nucleation.

My recommendation is to adopt a **small hierarchy of theses**, with a separate core claim for each level:

| Thesis | What it establishes | How it could be challenged |
|---|---|---|
| **T1. Relational constitution** | What a communicative kind is | Counterexamples or an alternative account of act individuation |
| **T2. Restricted recoverability** | What observations can reveal about the kind | Identifiability failures and alternative statistical explanations |
| **T3. Admissible transport** | What it means to compare a source with a rendering | Degenerate or unjustified correspondences |
| **T4. Receiver-relative survival** | What a receiver can still recover and use | Behavioral tests against proposition-plus-force and pragmatic alternatives |
| **T5. Incremental transport structure** | What the new theory adds beyond existing pragmatic approaches | Failure to outperform static stance/footing and strong supervised models |

The ontological and mathematical theses motivate the program; **T4 and T5 should carry its principal empirical risk**.

I would also introduce a sixth, narrower thesis about changes of observational cover, but explicitly retain its proposed status rather than fold it into the universal theory.

## Specific changes I recommend making in Nucleation

After reviewing the PR's proposed theses and the older central claims, I would make the following decisions.

| Existing record | Recommended action | Reason |
|---|---|---|
| **CLAIM-115** | Supersede with revised receiver-relative thesis `CLAIM-tmpc1o4m` | Replaces an ambiguous criterion with specified receivers, tasks, strong rivals, and a defeat condition |
| **CLAIM-139** | Supersede with a narrower integrative thesis, drawing on `CLAIM-tmp3wo5j` | Separates ontology, statistical recovery, and empirical transport instead of making them rise or fall together |
| **CLAIM-tmp351uu** | Promote to the **principal distinctive empirical thesis** | Tests whether the proposed machinery adds anything beyond static pragmatics |
| **CLAIM-tmpawn12** | Retain as Proposed; qualify its constitutive claim | Competent uptake is an important standard, but participant disagreement and institutional conditions complicate it |
| **CLAIM-tmpeqvy4** | Retain as a methodological proposition, not the definition of all fidelity | Its procedure-level observational score is well motivated, but single-token evaluations can still have meaning under other metrics |
| **CLAIM-tmpz239h** | Separate its mathematical result from its empirical endorsement | The directed Blackwell risk construction is mathematically grounded; its appropriateness as a human fidelity measure remains a hypothesis |
| **CLAIM-tmpx3m7e** | Retain as a proposed measurement refinement | Target-only questions and genuine changes of observational cover should not disappear from the score |

### Two further refinements

**First, don't equate competent uptake with a simple majority vote.** A communicative act's institutional or normative conditions can sometimes diverge from how a sampled audience interprets it. I would phrase uptake as a *defeasible, practice-grounded individuation standard*, specifying whose competence matters and for which class of acts.

**Second, distinguish a procedure-level transport claim from an item-level fidelity judgment.** A family of stochastic kernels fitted across source items can be tested for generalization. But it does not follow that an individual translated utterance has no fidelity properties. It means only that the proposed *procedure-level distributional score* is not identified by one isolated pair.

That prevents a repair to one metric from turning into an unnecessarily broad metaphysical assertion.

## Draft formulations for the five theses

<WritingBlock id="61283" variant="document"># Proposed Thesis Set — Pragmatic Transport

## T1. Relational constitution of communicative kinds

**Claim:** Communicative kinds are repeatable organizations of relations among participants, norms, commitments, and possible interactional consequences. Concrete events and expressions instantiate these kinds without being numerically identical to one another. Their classification is not exhausted by intrinsic properties of expression tokens.

**Status:** Philosophical thesis; proposed.

**Qualification:** Competent uptake is a central practice-grounded criterion for identifying these kinds, but it is not presumed infallible, unanimous, or sufficient for every kind of institutional act.

**Challenge:** Cases where an expression's intrinsic properties determine its communicative kind independently of the supposedly constitutive relations, or where the proposed relational individuation fails to distinguish recognized kinds without ad hoc revisions.

---

## T2. Restricted recoverability of relational distinctions

**Claim:** Observational probes and statistical models recover only those distinctions identifiable from their available relational evidence. A communicatively important signature can be recoverable and decision-sufficient even when the complete underlying factorization is not uniquely identifiable.

**Status:** Mathematical research thesis; proposed.

**Qualification:** Existing matrix factorization, topic-model identifiability, and statistical sufficiency results provide the starting point. The proposed contribution concerns communicative, multi-view, context-sensitive observational systems.

**Challenge:** Show that the relevant signatures cannot be identified under the proposed conditions, or that apparently recovered distinctions fail to generalize beyond the observations used to construct them.

---

## T3. Admissible, directed communicative transport

**Claim:** A communicative transport is a specified source-to-target process equipped with independently anchored observational correspondences. It may preserve, merge, create, or reorganize communicative distinctions. Kind-sharing alone does not establish transport, and transport alone does not establish kind preservation.

**Status:** Formal framework thesis; proposed.

**Qualification:** Correspondences are evaluated across a declared class of source items and procedures, not separately optimized for each source–target pair. Some transformations permit exact coherence or symmetry; others are noninvertible and stochastic.

**Challenge:** Show that the proposed admissibility conditions either exclude important genuine translations or admit degenerate mappings that make fidelity vacuous.

---

## T4. Receiver-relative survival of communicative distinctions

**Claim:** For a specified receiver population and family of communicative decisions, a rendering preserves those distinctions that receivers can recover and use. Independently measured relational-pragmatic preservation is predicted to explain this recovery better than preservation of wording, proposition, or proposition together with illocutionary force.

**Status:** Central empirical thesis; proposed.

**Qualification:** Receiver recovery is measured behaviorally on stated tasks. Analyst certification of what survives depends on independent measurements and need not exhaust all receiver-accessible information.

**Defeat condition:** In the preregistered discriminating fidelity study, strong semantic or proposition-plus-force competitors predict held-out receiver decisions within the predefined equivalence margin of the relational-pragmatic model, including in the decisive interlingual arm.

---

## T5. Incremental predictive value of transport structure

**Claim:** Context-indexed observational profiles, response to subsequent framing, and directed task-relevant information preservation explain variation in receiver recovery beyond what is explained by an independently measured static pragmatic profile of stance and footing.

**Status:** Principal distinctive empirical thesis; proposed.

**Qualification:** The additional predictors must be specified independently of the criterion, estimated without item-specific degeneracies, and evaluated on held-out renderings. Comparisons include strong supervised and context-aware alternatives where appropriate.

**Defeat condition:** The transport-specific model fails to improve held-out predictive performance beyond the preregistered meaningful margin over static pragmatic and supervised alternatives, including for items matched in static stance and footing but differing in later framing responses.

---

## Supporting Thesis T6. Changing-cover effects

**Claim:** When translation changes which pragmatic distinctions are obligatory, expressible, or jointly observable, fidelity analysis must distinguish measurable source–target differences from questions available to only one observational system. A change of cover is itself a potentially consequential result, not automatically a loss.

**Status:** Proposed, focused mathematical and empirical extension.

**Challenge:** The declared cover-change measures fail to predict any independently observed receiver or task differences beyond existing correspondence and pragmatic-profile measures.</WritingBlock>

## Recommended dependency structure

<box border radius="lg" padding={3} gap={2}>
  <box background="surface-secondary" radius="md" padding={3} align="center">
    **T1 — Relational constitution**
    <text color="secondary" size="xs">What the kinds are proposed to be</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box border radius="md" padding={3} align="center">
    **T2 — Restricted recoverability**
    <text color="secondary" size="xs">What evidence identifies them</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box border radius="md" padding={3} align="center">
    **T3 — Admissible transport**
    <text color="secondary" size="xs">How source and rendering are related</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box border radius="md" padding={3} align="center">
    **T4 — Receiver-relative survival**
    <text color="secondary" size="xs">What receivers recover and use</text>
  </box>
  <row justify="center"><icon name="arrow-down" color="tertiary"/></row>
  <box background="surface-secondary" radius="md" padding={3} align="center">
    **T5 — Incremental transport value**
    <text color="secondary" size="xs">Whether the new machinery earns its keep</text>
  </box>
  <row justify="center"><icon name="git-branch" color="tertiary"/></row>
  <box border radius="md" padding={3} align="center">
    **T6 — Changing observational covers**
    <text color="secondary" size="xs">A focused extension, not a premise required for T4</text>
  </box>
</box>

I would treat this diagram as an argumentative sequence, **not a strict logical derivation**. T4 could be empirically supported even if T1's metaphysics remains disputed. T5 could fail while T4 succeeds. And the mathematical claims in T2 and T3 can remain useful independently of either empirical outcome.

That modularity is important for Nucleation's dependency graph: use `rests_on` only when a claim genuinely requires a premise. Otherwise prefer typed relationships such as `complements`, `operationalizes`, or `tests`, wherever the record schema permits them.

## One final recommendation: preserve the revision history

Rather than editing CLAIM-115 and CLAIM-139 in place and losing the argumentative history, I would use Nucleation's explicit supersession and provenance conventions.

The PR has already made the harder intellectual move: it documented the objections, conceded some, repaired others, and proposed stronger replacements. The next step is to **adopt or reject those replacements deliberately**.

I would adopt the revised receiver-relative thesis, retain the ontological thesis in narrowed form, and make the incremental transport thesis the manuscript's main empirical wager.

That produces a coherent research program with a clear distribution of risk:

**T1 says what communicative kinds are. T2 says what we can recover. T3 says what transport is. T4 says what survives for receivers. T5 tests whether our proposed theory adds something genuinely new.**

And that last question should be the one the manuscript invites its strongest critics to answer.

----- A103 · reasoning (not shown on the share page) -----
Reviewing Claim Objections and Arguments

----- A103 · reasoning recap (not shown on the share page) -----
Worked for 10s

[omitted from this file, counted: empty model context: 2; hidden copies wholly contained in visible turns: 93; redacted plugin output: 45; tool calls without text (functions.exec): 16; tool calls without text (web.run): 59; tool results (api_tool.call_tool): 89; tool results (container.exec): 25; tool results (container.open_image): 3; tool results (functions.exec): 16; tool results (web.run): 97]
