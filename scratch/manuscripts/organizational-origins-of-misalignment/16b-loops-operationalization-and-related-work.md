<!-- scratch/manuscripts/organizational-origins-of-misalignment/16b-loops-operationalization-and-related-work.md -->

# Chapter 16 (continued). Four loops, what operationalization establishes, and related work

## 16.4 Four loops

Read through the inquiry tuple, the earlier draft found four nested loops in the record's operation (the earlier draft's §9.5). The loops are its reading, a join; each is described here with the mechanisms that realize it and their current standings.

### Within the regime

The first loop is ordinary work in the grammar as it stands: filing readings, stating and revising claims, running studies. Two rules shape its unit. "Each logical unit of work goes on its own branch and its own pull request", and a decision travels with its first application, so that a reviewer judges a rule by what it does (ADR-071). And the second-occurrence rule applies to process, not to content: a decision or principle is written when its occasion recurs (ADR-072). Reading and filing follow a written protocol (ADR-068).

### On the regime

The second loop changes the grammar. A difficulty in the first loop is diagnosed as a defect of the grammar, a decision records the diagnosis and the alternatives, a migration carries the change through, and validation makes it binding. Its mechanisms include the lint patterns each traceable to a decision (among them ADR-049, ADR-057, ADR-058, ADR-060, ADR-069 and ADR-084), and the redefinitions of what counts as an answer and how kinds of entry divide that §16.11 counts. It is the loop the census (§16.7) studies.

### On the argument

The third loop re-examines standing, independently of how entries were filed. It began before any grammar change was reviewed after the fact (the earlier draft's §14.2):

- **A promotion audit** (ADR-047, now Superseded) ran 79 batches from 19 to 27 October and filed 308 decision files ruling on which Proposed readings had earned Active standing. It was replaced by a worklist derived on each pass when it was found that 230 of its 308 decision files had gone stale, that 15 of the 19 most-relied-on Proposed entries had never entered its queue, and that separate promotion pull requests had taken about 140 pull requests over three days.
- **Status reviews** (ADR-057, Active), 31 sessions from 27 October to 18 November, each ruling on standing from a worklist that went through eight versions, each prompted by a pass. Their findings included that 168 of 240 offered answers only bore on their questions and did not answer them (ADR-060, Active). The owner delegated the rulings: "merging it is the assent".
- **Synthesis and reading reviews** (ADR-078, ADR-091, both Active), periodic audits of whether each line's account maps it faithfully and which readings no line uses. On 21 November a stage was added: each account whose scope crosses lines is audited as a possible sign of a missing line (ADR-129, Active). Its first run produced a line (ADR-130).

### On the tool

The fourth loop changes Luria itself. Problems found in the record became upstream issues and features: ADR-057's review mechanisms were built into Luria and adopted with its version 1.3.0; lint time on this record was cut from 614 to 145 seconds; a guard refusing a code in a title came upstream after the record met that failure four times. The record's pin moved from Luria 0.31 to 1.11 in eight weeks (the earlier draft's §14.6). The same loop runs on the record's intake tools: the decoder of shared exchanges was found to have dropped code output and left reasoning summaries uncounted, and was changed to keep all assistant content and count what it leaves out (the earlier draft's §14.6). "A difficulty in the inner loop becomes a grammar change, a grammar change that the tool cannot express becomes a change to the tool, and the tool's changes return as new grammar" (the earlier draft's §14.6).

### Reviewing the record's changes

The review of changes became a record type in November. A postmortem scheme was created that reviews decisions and names those its recommendations prompted (ADR-112, Active), with six triggers counted in use and not by the calendar (ADR-110, Active). The next day the mechanism was itself revised: a retrospective scheme now reviews how a change or a stretch of work went, including what went right, a postmortem is kept for something that went wrong, and a development log holds notes taken during the work (ADR-115, Active). The three postmortems filed before became retrospectives, and the first postmortem's code is Superseded (POSTMORTEM-002). The owner's earmarks for a retrospective become notes the next retrospective must answer (ADR-126, Active). The retrospectives themselves are all still Drafts (RETRO-002 to RETRO-007).

One complete review-and-revision cycle ran within two days (the earlier draft's §14.4). A scheme for research opportunities was created on 19 November (ADR-109, Active), and a backlog audit filed 184 leads by script. A review the next day found 190 of 197 leads (96.4%) at the first stage, because the second stage "required a cost estimate that no source gave", and found no priority field and misleading descriptions of computed converses (POSTMORTEM-002, now RETRO-004). A decision the same day dropped the cost requirement and added the missing fields (ADR-111, Active). The leads at the first stage fell from 190 to 137. The earlier draft's caution must be kept: "What moved is mostly definitional", and the cycle "is a migration, not evidence that the backlog is now better used".

### Compiling norms

The record's principle that culture must be compiled (DP-003) names a ladder from prose to convention to mechanism to guarantee. The earlier draft found norms at every rung (its §14.3): conventions written down as skills (ADR-068, ADR-078, ADR-091); mechanisms such as required fields, generated worklists, lint patterns and a check that repairs and lints every pull request (ADR-054); a norm that stopped at the convention rung on purpose, because a mechanism "would have fired 395 times" (ADR-050, Deferred); and one norm that climbed from prose to mechanism in about a day, when a code in an entry's title failed checks four times in two days, a postmortem recorded the rule (POSTMORTEM-004, Draft), a development note found that "a rule kept in memory fails the second time a filer is busy", and the next retrospective recommended the upstream guard, which the owner adopted (RETRO-007). The principle that a guard is fired before it is trusted (DP-004) was applied at least once: the promotion audit's check was run against a deliberately broken queue before it was relied on.

Compiling a norm has a cost the record holds as a case: "filing one claim as supporting another made the record's link fixer write that the other rested on it" (CASE-131), so that the rigid relation reproduced a mistake reliably (CLAIM-479). Generated views do the same with an uncorrected source (§16.13).

### Where the owner reviews

On 21 November the place where the owner reviews moved, and the move was itself governed by decisions (the earlier draft's §14.7, standings updated): work merges into staging, and staging is promoted into the main branch by a workflow or by the owner (ADR-116, Active); while the dialectic regime is on, the assistant merges its own pull requests into staging when they are green (ADR-121, Active), a reading the owner chose over a wider one (ADR-119, Rejected); a workflow keeps a promotion pull request open whenever staging differs from main (ADR-125, Active), chosen over the assistant keeping it by convention (ADR-117, Rejected); a shared description is divided into sections kept by named writers, each edit reading the text just before writing (ADR-128, Active); when a hold the owner set lifts, the assistant names the step it held and takes it (ADR-132, Active); and while the dialectic regime is on, the assistant files the argument of the exchange without offering first, reports every filing, and reverts on the owner's word, while status changes, decisions, configuration, checks and merges into main still wait on the owner (ADR-127, Active).

Read as Chapter 15 reads constitutions, these decisions allocate the functions §15.7 separated. The assistant executes and inquires: it files, proposes and merges into staging. The owner holds authority over standing, configuration and what reaches main. And the allocation is itself amendable by decision, which is the record's constitutional learning in the sense of TERM-211, if any is. The reading is the drafter's.

## 16.5 What operationalization establishes, and what it does not

The earlier draft set each of its principles beside the mechanisms that realize it in the record. Its table is a join throughout; it is reproduced here in short form because the correspondence is what Part VI exhibits.

| Principle (the earlier draft's) | Mechanisms that realize it (the earlier draft's reading) |
|---|---|
| P1: a distinction is needed when actions differ | Grammar changes argued in decision records with rejected alternatives; decisions judged by first application (ADR-071); the dialectic regime files readings side by side when they would be filed differently (ADR-127) |
| P2: split, merge, re-carve | The grammar adds, splits, widens, narrows, renames, retires and withdraws; retirement by status keeps old and new partitions and the map between them |
| P3: no self-certification | Readings filed by one session and reviewed by another; reviews by procedures independent of filing; separate readers for audits; scripted checks of every number filed |
| P4: naming is its own decision | The second-occurrence rule (ADR-072); piloting a field before requiring it (ADR-043; ADR-056); three tests before a theme becomes a line (ADR-129) |
| P5: discrepancy, then capacity | Decision records name the discrepancy that occasioned them; notes taken as discrepancies are met (ADR-115); earmarks answered by name (ADR-126); gaps a source leaves filled or explained (ADR-137) |
| P6: three ledgers | Construction: the decision and its first application. Transition: migrations with counts. Maintenance: required fields, lint, the reviews that exercise a distinction |
| P7: maintenance by intervention | Checks on every change; skills (DP-005); fire before trusting (DP-004); retrospectives; the owner's review at promotion (ADR-121, ADR-125); an adoption review of decisions' statuses (ADR-124) |
| P8: reflexive inquiry | The configuration changed by decision; decisions are entries with status and history; retrospectives review decisions (ADR-112, ADR-115) |
| P9: anchors and traceability | Stable codes; support and objection relations; retirement by status; dated history notes; the field that keeps membership in a manuscript apart from standing; generated views |
| P10: the ladder of uptake | Admission (filed), recognition (a code in apt terms), credibility (status and warrant), uptake (a claim rests on it), revision of standards (a decision changes the grammar); ADR-131 separated admission from credibility for syntheses |

The earlier draft stated five cautions on what this correspondence establishes. They are its own and each holds.

**Mechanisms were mostly adopted for local reasons.** A decision was required for every new word in the closed topic vocabulary from the first day (ADR-001), before the record held any of the theory's claims. The second-occurrence rule was a throttle on flooding. Retirement by status was a convention inherited from Luria. "The correspondence ... is therefore partly convergence: practices adopted to keep a record usable turned out to embody claims the record later argued for. Convergence is weaker evidence than design would be." Since 21 November there is one exception by design: the line `learning-and-inquiry` was added for the draft's theme (ADR-130).

**Holding a claim is not operating on it.** The record holds that "Where an organization's capacity is learned by doing the work it serves, and decays with disuse, outside supply that does the work first lowers the capacity kept" (CLAIM-602, demonstrated). Holding it does not show that the record's own use of assistants respects it. "Where no mechanism exists, as for measuring whether the owner's capacity to judge revisions is maintained, the principle is held and not operationalized."

**A mechanism can embody a principle and still fail at it.** The accountability structure records that support exists, not how much (CLAIM-293), and decides no withdrawals (CLAIM-664). A shared record cannot show what any collaborator believes (CLAIM-668).

**The grammar is not the inquiry.** Luria fixes what can be said of an entry, not what an entry says (CLAIM-479). "The perfectly accountable false theory: a community whose record traces every commitment and whose vocabulary leaves out the right explanation" (CASE-084) is the standing reminder.

**Operationalizing in a record is one choice among several.** The same principles could be built into a laboratory's protocols, a model's training loop, or an institution's rules. The record is studied because "it keeps a complete, dated history of its own changes. That makes it unusually observable, not uniquely suited."

For this manuscript the second caution carries the most weight. Part V argued that alignment's functions can be distributed across an organization (CLAIM-1390). Part VI shows a record that distributes some of them in its representations. It does not show that the record operates on its own claims about capability and dependence, because for the most important of them, the erosion of the owner's judgment, no mechanism exists (§16.13).

## 16.6 Related work

The earlier draft placed Luria among several literatures. Its account is reproduced here with each work's current standing on the record. A work is cited as read only if the record holds it Active with a reading; a work that is registered and not read is named as such, and nothing is said of its content beyond what the record reports.

### Formality and its costs

The objection the record answers is old. Shipman and Marshall found that users of interactive systems resist formal representation. They locate the cause in "users' unwillingness to make structure, content, or procedures explicit" (their abstract, in the web version the record read; the journal's, as registered, has "unwillingness or inability"), find users often right to resist, and direct designers to "expect, allow, and support reconceptualization and incremental formalization in longer tasks" (§4.3) (LIT-756, read as NOTE-1446). The record has since carried that direction to the premise of Chapter 14's first route, as a Proposed claim (CLAIM-tmp0s0qo; §14.9). The record's objection to its own grammar adapts their finding to a record kept by agents (CLAIM-181). What is new in the record "is not the objection but a history of meeting it" (the earlier draft's §11).

### Design rationale and decision records

IBIS represented design reasoning as issues, positions and arguments, and its founding paper answers what makes an issue settle "procedurally only" (LIT-758, read; QUESTION-037's note). Grudin traced the failure of such capture to a disparity: the person who does the capture is not the one who benefits (LIT-757, read). The record holds a proposed claim that agent filing removes that disparity, by moving the capture cost to a filer who does not bear the cost of reading (CLAIM-179, Proposed). The hypertext tool that followed IBIS is registered and not fetched (LIT-762, Unfetched), and two works on when argumentation-based rationale repays its cost are registered and not reachable (LIT-760, LIT-761, Unavailable). Claim-and-support graphs for publications are read (LIT-2481; THEORY-1758). Truth maintenance, which computes what follows when a premise fails, is read in two works (LIT-2320, LIT-2511); the record's rule that it computes no withdrawals (CLAIM-664) is the deliberate refusal of that design.

### Ontology, schema and metamodel evolution

The knowledge-engineering literature treats ontology change as a managed process. A survey classifies ontology-change operations and lists discovering "a design flaw in the original conceptualization" as a standard reason for change (LIT-2499, skimmed per the earlier draft). A user-driven evolution process is registered and not read (LIT-2514, Deferred). COPE automates the coupled evolution of a metamodel and its models, which Luria's migrations do by hand and by script (LIT-2479). Read against CLAIM-419, the record holds several contrasts: WebProtégé records schema changes but not decisions about them (LIT-2508); Git4Voc amends a vocabulary by commit and discussion, not by decision record (LIT-2509); in OBO, principles and the checks for them are revised when found imprecise, with no decision record described (LIT-2494, LIT-2313); and a recent agent system patches its schema when its trajectories reveal misfits, accepting a patch on measured gain with no record beyond a log (LIT-2311). These place what the owner asked about as Luria's distinctive feature: "Is what distinguishes luria from ontology and metamodel evolution the coupling of schema change to recorded decision, migration and executable checks, and does that coupling do work that argumentation" does not? (QUESTION-458, Open). The last of those systems is the performance-gated alternative the record's hypothesis about governance sets itself against: "A gate that admits a change to a shared schema by the change's measured effect on task performance is not governance of schema change in CLAIM-667's sense, review, rationale and migration answerable to the collective, but the performance-gated alternative that CLAIM-667's defeat condition sets against it" (CLAIM-1956, Active, interpretive).

### Organizational learning and memory

Argyris distinguishes single-loop learning, which corrects action within fixed governing variables, from double-loop learning, which revises the variables (LIT-745), and the record holds his warning that defensive routines block double-loop learning, so that organizations espousing it characteristically fail to practise it (THEORY-145). March models an organizational code that learns from its members and teaches them; in that model, "Exploitation crowds out exploration" (THEORY-142, reading LIT-729), and moderate turnover keeps an organization exploring. Hutchins's cockpit remembers what neither pilot holds (THEORY-351). Blameless postmortem practice treats an incident as evidence about a system rather than about a person (LIT-2784, read; the essay by Allspaw on blameless postmortems is registered and not fetched, LIT-2785).

### Learning by reorganization

The theory's nearest classical ancestor is Ashby's *Design for a Brain* (LIT-787). The record holds two readings of it. "Adaptation needs a second, parameter-changing loop": a system that does not know how its environment affects its essential variables adapts by trial and error only if a second feedback, through those variables, changes the parameters of its primary feedback (THEORY-324). And "Adaptation needs parts separated by constancies": adaptation in a large system finishes in practicable time only if partial adaptations are retained, which needs the parts separated at least temporarily (THEORY-307). Simon's nearly decomposable systems separate fast dynamics within parts from slow dynamics between them (LIT-905; THEORY-661), and the record holds a demonstrated qualification: exact closure of a collective variable does not require a nearly decomposable block (CLAIM-388). A reading of Kuhn holds that firm commitment to a tradition is what lets research recognize where the tradition fails (THEORY-2096, reading LIT-2885), which is CLAIM-794's direction stated for science.

Where the earlier draft's theory went beyond these was in four places, each a held claim: separating the products of learning, distinction and channel (CLAIM-532); keeping formation, maintenance and transition costs apart ("Cheap to keep is not cheap to acquire", CLAIM-569); separating the observing budget from the acting budget (CLAIM-557); and treating the apparatus of inquiry, not only the learner, as revisable (CLAIM-470).

### Works named and not read

The earlier draft named several works the record holds and has not read: Bowker and Star on classification and its consequences (LIT-1631, Unavailable); Dewey's logic of inquiry (LIT-1645, Unavailable); Collingwood's autobiography (LIT-1651, Unavailable); Rheinberger on epistemic things (LIT-1665, Unavailable); Bateson on deutero-learning, in a review (LIT-2323, Unfetched). The formal case of abstraction refinement the record has read is CEGAR (LIT-1652). Nothing is claimed of the unread works here.

### What the alignment literature takes as its object

The relation of Luria to the alignment literature is a question for this manuscript and not for the earlier draft. The record has now read seven works from the map of that literature its exchange proposed, and found that "none of the seven takes as its object the organization in which a model's capabilities are exercised" (CLAIM-1967, Proposed, interpretive; LEAD-343's first run). The finding's own limits are strict: "seven of the twenty-nine works the lead names were read, and the run did not read the governance, sociotechnical or multi-agent literatures beyond A85's map" (CLAIM-1967). The nearest is the essay on normative competence that Chapter 15 discussed (THEORY-2577), which places part of the remedy in institutions around agents, but in the democratic order rather than in the deploying organization (NOTE-2476). Chapter 17 takes up what this means for the rival hypothesis.

### Governed records for agents

The record holds one outside result on agent memory with evolving structure (THEORY-1771, Chapter 14) and registers MemGPT unread (LIT-3269, Deferred). Its own designs for testing governed records with agents are proposed studies, listed in §16.17. The earlier draft listed as not yet on the record: database schema evolution, provenance models, nanopublications, argument mapping, boundary objects, qualitative codebook evolution, and further work on agents with persistent memory. The drafter has not checked whether any has been registered since; none is cited here.
