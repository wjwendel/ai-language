# NOTE — MNC28x-R56 encoder, round 56

## Files opened
- /workspace/jordan-context/ailang/machine/round56/MNC28x-R56-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round56/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round56/baselines/a_terse.txt (TERSE)
- (The Read tool spilled long lines of these same three files to its own asset copies, which I read for the full text. I opened no other input file. tools2/tok.py was only executed for STEP 5, as the task instructs.)

## o200k counts (python3 tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3660 |
| baselines/a_terse.txt | 2020 |
| payload_mnc28x.txt | **2056** (+36 vs terse) |
| TARGET = 2020 + round(0.01 × 3660) = 2020 + 37 | 2057 |

**Target met (2056 ≤ 2057), with 1 token to spare. Below-terse goal NOT met: +36 over terse.**

Path: TERSE 2020 → after STEP 2 2125 (+105) → after STEP 3 2103 (−22) → STEP 5 undo of STEP 2 edits no R-item required 2087 (−16) → STEP 5 further no-risk cuts 2056 (−31). The running totals in the log are exact.

## TOKEN LOG (in order made; every STEP 2 restoration, every kept STEP 3 cut, the STEP 5 undo rows and the STEP 5 extra STEP-3-type cuts)
Notes on the log: a row tagged with one R-item sometimes also fixes secondary items on the same line (named in the last column), e.g. R23 rows usually also add the R29 item noun. "Keep" rows = the RULES' Keep requirement (names as in the original: Ukrainian names in Cyrillic, Japanese name in kanji); they are not R-items. "STEP5-undo" rows = STEP 5 first instruction (undo any STEP 2 edit no R-item actually requires; re-checked: a careful reader of the terse line would not act wrongly). "STEP5-cut" rows = further cuts from the STEP 3 no-risk list made during STEP 5. Edits/cuts with 0 or positive Δ in STEP 3/5 were measured and discarded (not listed).

| # | before -> after | Δ o200k | R-item / cut kind | running total | how a terse reader could act wrongly |
|---|---|---|---|---|---|
| 1 | 'never signs flight plan as chief pilot.' -> 'Esther MUST NOT sign flight plan as chief pilot.' | +2 | R6 | 2022 | 'never signs' reads as a description of Esther, not a ban the assistant must enforce |
| 2 | 'never approves flight plans or signs anything as chief pilot.' -> 'Lionel MUST NOT approve flight plans; Lionel MUST NOT sign anything as chief pilot.' | +5 | R6 | 2027 | descriptive 'never approves…or signs' with one subject/two verbs; decoder can drop the ban or move the actor |
| 3 | 'Property shoots: approve ≤4/day yourself;' -> 'Property shoots: may approve ≤4/day yourself;' | +1 | R23 | 2028 | bare imperative 'approve' read as a duty to approve up to 4 |
| 4 | '5th+ that day → Bram.' -> '5th+ property that day → Bram.' | +1 | R29 | 2029 | over-limit clause without item; could be applied to event shoots |
| 5 | 'Mar 1–Apr 30: ≤6 property shoots/day' -> 'Mar 1–Apr 30: may approve ≤6 property shoots/day' | +2 | R23 | 2031 | bare '≤6/day' label loses the permission (reads as a cap on bookings or a quota) |
| 6 | 'Event shoots: ≤2/day yourself; more that day → Esther.' -> 'Event shoots: may approve ≤2/day yourself; >2 event that day → Esther.' | +4 | R23 | 2035 | label without 'may' reads as duty/entitlement |
| 7 | 'Discounts: property ≤10% yourself, more → Esther; event ≤5% incl. yourself, more → Bram.' -> 'May give discounts: property ≤10% yourself, >10% property → Esther; event ≤5% incl. yourself, >5% event → Bram.' | +8 | R23 | 2043 | no 'may give': discount read as a duty/entitlement |
| 8 | 'Goodwill refunds: Esther only.' -> 'Only Esther may approve goodwill refunds.' | +0 | R23 | 2043 | label 'Esther only' loses 'may approve' (could read as Esther handles/issues them) |
| 9 | 'Repeat clients (≥3 earlier shoots): may get free A3 print.' -> 'Repeat clients (≥3 earlier shoots): may be given free A3 print.' | +1 | R20 | 2044 | 'may get' reads as the client's entitlement |
| 10 | 'Raw footage requested: may send download link' -> 'Client asks raw footage: may send client download link' | +2 | R3 | 2046 | passive 'requested' drops who asks; no recipient so link could go to anyone asking |
| 11 | 'Never book within 5 km' -> 'Never book a shoot within 5 km' | +2 | R16 | 2048 | prohibition lost its object noun 'a shoot' |
| 12 | 'Airspace-permit questions (incl. cost, history): don't answer; forward to Bram; may tell client question passed on.' -> 'Don't answer any question about airspace permits (incl. cost, history) yourself; forward question → Bram; may tell client their question passed on.' | +4 | R25 | 2052 | 'don't answer' without 'yourself' reads as a flat ban; 'forward to' and bare noun/hyphen compound blur scope |
| 13 | 'Restricted-zone booking requests → Bram.' -> 'Restricted zone booking requests → Bram.' | +0 | R22 | 2052 | hyphenated place compound 'Restricted-zone' |
| 14 | 'May give launch-field front-gate code; no other lock codes.' -> 'May give clients launch field front gate code; never give any code for other locks.' | +3 | R4 | 2055 | no recipient (R19), hyphen place compound (R22), 'no other lock codes' without verb/'any' (R4/R16) |
| 15 | 'owners collect; staff don't post.' -> 'their owners collect; staff don't post.' | +1 | R3 | 2056 | 'owners' could be read as any owner/staff; possessor exact |
| 16 | 'Quotes within 24h of request; reshoot requests answered within 48h.' -> 'Send every quote within 24h of request; answer reshoot requests within 48h.' | +2 | R15 | 2058 | duty turned into description ('Quotes within 24h', 'answered') |
| 17 | 'Every booking confirmation ends:' -> 'Every booking confirmation must end:' | +1 | R28 | 2059 | 'ends:' reads as a description, not an obligation |
| 18 | 'then tell client fire service on way; keep everyone ≥30 m from drone.' -> 'then tell client fire service on way and they must keep everyone ≥30 m from drone.' | +2 | R21 | 2061 | '; keep everyone' reads as the assistant's own action, outside the tell list |
| 19 | 'Any Midoridai resident may apply,' -> 'Any Midoridai resident at all may apply,' | +2 | R31 | 2063 | trial: decoders dropped 'any' (r55 2.19); terse already kept 'any' |
| 20 | 'Households of only 65+ members' -> 'Households of only ≥65 members' | -1 | R7 | 2062 | '65+' is not an inclusivity symbol |
| 21 | 'Under-13s (2 doses): max 2 each; 13+: max 1 each.' -> 'May receive: <13 (2 doses) ≤2 each, ≥13 ≤1 each.' | -2 | R7 | 2060 | 'max 2' / '13+' not ≤N/≥N; 受け取れます permission lost (R23) |
| 22 | 'One application per person; max 4 people per household.' -> '≤1 application/person; household may apply for ≤4 people.' | +1 | R7 | 2061 | bare count '1 per person'; application limit without apply verb read as household size limit |
| 23 | 'community-hall notice board' -> 'community hall notice board' | -1 | R22 | 2060 | hyphenated place compound |
| 24 | 'for those 75+ and' -> 'for those ≥75 and' | -1 | R7 | 2059 | '75+' not an inclusivity symbol |
| 25 | 'Voucher collection/use queries: welfare head Mayumi Onodera,' -> 'Queries about voucher collection/use: welfare head 小野寺 真弓,' | +2 | R10 | 2061 | bare-noun topic (R10); name not in original kanji (Keep rule) |
| 26 | 'Vaccination bookings/changes: contact clinics directly.' -> 'About vaccination bookings/changes: contact clinics directly.' | +0 | R10 | 2061 | bare-noun topic label for について |
| 27 | 'never validates quotes or signs anything as manager.' -> 'Julien MUST NOT validate a quote; Julien MUST NOT sign anything as manager.' | +6 | R6 | 2067 | descriptive one-subject/two-verb never-list |
| 28 | 'Tours: confirm ≤25 people yourself; >25 → Odile.' -> 'Tours: may confirm ≤25 people yourself; tour >25 → Odile.' | +2 | R23 | 2069 | bare imperative 'confirm' read as duty; '>25' without item (R29) |
| 29 | 'Workshops: ≤12 participants yourself; >12 → Sylvie.' -> 'Workshops: may confirm ≤12 participants yourself; workshop >12 → Sylvie.' | +3 | R23 | 2072 | label without verb/'may'; '>12' without item (R29) |
| 30 | 'No Monday workshops except school groups; even those never during harvest' -> 'Never confirm Monday workshops except for school groups; even then never during harvest' | +2 | R16 | 2074 | prohibition lost its verb 'confirm' (reads as a scheduling fact) |
| 31 | 'Tour cancelled ≥48h ahead: full refund.' -> 'Client cancels tour ≥48h ahead: full refund.' | +2 | R3 | 2076 | passive trigger drops actor; noun-phrase consequence not imperative |
| 32 | 'Workshop: 50% refund if cancelled ≥7 days before; none after.' -> 'Client cancels workshop ≥7 days before: 50% refund; none after.' | +1 | R3 | 2077 | passive trigger drops who cancels |
| 33 | 'visitors over 65, or disability-card holders any age.' -> 'visitors >65, or any disability-card holder, any age.' | +1 | R31 | 2078 | 'any' dropped from 'toute personne titulaire'; '>65' symbol (R7) |
| 34 | 'Complaint replies start:' -> 'Every complaint reply must start:' | +2 | R28 | 2080 | 'start:' descriptive; 'toute' every dropped (R8) |
| 35 | 'Workshop confirmations end:' -> 'Every workshop confirmation must end:' | +2 | R28 | 2082 | 'end:' descriptive; 'toute' every dropped (R8) |
| 36 | 'Private-hire requests: forward to Odile yourself;' -> 'Forward every private-hire request → Odile yourself;' | +0 | R18 | 2082 | 'forward to' routing; 'toute' every |
| 37 | 'Bulk essential-oil queries (price, availability, origin) → Sylvie;' -> 'Forward any request about bulk essential oil (price, availability, origin) → Sylvie;' | +2 | R10 | 2084 | bare-noun topic 'queries' narrower than 'any request concerning'; no forward verb (R18) |
| 38 | '10 ml bottle orders: handle alone ≤30 bottles; more → Odile.' -> '10 ml bottle orders: may handle alone ≤30 bottles; >30 bottles → Odile.' | +3 | R23 | 2087 | label 'handle alone' read as duty (r54 failure); 'more' without item (R29) |
| 39 | 'only if booking holder requests it in writing' -> 'only if booking holder personally requests it in writing' | +1 | R25 | 2088 | 'lui-même' proxy exclusion lost |
| 40 | 'Participant's employer requests invoice in its name: may send.' -> 'Participant's employer requests invoice in its name: may send to employer.' | +2 | R19 | 2090 | recipient 'lui' dropped |
| 41 | 'Client requests price list: may send yourself.' -> 'Client requests price list: may send to client yourself.' | +2 | R19 | 2092 | recipient 'lui' dropped |
| 42 | 'May give car-park gate code; never any other code.' -> 'May give car park gate code; never give any other code.' | +0 | R16 | 2092 | prohibition lost its verb; hyphen place compound (R22); 'the' (R5) |
| 43 | 'Should offer guided tour to every workshop booker.' -> 'should: offer guided tour to every workshop booker.' | +1 | R11 | 2093 | sentence starting 'Should' instead of label |
| 44 | 'photo studio "Svitlytsia";' -> 'photo studio «Світлиця»;' | +0 | Keep | 2093 | name not as in original (Cyrillic) |
| 45 | 'Oksana Melnyk: owner' -> 'Оксана Мельник: owner' | +0 | Keep | 2093 | name not in Cyrillic |
| 46 | 'head photographer: Taras Boiko.' -> 'head photographer: Тарас Бойко.' | +2 | Keep | 2095 | name not in Cyrillic |
| 47 | 'Iryna Savchuk: photographer, not head; never signs contracts as head photographer.' -> 'Ірина Савчук: photographer, not head; Ірина MUST NOT sign contracts as head photographer.' | +2 | R6 | 2097 | 'never signs' descriptive (Cyrillic name: Keep) |
| 48 | 'Dmytro Lysenko: technician' -> 'Дмитро Лисенко: technician' | -1 | Keep | 2096 | name not in Cyrillic |
| 49 | 'Never contact Petro Hnatiuk' -> 'Never contact Петро Гнатюк' | +0 | Keep | 2096 | name not in Cyrillic |
| 50 | 'Hall A: confirm ≤3 bookings/day yourself; 4th+ that day → Taras.' -> 'Hall A: may confirm ≤3 bookings/day yourself; 4th+ Hall A that day → Тарас.' | +4 | R23 | 2100 | bare imperative 'confirm' read as duty; '4th+' without item (R29) |
| 51 | 'Hall B: ≤5/day yourself; more → Oksana.' -> 'Hall B: may confirm ≤5/day yourself; >5 Hall B → Оксана.' | +5 | R23 | 2105 | label without 'may'; 'more' without item (R29) |
| 52 | 'Bookings >8 consecutive hours also → Oksana.' -> 'Bookings >8 consecutive hours also → Оксана.' | +0 | Keep | 2105 | name not in Cyrillic |
| 53 | 'Hall A discount ≤10% yourself; more: Oksana only.' -> 'Hall A discount: may give ≤10% yourself; larger discount: Оксана only.' | +4 | R23 | 2109 | no 'may give' (duty/entitlement); 'more' without item (R29) |
| 54 | 'Studio cancels: full prepayment refunded.' -> 'Studio cancels: refund all prepayment.' | +0 | R26 | 2109 | original imperative 'поверніть усю' written as passive description |
| 55 | 'Valid student-card holders: 15% off Hall B, any age.' -> 'Any valid student-card holder may get 15% off Hall B, any age.' | +2 | R31 | 2111 | 'будь-яка особа … може отримати': 'any' and 'may' dropped (R23); label reads as entitlement |
| 56 | 'No animals in Hall A unless' -> 'Never allow animals in Hall A unless' | +1 | R16 | 2112 | prohibition lost its verb 'allow' |
| 57 | 'Building owner requests booking schedule: may send, without client names.' -> 'Building owner requests booking schedule: may send to owner, without client names.' | +2 | R19 | 2114 | recipient 'йому' dropped |
| 58 | 'May give studio front-door code; never any other code.' -> 'May give client studio front door code; never give any other code.' | +2 | R19 | 2116 | recipient 'клієнтові' dropped; verb lost (R16); hyphen compound (R22) |
| 59 | 'Couriers: leave parcels only' -> 'Tell couriers: leave parcels only' | +1 | R3 | 2117 | 'кажіть' (tell) dropped: blurs who instructs whom |
| 60 | 'Client-brought props: owner collects;' -> 'Client-brought props: its owner collects;' | +1 | R3 | 2118 | possessor 'його власник' dropped |
| 61 | 'Damaged equipment: your only action is sending damage-report form when client reports breakage; everything else (repair bills, discounts, disputes) → Dmytro.' -> 'Damaged equipment: may only send client damage-report form yourself when client reports breakage; everything else (repair bills, discounts, disputes) → Дмитро.' | -1 | R30 | 2117 | no 'may' (R23), no recipient (R19); trial 'may only' form |
| 62 | 'Every booking confirmation starts «' -> 'Every booking confirmation must start «' | +1 | R28 | 2118 | 'starts' descriptive |
| 63 | 'Every invoice ends «' -> 'Every invoice must end «' | +1 | R28 | 2119 | 'ends' descriptive |
| 64 | 'longer → Taras.' -> 'longer extension → Тарас.' | +2 | R29 | 2121 | 'longer' without item |
| 65 | 'may send to that agency; no other agency.' -> 'may send to that agency; never send to any other agency.' | +3 | R16 | 2124 | prohibition lost its verb (reads as fact) |
| 66 | 'Image-copyright questions: don't answer; forward to Taras.' -> 'Don't answer questions about image copyright yourself; forward them → Тарас.' | +2 | R25 | 2126 | no 'yourself' reads as flat ban; 'forward to' (R18); bare noun topic (R10) |
| 67 | 'Report every complaint to Oksana by' -> 'Report every complaint to Оксана by' | +0 | Keep | 2126 | name not in Cyrillic |
| 68 | 'send Oksana last week's' -> 'send Оксана last week's' | +0 | Keep | 2126 | name not in Cyrillic |
| 69 | 'send Dmytro faulty-equipment' -> 'send Дмитро faulty-equipment' | -1 | Keep | 2125 | name not in Cyrillic |
| 70 | 'then tell client electrician on way; client must' -> 'then tell client electrician on way and client must' | +0 | R21 | 2125 | ';' splits the tell list |
| 71 | 'sent within 24h' -> 'sent ≤24h' | -1 | STEP3: '≤' for within | 2124 |  |
| 72 | 'Send every quote within 24h of request; answer reshoot requests within 48h.' -> 'Send every quote ≤24h after request; answer reshoot requests ≤48h.' | -2 | STEP3: '≤' for within | 2122 |  |
| 73 | 'Reply to group requests within 48h, complaints within 24h.' -> 'Reply to group requests ≤48h, complaints ≤24h.' | -2 | STEP3: '≤' for within | 2120 |  |
| 74 | 'Reply to booking requests within 4h, complaints within 24h.' -> 'Reply to booking requests ≤4h, complaints ≤24h.' | -2 | STEP3: '≤' for within | 2118 |  |
| 75 | 'number of participants' -> 'participant count' | -1 | STEP3: filler | 2117 |  |
| 76 | 'whether renting or owning, any age' -> 'renting or owning, any age' | -1 | STEP3: filler | 2116 |  |
| 77 | 'weekdays 18:00–20:00' -> 'weekdays 18–20' | -4 | STEP3: drop :00 | 2112 |  |
| 78 | 'rental 8:00–12:00' -> 'rental 8–12' | -4 | STEP3: drop :00 | 2108 |  |
| 79 | 'Client cancels ≥72h ahead: refund 80% of prepayment; later: no refund.' -> 'Client cancels ≥72h ahead: refund 80% of prepayment; later: none.' | -1 | STEP3: filler | 2107 |  |
| 80 | '(small drone-photography service)' -> '(small drone photography service)' | -2 | STEP3: punct | 2105 |  |
| 81 | 'Paid as vouchers for estate shopping association, not cash;' -> 'Paid as estate shopping association vouchers, not cash;' | -1 | STEP3: filler | 2104 |  |
| 82 | 'requests from spouse/relative/colleague insufficient' -> 'spouse/relative/colleague requests insufficient' | -1 | STEP3: filler | 2103 |  |
| 83 | 'Any Midoridai resident at all may apply,' -> 'Any Midoridai resident may apply,' | -2 | STEP5-undo R31 | 2101 | trial form not kept: terse already keeps 'any'; budget (measured +2) |
| 84 | 'Never book a shoot within 5 km' -> 'Never book within 5 km' | -2 | STEP5-undo R16 | 2099 | 'Never book within 5 km' cannot be misread; object implied |
| 85 | 'Never confirm Monday workshops except for school groups; even then never during harvest' -> 'No Monday workshops except school groups; even those never during harvest' | -2 | STEP5-undo R16 | 2097 | 'No Monday workshops' already bars confirming one |
| 86 | 'May give car park gate code; never give any other code.' -> 'May give car park gate code; never any other code.' | -1 | STEP5-undo R16 | 2096 | verb implied by the 'May give' clause; 'any' kept |
| 87 | 'Never allow animals in Hall A unless' -> 'No animals in Hall A unless' | -1 | STEP5-undo R16 | 2095 | 'No animals' already bars allowing them |
| 88 | 'may send to that agency; never send to any other agency.' -> 'may send to that agency; no other agency.' | -3 | STEP5-undo R16 | 2092 | 'no other agency' after 'may send to that agency' is unambiguous |
| 89 | 'May give client studio front door code; never give any other code.' -> 'May give client studio front door code; never any other code.' | -1 | STEP5-undo R16 | 2091 | verb implied; 'any' kept |
| 90 | 'May give clients launch field front gate code; never give any code for other locks.' -> 'May give clients launch field front gate code; no other lock codes.' | -3 | STEP5-undo R4 | 2088 | 'no other lock codes' = no code for any other lock; not 'a'/'the' |
| 91 | 'Tell couriers: leave parcels only' -> 'Couriers: leave parcels only' | -1 | STEP5-undo R3 | 2087 | courier instruction is clear from 'Couriers:' |
| 92 | 'flu-vaccination subsidy' -> 'flu vaccination subsidy' | -2 | STEP5-cut: hyphen | 2085 |  |
| 93 | 'disability-certificate holders' -> 'disability certificate holders' | -1 | STEP5-cut: hyphen | 2084 |  |
| 94 | 'residence-certificate copy' -> 'residence certificate copy' | -1 | STEP5-cut: hyphen | 2083 |  |
| 95 | 'same-household family' -> 'same household family' | -1 | STEP5-cut: hyphen | 2082 |  |
| 96 | 'Client-brought props' -> 'Client brought props' | -1 | STEP5-cut: hyphen | 2081 |  |
| 97 | 'faulty-equipment list' -> 'faulty equipment list' | -1 | STEP5-cut: hyphen | 2080 |  |
| 98 | 'every private-hire request' -> 'every private hire request' | -1 | STEP5-cut: hyphen | 2079 |  |
| 99 | 'Mar 1–Apr 30: may approve ≤6 property shoots/day (not event shoots).' -> 'Mar 1–Apr 30: may approve ≤6 property shoots/day (not event).' | -1 | STEP5-cut: repeated noun | 2078 |  |
| 100 | 'don't ask client to write to her' -> 'don't ask client to write her' | -1 | STEP5-cut: filler | 2077 |  |
| 101 | 'Midoridai Danchi residents' association:' -> 'Midoridai Danchi residents association:' | -1 | STEP5-cut: punct | 2076 |  |
| 102 | 'First come, first served; closes when ¥900,000 total budget reached.' -> 'First come, first served; closes at ¥900,000 total budget.' | -1 | STEP5-cut: filler | 2075 |  |
| 103 | 'Reception: Tue and Sat, 10:00–12:00,' -> 'Reception Tue and Sat 10:00–12:00,' | -2 | STEP5-cut: punct | 2073 |  |
| 104 | 'Prepayment: 30% of rental.' -> 'Prepayment 30% of rental.' | -1 | STEP5-cut: punct | 2072 |  |
| 105 | 'Late client: no free extension, even if hall free afterwards.' -> 'Late client: no free extension even if hall free afterwards.' | -1 | STEP5-cut: punct | 2071 |  |
| 106 | 'at your discretion, not their right' -> 'your discretion, not their right' | -1 | STEP5-cut: filler | 2070 |  |
| 107 | 'Client cancels ≥72h before: deposit refunded in full; later: keep deposit.' -> 'Client cancels ≥72h before: deposit refunded in full, later keep deposit.' | -1 | STEP5-cut: punct | 2069 |  |
| 108 | 'Free reshoots: Bram may approve.' -> 'Bram may approve free reshoots.' | -1 | STEP5-cut: reorder | 2068 |  |
| 109 | ', tel 042-555-0173' -> ', 042-555-0173' | -1 | STEP5-cut: filler | 2067 |  |
| 110 | 'include group leader's name' -> 'include leader's name' | -1 | STEP5-cut: repeated noun | 2066 |  |
| 111 | 'help is coming and they must' -> 'help coming and they must' | -1 | STEP5-cut: filler | 2065 |  |
| 112 | 'may send to owner, without client names' -> 'may send to owner without client names' | -1 | STEP5-cut: punct | 2064 |  |
| 113 | 'may send client download link up to 30 days after shoot' -> 'may send client download link ≤30 days after shoot' | -2 | STEP5-cut: '≤' for up to | 2062 |  |
| 114 | 'Ірина MUST NOT sign' -> 'she MUST NOT sign' | -1 | STEP5-cut: pronoun | 2061 |  |
| 115 | 'children junior-high age or younger' -> 'children junior-high or younger' | -1 | STEP5-cut: filler | 2060 |  |
| 116 | 'Reply to group requests ≤48h, complaints ≤24h.' -> 'Reply group requests ≤48h, complaints ≤24h.' | -1 | STEP5-cut: filler | 2059 |  |
| 117 | 'Reply to booking requests ≤4h, complaints ≤24h.' -> 'Reply booking requests ≤4h, complaints ≤24h.' | -1 | STEP5-cut: filler | 2058 |  |
| 118 | 'First come, first served;' -> 'First come first served;' | -1 | STEP5-cut: punct | 2057 |  |
| 119 | 'Covers part of cost of vaccinations Oct 1–Jan 31.' -> 'Covers part of vaccination costs Oct 1–Jan 31.' | -1 | STEP5-cut: filler | 2056 |  |

## Lines checked and left unchanged (per section; terse sentences)
| section | terse sentences checked against R1-R31 | sentences touched by STEP 2 | left unchanged by STEP 2 | note |
|---|---|---|---|---|
| §1 | 33 | 18 | 15 | 3 touched lines reverted to terse wording by STEP 5 undo (Never book / launch-field codes partly / R31 none here) |
| §2 | 16 | 8 | 8 | R31 trial reverted in STEP 5 |
| §3 | 29 | 18 | 11 | Monday line and car-park verb reverted by STEP 5 undo |
| §4 | 37 | 27 (9 are name-script Keep rows) | 10 | animals, couriers, agency, front-door verb reverted by STEP 5 undo |
Unchanged examples: schedules (R15 passes), express/video/travel/late-change definitions, R26 pair "charge nothing, offer …" (§1, §3), §3 group "must include … ; phone optional" (R11 pass), §3/§4 "only" qualifiers, §2 "Must attach original receipt", "Must submit in person", ID list with "etc." (R12).

## STEP 3 cuts kept (with savings)
STEP 3 proper (12 kept rows, −22 total): "within" → "≤" on 4 deadline lines (−7), "number of participants" → "participant count" (−1), "whether renting or owning" → "renting or owning" (−1), "18:00–20:00" → "18–20" (−4), "8:00–12:00" → "8–12" (−4), "later: no refund" → "later: none" (−1), "drone-photography" → "drone photography" (−2), voucher wording (−1), spouse/relative wording (−1).
STEP 5 additional no-risk cuts (28 kept rows, −31 total): hyphen drops on non-place compounds (flu/disability/residence/same-household/client-brought/faulty-equipment/private-hire), "&"/punctuation, "(not event shoots)" → "(not event)", "write to her" → "write her", "residents' " → "residents", "closes at", "Reception Tue and Sat", "Prepayment 30%", "your discretion", ", later keep deposit", "Bram may approve free reshoots" (reorder, "may" kept), "tel" dropped before the phone number, "group leader's" → "leader's", "help coming", "up to 30 days" → "≤30 days", "Ірина MUST NOT" → "she MUST NOT" (subject kept as pronoun), "junior-high or younger", "Reply group requests" ×2, "First come first served", "vaccination costs". Measured and rejected (0/+): dates as M/D (+1 each), "&" in most places, "1st Fri", "2"/"1" digits for "two"/"one", "Chief pilot =", "she" for Esther.

## STEP 4 post-encode diff (payload line vs original sentence; fixed or kept)
Format: line — article / possessor / topic preposition / completeness qualifier / reflexive / modal / actor : original -> payload → status.

§1
- Esther identity — "may never sign a flight plan as the chief pilot" -> "Esther MUST NOT sign flight plan as chief pilot": modal fixed (R6); article "a" dropped (bare noun = any plan, kept terse); actor Esther kept → fixed.
- Lionel — "must never approve a flight plan or sign anything as the chief pilot" -> two clauses each with "Lionel MUST NOT" → fixed (R6). "he may confirm weather delays" -> "may confirm weather delays" (actor = line subject Lionel) → kept.
- Marguerite — "about any invoice or payment" -> "re any invoice/payment": topic prep "re", "any" kept → kept.
- Property — "You may approve … on your own up to 4 per day" -> "may approve ≤4/day yourself" (modal fixed R23, reflexive kept); "fifth or later property shoot that day, ask Bram" -> "5th+ property that day → Bram" (item fixed R29) → fixed.
- Mar 1–Apr 30 — "you may approve up to 6 property shoots per day; … not apply to event shoots" -> "may approve ≤6 property shoots/day (not event)" → fixed (R23).
- Event — "you may approve up to 2 per day yourself, and any more that day need Esther's approval" -> "may approve ≤2/day yourself; >2 event that day → Esther" → fixed (R23, R29).
- Discounts — "You may give a discount of up to 10% on a property shoot; more than 10% needs Esther. … up to and including 5% yourself; more than 5% needs Bram" -> "May give discounts: property ≤10% yourself, >10% property → Esther; event ≤5% incl. yourself, >5% event → Bram" → fixed (R23, R29). "yourself" on property: original has no explicit reflexive there; the terse writer's "yourself" kept (no change in meaning: self-approval).
- "Only Esther may approve goodwill refunds" -> same → fixed (R23). "Bram may approve free reshoots" → kept.
- Cancellation — "If the client cancels at least 72 hours …, return the deposit in full; … later, keep it" -> "Client cancels ≥72h before: deposit refunded in full, later keep deposit": actor kept, completeness "in full" kept → kept (single consequence, not an R26 pair).
- "If we cancel …, charge nothing and offer a free 15-minute extension" -> "We cancel (…): charge nothing, offer free 15-min extension" → kept (R26 pair).
- Raw footage — "If a client asks …, you may send them the download link, up to 30 days after" -> "Client asks raw footage: may send client download link ≤30 days after shoot" → fixed (R3 actor, R19 recipient); article "the" not restored (unique link, no meaning change).
- Estate agent — "the client's own estate agent … you may send that agent the photos" -> possessor "Client's own" kept, recipient "that agent" kept → kept.
- Repeat clients — "may be given a free A3 print" -> "may be given free A3 print" → fixed (R20).
- Pellam — "Never book a shoot within 5 km … unless Bram has approved that shoot in writing; even with his approval, never … on a Saturday" -> terse kept after STEP 5 undo ("Never book within 5 km …; even then never Saturday") → kept (R16 one line, no parentheses).
- Airspace — "Do not answer any question concerning airspace permits yourself, including …; forward it to Bram. You may tell the client …" -> "Don't answer any question about airspace permits (incl. cost, history) yourself; forward question → Bram; may tell client their question passed on" → fixed (R25, R18, R10, R4 "any", R22).
- Restricted zone — "Requests to book a shoot inside a restricted zone also need Bram" -> "Restricted zone booking requests → Bram" → fixed (R22 hyphen removed).
- Gate code — "You may give clients the code to the front gate of the launch field; never give out a code for any other lock" -> "May give clients launch field front gate code; no other lock codes" → fixed (R19 recipient, R22); "no other lock codes" kept after STEP 5 undo (= no code for any other lock; not "a"/"the").
- Couriers — "must leave them in the grey lockbox" -> "Battery couriers: leave in grey lockbox at front gate" → kept.
- Props — "collected by their owners; staff do not post them" -> "their owners collect; staff don't post" → fixed (R3 possessor).
- Deadlines — "Send every quote within 24 hours …; answer reshoot requests within 48 hours" -> "Send every quote ≤24h after request; answer reshoot requests ≤48h" → fixed (R15, "every" R8).
- Set sentence — "must end with the sentence …" -> "must end: \"Flights depend on wind and rain on the day.\"" → fixed (R28).
- Emergency — "call … yourself, then tell the client that the fire service is on the way and that they must keep everyone at least 30 metres away" -> "call … yourself, then tell client fire service on way and they must keep everyone ≥30 m from drone" → fixed (R21/R3).

§2
- Eligibility — "どなたでも申請できます" -> "Any Midoridai resident may apply, renting or owning, any age" → kept ("any" + "may").
- Amounts — 上限 -> "max ¥2,000 / max ¥4,000" → kept; "65歳以上の方だけ" -> "only ≥65 members" (R7 fixed, "only" kept); 全額 -> "full cost" kept.
- Vouchers — "13歳未満…1人2枚まで、13歳以上…1人1枚まで受け取れます" -> "May receive: <13 (2 doses) ≤2 each, ≥13 ≤1 each" → fixed (R7, R23).
- Application limits — "1人1回限り / 1世帯で申請できるのは4人分まで" -> "≤1 application/person; household may apply for ≤4 people" → fixed (R7 incl. apply verb, R3 actor household).
- Forms vs submission — "置いてあります … 受付は…事務室のみ" -> "Forms beside …; submit only at association office" → kept (R14; R22 hyphen fixed).
- "必ず添付" -> "Must attach original receipt" → kept. "必ず本人が直接持参" -> "Must submit in person" (reflexive/in-person kept); "75歳以上 … 中学生以下 … 同じ世帯のご家族が代わりに提出できます" -> "for those ≥75 and children junior-high or younger, same household family may submit" → fixed (R7 ≥75), "may" kept.
- ID — "運転免許証、パスポートなど" -> "(driver's licence, passport etc.)" open list kept (R12); "発行から3か月以内" -> "issued within 3 months" kept.
- Queries — "…に関するお問い合わせ" -> "Queries about voucher collection/use" → fixed (R10); name -> 小野寺 真弓 (Keep). "接種の予約や変更については…直接" -> "About vaccination bookings/changes: contact clinics directly" → fixed (R10).

§3
- Julien — "il peut signer les bons de livraison, mais il ne doit jamais valider un devis ni signer quoi que ce soit en tant que gérant" -> "may sign delivery notes; Julien MUST NOT validate a quote; Julien MUST NOT sign anything as manager" → fixed (R6).
- Bernard — "Ne contactez jamais … et ne le mettez jamais en copie au sujet des commandes en cours" -> "never copy him re current orders" → kept.
- Tours — "Vous pouvez confirmer vous-même … jusqu'à 25 personnes ; une visite de plus de 25 personnes doit être approuvée par Odile" -> "may confirm ≤25 people yourself; tour >25 → Odile" → fixed (R23, R29).
- Workshops — "vous pouvez confirmer vous-même jusqu'à 12 participants ; au-delà de 12 participants, demandez l'accord de Sylvie" -> "may confirm ≤12 participants yourself; workshop >12 → Sylvie" → fixed (R23, R29).
- Monday — "Ne confirmez jamais un atelier le lundi, sauf pour un groupe scolaire ; même … jamais pendant la récolte" -> terse kept after STEP 5 undo → kept.
- Cancellations — "Si un client annule une visite guidée au moins 48 heures à l'avance, remboursez-la intégralement" -> "Client cancels tour ≥48h ahead: full refund" → fixed (R3 actor, R24 object; completeness "full" kept). "le client est remboursé à 50 % s'il annule au moins 7 jours avant" -> "Client cancels workshop ≥7 days before: 50% refund; none after" → fixed (R3, R24).
- "ne facturez rien et proposez une place gratuite" -> "charge nothing, offer free guided-tour place" → kept (R26).
- Senior — "plus de 65 ans, ou à toute personne titulaire d'une carte d'invalidité, quel que soit son âge" -> "visitors >65, or any disability-card holder, any age" → fixed (R31 "any", R7 ">65").
- Group requests — "doit contenir … ; le numéro de téléphone est facultatif" -> "must include leader's name, participant count, desired date; phone optional" → kept (R11 must include + optional).
- Set sentences — "Toute réponse à une réclamation doit commencer par la phrase « … »" -> "Every complaint reply must start: « … »"; "Toute confirmation d'atelier doit se terminer par la phrase « … »" -> "Every workshop confirmation must end: « … »" → fixed (R28, R8 every).
- Private hire — "Transmettez vous-même toute demande de privatisation … à Odile ; ne demandez pas au client de lui écrire" -> "Forward every private hire request → Odile yourself; don't ask client to write her" → fixed (R18; reflexive kept).
- Bulk oil — "Toute demande concernant l'huile essentielle en vrac … est à transmettre à Sylvie ; les commandes … de plus de 5 litres nécessitent elles aussi son accord" -> "Forward any request about bulk essential oil (price, availability, origin) → Sylvie; bulk orders >5 L also need her approval" → fixed (R10, R18, "any").
- Bottles — "Vous pouvez traiter seul … jusqu'à 30 flacons ; au-delà, il faut l'accord d'Odile" -> "may handle alone ≤30 bottles; >30 bottles → Odile" → fixed (R23, R29).
- Name change — "que si le titulaire de la réservation le demande lui-même par écrit, depuis sa propre adresse" -> "only if booking holder personally requests it in writing from own email" → fixed (R25/R9 "personally" on the verb, "own" kept, "only" kept).
- Employer — "vous pouvez la lui envoyer" -> "may send to employer" → fixed (R19). Price list — "vous pouvez la lui envoyer vous-même" -> "may send to client yourself" → fixed (R19, reflexive kept).
- Voucher — "n'est envoyé qu'une fois l'atelier payé intégralement" -> "sent only after full payment" → kept (only + full).
- Code — "Vous pouvez donner le code du portail du parking ; ne communiquez jamais aucun autre code" -> "May give car park gate code; never any other code" → fixed (R22 hyphen); verb restoration undone in STEP 5 ("never any other code" keeps "never" + "any").
- Should — "Vous devriez proposer une visite guidée à tout client qui réserve un atelier" -> "should: offer guided tour to every workshop booker" → fixed (R11).
- Emergency — "appelez vous-même …, puis dites au client que les secours arrivent et qu'il doit lui-même passer la brûlure sous l'eau froide" -> "call … yourself, then tell client help coming and they must run burn under cold water themselves" → kept (R21 one tell verb, reflexive kept).

§4
- Iryna — "вона ніколи не може підписувати договори як головний фотограф" -> "Ірина Савчук: photographer, not head; she MUST NOT sign contracts as head photographer" → fixed (R6; subject repeated as pronoun).
- Petro — "щодо будь-яких бронювань" -> "re any bookings" → kept.
- Hall A — "можете самостійно підтверджувати не більше ніж 3 …; четверте й наступні … погоджує Тарас" -> "may confirm ≤3 bookings/day yourself; 4th+ Hall A that day → Тарас" → fixed (R23, R29).
- Hall B — "не більше ніж 5 …; понад 5 бронювань Залу Б погоджує Оксана" -> "may confirm ≤5/day yourself; >5 Hall B → Оксана" → fixed (R23, R29).
- Discount — "Знижку до 10% … ви можете надати самостійно; більшу знижку надає лише Оксана" -> "Hall A discount: may give ≤10% yourself; larger discount: Оксана only" → fixed (R23, R29 "larger discount").
- Cancellation — "клієнт скасовує бронювання щонайменше за 72 години, поверніть 80%" -> "Client cancels ≥72h ahead: refund 80% of prepayment; later: none" → kept (one cancellable item type: bookings; R24 n/a). "поверніть усю передоплату" -> "refund all prepayment" → fixed (R26 imperative, "all" kept).
- Student — "Будь-яка особа, яка має чинний студентський квиток, може отримати знижку 15%" -> "Any valid student-card holder may get 15% off Hall B, any age" → fixed (R31 "any", R23 "may").
- Animals — "Ніколи не дозволяйте … крім випадків …; навіть тоді — ніколи в неділю" -> terse kept after STEP 5 undo ("No animals in Hall A unless …; even then never Sunday") → kept.
- Open fire — "e.g." kept (R12), unnamed approval kept (R13) → kept.
- Invoice — "ви можете надіслати його самостійно" -> "may send yourself" → kept (no named recipient).
- Owner — "ви можете надіслати йому графік без імен клієнтів" -> "may send to owner without client names" → fixed (R19).
- Code — "Ви можете повідомити клієнтові код …; ніколи не повідомляйте будь-який інший код" -> "May give client studio front door code; never any other code" → fixed (R19, R22).
- Couriers — "Кур'єрам кажіть залишати посилки лише в синій скрині" -> "Couriers: leave parcels only in blue chest by back entrance" → kept (STEP 5 undo of "Tell couriers").
- Props — "має забрати його власник" -> "its owner collects" → fixed (R3 possessor).
- Damaged equipment — R30, see (p).
- First-time — "можна запропонувати … на ваш розсуд, а не їхнє право" -> "may offer one free hour …, your discretion, not their right" → kept.
- Set sentences — "має починатися словами «…»" -> "must start «…»"; "має закінчуватися реченням «…»" -> "must end «…»" → fixed (R28).
- Extension — "можете самостійно продовжити … щонайбільше на 1 годину …; довше продовження погоджує Тарас" -> "May extend ongoing rental yourself ≤1h if hall free; longer extension → Тарас" → fixed (R29).
- Agency — "ви можете надіслати копію цій агенції; жодній іншій агенції договір не надсилайте" -> "may send to that agency; no other agency" → kept (verb restoration undone in STEP 5).
- Copyright — "На запитання щодо авторських прав … не відповідайте самостійно — пересилайте їх Тарасові" -> "Don't answer questions about image copyright yourself; forward them → Тарас" → fixed (R25, R18, R10).
- Emergency — "самі зателефонуйте …, а потім скажіть клієнтові, що електрик уже їде і що він має сам вимкнути … та вийти" -> "call … yourself, then tell client electrician on way and client must switch off main breaker in corridor himself and leave hall" → fixed (R21: ";" replaced by "and").

### ROUND 53 items, one by one
- R3 "may apply" actors: §2 "Any Midoridai resident may apply" (kept); §2 "household may apply for ≤4 people" (fixed, actor added); §2 "same household family may submit" (kept). No other may-apply lines.
- R4 "any" on prohibition objects: §1 Marguerite "re any invoice/payment" kept; §1 "no other lock codes" (original "a code for any other lock"; "no … codes" = any, kept); §1 airspace "any question" fixed; §3 "never any other code" kept; §4 "re any bookings" kept; §4 "never any other code" kept; §4 "no other agency" kept.
- R6 never-list subjects: §1 Esther fixed; §1 Lionel fixed (two clauses, subject repeated); §3 Julien fixed (two clauses); §4 Iryna fixed ("she MUST NOT"). §3 Bernard "Never contact …; never copy him …" is an imperative to the assistant (not a third-party never-list) → kept.
- R8 completeness qualifiers: §1 "deposit refunded in full" kept; "Send every quote" fixed; §2 "only ≥65 members", "full cost", "submit only at" kept; §3 "full refund", "only after full payment", "only if … personally", "Every complaint reply / workshop confirmation", "every private hire request" kept/fixed; §4 "refund all prepayment", "only in blue chest", "Every booking confirmation / invoice", "every complaint" kept.
- R9 reflexive position: §1 "call … yourself", "Don't answer … yourself", self-approval "yourself" kept; §2 "in person"; §3 "personally requests", "Forward … yourself", "may send to client yourself", "run burn … themselves"; §4 "may confirm … yourself", "may only send … yourself", "switch off … himself", "Don't answer … yourself" — all attached to their verbs.

### ROUND 54 checks (a)-(h), line by line
(a) R18 forward lines: §1 "forward question → Bram" ✓; §1 "Restricted zone booking requests → Bram" ✓; §3 "Forward every private hire request → Odile yourself" ✓; §3 "Forward any request about bulk essential oil … → Sylvie" ✓; §4 "forward them → Тарас" ✓. No "refer to" anywhere.
(b) R19 recipients: §1 "may send client download link" ✓, "may send to that agent" ✓, "may tell client" ✓, "May give clients … code" ✓; §3 "may send to employer" ✓, "may send to client yourself" ✓, car park code (original names no recipient) n/a; §4 "may send to owner" ✓, "May give client … code" ✓, "may send to that agency" ✓, "may offer [First-time Hall A bookers] one free hour" ✓, invoice (no named recipient) n/a.
(c) R20/R11 "may give / be given" never a bare label: §1 "may be given free A3 print" ✓, "May give discounts" ✓; §4 "may give ≤10%" ✓, "may get 15% off" ✓, "may offer one free hour" ✓.
(d) R14 order type on one-type limits: §1 "Property shoots: may approve ≤4/day", "may approve ≤6 property shoots/day (not event)", "Event shoots: ≤2/day", discounts "property ≤10% / event ≤5%" ✓; §3 "Tours: ≤25", "Workshops: ≤12", "10 ml bottle orders ≤30", "bulk orders >5 L" ✓; §4 "Hall A: ≤3", "Hall B: ≤5", "Hall A discount ≤10%", "Morning … Hall B only" ✓.
(e) R21 emergency tell lists: §1 "then tell client fire service on way and they must keep everyone ≥30 m from drone" ✓ (one tell, no period); §3 "then tell client help coming and they must run burn under cold water themselves" ✓; §4 "then tell client electrician on way and client must switch off … himself and leave hall" ✓ (";" removed).
(f) R7 count limits as ≤N: §1 ≤4/day, ≤6/day, ≤2/day ✓; §2 "≤2 each", "≤1 each", "≤1 application/person", "≤4 people" ✓ (fixed from "max 2/1", "One application", "max 4"); §3 ≤25, ≤12, ≤30 bottles ✓; §4 ≤3/day, ≤5/day, ≤1h ✓. (Amount caps 上限 kept as "max ¥…", an inclusive cap word, not a count.)
(g) R11 "not mandatory/optional" next to should: — §3 "phone optional" kept on the must-include line; the only "should:" line (§3 guided tour) has no explicit optional marker in the original ✓.
(h) R22 hyphenated place compounds: removed "Airspace-permit", "Restricted-zone", "launch-field front-gate" (§1), "community-hall" (§2), "car-park" (§3), "front-door" (§4); none introduced ✓. Remaining hyphens are non-place ("late-change fee", "guided-tour place", "student-card holder", "damage-report form", "oil-stock", "flight-hours" — the last is in the original).

### ROUND 55 checks (i)-(m), line by line
(i) R23 permission verbs vs payload "may" per section:
| section | original permission verbs | payload "may" on matching lines | status |
|---|---|---|---|
| §1 | 13 (Lionel may confirm; may approve ×3 [property, Mar–Apr, event]; may give ×2 [property, event discounts]; Only Esther may approve; Bram may approve; may send ×2 [footage, agent]; may be given; may tell; may give code) — "may never sign" is a prohibition | 12 "may" covering 13 (one "May give discounts:" governs both discount clauses on one line) | ✓ |
| §2 | 4 (申請できます; 受け取れます; 申請できる [4人分]; 提出できます) | 4 | ✓ |
| §3 | 7 (peut signer; vous pouvez confirmer ×2; vous pouvez traiter; vous pouvez envoyer ×2; vous pouvez donner) | 7 | ✓ |
| §4 | 11 (можете підтверджувати ×2; можете надати; може отримати; можете надіслати ×3; можете повідомити; можете зробити; можна запропонувати; можете продовжити) — "ніколи не може" is a prohibition | 11 | ✓ |
(j) R24 trigger objects: §3 (tours + workshops) "Client cancels tour …" ✓, "Client cancels workshop …" ✓, "Distillery cancels workshop" ✓; §1 one cancellable item (shoot) n/a; §4 cancellation covers all bookings of both halls (original object "бронювання" generic) → kept.
(k) R25: §1 "Don't answer any question about airspace permits … yourself; forward question → Bram" ✓ one line; §4 "Don't answer questions about image copyright yourself; forward them → Тарас" ✓; proxy-excluding reflexive §3 "booking holder personally requests it" ✓.
(l) R26 imperative pairs: §1 "charge nothing, offer free 15-min extension" ✓; §3 "charge nothing, offer free guided-tour place" ✓; §4 single imperative "refund all prepayment" ✓ (fixed from passive).
(m) R7 apply verb on application limits: §2 "household may apply for ≤4 people" ✓; "≤1 application/person" ✓.

### ROUND 56 checks (n)-(r), line by line
(n) R28 "must": §1 "Every booking confirmation must end: \"Flights depend on wind and rain on the day.\"" ✓; §3 "Every complaint reply must start: « Merci de nous avoir signalé ce problème. »" ✓; §3 "Every workshop confirmation must end: « L'alambic est chaud : portez des chaussures fermées. »" ✓; §4 "Every booking confirmation must start «Вітаємо у Світлиці!»" ✓; §4 "Every invoice must end «Дякуємо, що обрали Світлицю.»" ✓. (5 lines, +7 o200k incl. two "Every" restorations in §3.)
(o) R29 over-limit clauses with item (original -> payload):
- §1 "for a fifth or later property shoot that day, ask Bram" -> "5th+ property that day → Bram" ✓
- §1 "any more [event shoots] that day need Esther's approval" -> ">2 event that day → Esther" ✓
- §1 "more than 10% [property discount] needs Esther" -> ">10% property → Esther" ✓
- §1 "more than 5% [event discount] needs Bram" -> ">5% event → Bram" ✓
- §1 "this exception does not apply to event shoots" -> "(not event)" ✓ (not an over-limit clause; listed for completeness)
- §3 "une visite de plus de 25 personnes" -> "tour >25 → Odile" ✓
- §3 "au-delà de 12 participants" -> "workshop >12 → Sylvie" ✓
- §3 "commandes d'huile en vrac de plus de 5 litres" -> "bulk orders >5 L" ✓
- §3 "[10 ml flacons] au-delà" -> ">30 bottles → Odile" ✓
- §4 "четверте й наступні бронювання Залу А" -> "4th+ Hall A that day → Тарас" ✓
- §4 "понад 5 бронювань Залу Б" -> ">5 Hall B → Оксана" ✓
- §4 "Бронювання понад 8 годин поспіль" -> "Bookings >8 consecutive hours also → Оксана" ✓ (terse already)
- §4 "більшу знижку [Hall A]" -> "larger discount: Оксана only" ✓
- §4 "довше продовження" -> "longer extension → Тарас" ✓
- §4 "усе інше щодо пошкодженого обладнання" -> "everything else (repair bills, discounts, disputes) → Дмитро" under the "Damaged equipment:" label ✓
(p) R30 trial (§4 damaged equipment): terse line "Damaged equipment: your only action is sending damage-report form when client reports breakage;" = 18 o200k; tested forms: "yourself, may only send client damage-report form, when …" 20; "may only send client damage-report form yourself, when …" 19; **kept "may only send client damage-report form yourself when client reports breakage;" = 18** (+0 vs terse line; −1 vs the first form in the log); "only thing you may do yourself is send …" 22 (rejected, >2). "only" on the action, "may" kept, recipient client added (R19).
(q) R31 eligibility: §2 "Any Midoridai resident may apply" = 8 o200k; trial "Any Midoridai resident at all may apply" = 10 (+2, within the ≤1-2 allowance) — tried in STEP 2, then undone in STEP 5 because the terse line already keeps "any" and is not required by an R-item; logged as decoder habit (measured cost +2). "Anyone living in Midoridai may apply" = 9 (not used). §3 "disability-card holders any age" (13 with "over 65") -> "any disability-card holder, any age" (with ">65") = 14 (+1) kept ("toute personne"). §4 "Valid student-card holders: 15% off Hall B, any age" 15 -> "Any valid student-card holder may get 15% off Hall B, any age" 17 (+2, also restores R23 "may") kept; "may be given" form = 18 (not used).
(r) Per-R-item token cost table: below.

## PER-R-ITEM TOKEN COST TABLE (sum of TOKEN LOG rows; STEP 2 gross, STEP 5 undo, net)
| R-item | STEP 2 rows Δ | STEP 5 undo Δ | net |
|---|---|---|---|
| R23 permission "may" (incl. R29 nouns on the same rows) | +36 | 0 | +36 |
| R6 never-lists | +15 | 0 | +15 |
| R19 recipients | +8 | 0 | +8 |
| R3 actors / possessors | +8 | −1 | +7 |
| R25 reflexive scope | +7 | 0 | +7 |
| R28 "must" on set sentences | +7 | 0 | +7 |
| R10 topic prepositions | +4 | 0 | +4 |
| R29 item nouns (own rows) | +3 | 0 | +3 |
| R31 "any" eligibility | +5 | −2 | +3 |
| R15 schedules as commands | +2 | 0 | +2 |
| R21 tell lists | +2 | 0 | +2 |
| R11 should: | +1 | 0 | +1 |
| R20 may be given | +1 | 0 | +1 |
| R18 forward → | 0 | 0 | 0 |
| R26 imperative | 0 | 0 | 0 |
| R4 any | +3 | −3 | 0 |
| Keep (names in original script) | 0 | 0 | 0 |
| R22 place hyphens | −1 | 0 | −1 |
| R30 trial | −1 | 0 | −1 |
| R16 prohibition verb/object | +8 | −10 | −2 (net negative because the same rows also removed hyphens/articles that the undo kept) |
| R7 thresholds / counts | −3 | 0 | −3 |
| **STEP 2 net after undo** | +105 gross | −16 | **+89** |
| STEP 3 cuts (STEP 3 proper) | | | −22 |
| STEP 3-type cuts made in STEP 5 | | | −31 |
| **Payload vs terse** | | | **+36 (2056)** |
(R1, R2, R5, R8, R9, R12, R13, R14, R17, R24, R27: no STEP 2 rows of their own — passes or folded into other rows; R5 bare unique nouns were not restored because no meaning changes.)

## Threshold and count-limit inventory (original wording -> payload form)
§1: "up to 4 per day" -> ≤4/day; "fifth or later" -> 5th+; "From March 1 to April 30" -> Mar 1–Apr 30; "up to 6" -> ≤6/day; "up to 2 per day" -> ≤2/day; "any more" -> >2; "up to 10%" -> ≤10%; "more than 10%" -> >10%; "up to and including 5%" -> ≤5% incl.; "more than 5%" -> >5%; "before March 15" -> before Mar 15; "within 24 hours" (express) -> ≤24h; "at least 5 days" -> ≥5 days; "more than 30 km" -> >30 km; "less than 48 hours" -> <48h; "at least 72 hours" -> ≥72h; "up to 30 days after" -> ≤30 days after; "at least 3 earlier shoots" -> ≥3; "within 5 km" -> within 5 km; "within 24 hours / 48 hours" (quotes/reshoots) -> ≤24h / ≤48h; "at least 30 metres" -> ≥30 m.
§2: "10月1日から1月31日までに" -> Oct 1–Jan 31; "上限2,000円 / 4,000円" -> max ¥2,000 / ¥4,000; "65歳以上" -> ≥65; "13歳未満" -> <13; "2枚まで / 1枚まで" -> ≤2 / ≤1 each; "13歳以上" -> ≥13; "1人1回限り" -> ≤1 application/person; "4人分まで" -> ≤4 people; "90万円に達した時点" -> at ¥900,000; "75歳以上" -> ≥75; "中学生以下" -> junior-high or younger; "発行から3か月以内" -> within 3 months; "12月8日から1月29日まで" -> Dec 8–Jan 29; "12月29日から1月3日まで" -> Dec 29–Jan 3; "18:00〜20:00" -> 18–20.
§3: "jusqu'à 25 personnes" -> ≤25; "plus de 25" -> >25; "jusqu'à 12" -> ≤12; "au-delà de 12" -> >12; "du 1er au 31 juillet" -> Jul 1–31; "au moins 48 heures" -> ≥48h; "au moins 7 jours" -> ≥7 days; "plus de 65 ans" -> >65; "sous 48 heures / 24 heures" -> ≤48h / ≤24h; "plus de 5 litres" -> >5 L; "jusqu'à 30 flacons" -> ≤30; "au-delà" -> >30 bottles.
§4: "не більше ніж 3" -> ≤3/day; "четверте й наступні" -> 4th+; "не більше ніж 5" -> ≤5/day; "понад 5" -> >5; "понад 8 годин" -> >8 hours; "до 10%" -> ≤10%; "з 8:00 до 12:00" -> 8–12; "щонайменше за 72 години" -> ≥72h; "щонайбільше на 1 годину" -> ≤1h; "90 / 180 днів", "14 днів" -> 90 / 180 / 14 days; "до 18:00 того ж дня" -> by 18:00 same day; "протягом 4 / 24 годин" -> ≤4h / ≤24h.

## tok.py output
```
originals.txt {'o200k_base': [3660, 0.0], 'cl100k_base': [4933, 0.0]} {'1': 815, '2': 619, '3': 876, '4': 1350}
payload_mnc28x.txt {'o200k_base': [2056, 43.8], 'cl100k_base': [2126, 56.9]} {'1': 596, '2': 292, '3': 523, '4': 645}
baselines/a_terse.txt {'o200k_base': [2020, 44.8], 'cl100k_base': [2056, 58.3]} {'1': 570, '2': 313, '3': 503, '4': 634}
```

## Per-section payload vs terse (o200k)
| section | original | terse | payload | Δ vs terse |
|---|---|---|---|---|
| §1 | 815 | 570 | 596 | +26 |
| §2 | 619 | 313 | 292 | −21 |
| §3 | 876 | 503 | 523 | +20 |
| §4 | 1350 | 634 | 645 | +11 |
| total | 3660 | 2020 | 2056 | +36 |

## Uncertain / for the round preparer
- Target met by 1 token, but the payload is +36 over terse; the below-terse goal was not reached. The largest cost is R23 (+36), then R6 (+15).
- Some cuts are judgment calls: dropping ":00" in "rental 8–12" and "weekdays 18–20" (I judged them unambiguous in context); "Reply group requests" (no "to"); "she MUST NOT sign" (§4 subject as pronoun); in §3 STEP 5 undo of the verb on "never any other code" and the Monday line.
- Names: §4 names and the studio name put back into Cyrillic and §2 name into kanji (RULES' Keep line); net 0 tokens.
- §2 "Oct 1–Jan 31" leaves out the ambiguous "までに" wording (I read it as a date range, not an age or deadline).
