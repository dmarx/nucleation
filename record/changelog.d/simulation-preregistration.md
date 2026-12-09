<!-- inactive-ok-file: ADR-tmpzir9r CASE-tmpxzjhu CASE-tmphll8a CASE-tmpsjfcm CLAIM-tmplvfgm CLAIM-tmpktvg0 CLAIM-157 — new, or Proposed and split here -->

### Added

- [ADR-tmpzir9r](record/decisions.d/ADR-tmpzir9r.md): a lead run by simulation is pre-registered first, as a
  proposed-study CASE stating the claim tested, the rival, the prediction
  under each, the decision rule and the controls. The owner reviews it
  before the main run.
- [CASE-tmpxzjhu](record/cases.d/CASE-tmpxzjhu.md): the pre-registration of [LEAD-083](record/leads.d/LEAD-083.md)'s next run, in three
  arms with noise, so that the threshold τ is defined. It tests whether an
  absolute gap is necessary for a combined form, whether relative separation
  is necessary, and whether a gap is sufficient.
- [CLAIM-tmpktvg0](record/claims.d/CLAIM-tmpktvg0.md) and [CLAIM-tmplvfgm](record/claims.d/CLAIM-tmplvfgm.md): the owner's split of [CLAIM-157](record/claims.d/CLAIM-157.md). A
  gap-isolated block is not sufficient for a combined form, since a passive
  criterion cannot certify interventional marks of unity. Relative
  separation on realized interaction is proposed as necessary.
- [CASE-tmphll8a](record/cases.d/CASE-tmphll8a.md): the pre-registration of [LEAD-144](record/leads.d/LEAD-144.md)'s next run, adding a world
  with perspectives the members realize, against a shared driver.
- [CASE-tmpsjfcm](record/cases.d/CASE-tmpsjfcm.md): the pre-registration of the next run for [LEAD-077](record/leads.d/LEAD-077.md) and
  [LEAD-350](record/leads.d/LEAD-350.md), crossing the allocation mechanism with governing procedures and
  a placebo, in an easy world and a world with hidden competence.

### Changed

- [LEAD-083](record/leads.d/LEAD-083.md), [LEAD-144](record/leads.d/LEAD-144.md), [LEAD-077](record/leads.d/LEAD-077.md) and [LEAD-350](record/leads.d/LEAD-350.md) name their pre-registrations in
  `operationalized_in`, each with a dated note. [LEAD-083](record/leads.d/LEAD-083.md) also
  advances the two split claims, and [CLAIM-157](record/claims.d/CLAIM-157.md) has a dated note on the split.
- The run-lead skill stops a worker at a simulation lead that has no
  reviewed pre-registration.
