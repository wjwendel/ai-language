# NOTE — MNC30x-R61 encoder, round 61

## Files opened
- /workspace/jordan-context/ailang/machine/round61/dispatch/enc_mnc30x.txt (the encoder prompt)
- RULES: /workspace/jordan-context/ailang/machine/round61/MNC30x-R61-RULES.md
- ORIGINAL: /workspace/jordan-context/ailang/machine/round61/originals.txt
- TERSE: /workspace/jordan-context/ailang/machine/round61/baselines/a_terse.txt
- I opened no other round file. I did not open the MNC30 payload, questions.json or any *_sealed folder. I ran tools2/tok.py but did not open it. My working scripts are in /workspace/r61x (edits.py, cuts.py, run.py, plus a folded copy of the RULES used for reading).

## Counts (python3 tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3550 (§1 807, §2 501, §3 993, §4 1249) |
| baselines/a_terse.txt | 2271 (§1 617, §2 376, §3 597, §4 681) |
| payload_mnc30x.txt | **2308** (§1 638, §2 362, §3 614, §4 694) |
| target = round(0.85 × MNC30 2643) | **2247** |

- **Target missed: 2308 vs 2247, an overrun of +61 o200k (+2.7%).** Per STEP 5 and R27 I stopped. I did not cut any required restoration to meet the target.
- Against MNC30 (2643): 2308 / 2643 = 87.3%, so the payload is **12.7% below MNC30**. The promotion bar is ≥15% below.
- Against terse (for information only): **+37** (2308 vs 2271).
- Net budget: STEP 2 restorations +148; STEP 3 cuts −111 (96 kept cuts); STEP 5 undo 0 (see STEP 5).

### Where the overrun comes from (these restorations stay, R27)
The largest R-item costs: R33 who-asks lines +38 (8 rows), R23 "may" +21 (20 rows), R32 third-party "must" +11, R6 never-list splits +9, R25 "yourself" on the don't-answer lines +8, R33b reporting triggers +8, R16 Monday never-line +7, R26 imperative consequences +7, R35 timing "must" +7, R24 trigger objects +6. Most terse lines in this round left out the asker, the "may" and the reporter, so nearly every permission/trigger line in all four sections needed an R-item fix. The STEP 3 no-risk list ran out at −111 (see the rejected cuts below).

## STEP 1
I copied a_terse.txt as the starting payload (2271) and kept the §1-§4 lines.

## STEP 2 and STEP 3 — TOKEN LOG
STEP 2 rows: 106, net +148. STEP 3 kept cuts: 96, net −111. I measured every row on the whole payload, so Δ is the change in total o200k and "running total" is the payload total after that row. Some STEP 2 rows fix more than one R-item on the same line with one shortest edit. The row is filed under its primary R-item, and the note column names the others (e.g. "(R7)", "(R29)", "(R44)"). The per-R-item table sums rows by their primary item.
| # | step | § | before -> after | Δ o200k | R-item / cut kind | running total | how a reader of the terse line could act wrongly (STEP 2) |
|---|---|---|---|---|---|---|---|
| 1 | STEP 2 | §1 | 'Priya Lal: tutor, not head tutor.' -> 'Priya Lal: a tutor, not head tutor.' | +1 | R45 | 2272 | '= tutor' bare role read as 'the tutor' (only one) |
| 2 | STEP 2 | §1 | 'She may never approve refunds or sign anything as head tutor.' -> 'She may never approve refunds; she may never sign anything as head tutor.' | +3 | R6 | 2275 | one subject/two verbs: decoder can move actor or drop second ban |
| 3 | STEP 2 | §1 | 'on any price or refund message' -> 'on any message about prices or refunds' | +1 | R10 | 2276 | 'price message' narrower than any message about prices |
| 4 | STEP 2 | §1 | 'Class bookings: confirm up to 8 seats per group yourself' -> 'Class bookings: may confirm up to 8 seats per group yourself' | +1 | R23 | 2277 | bare imperative read as duty to confirm |
| 5 | STEP 2 | §1 | 'up to 8 seats per group yourself; for more than 8, ask Hazel.' -> '≤8 seats per group yourself; for >8 seats per group, ask Hazel.' | -1 | R7 | 2276 | count limit without ≤ |
| 6 | STEP 2 | §1 | 'Spring festival (May 1–14): up to 12 per group yourself' -> 'Spring festival (May 1–14): may confirm ≤12 seats per group yourself' | +1 | R23 | 2277 | verbless label read as entitlement/duty; no 'may' |
| 7 | STEP 2 | §1 | 'Custom kite orders: up to 3 kites per order yourself; more than 3 needs' -> 'Custom kite orders: may accept ≤3 kites per order yourself; >3 kites per order needs' | +2 | R23 | 2279 | no permission verb: label read as duty |
| 8 | STEP 2 | §1 | 'accept quotes up to $60; above $60, ask Bruno.' -> 'may accept quotes ≤$60; >$60, ask Bruno.' | +0 | R23 | 2279 | bare imperative 'accept' read as duty |
| 9 | STEP 2 | §1 | 'No Monday classes except school groups, and never during the festival.' -> 'Never book a class on a Monday, except school groups; even then never during the spring festival.' | +7 | R16 | 2286 | description 'No Monday classes' read as schedule fact, not ban on booking |
| 10 | STEP 2 | §1 | 'Every booking confirmation ends:' -> 'Every booking confirmation must end:' | +1 | R28 | 2287 | 'ends:' read as description |
| 11 | STEP 2 | §1 | 'sail cloth, and a free line reel' -> 'sail cloth, plus a free line reel' | +0 | R1 | 2287 | 'for members…' could attach to whole list |
| 12 | STEP 2 | §1 | 'Free home delivery of finished kites: customers over 70 or any disability parking badge holder.' -> 'Free home delivery of finished kites: only customers >70; or only any customer with a disability parking badge.' | +4 | R38 | 2291 | plain list loses exclusivity |
| 13 | STEP 2 | §1 | 'Class booking moves: first move free.' -> 'Customer wants class booking moved: may move it ≤1×, free.' | +7 | R33 | 2298 | asker lost: move read as passive or as customer's own right |
| 14 | STEP 2 | §1 | 'Second move costs $15 and only Hazel approves.' -> 'Second move costs $15 and only Hazel may approve it.' | +2 | R23 | 2300 | 'only Hazel approves' description, no permission marker |
| 15 | STEP 2 | §1 | 'only if the workshop cancels the class.' -> 'only if the workshop itself cancels a class.' | +1 | R34 | 2301 | 'itself' dropped: workshop-caused cancellations by others blur |
| 16 | STEP 2 | §1 | 'Customer cancels at least 72h before:' -> 'Customer cancels a class at least 72h before:' | +2 | R24 | 2303 | trigger without object: could apply to custom orders/repairs |
| 17 | STEP 2 | §1 | 'keep materials fee. Later: no refund.' -> 'keep materials fee; later: refund nothing.' | +0 | R26 | 2303 | 'no refund' noun phrase as separate sentence |
| 18 | STEP 2 | §1 | 'A student's own parent may get that student's attendance sheet.' -> 'Student's own parent asks for that student's attendance sheet: may send it to that parent.' | +7 | R33 | 2310 | 'may get' = entitlement; asker and recipient lost |
| 19 | STEP 2 | §1 | 'Students 16+ may request their own.' -> 'Students ≥16 may request their own.' | -1 | R7 | 2309 | '16+' threshold form |
| 20 | STEP 2 | §1 | 'Supplier asks for stock figures: never send, forward to Hazel.' -> 'Supplier asks for stock figures: never send them; forward request → Hazel.' | +2 | R18 | 2311 | 'forward to Hazel' could send the supplier to Hazel; object of ban missing |
| 21 | STEP 2 | §1 | 'Courier deliveries of bamboo spars or sail fabric go in the blue cage beside the loading door. Students never sign for them.' -> 'Couriers delivering bamboo spars or sail fabric must leave them in the blue cage beside the loading door. Students must never sign for them.' | +3 | R32 | 2314 | description ('go in') read as fact, couriers' duty lost |
| 22 | STEP 2 | §1 | 'Couriers may get the blue cage code.' -> 'May give couriers the blue cage code.' | +0 | R20 | 2314 | 'may get' read as couriers' entitlement |
| 23 | STEP 2 | §1 | 'owners collect within 30 days.' -> 'their owners must collect within 30 days.' | +2 | R32 | 2316 | description; possessor lost |
| 24 | STEP 2 | §1 | 'Questions about flying near power lines or airports: don't answer, forward to Bruno. You may tell' -> 'Questions about flying near power lines or airports: don't answer them yourself; forward → Bruno; you may tell' | +2 | R25 | 2318 | 'don't answer' read as flat ban; forward split |
| 25 | STEP 2 | §1 | 'Suggest a backup date to groups over 10 when' -> 'should: suggest a backup date to any group >10 when' | +2 | R11 | 2320 | imperative read as must |
| 26 | STEP 2 | §1 | 'Report of a craft-knife cut with the person still in the workshop: call first-aid 0161 555 0147 yourself. Then tell' -> 'Someone writes a person was cut by a craft knife and is still in the workshop: call first-aid 0161 555 0147 yourself, then tell' | +2 | R33b | 2322 | state label reads as known fact; hyphen compound |
| 27 | STEP 2 | §2 | 'in the 1st-floor lobby' -> 'in the 1st floor lobby' | +0 | R22 | 2322 | hyphenated place compound |
| 28 | STEP 2 | §2 | 'free umbrella-lending point' -> 'free umbrella lending point' | -1 | R22 | 2321 | hyphenated place compound |
| 29 | STEP 2 | §2 | 'Borrowing cards issued from Dec 15.' -> 'Borrowing cards may be applied for from Dec 15.' | +3 | R23 | 2324 | 可以办理 permission written as description; actorless kept (R43) |
| 30 | STEP 2 | §2 | 'applied for from Dec 15.' -> 'applied for from Dec 15 on.' | +1 | R36 | 2325 | 'from Dec 15' start inclusivity; form (b) cheaper than (a) |
| 31 | STEP 2 | §2 | 'Cards have no age limit and are open to all estate residents.' -> 'Cards have no age limit; all estate residents may apply.' | -1 | R23 | 2324 | 'open to' description; no 'may'/actor |
| 32 | STEP 2 | §2 | 'People who work in the community may apply' -> 'Anyone who works in the community may apply' | +0 | R31 | 2324 | 'people who' vs 凡 any |
| 33 | STEP 2 | §2 | 'Card application: in person at the service desk with ID card or residence permit.' -> 'Applicant must personally come to the service desk with ID card or residence permit.' | -1 | R44 | 2323 | actorless label: proxy presenting in person looks allowed |
| 34 | STEP 2 | §2 | 'Max 2 cards per household, 1 umbrella per card at a time.' -> 'Each household may apply for ≤2 cards, ≤1 umbrella per card at a time.' | +2 | R7 | 2325 | holding limit vs application limit; bare count |
| 35 | STEP 2 | §2 | 'Application forms are by the mailboxes' -> 'Application forms may be picked up by the mailboxes' | +3 | R23 | 2328 | permission 可…领取 without 'may' |
| 36 | STEP 2 | §2 | 'at the center's 1st-floor service desk' -> 'at the center's 1st floor service desk' | +0 | R22 | 2328 | hyphenated place compound |
| 37 | STEP 2 | §2 | 'Email optional.' -> 'Email may be left blank.' | +3 | R23 | 2331 | permission 可以不填 without 'may' (check (i)) |
| 38 | STEP 2 | §2 | 'ordinary umbrellas, and raincoats for children under 1.2 m' -> 'ordinary umbrellas, plus raincoats for children ≤1.2 m' | -1 | R1 | 2330 | qualifier could attach to both; 以下 inclusive by convention (R7) |
| 39 | STEP 2 | §2 | 'canopy diameter over 1 m' -> 'canopy diameter >1 m' | -1 | R7 | 2329 | threshold symbol |
| 40 | STEP 2 | §2 | 'Residents aged 70+ (70 included), or any resident with a disability certificate, pay no large-umbrella deposit.' -> 'Residents ≥70, or any resident with a disability certificate, may borrow a large umbrella without deposit.' | -5 | R23 | 2324 | 可免交 permission written as entitlement; hyphen compound |
| 41 | STEP 2 | §2 | 'Damaged or lost umbrella: ¥30 compensation.' -> 'Damaged or lost umbrella: must pay ¥30 compensation.' | +2 | R32 | 2326 | 须赔偿 duty written as label |
| 42 | STEP 2 | §2 | 'First-time borrowers get a free' -> 'First-time borrowers may be given a free' | +2 | R20 | 2328 | 'get' = entitlement; 可以获赠 is a permission |
| 43 | STEP 2 | §2 | 'Lendable items:' -> 'Items that may be borrowed:' | +1 | R23 | 2329 | 可借 permission written as adjective label (check (i)) |
| 44 | STEP 2 | §2 | 'clothes-drying pole' -> 'clothes drying pole' | -1 | R22 | 2328 | hyphenated object compound not in original (晾衣杆) |
| 45 | STEP 2 | §2 | 'Questions: volunteer coordinator Zhou Yaqin,' -> 'Questions: contact volunteer coordinator 周雅琴,' | +0 | R42 | 2328 | verbless contact label; name as in original |
| 46 | STEP 2 | §3 | 'Tommaso Riva: assistant cook, not course chef.' -> 'Tommaso Riva: an assistant cook, not course chef.' | +1 | R45 | 2329 | bare role read as 'the assistant cook' |
| 47 | STEP 2 | §3 | 'He may never approve refunds or sign anything as course chef.' -> 'He may never approve refunds; he may never sign anything as course chef.' | +3 | R6 | 2332 | one subject/two verbs |
| 48 | STEP 2 | §3 | 'Courses: confirm up to 10 places' -> 'Courses: may confirm up to 10 places' | +1 | R23 | 2333 | bare imperative read as duty |
| 49 | STEP 2 | §3 | 'up to 10 places per course yourself; more than 10, ask Giulia.' -> '≤10 places per course yourself; >10 places, ask Giulia.' | -3 | R29 | 2330 | 'more than 10' item unnamed (dinners use tables); ≤ form (R7) |
| 50 | STEP 2 | §3 | 'max 4 tables per evening;' -> 'may confirm max 4 tables per evening;' | +2 | R23 | 2332 | no permission verb |
| 51 | STEP 2 | §3 | 'max 4 tables per evening; more than 4, ask Marta.' -> '≤4 tables per evening; >4 tables, ask Marta.' | -2 | R29 | 2330 | 'more than 4' item unnamed; 'max' → ≤ (R7) |
| 52 | STEP 2 | §3 | 'Only Marta approves refunds over €100. Giulia approves menu changes.' -> 'Only Marta may approve refunds >€100. Giulia may approve menu changes.' | +2 | R23 | 2332 | description read as Giulia must approve all changes |
| 53 | STEP 2 | §3 | 'Customer cancels a course at least 48h before: full refund.' -> 'Customer cancels a course at least 48h before: refund in full.' | +1 | R26 | 2333 | noun phrase read as entitlement |
| 54 | STEP 2 | §3 | 'Customer cancels a dinner at least 48h before: 50%. Later: nothing.' -> 'Customer cancels a dinner at least 48h before: refund 50%; later: refund nothing.' | +2 | R26 | 2335 | 'Later: nothing' as own sentence could apply to courses too (R2) |
| 55 | STEP 2 | §3 | 'If we must move a course: no charge, plus 10% off the next course.' -> 'If we must move a course: charge nothing, offer 10% off the next course.' | +0 | R26 | 2335 | noun phrase + bare 'plus' read as optional |
| 56 | STEP 2 | §3 | 'Customer moves a booking: first move free, second €15.' -> 'Customer wants a booking moved: may move it ≤1×, free; second move €15.' | +7 | R33 | 2342 | customer given the permission |
| 57 | STEP 2 | §3 | 'recipe book, and a free rolling pin' -> 'recipe book, plus a free rolling pin' | +0 | R1 | 2342 | qualifier could attach to whole list |
| 58 | STEP 2 | §3 | 'send recipes to participants' -> 'send the recipes to participants' | +1 | R45 | 2343 | 'recipes' could be any recipes |
| 59 | STEP 2 | §3 | 'Allergy or intolerance questions: don't answer, forward to Lorenzo. You may tell' -> 'Questions about allergies or intolerances: don't answer them yourself; forward → Lorenzo; you may tell' | +4 | R25 | 2347 | flat ban; bare-noun topic (R10) |
| 60 | STEP 2 | §3 | 'A participant's employer may get that participant's course invoice.' -> 'Participant's employer asks for that participant's course invoice: may send it to that employer.' | +6 | R33 | 2353 | 'may get' entitlement; asker/recipient lost |
| 61 | STEP 2 | §3 | 'A group's participant list goes only to the agency that booked the group.' -> 'May send a group's participant list only to the agency that booked the group.' | +1 | R23 | 2354 | description, no permission |
| 62 | STEP 2 | §3 | 'Private room requests (prices, photos, accessibility, events) go to Marta, but you may book the room yourself for groups up to 8.' -> 'Any request about the private room (prices, photos, accessibility, events): forward → Marta; but you may book the room yourself for groups ≤8.' | +1 | R18 | 2355 | 'go to' description; 'any … about' narrowed (R39/R10); count ≤ (R7) |
| 63 | STEP 2 | §3 | 'Couriers use the courtyard door, never the shop entrance.' -> 'Let couriers in by the courtyard door, never the shop entrance.' | +2 | R40 | 2357 | assistant's duty turned into couriers' rule |
| 64 | STEP 2 | §3 | 'Suppliers may get the courtyard gate code.' -> 'May give suppliers the courtyard gate code.' | +0 | R20 | 2357 | entitlement reading |
| 65 | STEP 2 | §3 | 'owners collect within 2 weeks.' -> 'their owners must collect within 2 weeks.' | +2 | R32 | 2359 | description; possessor lost |
| 66 | STEP 2 | §3 | 'Gift voucher name change only if the holder asks personally, in writing, from their own email.' -> 'Gift voucher name may be changed only if the holder personally asks, in writing, from their own email.' | +2 | R43 | 2361 | verbless label; passive permission si può cambiare |
| 67 | STEP 2 | §3 | 'No school groups on Saturdays. Other days, school groups max 20.' -> 'Don't accept school groups on Saturdays; other days, school groups may have ≤20 participants.' | +3 | R40 | 2364 | label read as fact; 'max 20' bare (R7); possono (R23) |
| 68 | STEP 2 | §3 | 'Gluten-free menu requests: dinners at least 3 days ahead, courses 24h.' -> 'Gluten-free menu requests must arrive at least 3 days ahead for dinners, at least 24h for courses.' | +5 | R35 | 2369 | timing duty without must |
| 69 | STEP 2 | §3 | 'Every complaint reply starts:' -> 'Every complaint reply must start:' | +1 | R28 | 2370 | description |
| 70 | STEP 2 | §3 | 'Report of a gas smell in the kitchen: call gas emergency 02 5550 1983 yourself. Then tell' -> 'Someone writes there's a gas smell in the kitchen: call gas emergency 02 5550 1983 yourself, then tell' | +1 | R33b | 2371 | state label |
| 71 | STEP 2 | §3 | 'Mondays 10:00: weekly bookings summary to Marta. Thursdays 18:00: refunds summary to Giulia.' -> 'Mondays 10:00: send Marta the weekly bookings summary. Thursdays 18:00: send Giulia the refunds summary.' | +2 | R15 | 2373 | label could read as description, not assistant's duty |
| 72 | STEP 2 | §4 | 'Paweł Nowicki: guide, not head guide.' -> 'Paweł Nowicki: a guide, not head guide.' | +1 | R45 | 2374 | bare role read as 'the guide' |
| 73 | STEP 2 | §4 | 'He may never approve refunds or sign anything as head guide.' -> 'He may never approve refunds; he may never sign anything as head guide.' | +3 | R6 | 2377 | one subject/two verbs |
| 74 | STEP 2 | §4 | 'night visits up to 4 per person, day tours up to 10 per person' -> 'night visits ≤4 per person, day tours ≤10 per person' | -4 | R7 | 2373 | count limit form |
| 75 | STEP 2 | §4 | 'Day tours: anyone, children' -> 'Day tours: anyone may book, children' | +2 | R23 | 2375 | mogą rezerwować permission missing |
| 76 | STEP 2 | §4 | 'Confirm groups up to 25 yourself.' -> 'May confirm groups ≤25 yourself.' | -1 | R23 | 2374 | bare imperative = duty |
| 77 | STEP 2 | §4 | 'School groups: up to 30 yourself, Mon–Thu only. Other days, the normal limit applies.' -> 'School groups: may confirm ≤30 yourself, only Mon–Thu. Other days, apply the normal limit.' | +0 | R23 | 2374 | no permission verb; description of limit |
| 78 | STEP 2 | §4 | 'Individual ticket rescheduling: first time free.' -> 'Customer wants individual ticket rescheduled: may reschedule it ≤1×, free.' | +8 | R33 | 2382 | asker lost: read as passive or customer's own right |
| 79 | STEP 2 | §4 | 'Further changes: Anna approves.' -> 'Further reschedules: Anna approves.' | +1 | R29 | 2383 | 'further changes' could cover group date changes too |
| 80 | STEP 2 | §4 | 'Group discount requested by a travel agency: pass to Marek.' -> 'Travel agency asks for group discount: pass to Marek.' | -1 | R33 | 2382 | passive asker ('requested by') |
| 81 | STEP 2 | §4 | 'pass to Marek.' -> 'forward request → Marek.' | +1 | R18 | 2383 | 'pass to Marek' could mean refer the agency to Marek |
| 82 | STEP 2 | §4 | 'Requested by a school group's teacher: you may grant 10%.' -> 'School group's teacher asks for discount: you may grant 10%.' | +0 | R33 | 2383 | passive asker |
| 83 | STEP 2 | §4 | 'you may grant 10%.' -> 'you may grant 10% yourself.' | +2 | R9 | 2385 | 'sam' (yourself) dropped |
| 84 | STEP 2 | §4 | 'Group tour date change: at least 5 days ahead, costs 50 zł.' -> 'Any group tour date change must be at least 5 days ahead and costs 50 zł.' | +2 | R35 | 2387 | timing duty without must; bare noun (R39) |
| 85 | STEP 2 | §4 | 'Group cancels at least 7 days before: full refund.' -> 'Group cancels a tour at least 7 days before: full refund.' | +2 | R24 | 2389 | trigger without object in a section with tickets, tours, night visits |
| 86 | STEP 2 | §4 | 'at least 7 days before: full refund. Later: 40% of the amount paid.' -> 'at least 7 days before: refund in full; later: refund 40% of the amount paid.' | +2 | R26 | 2391 | noun phrases read as entitlement/description |
| 87 | STEP 2 | §4 | 'Museum cancels: full refund, no change fee.' -> 'Museum cancels: refund in full, charge no change fee.' | +2 | R26 | 2393 | noun phrases read as entitlement |
| 88 | STEP 2 | §4 | 'Museum cancels:' -> 'Museum cancels a tour:' | +2 | R24 | 2395 | trigger without object |
| 89 | STEP 2 | §4 | '(camera, binoculars, water bottle)' -> '(e.g. camera, binoculars, water bottle)' | +3 | R12 | 2398 | closed list: other small items look banned |
| 90 | STEP 2 | §4 | 'Small items allowed on the gallery (e.g.' -> 'Small items may be taken onto the gallery (e.g.' | +2 | R23 | 2400 | można permission without 'may' (check (i)); actorless kept (R43) |
| 91 | STEP 2 | §4 | 'School-group children may get a free' -> 'School-group children may be given a free' | +1 | R20 | 2401 | 'may get' entitlement |
| 92 | STEP 2 | §4 | 'Complaints: you may only send' -> 'Complaints: yourself, you may only send' | +2 | R30 | 2403 | 'samodzielnie' dropped; exclusive self-permission |
| 93 | STEP 2 | §4 | 'All other complaint matters go to Anna.' -> 'Forward all other complaint matters → Anna.' | +0 | R18 | 2403 | description, routing duty lost |
| 94 | STEP 2 | §4 | 'only to the parking-side gate' -> 'only to the gate on the parking side' | +2 | R22 | 2405 | hyphenated place compound |
| 95 | STEP 2 | §4 | 'Guides may get the flashlight-cabinet code.' -> 'May give guides the flashlight cabinet code.' | -2 | R20 | 2403 | entitlement; hyphen compound (R22) |
| 96 | STEP 2 | §4 | 'owners collect within 14 days.' -> 'their owners must collect within 14 days.' | +2 | R32 | 2405 | description; possessor lost |
| 97 | STEP 2 | §4 | 'Questions on the history of shipwrecks off the cape: don't answer, forward to Kamil. You may tell' -> 'Questions about the history of shipwrecks off the cape: don't answer them yourself; forward → Kamil; you may tell' | +2 | R25 | 2407 | flat ban; 'on' topic (R10) |
| 98 | STEP 2 | §4 | 'Every night-visit confirmation ends:' -> 'Every night-visit confirmation must end:' | +1 | R28 | 2408 | description |
| 99 | STEP 2 | §4 | 'Company invoices go out within 3 working days of payment.' -> 'Send company invoices within 3 working days of payment.' | -1 | R40 | 2407 | description, duty lost |
| 100 | STEP 2 | §4 | 'Max 15 people per guide on the gallery at once, so groups over 15' -> '≤15 people per guide on the gallery at once, so groups >15' | -2 | R7 | 2405 | 'Max 15' bare count limit word, not ≤ |
| 101 | STEP 2 | §4 | '≤15 people per guide on the gallery at once' -> 'A guide may have ≤15 people on the gallery at once' | +2 | R23 | 2407 | może mieć permission without 'may' (check (i)) |
| 102 | STEP 2 | §4 | 'August bookings accepted from Mar 1.' -> 'August bookings accepted from Mar 1 on.' | +1 | R36 | 2408 | start-date inclusivity |
| 103 | STEP 2 | §4 | 'Directions requests: you may send the access map. Building plan goes only to Anna and Kamil.' -> 'Customer asks for directions: may send that customer the access map. Send the building plan only to Anna and Kamil.' | +4 | R33 | 2412 | asker/recipient lost (R19); description of plan rule (R40) |
| 104 | STEP 2 | §4 | 'Report of a visitor fainting on the lighthouse stairs: call 58 555 0172 yourself. Then tell the customer a rescuer is coming and they must stay with the person' -> 'Someone writes a visitor fainted on the lighthouse stairs: call 58 555 0172 yourself, then tell the customer a rescuer is coming and they must personally stay with that person' | +1 | R33b | 2413 | state label; 'sam musi' reflexive dropped (R44) |
| 105 | STEP 2 | §4 | 'Fire in the museum: call 58 555 0199.' -> 'Someone writes there's a fire in the museum: call 58 555 0199.' | +4 | R33b | 2417 | state label |
| 106 | STEP 2 | §4 | 'Fridays 14:00: weekly bookings and refunds report to Marek. Every other Tuesday 9:00: complaints report to Anna.' -> 'Fridays 14:00: send Marek the weekly bookings and refunds report. Every other Tuesday 9:00: send Anna the complaints report.' | +2 | R15 | 2419 | label, duty unclear |
| 107 | STEP 3 | §1 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2417 |  |
| 108 | STEP 3 | §1 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2415 |  |
| 109 | STEP 3 | §3 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2413 |  |
| 110 | STEP 3 | §3 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2411 |  |
| 111 | STEP 3 | §3 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2409 |  |
| 112 | STEP 3 | §3 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2407 |  |
| 113 | STEP 3 | §4 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2405 |  |
| 114 | STEP 3 | §4 | ' at least ' -> ' ≥' | -2 | threshold symbol | 2403 |  |
| 115 | STEP 3 | §1 | ' per ' -> '/' | -1 | '/' for per | 2402 |  |
| 116 | STEP 3 | §1 | ' per ' -> '/' | -1 | '/' for per | 2401 |  |
| 117 | STEP 3 | §1 | ' per ' -> '/' | -1 | '/' for per | 2400 |  |
| 118 | STEP 3 | §1 | ' per ' -> '/' | -1 | '/' for per | 2399 |  |
| 119 | STEP 3 | §1 | ' per ' -> '/' | -1 | '/' for per | 2398 |  |
| 120 | STEP 3 | §2 | ' per ' -> '/' | -1 | '/' for per | 2397 |  |
| 121 | STEP 3 | §3 | ' per ' -> '/' | -1 | '/' for per | 2396 |  |
| 122 | STEP 3 | §4 | ' per ' -> '/' | -1 | '/' for per | 2395 |  |
| 123 | STEP 3 | §4 | ' per ' -> '/' | -1 | '/' for per | 2394 |  |
| 124 | STEP 3 | §1 | '; you may ' -> '; may ' | -1 | drop 'you' subject | 2393 |  |
| 125 | STEP 3 | §3 | '; you may ' -> '; may ' | -1 | drop 'you' subject | 2392 |  |
| 126 | STEP 3 | §4 | '; you may ' -> '; may ' | -1 | drop 'you' subject | 2391 |  |
| 127 | STEP 3 | §4 | 'yourself, you may only' -> 'yourself, may only' | -1 | drop 'you' subject | 2390 |  |
| 128 | STEP 3 | §4 | ': you may ' -> ': may ' | -1 | drop 'you' subject | 2389 |  |
| 129 | STEP 3 | §3 | 'After a course you may' -> 'After a course may' | -1 | drop 'you' subject | 2388 |  |
| 130 | STEP 3 | §3 | 'but you may book' -> 'but may book' | -1 | drop 'you' subject | 2387 |  |
| 131 | STEP 3 | §1 | ' twice daily, 08:30 and 13:30.' -> ' daily 08:30 & 13:30.' | -2 | schedule '&'/filler | 2385 |  |
| 132 | STEP 3 | §3 | ' daily, 9:00 and 17:00.' -> ' daily 9:00 & 17:00.' | -1 | schedule '&'/filler | 2384 |  |
| 133 | STEP 3 | §4 | ' twice daily, 8:00 and 15:00.' -> ' daily 8:00 & 15:00.' | -2 | schedule '&'/filler | 2382 |  |
| 134 | STEP 3 | §1 | 'signed by the head tutor.' -> 'signed by head tutor.' | -1 | drop non-protected article | 2381 |  |
| 135 | STEP 3 | §1 | '; for >8 seats/group, ask Hazel.' -> '; >8 seats/group: ask Hazel.' | -1 | filler 'for' | 2380 |  |
| 136 | STEP 3 | §1 | 'means a custom kite finished' -> 'means custom kite finished' | -1 | drop non-protected article | 2379 |  |
| 137 | STEP 3 | §1 | 'on a Monday,' -> 'on Mondays,' | -1 | drop non-protected article | 2378 |  |
| 138 | STEP 3 | §1 | 'includes a frame kit,' -> 'includes frame kit,' | -1 | drop non-protected article | 2377 |  |
| 139 | STEP 3 | §1 | 'plus a free line reel' -> 'plus free line reel' | -1 | drop non-protected article | 2376 |  |
| 140 | STEP 3 | §1 | 'with a disability parking badge' -> 'with disability parking badge' | -1 | drop non-protected article | 2375 |  |
| 141 | STEP 3 | §1 | 'pays the standard $12 delivery' -> 'pays standard $12 delivery' | -1 | drop non-protected article | 2374 |  |
| 142 | STEP 3 | §1 | 'Customer cancels a class ≥72h' -> 'Customer cancels class ≥72h' | -1 | drop non-protected article | 2373 |  |
| 143 | STEP 3 | §1 | 'suggest a backup date' -> 'suggest backup date' | -1 | drop non-protected article | 2372 |  |
| 144 | STEP 3 | §1 | 'cut by a craft knife' -> 'cut by craft knife' | -1 | drop non-protected article | 2371 |  |
| 145 | STEP 3 | §1 | 'send Owen a short report of the week's' -> 'send Owen short report of week's' | -2 | drop non-protected articles | 2369 |  |
| 146 | STEP 3 | §2 | 'Notice from the Hepingli Community Service Center:' -> 'Notice from 和平里社区服务中心:' | -1 | original-script name | 2368 |  |
| 147 | STEP 3 | §2 | 'to help residents on rainy days' -> 'for residents on rainy days' | -1 | filler | 2367 |  |
| 148 | STEP 3 | §2 | 'in the 1st floor lobby' -> 'in 1st floor lobby' | -1 | drop non-protected article | 2366 |  |
| 149 | STEP 3 | §2 | 'need a guardian present' -> 'need guardian present' | -1 | drop non-protected article | 2365 |  |
| 150 | STEP 3 | §2 | 'even if they aren't residents.' -> 'even if not residents.' | -1 | filler | 2364 |  |
| 151 | STEP 3 | §2 | 'umbrella with canopy diameter >1 m. It needs a ¥20 deposit.' -> 'umbrella with canopy diameter >1 m; it needs ¥20 deposit.' | -1 | merge (R2 referent same clause) + article | 2363 |  |
| 152 | STEP 3 | §2 | 'means only a long-handled' -> 'means only long-handled' | -1 | drop non-protected article | 2362 |  |
| 153 | STEP 3 | §2 | 'with a disability certificate' -> 'with disability certificate' | -1 | drop non-protected article | 2361 |  |
| 154 | STEP 3 | §2 | 'deducted from the deposit' -> 'deducted from deposit' | -1 | drop non-protected article | 2360 |  |
| 155 | STEP 3 | §2 | 'may be given a free waterproof' -> 'may be given free waterproof' | -1 | drop non-protected article | 2359 |  |
| 156 | STEP 3 | §2 | 'e.g. as a cane,' -> 'e.g. as cane,' | -1 | drop non-protected article | 2358 |  |
| 157 | STEP 3 | §2 | 'at the center's 1st floor' -> 'at center's 1st floor' | -1 | drop non-protected article | 2357 |  |
| 158 | STEP 3 | §3 | 'in the back room' -> 'in back room' | -1 | drop non-protected article | 2356 |  |
| 159 | STEP 3 | §3 | 'If we must move a course:' -> 'We must move a course:' | -1 | filler 'If' | 2355 |  |
| 160 | STEP 3 | §3 | 'offer 10% off the next course' -> 'offer 10% off next course' | -1 | drop non-protected article | 2354 |  |
| 161 | STEP 3 | §3 | 'plus a free rolling pin' -> 'plus free rolling pin' | -1 | drop non-protected article | 2353 |  |
| 162 | STEP 3 | §3 | 'accompanied by an adult' -> 'accompanied by adult' | -1 | drop non-protected article | 2352 |  |
| 163 | STEP 3 | §3 | 'about the private room' -> 'about private room' | -1 | drop non-protected article | 2351 |  |
| 164 | STEP 3 | §3 | 'gas smell in the kitchen' -> 'gas smell in kitchen' | -1 | drop non-protected article | 2350 |  |
| 165 | STEP 3 | §4 | 'Email assistant for the Lighthouse Museum' -> 'Email assistant for Lighthouse Museum' | -1 | drop non-protected article | 2349 |  |
| 166 | STEP 3 | §4 | 'night visits to the lighthouse gallery' -> 'night visits to lighthouse gallery' | -1 | drop non-protected article | 2348 |  |
| 167 | STEP 3 | §4 | 'sell tickets at the ticket desk' -> 'sell tickets at ticket desk' | -1 | drop non-protected article | 2347 |  |
| 168 | STEP 3 | §4 | '40% of the amount paid' -> '40% of amount paid' | -1 | drop non-protected article | 2346 |  |
| 169 | STEP 3 | §4 | 'onto the gallery' -> 'onto gallery' | -1 | drop non-protected article | 2345 |  |
| 170 | STEP 3 | §4 | 'stay in the cloakroom' -> 'stay in cloakroom' | -1 | drop non-protected article | 2344 |  |
| 171 | STEP 3 | §4 | 'with a 10% discount code when the complaint is about a tour delay' -> 'with 10% discount code when complaint is about tour delay' | -3 | drop non-protected articles | 2341 |  |
| 172 | STEP 3 | §4 | 'Items left in the cloakroom' -> 'Items left in cloakroom' | -1 | drop non-protected article | 2340 |  |
| 173 | STEP 3 | §4 | 'The museum doesn't ship them.' -> 'Museum doesn't ship them.' | -1 | drop non-protected article | 2339 |  |
| 174 | STEP 3 | §4 | 'about the history of shipwrecks off the cape' -> 'about history of shipwrecks off the cape' | -1 | drop non-protected article | 2338 |  |
| 175 | STEP 3 | §4 | 'people on the gallery at once' -> 'people on gallery at once' | -1 | drop non-protected article | 2337 |  |
| 176 | STEP 3 | §4 | 'fire in the museum' -> 'fire in museum' | -1 | drop non-protected article | 2336 |  |
| 177 | STEP 3 | §4 | 'down the stairs' -> 'down stairs' | -1 | drop non-protected article | 2335 |  |
| 178 | STEP 3 | §4 | 'fainted on the lighthouse stairs' -> 'fainted on lighthouse stairs' | -1 | drop non-protected article | 2334 |  |
| 179 | STEP 3 | §1 | 'may tell the customer it was' -> 'may tell customer it was' | -1 | drop non-protected article | 2333 |  |
| 180 | STEP 3 | §3 | 'may tell the customer it was' -> 'may tell customer it was' | -1 | drop non-protected article | 2332 |  |
| 181 | STEP 3 | §4 | 'may tell the customer it was' -> 'may tell customer it was' | -1 | drop non-protected article | 2331 |  |
| 182 | STEP 3 | §2 | 'Service desk closed Sundays, but during an orange rainstorm warning it opens Sunday 9:00–12:00.' -> 'Service desk closed Sundays; during orange rainstorm warning it opens Sunday 9:00–12:00.' | -2 | filler/article | 2329 |  |
| 183 | STEP 3 | §2 | 'but applications are accepted only at' -> 'but applications accepted only at' | -1 | filler 'are' | 2328 |  |
| 184 | STEP 3 | §3 | 'Dinners have their own limit:' -> 'Dinners, own limit:' | -1 | filler | 2327 |  |
| 185 | STEP 3 | §3 | 'Don't ask the customer to write to her.' -> 'Don't ask customer to write to her.' | -1 | drop non-protected article | 2326 |  |
| 186 | STEP 3 | §4 | 'never with the director's name' -> 'never with director's name' | -1 | drop non-protected article | 2325 |  |
| 187 | STEP 3 | §4 | 'Other days, apply the normal limit.' -> 'Other days, apply normal limit.' | -1 | drop non-protected article | 2324 |  |
| 188 | STEP 3 | §1 | 'when rain is forecast for their class day' -> 'when rain forecast for their class day' | -1 | filler 'is' | 2323 |  |
| 189 | STEP 3 | §1 | 'and is still in the workshop:' -> 'and still in workshop:' | -2 | filler 'is'/article | 2321 |  |
| 190 | STEP 3 | §2 | 'may borrow a large umbrella without deposit' -> 'may borrow large umbrella without deposit' | -1 | drop non-protected article | 2320 |  |
| 191 | STEP 3 | §3 | 'Customer cancels a course' -> 'Customer cancels course' | -1 | drop non-protected article | 2319 |  |
| 192 | STEP 3 | §3 | 'Customer cancels a dinner' -> 'Customer cancels dinner' | -1 | drop non-protected article | 2318 |  |
| 193 | STEP 3 | §3 | 'Customer wants a booking moved' -> 'Customer wants booking moved' | -1 | drop non-protected article | 2317 |  |
| 194 | STEP 3 | §3 | '; but may book the room yourself' -> '; may book the room yourself' | -1 | filler 'but' | 2316 |  |
| 195 | STEP 3 | §4 | 'Group cancels a tour' -> 'Group cancels tour' | -1 | drop non-protected article | 2315 |  |
| 196 | STEP 3 | §4 | 'Museum cancels a tour' -> 'Museum cancels tour' | -1 | drop non-protected article | 2314 |  |
| 197 | STEP 3 | §1 | 'Second move costs $15 and' -> 'Second move $15 and' | -1 | filler verb | 2313 |  |
| 198 | STEP 3 | §2 | 'works in the community' -> 'works in community' | -1 | drop non-protected article | 2312 |  |
| 199 | STEP 3 | §3 | 'After a course may send' -> 'After course may send' | -1 | drop non-protected article | 2311 |  |
| 200 | STEP 3 | §4 | 'Apology discount codes are valid' -> 'Apology discount codes valid' | -1 | filler 'are' | 2310 |  |
| 201 | STEP 3 | §2 | 'picked up by the mailboxes' -> 'picked up by mailboxes' | -1 | drop non-protected article | 2309 |  |
| 202 | STEP 3 | §2 | 'Email may be left blank.' -> 'Email may be omitted.' | -1 | shorter verb | 2308 |  |

STEP 3 cuts that I tried and did not keep (Δ ≥ 0, reverted): " per "→"/" at two places in §3 (+1, 0); "(May 1–14)"→"(5/1–14)" (0); "forward them to Marta yourself"→"forward them → Marta yourself" (0); "and costs 50 zł"→", costs 50 zł" (0); "and can't be combined with other discounts"→", not combinable with other discounts" (0).
The two ROUND 58 budget changes were applied first, and I wrote no other trial forms (details below).

## Lines checked and left unchanged (per section)
I checked every rule-bearing line against R1-R46 incl. R33b. These lines were left unchanged in STEP 2 because the terse line already passed:
- §1: 13 — identity lines Owen, Hazel, Bruno (3); "Class certificates must be signed by the head tutor"; "Priya may sign delivery slips"; "Never cc Lionel Strick …" (beyond R10); "Express" definition (only/never repairs); "Everyone else pays the standard $12 delivery"; "Bruno may approve moving a student …"; "Never give out any other lock code" (R4 'any', trial not written); "Staff don't post them"; "Customer must confirm custom kite designs at least 10 days before collection" (R35 'must' present); "Fridays 16:00: send Owen …" (R15 command present).
- §2: 9 — notice heading; "Lending starts Dec 20" (inclusive, no 'after'); opening hours; Sunday/orange-warning line; "Under-16s need a guardian present" (exclusive under, exact); "Other non-residents can't"; "Family members may return umbrellas"; "Form must include …" (R11 must include); "Ordinary umbrellas: no deposit" (R46 own clause); loan period/extra day; "Don't use umbrellas for anything but rain, e.g. …" (R40 imperative, R12 e.g.).
- §3: 12 — identity lines Marta, Giulia, Lorenzo (3); "Tommaso may sign delivery notes"; "Never cc Ettore Gallo … on any email about prices or suppliers"; "Evening courses: over-12s only" (R38 'only', exclusive >12 exact); Saturday-morning line; "Company invoice requests: forward them to Marta yourself. Don't ask the customer to write to her"; "Never give any other code"; "Staff don't ship them"; "No family member or colleague can do it for them"; gluten-free and complaint quotes (beyond R35/R28).
- §4: 14 — check/never reply from director's inbox; identity lines Marek, Anna, Kamil (3); "Paweł may sell tickets …"; "Never contact Ewa Lis (ex-guide) about schedules"; "Night visits: over-14s only"; "Larger groups: Anna approves"; "Large backpacks and tripods stay in the cloakroom"; "Never give any other code"; "The museum doesn't ship them"; "Closed Mondays except July and August"; "Always sign messages … never with the director's name"; "Building plan …" (beyond R40); "Apology discount codes …".

## STEP 3 cuts kept (summary; each one is in the TOKEN LOG)
threshold symbol "at least"→"≥" ×8 (−16); "/" for "per" ×9 (−9); drop "you" subject ×7 (−7); schedule "twice daily, A and B"→"daily A & B" ×3 (−5); non-protected articles ×54 (−57); original-script name 和平里社区服务中心 (−1); filler words ("for", "If", "is", "are", "but", "costs", "to help") ×12 (−13); R2-safe merge "…>1 m; it needs …" (−1); "Email may be left blank"→"Email may be omitted" (−1); ". Then " → "; then " merges where no emergency list was split (part of the filler counts). Total −111.
I did not cut any protected token: no "may"/"must"/"only"/"any"/"never", no trigger object, reflexive, asker, reporter, contact verb, R45 article ("the blue cage", "the loading door", "the courtyard door", "the shop entrance", "the courtyard gate code", "the flashlight cabinet code", "the access map", "the building plan", "the recipes", "the $20 materials fee", "the agency", "a tutor"/"an assistant cook"/"a guide", "a class"), and no quoted sentence (the articles inside the §1 quote are untouched).

## STEP 4 — post-encode diff (article, possessor, topic preposition, completeness qualifier, reflexive, modal, actor)
For each imperative, permission, prohibition, routing and trigger line: original → payload, and whether I fixed it (TOKEN LOG row) or kept it.
### §1
- confirm ≤8 seats: "you may confirm … on your own" → "may confirm ≤8 seats/group yourself; >8 seats/group: ask Hazel" — modal/reflexive fixed (rows 4-5).
- festival: "you may confirm up to 12 … yourself … only to class bookings" → "may confirm ≤12 seats/group yourself, class bookings only" — fixed (row 6).
- custom orders: "you may accept up to 3 … Owen must approve" → "may accept ≤3 kites/order yourself; >3 kites/order needs Owen's approval" — fixed (row 7); actor Owen kept.
- repairs: "you may accept a repair quoted at up to $60; above $60, ask Bruno" → "may accept quotes ≤$60; >$60, ask Bruno" — fixed (row 8).
- Priya: "may sign …, but she may never approve a refund or sign anything as the head tutor" → two clauses, each "she may never …" — fixed (row 2, R6). The article "the" before "head tutor" is not restored (role noun kept; no reader error).
- Lionel: "never copy … on any message about prices or refunds" → "Never cc … on any message about prices or refunds" — topic preposition fixed (row 3).
- Monday: "Never book a class on a Monday, except for school groups; even then, never during the spring festival" → "Never book a class on Mondays, except school groups; even then never during the spring festival" — fixed (row 9); verb and object present after STEP 5.
- confirmation: "must end with the sentence" → "must end:" — fixed (row 10).
- free delivery: "reserved for customers over 70, or for any customer who holds …" → "only customers >70; or only any customer with disability parking badge" — fixed (row 12).
- move: "If a customer wants to move …, you may move it once, free; second move $15, only Hazel may approve it" → "Customer wants class booking moved: may move it ≤1×, free. Second move $15 and only Hazel may approve it" — fixed (rows 13-14).
- materials fee: "Refund … only if the workshop itself cancels a class" → same, with "itself" — fixed (row 15).
- cancel: "If a customer cancels at least 72 hours before the class … refund nothing" → "Customer cancels class ≥72h before: refund class price, keep materials fee; later: refund nothing" — fixed (rows 16-17).
- attendance sheet: "If a student's own parent writes asking … you may send it to that parent" → "Student's own parent asks for that student's attendance sheet: may send it to that parent" — possessor "own", recipient and actor fixed (row 18). "students aged 16 or older may ask" → "Students ≥16 may request their own" (row 19).
- supplier: "never send them; forward the request to Hazel" → "never send them; forward request → Hazel" — fixed (row 20).
- couriers: "must leave them in the blue cage beside the loading door; students must never sign" → same, with "must" and "must never" — fixed (row 21).
- code: "You may give couriers the code for the blue cage; never give out a code for any other lock" → "May give couriers the blue cage code. Never give out any other lock code" — fixed (row 22); the prohibition is kept as R4 "any" (see (am)).
- kites left: "must be collected by their owners" → "their owners must collect within 30 days" — fixed (row 23).
- power lines: "Do not answer … yourself; forward them to Bruno, although you may tell the customer" → "don't answer them yourself; forward → Bruno; may tell customer it was passed on" — fixed (row 24).
- backup date: "You should suggest … to any group of more than 10" → "should: suggest backup date to any group >10 …" — fixed (row 25).
- craft knife: "If someone writes that a person has been cut … call … yourself, then tell the customer … they must keep … themselves" → "Someone writes a person was cut by craft knife and still in workshop: call first-aid … yourself, then tell the customer a first-aider is coming and they must keep firm pressure on the wound themselves" — fixed (row 26).
- Friday report: "send Owen a short report" → "send Owen short report of week's bookings, moves and refunds" — kept (command).
### §2
- cards from 12/15: 可以办理 → "Borrowing cards may be applied for from Dec 15 on" — fixed (rows 29-30), actorless (R43).
- 本小区居民均可申请 → "all estate residents may apply" (row 31); 凡在本社区工作的人…也可以申请 → "Anyone who works in community may apply even if not residents" (row 32).
- 必须本人亲自到服务台 → "Applicant must personally come to the service desk …" — fixed (row 33).
- 可以由家人代还 → "Family members may return umbrellas" — kept.
- 每户最多可申请2张 / 每张卡同时最多借1把 → "Each household may apply for ≤2 cards, ≤1 umbrella/card at a time" — fixed (row 34).
- 申请表可在…领取，但申请只在…受理 → "Application forms may be picked up by mailboxes …, but applications accepted only at center's 1st floor service desk" — fixed (rows 35-36).
- 必须填写…，电子邮箱可以不填 → "Form must include …. Email may be omitted" — fixed (row 37).
- 可借物品 → "Items that may be borrowed: ordinary umbrellas, plus raincoats for children ≤1.2 m" — fixed (rows 38, 43).
- 大伞仅指…超过1米…须交押金20元 → "means only long-handled umbrella with canopy diameter >1 m; it needs ¥20 deposit" — "only" kept; row 39.
- 年满70岁（含70岁）…或持有残疾证的任何居民…可免交押金 → "Residents ≥70, or any resident with disability certificate, may borrow large umbrella without deposit" — fixed (row 40).
- 须赔偿30元 → "must pay ¥30 compensation" — fixed (row 41); I added no actor.
- 可以获赠 → "may be given free waterproof umbrella sleeve" — fixed (row 42).
- 请勿… → "Don't use umbrellas for anything but rain, e.g. …" — kept.
- 请联系…周雅琴 → "Questions: contact volunteer coordinator 周雅琴, 021-5550-3186, weekdays 9:00–17:00" — fixed (row 45); the name is in the original's characters.
### §3
- Tommaso: "può firmare …, ma non può mai approvare un rimborso né firmare nulla come chef dei corsi" → two "he may never" clauses — fixed (row 47).
- courses ≤10 / dinners ≤4 → "may confirm ≤10 places/course yourself; >10 places, ask Giulia" / "may confirm ≤4 tables per evening; >4 tables, ask Marta" — fixed (rows 48-52).
- "Solo Marta può approvare … Giulia può approvare" → "Only Marta may approve refunds >€100. Giulia may approve menu changes" — fixed (row 52).
- cancellations: "rimborsi l'intero importo" → "refund in full"; dinner "rimborsi il 50%; … non rimborsi nulla" → "refund 50%; later: refund nothing" — fixed (rows 53-54).
- we move: "non addebiti nulla e offra" → "charge nothing, offer 10% off next course" — fixed (row 55).
- client move: "Se un cliente vuole spostare …, può spostarla una volta gratuitamente" → "Customer wants booking moved: may move it ≤1×, free; second move €15" — fixed (row 56).
- recipes: "può inviare lei stesso le ricette ai partecipanti" → "After course may send the recipes to participants yourself if useful" — fixed (row 58).
- allergies: "Non risponda da solo …; inoltri la domanda a Lorenzo, ma può comunque dire al cliente" → "Questions about allergies or intolerances: don't answer them yourself; forward → Lorenzo; may tell customer it was forwarded" — fixed (row 59).
- invoices: "le inoltri lei direttamente a Marta: non chieda al cliente di scriverle" → "forward them to Marta yourself. Don't ask customer to write to her" — kept.
- employer: "Se il datore di lavoro di un partecipante chiede …, può inviargliela" → "Participant's employer asks for that participant's course invoice: may send it to that employer" — fixed (row 60).
- list: "Può inviare l'elenco … all'agenzia …, e a nessun altro" → "May send a group's participant list only to the agency that booked the group" — fixed (row 61).
- private room: "Qualsiasi richiesta riguardante la sala privata … va inoltrata a Marta; può però prenotare lei stesso … fino a 8" → "Any request about private room (…): forward → Marta; may book the room yourself for groups ≤8" — fixed (row 62).
- couriers: "Faccia entrare i corrieri dalla porta del cortile, mai dall'ingresso del negozio" → "Let couriers in by the courtyard door, never the shop entrance" — fixed (row 63).
- code: "Può dare ai fornitori il codice del cancello …; non comunichi mai nessun altro codice" → "May give suppliers the courtyard gate code. Never give any other code" — fixed (row 64).
- aprons: "devono essere ritirati dai loro proprietari" → "their owners must collect within 2 weeks" — fixed (row 65).
- voucher: "si può cambiare solo se l'intestatario … lo chiede personalmente, per iscritto, dal proprio indirizzo" → "Gift voucher name may be changed only if the holder personally asks, in writing, from their own email" — fixed (row 66).
- school groups: "Il sabato non accetti …; … possono avere al massimo 20" → "Don't accept school groups on Saturdays; other days, school groups may have ≤20 participants" — fixed (row 67).
- gluten-free: "devono arrivare almeno 3 giorni prima; per i corsi bastano 24 ore" → "must arrive ≥3 days ahead for dinners, ≥24h for courses" — fixed (row 68).
- complaint reply: "deve cominciare con la frase" → "must start:" — fixed (row 69).
- gas: "Se qualcuno scrive che c'è odore di gas …, chiami lei stesso …, poi dica al cliente … che deve uscire …" → "Someone writes there's a gas smell in kitchen: call gas emergency 02 5550 1983 yourself, then tell the customer technicians are coming and they must leave the building immediately with everyone present" — fixed (row 70).
- summaries: "invii a Marta …; il riepilogo dei rimborsi va a Giulia" → "send Marta the weekly bookings summary. … send Giulia the refunds summary" — fixed (row 71).
### §4
- Paweł: "nigdy nie może zatwierdzać zwrotów ani podpisywać niczego jako główny przewodnik" → two "he may never" clauses — fixed (row 73).
- ticket limits "do 4 / do 10 sztuk na osobę" → "≤4/person, ≤10/person" — fixed (row 74).
- day tours "mogą rezerwować wszyscy" → "anyone may book" (row 75); "dzieci do lat 7" → "children up to age 7 free" — kept (age inclusivity left in the original's words).
- "Możesz samodzielnie potwierdzać … do 25" → "May confirm groups ≤25 yourself" (row 76); school groups "do 30 …, ale tylko od poniedziałku do czwartku; w pozostałe dni stosuj zwykły limit" → "may confirm ≤30 yourself, only Mon–Thu. Other days, apply normal limit" (row 77).
- ticket move: "Jeśli klient chce przełożyć …, możesz go przełożyć raz bezpłatnie; kolejne … zatwierdza Anna" → "Customer wants individual ticket rescheduled: may reschedule it ≤1×, free. Further reschedules: Anna approves" — fixed (rows 78-79).
- discounts: "Jeśli o zniżkę grupową poprosi biuro podróży, przekaż prośbę Markowi; jeśli … nauczyciel …, możesz sam przyznać 10%" → "Travel agency asks for group discount: forward request → Marek. School group's teacher asks for discount: may grant 10% yourself" — fixed (rows 80-83).
- date change: "Zmiana terminu … musi nastąpić co najmniej 5 dni wcześniej" → "Any group tour date change must be ≥5 days ahead and costs 50 zł" — fixed (row 84).
- cancellations: "zwróć całą wpłatę … zwróć 40%" → "Group cancels tour ≥7 days before: refund in full; later: refund 40% of amount paid"; "Museum cancels tour: refund in full, charge no change fee" — fixed (rows 85-88).
- gallery items: "można zabrać drobne rzeczy, takie jak …" → "Small items may be taken onto gallery (e.g. …)" — fixed (rows 89-90).
- postcard: "można dać" → "may be given" — fixed (row 91).
- complaints: "Jedyne, co możesz zrobić samodzielnie …; wszystkie inne sprawy … przekazuj Annie" → "Complaints: yourself, may only send …; Forward all other complaint matters → Anna" — fixed (rows 92-93).
- suppliers: "kieruj wyłącznie do bramy od strony parkingu, nigdy do wejścia głównego" → "Send suppliers only to the gate on the parking side, never the main entrance" — fixed (row 94).
- code: "Możesz podać przewodnikom kod …; nigdy nie podawaj żadnego innego kodu" → "May give guides the flashlight cabinet code. Never give any other code" — fixed (row 95).
- cloakroom: "muszą odebrać ich właściciele" → "their owners must collect within 14 days" — fixed (row 96).
- shipwrecks: "Nie odpowiadaj samodzielnie …; przekaż je Kamilowi, ale możesz napisać klientowi" → "Questions about history of shipwrecks off the cape: don't answer them yourself; forward → Kamil; may tell customer it was forwarded" — fixed (row 97).
- night confirmation "musi kończyć się zdaniem" → "must end:" — fixed (row 98).
- invoices "wysyłaj w ciągu 3 dni roboczych" → "Send company invoices within 3 working days of payment" — fixed (row 99).
- guide "może mieć … najwyżej 15 osób" → "A guide may have ≤15 people on gallery at once, so groups >15 go up in rounds" — fixed (rows 100-101).
- August "od 1 marca" → "from Mar 1 on" — fixed (row 102).
- directions: "Jeśli klient pyta o dojazd, możesz wysłać mu mapę; plan budynku wysyłaj tylko Annie i Kamilowi" → "Customer asks for directions: may send that customer the access map. Send the building plan only to Anna and Kamil" — fixed (row 103).
- faint: "Jeśli ktoś napisze …, sam zadzwoń …, a potem powiedz klientowi … że sam musi zostać przy tej osobie" → "Someone writes a visitor fainted on lighthouse stairs: call 58 555 0172 yourself, then tell the customer a rescuer is coming and they must personally stay with that person and not bring them down stairs" — fixed (row 104, R33b + R44).
- fire: "Jeśli ktoś napisze, że w muzeum jest pożar, dzwoń …" → "Someone writes there's a fire in museum: call 58 555 0199" — fixed (row 105).
- reports: "wyślij Markowi …; raport o skargach wysyłaj Annie" → "send Marek the weekly bookings and refunds report. … send Anna the complaints report" — fixed (row 106).

### ROUND 53 items, one by one
- R3 "may apply" actors: §2 "all estate residents may apply" (row 31), "Anyone who works in community may apply" (row 32), "Each household may apply for ≤2 cards" (row 34); §4 "anyone may book" (row 75). No other may-apply lines.
- R4 "any" on prohibition objects: §1 "Never give out any other lock code"; §3 "Never give any other code"; §4 "Never give any other code"; §1 "never send them" (stock figures); §1 "never cc … on any message". The trial form "a code for any other …" was NOT written (see (ad)).
- R6 never-list subjects: §1 "She may never approve refunds; she may never sign anything as head tutor" (row 2); §3 "He may never …; he may never …" (row 47); §4 the same (row 73); §1 "Students must never sign for them" (row 21).
- R8 completeness qualifiers: §3 "refund in full" (l'intero importo, row 53); §4 "refund in full" (całą wpłatę ×2, rows 86-87); §2 "only long-handled umbrella" (仅指); §3 "everyone present" (tutti i presenti); §4 "all other complaint matters" (wszystkie inne); §4 "weekly … report" (z całego tygodnia).
- R9 reflexive position: §1 "call … yourself", "keep … pressure … themselves"; §1/§3/§4 "don't answer them yourself"; §3 "send the recipes … yourself", "book the room yourself", "forward them to Marta yourself", "call … yourself"; §4 "may grant 10% yourself" (row 83), "Complaints: yourself, may only …", "call … yourself". In each, the reflexive is attached to its verb.

### ROUND 54 checks (a)-(h), line by line
- (a) R18 forward lines: §1 "forward request → Hazel" (row 20, +2); "forward → Bruno" (row 24); §3 "forward → Lorenzo" (row 59); "forward → Marta" (private room, row 62); "forward them to Marta yourself" (kept; the "→" cut was 0 so not kept; no "refer"); §4 "forward request → Marek" (row 81, +1); "Forward all other complaint matters → Anna" (row 93, 0); "forward → Kamil" (row 97). The payload has no "refer to" and no "send them to".
- (b) R19 recipients: "may send it to that parent"; "May give couriers …"; "may tell customer …" ×3; "may send the recipes to participants"; "may send it to that employer"; "May send a group's participant list only to the agency …"; "May give suppliers …"; "May give guides …"; "may send that customer the access map"; "may be given free … sleeve" (first-time borrowers); "School-group children may be given …". Every recipient is kept.
- (c) R20 no bare label from "may give/be given": rows 22, 42, 64, 91, 95; §2 deposit exemption row 40. The payload has no "X gets Y" line.
- (d) R14 type on limits: §1 festival "class bookings only"; §1 "Class bookings: …" vs "Custom kite orders: …" vs repairs; §3 courses vs dinners ("places/course" vs "tables per evening"); §4 "May confirm groups ≤25 yourself" vs "School groups: may confirm ≤30 yourself, only Mon–Thu". Each names its type.
- (e) R21 emergency lists: §1 "call … yourself, then tell the customer a first-aider is coming and they must keep firm pressure on the wound themselves"; §3 "… yourself, then tell the customer technicians are coming and they must leave the building immediately with everyone present"; §4 "… yourself, then tell the customer a rescuer is coming and they must personally stay with that person and not bring them down stairs". Each list is under one "tell" with no period, and the customer's own action is inside the list.
- (f) R7 count limits written "≤N": §1 ≤8 seats, ≤12 seats, ≤3 kites, ≤1× move; §2 ≤2 cards, ≤1 umbrella/card; §3 ≤10 places, ≤4 tables, ≤1× move, ≤8 (room groups), ≤20 participants; §4 ≤4/person, ≤10/person, ≤25, ≤30, ≤1×, ≤15 people per guide.
- (g) R11: §1 "should: suggest backup date …". The originals have no explicit "not mandatory / optional" next to a should-rule. 电子邮箱可以不填 is a permission and is written "Email may be omitted".
- (h) R22: removed "1st-floor" ×2 (rows 27, 36), "umbrella-lending point" (row 28), "clothes-drying pole" (row 44), "parking-side gate" (row 94), "flashlight-cabinet code" (row 95), "large-umbrella deposit" (row 40), "craft-knife cut" (row 26). Remaining hyphens are not place or object names, or are in the original ("first-aid", "first-aider", "fresh-pasta", "Saturday-morning", "night-visit", "School-group", "long-handled", "First-time", "Gluten-free", "ex-partner", "ex-guide", "Under-16s", "over-12s", "over-14s"). Two of these are object-ish and I left them as terse wrote them ("night-visit confirmation", "School-group children"); I flag them as uncertain.

### ROUND 55 checks (i)-(m)
- (i) Permission verbs, original vs "may" in the payload:
  - §1: 12 vs 12 — may confirm ×2, may accept ×2, may move, only Hazel may approve, Bruno may approve, may send, students may ask, may give, may tell, Priya may sign.
  - §2: 10 vs 10 — 可以办理 → may be applied for; 均可申请 → may apply; 也可以申请 → may apply; 可以由家人代还 → may return; 最多可申请 → may apply for; 可在…领取 → may be picked up; 可以不填 → may be omitted; 可借 → may be borrowed; 可免交 → may borrow … without deposit; 可以获赠 → may be given.
  - §3: 13 vs 13 — può confermare ×2, Solo Marta può approvare, Giulia può approvare, può spostarla, può inviare (ricette), può dire, può inviargliela, Può inviare (elenco), può prenotare, Può dare, si può cambiare, possono avere.
  - §4: 13 vs 13 — może sprzedawać, mogą rezerwować, możesz potwierdzać ×2, możesz przełożyć, możesz przyznać, można zabrać, można dać, możesz zrobić (only), możesz napisać, możesz podać, może mieć, możesz wysłać.
  - The prohibitions "nie może / non può mai / may never / nessun … può" are written as prohibitions.
- (j) R24 objects: §1 "Customer cancels class ≥72h before" (row 16, +2); §3 "Customer cancels course …", "Customer cancels dinner …", "We must move a course"; §4 "Group cancels tour …" (row 85, +2), "Museum cancels tour" (row 88, +2).
- (k) R25: "don't answer them yourself; forward → X" on one line ×3 (rows 24 +2, 59 +4, 97 +2). There is no "only that customer themselves" consent line. The requester line is (ac).
- (l) R26 pairs: §3 "charge nothing, offer 10% off next course" (row 55, 0); §4 "refund in full, charge no change fee" (row 87, +2); §1 "refund class price, keep materials fee" (kept).
- (m) R7 apply verb: §2 "Each household may apply for ≤2 cards" (row 34, +2). There are no other application limits.

### Threshold and count-limit inventory (original wording -> payload form)
- §1: up to 8 → ≤8 seats/group; more than 8 → >8 seats/group; up to 12 → ≤12 seats/group; up to 3 kites → ≤3 kites/order; more than 3 kites → >3 kites/order; up to $60 → ≤$60; above $60 → >$60; within 5 working days → within 5 working days; over 70 → >70; once → ≤1×; at least 72 hours → ≥72h; 16 or older → ≥16; within 30 days → within 30 days; more than 10 → >10; at least 10 days → ≥10 days; May 1-14 → May 1–14; before March 1 → before Mar 1.
- §2: 12月15日起 → from Dec 15 on; 12月20日起 → starts Dec 20; 7:30至19:00 → 7:30–19:00; 9:00至12:00 → 9:00–12:00; 未满16岁 → Under-16s; 最多2张 → ≤2 cards; 最多1把 → ≤1 umbrella/card; 1.2米以下 → ≤1.2 m (以下 inclusive by convention; uncertain); 超过1米 → >1 m; 年满70岁（含70岁）→ ≥70; 7天 / 超过7天每超1天 → 7 days / each extra day; 30元 → ¥30; 9:00至17:00 → 9:00–17:00.
- §3: fino a 10 → ≤10 places/course; più di 10 → >10 places; al massimo 4 → ≤4 tables per evening; si superano i 4 → >4 tables; superiori a 100 euro → >€100; almeno 48 ore ×2 → ≥48h; una volta → ≤1×; prima del 1° marzo → before Mar 1; più di 12 anni → over-12s; fino a 8 → ≤8; entro 2 settimane → within 2 weeks; al massimo 20 → ≤20 participants; almeno 3 giorni → ≥3 days; 24 ore → ≥24h ("bastano 24 ore").
- §4: do 4 / do 10 sztuk → ≤4/person, ≤10/person; powyżej 14 lat → over-14s; do lat 7 → up to age 7; do 25 → ≤25; do 30 → ≤30; raz → ≤1×; co najmniej 5 dni → ≥5 days; co najmniej 7 dni → ≥7 days; 40% → 40%; 10% ×2; w ciągu 14 dni → within 14 days; w ciągu 3 dni roboczych → within 3 working days; najwyżej 15 → ≤15; większe niż 15 → >15; od 1 marca → from Mar 1 on; 60 dni → 60 days.

### ROUND 56 checks (n)-(r)
- (n) R28: §1 "Every booking confirmation must end:" (row 10, +1); §3 "Every complaint reply must start:" (row 69, +1); §4 "Every night-visit confirmation must end:" (row 98, +1).
- (o) R29 over-limit clauses with the item named: §1 ">8 seats/group: ask Hazel"; ">3 kites/order needs Owen's approval"; ">$60, ask Bruno"; "a second move $15"; §3 ">10 places, ask Giulia" (row 49); ">4 tables, ask Marta" (row 51); "second move €15"; §4 "Further reschedules: Anna approves" (row 79, +1); "Larger groups: Anna approves"; "groups >15 go up in rounds"; §2 "Each extra day costs ¥1".
- (p) R30: §4 terse line "Complaints: you may only send an apology with a 10% discount code when the complaint is about a tour delay." = 25 o200k. The tested form "Complaints: yourself, you may only send …" = 27 (+2 ≤ 2), so I kept it (row 92). The final form after STEP 3 is "Complaints: yourself, may only send an apology with 10% discount code when complaint is about tour delay." "only" and "may" are kept.
- (q) R31: §2 "Anyone who works in community may apply" (row 32, 0). "Any" is kept. I did not write the "at all" form (measured: 7 vs 9 o200k; the budget change saves 2). §1 "any group >10" and §3 "Any request about …" are R39 items, not R31.
- (r) The per-R-item table is below.

### ROUND 57 checks (s)-(w)
- (s) R16/R6 never-line verbs are present after STEP 5: §1 "Never book a class on Mondays, except school groups; even then never during the spring festival" (row 9, +7); "She may never …; she may never …"; "Students must never sign for them"; §3/§4 "He may never …; he may never …"; "Never give (out) any other (lock) code" ×3; §3 "never the shop entrance"; §4 "never the main entrance", "never with director's name", "Never reply from the director's private inbox". STEP 5 undid none of them.
- (t) R32 "must" on third parties: §1 "Couriers delivering … must leave them in the blue cage …" (row 21, +3); "their owners must collect within 30 days" (row 23, +2); §2 "must pay ¥30 compensation" (row 41, +2); §3 "their owners must collect within 2 weeks" (row 65, +2); §4 "their owners must collect within 14 days" (row 96, +2). Also kept: "Class certificates must be signed by head tutor", "Customer must confirm custom kite designs …", "Form must include …", "Gluten-free menu requests must arrive …".
- (u) R21 single "tell <role> to": the originals have none. The nearest line is §3 "Faccia entrare i corrieri" → "Let couriers in by the courtyard door …" (R40 imperative, row 63, +2). It is the assistant's own action, so there is no "tell".
- (v) R26 single consequences: §3 "refund in full" (row 53, +1); §3 "refund 50%; later: refund nothing" (row 54, +2); §1 "later: refund nothing" (row 17, 0); §4 "refund in full; later: refund 40% of amount paid" (row 86, +2).
- (w) R3 heading qualifier / R25 in person: §2 本小区居民 → "all estate residents" (row 31); 必须本人亲自到服务台 → "Applicant must personally come to the service desk" (row 33, −1).

### ROUND 58 checks (x)-(ad)
- (x) R33 asker lines: §1 "Customer wants class booking moved: may move it ≤1×, free" (row 13, +7); "Student's own parent asks for that student's attendance sheet: may send it to that parent" (row 18, +7); "Supplier asks for stock figures: never send them" (terse already had the asker); §3 "Customer wants booking moved: may move it ≤1×, free; second move €15" (row 56, +7); "Participant's employer asks for that participant's course invoice: may send it to that employer" (row 60, +6); §4 "Customer wants individual ticket rescheduled: may reschedule it ≤1×, free" (row 78, +8); "Travel agency asks for group discount: forward request → Marek" (row 80, −1); "School group's teacher asks for discount: may grant 10% yourself" (row 82, 0); "Customer asks for directions: may send that customer the access map" (row 103, +4).
- (y) R33b reporting triggers: §1 "Someone writes a person was cut by craft knife …" (row 26, +2); §3 "Someone writes there's a gas smell in kitchen …" (row 70, +1); §4 "Someone writes a visitor fainted on lighthouse stairs …" (row 104, +1); "Someone writes there's a fire in museum …" (row 105, +4).
- (z) R34 "only if" with the verb first: §1 "Refund the $20 materials fee only if the workshop itself cancels a class" (row 15, +1 for "itself"). §3 "Gift voucher name may be changed only if …" follows the original's actorless passive "si può cambiare" (R43 takes precedence over adding an actor), so it is not written as an imperative.
- (aa) R35 timing "must": §3 "Gluten-free menu requests must arrive ≥3 days ahead for dinners, ≥24h for courses" (row 68, +5); §4 "Any group tour date change must be ≥5 days ahead …" (row 84, +2); §1 "Customer must confirm custom kite designs ≥10 days before collection" (kept).
- (ab) R36 inclusive start dates, both forms measured on the line:
  - §2 "Borrowing cards issued from Dec 15 on." = 10 vs "(a) … after Dec 15 (12月15日起)." = 14, so I kept (b) "from Dec 15 on" (row 30, +1).
  - §4 "August bookings accepted from Mar 1 on." = 9 vs "(a) … after Mar 1 (od 1 marca)." = 13, so I kept (b) (row 102, +1).
  - §2 12月20日起 "Lending starts Dec 20" was kept as is: "starts <date>" is inclusive and has no "after".
- (ac) R25 requester: §3 "only if the holder personally asks, in writing, from their own email" (row 66, +2 with R43).
- (ad) R4 article trial: ENDED. I did not write the trial form and logged no trial measurements.
- Budget changes: R13 "(unnamed)" was not added. No line this round needs an approver mark, so it saved 0 here. R31 "at all" was not written: measured saving 2 o200k on §2 "Anyone who works …" (9 → 7).

### ROUND 59 check (ae) — R37 OR-alternatives
- §1 "customers over 70, or for any customer who holds a disability parking badge" → "only customers >70; or only any customer with disability parking badge" (row 12, +4 together with R38; the noun "customer" is repeated).
- §2 "年满70岁的居民，或持有残疾证的任何居民" → "Residents ≥70, or any resident with disability certificate" (terse already repeated "resident"; 0).
- There are no other "or" eligibility lines.

### ROUND 60 checks (af)-(ai)
- (af) R38 "only": §1 free delivery "only … ; or only any customer …" (row 12, +4); §1 "class bookings only" (festival); "custom kites only" (Express); "only Hazel may approve it"; "only if the workshop itself"; §2 "means only long-handled umbrella" (仅指); "applications accepted only at center's 1st floor service desk" (只在); §3 "Evening courses: over-12s only" (riservati solo); "Only Marta may approve"; "only to the agency that booked the group" (e a nessun altro); "only if the holder personally asks"; §4 "Night visits: over-14s only" (tylko); "only Mon–Thu" (tylko); "may only send an apology …" (jedyne); "Send suppliers only to the gate …" (wyłącznie); "Send the building plan only to Anna and Kamil" (tylko).
- (ag) R39 every-instance subjects: §4 "Any group tour date change must be ≥5 days ahead" (row 84); §3 "Any request about private room …" (row 62); §1 "any group >10" (row 25); §1 "Every booking confirmation must end"; §3 "Every complaint reply must start"; §4 "Every night-visit confirmation must end"; §1 "Each class place includes …"; §3 "Each course includes …".
- (ah) R40 imperative / request forms: §2 请勿… → "Don't use umbrellas …"; 请联系 → "contact …" (R42); §3 "Faccia entrare" → "Let couriers in …" (row 63, +2); "non accetti" → "Don't accept …" (row 67, +3); "invii a Marta" → "send Marta …" (row 71); §4 "stosuj zwykły limit" → "apply normal limit" (row 77); "wysyłaj … faktury" → "Send company invoices …" (row 99, −1); "plan budynku wysyłaj tylko" → "Send the building plan only to …" (row 103); "wyślij Markowi" → "send Marek …" (row 106). Each keeps an imperative verb.
- (ai) R41 own-possessor recipient: §1 "Student's own parent asks …: may send it to that parent" (row 18, +7 with R33). No other own-possessor recipient lines ("their own email" in §3 is the requester's own address, kept).

### ROUND 61 checks (aj)-(ao)
- (aj) R42 contact verb: §2 "请联系社区服务中心志愿者协调员周雅琴" → "Questions: contact volunteer coordinator 周雅琴, 021-5550-3186, weekdays 9:00–17:00" (row 45, 0; the name went from Zhou Yaqin to 周雅琴 in the same row). There are no other contact requests.
- (ak) R43 actorless passive permissions: §2 可以办理借用卡 → "Borrowing cards may be applied for …" (row 29, +3); 可在…领取 → "Application forms may be picked up …" (row 35, +3); 可借 → "Items that may be borrowed" (row 43, +1); 电子邮箱可以不填 → "Email may be omitted" (row 37); §3 si può cambiare → "Gift voucher name may be changed only if …" (row 66, +2); §4 można zabrać → "Small items may be taken onto gallery" (row 90, +2); można dać → "School-group children may be given …" (row 91, +1). I invented no actor.
- (al) R44 reflexive on a duty: §2 必须本人亲自到服务台 → "Applicant must personally come …" (row 33, −1); §4 "sam musi zostać przy tej osobie" → "they must personally stay with that person" (row 104, +1, filed under R33b); §1 "keep firm pressure on the wound themselves" (kept); §3 "chiami lei stesso" → "call … yourself" (kept); §4 "sam zadzwoń" → "call … yourself" (kept).
- (am) R45 articles: role descriptors §1 "Priya Lal: a tutor" (row 1, +1); §3 "Tommaso Riva: an assistant cook" (row 46, +1); §4 "Paweł Nowicki: a guide" (row 72, +1). Unique objects in action rules: §3 "send the recipes" (row 58, +1); kept from terse: "the blue cage beside the loading door", "the $20 materials fee", "the courtyard door, never the shop entrance", "the courtyard gate code", "the agency that booked the group", "the room", "the gate on the parking side, never the main entrance", "the flashlight cabinet code", "the access map", "the building plan", "the service desk", "the customer" (emergency lists), "the wound", "the building". Indefinite prohibition objects: §1 "Never book a class on Mondays" (row 9). §1 original "never give out a code for any other lock": I kept R4's "any other lock code" form (R4 ROUND 59 says keep the terse form and don't write "a code for any other …"). Uncertain: R45 (3) might want "a code for any other lock" here.
- (an) R46 blanket negations, each in its own clause with full scope: §2 普通雨伞不收押金 → "Ordinary umbrellas: no deposit."; 其他非居民不能办理 → "Other non-residents can't."; §3 "nessun familiare o collega può farlo al suo posto" → "No family member or colleague can do it for them."; "il personale non li spedisce" → "Staff don't ship them."; §1 "Staff don't post them."; §4 "muzeum ich nie wysyła" → "Museum doesn't ship them."; "nie łączą się z innymi zniżkami" → "can't be combined with other discounts". None is attached to a preceding group (cost 0; no "at all" needed).
- (ao) R1 ROUND 61 "A, plus B for X": §1 "frame kit, sail cloth, plus free line reel for members who joined before Mar 1" (row 11, 0); §2 "ordinary umbrellas, plus raincoats for children ≤1.2 m" (row 38, −1 with R7); §3 "apron, recipe book, plus free rolling pin for those enrolled before Mar 1" (row 57, 0).

## Per-R-item token cost table (sum of TOKEN LOG rows by primary R-item; STEP 3 by cut kind)
| R-item / cut kind | rows | Σ o200k |
|---|---|---|
| R1 | 3 | -1 |
| R2 | 0 | +0 |
| R3 | 0 | +0 |
| R4 | 0 | +0 |
| R5 | 0 | +0 |
| R6 | 3 | +9 |
| R7 | 6 | -7 |
| R8 | 0 | +0 |
| R9 | 1 | +2 |
| R10 | 1 | +1 |
| R11 | 1 | +2 |
| R12 | 1 | +3 |
| R13 | 0 | +0 |
| R14 | 0 | +0 |
| R15 | 2 | +4 |
| R16 | 1 | +7 |
| R17 | 0 | +0 |
| R18 | 4 | +4 |
| R19 | 0 | +0 |
| R20 | 5 | +1 |
| R21 | 0 | +0 |
| R22 | 5 | +0 |
| R23 | 20 | +21 |
| R24 | 3 | +6 |
| R25 | 3 | +8 |
| R26 | 6 | +7 |
| R27 | 0 | +0 |
| R28 | 3 | +3 |
| R29 | 3 | -4 |
| R30 | 1 | +2 |
| R31 | 1 | +0 |
| R32 | 5 | +11 |
| R33 | 8 | +38 |
| R33b | 4 | +8 |
| R34 | 1 | +1 |
| R35 | 2 | +7 |
| R36 | 2 | +2 |
| R37 | 0 | +0 |
| R38 | 1 | +4 |
| R39 | 0 | +0 |
| R40 | 3 | +4 |
| R41 | 0 | +0 |
| R42 | 1 | +0 |
| R43 | 1 | +2 |
| R44 | 1 | -1 |
| R45 | 4 | +4 |
| R46 | 0 | +0 |
| **STEP 2 total** | 106 | **+148** |
| STEP 3: threshold symbol | 8 | -16 |
| STEP 3: '/' for per | 9 | -9 |
| STEP 3: drop 'you' subject | 7 | -7 |
| STEP 3: schedule '&'/filler | 3 | -5 |
| STEP 3: drop non-protected article | 52 | -52 |
| STEP 3: filler 'for' | 1 | -1 |
| STEP 3: drop non-protected articles | 2 | -5 |
| STEP 3: original-script name | 1 | -1 |
| STEP 3: filler | 3 | -3 |
| STEP 3: merge (R2 referent same clause) + article | 1 | -1 |
| STEP 3: filler 'If' | 1 | -1 |
| STEP 3: filler/article | 1 | -2 |
| STEP 3: filler 'are' | 2 | -2 |
| STEP 3: filler 'is' | 1 | -1 |
| STEP 3: filler 'is'/article | 1 | -2 |
| STEP 3: filler 'but' | 1 | -1 |
| STEP 3: filler verb | 1 | -1 |
| STEP 3: shorter verb | 1 | -1 |
| **STEP 3 total** | 96 | **-111** |

The ROUND 58 budget changes were kept: R13 "(unnamed)" was not added (0 saved; no candidate line this round) and R31 "at all" was not written (2 saved, measured). I did not write the R4 article trial.

## STEP 5 — count (tok.py output)
```
$ python3 /workspace/jordan-context/ailang/machine/tools2/tok.py /workspace/jordan-context/ailang/machine/round61 payload_mnc30x.txt baselines/a_terse.txt
originals.txt {'o200k_base': [3550, 0.0], 'cl100k_base': [4111, 0.0]} {'1': 807, '2': 501, '3': 993, '4': 1249}
payload_mnc30x.txt {'o200k_base': [2308, 35.0], 'cl100k_base': [2368, 42.4]} {'1': 638, '2': 362, '3': 614, '4': 694}
baselines/a_terse.txt {'o200k_base': [2271, 36.0], 'cl100k_base': [2328, 43.4]} {'1': 617, '2': 376, '3': 597, '4': 681}
```
- STEP 5 undo: I re-checked every STEP 2 edit for whether a careful reader of the terse line could act wrongly, or whether an R-item literally requires the edit. I trialled undoing four R23 "may" restorations in §2/§4 (cards from 12/15, application forms, "Email optional", "Small items allowed"), which would save about 11 o200k. I rejected the undo because R23 / check (i) explicitly require "may" on every original permission line, so they are R-item-required. The payload would still miss the target by about 50 even with them undone. All other edits are protected by the ROUND 57-61 no-undo clauses. Further STEP 3 cuts after the recount: "picked up by the mailboxes" → "by mailboxes" and "may be left blank" → "may be omitted" (in the log). No further no-risk cut saved a token.
- Result: **2308 > 2247, target missed by 61 o200k. STOPPED as the rules require.** The overrun pays for the restorations in the per-R-item table above (mainly R33 +38, R23 +21, R32 +11, R6 +9, R25 +8, R33b +8, R16 +7, R26 +7, R35 +7).

## Per-section payload vs terse (information only)
| § | payload | terse | Δ |
|---|---|---|---|
| §1 | 638 | 617 | +21 |
| §2 | 362 | 376 | −14 |
| §3 | 614 | 597 | +17 |
| §4 | 694 | 681 | +13 |
| total | 2308 | 2271 | +37 |

## Payload vs target
2308 vs target 2247 (= round(0.85 × MNC30 2643)): **NOT MET, +61**. 12.7% below MNC30 (needs ≥15%).

## Uncertain points
1. §2 "1.2米以下" written "≤1.2 m": inclusive by the 以下 convention, but this is a height, not a count; the original words are not added beside it.
2. §1 "never give out a code for any other lock": kept as R4 "any other lock code" (R4 ROUND 59). R45 (3) could be read as wanting "a code for any other lock".
3. §4 "dzieci do lat 7": kept as terse "children up to age 7 free" (age inclusivity left in words, no symbol).
4. Names: §2 周雅琴 and 和平里社区服务中心 are in the original's script. §4 "Lighthouse Museum "Szary Cypel"" stays in terse's translated form (the original is "Muzeum Latarni Morskiej „Szary Cypel”", +6 o200k). It is not a rule line, so I did not change it.
5. Some STEP 2 rows combine two R-items on one line, filed under the primary item: e.g. row 104 R33b + R44, row 12 R38 + R7 + R37, row 40 R23 + R7 + R22, rows 47/49 R29 + R7. The per-R-item table follows the primary item.
6. Hyphenated "night-visit confirmation" and "School-group children" stay as terse wrote them (R22 is read as place/object names only).
