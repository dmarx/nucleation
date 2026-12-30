---
number: 341
status: Active
formerly:
- CLAIM-tmpq9do8
title: 'The lucid loop runs judgement to observation'
short_label: "Lucid loop skips action"
statement: >-
  The loop that keeps a lucid agent's model in touch with what it models
  runs between judgement and observation: each judgement reshapes the
  observer whose later observations it then judges, and action on the world
  is not part of that loop, so active inference's action–perception cycle
  misplaces where the agent is active
version: 5
history:
- version: 3
  date: '2026-10-29'
  note: >-
    Sixteenth status review (ADR-057). THEORY-593 and THEORY-454 moved
    from grounds to corroborated_by (ADR-058). The loop is CLAIM-297's
    circuit, and the two readings are cited as instances of an observer
    shaped by earlier cognition, in perception and in working memory.
    The section "Evidence that judging changes the judge" already says
    the record had no evidence from outside its exchanges that judging
    changes the judge until it registered Feldman and Lynch. CLAIM-337
    and CLAIM-339, which object to this claim in its body, now say so in
    objects_to, and the note of 2026-10-29, "filed with its
    concessions", names them. Promoted at the status review's ruling
    (the owner delegated these rulings): its premises CLAIM-297 and
    CLAIM-275 are Active, its grounds are readings of the literature and
    the Active THEORY-419, both objections are written in, and nothing
    in the record meets its defeated_if. CASE-107's completely locked-in
    evidence is a hypothesis about contingency, not a showing that lucid
    judgement fails. The claim is unchanged.
- version: 4
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: "endorse" in TERM-053's sense now
    reads conferral (TERM-103) or grant (TERM-101). The
    content is unchanged.
- version: 5
  date: '2026-11-11'
  note: >-
    The quotation of CLAIM-297's circuit read "endorsement", which
    CLAIM-297 has read "conferral" since its ADR-070 revision of
    2026-11-04; it now quotes CLAIM-297 as it stands. The Di Paolo rival
    cited THEORY-628, whose argument was split into THEORY-1166 (what Di
    Paolo argues, Active) on 2026-10-29; the rival cites what he says,
    so it now cites THEORY-1166, as CLAIM-339 did. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  Either of two results. (a) Perceptual or retrieval learning that changes
  what an agent individuates or can retrieve shown to need contingency
  between action and outcome: with action and its outcomes held fixed,
  the agent's own judgements, made without feedback, leave the observer
  unchanged. (b) Lucid judgement shown to fail when every contingency
  between intention and outcome is removed while consciousness is
  otherwise preserved, by evidence that does not itself restore such a
  contingency (CASE-107). Not defeated by a redescription of the loop
  as mental action and structure learning inside one generative model
  (CLAIM-337), which concedes that action on the world is not part
  of it and contests only where the boundary is drawn. Not defeated by a
  showing that action matters for building the model, or that agents
  usually act.
tags:
- cognition
- agency
- probabilistic-modeling
date: '2026-10-16'
line:
- distributed-agency
- pragmatic-transport
- will-organization
rests_on:
- CLAIM-297
- CLAIM-275
grounds:
- LIT-1181
- THEORY-419
- LIT-1196
- LIT-1188
complements:
- CLAIM-342
- CLAIM-447
- CLAIM-460
uses:
- TERM-026
- TERM-039
summary: >-
  The owner's, U1 of the exchange of 2026-10-16: Friston's free-energy
  approach is "generally correct, but the cybernetic model is wrong";
  action can be cut out of the loop, which decomposes into "Judgement (qua
  measurement that generates interpretations) <--> Observation". At U2 the
  owner held that the pragmatic-transport and will-organization models are
  "both manifestations of the same underlying model". The claim is stated
  in that model's terms, as [CLAIM-297](CLAIM-297.md)'s circuit, and in the diachronic
  form A4 proposed and the owner asked to be filed at U5 ("make the
  revisions"): a judgement need not produce the observation it judges,
  but it reshapes the observer that produces the next one. The sharp edge: the synchronic form, in which each judgement
  produces its own outcome, is not claimed. That is the open route of
  [TERM-039](../terms.d/TERM-039.md) and [CLAIM-127](CLAIM-127.md), and the record demoted it once before
  ([CLAIM-109](CLAIM-109.md)).
---
<!-- pattern-ok-file: retired-citations TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->

# CLAIM-341: The lucid loop runs judgement to observation

## The claim

The owner, at U1: "Friston's 'Free Energy' approach is generally correct,
but the cybernetic model is wrong. Rather than cycling between `Action <-->
Perception`, we can cut 'Action' out of the loop completely and constrain
attention to the internal feedback loop, which decomposes nicely into
`Judgement (qua measurement that generates interpretations) <-->
Observation`, which connects us back to our model and also makes our
complaint with Friston's formulation precise."

The record's model already has this loop. [CLAIM-297](CLAIM-297.md) writes the operator
model as a circuit, "frame → retrieval → interpretation → conferral →
future retrieval policy". It is two coupled processes over a meaning state
x, operator weights w and queries q:

- meaning: x_{t+1} = Σᵢ w_{i,t} P_i(q_t)ᵀ x_t;
- influence: w_{t+1} = G(w_t, x_t, o_t, E_t);
- queries: q_{t+1} = Q(x_{t+1}, w_{t+1}, g).

Read with the owner's terms, the query is the judgement's measurement
context, the operators applied under it are the judgement, and x is the
interpretation it yields. The interpretation, through conferral
([TERM-103](../terms.d/TERM-103.md)) and the next query, fixes what will be retrieved and so what the next judgement
observes. Nothing in the circuit acts on the world. The world enters only
as evidence o_t in the update of influence. [CLAIM-275](CLAIM-275.md) holds the half that
concerns order: an operator can intervene on the meaning canvas before it
has the interpretation its intervention makes available.

"Generates" is read diachronically. A judgement need not produce the
observation it judges. It changes the observer, which produces the later
observations. The record holds this for perception: perceptual learning
can install frames that change which objects a perceiver individuates from
the same input, so "cognition can shape the perceptual system over time
while leaving open whether any single percept is cognitively penetrated"
([THEORY-593](../theory.d/THEORY-593.md)). And for cognition: percepts are used only inside a
"cognitive envelope", where working memory holds "recoded, task-dependent
abstractions rather than the percepts themselves" ([THEORY-454](../theory.d/THEORY-454.md)). The
observation the loop runs on is already a product of earlier judgement.

The complaint against active inference is then precise in Pearl's terms
([THEORY-419](../theory.d/THEORY-419.md)). Active inference treats perception as conditioning on
observations that arrive at the blanket's sensory states, and places all
of the agent's influence on what it observes in action, which samples the
data ([LIT-1181](../literature.d/LIT-1181.md), read in [NOTE-960](../notes.d/NOTE-960.md)). The paper states the contrast
itself: "the model (agent) is fixed and the aim is to minimize surprise by
re-sampling the data", and agents "can only act by changing hidden states,
not the sensory mapping per se". The claim holds that the agent's main influence on
what it observes is an intervention on itself, the observer, made by
judging. Action on the world is one further influence. It is not part of
the loop.

## Judgement is not action

The objection that a judgement is itself behaviour ([THEORY-577](../theory.d/THEORY-577.md)), and
so action relabelled ([CLAIM-337](CLAIM-337.md)), is answered by where the judgement
acts. Action, in the active-inference sense, changes external states, which
then change sensory states. A judgement changes the judge's own state, the
canvas and the retrieval policy ([TERM-026](../terms.d/TERM-026.md), [CLAIM-275](CLAIM-275.md)). Both are operations.
What separates them is their target, and the claim is that the loop that
keeps a model in touch closes through the second.

QBism is the sharpest contrast ([LIT-1182](../literature.d/LIT-1182.md), read in [NOTE-955](../notes.d/NOTE-955.md)). It
agrees that a measurement creates its outcome rather than revealing it: "A
measurement does not, as the term unfortunately suggests, reveal a
pre-existing state of affairs. It is an action on the world by an agent
that results in the creation of an outcome — a new experience for that
agent." But QBism keeps judgement and measurement apart. A judgement is the
agent's state assignment ("a quantum state assignment is also a personal
judgment"). A measurement is "any action an agent takes to elicit a set of
possible experiences", and the agent's "own direct internal awareness of
her own private experience" is the one thing it does not model. Its loop is
judgement, action, experience, update: the action–perception shape this
claim rejects, with the self left out of the measurement. This claim makes
the judgement itself the measurement, and the judge the thing it changes.

## Evidence that judging changes the judge

The record had none from outside its own exchanges until it registered
three works. Two have been read.

- **Feldman and Lynch** ([LIT-1196](../literature.d/LIT-1196.md), read in [NOTE-957](../notes.d/NOTE-957.md)). Measurement
  creates state, not only a response: "If the researcher asks a question
  about attitude (or belief, intention, etc.), and no such cognition
  already exists, the measure creates one". And the diachronic form is
  explicit: "Once the answer has been computed, it can be retrieved to
  answer subsequent questions". This is the route [TERM-039](../terms.d/TERM-039.md) and [CLAIM-127](CLAIM-127.md)
  leave open, an arrow from the context into the interpreter's state,
  argued in classical terms. Three limits:
  - the paper has no data of its own and calls its account speculative;
  - it values the created state mainly for its effect on behaviour;
  - it gives judgement no special place: "all real-world experiences with
    an object have the potential to shape subsequent responses to it".
- **Slovic** ([LIT-1187](../literature.d/LIT-1187.md), read in [NOTE-949](../notes.d/NOTE-949.md)): preferences are
  "constructed—not merely revealed—in the elicitation process". Every
  result compares elicitation procedures. That shows the measurement
  context entering the response, which is the route A129's graph already
  has. It never follows a constructed preference into a later judgement,
  so it supports the synchronic reading this claim sets aside, not the
  diachronic one it holds. Construction is claimed only for "important,
  complex, and perhaps unfamiliar" options.
- **Morwitz, Johnson and Schmittlein** ([LIT-1189](../literature.d/LIT-1189.md), Unavailable): merely
  asking purchase intent changes later purchasing. Known from the abstract
  only.

All three are classical in mechanism (retrieval, accessibility,
construction) and do not bear on contextuality. Feldman and Lynch is the
one that supports the claim as held.

## What keeps the loop honest

[CLAIM-339](CLAIM-339.md) objects that, without action, the loop confirms itself.
[CLAIM-342](CLAIM-342.md) answers from the model: what anchors the loop is evidence
whose arrival or scoring does not pass through the interpretation it
tests ([CLAIM-330](CLAIM-330.md), [CLAIM-141](CLAIM-141.md)). Action is one source of such evidence, not a
necessary one.

## The synchronic form, not claimed

The stronger reading of U1, in which each judgement produces its own
outcome, is not part of this claim:

- **It is open.** Whether eliciting a judgement changes the interpreter,
  and not only the response, is the route [TERM-039](../terms.d/TERM-039.md) and [CLAIM-127](CLAIM-127.md) leave
  open, to be settled by sequential designs.
- **The record demoted it once before.** [CLAIM-109](CLAIM-109.md) said a frame
  "participates in determining which meaning becomes actual", and it was
  demoted to [CLAIM-009](CLAIM-009.md) when its argument ([ARG-002](../arguments.d/ARG-002.md)) was undercut by
  [CLAIM-041](CLAIM-041.md).
- **Contextuality may not help.** If the synchronic form is to differ from
  classical state change, it needs contextuality. The weak sense is the
  starting point of Contextuality-by-Default, not a finding
  ([THEORY-559](../theory.d/THEORY-559.md)). The sheaf sense cannot arise for one system judged
  context after context ([THEORY-010](../theory.d/THEORY-010.md)). Spekkens's sense can ([QUESTION-067](../questions.d/QUESTION-067.md)).
  The record holds no behavioural evidence of contextuality proper
  ([CLAIM-325](CLAIM-325.md), [THEORY-623](../theory.d/THEORY-623.md)).

## What it does not say

- It does not say action is idle. Every lucid locked-in patient built their
  model while acting ([CASE-107](../cases.d/CASE-107.md)), and the claim is about the loop that
  keeps a built model in touch, not the one that built it.
- It does not reject free-energy minimization. The owner's complaint is
  with the cybernetic diagram, not with the bound. Three readings already
  make the complaint that active-inference models assume perception and
  action rather than deriving them ([NOTE-450](../notes.d/NOTE-450.md), [LIT-598](../literature.d/LIT-598.md), [LIT-615](../literature.d/LIT-615.md)).
- It does not say judgements are quantum measurements ([ARG-002](../arguments.d/ARG-002.md), [CLAIM-041](CLAIM-041.md)).
- It does not deny that active inference can redescribe the loop, as
  mental action on precision together with structure learning, and no
  action on the world ([CLAIM-337](CLAIM-337.md)). That redescription concedes the
  point about action and keeps the disagreement about the diagram.
- It does not file the owner's U2 statement that the two lines are one
  model. It follows that statement in choosing [CLAIM-297](CLAIM-297.md) as the model's
  statement of the loop.

## Rivals

- **Observation and control as one loop through the environment.** [NOTE-121](../notes.d/NOTE-121.md)
  defines an observer by feedback closure, "the observer's outputs must
  alter the environment, which then alters later inputs". The claim denies
  that condition.
- **Meaning from action.** Barrett: "meaning does not trigger action, but
  results from it" ([NOTE-434](../notes.d/NOTE-434.md)). [CLAIM-275](CLAIM-275.md) refuses to fix either order. This
  claim holds that the order through the world is not the one that keeps
  the model in touch.
- **Sense-making from regulation.** Di Paolo: a norm the system itself has
  needs adaptivity, which detects tendencies toward the viability boundary
  "and acts so as to reverse them" ([THEORY-1166](../theory.d/THEORY-1166.md)).
- **Agency defined by action.** Agents are "the systems that would adapt
  their policy were their actions to affect the world differently"
  ([THEORY-527](../theory.d/THEORY-527.md)). On that definition a judge that cannot act is not an
  agent. The claim is about a lucid judge, not about agency.
- **Perceptual control.** Powers: "behavior is the control of input, not
  output", and above the lowest level a system's output "is not a muscle
  force, but a reference level" for the level below ([LIT-1180](../literature.d/LIT-1180.md), read in
  [NOTE-963](../notes.d/NOTE-963.md)). In that paper every loop closes through the environment,
  down to the spinal systems that control muscle effort. But the theory's
  first statement has a loop with no action: an "imagination connection"
  by which a reference signal returns as the system's own perception, so
  that the system can "plan an action 'mentally' without actually
  performing it" ([LIT-1188](../literature.d/LIT-1188.md)). That loop is self-satisfying, since the
  "match" is "automatically ensured". It is the synchronic form this claim
  does not claim. Powers adds the anchor problem in the same passage: the
  hierarchy "could not perform very reliably" if its actions were
  "completely 'short-circuited'" by it, and Part II lists switching a
  system "entirely to the imagination-connection" as one of the ego's
  defences ([LIT-1197](../literature.d/LIT-1197.md)). Unlike the 1973 paper, 1960 does reshape the
  observer. The reorganizing system's first act is to build new perceptual
  input functions, "tentative definitions of new variables", driven by
  error in bodily intrinsic signals, "measures of a set of physiological
  states" ([NOTE-954](../notes.d/NOTE-954.md)). And Part II tests a change to the observer by
  imagining: a golfer drops a new idea because "a moment spent imagining
  doing so would reveal" the conflicts it makes ([NOTE-959](../notes.d/NOTE-959.md)). So
  perceptual control theory has both of the claim's ingredients. The
  imagination loop changes nothing in the perceiver. Reorganization
  changes the perceiver, but is driven by bodily error, not by judgement.
  The claim's loop, judgement reshaping the observer, falls between them.
  The reorganizing system's inputs may include "mean error signal in the
  hierarchy", a scoring signal the learned hierarchy does not set, which
  is [QUESTION-121](../questions.d/QUESTION-121.md)'s candidates 2 and 4.
- **The epistemic cut.** Pattee ([LIT-1190](../literature.d/LIT-1190.md), read in [NOTE-952](../notes.d/NOTE-952.md)) does
  not put measurement first. Measurement and control are converses:
  "measurement transforms physical states to symbols in memory, while
  memory-stored controls transform symbols to physical states", and "control
  of construction came first". So he belongs with the rivals that keep
  action, here control, in the loop. Two of his points still bear. Semantic
  closure, in which the reader of the symbols is built from them, has the
  shape of this claim's diachronic loop. And his condition for objectivity,
  that measurement must not influence the laws it measures, is close to
  [CLAIM-342](CLAIM-342.md)'s anchor.

## Note of 2026-10-18: two appearances in the exchange of 2026-10-17, one beyond what Slovic shows

**A21 §14, a recursive judgment model.** A21 wrote

  j_t = J(x_t, c_t, n_t),  c_{t+1} = F(c_t, j_t, a_t, w_t),  n_{t+1} = G(n_t, j_t, feedback_t),

and: "The judgment is both an output of the current evaluative organization
and a possible input to its future organization." That is this claim's
loop, a second appearance, in the normative setting, and A21 cited the
counter ([CLAIM-337](CLAIM-337.md)) and not this claim. A21 drew the counter's warning
correctly: "recursive cognition and internally generated policy changes are
not automatically evidence of distinctive volitional authorship." Two
differences from this claim. A21's context update takes the action a_t, so
its loop runs through action, which this claim denies is needed. And it
adds an update of the standards n, which this claim does not have; that
part is the will-organization line's revisable governance, and A21 §14's
"our multiscale theory cannot always assume a fixed normative target" is
[QUESTION-112](../questions.d/QUESTION-112.md)'s moving decision family.

**A37, a dynamic reading of Slovic.** A37 linked [NOTE-949](../notes.d/NOTE-949.md) to this claim and
concluded that "an endorsement mechanism may not be aggregating fixed
preferences. It may be **participating in the production of the
preferences it aggregates**", with the cycle context → local preference
construction → endorsement → future context. The link is the record's, and
the cycle is this claim's diachronic form. But this claim's own limit on
Slovic stands: every result "compares elicitation procedures", and Slovic
"never follows a constructed preference into a later judgement, so it
supports the synchronic reading this claim sets aside, not the diachronic
one it holds." The step from constructed preference to future context is
A37's, not Slovic's. Feldman and Lynch ([LIT-1196](../literature.d/LIT-1196.md)) remain the one reading
that supports it.

The status is unchanged.

## Note of 2026-10-21: the loop re-derived as governance of the observer

A16 §8 of the exchange of 2026-10-20, "Governance of the observer",
re-derived this loop ("**The governor may partly determine the evidence on
which future governance decisions depend**") without citing it, and
without [CLAIM-330](CLAIM-330.md) and [CLAIM-340](CLAIM-340.md), which say when it is self-confirming. Its
"first-order" and "second-order epistemic adequacy" (preserving the
answers to a fixed query family, against preserving how the family is
selected) appears once. The exchange took the loop on to institutions in
[CLAIM-404](CLAIM-404.md).

## Note of 2026-10-29: filed with its concessions

Two counters object to this claim, and its text already says what it grants
each.

- [CLAIM-339](CLAIM-339.md), that a loop cut off from action loses one route for evidence
  it did not select. "What keeps the loop honest" grants it: action is one
  source of such evidence, not a necessary one. [CLAIM-342](CLAIM-342.md), Active, answers
  the rest.
- [CLAIM-337](CLAIM-337.md), that the loop is active inference's action and perception one
  Markov blanket inward. "Judgement is not action" answers its premise that
  a judgement is behaviour by where the judgement acts. "What it does not
  say" grants that active inference can redescribe the loop as mental
  action, precision and structure learning with no action on the world.
  The claim keeps the disagreement about the diagram, which [CLAIM-337](CLAIM-337.md)
  itself says is all the redescription leaves.

## Note of 2026-12-08: the exchange "Susan Hurley Themes", A1 §2

A1 §2 gives Hurley's *Consciousness in Action* (1998, registered Deferred
in this filing) as an attack on the "classical sandwich" in which
"perception and action are mutually dependent rather than merely
sequential". As A describes it, unread, that is the action–perception
coupling this claim cuts out of the loop that keeps a model in touch, and
the most direct challenge to it among the works the exchange names; A did
not connect them. The filing's reader found the bearing. When the book is
read, the note to file is whether Hurley's interdependence is a claim about
where the agent is active (against this claim) or about what perception
consists in (which this claim leaves open, as it leaves open the
synchronic form). The wording is the assistant's (Claude, in this
session).

## Note of 2026-12-08: Hurley (2008), read

[LIT-3757](../literature.d/LIT-3757.md), read in [NOTE-2466](../notes.d/NOTE-2466.md) (the shared circuits model, not the 1998
book [LIT-3739](../literature.d/LIT-3739.md), which the note above waits on). **A parallel, no relation.**
The paper restates Hurley's attack on the "classical sandwich" (pp. 2, 19),
and on the question the note above leaves for the book it answers for
this paper at least: the interdependence is about what perception consists
in at the subpersonal level, not where the agent is active. "Perception
and action arise from and share this fundamental informational dynamics"
(p. 12), and "perception and action don't map, respectively, onto input
and output" (p. 13). On the note above, that is the reading this claim
leaves open. Whether the book says more is still for its reading. No
change. The wording is the reader's (Claude, in this session).
