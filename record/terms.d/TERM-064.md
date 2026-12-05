---
number: 64
status: Active
formerly:
- TERM-tmp5lqn0
complements:
- TERM-055
- TERM-034
- TERM-092
title: 'legibility'
statement: >-
  legibility, of a distinction to an observer for a task: whether the
  observer, with the rules, categories and resources it actually has, can
  recover the distinction from what it is given and bring it to bear on the
  task; a relation among a representation, an observer's rule class, its
  resources and a task, bounded above by what the source makes possible for
  an ideal receiver, and directed, since what is legible to a governing
  institution and what of its governing is legible to others are different
  relations
version: 8
history:
- version: 2
  date: '2026-10-21'
  note: >-
    The readings of 2026-10-21 added. The usable-information literature is
    now held (Xu et al., THEORY-846, THEORY-840); Scott is held
    and Unavailable; Hayek, Espeland and Sauder, Kleinberg and Raghavan,
    Perdomo et al., James et al., McCombs and Shaw, Barnehl and Schumacher
    and Hyzen et al. are cited where they bear on the regime, the
    direction, the stages, the cost to the observed and the line from
    salience. The definition is unchanged.
- version: 3
  date: '2026-10-21'
  note: >-
    The regime is no longer identified with Π_{o,B}: it also governs what
    is observed and recorded and the categories that organize it (owner's
    second review of 2026-10-21). Adopted: status Proposed → Active.
- version: 4
  date: '2026-10-29'
  note: >-
    Note of 2026-10-29 added, from the reading of Cover
    (NOTE-1384): a judgment can be legible and taken up and
    still not be executed. The term is unchanged.
- version: 5
  date: '2026-11-12'
  note: >-
    Draws on THEORY-836 ("a method for the second direction from
    output alone"), THEORY-840 ("the score can be estimated from
    samples with a stated error"), THEORY-842 ("McCombs and Shaw
    measure salience in exactly this sense") and THEORY-846 ("That
    legibility is not monotone in refinement is their failure of
    the data-processing inequality"). First application of
    draws_on (ADR-095). No other change.
- version: 6
  date: '2026-11-14'
  note: >-
    Draws on THEORY-1342, from the reading review of 2026-11-14 (by
    topic, part B). The note of 2026-11-02 uses its factorization of
    attention: "Each head's QK circuit is a bounded observer selecting
    among sources ... The OV circuit is what the selection transports",
    citing Vaswani et al.'s compatibility function and values (eq. 1),
    and "The separation is exact only with attention patterns frozen",
    which is the reading's "the separation holds only with the input,
    and so the pattern, held fixed". No other change.
- version: 7
  date: '2026-11-15'
  note: >-
    Note of 2026-11-15 added: seven readings on concept erasure support the
    term's relational form where it is measured, a concept being erased only
    for some class of observers; two qualifications, that the observer's
    errors shape what is erased and that a strong observer may supply a
    distinction rather than recover it, are left open. The definition is
    unchanged.
- version: 8
  date: '2026-11-25'
  note: >-
    Gains the lines self-correction (atlas scope 10); scholarly-publishing
    (atlas scope 15) under ADR-146: the entry is in that scope's core
    fiber in the hyperarticle atlas v0.3 (scratch/atlas/atlas-v0.3.md),
    and each atlas scope is documented as a line. No other change.
tags:
- epistemology
- information-theory
- society-and-governance
date: '2026-10-21'
line:
- distributed-agency
- self-correction
- scholarly-publishing
summary: >-
  The owner's, U22 of the exchange of 2026-10-20: "a theme we seem to be
  touching on that I'm not sure is laid out clearly in our current account
  is the role of legibility". A22 defined it and proposed three TERMs; one
  is filed, with the regime and the direction in its body. Its formal core
  is [CLAIM-199](../claims.d/CLAIM-199.md)'s usable information. [CLAIM-081](../claims.d/CLAIM-081.md) holds the record's earlier
  use. Adopted by the owner on 2026-10-21. It recurs through A23 to A27.
draws_on:
- THEORY-836
- THEORY-840
- THEORY-842
- THEORY-846
- THEORY-1342
---
<!-- inactive-ok-file: CLAIM-553 — Proposed; cited in the note of 2026-11-07 -->
<!-- inactive-ok-file: CLAIM-620 — filed from the same exchange, Proposed -->
<!-- inactive-ok-file: THEORY-841 THEORY-857 — Proposed; Hayek's argument and James et al.'s bidirectionality, cited as readings that bear on the term, nothing rests on them -->
<!-- inactive-ok-file: LIT-1321 LIT-1328 — Unavailable; Scott and Lan, named as works the term's sources lean on that no lawful copy reached -->

# TERM-064: legibility

## Definition

The owner, at U22, quoting A21 ("influencing not just which positions
citizens or officials adopt, but which questions are regarded as
important, which evidence is considered credible, which actors are
recognized as authoritative, and which alternatives appear politically
available"): "a theme we seem to be touching on that I'm not sure is laid
out clearly in our current account is the role of legibility". A22:
"**Legibility concerns which distinctions an observer or governing
organization can recognize, interpret, and bring to bear on its decisions
under the conditions in which it actually operates.**"

**The formal core is [CLAIM-199](../claims.d/CLAIM-199.md)'s.** "a given receiver's access is usable
information relative to the rules it can apply, which a garbling can raise
for that receiver but never above what the source makes possible." Its
example, which A22 §2 used: with X = (X₁, X₂) fair and independent and
Z = X₁ ⊕ X₂, a receiver that reads one coordinate gets Z with accuracy
1/2 from X and exactly from the rendering V = X₁ ⊕ X₂ (rechecked). A22:
"legibility need not be monotone in informational refinement for bounded
observers, although ideal information sufficiency remains monotone for a
fixed target." [CLAIM-199](../claims.d/CLAIM-199.md)'s ceiling is the bound in the title.

**One operationalization.** A22 §2 gave a task-relative score,

  L_{o,𝒬,B}(T) = −inf_{π∈Π_{o,B}} E[ℓ_𝒬(J, π(T(X)))],

for observer o, task family 𝒬, resources B and permitted procedures
Π_{o,B}. It is [CLAIM-199](../claims.d/CLAIM-199.md)'s "best risk over the rules in a class the
receiver can apply" with the sign turned, and A22 called it "one
**operationalization** of legibility, not an exhaustive philosophical
definition", with a caution that belongs to the term: "the loss function
and task family must be specified independently; otherwise whoever
controls the scoring criterion also controls what counts as legible."

**The usable-information literature,** read on 2026-10-21 (Xu et al.,
[LIT-1309](../literature.d/LIT-1309.md), [NOTE-1048](../notes.d/NOTE-1048.md)). Under log loss the score is their
V-information, with Π_{o,B} the predictive family V. That legibility is not
monotone in refinement is their failure of the data-processing inequality,
and the XOR example holds for their linear families as well as for the
one-coordinate receiver ([THEORY-846](../theory.d/THEORY-846.md)). The ceiling in the title holds
in risk as stated; written in V-information it needs the family's
input-free predictions to include the target's marginal, and without that
V-information can exceed Shannon information ([THEORY-846](../theory.d/THEORY-846.md)). For a
family of bounded complexity the score can be estimated from samples with
a stated error ([THEORY-840](../theory.d/THEORY-840.md)). Xu et al.'s §6.4 sharpens A22's caution:
what is not usable by one family can be usable by another, so the score is
relative to the family named ([NOTE-1048](../notes.d/NOTE-1048.md)).

**A cost stated in 1945.** Hayek ([LIT-1337](../literature.d/LIT-1337.md), [NOTE-1036](../notes.d/NOTE-1036.md)): statistics
are made "by lumping together, as resources of one kind, items which differ
as regards location, quality, and other particulars, in a way which may be
very significant for the specific decision", so a central planner reading
them cannot take those circumstances into account ([THEORY-841](../theory.d/THEORY-841.md), an
argument from examples, Proposed).

**The regime.** A22 §4's "legibility regime" ("Attention, categories,
representation, available evidence, interpretive resources") is the
maintained organization of observation channels, classifications,
attention and interpretive procedures through which distinctions become
accessible and usable to specified observers. It is wider than Π_{o,B}.
It governs what gets observed and recorded and which categories organize
it, which set the inputs T(X) an observer has, as well as which procedures
are available, which is Π_{o,B}, and which evidence reaches an evaluator.
[CASE-124](../cases.d/CASE-124.md) gives it a state of its own, with dynamics the two-variable
model lacks ([CLAIM-400](../claims.d/CLAIM-400.md)). It stays distinct from epistemic standing,
whether a recognized distinction receives credibility or authority. A22
proposed the regime as a TERM of its own; it is filed here, in the body.
(Wording of the owner's second review of 2026-10-21, which corrected an
earlier version that identified the regime with Π_{o,B}.)

Three readings of 2026-10-21 bear on it. Espeland and Sauder's
commensuration is such a regime, in their words "the relations of
relevancy and irrelevancy, visibility and invisibility, that are
conferred"; and "Because numbers decontextualize so thoroughly, they
invite recontextualization": law firms reuse a school's rank as an
interview threshold, legibility to an observer the measure was not built
for ([NOTE-1050](../notes.d/NOTE-1050.md)). Kleinberg and Raghavan give the formal case of A25's
worry that a shared regime costs organizational diversity: a more accurate
shared algorithm can be each firm's best choice and still lower welfare
([THEORY-835](../theory.d/THEORY-835.md)). Perdomo et al. treat a regime that reshapes what it
reads: its stable point is self-consistent for the world its own use
makes, not optimal ([THEORY-861](../theory.d/THEORY-861.md)).

**The direction.** A22 §3 and §7: "Society legible to an institution"
("Who can be classified, monitored, taxed, served, regulated, or
sanctioned?") against "Institution legible to society" ("Who made a
decision, on what evidence, through which authority, and how can it be
challenged?"). "The two can vary independently." A22's "governance
legibility" is the second direction. It is the same relation with observer
and observed exchanged, not a further concept.

James et al. ([NOTE-1041](../notes.d/NOTE-1041.md)) show the directions crossing: remedies
offered as legibility of the institution, access and transparency,
delivered as legibility of its subjects, "down" to the powerful and, under
Robo-debt's reverse onus, demanded of the governed ([THEORY-857](../theory.d/THEORY-857.md),
Proposed). Barnehl and Schumacher's measure is a method for the second
direction from output alone, an outlet placed between regime-owned and
opposition poles ([THEORY-836](../theory.d/THEORY-836.md)); whoever chooses the poles and the
topics controls what counts, A22's caution again.

**Stages.** A22 §1's five, existence, observability, legibility, standing
and practical efficacy, extend two the record holds: [CLAIM-296](../claims.d/CLAIM-296.md)'s has,
knows and can deploy, and [CLAIM-349](../claims.d/CLAIM-349.md)'s access, authority and action. This
term is the third of the five. Hyzen et al. ([NOTE-1035](../notes.d/NOTE-1035.md), skimmed) are
a third source with the shape, from the receiver's side: literacies "turn
availability into access", and critical skills "turn access into knowledge
acquisition". Their stages are an individual's, not an organization's.

**Where the record already used the word.** [CLAIM-081](../claims.d/CLAIM-081.md): "a message can
become more legible while becoming less informative about what originally
happened"; [CLAIM-270](../claims.d/CLAIM-270.md) is that claim's general content, filed after it.
[CLAIM-225](../claims.d/CLAIM-225.md): "[CLAIM-081](../claims.d/CLAIM-081.md)'s legibility is not a task in the manuscript's
family Q". [NOTE-649](../notes.d/NOTE-649.md) names Scott's legibility, by way of Farrell et al.
([LIT-848](../literature.d/LIT-848.md)), and finds "nothing new is added" to it there. Scott's *Seeing
Like a State*, which A22 and A25 lean on, is held as [LIT-1321](../literature.d/LIT-1321.md) and
Unavailable: no lawful copy was reached on 2026-10-21.

## What it is not

A22 §8's table:

| Not equivalent to | Reason |
|---|---|
| Truth | A false interpretation can be readily understood |
| Information preservation | A lossy representation may be easier for a bounded observer to use |
| Observability | A signal can be detected without its significance being understood |
| Salience | Something prominent may remain unintelligible (McCombs and Shaw measure salience in exactly this sense, [THEORY-842](../theory.d/THEORY-842.md)) |
| Credibility | An understandable assertion need not be believed |
| Practical authority | A recognized concern may still lack influence |
| Transparency | Disclosure does not guarantee understanding, usable access, or accountability |

Beside it:

- **Not operational availability** ([TERM-055](TERM-055.md)), which it complements.
  Availability is whether a resource is deployed for a task in time, given
  the cue. Legibility is whether a distinction can be recovered with the
  rules in hand. A situation can be legible and the resource it calls for
  unavailable, or the reverse.
- **Not fidelity** ([TERM-034](TERM-034.md)), which it complements. Fidelity is what a
  representation preserves for an interpreter. Legibility can rise as
  fidelity falls ([CLAIM-081](../claims.d/CLAIM-081.md)). A22: an account "can also become both more
  legible and more accurate. The two dimensions must be assessed
  separately."
- **Not free to the observed.** A25 §3: "**The party benefiting from
  increased legibility need not be the party paying to become legible.**"
  A score of the observer's performance does not show the cost to those
  who are made legible, and the description adequate for an institution
  can merge what its members need told apart ([CLAIM-348](../claims.d/CLAIM-348.md)). Espeland and
  Sauder's schools pay, in brochures and staff time, to be made legible to
  applicants and raters ([NOTE-1050](../notes.d/NOTE-1050.md)). Lan's version of the point, which
  A25 cited, stays unchecked ([LIT-1328](../literature.d/LIT-1328.md), Unavailable).
- **Not visibility to someone who can act.** A25 §5: "**An institution can
  make a contribution intelligible without making it visible to anyone in
  a position to respond.**" What is legible may still lack authority, which
  is [CLAIM-349](../claims.d/CLAIM-349.md)'s step.

## What it would add, and what would settle it

It names the step between preservation (what survives a representation)
and authority (what acquires influence), which the record has as separate
claims. A22 §4 put it inside the interpretation–authority loop: "Authority
can affect not merely how evidence is interpreted, but which facts become
legible enough to count as evidence at all." Whether that is a new arrow
of the loop or [CLAIM-340](../claims.d/CLAIM-340.md)'s κ′ is [QUESTION-253](../questions.d/QUESTION-253.md). [CLAIM-404](../claims.d/CLAIM-404.md) is
stated in this term.

Settled by the owner's adoption, and by a choice A22 left open: whether
the term takes the task-loss form above or stays qualitative.

## Note of 2026-10-29: legible, taken up, and not executed

Cover's "Violence and the word", [LIT-1601](../literature.d/LIT-1601.md), read in [NOTE-1384](../notes.d/NOTE-1384.md), adds the
step after legibility and uptake. The record's accounts are about whether
a distinction or a contribution reaches an institution and is taken up by
it. Cover asks whether the institution's judgment then becomes an act on
bodies, through others who must be willing to act on it. A judgment can
be legible and taken up and still not be executed. In [CASE-176](../cases.d/CASE-176.md) the
legibility of a claim to an enforcer stood in for its validity; Cover's
warden, choosing which paper to obey, is the same relation seen from the
enforcer's side. The term is unchanged.

## Note of 2026-11-02: QKV, MVC and legibility

In the exchange "Assess SDT Coverage" (2026-11-02) the owner wrote "has me thinking about QKV and model-view-controller"
(U23), then "sounds like we're moving towards nucleation's account of
legibility" (U24). The link is right and new.

- **Model–View–Controller.** Reenskaug's note of 1979-12-10 (doi
  10.5281/zenodo.3676092, checked through DataCite) names the triad for a
  user interface. The View is a maintained presentation of a model to the
  party that acts on it. In the note the controller handles the user's
  input and arranges views; the user, outside the triad, decides. A23
  mapped the Controller to a decider, which is loose. The note is not
  registered, because the vocabulary has no topic for software design.
- **Attention.** Each head's QK circuit is a bounded observer selecting
  among sources, an observer's rule class realized in an architecture. The
  OV circuit is what the selection transports. "QK" and "OV circuit" are
  Elhage et al.'s terms; Vaswani et al. speak of a compatibility function and
  values (eq. 1) (Vaswani et al.,
  [LIT-1959](../literature.d/LIT-1959.md); Elhage et al., [LIT-1534](../literature.d/LIT-1534.md); [THEORY-988](../theory.d/THEORY-988.md)). The separation is
  exact only with attention patterns frozen.

So routing against transport, and presentation against model, both separate
what can be recognized from what it then moves. That is this term's
legibility, apart from efficacy. The structure is the same; the mechanism is
not shown to be. A23's "capture of the view" is [CLAIM-404](../claims.d/CLAIM-404.md)'s informational
route and [CASE-123](../cases.d/CASE-123.md), and A24's "legibility capture" is [CLAIM-342](../claims.d/CLAIM-342.md). A24's new
question, how much controllable state is legibly controllable, is answered
by [TERM-085](TERM-085.md)'s note of 2026-10-31.

The term is unchanged.

## Note of 2026-11-07: the record's accounts surveyed, from the second share of "Individuation, Possibility, and Disposition"

The owner's U26 asked what the framework holds on the legibility of distinctions. A58 surveyed this term rightly: the operationalization, the regime, the direction and the XOR case. Its stage box adds correctability ([TERM-085](TERM-085.md)) as a sixth stage, the step this term's note of 2026-10-29 records. It replaces the fourth stage, standing, with "Interpretive significance". A56's "allowed to matter" is the better reading. A58 omits [CLAIM-403](../claims.d/CLAIM-403.md)'s ladder and the owner's [CLAIM-553](../claims.d/CLAIM-553.md), whose legibility factor is this term applied to observed intervention. The synthesis it closes with is filed as version 2 of [CLAIM-620](../claims.d/CLAIM-620.md). The term is unchanged.

## Note of 2026-11-15: erasure is relative to a class of reader

<!-- inactive-ok-file: THEORY-1910 THEORY-1888 THEORY-1870 THEORY-1878 THEORY-1909 THEORY-1911 THEORY-1886 — Proposed; the concept-erasure readings of 2026-11-15, cited as cases of the term, nothing here rests on them -->

Seven readings on concept erasure, from the continuation of "Explain String Theory", support the term's relational form in a setting where it is measured. A concept is "erased" only for some class of observers.

- After iterative nullspace projection, no linear classifier recovers gender from GloVe vectors above chance (49.3%), but a one-hidden-layer MLP recovers it at 85.0% (Ravfogel et al. 2020, [LIT-2619](../literature.d/LIT-2619.md), [THEORY-1910](../theory.d/THEORY-1910.md)).
- Property information removed at one BERT layer is partly decodable again at later layers (Elazar et al. 2021, [LIT-2621](../literature.d/LIT-2621.md), [THEORY-1888](../theory.d/THEORY-1888.md)).
- Goodfire's five-level hierarchy (reuse the probe, refit it linearly, fit a nonlinear one, probe another layer, use another model) is an explicit ladder of observer classes. "Remained monitorable" means legible to some rung. Their remark that "probes only need to be as powerful as the remainder of the model" is an upper bound on the class needed, close to the term's bound by what the source makes possible (Fel, Kowal et al. 2026, [LIT-2620](../literature.d/LIT-2620.md), [THEORY-1870](../theory.d/THEORY-1870.md)).
- In unlearned language models, the output channel leaks almost nothing, while a probe trained per layer recovers forget-set content (Reisizadeh et al. 2026, [LIT-2628](../literature.d/LIT-2628.md), [THEORY-1878](../theory.d/THEORY-1878.md)).
- In diffusion models, concepts hidden from text attacks come back under inpainting, noise or classifier guidance (Lu et al. 2025, [LIT-2641](../literature.d/LIT-2641.md), [THEORY-1909](../theory.d/THEORY-1909.md)). A trigger planted before erasure is illegible to the erasure's own bounded search (Braun et al. 2026, [LIT-2637](../literature.d/LIT-2637.md), [THEORY-1911](../theory.d/THEORY-1911.md)).

Two qualifications go beyond what the term says. First, the observer's errors also shape what is erased, not only its class: a concept probe leans on correlated task features, so removal guided by it damages the task and leaves the concept (Kumar, Tan & Sharma 2022, [LIT-2653](../literature.d/LIT-2653.md), [THEORY-1886](../theory.d/THEORY-1886.md)). Second, a strong enough observer may supply a distinction rather than recover it. Lu et al. name this limit, and it applies to Reisizadeh et al.'s forget-trained probes. The term has no place for an observer that induces the distinction it reports. The readings leave open whether that belongs to legibility or to a separate notion. None of them changes the definition. No status change.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', U27 and A42

<!-- inactive-ok-file: CLAIM-1251 CLAIM-1296 CLAIM-1268 CLAIM-1225 — Proposed; filed from U27 and A42 of the exchange 'Memes, Contracts, and Systemic Normativity' -->

The owner's U27 asks the record to account for "the vulnerability of
legibility as a control surface for imposing coercive domination"
([CLAIM-1251](../claims.d/CLAIM-1251.md)). A42 §1 starts from this term's direction ("It explicitly
recognizes that the two can vary independently") and crosses the two
directions into four regimes, from "Protected autonomy" to "Surveillance
asymmetry"; the grid is a labelling of the direction, not filed apart. It
reads the term rightly, including that Scott "remains unavailable there".
Three uses follow. A42 §2's control surface, "the set of distinctions about
a process that another process can use to make consequential interventions
upon it", is this term's legibility to a governor for the task of
intervening ([CLAIM-1296](../claims.d/CLAIM-1296.md)). A42 §9 applies the term's score to two task
families, justified and unjustified, L₊(M) and L₋(M) ([CLAIM-1225](../claims.d/CLAIM-1225.md)).
And A42 §5's monitoring that produces the conformity it records
([CLAIM-1268](../claims.d/CLAIM-1268.md)) is a case of the observer this term, by its note of
2026-11-15, "has no place for": one that induces the distinction it
reports. Bearing: applications and one instance of the open point. The
term is unchanged. The wording of this note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call.

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A8 §2 and A9's opening

A8 §2 says the KDE result (that changing the estimand changes the optimal
bandwidth) "bears directly on Nucleation's distinction between
information availability and effective legibility". The phrase
"effective legibility" is from ChatGPT's earlier manuscript sketch, not
the record's. The record's term is this one: legibility, bounded above by
what the source makes possible for an ideal receiver. A9 opens with what
it calls "the strongest new insight": "resolution is not merely a
property of a representation. It is a relationship among a phenomenon,
an observer, an evaluative purpose and the resources available to
conduct an activity." That is this term's relational form, a
representation, an observer's rule class, its resources and a task,
carried over to resolution. It adds the word and no new relatum. The
bandwidth result, filed in this batch as [CLAIM-tmpmgmr0](../claims.d/CLAIM-tmpmgmr0.md), is a
statistical instance of the term's task-relativity. There, data and
estimator are fixed, and the best resolution turns with the task. The
term is unchanged. The note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call. No status change.
