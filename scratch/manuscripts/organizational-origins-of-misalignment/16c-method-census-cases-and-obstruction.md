<!-- scratch/manuscripts/organizational-origins-of-misalignment/16c-method-census-cases-and-obstruction.md -->

# Chapter 16 (continued). Method, census, cases, and what makes a distinction consequential

## 16.7 Method and materials

### The evidence and its observation points

The evidence is the version-controlled repository with its full history. The earlier draft counted 3,454 commits from the empty initial commit of 7 September 2026 to 20 November, and 3,739 reachable from the main branch on 21 November (the earlier draft's §12.1). Its figures come from dated observation points: historical snapshots on 25 September, 15 October, 1 November and 19 November; two executed studies inside the record, both run on 27 October (CASE-178, CASE-180); the record of 20 November, on which the census was coded; and the record of 21 November, recomputed by an analytics pipeline. The drafter has not recomputed them. Every figure in this section and the next carries the date of its observation point.

### Units and definitions

- The unit of analysis for the census is a decision record: ADR-001 to ADR-114 for the coded census, with a fifth batch of 22 decisions filed on 21 November, ADR-115 to ADR-135 and the decision then still under a temporary code, now ADR-137 (the earlier draft's §12.2; ADR-137's `formerly`).
- The grammar is the declarations in the configuration: schemes, fields, relations, vocabularies and their terms, statuses, lines, lint patterns and view definitions. Conventions held only in prose are conventions, not grammar.
- A misfit is a move the grammar of the day could not hold faithfully. An obstruction is a misfit someone noticed.

"Unnoticed misfits are the denominator this method cannot see" (the earlier draft's §12.2).

### The census and its reliability

"Every decision record was coded against a codebook fixed before any coding began." The codebook recorded whether the decision changed the grammar; its level and operation; whether it was a refinement, a revision or restraint; the component of the inquiry it touched; what triggered it; who noticed the need, who proposed the design, who decided and how it was ratified; what form the misfit took before the decision; and the size of any migration, the outcome and any later error (the earlier draft's §12.3). Four coders, instances of one assistant model, coded the 114 decisions in four batches; a fifth coded a random sample of 30 without seeing the first coding. The record holds the census as an executed study (CASE-300, Active). Agreement on the 30 decisions coded twice:

| Field | Agreement | κ |
|---|---:|---:|
| Grammar change | 0.97 | 0.92 |
| Refinement, revision or restraint | 0.90 | 0.84 |
| Trigger | 0.87 | 0.81 |
| Who noticed | 0.87 | 0.82 |
| Who proposed | 0.90 | 0.85 |
| Who decided | 1.00 | 1.00 |
| Ratification | 1.00 | 1.00 |
| Form of the misfit | 0.73 | 0.65 |
| Outcome | 0.77 | 0.38 |

(CASE-300; the earlier draft's §13.1.) The outcome field is not used: coders split on whether a Proposed decision already applied is "in force" or "unknown". All five coders were instances of one model, so their agreement may partly reflect shared bias; at the owner's ruling a human second coding is filed as a lead (LEAD-206, Open). The fifth batch was coded by one coder, the assistant revising the earlier draft, which took part in the session that produced several of the decisions. No second coder has seen it.

### Three tiers of evidence

The earlier draft separated recorded rationale (what a decision says the difficulty was), observed operation (what the grammar now distinguishes, as populated fields and cross-tabulations show) and measured outcome (whether the change improved later research). "The record is strong on the first, moderate on the second and silent on the third" (the earlier draft's §12.4). That sentence is the boundary of everything Part VI exhibits.

### Growth of the record and its grammar

| Measure | 25 Sep | 15 Oct | 1 Nov | 19 Nov | 21 Nov | 23 Dec (this draft) |
|---|---:|---:|---:|---:|---:|---:|
| Schemes | 5 | 10 | 10 | 12 | 14 | 18 |
| Vocabularies | 6 | 14 | 14 | 18 | 20 | not recomputed |
| Topic terms | 19 | 62 | 67 | 69 | 69 | not recomputed |
| Configuration lines | 481 | 1,468 | 1,736 | 2,379 | 2,601 | 2,589 |
| Decision records | – | – | – | – | 135 | 202 |
| Claims | – | – | – | 766 (20 Nov) | 794 | 2,050 |
| Readings of works (notes) | – | – | – | 2,217 (20 Nov) | 2,236 | 2,598 |
| Registered works | – | – | – | 2,935 (20 Nov) | 2,956 | 4,351 |

(The first five columns are the earlier draft's §§8.2 and 12.5; the last is counted by the drafter from the tree the draft was written against, as files under each scheme's directory and schemes declared in the configuration.) The configuration shrank slightly while the schemes grew from fourteen to eighteen: lines are a poor proxy for the grammar's content, as the earlier draft said.

### Grammar change as part of ordinary work

CASE-178 read every change to the configuration in the 32 days after the scaffold. The record "filed documents on all 32 days, added vocabulary terms on 18, fields or relations to schemes on 8, whole vocabularies on 3, schemes on 1 and a remote project on 1, so the owner's ordering of levels holds by frequency; but each refinement came in the same pull request as the documents that needed it and, nine times in ten, an ADR, so the levels are rarer events of one loop of work, not slower processes of their own, and the grammar's rates fell while filing rose" (CASE-178). Its counts, as corrected on the record:

| Kind of addition | Additions | Days with one | First half / second half |
|---|---:|---:|---:|
| Documents | 5,030 (157 a day) | 32 | 2,271 / 2,759 |
| Vocabulary terms | 106 | 18 | 82 / 24 |
| Fields and relations | 79 | 8 | 67 / 12 |
| Vocabularies | 8 | 3 | 6 / 2 |
| Schemes | 5 | 1 | 5 / 0 |

(CASE-178; the rate of documents was first given as 158 a day and corrected to 157 on the record, at the owner's word, after an audit of this manuscript's motivating draft found it.) Ninety-four percent of new terms were used by a document changed in the same unit of work. Decision records came with grammar changes far more often than with other work: 16% of all 296 pull requests, against 91% of the 35 that added a term (the earlier draft's §12.6). Two cautions: the baseline is not matched for size, and the coupling is partly a matter of rule, since ADR-001 required that a missing word be added by decision.

### Different rates of revision

"Over its first fifty days, measured from git, an entry's prose is revised about once in 22 days once drafting is over, its status once in 128, an authored relation gained or lost once in 132 and an authored relation retracted once in about 600, while no relation type has been redeclared" (CASE-180). The earlier draft's caveat: these are inverse event frequencies over a short window, not time constants, and the ordering does not hold for every scheme (for claims, relations changed far more often than status).

## 16.8 The census, and eight cases drawn from it

### What the census found

Of the 114 decisions to 20 November, "88 changed the grammar, 62 by refinement, 25 by revision and 1 by restraint" (CASE-300). By period:

| Period | Changes | Refine | Revise | Restraint |
|---|---:|---:|---:|---:|
| 25 Sep – 15 Oct | 43 | 37 | 6 | 0 |
| 16 Oct – 5 Nov | 20 | 8 | 11 | 1 |
| 6 – 20 Nov | 25 | 17 | 8 | 0 |
| 21 Nov (fifth batch, one coder) | 3 | 1 | 2 | 0 |

(The earlier draft's §13.1.) The level of change moved over the eight weeks, from vocabularies and their terms early (35 of 43), to lint patterns, relations and statuses in the middle, to relations, fields, views and lines late.

Who noticed the need for each grammar change:

| Period | Changes | Owner | Filing agents | Assistant in session | External assistant | Review procedure | Unknown |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25 Sep – 15 Oct | 43 | 9 | 16 | 1 | 0 | 4 | 13 |
| 16 Oct – 5 Nov | 20 | 10 | 1 | 3 | 1 | 4 | 1 |
| 6 – 20 Nov | 25 | 7 | 3 | 2 | 0 | 12 | 1 |

and by kind of change, filing agents noticed 18 refinements and 2 revisions, the owner 12 and 13, review procedures 12 and 8, and an assistant in session 5 and 1 (the earlier draft's §13.1).

Of the 88 changes, 48 record the owner's approval of that change, 6 cite a standing permission, 4 were ratified only by merging or by a review procedure the owner had delegated, and 30 record no owner involvement at all. The owner is the decider in 49, an assistant in 6, a review procedure in 2, and the decider is not stated in 31.

Fifty-eight changes state how many existing entries they migrated: 2,664 in all, median 6. "Ten grammar changes were followed by a recorded error that the change caused", and four were undone within days (ADR-015 in part, ADR-076, ADR-077, ADR-080) (CASE-300; the earlier draft's §13.1).

The fifth batch differs in kind. Three of its 22 decisions changed the grammar: the retrospective scheme beside a narrowed postmortem (ADR-115), the new line with an existing line narrowed (ADR-130), and the work renamed (ADR-135). The other nineteen are process, of which seven were alternatives not taken and Rejected (ADR-117, ADR-118, ADR-119, ADR-122, ADR-123, ADR-133, ADR-134). The owner decided all 22, and each records the owner's words. The earlier draft warned that "Part of the shift is how rulings are now recorded" (§13.1): inline on the promotion pull request and by choosing among filed alternatives.

### Refinement: a kind beside a standing (ADR-042)

A case's standing (documented, stipulated or fictional) says how much of it is fact, and it was being read as what kind of case it is. A survey of all 81 cases found that stipulated alone held proposed studies, thought experiments, formal constructions and counterfactuals. ADR-042 (Active) added a required kind field with six values and rejected four alternatives, among them adding values to the standing field, which "would answer two questions with one field, which is the present problem". On 20 November, fourteen of eighteen combinations of kind and standing were populated, so the two fields answer different questions (the earlier draft's §13.2). In Chapter 14's terms it is CLAIM-1661's diagonal avoided: one field could express only matched pairs, and two can express their disagreement. The reading is the drafter's. For another pair of fields the record holds the premise the reading needs, that the two fields record different things: "the status field represents institutional standing and, in this record, the warrant field epistemic standing, while neither represents a claim's operational standing or its bearer's moral standing" (CLAIM-1768, Proposed, A's, resting on CLAIM-668; the warrant field is ADR-043's). It does not cite CLAIM-1661, and no entry says the same of ADR-042's kind and standing.

### Refinement of criteria: a warrant beside a status (ADR-043)

In an exchange on 14 October, the external assistant separated "what we've demonstrated by construction, what we've made plausible through examples, and what still requires empirical evidence". The owner asked whether anything in the record already did so; nothing did. ADR-043 (Active) added a warrant field (demonstrated, empirical, interpretive), piloted on 28 claims before it was required. On 20 November, 39 Proposed claims were demonstrated and 185 Active claims interpretive, so how a claim is supported and whether it is accepted vary independently (the earlier draft's §13.3). This change also caused an error: two readings of the field were in use, and one batch relabelled a claim on the reading the owner then rejected (ADR-043, version 2). Every standing this manuscript states rests on this field.

### Revision of an answer space, twice (ADR-041, ADR-053)

Deferred, on a registered work, held two situations: not yet tried, and tried without reaching a lawful copy. On 13 October, 177 of 345 Deferred works carried a free-text note of a failed search. ADR-041 (Active) moved those 177 to a new status, Unavailable, and declined a further split because "eight entries do not justify a sixth status". On 25 October the owner supplied two such works by hand and asked for a status for content easy for the owner to reach where the assistant met obstacles. ADR-053 (Active) found 43 such entries, not eight, and added Unfetched, arguing from an asymmetry of cost: clearing such an entry needs only that the owner supply a copy (the earlier draft's §13.4). A larger count, and a change in what the distinction was for, reversed an earlier restraint.

### Revision of a boundary: claim and argument (ADR-032, ADR-061)

ADR-032 (Active) created the argument scheme for judgments about inferences. For two weeks after 10 October no argument was filed, while objections to inferences kept being filed as claims. A reading of all 453 claims found 42 whose subject was whether one entry supports another. "Filed as CLAIMs, such objections look like rival positions, so the record could not say 'the conclusion may stand, but this argument for it fails'." ADR-061 (Active) redrew the boundary: an argument is any claim about support. It filed 29 arguments, superseded 14 claims and split 15 (the earlier draft's §13.5). Each entry had to be read to decide which kind of thing it was.

### Revision by withdrawal: syntheses (ADR-075, ADR-076, ADR-084)

ADR-075 (Active) first proposed filing integrations as thesis claims. ADR-076 (now Superseded), the same day, gave them a scheme with an admission route. Admitted syntheses turned out to carry exactly a claim's fields, and an objection to one would have been stranded because objections accepted only claims. On 8 November the owner asked what the admitted syntheses added. ADR-084 (Active) withdrew the asserting role: "A SYNTHESIS is an account of a scope of the record's argument" that asserts nothing of its own. Eleven admitted syntheses returned to claim, and ADR-076, ADR-077 and ADR-080 were superseded. "The asserting abstraction lived about a day" (the earlier draft's §13.6). It is the record's clearest case of the grammar losing a distinction it had briefly drawn.

### Revision of the unit of inquiry: splitting lines (ADR-083 and its applications)

When the record tried to write an account of one line, the account fell into five parts, three densely linked and two not. ADR-083 (Active) turned the observation into a rule and a tool that counts relations within and across a line's candidate parts. Four lines have since been split (ADR-082, ADR-087, ADR-089, ADR-100, all Active). The tool does not decide: ADR-087 found that 24 of 28 cross-part pairs were mere mentions, so the type of relation matters. And it has a known blind spot, since a real unit need not be weakly coupled to its surroundings (CLAIM-388). In ADR-089 the owner "left the split to the assistant's judgement", the clearest delegated decision in the census (the earlier draft's §13.7).

### Restraint

The census holds one restraint among the 88, and several kinds of restraint it does not count. A proposal of four kinds of term, piloted on sixteen, found eleven sorted cleanly and five forced an arbitrary choice "exactly where the field was meant to decide"; the pilot rejected the field (ADR-056, Rejected). A protocol for words such as "organized" and "effective" stopped at convention because a lint "would fire 395 times" (ADR-050, Deferred). An existing topic word was widened rather than split (ADR-036, Active), which the census codes as a revision. Refusals sit inside accepted decisions (ADR-042 refused a separate scheme; ADR-041 refused a sixth status until ADR-053). And under the dialectic regime, alternatives filed and not taken stay on the record as Rejected decisions (§16.8's fifth batch; ADR-127) (the earlier draft's §13.8).

### When grammar changes went wrong

| Change | What went wrong | How it was found |
|---|---|---|
| ADR-015 | One word for self and personhood forced a choice on a reading | ADR-024, the next day |
| ADR-043 | Two readings of the warrant field in use; a claim relabelled on the rejected one | Its version 2 |
| ADR-047 | Narrowing claims to promote them lost the wider claims: 53 of 93 kept the wider form only in prose | Its version 4, then a sweep |
| ADR-057 | Revisions made for another purpose passed a check; an entry listed as read when it was not | Its versions 5 and 8 |
| ADR-076, ADR-077 | Moved claims' objections would have been stranded | ADR-084 |
| ADR-090 | A view read converse fields that ADR-079 had stopped storing, and undercounted (277 for 406) | Its version 2 |
| ADR-104 | A claim included in a work for a proviso only | Its version 2 |
| ADR-107 | A form filed before its source was read, then rewritten twice within hours | POSTMORTEM-002, now RETRO-004 |
| ADR-109 | A stage field that did not discriminate; misleading converse descriptions | POSTMORTEM-002, now RETRO-004 |

(The earlier draft's §13.9; CASE-300 lists the same ten changes.) Two migrations went wrong in ways the census codes elsewhere: one wrote the question but not the tie on 95 of 129 questions, and one sweep added 94 lines to 87 entries before the owner narrowed the rule to 36 lines on 35 entries. "Every error was found by the record itself, through a later version note, a follow-up decision or a postmortem, and most were found within days" (the earlier draft's §13.9). ADR-047, ADR-076, ADR-077 and ADR-104 are now Superseded; the others are Active.

## 16.9 From expressible to consequential

The record holds a sharper account than the earlier draft had of what a grammar change does. A distinction can be expressible in the grammar without any of the record's machinery acting on it.

### Expressible

CASE-131 is the expressible kind. Filing one claim as supporting another made the link fixer write that the other rested on it, an inference nobody made, and "the record answered by adding a relation" (CASE-131): the `corroborates` relation between the record's own claims, for support that is not a premise (ADR-044, Active). Before the decision, the difference between a premise and corroborating evidence could not be stated in the grammar. After it, it could. Chapter 15 used the same distinction for permissions (§15.5).

### Consequential

ADR-069 is the consequential kind. A Read note on a work marked Unavailable, Unfetched or Deferred is an inconsistency; ADR-069 (Active) added three lint patterns that report it. The record holds what such a change does as an empirical claim with a measure: "How much a distinction matters to a governed record's machinery can be measured as the difference its perturbation makes to the findings the record's governing rules produce, Δ_M(R, δ) = d(F_M(R), F_M(R ⊕ δ)); and a revision of those rules, M → M′, can make a distinction that produced no finding produce one, Δ_M = 0 while Δ_M′ > 0, so that changing the grammar is a third kind of intervention beside changing an entry" or a relation (CLAIM-1451, Active, empirical).

The run on the record's own data, M′ being the configuration as it stood and M the same file without ADR-069's three patterns:

- **On the record itself, Δ = 0 every day** from 2026-11-19 to 2026-12-02. "The rule has never fired on the record ... Its whole effect is on perturbations, so no history of findings would show it" (CLAIM-1451, note of 2026-12-02).
- **Perturbations expressible under both rule sets: 2,221.** Eleven on the note side every day (notes not Read whose work is Unavailable, Unfetched or Deferred, each set to Read), and on the work side 1,993 on 2026-11-19 and 2,210 at head (each work with a Read note, set to one of the three statuses). For each, "Δ_M′ exceeds Δ_M by exactly one finding, the Read/unreached pairing, which M never reports" (CLAIM-1451).
- **Controls agree.** At head, 212 notes on reached works set to Read, and 174 reached works with no Read note set to an unreached status: Δ_M′ − Δ_M = 0 (CLAIM-1451).

Three limits are written into the note. Δ_M itself is not shown to be 0 for these perturbations, since a note moving into force can change reference findings equally under both rule sets. Only the first of the stages that make a discrepancy consequential is measured: "Whether a finding would be attended to, decided on and acted on is not" (CLAIM-1451, citing CLAIM-523). And it is one rule: the general measurement "is left Open: other rules and the full lint are not run" (LEAD-300, Open).

The case has a lesson for the alignment problem that the record states directly: "The rule is a negative control for 'more findings': on R it produced none, so its value is invisible to a count of findings over time" (CLAIM-1451). A governing rule's value can lie entirely in what it would catch. An organization that measured its governance by how often it fires would conclude that this rule does nothing. That is Chapter 11's measurement failure in the record's own machinery. The drafter makes the connection; the record holds the result.

## 16.10 Governed development of the grammar

The census and its audits support three held empirical claims about how the record's grammar developed. Each is narrower than the earlier draft's corresponding expectation, and each says what it does not show.

**Noticing was delegated; judgment about revision was not.** "In this record the noticing of grammar misfits moved from incidental to procedural, from filing agents who met a missing word to review procedures built to look, while revisions of the grammar, as distinct from refinements, were noticed or decided mostly by the owner: what was delegated was noticing, by procedure and by category of change, not judgment about revision" (CLAIM-792, Active, empirical). Its limits: not "That the owner's share of noticing fell steadily. It did not: 21%, then 50%, then 28%", and not "That the procedures notice well. Nothing measures how many mi[sfits they miss]" (CLAIM-792).

**No vocabulary term changed meaning in place.** "In this record a change to a vocabulary term was always announced by a decision, and was carried through the entries using the term whenever entries had to move, by removal or split; the audit found no term whose meaning changed in place, so it does not test whether entries follow a change of meaning alone" (CLAIM-791, Active, empirical). The term-change audit read every commit to the configuration and found 34 events, 25 terms reworded and 9 removed, every one with a decision in the same unit of work; in every removal of a term in use, every carrying entry was changed (the earlier draft's §15.2). The case that first seemed to be a change of meaning in place was the anthology-candidate flag, 237 entries none of which was touched; the owner ruled that the flag did not change meaning (CASE-300, its note of 2026-11-21). The drafter notes a record problem here: CASE-300's own statement still says "a change of meaning in place reached none", though its version 2 withdrew that finding.

**Refining exposes misfits.** CLAIM-794 (§16.1), whose test is a recode of the census.

A formal result sits under the record's enforcement of its fields. "If restating an entry adds an error and then enforces its predicates, each a projection onto the closed convex set of versions passing its test, then every version reached lies in the intersection of those sets, the step's fixed points are exactly that intersection, drift from a start inside it is bounded by its diameter, and each added predicate can only shrink it" (CLAIM-783, demonstrated). Its limits are severe and must be kept: "Not that restating an entry is this map. It is a model", and "Not that the record's predicates have convex sets. Categorical fields and tags do not" (CLAIM-783). It shows the shape of the mechanism, not that the record has it.

Read through Chapter 15, the three claims describe a constitutional arrangement. The owner holds authority over revision; procedures and assistants hold inquiry; the grammar's changes are announced and carried through. That is CLAIM-1610's separation, found in a history rather than designed. The drafter makes this reading; the record holds the claims and the separation, not their relation.
