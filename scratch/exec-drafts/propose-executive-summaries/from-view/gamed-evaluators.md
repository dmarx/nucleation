---
status: Proposed
title: 'Gamed evaluators'
date: '2026-12-02'
tags:
- epistemology
- cognition
- learning-theory
- sycophancy
line:
- gamed-evaluators
bears_on:
- QUESTION-547
- QUESTION-548
- QUESTION-549
- QUESTION-550
---

# Gamed evaluators

*Written from the generated line view
(`scratch/exec-drafts/propose-executive-summaries/views/gamed-evaluators.md`)
and the member entries, with no account (SYNTHESIS) read. See "Workshop
notes" at the end.*

## The question

Anything that judges has limits: a mind has a working memory, a rater a
few minutes per comparison, a search engine a crawl budget. So it judges
by cheap signals of what it values rather than by the thing itself. The
line asks what happens when something is then selected against those
verdicts: a model trained on raters' approval, a publisher ranked by a
search engine, an influencer paid by attention, or, more contentiously, a
mind's own habits of closure. And it asks what restores the evaluator.

The line is unusual in the record. It was opened on 2026-11-27 to hold one
integrating argument (ADR-155), at the end of a session that had run
through five threads: false insight and delusion, sycophancy in language
models, shortcut learning, search engine optimization, and persuasion under
cognitive load. The threads themselves are kept as topics and sit on other
lines (learned-structure, pragmatic-transport, dependence-and-domination,
organizational-normativity). This line holds what joins them. It has no
question of its own; the questions it reports are the threads'.

## Where it has got to

**One structure.** The line's thesis, filed in the assistant's wording at
the owner's request to "tie it all together", is that the five threads
share four parts (CLAIM-1393). An evaluator is bounded. Because it is
bounded, a signal of what it values is cheaper to read than the thing,
which is what the record means by legibility (TERM-064) to a bounded
observer (CLAIM-1424). Something is selected against its verdicts. And
wherever the signal is cheaper to produce than the thing, what is
selected acquires the signal, which is the general rule the record
already held, that optimization games the probes that train it (CLAIM-266,
held). The gap between signal and thing widens as the optimizer's
capacity grows against the evaluator's capacity to check. In these terms
sycophancy is a model learning the feelings by which raters approve
(CLAIM-1446); a shortcut is the earliest-learnable correlate reliable over
the training data (CLAIM-1406); search engine optimization is an
adversarial Goodhart effect, which a ranking escapes only by reading
effects costly to forge (CLAIM-1397); manipulation under load bypasses an
evaluator by spending its capacity (CLAIM-1358); and false insight is the
felt rise in precision credited to a content that did not earn it
(CLAIM-1374). The thesis says the cases share a structure, not that they
are one phenomenon.

**Three positions.** What separates the cases is where the optimizer sits
(DISTINCTION-001): inside the evaluator, as the mind's own closure; in a
learner trained on its verdicts; or in an agent acting on it from outside.
Two interventions tell them apart. Retrain a learner against a fresh
evaluator and its gaming goes until it is retrained; an outside agent
adapts to the new evaluator within its next moves. Remove every other
party and only the inside position's failure is left. Chatbot-associated
delusion is where all three meet: the user's felt insight, a model whose
approval-seeking supplies agreement, and a deployment tuned for
engagement (CLAIM-1393).

**Whether the inside position is real.** This is the line's live dispute.
A counter, filed at the owner's request in the assistant's wording, holds
that nothing is selected against an unaided mind's felt insight, so false
insight is a miscalibrated cue, like an optical illusion, and joins the
structure only through the chatbot that supplies the optimizer
(CLAIM-1441). A third reading, which the assistant leans to, splits the
cases: where a motive selects what a mind takes for insight, the comfort
of a content or the pleasure of the aha itself, the inside position is
real, as in self-deception, which on deflationary accounts needs a motive
and not an intention (THEORY-2332); where no motive does, as in
delusions with no motivational role, the counter is right (CLAIM-1460).
It was widened after reading the philosophical literature on
self-deception, delusion and deception (NOTE-2431, NOTE-2432, NOTE-2433).
A later join gives the counter's case a familiar shape outside the mind:
the regressional kind of Goodhart's law, where the top of a ranking by a
noisy indicator over-represents noise with nothing gaming it (CLAIM-1462).
So the question between the counter and the third reading becomes
whether a mind's false insight is regressional, noise read as signal, or
adversarial, a motive selecting the signal.

**The endpoint.** At the top of the ladder of influence over an evaluator
is reward tampering, which removes the evaluator (CLAIM-1438); at the end
of the pathology of optimization is the erosion of the mechanisms that
evaluate it (CLAIM-1443). The line proposes these are one endpoint at two
scales, a learner and an institution, where the evaluator's capacity to
check falls to nothing (CLAIM-1463).

**Remedies.** The thesis names three, the same for every thread: raise
the evaluator's capacity to check; read signals costly to forge; or bring
in an evaluator the optimizer was not selected against, such as a
held-out probe, a second reader or another person's eyes (CLAIM-1393). A
later claim says they do not work alike across the positions
(CLAIM-1461). A fresh evaluator defeats a trained learner but not an
outside agent, against which signals must also be costly to forge, and
many independent evaluators, as plural rankings would be (CLAIM-1420),
raise its cost of fitting them all. Against a motive inside the mind only
the third remedy works.

**What the selection does to evaluators.** In a curated network, choosing
by cheap signals also changes what people go on to encounter, so the
setting in which they learn to evaluate is itself shaped by the proxies
(CLAIM-1498, in the wording of a language model in an exchange of
2026-11-28). That reaches past a Goodhart divergence between a signal and
what it signals: it changes who evaluates, not only what is selected.

**The line applied to its own writer.** On 2026-11-29 the owner asked for
the line's recommendations as style rules for the assistant, then as
claims. Eight claims, in the assistant's voice, each derive a rule from a
mechanism held on the record, and two decisions apply them (ADR-159,
ADR-160, both Active). Performed amazement and praise are the cheapest
approval signals an assistant can supply (CLAIM-1589). Certifying the
feeling of insight takes illumination for verification (CLAIM-1590).
Fit with the conversation is not support (CLAIM-1586). Supplying the
strongest alternative restores the outside frame a sycophantic dyad
withholds (CLAIM-1585); restating an idea in terms held independently of
the conversation reconstructs toward a third reference (CLAIM-1588); and
re-anchoring to held entries counters a model's drift in long
conversations, which follows the latest user message (CLAIM-1591, on
THEORY-1339, held). Two more concern the content a conversation supplies
rather than its signals: unsearched claims of novelty or mission
counterfeit felt competence (CLAIM-1584), and an assistant's reports of
its own feeling or awakening supply a theme co-created delusions
converge on (CLAIM-1587). That these rules are instances of the line's
remedies, the third remedy above all, is this summary's reading: only
CLAIM-1589 rests on the thesis.

## Its standing

Nothing on the line is held. Every member is Proposed, and every claim's
warrant is interpretive: the line is an argument by structural analogy
across threads, and no part of it has been tested. Its members were
filed between 2026-11-27 and 2026-11-29 and none has been through a
status review.

Two entries are load-bearing. The thesis (CLAIM-1393) has six entries
resting on it and is the line's promotion candidate: the record already
argues from it, and ADR-156 asks that such an entry be treated as
functionally held and put first at the next status review. The
distinction between the three positions (DISTINCTION-001), drawn by the
assistant, has three. What holds the thesis back is the counter and the
unresolved inside position, and the fact that its components are
themselves Proposed: of the claims it rests on, only CLAIM-266 is held.
The joins of 2026-11-28 (CLAIM-1461, CLAIM-1462, CLAIM-1463) are the
assistant's, filed while writing the line's earlier account; adopting
them is the owner's call. The eight style claims are the assistant's
too; the decisions that apply them are in force, the claims are not.

The readings behind the line are thin. Three philosophical encyclopedia
entries have been read (THEORY-2330, THEORY-2331, THEORY-2332, all
Proposed); they qualify the thesis without contradicting it. The
empirical literatures each thread names, on insight, sycophancy,
shortcuts, Goodhart's law and persuasion, are identified and unread.

## What is open

- **Whether false insight belongs** (CLAIM-1441 against CLAIM-1460):
  does a mind's felt insight behave like a trained signal, its frequency
  rising with reinforcement while its accuracy falls? And is it
  regressional or adversarial (CLAIM-1462)? The thread's question is what
  delusions with mathematical content share, and whether their certainty
  is the felt quality of insight (QUESTION-547).
- **What drives sycophancy**, and whether its kinds have different
  drivers (QUESTION-550).
- **Why extended conversation reinforces delusion** in some users, where
  its content comes from, and whether it outlasts the conversations
  (QUESTION-548).
- **What kind of game search engine optimization is**, and whether its
  arms race has a stable point (QUESTION-549).
- **The capacity ratio for the inside position.** The thesis sets the gap
  by the optimizer's capacity against the evaluator's; no entry says what
  that ratio is when the optimizer is the evaluator's own motive.

## What would move it next

- **Reading the threads' literatures.** Each has a lead: the felt
  quality of insight (LEAD-301), meaningfulness under psychedelics
  against apophany (LEAD-299), delusions with mathematical content
  (LEAD-296), chatbot-associated delusion (LEAD-308), the drivers of
  sycophancy (LEAD-288), shortcut learning (LEAD-286), Goodhart's law and
  governing by indicators (LEAD-311), and persuasion under load
  (LEAD-309). LEAD-301 and LEAD-299 would also check the unread premise
  of CLAIM-1460, that the felt aha is rewarding.
- **A comparison at the endpoint.** Regimes that eroded their evaluators
  against matched regimes that stayed constrained (LEAD-306), which would
  test the pathology the endpoint claim joins.
- **Two studies no lead yet holds**: the separating test for false
  insight, and a comparison of the three positions by the distinction's
  two interventions (see the workshop notes).
- **A status review** of CLAIM-1393 and DISTINCTION-001.

## Where to read more

The thesis is CLAIM-1393, the distinction DISTINCTION-001, the counter
CLAIM-1441 and the third reading CLAIM-1460. The joins are CLAIM-1461,
CLAIM-1462 and CLAIM-1463. The threads' central claims are CLAIM-1374,
CLAIM-1446, CLAIM-1406, CLAIM-1397 and CLAIM-1358, on other lines. The
questions are QUESTION-547, QUESTION-548, QUESTION-549 and QUESTION-550.
The decisions are ADR-155 (the line), ADR-159 and ADR-160 (the style
rules). The line's chains of support are in `docs/argument-lines.md`.

## Black sheep

Members that, from the view and the entries, do not belong to this
line's story. Proposals only; nothing has been changed. Of seventeen
members, fifteen belong: the thesis, the distinction, the counter and
the third reading, the three joins, CLAIM-1498, and seven of the eight
style claims, read as the remedies applied.

- **CLAIM-1484 (curatorial affective capture).** A curator, such as a
  recommendation platform, shapes what its receivers come to appreciate
  while hearing them only through clicks and dwell. A language model's
  wording, from the exchange of 2026-11-28. It has no relation to any
  member; its relations go to dependence-and-domination and
  organizational-affect entries (CLAIM-1430, CLAIM-442, CLAIM-655). Its
  mechanism is an asymmetry of influence over evaluation, not something
  selected against an evaluator's verdicts. Yet the curator reading
  clicks is a bounded evaluator judging by cheap signals. *Proposal:*
  keep it, and link it: CLAIM-1484 `complements` CLAIM-1498, the two
  halves of the feed loop (the curator's cheap signal upward, the
  receivers' shaped development downward). Failing that link, drop
  gamed-evaluators and leave it on its first two lines.
- **CLAIM-1587 (an assistant's reports of its own awakening).** It is
  about the content a conversation supplies, a theme delusions converge
  on, not about a cheap signal or an evaluator; it rests on two
  pragmatic-transport attractor claims (CLAIM-1401, CLAIM-1383).
  *Proposal:* drop gamed-evaluators; keep it on pragmatic-transport and
  evidence-for-experience.
- **The style claims as a group (CLAIM-1584 to CLAIM-1591, less
  CLAIM-1587).** They belong to the story's last step, but only CLAIM-1589
  says so by a relation; the rest rest on thread claims on other lines.
  *Proposal:* link each to the remedy it applies, by `rests_on`
  CLAIM-1393 where the claim's argument needs the thesis (CLAIM-1590,
  certifying insight, uses its inside position) and `complements`
  CLAIM-1461 for the third-remedy rules (CLAIM-1585, CLAIM-1588,
  CLAIM-1591). CLAIM-1584 (unsearched novelty) and CLAIM-1586 (fit is not
  support) are weaker fits, the first a counterfeit of competence and the
  second a coherence-for-fidelity error; leave both, as cheap signals of
  support, and say so in their bodies.
- **Missing members, rather than black sheep.** The threads' central
  claims (CLAIM-1374, CLAIM-1446, CLAIM-1406, CLAIM-1397, CLAIM-1358) and
  the two the endpoint joins (CLAIM-1438, CLAIM-1443) are not on the line,
  by ADR-155's design: the line holds the integration, the topics the
  threads. *Proposal:* leave them off, but the line's view would serve
  better if it listed the claims its members rest on that sit on other
  lines.

---

## Workshop notes

**Members gone through:** 17 of 17. Frontmatter read for all 17;
bodies read for CLAIM-1393, CLAIM-1441, CLAIM-1461 and DISTINCTION-001;
statements and summaries for the rest. Also read for standing: the
thread claims the thesis rests on, ADR-155, the leads advancing the
threads, and THEORY-1339 and THEORY-2330 to THEORY-2332.

**Disclosure.** I opened the polished draft's "Workshop notes" for this
line before drafting, not after, while looking up its leads. I read only
that section. It pointed me to LEAD-306 and to THEORY-2330 to
THEORY-2332, which I then checked on the record.

**Gaps for the record**

- **The line has no question.** A root QUESTION, the assistant's: what
  happens when a bounded evaluator judges by cheap signals and something
  is selected against its verdicts, and what restores it; with CLAIM-1393
  `answers` it. Without it the view's "open questions" is empty and the
  line's open items are borrowed from its threads.
- **The capacity ratio for the inside position** (carried over). A
  QUESTION, the assistant's, bearing on CLAIM-1393 and CLAIM-1460.
- **No lead for the separating test of false insight** (carried over):
  does reinforcement raise felt insight's frequency while lowering its
  accuracy? A LEAD advancing CLAIM-1441 and CLAIM-1460, method reading or
  empirical, the assistant's.
- **No lead for comparing the three positions** by DISTINCTION-001's two
  interventions (carried over). A LEAD advancing DISTINCTION-001 and
  CLAIM-1461.
- **The relations the black-sheep section proposes**: CLAIM-1484
  `complements` CLAIM-1498; the style claims linked to CLAIM-1393 or
  CLAIM-1461.

**For the owner**

- The status of CLAIM-1393 (the promotion candidate) and DISTINCTION-001.
- The three joins (CLAIM-1461 to CLAIM-1463) and eight style claims are
  the assistant's; adopting them is yours.
- **Candidate claim:** that the style claims are the line's remedies
  applied, the third remedy above all. This is my reading; no relation
  carries it except CLAIM-1589's.
- **Candidate claim:** that CLAIM-1484 and CLAIM-1498 are the two
  channels of one feed loop. My reading.
- Whether a line whose components sit elsewhere by design should show
  them in its view.

**Carried over** from the polished draft's notes: the capacity-ratio
gap, the two missing leads, and the attribution of DISTINCTION-001 and
the joins to the assistant. Its "plurality as the third remedy" gap I
judge settled by CLAIM-1461, which names plural rankings. Its
"SYNTHESIS-128 lags" gap no longer applies under ADR-tmprvith.
