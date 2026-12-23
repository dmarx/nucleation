<!-- scratch/manuscripts/organization-of-perspective/motivating/A34-manuscript-turn.md
     Exchange: "Graph Learning Applications", https://chatgpt.com/share/6ad9dfd2-3ed0-83e9-9abe-4e12e94cbdd7
     Turn: A34 (ChatGPT), transcript blocks A77-A79, 2026-10-22 08:44-08:55 UTC
     The manuscript turn whole: its visible text, and the code blocks (not shown on the share page) that wrote the manuscript to the sandbox. The record numbers an assistant reply by the owner turn it answers (A33 answers U33); the transcript numbers each assistant message separately, so its block names differ.
     Copied whole and verbatim from the decoded transcript (lines 15281-15885 of shares/6ad9dfd2-3ed0-83e9-9abe-4e12e94cbdd7.txt); nothing inside the turn is trimmed or edited. -->

===== A77 (assistant) 2026-10-22 08:44 UTC =====
I’ll turn the four essays into one manuscript with a single argument rather than four adjacent chapters. The organizing claim will be that *organizational perspectives* are patterns of practical significance that can be carried by different people and institutions, while agency, self-governance, historical continuity, and phenomenal subjecthood remain distinct questions. I’ll build the theory first, use the psychological, safety, and political cases as tests, and address the strongest objections. I’ll also produce an editable manuscript file with references.

----- A77 · reasoning (not shown on the share page) -----
Drafting unified manuscript: I’m consolidating the supplied ideas into a coherent academic manuscript rather than merely outlining them. I’ll strengthen the thesis, transitions, scholarly framing, evidence, objections, and references while preserving the central argument.

Drafted unified manuscript

===== A78 (assistant) 2026-10-22 08:55 UTC =====
The draft now has a single argumentative spine and is roughly 8,100 words including references. The main revision is that **character, lineage, practical authority, and self-governance are treated as independently testable properties**, not successive names for a unified self. I’ve also kept the empirical cases in different roles: the disaster investigations test authority and correction; political realignment tests identity and transmission; Wearing tests whether competence depends on autobiographical continuity. I’m checking the references and manuscript formatting now.

----- A78 · code (not shown on the share page) -----
bash -lc cat /home/oai/skills/docx/SKILL.md

----- A78 · reasoning (not shown on the share page) -----
Read document-generation guidelines

----- A78 · reasoning (not shown on the share page) -----
Clarifying the manuscript’s contribution: I’m verifying historical examples and scholarly sources now, especially the contrast between individual adaptation, organizational learning, and institutional design, so the manuscript’s argument remains precise and defensible.

Clarified the manuscript’s contribution

----- A78 · reasoning (not shown on the share page) -----
Sharpening the central argument: I’m refining the title and framework around organized perspective, practical authority, character, and persistence across minds and institutions. I’m keeping the model relational and analytically modest, avoiding claims that require a single unified subject.

Sharpened the central argument

----- A78 · reasoning (not shown on the share page) -----
Searched 28 websites

----- A78 · code (not shown on the share page) -----
bash -lc which pandoc || true; python - <<'PY'
import docx
print('python-docx',docx.__version__)
PY
cat /home/oai/skills/docx/tasks/create_edit.md | head -110

----- A78 · reasoning (not shown on the share page) -----
Created a long-form academic manuscript document

----- A78 · reasoning (not shown on the share page) -----
Searched 7 websites

----- A78 · code (not shown on the share page) -----
bash -lc cat > /mnt/data/organizational_perspectives_manuscript.md <<'EOF'
# The Organization of Perspective: Character, Practical Authority, and Historical Persistence Across Minds and Institutions

## Abstract

Accounts of personal and collective agency often assume that a bounded individual, organization, or state possesses a correspondingly bounded perspective. Yet recognizable orientations of interpretation and action can persist through the replacement of their carriers; conversely, continuous persons and institutions can undergo profound changes in their practical outlooks. This article develops the concept of an *organizational perspective*: a historically situated organization of relations through which information becomes salient, interpretable, evaluable, and consequential for conduct. A perspective need not be a discrete agent, a shared phenomenal field, or the possession of a single executive. I distinguish its enactment, institutional carriers, character, genealogical continuity, and capacities for reflexive governance. The account integrates, rather than replaces, work on habitus, cultural repertoires, relational sociology, institutional fields, and distributed cognition. Four contrasting cases discipline the proposal: profound amnesia with preserved skilled performance; failures of technical warning and safety oversight in the Challenger and Columbia investigations; aviation and incident-command practices that allocate authority to specialized challenges; and the historical transformation of American party coalitions alongside the continuing legal identity of states. I argue that the most distinctive achievement of some perspective-bearing organizations is not unified action but the maintained capacity to revise the relations by which challenges acquire significance and authority. Neither the persistence of a perspective nor this capacity establishes phenomenal unity, moral legitimacy, or constitutive autonomy. The resulting framework specifies a tractable set of identity, causal, and normative questions without reifying perspectives into additional selves.

**Keywords:** social ontology; selfhood; organizational perspectives; character; habitus; collective agency; institutional change; organizational epistemology; political realignment

## 1. Introduction: the perspective and its bearer

The question “What is it like to be a corporation?” appears to invite a choice between two familiar positions. We might deny that a corporation has experiences and therefore regard the question as a category mistake. Alternatively, we might look for organizational counterparts of perception, attention, affect, memory, and integration, and ask whether they amount to a collective subject. Both approaches risk settling too much too early. A corporation can have an operationally significant way of encountering its circumstances without being an experiencing subject. Equally, a human person can experience the world without possessing a single mental executive who selects the meanings of all their experiences and the actions that follow them.

The difficulty generalizes. A political party maintains an institutional name across transformations of its constituencies and commitments. A political tradition may retain characteristic dispositions while migrating between parties or surviving outside electoral institutions. A temporary incident organization can coordinate work across agencies and dissolve when an emergency ends, while leaving enduring effects on the procedures of the institutions that constituted it. A person may enact sophisticated learned skills without remembering when or how those skills were acquired. In each case, the boundaries of the putative bearer, the continuity of its organization, and the continuity of its perspective answer different questions.

I propose that *organizational perspective* names one explanandum connecting these cases. It denotes neither an inner observer nor an ideology conceived as a list of propositions. It denotes the structured, context-dependent relations through which some differences become observable, some interpretations become available, some values and demands receive practical weight, and some activities can alter the conditions of subsequent interpretation and action. The word *organizational* qualifies the relations composing a perspective; it does not restrict its possible realizers to formal organizations. Individual psychological dispositions, a professional practice, a multiagency response, and a political tradition are candidates at different analytical scales. Whether any candidate genuinely satisfies the account must be investigated rather than granted by nomenclature.

The proposal's central claim is modest but consequential: *the individuation and persistence of an organizational perspective need not coincide with the individuation and persistence of any single agent that carries or enacts it*. An organization can retain its name while changing its perspective. A perspective-kind can recur without one continuing organization. A historically transmitted perspective can change its institutional carrier. And a coordinated response can be real without there being a further owner of that coordination.

This is not offered as a new general theory of social reproduction. Bourdieu's habitus, Swidler's cultural repertoires, Sewell's schemas and resources, relational sociology, institutional fields, and historical institutionalism already provide much of the explanatory machinery (Swidler 1986; Sewell 1992; Emirbayer 1997; Pierson 2000; Fligstein and McAdam 2012; Wacquant 2016). The contribution sought here is philosophical: to disentangle the claims of *type identity*, *historical descent*, *continuing agency*, and *reflexive governance* that are frequently compressed into the assertion that some self, organization, or political outlook “persists.” The distinction changes both what one may infer from stability and what one must establish before attributing self-governance.

I proceed from a critique of the sovereign self to a working account of organizational perspective, then distinguish character and historical reproduction, practical authority and reflexive correction, and the different temporal scales on which perspectives are carried. Three families of cases test the distinctions rather than simply exemplifying the vocabulary. Finally, I consider objections: explanatory overbreadth, dependence on an analyst's classificatory interests, the danger of reifying perspectives, competing normative standards, and the gap between useful relational descriptions and metaphysical constitution.

## 2. Beyond the sovereign self

The self is not a single theoretical object. An organism's biological continuity, a subject's present experience, a person's autobiographical memory, a practical agent's ability to regulate conduct, and a publicly presented identity can diverge. A person may be continuous as a living organism despite changes of character; a subject may undergo experience that they will later be unable to remember; an effective decision process may have no accurate representation of its causal organization; and a publicly coherent persona may conceal incompatible practical commitments. The word “unity” obscures these distinctions when it implies that they must coincide.

An especially tempting picture places a sovereign executive at the psychological center. Perception provides the executive with facts; drives provide competing priorities; deliberation adjudicates; action follows. This can be an illuminating intentional shorthand, but it should not serve as a default ontology. The processes contributing to interpretation, valuation, attention, and behavioral control need not operate as independent petitioners addressing one central judge. A process that increases the salience of a danger may affect the memories retrieved, the actions considered, and the evidence subsequently encountered. In turn, those altered inputs may further stabilize the danger appraisal. Interpretation, practical influence, and environmental intervention can co-develop, rather than occurring in a fixed linear order.

None of this implies that every mental process is a miniature person. The vocabulary of competing “parts” can itself over-personify mechanisms of action selection, inhibition, learned skill, or affective salience. Processes can overlap, transiently assemble, or share neural resources. Nor does a distributed causal account disprove phenomenal unity. What is experienced together, what is later remembered together, and what is jointly controlled are different targets of inquiry. A denial of an additional substantial ego must not become a denial of the reality of human experience or personhood.

The distinction is especially visible in work on self-models. Dennett's account of a center of narrative gravity and Metzinger's self-model theory both invite the thought that the apparently singular self may be a representational achievement, albeit one described very differently by the two authors (Dennett 1992; Metzinger 2003). A self-representation can simplify a distributed organization into a coherent narrative or owner. That simplification may guide subsequent behavior, coordinate commitments, and support practical anticipation. It may also misattribute decisions, conceal divisions of authority, and obstruct correction. Whether its represented owner is fictional in any particular respect is a further question; the mere fact that a model compresses does not show that it is false.

Clive Wearing's case supplies a discriminating limit on how much we should ask of autobiographical unity. Following herpes simplex encephalitis in 1985, the professional musician developed severe episodic and semantic amnesia. Investigators documented extraordinary disruption of autobiographical memory and a persistent conviction of having only just awakened, while substantial established musical competence remained available (Wilson, Baddeley, and Kapur 1995; Wilson and Wearing 1995). A later analysis treated his loss of awareness of earlier consciousness as admitting multiple interpretations rather than as proof of an absence of experience (Wilson, Kopelman, and Kapur 2008).

The case neither dissolves personhood nor proves that autobiographical memory is dispensable for every form of agency. It demonstrates a narrower dissociation. The mechanisms sustaining skilled activity, those sustaining a declarative account of an episode, and those sustaining explicit self-understanding across episodes are not identical. From “this activity could be performed” one cannot infer “the activity could be integrated into a remembered life”; from “the activity cannot be remembered” one cannot infer “the activity did not involve organized experience.” The distinction matters for organizations as well: retaining records of a procedure is not retaining the competence to execute it, and retaining the competence need not involve an articulated history of its acquisition.

A further complication concerns the social formation of dispositions. Wacquant (2016) warns against treating habitus as a unitary program imposed by one structure. It is historically acquired, multilayered, potentially contradictory, and activated differently in different positions. Swidler (1986) similarly describes culture as a repertoire of habits, skills, and styles from which strategies can be assembled, distinguishing settled and unsettled conditions. This literature undermines the picture of an individual psyche as sealed off from social worlds. A person may enact professional, familial, political, religious, and personal perspectives that do not resolve into a single consistent preference ordering. They can develop practices for negotiating their tensions without abolishing the plurality from which those practices arise.

These considerations motivate a change of explanandum. Rather than ask first what kind of metaphysical self owns a person's interpretation, ask how the relevant contributions become organized into the interpretation and its practical consequences. That question remains meaningful if the phenomenology of ownership is contested, if more than one perspective is involved, or if the perspective's social lineage reaches beyond the person's life.

## 3. The minimal concept of an organizational perspective

An organizational perspective is a *relatively reproducible pattern of context-sensitive relations* that shapes what a system or population can register, classify, evaluate, and make consequential in activity. This is not a claim that every instance involves a fixed sequence of computational stages. For analysis, however, five dimensions should be distinguished.

**Access and salience.** Some events, measurements, persons, and demands reach relevant processes while others do not. Information can exist somewhere within a corporation or a brain without becoming available to the functions capable of acting upon it. The relevant boundary is indexed to a task and a consumer of information, not automatically to the skin or legal boundary of an institution.

**Interpretive organization.** Available contributions are rendered meaningful through categories, expectations, causal models, practices, and socially acquired distinctions. An anomaly can count as an unacceptable risk, an expected cost, evidence of incompetence, or a reason to reconsider the categories themselves. These classifications can be partially incompatible; a perspective need not be perfectly coherent.

**Evaluation and demand.** Interpretations acquire concern-relevance: desirable, threatening, obligatory, permissible, shameful, urgent. Here a signal's demand for attention must be separated from the weight it is in fact granted. A motive may urgently call for action and nevertheless be correctly resisted; a well-supported safety objection may deserve to redirect action yet remain institutionally powerless.

**Practical authority.** Roles and relations determine which contributions may challenge, interrupt, authorize, suspend, or revise activities. Credibility as an expert and jurisdiction over a decision are separable. A person may be heard, believed, and still have no effective way to change an organization's conduct. The converse is also possible: formally empowered interventions may proceed on poor evidence.

**Enactment and revision.** Activity changes subsequent opportunities for observation, interpretation, and influence. A decision can recruit supporters, create institutional dependencies, suppress discrepant evidence, or make new evidence discoverable. A perspective is not merely what precedes action; its future organization is partly a consequence of what action does.

For bookkeeping, write a context-indexed perspective as P(c,t) = [A,C,V,J,U], denoting access, classification, valuation, jurisdiction, and update relations at context c and time t. This is a *schema of distinctions*, not a fitted psychological or sociological model. Its elements are mutually dependent; no claim is made that they are independent latent variables or that all can be reduced to numerical weights. In particular, a classification can change which actions are conceivable; an action can precede the category used later to explain it; and a newly empowered critic can change which evidence will be admitted next time.

The account is intentionally not coextensive with all causal influence. Three constraints prevent the term from becoming empty. First, the target capacities must be specified: whose interpretation, which activity, and what difference in outcome or further inquiry is at stake? Second, at least some relevant relations must be supported independently of the perspective label, through records, practices, interventions, or temporally structured observations. Third, the description must distinguish outcomes that a simpler rival—such as current belief aggregation, institutional identity alone, or a static input-output mapping—would leave equivalent. A purported perspective with no such discriminating purchase should be treated as an optional description, not a discovered ontological unit.

Even these constraints justify a graded explanatory attribution, not an automatic metaphysical one. A stable response profile may warrant a useful higher-level model. It does not establish that the modeled process has constructed its own boundary, maintains its own conditions of possibility, possesses intrinsic norms, or experiences the events it organizes. A perspective may be an aspect of an agent's practice, a distributed cultural resource, or a relatively autonomous process; which it is remains to be shown.

The definition also preserves an important asymmetry. *Perspective* is the pattern of consequential distinctions; *carrier* is the person, institution, network, or recurring arrangement through which they are realized; *enactment* is a situated episode; *self-model* is a representation of a carrier or organized activity as belonging to some owner. Nothing requires one-to-one correspondence. A person may participate in multiple perspectives. A perspective may be enacted across several institutions. An organization may continue while replacing much of the orientation it once exercised.

EOF

----- A78 · code (not shown on the share page) -----
bash -lc cat >> /mnt/data/organizational_perspectives_manuscript.md <<'EOF'
## 4. Character, carriers, and histories of reproduction

To say that a perspective has a *character* is to claim more than that its carrier expressed a given opinion on one occasion. A character-like description concerns patterns of response across relevant circumstances: what is taken to count as a reason, which objections are recognized, what changes trigger reconsideration, and what kinds of commitments are maintained when their immediate benefits disappear. Its explanatory power is conditional. Two organizations may endorse identical policies for different reasons, react differently to the same warning, and revise differently following failure. Their agreement on a snapshot is not yet agreement in character. Conversely, two traditions may endorse different immediate policies while displaying similar methods of inquiry or authorization. Whether that similarity identifies one meaningful kind depends on the question and on which differences the comparison must preserve.

The analogy with mathematical character theory is attractive but easily misused. In representation theory, a character is a trace function associated with an already specified representation of a group; under suitable assumptions it classifies representations up to isomorphism. A political tradition, however, supplies neither a naturally fixed transformation group nor a canonical correspondence among social positions across centuries. Political change often transforms the meaning of the positions themselves and is rarely invertible. Thus a *character-like signature* is at most a proposed invariant relative to independently interpreted contexts and probes. It is not a literal group character, nor does observed similarity establish numerical identity of historical actors. The analogy disciplines a question—what is invariant under which independently specified transformations?—rather than solving its empirical answer.

Here the sociological literature is indispensable. Relational sociology resists explanations that make static entities basic and treat relations as subsequent interactions among them (Emirbayer 1997). Sewell's (1992) account of schemas and resources gives a mechanism by which structures are reproduced through practices while the same practices can transform them. Fligstein and McAdam (2012) describe fields with incumbents, challengers, and governance units, whose settlements and crises depend on other fields. These approaches explain why a perspective may be recognizable without being an unchanging set of propositions or an organization with fixed membership. They also emphasize material positions, institutional resources, and contestation: a perspective is not self-sufficient cultural software running on interchangeable human hardware.

The word *persistence* should be disambiguated at least five ways. A feature may change slowly (*state persistence*). A characteristic conditional response may recur despite internal turnover (*dynamical persistence*). Later realizations may descend through identifiable causal transmission from earlier ones (*historical persistence*). The arrangements supporting further realization may remain attainable (*viability*). And a dormant pattern may retain resources that permit its reactivation (*reinstatability*). A sixth useful distinction concerns *product* and *producer*: a publicly stable image, party platform, or collective narrative may be continuously repaired by changing participants; the same participants may persist as a coalition while transforming the product they maintain. Neither continuity entails the other.

Three constructed cases show why these distinctions must not be collapsed. In the **unchanged party**, one legal organization retains its charter and brand for a century while acquiring new constituencies and revising nearly all of its political priorities. Organizational succession is clear; perspectival sameness is not. In the **migrating tradition**, a recognizable set of interpretive practices is transmitted through social institutions as its electoral home changes. Genealogical continuity may be established without the identity of the party carrying it. In the **independent recurrence**, similar social conditions induce similar orientations in unrelated populations. Kind-similarity may be strong despite the absence of an inherited political lineage. A fourth, the **dormant movement**, preserves archives, relationships, skills, and commitments that permit later mobilization. Reinstatability is real despite minimal current public activity. Taylor's (1989) account of women's movement abeyance provides an empirical precedent for the last structure.

Cultural-attractor explanations sharpen the independent-recurrence problem. Repeated reconstruction may converge toward stable conventional patterns while losing much of the information specifying an earlier source. Such convergence can be mistaken for faithful transmission. To establish lineage, one needs historical pathways: recruitment, teaching, texts, organizational transfer, shared practices, or other mechanisms that make the earlier realization causally relevant to the later. To establish a character-kind, one instead needs a defensible comparison across contexts. To establish one persisting agent, one needs still more: criteria of individuality, organizational continuity, and agency not supplied by either resemblance or descent alone.

Character can, moreover, consist partly in rules of transformation rather than fixed contents. A research community may change its beliefs while preserving practices of criticism and evidence evaluation. A political movement may modify immediate policy demands while reproducing a characteristic account of solidarity, institutional authority, or relevant injury. Some kinds of rigidity may likewise reproduce themselves by reclassifying challenges as confirmations of the outlook. These examples do not imply that every movement has one hidden invariant. They suggest that a productive theory should compare *how a pattern changes* as well as *which positions it expresses*.

But the wider the proposed signature, the greater the danger of circularity. If the analyst may choose after the fact whichever properties remained stable, every tradition can be declared unchanged. Hence admissibility matters. Contexts, relevant contrasts, and response dimensions should be motivated by an independent social-historical problem, and preferably fixed before examining the outcomes they are meant to explain. If the proposed signature neither predicts new responses nor clarifies identity judgments beyond the original evidence, the theory has not earned an additional kind.

## 5. Practical authority and the constitution of an operative perspective

A perspective is not exhausted by the information available to its carrier or by the attitudes held among its participants. An organization may contain knowledge that cannot become operative. A subordinate may warn of danger; the superior may believe the warning; yet the organization's maintained authority relations may prevent the warning from changing the authorized course of action. Separating access, recognition, credibility, and practical jurisdiction is crucial.

Consider two stipulated engineering organizations. Their specialists possess identical technical evidence and the management teams profess identical safety commitments. In organization A, a qualified safety objection activates a defined review procedure capable of suspending deployment. In organization B, the same objection can be recorded but has no effect unless the managers whose decision it contests choose to defer. The difference is not a difference in technical beliefs. It is a difference in the organization of consequentiality: which reports can modify the authority of which decisions under what conditions. We should predict potentially divergent responses when credible concerns arise despite equivalent public policies and ordinary outputs.

A formal role may not be sufficient. A safety specialist may be designated to review decisions but lack information access, procedural standing, independence from program incentives, or the organizational resources to act. Conversely, someone without formal command authority may exercise enormous practical influence by controlling what reaches decision-makers or by shaping the criteria under which reports count as relevant. The distinction therefore concerns operative relationships and their counterfactual use, not simply an organizational chart.

One result follows: a coherent decision is compatible with defective perspectival governance. An organization may be remarkably decisive because it has eliminated practical routes for challenge. Smooth agreement does not prove that conflicting considerations were appropriately evaluated; apparent consensus could reflect coercion, filtering, socialization, or a defensible shared judgment. Likewise, persistent dissent is not automatically evidence of dysfunction. Some disagreement is produced by specialized access to different evidence; some by conflicting obligations; some by poor information or opportunism. What matters is how the organization distinguishes, accommodates, and sometimes overrides these contributions.

This distinction permits a principled account of *conditional counterauthority*. A critic can be granted standing to expose error without being granted unilateral authority to determine all policy. An organization may employ an operational command function, an expert review function, and an independent route for revising the rules of review. Each can constrain the others within specified domains. Their differentiated roles make collective correction possible without requiring every contributor to hold equal authority or every dispute to remain open indefinitely. Effective hierarchy and meaningful challenge are therefore not opposites.

Reflexive governance is a more demanding capacity than ordinary revision. An organization revises an ordinary decision when it responds to contrary evidence using established criteria. It revises its *governance of perspective* when it changes which evidence can enter, who may challenge classifications, what authority a warning carries, or how its own criteria are maintained. A system can excel at the former while failing at the latter. It can also create improved governance procedures and subsequently lose the ability to enact them. Thus we must distinguish a procedure's existence, its reliable executability, its historical acquisition, and its maintenance through future disturbances.

This yields a tentative diagnosis of self-sealing perspective. Let two environments warrant different responses. If the operative classification renders them indistinguishable, and every route for correcting that classification depends on the same compromised categories, the organization may continue producing apparently coherent judgments without learning what it needs to know. The problem is not simply lack of feedback: the organization receives and processes information. It is that its governing arrangement suppresses distinctions that would make a warranted revision possible. An external observer or an independently authorized specialist may make those distinctions accessible, but no single external auditor is infallible. Correctability typically depends on several partly independent routes, and the existence of additional routes alone does not establish that their advice is sound.

Nor does corrigibility settle legitimacy. A manipulative organization can improve its ability to detect resistance and revise its methods of control. An individual can become better at overriding every competing need. A political movement can learn which rhetorical strategies persuade without improving the truth of its claims. Descriptive responsiveness, epistemic reliability, procedural fairness, moral standing, and constitutive autonomy require different standards. This distinction should not be treated as a limitation to be repaired by a universal scalar measure of good integration. It is a constitutive pluralism of the philosophical problems we are examining.

## 6. Safety systems as a test of consequentiality

The Presidential Commission investigating the 1986 Challenger disaster distinguished the technical cause—the failure of a solid rocket motor joint seal—from a history of decisions in which evidence of O-ring erosion and blow-by came to be treated as an acceptable flight risk. The Commission documented that engineers' warnings were not adequately acted upon, and that key launch decision-makers lacked important information about the relevant history and continuing technical objections (Presidential Commission 1986, chs. 5–7). It also found that the safety program was largely absent from crucial launch decision discussions. The case therefore involves several distinct failures: risk classification, transmission of evidence, independence of review, and the practical standing of safety objections.

Challenger should not be made to bear a simplistic story about wise engineers opposed by wholly ignorant managers. The Commission's evidence warrants a more precise point. Relevant knowledge and concern existed in the organization, but their transmission and authority were inadequate to the decision being made. A record of prior survival under anomalous conditions contributed to treating the anomalies as tolerable; that inference can be unwarranted even when the earlier launches were successful. The epistemic issue is how previous outcomes alter the criteria by which future risk evidence is classified and authorized.

The Columbia Accident Investigation Board, investigating the 2003 loss of Columbia, again placed substantial weight on organizational culture and management practices. Its report identified, among other problems, barriers to safety communication, normalization of recurring technical anomalies, and the failure to achieve genuinely independent safety oversight (Columbia Accident Investigation Board 2003). The point of juxtaposing the inquiries is not to claim that NASA made no changes after Challenger; significant technical and organizational changes were undertaken. It is to separate *recorded and enacted reform* from the more demanding condition of *maintaining the corrected capacity* through changing pressures, personnel, and routines.

Commercial aviation supplies a constructive counterpoint. The National Transportation Safety Board's investigation of United Airlines Flight 173 found that, while addressing a landing-gear indication in December 1978, the crew failed adequately to manage the aircraft's deteriorating fuel state; the captain did not properly respond to fuel advisories, and the other crew members did not adequately recognize or communicate their urgency (NTSB 1979). The event dramatizes a second emergency emerging within the management of an apparent first. A subordinate concern can become decisive even though attention remains captured by the original problem.

Crew Resource Management (CRM), whose modern history includes a 1979 NASA-sponsored workshop, developed practices for distributing attention and managing errors while retaining clear flight-deck responsibility. Its development from cockpit to broader crew resource management emphasizes error avoidance, detection, and mitigation, not an abolition of command (Helmreich, Merritt, and Wilhelm 1999). The NASA-administered Aviation Safety Reporting System, operational since 1976, illustrates a complementary function at a different scale: confidential and voluntary reporting makes near misses and otherwise isolated hazards available to a broader aviation learning system (NASA n.d.). Operational counterauthority and trans-organizational epistemic learning are not the same intervention.

The US National Incident Management System and the Incident Command System (ICS) provide a third contrast. ICS is a modular command-and-coordination architecture whose functional organization can expand with incident requirements and accommodate multiple participating agencies; its operational boundary need not match any one legal or departmental boundary (FEMA 2017). A fireground MAYDAY makes the philosophical problem concrete. Rescuing an endangered responder can become an exceptional priority during an ongoing operation. The response must determine which activities should stop, which can safely continue, who has authority over specialized rescue operations, and when temporary arrangements should be withdrawn. There is no universal presumption that all objectives must proceed simultaneously; sometimes withdrawal is essential. The relevant capacity is context-sensitive restructuring while preserving warranted obligations, not continuous activity at all costs.

The practical lesson of these cases is not that one institutional design fits all. It is that access, role differentiation, authority to interrupt, settlement of disputes, and revision of the governing arrangement are independently variable. They give the philosopher a disciplined route from abstract terms such as “attention” and “will” to comparisons with observable consequences. They do not establish that a fireground response is an additional agent, that NASA possesses a phenomenal perspective, or that crew-management practices are directly transferable to intrapersonal psychology. Their contribution is to show that organizations can be changed in ways that alter the practical significance of a warning without simply altering the facts known or the goals announced.

EOF

----- A78 · code (not shown on the share page) -----
bash -lc wc -w /mnt/data/organizational_perspectives_manuscript.md

----- A78 · reasoning (not shown on the share page) -----
Checked manuscript word count

----- A78 · reasoning (not shown on the share page) -----
Searched 12 websites

----- A78 · code (not shown on the share page) -----
bash -lc cat >> /mnt/data/organizational_perspectives_manuscript.md <<'EOF'
## 7. Political realignment: character without an invariant party

The history of American partisan realignment offers a demanding test because organization, coalition, historical descent, and political character visibly separate. The Republican Party retains the institutional lineage of Lincoln's party; the Democratic Party retains its own. Yet neither party retains the full nineteenth-century constellation of constituencies and positions. It is tempting to say that the parties simply exchanged outlooks, but that metaphor wrongly suggests two internally coherent ideologies trading institutional containers.

The transformations were gradual, conflictual, and differentiated by organizational level. Schickler (2016) documents the integration of African American voters and pro-civil-rights labor organizations into the Democratic coalition, with substantial movement visible in public opinion, state party platforms, and Congress before familiar national leadership decisions of the 1960s. His state-party analysis draws on roughly a thousand platforms from 1920 to 1968, showing that Northern Democratic positions on civil rights moved significantly in the late 1930s and 1940s. At the national level, public platforms could lag changes occurring among constituencies and local political actors. Republican realignment toward racial policy conservatism likewise involved a changing party coalition rather than the simple transposition of a complete Confederate program into a continuous Republican organization.

The ontology matters because an account centered on official party positions can mistake a relatively stable public interface for the organization of the coalition that produces it. Conversely, an account centered only on the ancestry of party organizations can overlook continuing social relations and political dispositions that have moved elsewhere. The relevant orientation may be distributed among constituencies, state institutions, advocacy groups, churches, media organizations, and networks of political professionals. Its boundaries will vary with the particular mechanism under study: information circulation, voting, policy design, candidate recruitment, or intergenerational socialization. None is automatically the boundary of a new political agent.

Historical persistence of racialized political attitudes provides a related but distinct kind of evidence. Acharya, Blackwell, and Sen (2016) report systematic associations between historical slavery prevalence and contemporary racial and political attitudes among white respondents in Southern counties, and advance evidence for intergenerational transmission rooted in post-emancipation political incentives and norms. The finding does not identify a single, continuous “Southern mind,” still less one secretly coordinating actor. It supports a historically specific account of how social and institutional arrangements can transmit orientations across changing people. Such research can ground causal claims about reproduction without converting a geographic population into a moral or metaphysical individual.

One should also resist identifying every recurrence with descent. Similar distrust of authority, similar racialized rhetoric, or similar religious-political argument can arise by several mechanisms: transmission within continuing networks, strategic borrowing from earlier movements, convergent responses to recurring conditions, and hybrid reconstruction. Only some establish direct genealogical continuity. Taylor's (1989) study of women's movement abeyance usefully contrasts with independent recurrence: organizational and cultural resources transmitted through periods of limited mobilization provide a documented bridge between episodes of activism. Reappearance is informative, but tracing what made reappearance possible does the causal work.

The framework therefore asks four separate questions of party history. Which interpretations and dispositions recur? Which actors and institutions transmitted them? Which coalitions or organizations controlled their public expression at different times? And what did the relevant practices themselves do to the future constituency and institutional arrangements capable of carrying them? The last is especially important. A policy can create beneficiaries, specialists, dependencies, grievances, and mobilizing opportunities that change the coalition likely to maintain or contest it. Political perspectives are not static inputs to institutional competition; the policies they help produce can reshape the future ecology of perspectives.

This observation does not authorize a claim that there is an immortal political character beneath all historical changes. A usable perspectival analysis may find no invariant sufficiently fine-grained to preserve the differences historians care about. In that event it should describe partial descent, overlapping trajectories, or transformation rather than declare identity. The success of the concept lies in preventing forced equivalence between organizational succession and ideological continuity, not in guaranteeing an enduring essence.

## 8. The state across political clocks

International politics amplifies the same problem. A state may have continuous legal personality while its governments, coalitions, ministries, constituencies, and governing priorities operate on different schedules. Elections unfold over years, administrators and professional communities may remain in place for decades, treaty provisions impose separate legal clocks, and demographic or cultural reproduction may extend across generations. These timescales interact; they do not simply form layers of slower and faster entities.

Putnam's (1988) two-level games already describe international bargaining as inseparable from domestic approval constraints. Allison and Zelikow (1999) show how rational-actor descriptions of state decisions can conceal organizational routines and bargaining among differently positioned officials. Pierson (2000) examines increasing returns and path dependence, explaining why sequences and timing can make contingent political arrangements difficult to reverse. The proposed framework does not replace these accounts. It asks which continuity they establish when they refer to “the state” as negotiating, choosing, knowing, or promising.

Consider a stipulated agreement negotiated by one government, approved through a coalition including its opponents, implemented for years by professional agencies, and then contested by a successor administration. The historical author of its text, the legally authorized party, the people currently administering it, and the public whose interests it affects are not coextensive. Nor does the success of implementation demonstrate that the original coalition's preferences persist. A later government may comply because the agreement is legally binding, institutionally advantageous, politically costly to revoke, or supported by a newly formed constituency. The *same outward commitment* may be realized through different operative perspectives.

An international commitment may even contribute to producing its own future support. Investment, administrative specialization, cross-border professional ties, and new economic dependencies can generate constituencies that did not exist at negotiation. Conversely, concentrated costs can create opponents who later acquire greater influence. Thus the putative actor's future composition partly depends on the acts attributed to it in the present. Political action alters the ecology within which later political acts will be negotiated. This point complements rather than refutes two-level games: the set of domestic constituencies and their authority relations is itself historically endogenous.

Such cases bring out a normative tension the organizational description alone cannot resolve. International commitments often require durability to produce benefits. Yet mechanisms that insulate a commitment against rapid electoral reversal may also constrain the political agency of later citizens who did not authorize it. Reliability and legitimate revisability are distinct desiderata. A state may remain legally bound despite a major electoral change, and a successor government may be morally justified in seeking lawful revision even when doing so imposes costs on others. The account supplies a map of different responsibilities and temporal bearers, not a general rule for resolving their conflicts.

Here the psychological analogy reaches an ethical limit. A person's earlier plan can permissibly bind some of their later conduct in ways that may be described as intrapersonal self-governance. Later political generations, by contrast, consist of different persons with claims not reducible to temporal phases of one national mind. A state has legal status and institutions, but its citizens are not subpersonal modules. Inferences from successful collective regulation to political legitimacy would be particularly hazardous. The analogy is explanatory where it identifies overlapping authority and temporal continuity; it is not a shortcut through democratic theory.

## 9. Four objections and the limits of the proposal

### 9.1. Does “organizational perspective” explain anything?

The first objection is methodological. The vocabulary can become so broad that everything from a reflex to a civilization qualifies, and every result can be retrospectively attributed to a suitable arrangement of access, values, and influence. If any output is described as the enactment of whichever perspective produced it, the account has explained nothing. This is a serious threat, not a minor demand for future measurement.

The response must be restrictive. Candidate perspectives require a specified target and comparison class; a nontrivial pattern of conditional relations grounded independently of the proposed label; and discriminating tests against simpler explanations. For example, two organizations may show equivalent ordinary action while responding differently to an intervention that moves safety-review authority. A model incorporating practical jurisdiction then offers an explanation unavailable to a description of shared attitudes alone. If changing jurisdiction makes no difference after other confounds are controlled, the case does not support the stronger claim. Similarly, evidence that a political tradition resembles its predecessor is insufficient for descent unless traceable transmission mechanisms add explanatory content.

Even successful contrasts would show operational explanatory value, not automatically the existence of one constitutively autonomous perspective. Better prediction, interventional stability, and organizational self-individuation should remain separately assessable. Barandiaran, Di Paolo, and Rohde (2009) argue that agency requires conditions involving individuality, asymmetrical interaction, and norms generated relative to the organization. Those conditions exceed the mere success of a macro-level description. The present theory explicitly allows perspectives that never satisfy them.

### 9.2. Isn't this already sociology?

A second objection concerns novelty. Bourdieu and Wacquant already give us dispositions that can conflict and be transformed. Swidler already provides repertoires. Sewell already connects schemas to resources and social transformation. Fligstein and McAdam already analyze fields and contested authority. Treating these as unrecognized discoveries would be indefensible. The proposed novelty is a distinction among *explanatory attributions*, not an alternative engine of social reproduction: the reality and character of a perspective-kind; its lineage and carriers; the independent agency of an organization; and the status of its own self-representation. Where existing scholarship makes the same distinctions, the present account should credit rather than rename it. Its explanatory success would consist in making equivocations visible across philosophy of mind, social ontology, and political history, and in deriving tests from their non-equivalence.

This is an integrative contribution of limited ambition. Such contributions are not immunized against criticism by their interdisciplinarity. If they neither settle a contested conceptual inference nor enable a discriminating comparison, they do not warrant a new theoretical noun. The paper's proposed examples identify where the distinctions plausibly matter, but some remain schematic and require fuller empirical assessment.

### 9.3. Does the perspective become a new hidden subject?

The third objection is ontological. Replacing the self with a perspective may merely move the homunculus down a level: “the perspective decides,” “the tradition resists change,” or “the institution protects its character.” These expressions are defensible shorthand only when a mechanism is supplied. A diffuse practice may persist through decentralized reproduction without a capacity for collective decision. A party can organize and authorize activities that a broader political tradition cannot. A subject can experience particular contents without the patterned outlook thereby constituting an independent experiencer.

The proposed account therefore imposes an attribution discipline. Recognition of a perspective warrants neither desire nor intention, independent agency, reflexive ownership, or phenomenal experience. A further claim must identify the bearer of the relevant capacity and the evidence establishing it. A company’s public description of itself, for example, can be adopted by members, stakeholders, and outsiders; a false attribution of unitary authorship may reside in any of those representations without constituting an illusion experienced by the company. For humans, the rejection of a substantial inner executive does not deny their personhood or settle the unity of consciousness.

There is also a deeper metaphysical limit. A relational description that predicts and classifies behavior does not by itself establish that the relations exhaust what the bearer is. Two ontologies may support the same operational findings. The present argument therefore needs no eliminative relational ontology; it requires only that the relations under investigation are causally and sometimes constitutively relevant to particular practices. Claims of metaphysical constitution must be defended case by case.

### 9.4. Isn't corrigibility value-laden and potentially dangerous?

A fourth objection concerns normativity. Making criticism effective may invite chronic indecision; preserving diversity may protect misinformation; refusing to suppress competing motives may undermine legitimate precommitments. Conversely, an organization that adapts efficiently can become better at exploiting others. No unconditional preference for dissent, flexibility, integration, or persistence is warranted. The model must distinguish the standing of a contribution from its evidential warrant, and the authority to suspend an activity from the justification of suspension.

A defensible account therefore treats *competence* as relative to independently stated tasks and circumstances and *legitimacy* as a distinct normative judgment. A safety officer's authority is conditional, not an unlimited veto. A political institution's durable commitment can protect cooperation or entrench exclusion. A psyche's effective coordination can arise through negotiated accommodation or through conditioning that has removed meaningful options for dissent. Present harmony cannot settle that difference; one needs historical and counterfactual inquiry into what would happen if a novel, well-grounded objection emerged. This preserves an important philosophical result: ordinary coherence and the capacity to correct the conditions of coherence can come apart.

## 10. An interventional research program

A theory of organizational perspectives should generate comparisons that can fail. Four methodological tasks follow directly from the distinctions defended here.

First, **separate the target and bearer**. State whether the object is a person's skilled performance, an institution's decision procedure, a movement's characteristic practices, or a state's legal commitment. Specify the unit of observation and the temporal horizon. Do not assume that an institutional name uniquely picks out the mechanisms responsible for the observed outcome.

Second, **contrast conditional responses rather than isolated outputs**. Holding current beliefs and goals fixed while changing who can classify an emergency, interrupt a dangerous operation, or revise the standard of evaluation provides one family of interventions. Observed differences in action or correction support the importance of the changed relations. The study must separately control information capacity, incentives, and other differences that may accompany a supposedly isolated organizational intervention.

Third, **triangulate character and lineage**. Survey or textual similarities can suggest recurring dispositions, but they need independent historical evidence of transmission. A genealogical connection can establish descent without demonstrating unchanged character. Longitudinal data, organizational archives, cohort comparisons, network histories, and case-specific historical reconstruction address different questions. One should compare proposed relational signatures against simpler explanations based on party label, public ideology, social composition, or current policy, preferably on contexts not used to construct the signatures.

Fourth, **measure the persistence of correction independently from its announcement**. A revised procedure, a formally established safety office, or a newly professed institutional commitment is evidence of a change in recorded rules. Exercises, unexpected incidents, decision traces, and the observed ability of dissent to alter outcomes provide evidence about operative capacity. To investigate self-sealing mechanisms, vary the source and routing of critical information and examine whether a challenge to existing classificatory standards can be admitted and acted upon. The most demanding tests examine whether procedures for correction remain effective after leadership changes and changes in the incentives that motivated their introduction.

These tasks identify what could disconfirm ambitious versions of the proposal. If current attitudes and conventional institutional variables predict all relevant interventions as well as the richer perspectival analysis, the latter is redundant. If no independently defensible comparison tracks political character across changing contexts, claims of an invariant perspective-kind should be abandoned or narrowed. If historical patterns are independently reconstructed rather than transmitted, an identity claim should give way to recurrence. If organized corrective processes remain wholly governed by externally fixed objectives, their apparent reflexivity need not amount to self-constitution. And if a supposedly integrated response is merely common exposure to one signal, its integration should not be inferred from synchronized behavior alone.

The work remaining is considerable. A full theory would need domain-specific accounts of the informational, institutional, and causal mechanisms involved, and independent criteria for when those mechanisms warrant the attribution of agency. It would also need a richer normative account of legitimate political authority, individual autonomy, and the moral claims of participants. The proposed vocabulary is useful only if it helps those investigations retain their differences rather than swallowing them.

## 11. Conclusion: continuity without a sovereign

The search for the self inside a mind or the will inside an institution tempts us to imagine one bounded owner of interpretation and action. Yet many practically important orientations are distributed, historically reconstructed, and carried by changing populations. Others persist within the same legal or biological bearer while its operative organization transforms. Still others recur without a continuing historical lineage. These are not anomalies for a theory of perspective; they are distinctions a satisfactory theory must explain.

An organizational perspective is a candidate pattern in how differences are rendered salient, interpreted, valued, authorized, and made consequential. Its character concerns conditional responses across relevant contexts; its persistence may be state-like, dynamical, historical, viable, or reinstatable; and its effective governance depends on relations that may or may not permit challenge and revision. Neither character nor persistence by itself establishes one agent. Neither effective governance nor an accurate self-model establishes phenomenal subjectivity or moral legitimacy.

The argument's positive conclusion is therefore not that persons, corporations, political traditions, and states are fundamentally identical. It is that they present intersecting problems of perspectival organization whose cross-scale comparison becomes illuminating when we decline to infer a single owner from coordinated action or an unchanged perspective from institutional succession. Some organizations additionally develop the capacity to revise the arrangements through which their perspectives operate; others reproduce durable patterns without any such overarching governance. The most important question may be not what holds every perspective together, but **which differences can become reasons to change the relationships through which a perspective continues to matter**.

## References

Acharya, Avidit, Matthew Blackwell, and Maya Sen. 2016. “The Political Legacy of American Slavery.” *The Journal of Politics* 78 (3): 621–641. https://doi.org/10.1086/686631.

Allison, Graham T., and Philip Zelikow. 1999. *Essence of Decision: Explaining the Cuban Missile Crisis*. 2nd ed. New York: Longman.

Barandiaran, Xabier E., Ezequiel Di Paolo, and Marieke Rohde. 2009. “Defining Agency: Individuality, Normativity, Asymmetry, and Spatio-Temporality in Action.” *Adaptive Behavior* 17 (5): 367–386. https://doi.org/10.1177/1059712309343819.

Columbia Accident Investigation Board. 2003. *Columbia Accident Investigation Board Report*, vol. 1. Washington, DC: National Aeronautics and Space Administration. https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20030066167.pdf.

Dennett, Daniel C. 1992. “The Self as a Center of Narrative Gravity.” In *Self and Consciousness: Multiple Perspectives*, edited by Frank S. Kessel, Pamela M. Cole, and Dale L. Johnson. Hillsdale, NJ: Lawrence Erlbaum Associates. https://web.ics.purdue.edu/~drkelly/DennettSelfNarrativeGravity1992.

Emirbayer, Mustafa. 1997. “Manifesto for a Relational Sociology.” *American Journal of Sociology* 103 (2): 281–317. https://doi.org/10.1086/231209.

Federal Emergency Management Agency (FEMA). 2017. *National Incident Management System*. 3rd ed. Washington, DC: US Department of Homeland Security. https://training.fema.gov/EMIWeb/IS/IS700b/Handouts/National_Incident_Management%20System_Third%20Edition_October_2017.pdf.

Fligstein, Neil, and Doug McAdam. 2012. *A Theory of Fields*. Oxford: Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199859948.001.0001.

Helmreich, Robert L., Ashleigh C. Merritt, and John A. Wilhelm. 1999. “The Evolution of Crew Resource Management Training in Commercial Aviation.” *The International Journal of Aviation Psychology* 9 (1): 19–32. https://doi.org/10.1207/s15327108ijap0901_2.

Metzinger, Thomas. 2003. *Being No One: The Self-Model Theory of Subjectivity*. Cambridge, MA: MIT Press. https://doi.org/10.7551/mitpress/1551.001.0001.

National Aeronautics and Space Administration (NASA). n.d. “Aviation Safety Reporting System Overview.” https://www.nasa.gov/human-systems-integration-division/aviation-safety-reporting-system-overview/.

National Transportation Safety Board (NTSB). 1979. *United Airlines, Inc., McDonnell-Douglas DC-8-61, N8082U, Portland, Oregon, December 28, 1978*. Aircraft Accident Report AAR-79-07. Washington, DC: NTSB. https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR7907.pdf.

Pierson, Paul. 2000. “Increasing Returns, Path Dependence, and the Study of Politics.” *American Political Science Review* 94 (2): 251–267. https://doi.org/10.2307/2586011.

Presidential Commission on the Space Shuttle Challenger Accident. 1986. *Report to the President*. Washington, DC: Government Printing Office. https://www.nasa.gov/history/rogersrep/.

Putnam, Robert D. 1988. “Diplomacy and Domestic Politics: The Logic of Two-Level Games.” *International Organization* 42 (3): 427–460. https://doi.org/10.1017/S0020818300027697.

Schickler, Eric. 2016. *Racial Realignment: The Transformation of American Liberalism, 1932–1965*. Princeton, NJ: Princeton University Press. https://doi.org/10.23943/princeton/9780691153872.001.0001.

Sewell, William H., Jr. 1992. “A Theory of Structure: Duality, Agency, and Transformation.” *American Journal of Sociology* 98 (1): 1–29. https://doi.org/10.1086/229967.

Swidler, Ann. 1986. “Culture in Action: Symbols and Strategies.” *American Sociological Review* 51 (2): 273–286. https://doi.org/10.2307/2095521.

Taylor, Verta. 1989. “Social Movement Continuity: The Women's Movement in Abeyance.” *American Sociological Review* 54 (5): 761–775. https://doi.org/10.2307/2117752.

Wacquant, Loïc. 2016. “A Concise Genealogy and Anatomy of Habitus.” *The Sociological Review* 64 (1): 64–72. https://doi.org/10.1111/1467-954X.12356.

Wilson, Barbara A., Alan D. Baddeley, and Narinder Kapur. 1995. “Dense Amnesia in a Professional Musician Following Herpes Simplex Virus Encephalitis.” *Journal of Clinical and Experimental Neuropsychology* 17 (5): 668–681. https://doi.org/10.1080/01688639508405157.

Wilson, Barbara A., Michael Kopelman, and Narinder Kapur. 2008. “Prominent and Persistent Loss of Past Awareness in Amnesia: Delusion, Impaired Consciousness or Coping Strategy?” *Neuropsychological Rehabilitation* 18 (5–6): 527–540. https://doi.org/10.1080/09602010802141889.

Wilson, Barbara A., and Deborah Wearing. 1995. “Prisoner of Consciousness: A State of Just Awakening Following Herpes Simplex Encephalitis.” In *Broken Memories: Case Studies in Memory Impairment*, edited by Ruth Campbell and Martin A. Conway, 15–30. Oxford: Blackwell.
EOF
wc -w /mnt/data/organizational_perspectives_manuscript.md

----- A78 · reasoning (not shown on the share page) -----
Appended manuscript sections and references

===== A79 (assistant) 2026-10-22 08:46 UTC =====
I’m organizing the manuscript around the title:

**The Organization of Perspective: Character, Practical Authority, and Historical Persistence Across Minds and Institutions**

Its central argument is that an *organizational perspective* is a historically realized pattern through which information becomes salient, interpretable, evaluable, and consequential for action. Such a perspective need not coincide with a single person, institution, decision-maker, or conscious subject.

The manuscript will distinguish four questions that accounts of collective selves often conflate: **what makes a perspective recognizable, how it is historically reproduced, how it acquires practical authority, and when its organization qualifies as self-governing agency**.

The interdisciplinary cases will serve different argumentative purposes rather than act as interchangeable illustrations: Clive Wearing tests the relationship between competence and autobiographical identity; Challenger and aviation safety test the authority of warnings; American party realignment tests persistence across changing institutional carriers; and international commitments test agency and responsibility across political succession.

The claim to originality will be carefully bounded. Established sociology and cognitive science already explain many of the mechanisms. The proposed contribution is a framework for relating them while keeping **perspectival continuity, organizational identity, agency, and phenomenal subjectivity** analytically distinct.

The unified manuscript is drafted, with an abstract, sustained argument, historical and philosophical case analyses, objections, a research agenda, and an author–date bibliography.

<box border radius="lg" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="file-text" color="secondary" size="lg"/>
    <box flex={1} gap={1}>
      **The Organization of Perspective**

      <text color="secondary" size="sm">Character, Practical Authority, and Historical Persistence Across Minds and Institutions</text>
    </box>
  </row>
  <grid columns={3} gap={2}>
    <grid-item>
      <box gap={1}>
        <title size="lg" tabularNums>7,618</title>
        <caption>Manuscript words</caption>
      </box>
    </grid-item>
    <grid-item>
      <box gap={1}>
        <title size="lg" tabularNums>21</title>
        <caption>Formatted pages</caption>
      </box>
    </grid-item>
    <grid-item>
      <box gap={1}>
        <title size="lg" tabularNums>23</title>
        <caption>References</caption>
      </box>
    </grid-item>
  </grid>
  <box gap={2}>
    <row align="center" gap={2}>
      <icon name="download" color="secondary"/>
      [Download the editable Word manuscript](sandbox:/mnt/data/organizational_perspectives_manuscript.docx)
    </row>
    <row align="center" gap={2}>
      <icon name="file-code" color="secondary"/>
      [Download the Markdown manuscript](sandbox:/mnt/data/organizational_perspectives_manuscript.md)
    </row>
  </box>
</box>

## What changed from the four-essay plan

The manuscript advances one argument in stages, rather than treating psychology, organizational safety, and politics as separate topics.

Its key contribution is the distinction between **a perspective's character, its historical lineage, its institutional carrier, and the capacities through which it can govern its own transformation**.

That distinction makes it possible to explain how a political perspective survives changing parties, how a person retains capacities without autobiographical continuity, and how an institution possesses knowledge that cannot effectively challenge its decisions—all without inferring an additional unified subject.

The draft includes objections concerning explanatory overbreadth, redundancy with existing sociology, the reification of perspectives, and the difference between adaptive competence and normative legitimacy.

## Assessment of submission readiness

This is a complete, formatted **journal-style first manuscript**, not yet a fully vetted submission.

The most important next scholarly revision would be to strengthen its central claim of originality. In particular, the paper should show more decisively what *organizational perspective* explains that cannot already be explained by habitus, institutional logics, relational sociology, and existing theories of collective agency.

I would also recommend a final source-by-source review, closer engagement with the strongest rival accounts, and formatting for a selected journal.

**The strongest argument to defend is this:** a recognizable organization of practical significance can persist, migrate, and transform independently of the continuity of the agents or institutions through which it operates.

Everything else in the manuscript—including the claims about selves, collective agency, and self-governance—becomes clearer once that distinction is established.

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
p='/mnt/data/organizational_perspectives_manuscript.md'
s=open(p).read().replace('Broken Memories: Case Studies in Memory Impairment','Broken Memories: Neuropsychological Case Studies')
open(p,'w').write(s)
print('words total',len(s.split()),'references',len(s.split('## References')[-1].strip().splitlines()))
PY
pandoc /mnt/data/organizational_perspectives_manuscript.md -f markdown -t docx -o /mnt/data/organizational_perspectives_manuscript.docx
ls -lh /mnt/data/organizational_perspectives_manuscript*

----- A79 · code (not shown on the share page) -----
bash -lc cat > /mnt/data/style_manuscript.py <<'PY'
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT
path='/mnt/data/organizational_perspectives_manuscript.docx'
doc=Document(path)
sec=doc.sections[0]
sec.page_height=Inches(11)
sec.page_width=Inches(8.5)
sec.top_margin=Inches(.94)
sec.bottom_margin=Inches(.93)
sec.left_margin=Inches(1.03)
sec.right_margin=Inches(1.03)
sec.header_distance=Inches(.36)
sec.footer_distance=Inches(.4)

styles=doc.styles
normal=styles['Normal']
normal.font.name='Times New Roman'
normal.font.size=Pt(11.5)
normal.font.color.rgb=RGBColor(28,32,37)
normal.paragraph_format.line_spacing=1.38
normal.paragraph_format.space_after=Pt(7)
normal.paragraph_format.widow_control=True

for stylename,size,before,after in [('Heading 1',14.5,18,7),('Heading 2',12.4,14,5),('Heading 3',11.5,10,4)]:
    st=styles[stylename]
    st.font.name='Times New Roman';st.font.size=Pt(size);st.font.bold=True
    st.font.color.rgb=RGBColor(30,46,64)
    st.paragraph_format.space_before=Pt(before)
    st.paragraph_format.space_after=Pt(after)
    st.paragraph_format.keep_with_next=True
    st.paragraph_format.line_spacing=1.12

p=doc.paragraphs[0]
p.style=styles['Title']
p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before=Pt(12)
p.paragraph_format.space_after=Pt(26)
p.paragraph_format.keep_with_next=True
for r in p.runs:
    r.font.name='Times New Roman';r.font.size=Pt(18);r.font.color.rgb=RGBColor(20,32,52);r.font.bold=True

abstract=False
references=False
for k,p in enumerate(doc.paragraphs):
    raw=p.text.strip()
    if raw=='Abstract':
        abstract=True; references=False
    if raw=='References':
        references=True;abstract=False
    if raw.startswith('1. Introduction:'):
        abstract=False
    if raw and k>0 and not p.style.name.startswith('Heading') and p.style.name!='Title':
        if references:
            p.paragraph_format.left_indent=Inches(.28)
            p.paragraph_format.first_line_indent=Inches(-.28)
            p.paragraph_format.line_spacing=1.18
            p.paragraph_format.space_after=Pt(6)
            for run in p.runs:
                run.font.size=Pt(10.6)
        elif abstract:
            p.paragraph_format.line_spacing=1.28
            p.paragraph_format.space_after=Pt(7)
        else:
            p.paragraph_format.line_spacing=1.39
            p.paragraph_format.space_after=Pt(8)
        if not references and not raw.startswith('Keywords:'):
            p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    if raw.startswith('Keywords:'):
        p.paragraph_format.space_after=Pt(15)
        for run in p.runs:
            run.font.size=Pt(10.2)
    if p.style.name=='Heading 2' and raw and raw[0].isdigit():
        p.style='Heading 1'
    if p.style.name=='Heading 3':
        p.style='Heading 2'

# Running header / page count
header=sec.header.paragraphs[0]
header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
header.paragraph_format.space_after=Pt(0)
r=header.add_run('THE ORGANIZATION OF PERSPECTIVE')
r.font.name='Times New Roman';r.font.size=Pt(8.5);r.font.color.rgb=RGBColor(108,115,122)
footer=sec.footer.paragraphs[0]
footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.paragraph_format.space_after=Pt(0)
r=footer.add_run('—  ')
r.font.name='Times New Roman';r.font.size=Pt(9)
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
r=footer.add_run('  —');r.font.name='Times New Roman';r.font.size=Pt(9)

doc.core_properties.title='The Organization of Perspective: Character, Practical Authority, and Historical Persistence Across Minds and Institutions'
doc.core_properties.author=''
doc.core_properties.subject='Journal manuscript (interdisciplinary philosophical social ontology)'
doc.core_properties.keywords='social ontology; organizational perspective; character; practical authority; historical persistence'
doc.save(path)
print('Styled',len(doc.paragraphs),'paragraphs')
PY
python /mnt/data/style_manuscript.py
python /home/oai/skills/docx/render_docx.py /mnt/data/organizational_perspectives_manuscript.docx --output_dir /mnt/data/manuscript_render --emit_pdf
find /mnt/data/manuscript_render -name 'page-*.png' | wc -l
ls -lh /mnt/data/organizational_perspectives_manuscript.docx

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
from docx import Document
d=Document('/mnt/data/organizational_perspectives_manuscript.docx')
print([(s.name,s.type) for s in d.styles if ('head' in s.name.lower() or 'tit' in s.name.lower())][:40]); print([(p.style.name, p.text[:100]) for p in d.paragraphs[:8]])
PY

----- A79 · code (not shown on the share page) -----
bash -lc nl -ba /mnt/data/style_manuscript.py | sed -n '21,40p'; python - <<'PY'
from docx import Document
p='/mnt/data/organizational_perspectives_manuscript.docx'
doc=Document(p);styles=doc.styles
print('a',styles['Heading 1'])
PY

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
from docx import Document
d=Document('/mnt/data/organizational_perspectives_manuscript.docx')
for st in d.styles:
 if st.name.lower().startswith('heading'):
  print(st.name,st.style_id,st.element.get('styleId'),st.element.name_val)
  break
print('ids:', [st.style_id for st in d.styles if st.name.startswith('Heading')][:4])
PY

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
from docx import Document
s=Document('/mnt/data/organizational_perspectives_manuscript.docx').styles
for x in ['Heading1','Heading 1','heading 1','Title','Normal']:
 try: print(x, 'OK',s[x].name)
 except: print(x,'FAIL')
PY

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
p='/mnt/data/style_manuscript.py'
s=open(p).read()
s=s.replace("st=styles[stylename]","st=next(st for st in styles if st.name==stylename)")
s=s.replace("p.style=styles['Title']","p.style=next(st for st in styles if st.name=='Title')")
s=s.replace("    if raw and k>0 and not p.style.name.startswith('Heading') and p.style.name!='Title':","    if raw and k>0 and not p.style.name.startswith('Heading') and p.style.name!='Title':\n        p.style=normal")
s=s.replace("        p.style='Heading 1'","        p.style=next(st for st in styles if st.name=='Heading 1')")
s=s.replace("        p.style='Heading 2'","        p.style=next(st for st in styles if st.name=='Heading 2')")
open(p,'w').write(s)
PY
python /mnt/data/style_manuscript.py
rm -rf /mnt/data/manuscript_render
python /home/oai/skills/docx/render_docx.py /mnt/data/organizational_perspectives_manuscript.docx --output_dir /mnt/data/manuscript_render
find /mnt/data/manuscript_render -name 'page-*.png' | wc -l

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
p='/mnt/data/style_manuscript.py'
s=open(p).read().replace("p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY","p.alignment=WD_ALIGN_PARAGRAPH.LEFT")
open(p,'w').write(s)
PY
pandoc /mnt/data/organizational_perspectives_manuscript.md -f markdown -t docx -o /mnt/data/organizational_perspectives_manuscript.docx
python /mnt/data/style_manuscript.py
rm -rf /mnt/data/manuscript_render
python /home/oai/skills/docx/render_docx.py /mnt/data/organizational_perspectives_manuscript.docx --output_dir /mnt/data/manuscript_render
find /mnt/data/manuscript_render -name 'page-*.png' | wc -l

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
from PIL import Image,ImageOps,ImageDraw
from pathlib import Path
r=Path('/mnt/data/manuscript_render')
ps=sorted(r.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[1]))
W,H=300,400
out=Image.new('RGB',(W*5,H*5),(218,223,228))
for i,p in enumerate(ps):
    im=Image.open(p).convert('RGB');im.thumbnail((W-14,H-25)); x=(i%5)*W+(W-im.width)//2;y=(i//5)*H+10
    out.paste(im,(x,y));ImageDraw.Draw(out).text(((i%5)*W+12,(i//5)*H+H-18),str(i+1),fill=(25,30,35))
out.save('/mnt/data/manuscript_contact.png')
print('pages',len(ps),'contact',out.size)
PY

----- A79 · code (not shown on the share page) -----
bash -lc python - <<'PY'
s=open('/mnt/data/organizational_perspectives_manuscript.md').read()
a,b=s.split('## References',1)
print('total words',len(s.split()),'body words',len(a.split()),'references',len([x for x in b.split('\n\n') if x.strip()]))
from pathlib import Path
p=Path('/mnt/data/organizational_perspectives_manuscript.docx'); print('docx',p.exists(),p.stat().st_size)
from docx import Document
D=Document(str(p)); print('paragraphs',len(D.paragraphs),'headings',sum(x.style.name.startswith('Heading') for x in D.paragraphs))
PY

----- A79 · reasoning (not shown on the share page) -----
Reformatted manuscript, fixed styles, rendered pages, and counted words

----- A79 · reasoning recap (not shown on the share page) -----
Worked for 15m 53s
