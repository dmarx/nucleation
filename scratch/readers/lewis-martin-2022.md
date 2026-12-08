# Reader's notes: lewis-martin-2022 (LIT-tmp6s0go)

Lewis-Martin, J. (2022). What kinds of groups are group agents? *Synthese* 200, 283. doi:10.1007/s11229-022-03766-z (CC BY 4.0).

## Provenance

- **The article itself was not reached** (see Copies). It is Unfetched: an open CC BY copy exists, and every route to it stopped at a bot check, a 403 or a permission refusal.
- **Read instead, standing in closely:** chapter 1, "What Kinds of Groups are Group Agents?", of the author's PhD thesis: Lewis-Martin, J. (2023), *The Halls Have Eyes: How the Groups We Make Motivate and Constrain Us*, University of Wollongong (submitted November 2023, deposited 2024). Record: https://ro.uow.edu.au/articles/thesis/The_Halls_Have_Eyes_How_the_Groups_We_Make_Motivate_and_Constrain_Us/27666027 . Route: the Figshare API that serves Research Online, https://api.figshare.com/v2/articles/27666027 , whose `download_url` is https://ndownloader.figshare.com/files/50383809 (PDF, 1,053,241 bytes). This is the repository's documented machine interface (ADR-101); the website itself showed an AWS WAF challenge. Kind: the author's own thesis, posted openly by his institution's repository (the author's institution's page). Repository notice: "You may print or download ONE copy of this document for the purpose of your own research or study." Licence: Copyright, all rights reserved.
- **How close it is.** The chapter opens: "A version of this chapter is published in Synthese, 2022. 200(283). https://doi.org/10.1007/s11229-022-03766-z" (thesis p. 31). Its abstract (p. 33) is word for word the published abstract that Crossref serves. Its footnotes thank anonymous reviewers (fns. 1, 3, 7, 8), so it is the reviewed text, not a pre-review draft. Differences from the journal version cannot be ruled out. Page references below are the thesis's; section numbers (§1–§7) are the chapter's and probably the article's.
- **Read:** chapter 1 in full, pp. 31–65 (context note, abstract, §§1–7, footnotes 1–8, references); the thesis abstract (p. 1) and table of contents (pp. 7–8). **Skipped:** the thesis introduction past p. 10, and chapters 2–5 (the normativity of group agents; universities; legitimacy; group epistemic vice).
- Also used: the Crossref record of the article (abstract, licence, 23 references), fetched with no email address.

## Copies (all attempts 2026-12-08)

1. https://link.springer.com/content/pdf/10.1007/s11229-022-03766-z.pdf : the publisher's open-access PDF (CC BY), listed by the LIT, OpenAlex and Semantic Scholar. Returned an HTML "Client Challenge" page ("JavaScript is disabled in your browser"), a bot check. Stopped and did not retry the host. Crossref's text-mining links are on the same host (the same PDF and https://link.springer.com/article/10.1007/s11229-022-03766-z/fulltext.html), so they were not tried.
2. https://ro.uow.edu.au/test2021/5558 : the Wollongong Research Online record (OpenAlex: submittedVersion, no PDF URL). It returned HTTP 202 with `x-amzn-waf-action: challenge` (AWS WAF). Stopped.
3. https://pdfs.semanticscholar.org/7f9e/5f520284b20c66c536a01afa501f584dc954.pdf : Semantic Scholar's PDF host. The session's permission system refused the request ("Unauthorized Access") before it was sent. I did not work around it. The S2 API itself lists only the Springer PDF as `openAccessPdf`.
4. https://api.core.ac.uk/v3/search/works?q=doi:"10.1007/s11229-022-03766-z" : CORE. Returned a Cloudflare challenge redirect. Stopped.
5. https://philpapers.org/s/What%20kinds%20of%20groups%20are%20group%20agents : HTTP 403. Stopped.
6. https://independent.academia.edu/JimmyLewisMartin : the author's academia.edu uploads. HTTP 403. Stopped.
7. https://ouci.dntb.gov.ua/works/4NrD3NV4 : an index record. HTTP 403. Stopped.
8. Europe PMC REST search by DOI: 0 hits, so it is not in PMC.
9. Crossref API: the abstract only, no full text.
10. The neighbour, the thesis, was read through the Figshare API (see Provenance).

## Summary

The work argues that a group can be an agent only if it is an individual, distinguished from its environment by its own activity, and that the group-agency literature has overlooked this condition. Lewis-Martin takes the enactive definition of agency (Barandiaran, Di Paolo and Rohde 2009: individuality, interactional asymmetry, normativity) and argues that social ontologists share its core. He adopts the enactive account of individuality as autonomy: operational closure, where the constituent processes produce and sustain one another, plus precariousness, where each process would run down without the others. He calls this the "autonomous individuation account". He argues that it beats Rovane's account (a commitment to the norms of individual rationality) and Tuomela's (collective acceptance of a group ethos). Rovane's is mentalistic. Tuomela's overstates what members must know and accept, and leaves out goal-blind members and automated processes. He then tests the account on cases. Tuomela's John-and-Jane house-painting dyad is not a group agent, though a house-painting firm with interdependent roles can be. List and Pettit's chain of rescuers is one, for the duration of its task. A university is one. The account counts fewer group agents than Tuomela's and more than List and Pettit's.

## Contribution

It brings the enactive individuality criterion (Di Paolo and Thompson 2014; Di Paolo et al. 2017) into the analytic group-agency debate as a criterion of group individuality that does not depend on members' attitudes, mental properties or material composition. It sorts "proper" groups from "mere collectives" by organization, not by shared intention.

## Key results

1. **Individuality is the overlooked condition (§2, p. 40).** "individuality, interactional asymmetry, and normativity are common to all. It is, I contend, the first of these that is most often overlooked, despite being a necessary condition of agency." Abstract (p. 33): "the concept has been significantly overlooked."
2. **Proper groups against mere collectives (§1, pp. 34–36).** Groups held together by shared intention are "groups that are nothing other than the sum of their parts ... reading groups, friend groups, and romantic couples" (p. 34). In a proper group "the group, rather than its members, is the source of activity. It sets the agenda, regardless of the personal views of the singular agents who enable it" (p. 35). The paradigm proper groups are "corporations, political parties, NGOs, and universities" (p. 36).
3. **Social ontologists share the enactive core (§2, pp. 38–40).** Agency is "'at least, a system doing something by itself according to certain goals or norms within a specific environment' (Barandiaran et al., 2009, p. 369)" (p. 38). On this core, List and Pettit, Tuomela and Tollefsen differ only by additions.
4. **Individuality is self-made, not observer-imposed, and not physical (§3, pp. 40–43).** "We cannot, then, impose individuality on agential systems. By virtue of being the locus of activity, the agent is necessarily a self-distinguishing system" (pp. 40–41). Against the rock's physical cohesion: "individuality cannot be defined in strictly physical terms" (p. 42). Persistence requires change (citing Meincke 2019), and what must evolve is behaviour: "Beliefs and desires are not core to this picture, instead what is necessary is an evolution in behaviour" (p. 43).
5. **A criterion must separate the agent from what it relies on (§3, p. 43).** "Businesses similarly require customers, but the customers are not constitutive of the business itself."
6. **The autonomous individuation account (§4, pp. 44–47).** "For a system to be operationally closed, its constitutive processes must collectively actively produce and sustain those self-same processes" (p. 44). Precariousness: "'in the absence of the enabling relations established by the operationally closed network, a process belonging to the network will stop or run down'" (Di Paolo and Thompson, quoted p. 46).
7. **Enabling and bounding conditions are outside the agent (§4, p. 45).** Some processes "enable the system in question while not themselves being enabled by the system". For corporations the example is "the conditions of capitalism broadly". Minimum wage laws and the threat of union action are boundaries. "operational closure generates individuality for the agent and distinguishes it from its environment" (p. 45).
8. **Precariousness is secondary (§4, p. 46).** "the idea of precariousness is not as vital to the account presented here as operational closure ... All agents need to be self-individuating systems, but not all self-individuating systems need to be agents."
9. **Against Rovane: agency is not mindedness (§5, pp. 47–50).** "Agents are not necessarily mental beings" (p. 48). "mindedness and agency are, at the very least, conceptually separable" (p. 49). Rovane's view "appears to be an instance of" Adams and Aizawa's coupling-constitution fallacy (p. 49). Her "commitment" does not "allow for a demarcation between genuine members of the group ... and interested parties" (p. 50).
10. **Against Tuomela: members may be goal-blind, and there may be no members at all (§5, pp. 51–55).** "there need not be anything like a collective acceptance of p in order for there to be a group acceptance of p" (p. 53). "To push the point yet further, there need not even be members" (p. 53, then Jonas on delegating to machines). "The autonomous individuation account ... better captures the automated processes of an agent ... precisely because it is agnostic about the particular material constitution of the agent" (p. 54).
11. **The dyad fails, and the firm can pass (§6, pp. 56–57).** "If John, due to an injury say, can no longer uphold his end of the bargain, Jane is still capable of continuing on with the painting of the house. Her activity is not sustained by John's activity; hence the dyad is not operationally closed" (p. 56). If John books the jobs and Jane paints, "If John stops booking jobs, Jane will have nothing to paint ... we have ... John and Jane as position-holders in a group agent" (p. 57).
12. **The rescue chain is a group agent, and persistence time does not matter (§6, pp. 58–59).** "Different groups – different agents in general – will have different characteristic timescales" (p. 59). "The group exists as an individual for that particular task" (p. 59). The account "likely implies that there are less group agents than Tuomela's account does, but more than List and Pettit's" (p. 59).
13. **A university is operationally closed and precarious (§6, pp. 60–61).** "All of its processes rely on and maintain other processes in that same system, and should one of the processes stop, the whole thing will quickly begin to run down" (p. 61). Legal status is not required: "there are illegal groups, such as drug cartels" (p. 61).

## Assumptions

- Agency is an objective, observer-independent property of some systems (the "non-metaphorical position", p. 40).
- The enactive three-condition definition of agency (Barandiaran et al. 2009) is right, and is what social ontologists implicitly mean (§2).
- Group agency is the same kind of agency as an organism's: "they can be agents in the same way that humans, dogs, and other organisms can be agents" (p. 38).
- Group agents are "physically discontinuous systems" (fn. 2, p. 34; p. 58).
- The enactive notion of autonomy applies unchanged to social processes such as booking jobs, teaching and paying staff. This is assumed, not argued.
- The account is compatible with "supervenience individualism" as well as with holism (fn. 1, p. 34).

## Concepts

- **Individuality criterion** (Barandiaran et al. 2009, p. 369): to be an agent, a system must be an individual, distinct from its environment and other systems.
- **Autonomous individuation account**: individuality is enactive autonomy, made up of operational closure and precariousness.
- **Operational closure**: constitutive processes that together produce and sustain those same processes.
- **Precariousness**: each process would stop or run down without the enabling relations of the network.
- **Enabling and bounding conditions**: processes that enable or constrain the system without being enabled by it, and so lie outside it.
- **Proper (genuine) group and mere collective**: a mere collective is held together by shared intentions and is the sum of its parts.
- **Singular agent**: the paper's word for an "individual" agent (fn. 2).
- **Needful freedom** (Jonas): the agent both needs its matter and is free of it.
- **Goal-blind** members (Jonas): members who serve a purpose without knowing it.
- **Position-holders** (Tuomela): replaceable occupants of roles.

## Verdict on the source's characterization

ChatGPT's description (the LIT summary) is **right, but incomplete**. This was checked against the thesis chapter and the published abstract.
- "the group-agency literature has neglected individuation": right. The published abstract says "the concept has been significantly overlooked", and §2 says individuality is "most often overlooked" (p. 40). The paper's own word is "individuality". "individuation" appears in the account's name.
- "import the enactive conception of autonomous individuality into social ontology": right. "this paper is a partial defence and expansion of the enactive theory of agency to groups" (p. 37).
- "comparing it with Rovane's and Tuomela's accounts": right (§5). It omits List and Pettit, who get as much attention in §§3 and 6, as well as precariousness, the proper/mere-collective distinction and the case verdicts.

## Bearing on each named code

- **QUESTION-260** (when a perspective is constitutive of an agent's organization and when it only influences): a **parallel that supplies a candidate criterion**, for processes rather than perspectives. §4 (p. 45) puts outside the agent whatever "enable[s] the system ... while not ... being enabled by the system" (the sun; "the conditions of capitalism"). A process inside the operationally closed network is constitutive. This is the question's "constitutive versus influencing" asked of processes. Applied to perspectives, it would make a perspective constitutive when the agent's processes also sustain it, and only influential when it enables them without being sustained by them. That extension is mine, not the paper's. The paper never mentions perspectives.
- **QUESTION-259** (how populations generate and reproduce perspectives; reflexive governance): **background, and thin**. The relevant passage is pp. 53–54: a group can reproduce its demands through "felt pressures" from rule-enforcing members, non-members' expectations, and economic or political circumstances, among goal-blind members. That bears on part 1, reproduction without members' acceptance. Part 2, reflexive governance, is not addressed in ch. 1.
- **TERM-088** (individuation, four senses): **supports the need to name a sense, and places the paper in the "organizational autonomy" sense**. Footnote 1 (p. 34) sets aside "individualism", and §3 (p. 42) rejects physical cohesion, which is nearer the descriptive or dynamical senses, as insufficient. **Qualification:** the paper's autonomy is a network of mutually enabling processes (Varela and Di Paolo), not TERM-070's closure of constraints (Montévil and Mossio), and with precariousness dropped it would admit a crystal as "self-individuating" (p. 46).
- **THEORY-071** (individuality alone is not agency): **supports, and applies it to groups**. "All agents need to be self-individuating systems, but not all self-individuating systems need to be agents, since there are other criteria" (p. 46). **Qualifies it in one respect:** LIT-566's autonomy includes running down in isolation, and Lewis-Martin makes precariousness optional (p. 46). **Gap relative to THEORY-071:** §6 calls the rescue chain and the university "group agents" after checking only individuality, so the conclusion runs together what THEORY-071 keeps apart.
- **LIT-566** (Barandiaran, Di Paolo and Rohde 2009): **background; it is the paper's source**. It takes the three criteria from pp. 368–372 and the individuality criterion from p. 369 (pp. 34, 38). Its reading of LIT-566 matches the record's.
- **NOTE-458**: a **parallel**. It reads individuality the same way, as observer-independent and following Jonas: the agent "defin[es] its environment for itself" (p. 40). NOTE-458 records that Varela-style autonomy admits "social habits" as processes, and this paper is a worked attempt at a social application.
- **CLAIM-418** (a perspective does not make an agent; boundaries need not coincide): **supports, by a parallel**. Part 1: shared intention, a shared practical outlook, makes only a "mere collective" (p. 34), so shared mental organization is not sufficient for a group agent. It is not necessary either, because members can be "goal-blind" (p. 53). Part 2: Rovane's commitment criterion fails to separate members from "interested parties" (p. 50), so the boundaries of who shares an orientation and of the agent come apart. That is the claim's point made at the group level.
- **CLAIM-174** (three tests for agency, a fourth for will): a **contrast**. The paper sits with TERM-063 against intentional-stance criteria. It treats "beliefs", "preferences" and "commitment" as metaphors to be replaced (p. 50), and denies that the agent must have mental properties (pp. 48–49), whereas CLAIM-174's test 2 asks whether an intentional description predicts better. **Partial convergence:** it would read List and Pettit's "belief and desire" as "particular characteristic kinds of activity" (p. 58), near Dennett's stance. Its removal test (John injured, does Jane's activity stop? p. 56) is an interventional test like test 3, but it asks whether the activity depends on John's, not whether the policy adapts.
- **CLAIM-388** (named in the LIT summary, not in BEARS_ON): **no bearing beyond a terminological caution**. Its "closure" is dynamical or informational closure of a variable (TERM-068). The paper's "operational closure" is mutual production of processes. A filing should not join the two words.

## Limitations

1. **Agency is tested on one criterion only.** §6 declares the rescue chain and the university group agents after showing only closure and precariousness. Interactional asymmetry and normativity are never checked for any group, though §4 says those criteria carry the "active entity" work (p. 46).
2. **Operational closure is applied inconsistently.** The dyad fails because Jane could continue without John (p. 56). The rescue chain passes even though "if someone refuses to participate ... the group does not necessarily collapse" (p. 59). The firm passes partly because its members are replaceable (p. 57). The paper does not say whether closure holds among persons or among processes (roles), and the verdicts switch between the two.
3. **Precariousness is downgraded (p. 46) and then used to exclude the dyad (p. 56).**
4. **"Operational" is claimed, not shown.** There is no procedure for individuating a group's processes or testing their mutual dependence. The university gets "a basic overview" (p. 60), and its conclusion "should be uncontroversial, and that is precisely the point" (p. 61).
5. **The criterion for what is outside the group is asserted case by case.** It never shows that customers are not "enabled by" the business, though a business arguably sustains its customer base.
6. **The charge against Rovane is hedged.** The coupling-constitution charge is put as "appears to be" and "possibly" (p. 49). The claim that Tuomela's account accepts the rescue chain (pp. 59–60) cites no passage.
7. **The citation is inconsistent.** Adams and Aizawa are cited as 2009 in the text (p. 49) and listed as 2008 (p. 63).
8. **This is the thesis version.** Wording and page detail may differ from *Synthese* 200:283.

## A candidate THEORY sentence

- **Title:** Group agents are operationally closed, precarious systems (Lewis-Martin)
- **Sentence:** Lewis-Martin (2022) holds that a group is an individual, and so a candidate agent, only when its constituent processes together produce and sustain one another and would run down without one another. It does not count as one by sharing intentions or accepting a common ethos.
- **promote_when:** a case or reading the record holds shows a group whose standing as one agent turns on whether its processes are mutually sustaining and precarious, and not on its members' shared intentions or acceptance (ADR-065).

## Recheck (record searched after reading, 2026-12-08)

Searched claims.d, theory.d, questions.d, cases.d, terms.d, distinctions.d and leads.d for: operational closure, precarious, Tuomela, Rovane (0 hits), group agen, goal-blind or needful freedom (0), Stapleton or Froese, coupling-constitution, List and Pettit, mere collective (0), Tollefsen, Pauer-Studer (0) and Lewis-Martin (0). Entries the first search missed, each opened:
- **QUESTION-093** (Open): which of predictive autonomy, interventional autonomy, organizational closure and self-individuation a coalition must have to be a higher-level agent and not a "convenient aggregate". **The paper's main target in the record.** It answers for self-individuation and closure as necessary, from the enactive side, and it does not consider predictive or interventional autonomy.
- **LEAD-tmp2s146**: design a matched-outcome contrast for group agency, using an intervention such as "removing a member". The paper's John/Jane removal test (p. 56) is a ready instance of such an intervention.
- **TERM-063** (Proposed; agent, Barandiaran et al.): individuality there is read as organizational closure (TERM-070). The paper applies this term's criterion to groups and would be evidence on TERM-063's side of its rivalry with TERM-044.
- **TERM-070** (Active; organizational closure, Montévil and Mossio, closure of constraints): distinct from the paper's operational closure of processes. See TERM-088 above.
- **THEORY-2488** (Proposed; Froese, Virgo and Izquierdo, behavioural autonomy versus constitutive autonomy): the paper's autonomy is the constitutive kind. It is a parallel.
- **THEORY-575** (Proposed; Ritchie, organized social groups as structured wholes with nodes occupied by people). It contrasts with the paper's point about material agnosticism, where machines can fill roles (p. 54). The LIT summary names LIT-486 and LIT-487 as neighbours.
- **TERM-096** (group entity versus category; Skorich): a perceptual criterion where the paper's is organizational, so it contrasts.
- **THEORY-139** (Active; Pettit, corporations as responsible conversable agents) and **THEORY-536** (Proposed; group attitudes are real): the mentalistic List and Pettit line the paper argues against (§6).
- **QUESTION-118** (a collective that reproduces its organization through full member replacement: what must stay continuous): a parallel to the paper's needful-freedom point and to List and Pettit's persistence through membership change (pp. 41–42), which the paper accepts.
- **TERM-080** (collective intention) and **THEORY-625** and **THEORY-126**, which cite Tuomela: these are the shared-intention accounts the paper calls "mere collectives".
- The record holds no Rovane, no Tuomela (2013) as a LIT, no Stapleton and Froese (2015) "Is Collective Agency a Coherent Idea?" (the earlier enactive treatment the thesis cites, p. 9), and no other Lewis-Martin work.

## Other works read or quoted

- **Lewis-Martin (2023), PhD thesis**: provenance as above. Read: ch. 1 in full, plus the abstract and table of contents. It is the stand-in for the article. Its other chapters are candidates the record does not hold, notably ch. 2, "The Normativity of Group Agents: Expanding the Organisational Account", and ch. 3, "Universities as Autonomously Individuated Systems" (published in J. Jirsa, ed., 2023).
- **Crossref record for doi:10.1007/s11229-022-03766-z** (api.crossref.org, no email address): the published abstract, the licence (CC BY 4.0) and the links.
- Every other work in this report was quoted only as the chapter quotes it and was not read: Barandiaran et al. 2009, Jonas 1966, Di Paolo and Thompson 2014, Di Paolo et al. 2017, Meincke 2019, Rovane 2004 and 2019, Tuomela 2013, List and Pettit 2011, Tollefsen 2002 and 2015, Adams and Aizawa, and Spurrett's 2020 tweet.

## Neighbours

The work's own text was not reached. The thesis chapter is the neighbour, and it stands in almost fully: the author says it is "a version" of the article, and its abstract matches the published one word for word. The report above is written from it. The record holds neither the thesis nor any part of it (searched for Lewis-Martin and the thesis title: no hits).

## For the retro (ADR-115)

- **Went right:** after the repository website's WAF challenge, the institutional repository's documented API (Figshare, ADR-101) reached the author's thesis. Checking the Crossref abstract against the chapter's abstract turned "a neighbour" into "a version of the article", without touching a blocked host.
- **Went wrong:** every route to the CC BY article itself was blocked: the Springer client challenge, the Wollongong WAF, CORE behind Cloudflare, 403s at PhilPapers, academia.edu and OUCI, and a permission refusal for Semantic Scholar's PDF host. An open-licence article can be Unfetched from this environment.
- **A theory that turned out wrong:** I expected OpenAlex's Research Online location to hold the article. It is a submitted-version record with no file, and the usable copy was under the thesis record instead.

## Filing (2026-12-08, in the shared tree, uncommitted there; the lead commits)

- Created: LIT-tmpggw76 (thesis chapter 1 as the unit read), NOTE-tmp2he7n (Read), THEORY-tmpkg428 (Proposed, interpretive; extends THEORY-071, bears_on QUESTION-093 and QUESTION-260, corroborates CLAIM-418).
- LIT-tmp6s0go set to Unfetched, with history version 2 and its standing rewritten.
- Dated notes added to: QUESTION-260, QUESTION-259, QUESTION-093, TERM-088, TERM-063, THEORY-071, LIT-566, NOTE-458, CLAIM-418, CLAIM-174, LEAD-tmp2s146 and THEORY-536.
