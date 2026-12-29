---
number: 63
status: Proposed
status_note: >-
  On 2026-10-29: It rivals TERM-044, which is Active, and the test that
  would choose between them has not been run. No measure of closure, of
  normativity, or of interactional asymmetry independent of how the
  modeller splits parameters from variables has been applied to a
  protocell model, an evolved robot controller and a homeostat
  (THEORY-071's promote_when). The other route is the owner's ruling
  that the two are complementary dimensions, which would also retitle
  this term away from the unqualified "agent".
formerly:
- TERM-tmp3p5ss
title: 'agent (Barandiaran et al.)'
short_label: "Agent (Barandiaran)"
statement: >-
  agent, as an individual that is the active source of modulations of its
  coupling with its environment and regulates them against norms its own
  organization sets (Barandiaran, Di Paolo and Rohde)
version: 3
history:
- version: 2
  date: '2026-10-29'
  note: >-
    used_by CLAIM-418 removed by the fifteenth status review (ADR-057):
    CLAIM-418 is stated in TERM-044 and TERM-072 and only checks that it
    also holds under this term, so its uses edge to this term was
    dropped. The definition and status are unchanged.
- version: 3
  date: '2026-11-12'
  note: >-
    Draws on THEORY-071 ("THEORY-071, from Barandiaran, Di Paolo
    and Rohde"), THEORY-583 ("Not a homeostat") and THEORY-801
    ("Not TERM-044's third test"). First application of draws_on
    (ADR-095). No other change.
tags:
- agency
- philosophy-of-biology
- individuation
date: '2026-10-21'
line: distributed-agency
summary: >-
  [THEORY-071](../theory.d/THEORY-071.md)'s three conditions ([LIT-566](../literature.d/LIT-566.md), read in [NOTE-458](../notes.d/NOTE-458.md)) as a candidate
  definition of "agent" beside [TERM-044](TERM-044.md). The owner at U11 of the exchange
  of 2026-10-20 asked for "(potentially competing) TERM entries"; A11's
  worked example was this one ("This entry could have `rivals: [TERM-044]`
  once filed"), and A12 and A14 kept it. It rivals [TERM-044](TERM-044.md) because the
  two give different verdicts on cases the record holds: the thermostat
  with its designers and a trained policy's training process pass [TERM-044](TERM-044.md)
  and fail here. Proposed: recorded, not adopted. [THEORY-071](../theory.d/THEORY-071.md)'s own
  promotion test would settle it.
draws_on:
- THEORY-071
- THEORY-583
- THEORY-801
---
<!-- pattern-ok-file: retired-citations CLAIM-155, CLAIM-157, CLAIM-167, CLAIM-168, CLAIM-170, THEORY-801 — Proposed; the claims stated in TERM-044 and the wider reading of its third test, named as unchanged -->
<!-- pattern-ok-file: retired-citations THEORY-071, THEORY-583 — Proposed; the reading this definition is taken from and a rival account of the self, cited as open -->
<!-- pattern-ok-file: retired-citations CLAIM-174, CLAIM-367 — Proposed; the test TERM-044 is defined by and the claims behind the differing verdicts, open -->

# TERM-063: agent (Barandiaran et al.)

## Definition

[THEORY-071](../theory.d/THEORY-071.md), from Barandiaran, Di Paolo and Rohde ([LIT-566](../literature.d/LIT-566.md)). A system is an
**agent** on this definition when:

1. **Individuality.** It distinguishes itself from its environment, with no
   observer doing it. Here that means organizational closure
   ([TERM-070](TERM-070.md)).
2. **Interactional asymmetry.** It is the active source of modulations of
   its coupling with the environment.
3. **Normativity.** It regulates that coupling against norms its own
   organization sets.

A11's form: "A system qualifies as an agent under this criterion when its
own maintained organization establishes conditions of continued
functioning and actively modulates its coupling with the environment in
accordance with those conditions."

**Why it rivals [TERM-044](TERM-044.md), and does not complement it.** The two give
different verdicts on cases the record already holds:

- **The thermostat with its designers** passes [TERM-044](TERM-044.md) ([CASE-044](../cases.d/CASE-044.md): it would
  be redesigned, so its policy would adapt). Here it fails: the norm is the
  designers', not set by its own organization, which is [CLAIM-288](../claims.d/CLAIM-288.md)'s point
  about norms a modeller fixes.
- **A trained policy's training process** is an agent on Kenton et al.'s
  account, which is [TERM-044](TERM-044.md)'s third test ([THEORY-527](../theory.d/THEORY-527.md)). Here it is doubtful,
  with no organization of its own that sets norms ([CLAIM-367](../claims.d/CLAIM-367.md), [CASE-113](../cases.d/CASE-113.md)).
- **A cell in passive osmosis** is an individual and not an agent here,
  because it is not the source of the modulation ([THEORY-071](../theory.d/THEORY-071.md)'s own case).
  [TERM-044](TERM-044.md) likely agrees for another reason, its description and adaptation
  tests, so the two part on who is an agent, not only on why.

So the two cannot both be the unqualified "agent" of the distributed-agency
line. [ADR-046](../decisions.d/ADR-046.md)'s lifecycle fits: a Proposed candidate `rivals` the Active
term it would replace for the same use. A12 put the choice: "If proposed as
replacements for [TERM-044](TERM-044.md), then `rivals: [TERM-044]` is appropriate. If
instead they are separate dimensions that can coexist, `complements` is the
eventual relationship." If the owner wants both in force as dimensions,
the relation becomes `complements`, and this title must stop saying
"agent" unqualified.

**What would settle it.** [THEORY-071](../theory.d/THEORY-071.md)'s own promotion test: measures of
closure and of normativity, and an asymmetry criterion that does not
depend on how the modeller splits parameters from variables, applied
"almost mechanically" to a protocell model, an evolved robot controller and
a homeostat, with verdicts that match [LIT-566](../literature.d/LIT-566.md)'s cases without being tuned
to them. And [QUESTION-032](../questions.d/QUESTION-032.md) and [QUESTION-093](../questions.d/QUESTION-093.md), which ask what makes a factor
an agent and which autonomy it needs.

## What it is not

- **Not a homeostat.** [THEORY-583](../theory.d/THEORY-583.md)'s cybernetic Self counts any homeostat.
  This definition does not.
- **Not [TERM-044](TERM-044.md)'s third test,** policy adaptation ([THEORY-527](../theory.d/THEORY-527.md), [THEORY-801](../theory.d/THEORY-801.md)).
  "Agent, as an adaptive policy mechanism", which A11 and A12 also
  proposed as a rival, is that test taken alone: [TERM-044](TERM-044.md) narrows it rather
  than rivalling it, and it is not filed.
- **Not a subject.** [THEORY-071](../theory.d/THEORY-071.md)'s "autonomy" and "self" mean
  organizational closure, not a subject or self-governance.
- **Not a change to the claims stated in [TERM-044](TERM-044.md)** ([CLAIM-155](../claims.d/CLAIM-155.md), [CLAIM-157](../claims.d/CLAIM-157.md),
  [CLAIM-167](../claims.d/CLAIM-167.md), [CLAIM-168](../claims.d/CLAIM-168.md), [CLAIM-170](../claims.d/CLAIM-170.md) and [CLAIM-174](../claims.d/CLAIM-174.md)). They are unchanged.

## Note of 2026-12-08: Lewis-Martin (2023), read

The term's criterion applied to groups. [LIT-3789](../literature.d/LIT-3789.md) ([NOTE-2453](../notes.d/NOTE-2453.md); [THEORY-2567](../theory.d/THEORY-2567.md)) takes this term's three conditions from [LIT-566](../literature.d/LIT-566.md) as the core shared by group-agency accounts (§2). It then works out only the first, individuality, for groups, as operational closure plus precariousness of the group's processes. It explicitly refuses mentalistic criteria: "Agents are not necessarily mental beings" (p. 48). On the rivalry with [TERM-044](TERM-044.md), it sits with this term, though it does not discuss predictive or interventional criteria. It never checks a group for asymmetry or normativity. A use of the term, not evidence for it. No status change.

## Note of 2026-12-08: Rust (2025), read

Rust (2025), [LIT-3749](../literature.d/LIT-3749.md), read in [NOTE-2461](../notes.d/NOTE-2461.md), works in this
sense of agent and applies it to human groups ([THEORY-2573](../theory.d/THEORY-2573.md)). He reads
the norm condition as possibly "retentive", norms set by the system's own
history of response, which concede no condition of failure (p. 52). Under
that reading the term would class a precedent-bound group as an agent and a
culture-less corporation as not (p. 50). It is a use of the sense, not a
change to it. No change to the definition.
