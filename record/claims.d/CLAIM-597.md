---
number: 597
status: Active
formerly:
- CLAIM-tmps9wa1
title: 'Independent of founders, never of feeders'
statement: >-
  Where every replacement part is supplied from outside, an organization can
  become independent of what founded it but never of what feeds it: with
  damage at rate d and supplied repair at rate ρs the intact fraction holds
  at ρs/(ρs + d), needs a supply growing as θ/(1 − θ) times the damage rate
  to hold a share θ, and decays as e^(−dt) once the supply stops, as DNA
  origami that self-heals from a strand pool and origami that replicates
  from supplied monomers both illustrate
version: 6
history:
- version: 2
  date: '2026-11-06'
  note: >-
    Promoted at the status review's ruling (the owner delegated
    these rulings), under ADR-057: no premises, no live objection,
    nothing meets its defeated_if; the twenty-fifth status review
    re-derived the steady state, the supply needed for a share θ and
    the decay on withdrawal, and checked the two instances against
    NOTE-1636 and NOTE-1628, both Read. The instances' 'both show'
    becomes 'both illustrate', since neither experiment withdrew the
    supply. Old title: 'Where every replacement part is supplied
    from outside, an organization can become independent of what
    founded it but never of what feeds it: with damage at rate d and
    supplied repair at rate ρs the intact fraction holds at ρs/(ρs +
    d), needs a supply growing as θ/(1 − θ) times the damage rate to
    hold a share θ, and decays as e^(−dt) once the supply stops, as
    DNA origami that self-heals from a strand pool and origami that
    replicates from supplied monomers both show'
- version: 5
  date: '2026-11-11'
  note: >-
    At the completion of the readiness split (ADR-088,
    2026-11-11): it no longer carries realizability: it bears on
    QUESTION-398 and QUESTION-399, both now first in
    transient-support, and on no realizability-first entry
    (ADR-085). No other change.
- version: 6
  date: '2026-12-22'
  note: >-
    In the note of 2026-11-05 on reintroduction and recovery, the restored
    wetland moves from "Supported in conservation" to "Qualified", after
    the reading of Kadowaki et al. (NOTE-1677): its plants make their own
    replacements and its fire spreads by the state it keeps, so it fits
    the claim only if prescribed fire counts as the supply, and its parts
    are not all supplied, a case the claim excludes. The claim is
    unchanged.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the model: an intact fraction under first-order damage at
  rate d and repair at rate ρs proportional to an external supply that does
  not settle at ρs/(ρs + d), or that does not decay as e^(−dt) when s is set
  to zero; or a regenerating DNA nanostructure, or other system, whose
  replacement parts all come from outside and which nonetheless holds its
  intact share after the supply is withdrawn. Not defeated by systems that
  make some of their own parts, which the claim excludes.
tags:
- complex-systems
- natural-sciences
- mathematics
date: '2026-11-05'
line:
- transient-support
- distributed-agency
works:
- governance-of-becoming
complements:
- CLAIM-566
- CLAIM-516
- CLAIM-602
- CLAIM-603
- CLAIM-604
- CLAIM-606
bears_on:
- QUESTION-398
- QUESTION-399
- QUESTION-090
summary: >-
  The assistant's, on the owner's invitation of 2026-11-05 to add readings
  and claims to the DNA origami filing. A's [QUESTION-398](../questions.d/QUESTION-398.md) asks when a
  partial organization becomes independent of the intervention that
  established it. Two readings separate formation from upkeep.
  Scheckenbach et al. 2021: folded origami regenerates from a pool of
  strands in solution. In serum, matching staples keep 76 % of structures
  intact over 11 days against 12 % without, but only at low damage rates,
  and the supply was never withdrawn. Zhou et al. 2021: in replicating
  origami the species that comes to dominate does so independent of the
  initial seed, yet every cycle needs fresh monomers, a thermal program
  and UV. In a one-line model with
  damage at d and supplied repair at ρs, the intact fraction is
  ρs/(ρs + d). Holding a share θ needs ρs = d·θ/(1 − θ), 9d for 90 % and 99d
  for 99 %, and withdrawal returns decay at the damage rate. Such
  regeneration is not closure: the turnover [CLAIM-516](CLAIM-516.md) excludes, basal
  external production, is exactly what these systems run on. The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2618 — Proposed; the readings filed by the lead's run of 2026-12-08, cited in its dated note -->

# CLAIM-597: Independent of founders, never of feeders

## The claim

Let I be the intact fraction of a population of structures. Parts are
damaged at rate d, and damaged structures are repaired at rate ρs, where s
is the concentration of a supply that comes entirely from outside. Then

  dI/dt = −d I + ρ s (1 − I).

1. **Upkeep is bought, not acquired.** The intact fraction settles at
   I* = ρs/(ρs + d). Holding a share θ needs ρs = d·θ/(1 − θ): with d = 0.2
   and ρs = 1, I* = 0.833. The required supply is 9d for θ = 0.9 and 99d for
   θ = 0.99, so it grows without bound as θ → 1.
2. **Withdrawal returns decay.** With s = 0 after time 0, I(t) = I* e^{−dt}.
   From 0.833 that is 0.682 at t = 1, 0.307 at t = 5 and 0.113 at t = 10. In
   A's measure ([QUESTION-398](../questions.d/QUESTION-398.md)), the drop on withdrawal D never falls to
   zero for upkeep, however mature the structure.
3. **Formation and upkeep can come apart.** A population can become
   independent of what founded it, as when the composition replication
   reaches no longer depends on the founding seed, while staying fully
   dependent on what feeds it.

## The molecular instances

- **Self-healing from a pool.** Scheckenbach et al. 2021 ([NOTE-1636](../notes.d/NOTE-1636.md)): labels exchange from
  a 5 nM pool, and missing staples are refilled where the damage exposes a
  toehold. In serum, matching staples at 22.5 nM each keep 76 % intact over
  11 days, against 12 % without and 56 % with non-matching DNA. "Self‐healing
  of DNA origami is thus limited to lower damage rates". Throughout, the
  repair pool is supplied, and it was never withdrawn.
- **Replication from supplied monomers.** Zhou et al. 2021 ([NOTE-1628](../notes.d/NOTE-1628.md)), standing
  in for He et al. 2017 ([LIT-2132](../literature.d/LIT-2132.md)): copies template further copies, at up to about 4 per
  cycle, and the faster-growing species comes to dominate "independent of
  the initial seed". So the population's outcome forgets its founder.
  Monomers are replenished each cycle, and the thermal program and UV
  crosslink are imposed from outside.

## What it adds

- **To [CLAIM-566](CLAIM-566.md).** Regeneration in DNA origami is real, and so is
  replication, but both are bought from outside, which is the claim's
  "without producing the constraints that would regenerate it". This
  corrects the filing's earlier statement that nothing in the origami read
  here repairs itself.
- **To [CLAIM-516](CLAIM-516.md).** [CLAIM-516](CLAIM-516.md) sets aside basal external production, and these
  systems persist under turnover only by it.
- **To readiness.** A capacity kept by standing supply has a cost that rises
  steeply with the share kept and with the damage rate. Like a reserve,
  that cost is easy to read as waste while it is working.

## What it does not say

- **That the linear model fits origami quantitatively.** Scheckenbach et al.'s
  limit at high damage rates involves non-specific protection by any DNA,
  which the model leaves out.
- **That no DNA system can make its own parts.** Such a system would fall
  outside the claim and would bear on [QUESTION-399](../questions.d/QUESTION-399.md).

## Note of 2026-11-05: the readings on aid dependency and self-sufficiency

Read at the owner's request to look to aid and development for theory on how aid-dependent organizations become self-sufficient; the works were chosen by the assistant.

- **Supported at the scale of a state.** Ostrom et al. ([NOTE-1647](../notes.d/NOTE-1647.md)) find Zambia's Kafue Gorge station maintained from outside since 1970, its operator "remains completely dependent on outside funds for the continued operation". Moss, Pettersson and van de Walle ([NOTE-1661](../notes.d/NOTE-1661.md)) count about three dozen countries that have received a tenth of GNI or more in aid for two decades. In the Kenya summary of the FANTA exit study ([NOTE-1650](../notes.d/NOTE-1650.md)), activities fed by project inputs until the end declined after exit, while savings groups, whose key was "lack of dependency on outside financing", held.
- **Qualified: the supply is not neutral.** The claim's repair term leaves the organization's own capacity alone. In every reading the supply lowers it. Recipients of assured help lose skill and effort, the Samaritan's dilemma (Ostrom et al.). Revenue machinery that is not used decays (Moore, [NOTE-1663](../notes.d/NOTE-1663.md)). Funding for form crowds out local effort (Andrews, Pritchett and Woolcock, [NOTE-1664](../notes.d/NOTE-1664.md)). States make some of their own parts, so they fall outside the claim's scope. [CLAIM-602](CLAIM-602.md) models that case: supply used before the organization's capacity lowers what capacity is kept, and Azam, Devarajan and O'Connell's 1999 model ([NOTE-1682](../notes.d/NOTE-1682.md)) already has the steady-state part.
- **Moved, not ended.** In the India summary ([NOTE-1655](../notes.d/NOTE-1655.md)) activities continued after exit where government programmes took them over, so the supply changed provider.
- **Self-maintaining upkeep.** [CLAIM-604](CLAIM-604.md) adds the other kind the record's dissipative structures separate: upkeep drawn in by the structure's own state, which escapes dependence on a provider but not on the flux, at the price of thresholds.

No status changes.

## Note of 2026-11-05: the readings on reintroduction and ecological recovery

Read at the owner's suggestion to look to reintroduction and ecological recovery for what makes support safe or hazardous to remove; the works were chosen by the assistant. The assistant's synthesis is [CLAIM-600](CLAIM-600.md).

- **Supported in conservation.** Conservation-reliant species need management that does not end. Weed control on Hawaiian refuges "must be constant" (Underwood et al., [NOTE-1672](../notes.d/NOTE-1672.md)).
- **Qualified in three ways.**
  - Prairie chickens breed their own replacements. Their reliance comes from a persisting threat, not from every part being supplied (Mussmann et al., [NOTE-1670](../notes.d/NOTE-1670.md)).
  - A partial cut of the Kirtland's Warbler's supplied habitat gives a lower plateau, not decay to zero (Brown et al., [NOTE-1674](../notes.d/NOTE-1674.md)).
  - A restored wetland stays restored only with continued prescribed fire (Kadowaki et al., [NOTE-1677](../notes.d/NOTE-1677.md)). It fits the claim only if fire counts as the supply, and the wetland makes its own parts: its herbaceous plants replace themselves, and the fire spreads only through the ground cover they keep, which is [CLAIM-604](CLAIM-604.md)'s upkeep drawn in by the structure's own state. A system that makes its own parts is a case the claim excludes.
- **The independence the claim allows.** Tree islands become independent of whoever planted them and stay dependent on the landscape's seed rain ([NOTE-1660](../notes.d/NOTE-1660.md)). That is independence from a founder, not from a feed.

No status changes.

## Note of 2026-11-05: the counterpoint and urban-development readings

Read at the owner's request for a counterpoint to the record's dependency material and suggestion of urban development and city planning; the works were chosen by the assistant. [CLAIM-600](CLAIM-600.md) was revised in light of them.

- **Supported in urban services.** Infrastructure supplied to existing slums decayed for "lack of maintenance" (Michaels et al., [NOTE-1651](../notes.d/NOTE-1651.md)). Handing condominial-sewer upkeep to residents worked poorly even in the best cities (Watson, [NOTE-1659](../notes.d/NOTE-1659.md)). Place-based incentives have effects only while paid (Neumark and Simpson, [NOTE-1656](../notes.d/NOTE-1656.md)). The Tennessee Valley Authority's agricultural gains reversed after the subsidy ended ([NOTE-1646](../notes.d/NOTE-1646.md)).
- **Qualified by coproduction.** Where residents made part of the service, the agency's supplied part stayed necessary. It was a standing input, not a failure to become independent.

No status changes.

## Note of 2026-11-05: the readings in medicine

- **A contrast.** Corticosteroid supply suppresses a gland the body can restart, so supplied upkeep usually becomes optional again after recovery ([NOTE-1705](../notes.d/NOTE-1705.md)). This claim excludes systems that make their own parts, and the gland is one.
- **Support that never ends.** About half of patients whose weaning fails are still on invasive ventilation at a year (Shah, Hart and Kaltsakas, [NOTE-1706](../notes.d/NOTE-1706.md)).

No status changes.


## Note of 2026-12-08: a gene-driven active material, read

Silverman et al. (2026) ([LIT-2233](../literature.d/LIT-2233.md), read in full; [THEORY-2618](../theory.d/THEORY-2618.md)),
read in the transient-support lead's run ([LEAD-025](../leads.d/LEAD-025.md)), is a parallel, not a
molecular instance of the model. A microtubule active material becomes
independent of its founding production, the gene expression that made the
motors, but not of what feeds it: active flow runs on a supplied energy
stock and ends once the stock is spent, as the claim's decay on withdrawal
predicts, though the paper plots no decay curve. The filaments and energy
are supplied at assembly and never replaced from within, which is the
claim's "every replacement part is supplied from outside". The parallel is
the reader's; the authors frame the work as programmable active matter,
not as a model of dependence. No status changes.
