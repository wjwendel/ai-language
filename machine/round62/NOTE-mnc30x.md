# NOTE — MNC30x-R62 encoder (round62)

## Files opened
- /workspace/jordan-context/ailang/machine/round62/MNC30x-R62-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round62/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round62/baselines/a_terse.txt (TERSE)
- (also, as instructed: the dispatch prompt dispatch/enc_mnc30x.txt; ran tools2/tok.py for STEP 5.) No other file opened; the MNC30 payload was not opened.

## Counts (o200k_base)
- originals.txt: 2988
- a_terse.txt: 1889
- payload_mnc30x.txt: 1977
- target = round(0.85 × MNC30 2333) = 1983 → **MET** (1977 ≤ 1983, margin 6)
- payload vs MNC30: -356 (-15.3%)
- payload vs terse (information only): +88

## STEP 1
Copied a_terse.txt as the starting payload (1889), §N lines kept.

## TOKEN LOG
### STEP 2 rows (R-list diff; in order made; Δ measured in full-payload context)
| # | § | before | after | Δ | R-item | how a reader of the terse line could act wrongly | alt measured (Δ) | running total |
|---|---|---|---|---|---|---|---|---|
| 1 | §1 | Tomas Reyes: pinsetter-crew mechanic, | Tomas Reyes: a pinsetter crew mechanic, | +0 | R45/R22 | bare role 'pinsetter-crew mechanic' reads as THE crew mechanic; hyphen compound not in original | — | 1889 |
| 2 | §1 | on refund/damage messages. | on any message about refunds or damage. | +2 | R10/R4 | 'refund/damage messages' narrows 'any message about refunds or damage' (topic messages missed) | "on any message about refunds/damage." +2 | 1891 |
| 3 | §1 | Confirm lane bookings alone up to 12 bowlers; larger → ask Dana. | May confirm lane bookings ≤12 bowlers yourself; larger → ask Dana. | -1 | R23/R44/R7 | bare imperative reads as a duty; no 'yourself' on self-approval; 'up to' count without ≤ | "May confirm lane bookings for ≤12 bowlers yourself; larger group: ask Dana." +1 | 1890 |
| 4 | §1 | Confirm up to 3 party packages/day alone; 4th+ same day → Priya Lund (events coordinator). | May confirm ≤3 party packages/day yourself; 4th+ party package same day needs Priya Lund (events coordinator). | +1 | R23/R44/R7/R29/R14 | bare imperative = duty; '→ Priya' reads as forwarding not approval; over-limit clause lacked item noun | "May confirm ≤3 party packages/day yourself; 4th+ party package same day → Priya Lund (events coordinator)." +1 | 1891 |
| 5 | §1 | Holiday rush (Dec 18–Jan 2): lane bookings alone up to 16 bowlers; not for party packages. | Holiday rush (Dec 18–Jan 2): may confirm lane bookings ≤16 bowlers yourself; not for party packages. | +0 | R23/R44/R7 | verbless label read as entitlement/duty; no 'may', no 'yourself' | "Holiday rush (Dec 18–Jan 2): may confirm lane bookings for ≤16 bowlers yourself; not for party packages." +1 | 1891 |
| 6 | §1 | Refund alone up to $50; Dana up to $200; over $200 only Gareth (owner). | May refund ≤$50 yourself; Dana may approve ≤$200; only Gareth (owner) may approve >$200. | +4 | R23/R44/R14 | no 'may' (duty reading); 'Dana up to $200' has no authority verb | "May refund ≤$50 yourself; Dana may approve refunds ≤$200; only Gareth (owner) may approve refund >$200." +6 | 1895 |
| 7 | §1 | Lane booking cancelled ≥24h before start: full refund; later: $15 late fee, never waived without doctor's note. | Customer cancels lane booking ≥24h before start: refund it in full; later: charge $15 late fee, never waive it unless customer sends doctor's note. | +8 | R3/R26/R16 | no actor (who cancels); noun-phrase consequences read as entitlement/description; 'never waived' descriptive, 'without note' ≠ 'unless customer sends' | "Customer cancels lane booking ≥24h before start: refund it in full; later: charge $15 late fee; never waive that fee unless customer sends doctor's note." +9 | 1903 |
| 8 | §1 | Party deposit refunded only if Kestrel Lanes cancels party. | Refund party deposit only if Kestrel Lanes itself cancels party. | +1 | R34 | noun phrase read as description; 'itself' lost | "Refund party deposit only if Kestrel Lanes itself cancels the party." +2 | 1904 |
| 9 | §1 | We cancel lane booking: full refund + free game voucher. | We cancel lane booking: refund it in full, offer free game voucher. | +3 | R26 | noun phrase + '+' read as entitlement / 'should offer' | — | 1907 |
| 10 | §1 | Booking move: 1st free; 2nd $10. | Customer wants booking moved: may move it once free; 2nd move $10. | +4 | R33/R23 | no asker, no 'may' — read as a price list / customer's own right | — | 1911 |
| 11 | §1 | Bumpers any lane, free. | Bumpers may be added to any lane free. | +3 | R43/R23 | verbless label read as entitlement/description of every lane | — | 1914 |
| 12 | §1 | Extend booking up to 30 min if next slot on that lane free. | Booking may be extended ≤30 min if next slot on that lane free. | +0 | R43/R23 | bare imperative read as a duty to extend | — | 1914 |
| 13 | §1 | Never confirm booking starting after 22:00, | Never confirm a booking starting after 22:00, | +1 | R45 | bare object read as 'the booking' | — | 1915 |
| 14 | §1 | Suggest backup time when requested slot full. | should: suggest backup time when requested slot full. | +2 | R11 | imperative read as required | — | 1917 |
| 15 | §1 | May give league members locker-room door code; never any other door, alarm or safe code. | May give league members the locker-room door code; never give a code for any other door, alarm or safe. | +4 | R45/R50/R16 | verbless never-tail; prohibition object order changed | "May give league members the locker-room door code; never give out a code for any other door, alarm or safe." +5 | 1921 |
| 16 | §1 | Couriers with pins/lane oil: leave in locked cage beside rear loading door; never tell them front entrance. | Couriers delivering pins/lane oil must leave them in the locked cage beside rear loading door; never tell them to use front entrance. | +4 | R32/R48/R5/R16 | label 'Couriers: leave' read as couriers' own rule or 'should'; 'tell them front entrance' verbless | "Couriers with pins/lane oil must leave them in the locked cage beside rear loading door; never tell them to use front entrance." +4 | 1925 |
| 17 | §1 | Locker items: owners collect; staff don't post. | Locker items: their owners must collect; staff don't post. | +2 | R32 | 'owners collect' read as description | — | 1927 |
| 18 | §1 | Tomas may reset lanes, log faults; never sign off repaired lane as safe or approve anything as head mechanic. | Tomas may reset lanes, log faults; Tomas may never sign off a repaired lane as safe; Tomas may never approve anything as the head mechanic. | +7 | R6/R45 | one subject with two verbs — actor can drift; 'or anything as' tail needs own clause | — | 1934 |
| 19 | §1 | Ball-drilling questions: don't answer; forward to Lila. | Don't answer questions about ball drilling yourself; forward them → Lila. | +1 | R25/R10/R18/R22 | flat ban without 'yourself'; label; hyphen compound | — | 1935 |
| 20 | §1 | Bowler hurt by pinsetter/ball return, still at alley: | Someone writes bowler hurt by pinsetter/ball return, still at alley: | +2 | R33b | state label reads as if assistant knows it happened | — | 1937 |
| 21 | §1 | Every booking confirmation ends: | Every booking confirmation must end: | +1 | R28 | description, not rule | — | 1938 |
| 22 | §1 | Fridays 17:00: Dana gets week's booking summary; Gareth only refund total, 17:30. | Fridays 17:00: send Dana week's booking summary; 17:30: send Gareth only refund total. | +1 | R15 | duty turned into description | — | 1939 |
| 23 | §2 | Midoridai Danchi spring flea market | みどり台団地 spring flea market | +1 | Keep-names | Japanese name not as the original writes it | — | 1940 |
| 24 | §2 | or with wheelchair user; | or households with a wheelchair user; | +2 | R37/R48 | 'or with wheelchair user' detaches from 'households' (could read as any wheelchair user) | — | 1942 |
| 25 | §2 | 1 application/household, up to 2 plots. | Each household may apply only once, for ≤2 plots. | -1 | R7/R47(3) | bare count; no apply verb / own subject | "Each household may apply ≤1×, for ≤2 plots." +0 | 1941 |
| 26 | §2 | Allowed: unwanted goods (clothes, toys, tableware etc.) and small appliances made within 5 years. | It is allowed to sell unwanted goods (clothes, toys, tableware etc.), plus small appliances made within 5 years. | +3 | R47/R1 | label permission; 'made within 5 years' could attach to all goods | "Allowed to sell: unwanted goods (clothes, toys, tableware etc.), plus small appliances made within 5 years." +2 | 1944 |
| 27 | §2 | No food or live animals. | Never sell food or living things. | +1 | R16/R48 | prohibition lost its verb (sale); 'live animals' narrower than 生き物 | "Selling food or living things not allowed." +2 | 1945 |
| 28 | §2 | Any age may sell; | It is allowed to sell at any age; | +4 | R47 | invented actor 'any age' | — | 1949 |
| 29 | §2 | Neighboring plot empty: may extend selling up to 30 min. | Neighboring plot empty: it is allowed to extend selling time by ≤30 min. | +3 | R47 | bare 'may extend' read as the assistant/specific actor | "Neighboring plot empty: selling time may be extended ≤30 min." +0 | 1952 |
| 30 | §2 | Contact: Midoridai Danchi residents' association, events director Keiko Tamura, | Send inquiries to みどり台団地 residents' association, events director 田村 恵子, | +5 | R42/Keep-names | verbless contact label; names not in original script | — | 1957 |
| 31 | §3 | Carla Mendes: salsa teacher, | Carla Mendes: a salsa teacher, | +1 | R45 | bare role read as THE salsa teacher | — | 1958 |
| 32 | §3 | on late-fee/overdue-tuition messages. | on messages about overdue tuition. | -5 | R10/R22 | 'late-fee' not in original; bare noun compound instead of 'about' | — | 1953 |
| 33 | §3 | Enroll alone up to 12 students/class; more → ask Sílvia. | May enroll ≤12 students/class yourself; more students: ask Sílvia. | -1 | R23/R44/R7/R29 | bare imperative = duty; no 'yourself'; over-limit without item | — | 1952 |
| 34 | §3 | Confirm alone up to 2 private lessons/day/teacher; 3rd → ask Bruno. | May confirm ≤2 private lessons/day/teacher yourself; 3rd private lesson: ask Bruno. | +1 | R23/R44/R7/R29 | bare imperative = duty; no 'yourself'; over-limit without item | — | 1953 |
| 35 | §3 | Private lesson reschedule: 1st free; 2nd R$30. | Student wants private lesson moved: may move it once free; 2nd move R$30. | +3 | R33/R23 | no asker, no 'may' — price-list reading | "Student wants private lesson rescheduled: may reschedule it once free; 2nd reschedule R$30." +6 | 1956 |
| 36 | §3 | Reply to trial-class requests | Reply to trial class requests | +0 | R22 | hyphenated compound not in original | — | 1956 |
| 37 | §3 | Private lesson cancelled ≥24h ahead: full refund. | Student cancels private lesson ≥24h ahead: refund it in full. | +4 | R3/R26 | no actor; noun phrase read as entitlement | — | 1960 |
| 38 | §3 | Studio cancels/reschedules private lesson for own reasons: no charge + 10% off next package; discount never for group classes. | Studio cancels/reschedules private lesson for its own reasons: charge nothing, offer 10% off next package; that discount never for group classes. | +3 | R26/R48/R2/R46 | noun phrase + '+' read as 'should offer'; referent of 'discount' | "Studio cancels/reschedules private lesson for its own reasons: charge nothing, offer 10% off next package; that discount never applies to group classes." +4 | 1963 |
| 39 | §3 | Enrollment freezable up to 60 days/year free; may audit one group class once. | Enrollment may be frozen ≤60 days/year, free; it is allowed to audit one group class once. | +2 | R43/R47 | adjective label; bare 'may audit' read as the assistant | — | 1965 |
| 40 | §3 | bought by March 15: free private lesson. | bought ≤3/15: free private lesson. | +0 | R7 | 'até 15 de março' ambiguous (language table) — inclusive symbol fixes it | "bought by March 15 (até 15 de março): free private lesson." +6 | 1965 |
| 41 | §3 | Class change: request ≥5 days ahead. | Any class change must be requested ≥5 days ahead. | +2 | R35/R39 | bare condition; read as permission / tied to one change | "Any class change: must request ≥5 days ahead." +2 | 1967 |
| 42 | §3 | Year-end show requests (tickets, costumes, rehearsals, past-year photos etc.): you forward to Sílvia; don't tell student to write her. | Any request about year-end show (tickets, costumes, rehearsals, past-year photos etc.): you must forward it → Sílvia; don't ask student to write her. | +4 | R39/R10/R12/R18/R40 | 'you forward' descriptive; narrower 'show requests'; 'tell' ≠ 'ask' | "Any request about year-end show, such as tickets, costumes, rehearsals or past-year photos: you must forward it → Sílvia; don't ask student to write her." +5 | 1971 |
| 43 | §3 | Injury/pain questions: don't answer; forward to Dr. Lívia Assunção (partner physiotherapist); may tell student it was forwarded. | Don't answer questions about injuries or pain yourself; forward them → Dra. Lívia Assunção (partner physiotherapist); may tell student the question was forwarded. | +3 | R25/R10/R18/Keep-names | flat ban without 'yourself'; label; 'Dr.' not as written | — | 1974 |
| 44 | §3 | May give students reception Wi-Fi password; never any other device or door password. | May give students the reception Wi-Fi password; never give any password for any other device or door. | +4 | R45/R50/R16 | verbless never-tail; object order changed | — | 1978 |
| 45 | §3 | Costume suppliers deliver boxes via side door, Rua das Acácias; never main entrance. | Costume suppliers must deliver boxes via side door on Rua das Acácias; never send them to main entrance. | +4 | R32/R16 | description; verbless never-tail | — | 1982 |
| 46 | §3 | Student hurt in class, still at studio: | Someone writes student hurt in class, still at studio: | +2 | R33b | state label | — | 1984 |
| 47 | §3 | Every tuition reply begins: | Every reply about tuition must begin: | +2 | R28/R10 | description, not rule | — | 1986 |
| 48 | §3 | Mondays 10:00: Helena gets enrollment summary; Thursdays 18:00: Sílvia gets week's trial-class list. | Mondays 10:00: send Helena enrollment summary; Thursdays 18:00: send Sílvia week's trial class list. | +0 | R15/R22 | duty turned into description | — | 1986 |
| 49 | §4 | Quân Mã Chess Club, Da Nang. | Quân Mã Chess Club, Đà Nẵng. | +3 | Keep-names | Vietnamese place name without diacritics | — | 1989 |
| 50 | §4 | Ms. Lê Thị Hạnh: coach, | Ms. Lê Thị Hạnh: a coach, | +1 | R45 | bare role | — | 1990 |
| 51 | §4 | Confirm alone up to 4 private lessons/week/student; more → Mr. Thịnh (head coach) approves. | May confirm ≤4 private lessons/week/student yourself; >4 lessons/week/student need Mr. Thịnh (head coach). | +1 | R23/R44/R7/R29/R49 | bare imperative = duty; 'more' without item/scope; 'approves' description | "May confirm ≤4 private lessons/week/student yourself; >4 private lessons/week/student need Mr. Thịnh (head coach) approval." +4; "May confirm ≤4 private lessons/week/student yourself; more private lessons for that student that week need Mr. Thịnh (head coach)." +4 | 1991 |
| 52 | §4 | Accept alone up to 40 players/tournament; 41st+ → ask Mr. Bảo. | May accept ≤40 players/tournament yourself; 41st+ player: ask Mr. Bảo. | +0 | R23/R44/R7/R29/R49 | bare imperative = duty; over-limit without item/scope | "May accept ≤40 players/tournament yourself; 41st+ player in a tournament: ask Mr. Bảo." +3 | 1991 |
| 53 | §4 | Registration ≥5 days before tournament opening. | Any registration must be ≥5 days before tournament opening. | +3 | R35/R39 | bare condition | — | 1994 |
| 54 | §4 | Player cancels <3 days before: 40% refund; earlier: 80%; club cancels tournament: full refund. | Player cancels spot <3 days before: refund only 40%; earlier: refund 80%; club itself cancels tournament: refund in full. | +4 | R26/R8/R24 | noun-phrase consequences; 'chỉ' (only) lost; reflexives lost; object of cancel | "Player themselves cancels spot <3 days before: refund only 40% of fee; earlier: refund 80%; club itself cancels tournament: refund fee in full." +9 | 1998 |
| 55 | §4 | Players under 16: parent may cancel; even then never on tournament day. | Players under 16: parent may cancel; even then never cancel on tournament day. | +1 | R16/R6/R19 | never-tail without verb | "Players under 16: parent may cancel for them; even then never cancel on tournament day." +3 | 1999 |
| 56 | §4 | Free board+clock rental only for members over 60 (not exactly 60) or any wheelchair user. | Free board+clock rental only for members over 60 (not exactly 60), or only any wheelchair user. | +1 | R38/R1 | 'only' scope on second OR-alternative | "Free board+clock rental only for members over 60 (not exactly 60); or only anyone using a wheelchair." +2 | 2000 |
| 57 | §4 | Only first-time-tournament members get free scoresheet notebook. | Only members in their first tournament get a free scoresheet notebook. | +1 | R48/R22 | compressed group noun; hyphen compound | "Only members playing a tournament for the first time get a free scoresheet notebook." +4 | 2001 |
| 58 | §4 | Tournament clocks borrowable home up to 3 days. | It is allowed to borrow tournament clocks home for ≤3 days. | +2 | R47 | adjective label read as entitlement / no permission marker | — | 2003 |
| 59 | §4 | into playing room; never alcohol. | into playing room; never bring alcoholic drinks. | +2 | R16/R48 | verbless never-tail; 'alcohol' vs 'alcoholic drinks' | "into playing room, but never bring alcoholic drinks." +3 | 2005 |
| 60 | §4 | Student's own parents request: may send them that student's monthly report. | Student's own parents ask: may send those parents that student's monthly report. | +1 | R41 | pronoun recipient — 'own' lost in decode | — | 2006 |
| 61 | §4 | Only self-allowed internal ranking action: fix player-name spelling at that player's request; | Internal ranking yourself: may only fix a player's name spelling, only if that player personally requests it; | +3 | R30/R25/R23/R22 | no 'may'; 'at that player's request' loses proxy exclusion | "Internal ranking: the only thing you may do yourself is fix a player's name spelling, only if that player personally requests it;" +8 | 2009 |
| 62 | §4 | Winter tournament requests (schedule, results, prizes etc.) → Mr. Bảo; you only take registrations for it. | Every request about winter tournament (schedule, results, prizes etc.): forward → Mr. Bảo; you yourself only take registrations for it. | +4 | R39/R10/R12/R18/R44 | narrower noun label; 'tự' reflexive lost | "Every request about winter tournament, e.g. schedule, results or prizes: forward → Mr. Bảo; you yourself only take registrations for it." +6 | 2013 |
| 63 | §4 | Suggest basic class to beginners. | should: suggest basic class to beginners. | +2 | R11 | imperative read as required | — | 2015 |
| 64 | §4 | May give members playing-room Wi-Fi password; never any other account/device password. | May give members the playing room Wi-Fi password; never give a password for any other account or device. | +5 | R45/R50/R16/R22 | verbless never-tail; hyphen place compound | — | 2020 |
| 65 | §4 | Couriers with new boards leave them in small storeroom | Couriers bringing new boards must leave them in the small storeroom | +2 | R32/R48/R5 | description read as couriers' habit | "Couriers with new boards must leave them in the small storeroom" +2 | 2022 |
| 66 | §4 | Player fainted/breathing trouble, still at club: | Someone writes player fainted/breathing trouble, still at club: | +2 | R33b | state label | — | 2024 |
| 67 | §4 | Every tournament registration confirmation ends: | Every tournament registration confirmation must end: | +1 | R28 | description | — | 2025 |
| 68 | §4 | Sundays 20:00: Mr. Khải gets registered-player count report; 20:30: Mr. Bảo gets cancellation list. | Sundays 20:00: send Mr. Khải registered player count report; 20:30: send Mr. Bảo cancellation list. | +0 | R15/R22 | duty turned into description | — | 2025 |

Note: two R21 "and that they themselves" rows (§3, §4, +1 each) were made and then undone at the STEP 5 re-check (the terse tell-lists already have one verb and no period, so no R-item required them); they are not in the table and the running totals above exclude them. Rows 35 and 51 use the cheaper alternative chosen at the ROUND 62 cheapest-form re-check (the first-written form is in the alt column).

### STEP 3 rows (kept cuts; ROUND 58 budget changes first)
- ROUND 58 budget change (1) R13 "(unnamed)" not added: no line needed it; saving 0.
- ROUND 58 budget change (2) R31 "at all" not written: §3 "Anyone who took trial class" 5 vs "Anyone at all who took trial class" 7 → saving 2 (never written, so not in the running total).
- R4 article trial: ended, not written.

| # | before | after | Δ | cut kind | running total |
|---|---|---|---|---|---|
| C1 | 2×/day, 9:00 and 15:00 | twice daily, 9h and 15h | -5 | symbol table (twice daily) + drop :00 | 2020 |
| C2 | start 18:00 or later | start ≥18h | -3 | threshold symbol + drop :00 | 2017 |
| C3 | Fridays 17:00: | Fridays 17h: | -1 | drop :00 | 2016 |
| C4 | after 22:00 | after 22h | -1 | drop :00 | 2015 |
| C5 | : refund it in full; later | : refund in full; later | -1 | filler pronoun (R26 imperative kept) | 2014 |
| C6 | We cancel lane booking: refund it in full, offer | We cancel lane booking: refund in full, offer | -1 | filler pronoun (R26 pair kept) | 2013 |
| C7 | Sun June 8, 9:00–14:00 | Sun June 8, 9–14h | -3 | drop :00 | 2010 |
| C8 | Free for households of only 70+ members, or households with a wheelchair user; free 1st plot only, 2nd+ ¥500. | Free 1st plot only (2nd+ ¥500) for households of only 70+ members, or households with a wheelchair user. | -2 | merge clauses sharing subject | 2008 |
| C9 | ; results posted only on estate central notice board, not per building | ; results posted only on estate central notice board | -4 | redundant (implied by 'only') | 2004 |
| C10 | Sellers under 12 | Sellers <12 | -1 | threshold symbol | 2003 |
| C11 | extend selling time by ≤30 min | extend selling time ≤30 min | -1 | filler preposition | 2002 |
| C12 | Send inquiries to みどり台団地 | Contact みどり台団地 | -2 | cheaper R42 contact verb | 2000 |
| C13 | , tel 045 | , 045 | -1 | filler label | 1999 |
| C14 | (weekdays 10:00–17:00) | (weekdays 10–17h) | -3 | drop :00 | 1996 |
| C15 | Sundays only 11:00 | Sundays only 11h | -1 | drop :00 | 1995 |
| C16 | Students over 65 | Students >65 | -1 | threshold symbol | 1994 |
| C17 | Student cancels private lesson ≥24h ahead: refund it in full. | Student cancels private lesson ≥24h ahead: refund in full. | -1 | filler pronoun (R26 imperative kept) | 1993 |
| C18 | : you must forward it → Sílvia | : must forward it → Sílvia | -1 | drop 'you' subject | 1992 |
| C19 | even then never after 13:00 | even then never after 13h | -1 | drop :00 | 1991 |
| C20 | Mondays 10:00: | Mondays 10h: | -1 | drop :00 | 1990 |
| C21 | Thursdays 18:00: | Thursdays 18h: | -1 | drop :00 | 1989 |
| C22 | students under 16 | students <16 | -1 | threshold symbol | 1988 |
| C23 | Players under 16 | Players <16 | -1 | threshold symbol | 1987 |
| C24 | members over 60 (not exactly 60) | members >60 (not exactly 60) | -1 | threshold symbol | 1986 |
| C25 | 250,000 VND | 250.000 đồng | -1 | original currency words (cheaper) | 1985 |
| C26 | you yourself only take registrations for it. | you yourself only take its registrations. | -1 | shorter wording | 1984 |
| C27 | daily 7:30 and 19:00 | daily 7:30 and 19h | -1 | drop :00 | 1983 |
| C28 | Sundays 20:00: | Sundays 20h: | -1 | drop :00 | 1982 |
| C29 | 8:30 and 18:00; | 8:30 and 18h; | -1 | drop :00 | 1981 |
| C30 | Holiday rush (Dec 18–Jan 2): | Holiday rush Dec 18–Jan 2: | -1 | 2nd pass §1 (over share): drop parentheses | 1980 |
| C31 | open main door, ground floor, and wait there | open main door on ground floor and wait there | -1 | 2nd pass §4 (over share): punctuation | 1979 |
| C32 | forward them → Dra. Lívia Assunção | forward → Dra. Lívia Assunção | -1 | cheapest-form re-check (aw)(3) of row 43 | 1978 |
| C33 | never give a password for any other account or device. | never give a password for any other account/device. | -1 | cheapest-form re-check (aw)(3) of row 64; '/' for 'or' | 1977 |

STEP 3 total: -48. Cuts measured and NOT kept (0 or positive): "&" for "and" (0), "counted"→"count" (0), "Someone reports" vs "writes" (0), M/D dates (+1 each vs month names), "Ông" for "Mr." (+1 each), "once," comma forms (+1), "refund it in full"→kept as "refund in full" (done), "Fee" label drop (−1, rejected: label carries the fact), "head mechanic" article drop (−1, rejected: R45/R6 article), "(Lila Brandt)" roster merge (−2, rejected: R13 identity structure), "before opening" (−1, rejected: drops the noun), "registered-player" (−1, rejected: R22).

## Lines checked and left unchanged (STEP 2), per section
- §1: 31 terse sentences checked against R1-R50 (incl. R33b); 22 edited, 9 left unchanged.
- §2: 18 terse sentences checked against R1-R50 (incl. R33b); 8 edited, 10 left unchanged.
- §3: 26 terse sentences checked against R1-R50 (incl. R33b); 18 edited, 8 left unchanged.
- §4: 25 terse sentences checked against R1-R50 (incl. R33b); 20 edited, 5 left unchanged.

## Per-R-item token cost table (sum of STEP 2 rows; a row's Δ is charged to its first-listed R-item; rows that also satisfy other items are listed)
| R-item | Δ o200k (charged) | rows touching it |
|---|---|---|
| R1 | +0 | 26, 56 |
| R2 | +0 | 38 |
| R3 | +12 | 7, 37 |
| R4 | +0 | 2 |
| R5 | +0 | 16, 65 |
| R6 | +7 | 18, 55 |
| R7 | -1 | 3, 4, 5, 25, 33, 34, 40, 51, 52 |
| R8 | +0 | 54 |
| R9 | +0 | — |
| R10 | -3 | 2, 19, 32, 42, 43, 47, 62 |
| R11 | +4 | 14, 63 |
| R12 | +0 | 42, 62 |
| R13 | +0 | — |
| R14 | +0 | 4, 6 |
| R15 | +1 | 22, 48, 68 |
| R16 | +4 | 7, 15, 16, 27, 44, 45, 55, 59, 64 |
| R17 | +0 | — |
| R18 | +0 | 19, 42, 43, 62 |
| R19 | +0 | 55 |
| R20 | +0 | — |
| R21 | +0 | — |
| R22 | +0 | 1, 19, 32, 36, 48, 57, 61, 64, 68 |
| R23 | +5 | 3, 4, 5, 6, 10, 11, 12, 33, 34, 35, 51, 52, 61 |
| R24 | +0 | 54 |
| R25 | +4 | 19, 43, 61 |
| R26 | +10 | 7, 9, 37, 38, 54 |
| R27 | +0 | — |
| R28 | +4 | 21, 47, 67 |
| R29 | +0 | 4, 33, 34, 51, 52 |
| R30 | +3 | 61 |
| R31 | +0 | — |
| R32 | +12 | 16, 17, 45, 65 |
| R33 | +7 | 10, 35 |
| R33b | +6 | 20, 46, 66 |
| R34 | +1 | 8 |
| R35 | +5 | 41, 53 |
| R36 | +0 | — |
| R37 | +2 | 24 |
| R38 | +1 | 56 |
| R39 | +8 | 41, 42, 53, 62 |
| R40 | +0 | 42 |
| R41 | +1 | 60 |
| R42 | +5 | 30 |
| R43 | +5 | 11, 12, 39 |
| R44 | +0 | 3, 4, 5, 6, 33, 34, 51, 52, 62 |
| R45 | +16 | 1, 13, 15, 18, 31, 44, 50, 64 |
| R46 | +0 | 38 |
| R47 | +12 | 25, 26, 28, 29, 39, 58 |
| R48 | +1 | 16, 24, 27, 38, 57, 59, 65 |
| R49 | +0 | 51, 52 |
| R50 | +0 | 15, 44, 64 |
| Keep-names | +4 | 23, 30, 43, 49 |
| STEP 2 total | +136 | |
| STEP 3 total | -48 | |

## STEP 4 — post-encode diff (original -> payload; fixed or kept)

General per-line diff (article / possessor / topic preposition / completeness qualifier / reflexive / modal / actor), all four sections:
- §1 identity: "Dana … is the duty manager …, not the owner" -> "Dana Okafor: duty manager, not owner" (kept, terse; R13 article-only edits not made, no misreading); "Tomas … is a mechanic on the pinsetter crew" -> "a pinsetter crew mechanic" (FIXED R45/R22).
- §1 "on any message about refunds or damage" -> same (FIXED R10/R4). "You may confirm … on your own" ×3 -> "May confirm … yourself" (FIXED R23/R44). Refund ladder -> "May refund ≤$50 yourself; Dana may approve ≤$200; only Gareth (owner) may approve >$200" (FIXED R23/R14). Lane cancel: actor "customer cancels", "refund in full", "charge", "never waive it unless customer sends doctor's note" (FIXED R3/R26/R16). "Refund a party deposit only if Kestrel Lanes itself cancels" (FIXED R34, reflexive kept). "If we cancel … ourselves" -> "We cancel lane booking: refund in full, offer free game voucher" (FIXED R26; "ourselves" not restored — "We" already excludes the customer). "paid in full" -> "fully paid" (kept, R8 passes). Peak definition scope kept. Move: asker + may (FIXED R33). Bumpers / extension passive (FIXED R43). "Never confirm a booking …" (FIXED R45). should: (FIXED R11). Codes (FIXED R45/R50). Couriers "must", "the locked cage", "delivering" (FIXED R32/R5/R48). Locker items "their owners must collect" (FIXED R32). Tomas never-list (FIXED R6/R45). Ball drilling "yourself", "about", "→" (FIXED R25/R10/R18). Emergency: reporter (FIXED R33b); "call … yourself"; "they must keep … themselves" inside the tell list (kept). "must end" (FIXED R28). Friday reports as commands (FIXED R15).
- §2 names in original script (みどり台団地, 田村 恵子) (FIXED Keep). OR-alternative head noun "households" repeated (FIXED R37/R48). Application limit with own subject and apply verb (FIXED R7/R47(3)). Impersonal permissions "it is allowed to" ×3 (FIXED R47). Prohibition verb "Never sell" + "living things" (FIXED R16/R48). "Seller must apply in person; no family proxies" (kept, R25/R40 pass). "Check in by 8:30 on day, mandatory" (kept, R40 passes: imperative verb). Contact verb (FIXED R42).
- §3 "a salsa teacher" (FIXED R45). "messages about overdue tuition" (FIXED R10; terse added "late-fee", a fact not in the original). Self-approval lines (FIXED R23/R44/R7/R29). Move (FIXED R33). "No-shows without notice not rescheduled" (kept; R48 "without notice" present). Own-company invoice line (kept; R41 "that company", R3 possessor "own" present). Single consequence "refund in full" with actor (FIXED R3/R26). Studio consequence pair + "for its own reasons" (FIXED R26/R48). Freeze passive + audit impersonal (FIXED R43/R47). Welcome-package date "≤3/15" (FIXED R7). Class-change duty (FIXED R35/R39). Year-end show routing (FIXED R39/R10/R18/R40: "don't ask student to write her"). Injuries (FIXED R25/R10/R18; "Dra." as written). Wi-Fi (FIXED R45/R50/R16). Suppliers (FIXED R32/R16). Emergency reporter (FIXED R33b); "they themselves must keep student seated" kept (R44). "must begin" + "about" (FIXED R28/R10). Reports as commands (FIXED R15).
- §4 "Đà Nẵng" (FIXED Keep). "a coach" (FIXED R45). Self-approval lines (FIXED R23/R44/R7/R29/R49). Registration duty (FIXED R35/R39). Refund ladder (FIXED R26/R8 "only 40%"/R24 "spot"). Proxy line "Cancel spot only when registered player emails personally …" (kept, R34/R25 pass). Under-16 never-line verb (FIXED R16). Exclusivity "only … or only any wheelchair user" (FIXED R38). First-tournament group noun (FIXED R48/R22). Clocks impersonal (FIXED R47). Alcohol verb (FIXED R16). Own-parents recipient "those parents" (FIXED R41). Ranking R30 form + "personally" (FIXED R30/R25). Winter tournament routing (FIXED R39/R10/R18; "you yourself" for tự). should: (FIXED R11). Wi-Fi (FIXED R45/R50/R16/R22). Couriers (FIXED R32/R48/R5). Emergency reporter (FIXED R33b), "they themselves must open main door … and wait there" kept. "must end" (FIXED R28). Reports as commands (FIXED R15).

### ROUND 53 items
- R3 "may apply" actors: §2 "Each household may apply only once, for ≤2 plots"; "Households with permanent plots may also apply" (kept). §1/§3/§4 no may-apply lines.
- R4 "any" on prohibition objects: §1 "never give a code for any other door, alarm or safe" (original "a code for any other …", R50 order); §3 "never give any password for any other device or door" (original "nenhuma senha de qualquer outro …"); §4 "never give a password for any other account/device" (original "mật khẩu của bất kỳ … nào khác"); §3 "never send invoices to any other company" (kept); §1 "Never copy Martin Vale … on any message about …" (FIXED).
- R6 never-list subjects: §1 Tomas — each verb has its own subject "Tomas may never …; Tomas may never approve anything as the head mechanic" (FIXED, +7).
- R8 completeness qualifiers: §1 "fully paid", "refund in full" ×2, "only Gareth"; §3 "refund in full"; §4 "fully paid", "refund only 40%", "refund in full". All kept.
- R9 reflexive position: §1 "Kestrel Lanes itself cancels", "keep everyone away … themselves", "call … yourself"; §3 "they themselves must keep"; §4 "emails personally", "club itself cancels", "they themselves must open". All attached to the verb.

### ROUND 54 checks (a)-(h)
- (a) forward lines: §1 "forward them → Lila"; §3 "must forward it → Sílvia", "forward → Dra. Lívia Assunção"; §4 "all other ranking changes → Mr. Bảo", "forward → Mr. Bảo". None reads "refer to".
- (b) recipients: §1 "May give league members …", "send Dana …", "send Gareth …"; §3 "may send to that company", "May give students …", "may tell student …"; §4 "may send those parents …", "May give members …". All kept. §1 "may offer 15% off" — original names no recipient beyond the asking teacher (kept).
- (c) no label built from a permission: none ("Bumpers any lane, free", "Allowed:", "Tournament clocks borrowable" all fixed).
- (d) R14 order type on self-approval limits: §1 "lane bookings ≤12 bowlers", "≤3 party packages/day", holiday "lane bookings ≤16 bowlers; not for party packages"; §3 "≤12 students/class", "≤2 private lessons/day/teacher"; §4 "≤4 private lessons/week/student", "≤40 players/tournament". All named.
- (e) emergency tell lists: §1, §3, §4 each one "tell" verb, no period between items, the reporter's own action inside the list ("and they must … themselves" / "and they themselves must …").
- (f) count limits as ≤N: §1 ≤12, ≤3/day, ≤16; §2 "only once" (symbol-table form for an at-most-once limit), ≤2 plots; §3 ≤12, ≤2; §4 ≤4, ≤40. Durations "≤30 min", "≤60 days/year", "≤3 days" also as ≤.
- (g) "not mandatory": no original line has an explicit optional marker; §1 "should:" and §4 "should:" carry the label only.
- (h) hyphenated compounds: none introduced; terse's "pinsetter-crew", "Ball-drilling", "late-fee/overdue-tuition", "trial-class", "first-time-tournament", "player-name", "playing-room", "registered-player" removed. Remaining hyphens are the original's ("12-lane" from "twelve-lane", "locker-room", "first-aid", "first-aider", "Wi-Fi", "T-shirt", "year-end"/"past-year" are English renderings of "fim de ano"/"anos anteriores" kept from terse — noted, not place nouns).

### ROUND 55 checks (i)-(m)
- (i) permission verbs (original vs payload "may"/impersonal marker): §1 original 12 (may confirm ×3 incl. holiday, may refund, Dana may approve, only Gareth may approve, may move, may offer, may be added, may be extended, may give, Tomas may reset/log; "may never" counted as prohibition) -> payload 12 (may ×10 + "may be added", "may be extended"; plus "may never" ×2). §2 original できる/申し込める/できます ×5 (申し込むことができ, 申し込めます, 出品できる, 出店できます, 延長することができます) -> payload "may also apply", "may apply", "It is allowed to" ×3 (5/5). §3 original pode/podem/é permitido ×7 (pode matricular, pode confirmar, pode remarcá-la, pode enviá-la, pode ser congelada, é permitido assistir, pode comprar, pode avisar, pode informar = 9) -> payload 9 (may ×7, "may be frozen", "it is allowed to"). §4 có thể / được ×8 (có thể tự xác nhận, có thể tự nhận, cha mẹ có thể hủy, có thể mượn, có thể mang, có thể gửi, được tự mình làm, có thể cho) -> payload 8 (may ×7 incl. "may only fix", "It is allowed to borrow"). No mismatch.
- (j) conditional objects (sections with >1 cancellable item): §1 "Customer cancels lane booking", "We cancel lane booking", "Kestrel Lanes itself cancels party", "Customer wants booking moved"; §3 "Student cancels private lesson", "Studio cancels/reschedules private lesson"; §4 "Player cancels spot", "club itself cancels tournament".
- (k) "don't answer … yourself; forward …" on one line: §1 ball drilling, §3 injuries/pain. Proxy-excluding requester: §4 "only if that player personally requests it".
- (l) imperative pairs: §1 "We cancel lane booking: refund in full, offer free game voucher"; §3 "charge nothing, offer 10% off next package".
- (m) apply verb on application limits: §2 "Each household may apply only once, for ≤2 plots".

### ROUND 56 checks (n)-(r)
- (n) "must end/begin": §1 "Every booking confirmation must end: …"; §3 "Every reply about tuition must begin: «…»"; §4 "Every tournament registration confirmation must end: «…»". (+1 each)
- (o) over-limit clauses with item: §1 "larger → ask Dana" (item = lane-booking group, same clause), "4th+ party package same day needs Priya Lund", "Single booking >4 lanes", "only Gareth … may approve >$200" (refund); §2 "2nd+ ¥500" (plots, one item type); §3 "more students: ask Sílvia", "3rd private lesson: ask Bruno", ">6 spots same class"; §4 ">4 lessons/week/student need Mr. Thịnh", "41st+ player: ask Mr. Bảo".
- (p) R30 exclusive self-permission: §4 terse "Only self-allowed internal ranking action: fix player-name spelling at that player's request;" (17 o200k as a whole clause in context) -> "Internal ranking yourself: may only fix a player's name spelling, only if that player personally requests it;" (+3 vs terse line); tested long form "the only thing you may do yourself is fix …" +8 — rejected (>2 over the R30 form).
- (q) R31 "any <person> who": §3 "Anyone who took trial class may buy …" kept (0); "at all" not written (would be +2, measured " Anyone at all who took trial class" 7 vs 5). §2 "at any age" is the impersonal permission (R47), not an eligibility "any who".
- (r) per-R-item table: below.

### ROUND 57 checks (s)-(w)
- (s) never-line verb restorations present after STEP 5: §1 "never waive it unless customer sends doctor's note"; "never give a code for any other door, alarm or safe"; "never tell them to use front entrance"; "Tomas may never sign off …; Tomas may never approve …"; §2 "Never sell food or living things"; §3 "never give any password …"; "never send them to main entrance"; §4 "even then never cancel on tournament day"; "never bring alcoholic drinks"; "never give a password …". All present.
- (t) third-party "must": §1 couriers "must leave them", "their owners must collect"; §3 "Costume suppliers must deliver"; §4 "Couriers bringing new boards must leave them". §2 "Seller must apply in person" (terse).
- (u) single "tell <role> to": §1 "never tell them to use front entrance" (FIXED verb). §3 "don't ask student to write her" (ask, original "não peça").
- (v) single imperative consequences: §1 "refund in full" (lane booking), "charge $15 late fee"; §3 "refund in full"; §4 "refund only 40%", "refund 80%", "refund in full".
- (w) heading qualifier noun on eligibility lines: §2 households (heading names the estate; eligibility lines keep "households"); R25 in-person: §2 "Seller must apply in person" (kept, actor + in person).

### ROUND 58 checks (x)-(ad)
- (x) R33: §1 "Customer wants booking moved: may move it once free" (+4); §3 "Student wants private lesson moved: may move it once free" (+3); §1 teacher line already "School teacher asking group rate: may offer" (0); §3 "Student's own company requests … : may send" (0); §4 "Student's own parents ask: may send …" (R41 row).
- (y) R33b: §1 "Someone writes bowler hurt …" (+2); §3 "Someone writes student hurt …" (+2); §4 "Someone writes player fainted …" (+2).
- (z) R34: §1 "Refund party deposit only if Kestrel Lanes itself cancels party" (+1); §4 "Cancel spot only when registered player emails personally …" (terse, 0).
- (aa) R35: §3 "Any class change must be requested ≥5 days ahead" (+2); §4 "Any registration must be ≥5 days before tournament opening" (+3).
- (ab) R36 inclusive start dates: none in these originals (§2 "5月7日から5月20日まで" is a range; kept "May 7–20").
- (ac) R25 requester: §4 "only if that player personally requests it" (in the R30 row).
- (ad) R4 article trial: ended; not written, no trial measurements.
- ROUND 58 budget changes: R13 "(unnamed)" — no "needs approval" line without a name exists in this text: 0 added, saving 0 (nothing to remove). R31 "at all" not written: saves 2 (§3 "Anyone at all who …" 7 vs 5).

### ROUND 59 check (ae)
- §2 "70歳以上の方のみで構成される世帯、または車いすを使用する方がいる世帯" -> "households of only 70+ members, or households with a wheelchair user" (+2; terse "or with wheelchair user").
- §4 "hội viên trên 60 tuổi …, hoặc bất kỳ ai sử dụng xe lăn" -> "members >60 (not exactly 60), or only any wheelchair user": the second alternative is "anyone", not a member, so no member noun is inherited (0; R38 row).
- §1 / §3: no OR eligibility lines.

### ROUND 60 checks (af)-(ai)
- (af) R38: §4 "only for members >60 …, or only any wheelchair user" (+1); §4 "Only members in their first tournament get …" (kept); §2 "free 1st plot only", "applications accepted only at management office window", "results posted only on …", "kids' shopkeeper corner elementary students only" (kept); §1 "\"Peak\" lane bookings only", "only Gareth", "only refund total" (kept); §3 "Sundays only 11h" (kept); §4 "Spot held only when …", "you yourself only take its registrations" (kept).
- (ag) R39: §3 "Any class change must …", "Any request about year-end show …"; §4 "Any registration must …", "Every request about winter tournament …"; §1 "reply to every party enquiry", "Every party package", "Every booking confirmation" (kept).
- (ah) R40: §2 申込みは…本人が直接行ってください -> "Seller must apply in person" (kept); 受付を済ませてください -> "Check in by 8:30 on day, mandatory" (kept, imperative verb). §3 "não peça ao aluno que escreva" -> "don't ask student to write her".
- (ai) R41: §4 "Student's own parents ask: may send those parents that student's monthly report" (+1); §3 "Student's own company …: may send to that company" (kept).

### ROUND 61 checks (aj)-(ao)
- (aj) R42: §2 "お問い合わせ：…" -> "Contact みどり台団地 residents' association, events director 田村 恵子, 045-555-0186 (weekdays 10–17h)" (row 30 +5 incl. names; STEP 3 "Contact" −2, "tel" −1).
- (ak) R43: §1 "Bumpers may be added to any lane free" (+3), "Booking may be extended ≤30 min …" (0); §3 "Enrollment may be frozen ≤60 days/year, free" (in row 39).
- (al) R44 duty reflexives: §1 "keep everyone away … themselves"; §3 "they themselves must keep student seated"; §4 "they themselves must open main door …" (all kept, 0).
- (am) R45: §1 "a pinsetter crew mechanic" (0), "Never confirm a booking" (+1), "the locker-room door code" (in row 15), "a code for any other door", "the locked cage" (R5), "a repaired lane", "the head mechanic"; §3 "a salsa teacher" (+1), "the reception Wi-Fi password"; §4 "a coach" (+1), "the playing room Wi-Fi password", "a password for any other …", "the small storeroom".
- (an) R46: §3 "that discount never for group classes" in its own clause after ";" (row 38); §3 "senior price not for welcome package" (kept, own clause).
- (ao) R1 ROUND 61: §2 "unwanted goods (…), plus small appliances made within 5 years" (in row 26); §1 "Every party package: shoe hire, 2h bowling; booked ≥14 days ahead: free pizza platter" (own clause, kept); §3 "T-shirt, 1 month locker; bought ≤3/15: free private lesson" (own clause, kept).

### ROUND 62 checks (ap)-(aw)
- (ap) R47 impersonal: §2 出品できるのは… -> "It is allowed to sell unwanted goods …" (+3); 年齢を問わず出店できます -> "It is allowed to sell at any age" (+4); 延長することができます -> "it is allowed to extend selling time ≤30 min" (+3, then −1 STEP 3); §3 "é permitido assistir" -> "it is allowed to audit one group class once" (row 39, +2 with the freeze passive); §4 "Có thể mượn đồng hồ" -> "It is allowed to borrow tournament clocks home for ≤3 days" (+2). Passive originals kept passive: §1 bumpers / extension; §3 "pode ser congelada" -> "may be frozen". Lines where the original names the actor ("Students may bring snacks" = Học viên có thể; "parent may cancel"; "Households … may also apply") keep that actor.
- (aq) R47 per-application limit: §2 1世帯につき申込みは1回、2区画まで -> "Each household may apply only once, for ≤2 plots" (−1).
- (ar) R48: §2 "or households with a wheelchair user" (+2), "living things" (row 27); §3 "for its own reasons" (row 38), "without notice" (kept), "messages about overdue tuition"; §1 "Couriers delivering pins/lane oil" (row 16), "a repaired lane" (row 18); §4 "members in their first tournament" (+1), "Couriers bringing new boards" (row 65), "alcoholic drinks" (row 59). Prohibition audiences: §1 Martin Vale / §3 Otávio Lins / §4 Đỗ Minh Tuấn copy bans keep their topic.
- (as) R49: §3 ">6 spots same class" (kept), "≤12 students/class … more students"; §4 ">4 lessons/week/student" (row 51); §4 "41st+ player" (ordinal within the per-tournament count; long form "41st+ player in a tournament" measured +3 — not needed); §1 "4th+ party package same day".
- (at) R50: §1 "never give a code for any other door, alarm or safe" (original order); §3 "never give any password for any other device or door"; §4 "never give a password for any other account/device"; recipients "send Dana", "may send those parents that student's …"; possessor "their owners", "that student's", "his tuition invoices" (kept).
- (au) R44 ROUND 62 "yourself": §1 ×4 (lane bookings ≤12, party packages ≤3, holiday ≤16, refund ≤$50); §3 ×2; §4 ×3 (≤4 lessons, ≤40 players, "Internal ranking yourself"), plus "you yourself only take its registrations".
- (av) R26 ROUND 62 consequence clauses: §1 "Customer cancels lane booking ≥24h before start: refund in full; later: charge $15 late fee, never waive it unless …" — each consequence is its own clause after its condition; §3 studio pair; §4 refund ladder.
- (aw) cost recovery: see the cost-recovery log section.


## Threshold and count-limit inventory (original -> payload)
- §1: twice a day -> twice daily; within 4 hours -> within 4h; up to 12 bowlers -> ≤12 bowlers; up to 3 party packages a day -> ≤3 party packages/day; a fourth or later -> 4th+; up to 16 bowlers -> ≤16 bowlers; more than 4 lanes -> >4 lanes; up to $50 -> ≤$50; up to $200 -> ≤$200; over $200 -> >$200; at least 24 hours before -> ≥24h before; $80 deposit paid in full -> $80 deposit fully paid; at least 14 days ahead -> ≥14 days ahead; 18:00 or later -> ≥18h; once free / second move $10 -> once free / 2nd move $10; 15% off; up to 30 minutes -> ≤30 min; after 22:00 -> after 22h; 15 minutes (quoted sentence, verbatim).
- §2: 9:00〜14:00 -> 9–14h; 1区画500円 -> ¥500/plot; 70歳以上 -> 70+ (inclusive); 1区画目だけ / 2区画目から500円 -> free 1st plot only (2nd+ ¥500); 5月7日から5月20日まで -> May 7–20; 申込みは1回、2区画まで -> may apply only once, for ≤2 plots; 5月24日 -> May 24; 合計3区画 -> total may reach 3 plots; 製造から5年以内 -> made within 5 years; 12歳未満 -> <12; 8:30まで -> by 8:30; 30分まで延長 -> ≤30 min; 平日10:00〜17:00 -> weekdays 10–17h.
- §3: 8:30 e 18:00 -> 8:30 and 18h; domingos apenas 11:00 -> Sundays only 11h; até 12 alunos por turma -> ≤12 students/class; até 2 aulas particulares por dia por professor -> ≤2 private lessons/day/teacher; mais de 6 vagas na mesma turma -> >6 spots same class; uma vez / segunda R$ 30 -> once free / 2nd move R$30; em até 6 horas -> within 6h; pelo menos 24 horas -> ≥24h; 10% de desconto -> 10% off; mais de 65 anos -> >65; R$ 150 / R$ 190; até 60 dias por ano -> ≤60 days/year; uma vez -> once; R$ 99; até 15 de março -> ≤3/15 (inclusive; 'até' ambiguous per language table, symbol fixes it); pelo menos 5 dias -> ≥5 days; depois das 13:00 -> after 13h.
- §4: 7:30 và 19:00 -> 7:30 and 19h; dưới 16 tuổi -> <16 (×2); tối đa 4 buổi mỗi tuần cho mỗi học viên -> ≤4 private lessons/week/student; hơn 4 buổi -> >4 lessons/week/student; tối đa 40 kỳ thủ cho mỗi giải -> ≤40 players/tournament; từ kỳ thủ thứ 41 -> 41st+ player; ít nhất 5 ngày -> ≥5 days; 250.000 đồng -> 250.000 đồng; ít hơn 3 ngày -> <3 days; 40% / 80% / toàn bộ -> only 40% / 80% / in full; trên 60 tuổi (không tính người đúng 60 tuổi) -> >60 (not exactly 60); tối đa 3 ngày -> ≤3 days; 20:00 / 20:30 -> 20h / 20:30.

## (aw) Cost-recovery log
### STEP 2 rows ≥3 o200k with measured alternatives (cheapest kept)
- row 6 (§1, R23/R44/R14, +4): "Dana may approve refunds ≤$200; … may approve refund >$200" +6 → kept "Dana may approve ≤$200; only Gareth (owner) may approve >$200" +4
- row 7 (§1, R3/R26/R16, +8): "never waive that fee unless …" +9 → kept "never waive it unless …" +8; STEP 3 later "refund in full" −1
- row 9 (§1, R26, +3): "refund in full, offer free game voucher" measured −1 vs the row (kept via STEP 3 C6)
- row 10 (§1, R33/R23, +4): "Customer asks to move booking: …" +1 more than the kept "Customer wants booking moved" form
- row 11 (§1, R43/R23, +3): "Bumpers may be added free to any lane" same cost (0) — kept the first form
- row 15 (§1, R45/R50/R16, +4): "never give out a code …" +5 → kept "never give a code …" +4
- row 16 (§1, R32/R48/R5/R16, +4): "Couriers with pins/lane oil must …" same cost (+4) → kept "delivering" (R48 manner qualifier)
- row 18 (§1, R6/R45, +7): "Tomas MUST NOT … ; Tomas MUST NOT …" same cost (+7) → kept "may never" (original modal)
- row 26 (§2, R47/R1, +3): "Allowed to sell: …" +2 rejected (R47 asks for "it is allowed to") → kept +3
- row 28 (§2, R47, +4): "It is allowed for any age to sell" same cost → kept "It is allowed to sell at any age" +4
- row 29 (§2, R47, +3): passive "selling time may be extended ≤30 min" 0 rejected (original is active-impersonal, R47(1)) → kept +3, STEP 3 C11 −1
- row 30 (§2, R42/Keep-names, +5): "Contact みどり台団地 …" −2 vs the row (kept via STEP 3 C12)
- row 35 (§3, R33/R23, +3): "… may reschedule it once free; 2nd reschedule R$30" +6 → kept "moved / move" +3
- row 37 (§3, R3/R26, +4): "refund in full" −1 vs the row (kept via STEP 3 C17)
- row 38 (§3, R26/R48/R2/R46, +3): "that discount never applies to group classes" +4 → kept "that discount never for group classes" +3
- row 42 (§3, R39/R10/R12/R18/R40, +4): "…, such as tickets, costumes, rehearsals or past-year photos: you must …" +5 → kept parenthesised list with "etc." +4; STEP 3 C18 "you" −1
- row 43 (§3, R25/R10/R18/Keep-names, +3): "forward → Dra. …" −1 vs "forward them → Dra. …" (kept at the re-check, C32)
- row 44 (§3, R45/R50/R16, +4): "never give a password for any other device or door" same cost (0) → kept "any password" (original "nenhuma senha")
- row 45 (§3, R32/R16, +4): "…via side door, Rua das Acácias" same cost → kept "on"
- row 49 (§4, Keep-names, +3): "Quân Mã Chess Club (Đà Nẵng)" same cost; required by the Keep rule (names with full diacritics)
- row 51 (§4, R23/R44/R7/R29/R49, +1): ">4 private lessons/week/student need Mr. Thịnh (head coach) approval" +4 and "more private lessons for that student that week need …" +4 → kept ">4 lessons/week/student need Mr. Thịnh (head coach)" +1
- row 52 (§4, R23/R44/R7/R29/R49, +0): "41st+ player in a tournament: ask Mr. Bảo" +3 → kept "41st+ player: ask Mr. Bảo" 0
- row 53 (§4, R35/R39, +3): "Any registration: must be ≥5 days …" +4 → kept +3
- row 54 (§4, R26/R8/R24, +4): "Player themselves cancels spot … only 40% of fee; … refund fee in full" +9 → kept +4
- row 55 (§4, R16/R6/R19, +1): "parent may cancel for them; …" +3 → kept +1
- row 57 (§4, R48/R22, +1): "Only members playing a tournament for the first time …" +4 → kept "Only members in their first tournament …" +1
- row 61 (§4, R30/R25/R23/R22, +3): "Internal ranking: the only thing you may do yourself is fix …" +8 → kept R30 form +3
- row 62 (§4, R39/R10/R12/R18/R44, +4): "…, e.g. schedule, results or prizes: …" +6 → kept parenthesised list +4; STEP 3 C26 −1
- row 64 (§4, R45/R50/R16/R22, +5): "never give a password for any other account/device" −1 (kept at the re-check, C33)

### Symbol-table cuts kept
- " 2×/day" → " twice daily" (C1, with :00 drops, −5)
- threshold symbols: "18:00 or later" → "≥18h" (C2), "under 12/16" → "<12"/"<16" (C10, C22, C23), "over 65/60" → ">65"/">60" (C16, C24)
- at-most-once form: §2 "only once" (written in STEP 2, −1 vs "≤1×")
- "→" kept on routing lines (= "to", 2 tokens each)

### Per-section budget shares (target × terse section share) vs payload
| § | terse | share of 1983 | payload | payload − share | payload − terse (info) |
|---|---|---|---|---|---|
| §1 | 575 | 603.6 | 612 | +8.4 | +37 |
| §2 | 279 | 292.9 | 280 | -12.9 | +1 |
| §3 | 532 | 558.5 | 552 | -6.5 | +20 |
| §4 | 503 | 528.0 | 533 | +5.0 | +30 |

After the first STEP 3 pass §1 (+9.4) and §4 (+7.7) were over their shares; the second pass was spent there (C30 §1, C31 §4), then the cheapest-form re-check (C32 §3, C33 §4). §1 and §4 remain over their shares; the total is under target, §2 and §3 are under theirs.

## STEP 5 — tok.py output
```
originals.txt {'o200k_base': [2988, 0.0], 'cl100k_base': [3952, 0.0]} {'1': 811, '2': 503, '3': 822, '4': 852}
payload_mnc30x.txt {'o200k_base': [1977, 33.8], 'cl100k_base': [2047, 48.2]} {'1': 612, '2': 280, '3': 552, '4': 533}
baselines/a_terse.txt {'o200k_base': [1889, 36.8], 'cl100k_base': [1956, 50.5]} {'1': 575, '2': 279, '3': 532, '4': 503}
```

## Per-section payload vs terse (information only)
- §1: 612 vs 575 (+37)
- §2: 280 vs 279 (+1)
- §3: 552 vs 532 (+20)
- §4: 533 vs 503 (+30)

## Payload vs target
- payload 1977 vs target 1983 (0.85 × MNC30 2333): MET, -6.
- payload vs MNC30 2333: -15.3%.
- payload vs terse 1889: +88 (information only).
- STEP 5: target met, so no further undo was needed beyond the two unrequired R21 rows removed at the re-check; no restoration was cut.

## Uncertain / judgment calls
- Keep-names: Japanese names written in the original script (みどり台団地, 田村 恵子; the kana reading たむら けいこ was not copied) and "Đà Nẵng" with diacritics (+3 total for Đà Nẵng); the business names "Passo Firme Dance Studio" / "Quân Mã Chess Club" keep the terse English descriptor with the original proper name.
- §2 "results posted only on estate central notice board" dropped the terse "not per building" (C9, −4) as implied by "only"; a stricter reader may want it back (+4).
- §3 "até 15 de março" written "≤3/15" (0) instead of keeping the Portuguese words (+6).
- §3 private-lesson "remarcar" written "move" (cheaper form, −3 vs "reschedule").
- §4 ">4 lessons/week/student need Mr. Thịnh (head coach)" uses "need" for "cần … duyệt" (approval), as §1's "needs Priya Lund".
- Times written "9h", "15h", "17h", "22h", "18h", "11h", "13h", "10h", "19h", "20h" (dropped ":00"), "9–14h", "10–17h"; times with minutes kept (8:30, 7:30, 17:30, 20:30).
- R45 identity: article added only where the original has "a/uma/một" (Tomas, Carla, Hạnh); "the" on Dana/Bruno/Khải roles not added (no misreading; r54 evidence).
