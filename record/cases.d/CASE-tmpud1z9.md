---
status: Proposed
title: 'Game-theoretic governance, entrenchment and degraded evaluation against matched routers'
statement: >-
  The second run of CASE-338's simulator: governance whose procedure is Nash
  averaging or alpha-Rank under cycles and duplication, unknown and zero
  audit propensities, CASE-158's grant reset, an entrenchment arm with
  training rate and capacity swept, and evaluation made incomplete,
  endogenous or contested with the procedures of governing organization
  given to governance and routers alike; scored on held-out truth and the
  worst region's error, the best router given the same records, delay,
  cost and procedures matches or beats the best governance in every arm
  but one training setting, where governance is ahead by 0.2%
version: 1
history:
- version: 1
  date: '2026-12-09'
  note: >-
    Filed 2026-12-09 by the assistant, carrying out the remainder of
    LEAD-077 and LEAD-350 as one study. The simulator, its tests and the
    results are committed under scratch/studies/lead-077/ (second run).
standing: documented
kind: executed-study
tags:
- self-governance
- learning-theory
- game-theory
date: '2026-12-09'
line:
- distributed-agency
- gamed-evaluators
variant_of:
- CASE-338
- CASE-158
bears_on:
- QUESTION-271
draws_on:
- THEORY-946
- THEORY-942
- THEORY-937
summary: >-
  What [LEAD-077](../leads.d/LEAD-077.md)'s note of 2026-11-22 left, and [LEAD-350](../leads.d/LEAD-350.md), run on the
  simulator of [CASE-338](CASE-338.md) with the router matched on audit records, delay
  and cost as before: 24 arms and 648 paired runs, about an hour of CPU.
  Nash averaging and alpha-Rank do worse than simple loss rates under
  cycles, and copies of one member move all three, Nash averaging most,
  because its invariance to copies needs exact payoffs. Unknown and zero
  audit propensities, and the grant reset, leave the region-only router
  ahead. With continued training both entrench alike, and governance is
  ahead of every router in one of twelve settings, by 0.2%. The procedures
  of governing organization do nothing under full evaluation and help
  under degraded evaluation, but they help a router as much, and the
  router carrying them wins. The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-338 CLAIM-906 CLAIM-1754 — Proposed; the first run, its claim, and the claim the second half tests -->
<!-- inactive-ok-file: CLAIM-tmp099ie CLAIM-tmpsq8sd CLAIM-tmpt72ic CLAIM-tmpn9ku2 CLAIM-tmps8bnc CLAIM-tmp1xfnm — new; the findings and readings filed from this run -->

# CASE-tmpud1z9: Game-theoretic governance, entrenchment and degraded evaluation against matched routers

## What was done

[CASE-338](CASE-338.md)'s simulator (scratch/studies/lead-077/, README, "Second run")
was extended and run again. The world, the five-step chain, the reversal
of expertise at episode 42 of 84, and the matching are as there: both
mechanisms see the same audit records, from the next episode only, and
draw the same 8 probes per region and episode. Each method is scored on
held-out truth after the reversal (mean squared error of the final image,
every coordinate) and on the worst region's error. Neither is any arm's
own audit metric. The gate temperature is 0.1 or 0.3, and each method is
compared at the one it does best at before the reversal. There are 12
paired seeds per cell, and 8 in the last check. Every procedure given to
governance was also given to a contextual router and to a router that
sees only the region id. [CASE-338](CASE-338.md) showed that the second is the
first's match in context.

Arms for [LEAD-077](../leads.d/LEAD-077.md)'s remainder:

| Arm | What changes |
|---|---|
| cycles, duplication | [CASE-338](CASE-338.md)'s three-specialist world, whose duel wins cycle. Governance's grants move toward one of three targets per region: loss rates (Borda), the maximum-entropy Nash mixture of the win-probability meta-game (Nash averaging, [THEORY-946](../theory.d/THEORY-946.md)), or alpha-Rank's stationary distribution (α 5, population 50; [THEORY-942](../theory.d/THEORY-942.md)). Duplication adds three copies of one specialist to the roster. |
| unknown propensities | Each audited score is reported with a probability that falls with the score (self-selected reports), at a selectivity that differs by specialist. Neither mechanism knows it; variants told the propensities weight by their inverse, as a reference. |
| zero propensities | Each specialist is audited only in its home region. |
| grant reset | [CASE-158](CASE-158.md)'s counterfactual: grants reset to uniform with the competence estimates kept, at the reversal or at episode 63. |
| entrenchment | Specialists keep training on the regions granted to them, at rate ρ 0.05, 0.2 or 0.5 and operator rank 4 or 8. After the reversal a region holds either the next type, as in [CASE-338](CASE-338.md), or a type no one was trained on. Routers are run with forgetting 0.7, as before, and 0.9. |

Arms for [LEAD-350](../leads.d/LEAD-350.md). Of the 8 audit slots, 2 are scored independently,
against truth on every coordinate, and 6 by a degraded evaluator. A fifth
member is added to the roster. It is exact on the audited coordinates and
zero elsewhere, a Goodhart member. In the scarce variant one slot per
region, every fourth episode, is independent.

- **Incomplete:** the evaluator scores half the coordinates.
- **Endogenous:** it scores against 0.3 × truth + 0.7 × the system's own
  combined output.
- **Contested:** each slot's evaluator is drawn in proportion to the
  allocation, so the evaluator is funded by its member. It reports that
  member's error × 0.5 and the others' × 1.5.
- **Full:** no degradation, the control.

The procedures of governing organization are read from [CLAIM-1754](../claims.d/CLAIM-1754.md)'s "who
evaluates the router, whether specialists can challenge, whether criteria
can be revised":

- **Meta-evaluation:** degraded records are weighted by trust, an average
  of how often the degraded evaluator picks the member the independent one
  scores best, on probes both scored.
- **Challenge:** the independent scorings go to the probes on which the
  incumbent's margin under the degraded evaluator is largest, in place of
  random ones, at the same count.
- **Revision:** once trust falls below 0.7 the criterion is revised. The
  evaluator then covers all coordinates, weighs truth 0.7, or recuses
  itself from scoring its own member.

The lead left the regimes, the procedures and their parameters open; each
choice above is the assistant's, made before the runs except where the
README records otherwise. The scarce variant and the last check were added
after the first results showed the need, and the training arms were rerun
with both temperatures and slower routers.

## Results

Held-out error after the reversal, means over seeds, each method at its best
pre-reversal temperature; "G wins" counts seeds on which governance had the
lower error.

| Arm | Governance | Router | G wins |
|---|---|---|---|
| cycles: Borda / Nash / alpha-Rank vs contextual router (fixed 0.2090) | 0.2104 / 0.2137 / 0.2137 | 0.1953 | 0/12 each |
| duplication: Borda / Nash / alpha-Rank vs contextual router (fixed 0.2142) | 0.2139 / 0.2247 / 0.2192 | 0.2034 | 0/12 each |
| unknown propensities, vs contextual / region-only router | 0.1573 | 0.1597 / 0.1490 | 10/12 / 0/12 |
| zero propensities (fixed 0.2484) | 0.2484 | 0.2571 / 0.2340 | 12/12 / 0/12 |
| grant reset at the reversal, vs region-only router | 0.1504 | 0.1480 | 0/12 |
| entrenchment, new types, ρ 0.05, rank 8, vs every router at every setting | 0.1976 | 0.1979 (best) | 12/12 against the region-only router |
| [LEAD-350](../leads.d/LEAD-350.md), six degraded regimes, best governance vs region-only router given all three procedures | 0.1575 to 0.2070 | 0.1487 to 0.1627 | 0/12 in five, 1/12 in one |

1. **Cycles.** In this world no allocation per region beats uniform. The
   region's dominant specialist does worse than uniform (0.2322 against
   0.2090), and the contextual router, which allocates per item, wins 12 of
   12 against every governance procedure. Nash averaging and alpha-Rank do
   worse than loss rates and than fixed allocation, 12 of 12.
2. **Duplication.** Three copies of one specialist raised the weight on
   its operator under every procedure: Nash averaging by 0.18 of the
   region's largest share and 0.0109 in error, alpha-Rank 0.10 and 0.0055,
   loss rates 0.07 and 0.0030, the contextual router 0.06 and 0.0059, the
   region-only router 0.03 and 0.0027. Nash averaging's invariance to
   copies ([THEORY-946](../theory.d/THEORY-946.md)) holds for exact payoffs and fails for estimated
   ones. In a separate check (clone_check.py) a three-member cycle gave
   the copied member's class 0.35 of the Nash mixture with and without
   copies when payoffs were exact, but 0.33 against 0.68 when each pair's
   payoff was estimated from 20 duels. The copies' noisy estimates make
   them distinct members. alpha-Rank moved even with exact payoffs (0.45
   to 0.55), as [NOTE-1156](../notes.d/NOTE-1156.md)'s reader found. In the run each pair is seen in
   a few duels per episode.
3. **Unknown propensities.** Self-selected reports hurt all mechanisms. In
   this arm governance beat the contextual router (10 of 12) and lost to the
   region-only router (12 of 12). Told the propensities, inverse weighting
   helped governance a little (11 of 12, by 0.0006). It hurt both routers,
   whose ridge fits take on the weights' variance.
4. **Zero propensities.** With each specialist audited only at home,
   governance has nothing to compare in any region and equals fixed
   allocation exactly. The contextual router extrapolates from home and
   does worse than fixed. The region-only router beats fixed after the
   reversal only because its fit predicts a zero score, the best possible,
   for specialists it has never audited, which after the reversal include
   the right one; before the reversal the same preference makes it worse
   than fixed (0.2826 against 0.2461). Nothing learns where the audit never
   looks.
5. **Grant reset.** Resetting the grants at the reversal, keeping the
   competence estimates, improved governance on 12 of 12 seeds (0.1559 to
   0.1504). It still lost to the region-only router on 12 of 12. A reset at
   episode 63 cost 0.0128 over the rest of the run, and every region's top
   member returned. With frozen competence the grants hold only inertia,
   which helps in steady state and costs at a reversal.
6. **Entrenchment.** With continued training, governance and the best
   router entrench alike: weight on the pre-reversal specialist over the
   last ten episodes reaches 0.9 to 1.0 for both. Mostly that is no
   error, since the incumbent learns the new content. The exception is
   the next type, ρ 0.2, rank 4, where governance kept 0.42 on the old
   incumbent and the region-only router 0.05, and governance lost 12 of 12
   by 0.027. In one setting of twelve governance had lower error than
   every router at every temperature and forgetting rate: new types,
   ρ 0.05, rank 8. Its error was 0.1976, against 0.1979 for the region-only
   router (12 of 12) and 0.19795 for the best router at any setting, a
   margin of 0.2%. In four others governance beat the router the protocol
   chose, and in each a router at another setting matched or beat it. At
   τ 0.3 alone governance beat the region-only router in most settings
   (first pass, kept in the branch's history); at their best temperatures
   the two were within 0.2% at rank 8.
7. **Degraded evaluation ([LEAD-350](../leads.d/LEAD-350.md)).** Under full evaluation the
   procedures change nothing: trust stays 1, no criterion is revised, and
   results are identical. Under degraded evaluation they help, and the
   help depends on how scarce independent audits are.
   - **Two independent slots in eight.** All procedures together beat
     governance without them 12 of 12 in each regime, by 0.0041
     (incomplete), 0.0095 (endogenous) and 0.0013 (contested). But using
     the independent records alone did as well.
   - **Scarce independent audits.** The procedures did more: by 0.043 in
     the endogenous regime, where governance without them locks onto its
     own output, and 0.004 in the incomplete one. Using independent records
     alone did much worse.
   - **Routers.** The same procedures helped the routers by as much or
     more (region-only router, scarce: 0.038 incomplete, 0.023
     endogenous).
   - **The comparison.** In none of the six degraded regimes did any
     governance variant beat the region-only router carrying all three
     procedures on more than 1 of 12 seeds.
   - **Each procedure alone.** Given one procedure each, governance beat
     both routers with meta-evaluation alone and with challenge alone in
     the scarce incomplete regime (8 of 8), but everyone did better with
     revision. Given revision, the region-only router beat governance 8 of
     8 (incomplete) and 7 of 8 (endogenous).
   - **Contested.** The funded evaluator barely hurt anyone: ×0.5 against
     ×1.5 rarely reverses the ranking of specialists this unequal.
   - **Challenge and trust.** Challenge biased meta-evaluation's evidence.
     In the incomplete regime it chose probes where the Goodhart member had
     misrouted, which kept trust high and delayed revision. In the
     contested regime it chose probes the funded evaluator had distorted,
     which pulled trust down.

## What it shows

In this model class, game-theoretic ratings, unknown or zero audit
propensities, a grant reset and degraded evaluation do not give governance
anything a router given the same records and procedures lacks. Under
continued training the two are level within 0.2%, and governance ahead by
that much in one setting. The procedures [CLAIM-1754](../claims.d/CLAIM-1754.md) names act on the
evaluation, as self-standardization and the audit floor did in [CASE-338](CASE-338.md),
and either mechanism can carry them. Whether the training setting meets
[CLAIM-467](../claims.d/CLAIM-467.md)'s defeat condition, and whether the [LEAD-350](../leads.d/LEAD-350.md) arms support or
defeat [CLAIM-1754](../claims.d/CLAIM-1754.md), turn on readings filed as alternatives:
[CLAIM-tmpt72ic](../claims.d/CLAIM-tmpt72ic.md) and [CLAIM-tmpn9ku2](../claims.d/CLAIM-tmpn9ku2.md), [CLAIM-tmps8bnc](../claims.d/CLAIM-tmps8bnc.md) and [CLAIM-tmp1xfnm](../claims.d/CLAIM-tmp1xfnm.md). The
findings are [CLAIM-tmp099ie](../claims.d/CLAIM-tmp099ie.md) and [CLAIM-tmpsq8sd](../claims.d/CLAIM-tmpsq8sd.md).

## What it cannot show

- Anything about real diffusion models or organizations: linear low-rank
  denoisers on synthetic Gaussians.
- That no other procedure or parameter does better. One Nash-averaging
  target was tried (the mixture, not softmax of the Nash ratings, which
  gives each copy a full share); alpha-Rank at one intensity; one
  threshold for revision; three stipulated criteria for it. What revision
  buys is stipulated by the revised criterion.
- Contestation in which members argue: here they only fund evaluators.
- An entrenchment loop in which the right specialist cannot be found
  without access, with competence that grows from access. With new types
  no one is right at the reversal, and concentration of training is then
  efficient, not a trap.
