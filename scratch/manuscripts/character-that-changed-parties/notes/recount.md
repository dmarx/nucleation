<!-- scratch/manuscripts/character-that-changed-parties/notes/recount.md -->

# Check of the counts in section 5 (24 December 2026)

Scripts, selection and tables: `(session file) analysis/`. Both scripts were run as left.

## Verdict

Every vote the text states is right, and every survey percentage reproduces. Four things need changing:

1. **"Seven of eleven"** depends on two measures that do not fit the text's own rule and omits two that do. Under the rule it is **six of eleven**.
2. **A rival explanation is missing: Southern Republicans.** Lott voted with their majority on nine of the eleven measures.
3. **The income question** had not demonstrably "drawn further apart": the change is within sampling error.
4. **"Stood or fell together"** is stronger than the data. The answers are clearly associated, in both parties.

## 1. Selection

My list was fixed before I read any member's votes or the text's list. Sources: Voteview's descriptions, its issue codes (Civil Rights, Voting Rights, Minorities, Clausen "Civil Liberties"), and the *Congressional Record* for two doubtful cases. Congress.gov and GovTrack refused automated access, and I did not consult a CQ list. A second pass read every approving roll call that split the parties and regions as civil rights votes did, whatever its label; it added nothing.

The core list has 47 roll calls.

**Missed by the text**

| Vote | Why missed | Colmer | Whitten | Lott |
|---|---|---|---|---|
| 21 Dec 1970, H.R. 19446, aid to desegregating schools, 159–77 | description gives only the bill number | no | no | – |
| 8 Mar 1972, H.R. 1746, Equal Employment Opportunity Act, conference report, 303–110 | Voteview calls it an aeronautical exposition (92nd, roll 360); *Cong. Record* Roll No. 67 confirms it, with Colmer and Whitten among the nays | no | no | – |
| 16 Nov 1970, S. 2455, Civil Rights Commission authorization, 272–59 | – | not voting | no | – |
| 17 May 1971, H.R. 7271, the same, 262–67 | – | not voting | no | – |
| 18 May 1988, H.R. 3193, hate crime statistics, 383–29 | – | – | yes | **yes** |
| 4 Oct 1988, H.R. 3914, commission on racially motivated violence, 408–6 | – | – | yes | **yes** |

**Included, but outside the rule**

- *King holiday, 1979* (252–133). It failed of two thirds, so the House did not approve it.
- *King holiday, 1983* (338–90). It was approved, but is not about discrimination or enforcement. A judgement; the text could keep it if it says so.
- *Equal credit, 1976* (384–3). Race is one of several grounds added to a law on credit. Borderline.

**Checked and rightly absent.** The Civil Rights Commission bill of August 1983 passed by voice. The two roll calls on it (400–24, 286–128) were amendments.

**Outside the rule, for completeness.** Lott also voted no on the civil rights of institutionalized persons (1979), redress for interned Japanese Americans (1987) and sanctions on South Africa (1985 passage, 1986, 1986 override; yes on the 1985 conference report). Lott voted yes on the busts of King (1979, 1981) and on fair employment practices for House staff (1988).

## 2. Votes

**Totals** (votes cast; pairs apart)

| Rule | Colmer yes–no | Lott yes–no | Whitten yes–no |
|---|---|---|---|
| Strict: every approving roll call, core list | 1–30 (1 paired no, 2 not voting) | **5–8** | 11–33 (1 paired no) |
| One vote per measure, the last | 0–24 (1 paired no, 2 not voting) | **5–6** | 9–26 (1 paired no) |
| Bills only, without riders and commissions | 0–19 (1 paired no) | **2–6** | 6–19 (1 paired no) |
| Core and neighbouring subjects, one per measure | 0–27 (1 paired no, 2 not voting) | **12–9** (3 not voting) | 20–29 (2 paired no, 1 not voting) |

The text's own list plus the two votes it missed gives seven opposed of thirteen. So Lott opposed between 43 and 75 percent, depending on the rule. Colmer's share is all, or all but one, under every rule.

**Reproduced**

- *Colmer.* Every vote stated, including the five on the Commission (1959, 1961, 1963, 1967, 1972) and the yes of 1969. On the final Voting Rights Act of 1965 Colmer was paired against; the vote on passage was cast.
- *Lott.* Every vote stated.
- *Whitten.* Every vote stated. In 1945 Whitten was paired against. In 1979 Whitten did not vote on the holiday.
- *Mitchell* yes in 1937, 1940 and 1942; *Dawson* yes in 1943, 1945, 1947, 1949 and 1950. Colmer voted no on all eight.
- *Northern support* for those bills: majorities of Northern Democrats and of Northern Republicans on all eight.
- *Republican majorities* (yes–no): 1975, 94–43 and 96–36; lawyers' fees 92–37; fair housing 1980, 87–67; 1981, 161–17; holiday 1983, 89–77; 1984, 124–42. "All but 17" is right, of the 178 Republicans who voted.

Twelve roll calls were checked against voteview.com, Mississippi and Chicago members included. All agree with the files.

**Needs care**

- *"From 1980 Whitten voted for…"* The change shows earlier. Whitten's last no was in October 1976, on lawyers' fees, which the text does not mention. Whitten voted yes on the Commission in 1977 and 1979.
- *Section 7, "A single vote in 1975 put Lott and Whitten on the same side."* They voted alike on every measure in the text's list from 1975 to 1979 on which both voted. The parting came in 1980.
- *Section 7, "on some occasions against nearly the whole of the Republican Party."* That fits one occasion, 1981. The next largest Republican majority Lott opposed was 124–42.

## 3. Surveys

White respondents, census South (`region` = 3), weight `WTSSPS`, leaners counted with parties, "other party" left out. Standard errors allow for the sampling design (`VSTRAT`, `VPSU`), except that the file has no design variables before 1975.

| | 1972–80 D | R | R − D (95%) | 1990–96 D | R | R − D (95%) |
|---|---|---|---|---|---|---|
| Would not vote for a Black president (`racpres` = 2) | 33.3 ± 1.7 (1,037) | 32.7 ± 2.4 (571) | −0.6 (−6 to 5) | 17.4 ± 1.8 (612) | 13.7 ± 1.5 (739) | −3.8 (−8 to 0) |
| Whites may keep Black people out (`racseg` 1–2) | 52.9 ± 2.8 (830) | 41.3 ± 3.1 (469) | **−11.5 (−18 to −5)** | 23.2 ± 2.0 (630) | 20.2 ± 1.6 (731) | −3.0 (−7 to 1) |
| Oppose special help (`helpblk` 4–5) | 56.5 ± 5.3 (229) | 57.5 ± 6.3 (116) | 1.1 (−12 to 14) | 54.4 ± 2.6 (760) | 71.0 ± 1.8 (904) | **16.6 (11 to 22)** |
| Should not reduce income differences (`eqwlth` 5–7) | 34.5 ± 4.5 (319) | 49.0 ± 5.8 (186) | **14.5 (0 to 29)** | 25.4 ± 1.8 (715) | 49.7 ± 2.0 (866) | **24.4 (20 to 29)** |
| Keep out, given no to a Black president | 81.3 ± 3.7 (161) | 72.7 ± 5.6 (80) | | 59.4 ± 7.7 (45) | 51.8 ± 7.7 (51) | |
| Keep out, given yes | 42.1 ± 4.3 (218) | 27.7 ± 4.5 (123) | | 15.1 ± 2.2 (259) | 11.5 ± 2.0 (312) | |

± is one standard error; bases are unweighted. Bold differences are outside sampling error.

*Years.* `racpres` 1972, 1974, 1975, 1977, 1978; `racseg` 1972, 1976, 1977, 1980; `helpblk` 1975 only; `eqwlth` 1978, 1980. From 1990 to 1996 all four were asked in each of the five surveys (1990, 1991, 1993, 1994, 1996). In the 1970s the two race questions were asked of the same people only in 1972 and 1977, so the 81/42 and 73/28 rest on those two years.

*Holders of the neighbourhood view.* 1970s: 61.1 ± 2.1 percent Democrats, 25.8 ± 2.0 Republicans (753). Early 1990s: 42.6 ± 2.9 and 44.6 ± 3.1 (351), equal within error. Among those who rejected the view, Democrats fell from 52 to 39 and Republicans rose from 34.9 to 48.5, which supports the text's "every opinion".

**Which claims hold**

- *The answers go together in both parties.* Holds firmly: gaps of 39 and 45 points in the 1970s, 44 and 40 in the 1990s, each at least five standard errors.
- *Republicans no more segregationist.* Holds, and is understated for the 1970s: on neighbourhoods they were less so, by 11.5 points. In the 1990s both differences are within error.
- *Equal opposition to special help in 1975.* The estimates are nearly equal, but on 229 and 116 people the true gap could be 12 points either way. The widening by the 1990s is outside error (15.5 points, 1 to 30).
- *Further apart on income.* **Not shown.** The gap goes from 14.5 to 24.4; the change of 9.9 points has an interval of −5 to 25.

**Without leaners.** The associations hold (gaps of 37 and 43, then 40 and 34 points). Republicans are still less segregationist on neighbourhoods in the 1970s (47 against 57). Special help still divides the parties only later (60 D and 53 R, then 54 and 71). Holders are 52 percent Democrats and 20 Republicans, then 33 and 34. No conclusion changes.

**Eleven ex-Confederate states.** The file does not permit it: it has nine census divisions and no states. In the two South Central divisions alone (six ex-Confederate states, Kentucky and Oklahoma) the associations, the 1970s neighbourhood gap and the 1990s gap on special help all hold. That leaves out Virginia, the Carolinas, Georgia and Florida.

## 4. Do the conclusions follow?

**"Kept most of the pattern": only on a narrower claim.** Six of eleven is barely more than half, and with neighbouring subjects it is under half. It is most of the pattern for bills that changed the law (six of eight): voting rights both times, fair housing until 1988, the reach of the statutes. Colmer opposed everything, so the seat kept a part. The text's next sentences say this well; "most" should be tied to them.

**"Party does not explain it": true of the national party, not of Southern Republicans.** Lott voted against the Republican majority on five of the eleven. But most Southern Republicans voted no with Lott in 1975 (17–10), on lawyers' fees (14–11), on fair housing in 1980 (20–10), on the holiday in 1983 (22–13) and on the 1988 override (38–1). Lott parted from them only in 1981 (they voted 22–13 yes) and 1984 (24–11 yes). The pattern may therefore belong to the region's new Republicans as much as to Colmer's seat. Lott was still at the far end: of nine Southern Republicans with votes on at least eight of the measures, only one opposed a larger share. That is what is left for the seat to explain.

**"The electorate does not explain it": too strong.** Whitten shows that a Mississippi member could change and survive. That is not evidence that Lott's voters did not matter, and the text itself grants that the districts differed. A second neighbour also goes unmentioned: Sonny Montgomery, a Democrat throughout, opposed five of the eleven, including the Voting Rights Act in 1981 and the bill of 1984. So of two Democratic neighbours one changed and one largely did not, which weakens the clean contrast. It helps the text in one way: party label settled little. I did not look up the Black share of the districts.

**"The segregationist answers hang together in both parties": follows,** as association. "Several answers that stood or fell together" does not. In the 1990s about four in ten of those who would not vote for a Black president did not assert the neighbourhood right. Correlations among five race questions run from about 0.2 to 0.5 in the 1970s, in both parties, and are somewhat lower among Republicans by the 1990s.

**"It did not go over to the Republicans whole": follows.** Holding fell by more than half in both parties, and Republicans never held these views more often by more than sampling error. One limit should be stated: these are fresh samples, so they cannot show what any individual who changed parties kept.

## 5. Corrections, ready to paste

**Section 5, the Lott paragraph:**

> Lott, between 1973 and 1988, voted against extending the Voting Rights Act in 1975 and again in 1981, against awarding lawyers' fees to people who won civil rights suits in 1976, against stronger enforcement of fair housing in 1980, and against restoring the full reach of the civil rights laws in 1984 and 1988. But Lott voted for funds for the Commission on Civil Rights in 1977 and 1979, and in 1988 for the fair housing amendments, for the counting of hate crimes and for a commission on racial violence (Lewis et al. n.d.). Of the eleven measures Lott opposed six. Two votes fall just outside the rule: against the holiday for Martin Luther King, in 1979 and 1983, and for a ban on discrimination in lending, in 1976.

**The next paragraph, first sentence:**

> That is a good part of the same pattern, and not all of it.

**The rival explanations:**

> The first rival explanation fails for the party as a whole. On the lawyers' fees, on fair housing in 1980, on both extensions of the Voting Rights Act, on the King holiday in 1983 and on the bill of 1984, most House Republicans voted yes. In 1981 all but 17 of them did, and Lott was one of the 17. It does better for the Republicans of the South, most of whom voted as Lott did on all of these except the extension of 1981 and the bill of 1984. What the seat kept, other new Republican seats in the region may have had as well. The second is weakened by a Democrat.

**Whitten:**

> Through 1976 Whitten voted as Colmer had, and joined Lott in opposing the Voting Rights Act and the lawyers' fees. From 1977 Whitten voted for every measure on the list: for the Commission, for fair housing, for the Voting Rights Act, for the restoration of the civil rights laws and for overriding the president's veto of it, and for the holiday as well.

After "hold a seat for decades", add:

> Nor did every Democrat move. Sonny Montgomery, who represented another Mississippi district as a Democrat throughout, still voted against the Voting Rights Act in 1981.

**The summary sentence:**

> One neighbour kept the party and changed the pattern. The other seat changed the party and kept much of the pattern.

**"What the voters kept", the income sentence:**

> On whether the government should reduce differences of income they had differed from the start, and still did.

**The same part, "57 percent and 58":** add "though few were asked".

**The last paragraph:**

> The open defence of segregation was a character in a loose sense, several answers that tended to go together in either party, and it had no party of its own once the Democrats gave it up.

**Section 7:**

- "A single vote in 1975 put Lott and Whitten on the same side, and gave no warning of 1981" → "Until 1979 Lott and Whitten voted alike, which gave no warning of 1981."
- "went on opposing most of what that Democrat had opposed, for sixteen years, on some occasions against nearly the whole of the Republican Party" → "went on opposing much of what that Democrat had opposed, for sixteen years, and in 1981 against nine in ten of the Republicans who voted"
- "the likeness can be checked and most of it is there" → "the likeness can be checked and much of it is there"

**The note:** replace "The measures were found by searching the files' descriptions, so one described in other terms may have been missed" with:

> The measures were found from the files' descriptions and issue codes, before the members' votes were read. The list, the scripts and the results under other rules of selection are in the `analysis` directory. One vote is mislabelled in the files: roll call 360 of the 92nd Congress is the conference report on the Equal Employment Opportunity Act of 1972.

Replace "The comparison of parties on that question has a margin of about five or six points either way" with:

> The comparison of parties on that question has a margin of five or six points either way in the 1970s and about four in the early 1990s. On special help in 1975 the margin is about thirteen.

**No change needed.** The abstract's "on voting, housing and the reach of the law, though not on everything" is right, and so is section 6 on Whitten. Sections 1 and 3 repeat none of these counts.
