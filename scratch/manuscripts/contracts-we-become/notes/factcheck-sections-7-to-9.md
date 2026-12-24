<!-- scratch/manuscripts/contracts-we-become/notes/factcheck-sections-7-to-9.md -->

# Fact-check: The Contracts We Become, sections 7, 8 and 9

Files `06-residual-control.md`, `07-economics.md`, `08-identity.md`. Checked 2026-12-24. Every record entry cited was opened. Each quotation was matched against its source by script (Macaulay and Grossman and Hart by OCR of scans), except where listed under "Could not verify". No `[cite]` marks in the three files.

Counts are at the end.

---

## Section 7, Residual control

### Wrong

**7-W1. "Nothing had been agreed about how long the interface would be free." (7.3)**
The developer himself says otherwise, and the case rests on this sentence. In his published reply to Reddit, Selig reports that on a call in January 2023 he asked about plans for the API and was told: "So I would expect no change, certainly not in the short to medium term. And we're talking like order of years", and "There's no plans to, there's no plans to touch it right now in 2023" (gist.github.com/christianselig/449b0bd374167ff7335fab2b823120ef, section "No plans to change the API in 2023"). The text's own source also carries Reddit's side: "We've had a long-standing policy in our past terms that outlined commercial and non-commercial use" (Perez 2023, Reddit statement). So the silence was not complete: there was an oral assurance, reported by one side, and written terms on commercial use, asserted by the other. I could not get the old API terms themselves. The assurance is not a promise of a period, so the argument survives, but it changes the example from a plain gap to a gap with an assurance in it (which section 2 of the work says creates a claim).
Replace with: "No term fixed how long the interface would be free. By Selig's account a Reddit representative had told him in January 2023 to expect no change for a period on the 'order of years' (Selig 2023); Reddit for its part said that its terms had long distinguished commercial from non-commercial use (Perez 2023). Neither settled what would happen if Reddit changed its mind."
Add reference: Selig, C. (2023). Reply to Reddit on the closing of Apollo. https://gist.github.com/christianselig/449b0bd374167ff7335fab2b823120ef
The next paragraph's "The gap in the arrangement was the same gap throughout" can stay.

**7-W2. "No term of anyone's understanding said who might republish a package that its author had withdrawn." (7.1)**
There were terms, and the npm post that section 2 cites states them. "This was possible because left-pad is open source, and we allow anyone to use an abandoned package name as long as they don't use the same version numbers." The code "explicitly allows republishing by any other author". And restoring the old version "required relying on a backup, since re-publishing isn't otherwise possible" (npm 2016). What was uncovered was narrower: whether the registry might restore the exact withdrawn version against its own rule. Section 2 already reports the ten-minute replacement, so the two sections now disagree.
Replace with: "The registry's rules let anyone publish under a name that its author had abandoned, provided that the version number was new. They did not say what would happen if thousands of projects needed the very version that had gone."
Then: "npm had the backup and the servers, and so what npm decided was what happened" can stand.

**7-W3. "cut the number of union members working there from 42 to 23" (opening)**
The opinion says "reducing the bargaining unit from 42 to 23 men". A bargaining unit is the employees represented, not the members of the union. Replace "the number of union members working there" with "the number of men in the unit the union represented there".

**7-W4. "It said that the company was not to be the judge of that." (7.4)**
The Court said who should not decide, and it named the courts: "It is a question for the arbiter, not for the courts." The company's exclusion follows, but is not what was said. Replace with: "It said that this was a question for the arbitrator."

### Overstated or unsupported

**7-O1. The dissent is reported without its main ground. ("The strongest reply is the one Justice Whittaker made in dissent … But silence is no better a witness for the other side.") (7.4)**
Whittaker did not argue from bare silence. He argued that the parties' conduct had settled the meaning: the employer had contracted out major repairs for 19 years, the union had "repeatedly tried" and failed to get a covenant against it, including in negotiating this very contract, and then signed. The District Court had found the same. That is an unspoken term proved by practice, which is this work's own subject, and it favoured the company. The reply about silence does not meet it. The opening ("What divided them was who should decide a matter on which it was silent") has the same omission. By the section's own distinction in 7.1 (CLAIM-1317), the dispute was also about how to read "strictly a function of management", which is an ambiguity.
Add after "nobody accepted that either.": "Whittaker had a better argument than silence. The company had been contracting out major repairs for nineteen years, and the union had tried repeatedly to obtain a clause against it and had signed without one. If practice can make a term, perhaps it had made this one. But that too is a claim about what the arrangement had come to be, and the question the Court settled was who should hear it."

**7-O2. "Reliable supply produces the very dependence that can then be used to set terms which would once have been refused (CLAIM-670)." (7.3)**
CLAIM-670 is Proposed and says an arrangement *can* do this. Its body adds: "That the mechanism is common, or that any case read shows it. None does yet." Replace "produces" with "can produce".

**7-O3. "General Motors' purchase of Fisher Body in 1926 …" and "Having bought the plants, GM still needed the Fisher brothers" (7.2)**
GM had held 60 per cent since 1919. "What General Motors acquired in 1926 was the 40 percent of the shares of Fisher Body that it did not already own" (Coase 2000, abstract; Casadesus-Masanell and Spulber agree). This fact is part of the critics' case. Replace the first with "General Motors' purchase in 1926 of the part of Fisher Body that it did not already own"; replace the second with "Once it owned the whole".

**7-O4. Maskin and Tirole are given without their conditions or the published reply (7.2)**
The abstract's general result holds "provided that parties can commit themselves not to renegotiate"; with renegotiation it needs risk-averse parties. That bears directly on the section's first limit, which relies on renegotiation. Hart and Moore answered in the same issue: "Foundations of Incomplete Contracts", *Review of Economic Studies* 66(1), 115–138, doi:10.1111/1467-937X.00080 (existence checked at Crossref, article not read).
Add after "what their possible payoffs will be": ", and can bind themselves not to renegotiate or are averse to risk".

**7-O5. "For about eight years Reddit … let outside developers draw on its content without charge" (7.3)**
Eight years is the span in Selig's remark. The API dates from 2008 (Wikipedia, "Reddit API controversy"), and Apollo from 2017 (Perez 2023). Replace with "For many years".

### Could not verify

- The Reddit API terms in force before 2023 (no archive copy could be reached).
- How the Warrior & Gulf arbitration was finally decided. The text makes no claim about it.
- Coase, Freeland, Casadesus-Masanell and Spulber, Klein, Maskin and Tirole, Hart and Moore 2008: abstracts only. Each supports its sentence, subject to 7-O3 and 7-O4. "Successfully held up GM" and "feelings of entitlement" are exact, from the abstracts.

### Fine but improvable

- "One early survey of the awards explained" (Bamburg): it is a student note of 1949; both quotations are exact. Add pages 154–169 to the reference.
- "American factories faced the problem": the handout for "obey now, grieve later" is a postal union's. "American workplaces" is safer.
- Reddit's stated purpose, and its denial that the change was "aimed at" third-party apps, are in Perez and are not mentioned. One clause would do.
- Klein's page range, which the notes gave from memory, is right (105–141).

### Leans on entries not in force

CLAIM-728 (Proposed) in the opening, CLAIM-1620 (Proposed) in 7.4 and CLAIM-670 (Proposed) in 7.3. CLAIM-1620's openness is handled, since the text argues its own defeater (urgency). CLAIM-728's use is confined to the clause that the readings support or qualify, and its rejected clause is not used. CLAIM-670 has no hint: see 7-O2.

---

## Section 8, The economics of contracts

### Wrong

**8-W1. Python: the quotation is attached to the wrong decision. ("When the date approached, too many programs had not moved. 'We did not want to hurt the people using Python 2', they explained later, and the end was put off until 2020.") (8.4)**
On the page, that sentence explains the original notice: "We did not want to hurt the people using Python 2. So, in 2008, we announced that we would sunset Python 2 in 2015 … Some did, but many did not. So, in 2014, we extended that sunset till 2020."
Replace with: "They gave seven years' notice because, as they later explained, 'We did not want to hurt the people using Python 2'. By 2014 too many programs had still not moved, and the end was put off until 2020."

**8-W2. "Where the cases it will not cover cannot be forecast, or where checking its results takes the very skill that is being lost, the erosion is felt on every use (CLAIM-892)." (8.2)**
Only the second half is felt on every use. The entry's formula is c[(1 − π) + π(σδ + φ)]: unforecast cases bring the loss in when a case falls outside the arrangement (1 − π), and checking (φ) brings it in on each served use.
Replace with: "Where many cases will fall outside it and no one can say which, the loss is felt each time one does. Where checking its results takes the very skill that is being lost, it is felt on every use (CLAIM-892)."

**8-W3. Reference: Metcalf et al. is cited as a working paper**
It was published: Metcalf, C., Satterthwaite, E., Dillbary, J. S. and Stoddard, B. V. (2020). Is a fine still a price? Replication as robustness in empirical legal studies. *International Review of Law and Economics* 63, 105906. doi:10.1016/j.irle.2020.105906 (Crossref; author order as there). Dillbary's initials in the present reference ("S.") are as on the working-paper page, which has "Shahar Dillbary"; check the "J." before use.

### Overstated or unsupported

**8-O1. The Haifa result and its explanation (8.6)**
(a) "After the fine was abolished it stayed there." The study watched for four weeks after removal. Add "for the four weeks that the study continued".
(b) "the explanation they favoured concerned an incomplete contract … On one natural reading, before the fine a late parent was imposing on the teacher. Afterwards the parent was buying a service." The authors offer two explanations. One is that the contract was incomplete and the fine told self-interested parents the worst that could happen. The other is "a completely different interpretation based on the concept of social norm", in which the teacher's help becomes a service with a price. The "natural reading" is that second explanation and is theirs.
(c) The replication tested the explanations as well as the effect, and the text reports only the effect. "Fines do not cause respondents to adjust their concerns about an incomplete contract consistently with Gneezy & Rustichini's theory. They also show very little evidence of fines crowding out social motivations" (abstract). The section's conclusion rests on the explanation, so this belongs in the text.
Replace "On one natural reading, before the fine" with "They offered a second, based on social norms: before the fine". After "(Metcalf et al. 2020)" add: "Nor did the respondents' stated reasons change in the way either explanation would lead one to expect."

**8-O2. "It has to show that people will not be left without what they need." (8.5, on 47 U.S.C. § 214)**
The statute is quoted correctly. In practice the Commission's rules grant most applications by default: an application "shall be automatically granted on the 31st day after its filing … unless the Commission has notified the applicant" otherwise (47 CFR 63.71(f)). The point about form stands, but the sentence describes a hearing that seldom has to happen. The section also allows temporary or emergency discontinuance.
Replace with: "The question put to it is whether the public will be adversely affected, although under the present rules most applications are granted unless the Commission objects."

**8-O3. "An obligation enters the calculation in a different place from a cost." (8.5)**
CLAIM-1265 does not say "that every obligation is a bar rather than a weight: defeasible obligations would need rules of priority". Replace "An obligation enters" with "An obligation of this kind enters".

**8-O4. "Macaulay's purchasing agents had just such an option, and exercised it by paying for the scrapped steel." (8.5)**
Holmes's option is priced at legal damages. Macaulay says that the law would require expenses "plus his lost anticipated profit", and that the buyers expected to pay the expenses only. Section 8.2 says rightly that "The law gave them no such right". So theirs was a customary option at a lower price.
Replace with: "Macaulay's purchasing agents had something of the kind by custom, and at a lower price than the law's: they expected to pay for the scrapped steel and not for the seller's lost profit."

**8-O5. QWERTY: one side of a live dispute (8.4)**
"The most famous case of lock-in … looks weak on inspection" gives only Liebowitz and Margolis. Paul David, whose 1985 paper made the case, answered the sceptics (his 1999 essay "At last, a remedy for chronic QWERTY-skepticism!", found through a search summary, not read). Replace "looks weak on inspection" with "has been strongly contested", and add at the end of that point: "Defenders of the original story have replied, and the matter is not closed."

### Could not verify

- Liebowitz and Margolis 1990: the citation is right (RePEc), but no abstract is available. "Found very little" was supported by search summaries only.
- The Senate's part in 2019 and the veto are confirmed: 59 to 41 on 14 March, veto on 15 March (press reports in search results). AP/WHYY also states both, so no further reference is needed.

### Fine but improvable

- Kodak: the Court was refusing summary judgment, and the sentence quoted is a conditional about what consumers would do. "Observed" is fair. Adding "in allowing the case to go to trial" would prevent the reader's taking it as a finding. The Court also made the seller's gain depend on the number of locked-in customers relative to new ones, which qualifies "the measure of what the other party can take".
- CLAIM-303 is about filing arguments, and 4.8 is worked in ARG-246. Citing ARG-246 first would send the reader to the sum.
- "One signature had been enough to begin it": in 2019 Congress tried a second time in September, with the same outcome. Not needed.

### Leans on entries not in force

None directly. LIT-2749 is Active; its reading, THEORY-1962, is Proposed, but the sentence matches the article's own three rules.

---

## Section 9, The identity of contracts

### Wrong

**9-W1. "They guarded the same plant, and less than four months earlier they had chosen a union." (opening)**
Two slips. The election was on 28 February 1967, four months and a day before 1 July; it is the *certification* (8 March) that the Court puts "less than four months earlier". And "they" cannot be the 42: 15 were Burns's own guards from other sites, and the choosing was done by Wackenhut's. For the same reason "the guards … came on duty for a new employer" is true of 27 only.
Replace with: "They guarded the same plant, and less than four months earlier the union chosen by Wackenhut's guards had been certified to represent them." In the first sentence, replace "came on duty for a new employer" with "came on duty under a new contractor".

**9-W2. "James Madison did not claim in *Federalist* 43 that the Articles had been duly amended. He appealed to the doctrine that a breach …" (9.4)**
The treaty argument is Madison's second answer, and he hedges it. The first is "the absolute necessity of the case; … the great principle of self-preservation". Then: "PERHAPS, also, an answer may be found without searching beyond the principles of the compact itself."
Replace the second sentence with: "He appealed first to 'the absolute necessity of the case', and then suggested that an answer might 'perhaps' be found in the doctrine that a breach by one party to a treaty 'absolves the others, and authorizes them, if they please, to pronounce the compact violated and void'."

### Overstated or unsupported

**9-O1. "For arguments, institutions and other things that are made of relations, what is to count as the same one persisting is partly laid down and not discovered … (CLAIM-195)." (9.5)**
CLAIM-195 is about arguments only. On going further it says "Whether that transfers is open", and its note of 2026-11-22 reports a test of the transfer to an organization in which "the transfer fails". This is the sentence that answers the section's main objection, so the reader should know that the extension is the author's.
Replace with: "What is to count as the same argument persisting is partly laid down and not discovered, and saying so openly is better than pretending otherwise (CLAIM-195). I think that the same holds of contracts, although the step from arguments to institutions is not secure."

**9-O2. The dark-room experiment stands for more than it showed (9.2)**
"The survival of a norm through replacements may be a matter of degree, a little of it being lost at every handover" generalizes from the one study. The paper cited for it was written to test exactly that. MacNeil and Sherif (1976) found that conformity to imposed norms was "an inverse function of the degrees of arbitrariness" (abstract, through a search summary): how fast a norm decays depends on how arbitrary it is. Weick and Gilfillan (1971), "Fate of arbitrary traditions in a laboratory microculture", *JPSP* 17, 179–191, doi:10.1037/h0030461, is a second follow-up (existence checked at Crossref, results not seen). The search excerpt also describes the decay in 1961 as "sharp", not little by little.
After "(Jacobs and Campbell 1961, as described in MacNeil and Sherif 1976)" add: "Later work with the same design suggests that how long such a norm lasts depends on how arbitrary it was to begin with (MacNeil and Sherif 1976)." Replace "a little of it being lost at every handover" with "some of it being lost at the handovers".

**9-O3. Hackney Empire: "had not been varied" and "Everything turned on …" (9.1)**
Now checked in the judgment itself (National Archives, [2012] EWCA Civ 1716). The judge found no variation "save in two immaterial respects", and there was "no challenge to that finding" on appeal (para. 81). The appeal turned on whether the payments could release the surety even so. They could not, because they were "sums paid outside the contract" (para. 89).
Replace "had not been varied" with "had not been varied in any way that mattered", and "Everything turned on whether there was one changed contract or an unchanged contract with another beside it" with "What counted was that there was not one changed contract but an unchanged one with another beside it".

**9-O4. "By the criterion this was a replacement of the old union" (9.4)**
As an application of the section's own criterion this is sound. The legal question is disputed among scholars: Ackerman and Katyal hold that the ratification was illegal under the Articles, and Amar (1994) that it was consistent with them (search summaries, not read). One clause would show awareness: add "Scholars still dispute whether it was lawful."

### Could not verify

- Jacobs and Campbell 1961 and MacNeil and Sherif 1976 in full. The Brock page returned 403. Search excerpts support the set-up (planted confederates, newcomers in turn, decay to the natural norm). Volume, issue and pages of both are right (Crossref).
- *Holme v Brunskill* itself. The rule as stated agrees with *Hackney Empire*, which applies it, and with practitioners' notes.

### Fine but improvable

- Two-term tradition: CASE-425 records that Jefferson's refusal in 1807 is commonly credited with turning Washington's example into a principle. "The example hardened into a tradition" could become "The example, followed by Jefferson and others, hardened into a tradition". CASE-425 says that its facts were not checked against a source; the amendment's text was checked here and the quotation is exact.
- "whether the insurer's contract had been altered" (9.5): the contract in question is the building contract. "whether the contract that the insurer guaranteed had been altered".
- "most of us would call it the same machine (CLAIM-593)": the entry stipulates that it is the same one. Move the code to the previous sentence, or keep it for "Similarity of behaviour does not establish …".
- Reference for *Hackney Empire*: cite the judgment, https://caselaw.nationalarchives.gov.uk/ewca/civ/2012/1716. The neutral citation given from memory is right.

### Leans on entries not in force

None Proposed. QUESTION-536 is Open, and the text presents it as a question. The section's thesis (identity claim by claim) has no entry; the prose argues for it and does not present it as established.

---

## Checked and found right

**Section 7.** Warrior & Gulf: place, dates, 42 to 23, supervisors, lower wages, the exclusion clause, and all the quotations from Douglas, from the writer he quotes (Cox) and from Whittaker. Grossman and Hart: both quotations (one in the article by OCR, both in NOTE-2063), and the renegotiation result. Hart 2016: both quotations and the coal-mine account. Selig's two quotations, $20 million, the quarter of a million, annual subscriptions, 30 June. Bamburg's two quotations. "Obey now, grieve later" and health and safety as the first exception. CLAIM-690, 719, 1270, 1317, 1620, 1663, 1958 as used.

**Section 8.** Spolsky: the quotation, the story at second hand, the blame and the refund. Macaulay: all quotations, ten agents, seventeen sales staff, the lawyer's clients. Holmes: both quotations, in sense. Kodak: the quotation and the date. 50 U.S.C. § 1622: joint resolution, 1985 change, yearly lapse. 248 to 181, a majority of 67, short of two thirds (286 of 429). § 214(a): the quotation. The porting guide. Gneezy and Rustichini: ten centres, six fined, 1998, the rise. CLAIM-569, 571, 591, 703, 731, 760, 761, 891, 1211, 1244, 1246, 1319, 1613 and ARG-246 as used. CLAIM-1211's note calls the 2019 vote unchecked; it is now confirmed.
*Recomputed:* 24/5 = 4.8; peak 1.3; 150, 120, 111.5, 126.5; claims office 4 and 5; the erosion sum 20.2, 17.2, 180.5 and 76.

**Section 9.** Burns: 42 and 27, the refusals, both quotations, the two-way holding. Fall River: seven months, the assets and workforce, the quotation (the Court is there quoting *Golden State*). Articles, art. XIII; Constitution, arts. VI and VII and amend. XXII; the quotation from *Federalist* 43. The Linux rule on late reports (Torvalds, in the kernel's documentation). CLAIM-593, CLAIM-1239 and QUESTION-536 as used.

## Counts

| | Wrong | Overstated or unsupported | Could not verify | Improvable |
|---|---|---|---|---|
| Section 7 | 4 | 5 | 3 | 4 |
| Section 8 | 3 | 5 | 2 | 3 |
| Section 9 | 2 | 4 | 2 | 4 |
| Total | 9 | 14 | 7 | 11 |

`[cite]` marks: none.
