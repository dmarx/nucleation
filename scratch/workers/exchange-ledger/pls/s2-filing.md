# Filing report: "Parasitic life strategies", segment pls-s2

Brief: exchange-filing v5. Tree: wt-pls (branch
claude/exchange-parasitic-life-strategies). Nothing staged or committed there.

## Entries filed (1)

- **QUESTION-tmpjtcy2** (Open, line dependence-and-domination; tags ethics,
  society-and-governance, moral-psychology): "Can a caring disposition, or an
  organization's moral commitments, be kept effective while made resistant to
  arrangements that exploit them, or does any protection weaken what it
  protects?" A's voice. It quotes A9 §6 (lines 1189-1197), A9's close (1371)
  and A25 §V (4919-4925, the "Candidate research question"), all verbatim from
  exchange.txt. The prose relates it to CLAIM-713 and CLAIM-703, both Active
  and opened, and gives yes/no/depends answer conditions.
  - **bears_on QUESTION-472 not written.** The QUESTION scheme has no
    `bears_on` field (docs/record.md: refines, presupposes, line, tags ...).
    The new question is neither a sharpening of QUESTION-472 nor something it
    presupposes, so I wrote no relation and put QUESTION-472 in prose
    ("Bearing" section) instead. The lead decides; `refines` would overstate.

## Dated notes added (2)

- CLAIM-713: "Note of 2026-12-09: the exchange "Parasitic life strategies",
  A9 §V and §8". A9's "normative brood parasitism" and §8's "Moral
  obligations can themselves become resources that others exploit" restate
  the claim in a biological frame. Map only. What A9 adds: the innocent
  dependent as leverage, and an exploiter that need not be an agent. Points
  to QUESTION-tmpjtcy2.
- CLAIM-703: "Note of 2026-12-09: the exchange "Parasitic life strategies",
  A9 §8". The Singer thought experiment has this claim's structure and is
  close to Keller's dog case. A9 §7's companion point is quoted. Map only.
- Neither note changes a status, statement, relation or version.

## Skipped

- **CASE for the host defending its parasitoid (row 24): left.** The source
  names only "an armyworm caterpillar, a *Microplitis* parasitoid and the
  hyperparasitoid *Gelis agilis*" (line 1647) with a citation token
  (turn809160search9). It gives no author, year, title or identifier, and the
  study is mentioned nowhere else in the exchange. A registrar or reader
  could identify it later; then it is a sibling of CASE-244 for QUESTION-455.

## For the curation entry (reported, not filed)

- **Extinction ethics (A13, rows 29-38 of s2.md): left.** No `line:` value
  fits. The nearest are governing-possibility and dependence-and-domination,
  and neither is a home. It would need a new line, by decision, or stays
  unfiled. A13 names 15 works, none held.
- **A's tables attributed to authors.** A presents five tables it built as
  the cited authors' own:
  - the three-offspring table under Abbott and Large (lines 1093-1097);
  - the five-theory parenthood table under Brake and Porter (1207-1213), of
    which they hold two;
  - individual vs systemic evil under Nagasawa (1445-1449);
  - the three-judgment table under Gould (1489-1493);
  - the intervention ladder under Bouyer et al. (1956-1962).
- **Scope creep.** A11 §VII's "Parasitic castration" row (1813) has had no
  turn of its own; A13 §X's "we have been developing" (2257) credits the
  owner with more than topic prompts.

## Findings for the lead

- **Other filers' files are in the tree.** CASE-tmp*, CLAIM-tmpm8n37,
  CLAIM-tmppbia4, DISTINCTION-tmpt6bmi and QUESTION-tmp9b68y, tmp9eh28 and
  tmpuiadc are untracked. None is mine. `git diff` on CLAIM-703 and
  CLAIM-713 shows only my two appended sections, of 21 and 19 lines.
- **No inactive-ok directives needed.** Every code cited in prose in my files
  is in force (CLAIM-713, CLAIM-703 and QUESTION-472 are Open/Active) or a
  temporary code.

## For the retro

- **Went right.** Checking docs/record.md before writing the relation caught
  that a QUESTION cannot carry `bears_on`, before CI would have.
- **Went wrong.** My first draft of the CLAIM-703 note said A9 §7 "answers
  no". Re-checking the source gave "does not necessarily justify", and the
  note now quotes that.
- **Wrong theory.** I thought the assignment's "bears_on QUESTION-472" was a
  valid field on QUESTION. It is not, and the assignment template could
  check the scheme before naming a relation.

## FILES

record/questions.d/QUESTION-tmpjtcy2.md
record/claims.d/CLAIM-713.md
record/claims.d/CLAIM-703.md
