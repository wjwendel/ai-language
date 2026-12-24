# NOTE-mnc31x — round 73, MNC31x-R73 encoder

## Files opened
- /workspace/jordan-context/ailang/machine/round73/dispatch/enc_mnc31x.txt (task)
- /workspace/jordan-context/ailang/machine/round73/MNC31x-R73-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round73/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round73/baselines/a_terse.txt (TERSE)
- /workspace/jordan-context/ailang/machine/tools2/tok.py (run for the required tok.py output)
- Written: payload_mnc31x.txt, NOTE-mnc31x.md. Working diff in /workspace/r73x_work/diff.txt.
- NOT opened: questions.json, any *_sealed folder, payload_mnc31.txt, NOTE-mnc31.md, other rounds' files.
- Language note: the dispatch header names §2 Japanese / §3 Dutch / §4 Swedish, but originals.txt is §1 English, §2 Simplified Chinese, §3 German, §4 Turkish. Encoded against the actual originals.

## Counts (tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3577 (§1 786, §2 559, §3 980, §4 1252) |
| baselines/a_terse.txt | 2394 (§1 613, §2 440, §3 614, §4 727) |
| payload_mnc31x.txt | 2586 (§1 667, §2 465, §3 669, §4 785) |

- Target: round(0.85 × 3079) = 2617. Payload 2586 ≤ 2617: **MET**, margin 31.
- Payload vs MNC31: 2586 / 3079 = 84.0% (16.0% below MNC31).
- Payload vs terse (information only): +192 (+8.0%).
- terse vs MNC31: 2394 / 3079 = 77.8%, i.e. 22.2% below → terse is NOT within ~18% of MNC31, so the R79(4) conditional compaction trigger is not met; moot anyway because the target is met. Net STEP 3 savings: 0 (no STEP 3 cut kept; payload = terse + STEP 2 restorations).

## Method
- STEP 1: payload = copy of a_terse.txt.
- STEP 2: every rule-bearing original line checked against R1–R79 (incl. R33b); shortest fix applied where terse failed. An intermediate draft that re-expanded lines toward the original measured 2988 (> 2617); it was discarded and rebuilt from terse with minimal restorations (the draft is not in the payload).
- STEP 3: the two ROUND 58 budget changes applied first: R13 "(unnamed)" not added (0 — terse has none); R31 "at all" not written (0). No other cuts kept: after STEP 2 the payload was 2586 ≤ 2617, and further cuts on non-safety prose were unnecessary. R4 article trial not written.
- STEP 5: count 2586 ≤ 2617, no undo.

## TOKEN LOG
Deltas are o200k measured per terse line before → after (line delta), listed per edit in order; running total = payload running count from 2394. Where several edits share a line, the line delta is split by edit; the split is approximate (±1) but each line's delta is exact.

| # | § | before → after | Δ | R-item | wrong reading of terse | running |
|---|---|---|---|---|---|---|
| 1 | §1 | "Email assistant, Hartwell" → "You are the email assistant, Hartwell" | +3 | R76 | role read as indefinite | 2397 |
| 2 | §1 | "Every Tue 14:00 send condition report" → "Send the condition report to workshop office every Tuesday 14:00" | +1 | R73/R76/R56 | "Tue" read as one Tuesday; report indefinite | 2398 |
| 3 | §1 | "Standard inquiries answered" → "Standard inquiries are answered" | +1 | R78 | bare participle read as "must be answered" | 2399 |
| 4 | §1 | "bookings yourself" → "bookings on your own" | +1 | R44 R63 (keep original self marker "on your own") | self marker changed | 2400 |
| 5 | §1 | "up to 4 clocks" → "≤4 clocks"; "up to 2/day" → "≤2/day" | −2 | R7 | count-limit form | 2398 |
| 6 | §1 | "Tower-chime inspections: own limit 2/day" → "Tower-chime inspections have their own limit of 2/day" | +3 | R79(1) | "own limit" → "your own limit" | 2401 |
| 7 | §1 | "more same day" → ">2 tower-chime inspections same day" | +3 | R29/R49 | "more" applied to clock-service bookings | 2404 |
| 8 | §1 | "reserved for parish councils" → "reserved only for parish councils" | +1 | R38 | exclusivity lost | 2405 |
| 9 | §1 | "= workshop manager, not office clerk" / "= office clerk" → "= the workshop manager, not the office clerk" / "= the office clerk" | +3 | R13 | role identity articles | 2408 |
| 10 | §1 | "never approve a booking or sign anything as workshop manager" → "but may never approve a booking; Owen Price may never sign anything as the workshop manager" | +7 | R6/R45 | one subject, two verbs; actor moved | 2415 |
| 11 | §1 | "on condition report" → "on the condition report" | +1 | R76 | indefinite report | 2416 |
| 12 | §1 | "booking: may move once" → "booking: you may move once" | +1 | R65 | customer read as the one who may move | 2417 |
| 13 | §1 | "Progress photo may be sent once a week." → "A progress photo may be sent once a week; no actor named." | +4 | R51/R58 | actor ("you"/"customer") invented | 2421 |
| 14 | §1 | "Tower-chime inspection change: ≥5 days before inspection." → "Any change to a tower-chime inspection must be made ≥5 days before inspection." | +7 | R35/R39/R57 | deadline read as condition of free move / attached to booking | 2428 |
| 15 | §1 | "Don't send restoration quote" → "Don't send a restoration quote" | +1 | R45 | definite "the quote" | 2429 |
| 16 | §1 | "Never promise express restoration unless … confirmed free bench" → "Never promise an express restoration unless … confirmed a free bench" | +2 | R45/R58 | articles | 2431 |
| 17 | §1 | "condition-report copy: may send" → "condition report copy: you may send" | +1 | R65/R22 | insurer read as allowed to send itself | 2432 |
| 18 | §1 | "Forward any tower-access request to Clara Bennett" → "Forward any request about tower access → Clara Bennett" | +1 | R10/R18 | "tower-access request" narrower than "request about tower access" | 2433 |
| 19 | §1 | "clock location, contact number" → "clock location, a contact number" | +1 | R79(2) | "the contact number" | 2434 |
| 20 | §1 | "give couriers yard-gate code" → "give couriers the yard-gate code" | +1 | R5/R45 | "a code" | 2435 |
| 21 | §1 | "never give code for any other door, alarm or safe" → "never give out a code for any other door, any alarm or any safe" | +4 | R50/R52 | "the alarm or the safe" | 2439 |
| 22 | §1 | "Never book tower visit" → "Never book a tower visit" | +1 | R45 | article | 2440 |
| 23 | §1 | "call emergency line … yourself" → "must call emergency line … yourself" | +1 | R59 | emergency duty softened | 2441 |
| 24 | §1 | "tell customer technician on the way" → "tell customer a technician is on the way" | +2 | R79(2) | "the technician" | 2443 |
| 25 | §1 | "collection: owners must collect" → "collection must be collected by their owners" | +2 | R59/R3 | label; "their" lost | 2445 |
| 26 | §1 | "Clients 70+" → "Clients ≥70" | 0 | R7 | inclusive marker | 2445 |
| 27 | §1 | "households of only people 75+" → "households whose members are all ≥75" | 0 | R70 | all-member scope | 2445 |
| 28 | §1 | "up to 3/client" → "≤3/client" | −1 | R7 | count limit | 2444 |
| 29 | §1 | "New clients may get one free condition leaflet." → "New clients may be given one free condition leaflet; no actor named." | +4 | R51/R43 | assistant/new clients as actor | 2448 |
| 30 | §1 | "forward to Clara Bennett" → "forward request → Clara Bennett" | +2 | R18 | refer client | 2450 |
| 31 | §1 | "Suggest backup collection date" → "should: suggest backup collection date" | +1 | R11 | recommendation read as duty | 2451 |
| 32 | §1 | "Saturdays: confirm only clock-service bookings." → "Confirm only clock-service bookings on Saturdays." | −2 | R56 | label read as description | 2449 |
| 33 | §2 | "Notice: Qingyuanli residential community — …" → "关于清源里小区庭院雨水蓄水池清洗及花园水龙头停水的通知" | +4 | STEP 3 original-script only where original writes it; title verbatim | — | 2453 |
| 34 | §2 | "residents prepare water storage" → "please prepare water storage" | 0 | R71 | request lost | 2453 |
| 35 | §2 | "During cutoff: close taps" → "please close taps" | +1 | R71 | polite request → command | 2454 |
| 36 | §2 | "no washing clothes or cars" → "don't wash clothes or cars" | +1 | R16/R40 | description | 2455 |
| 37 | §2 | "may collect 2 buckets" / "max 2/household" → "≤2 buckets" / "≤2/household" | −1 | R7 | count limit | 2454 |
| 38 | §2 | "Households where all members ≥70" → "Households whose members are all ≥70" | +1 | R70 | "all ≥70 households" ambiguity | 2455 |
| 39 | §2 | "From 5 Jan may apply" → "From 5 Jan on, it is allowed to apply …; no actor named" | +7 | R36/R51 | "after 5 Jan" exclusive; actor invented (alt "from 5 Jan on, it is allowed to apply" without tag fails R51) | 2462 |
| 40 | §2 | "building no., contact phone" → "a contact phone" | +1 | R79(2) | "the contact phone" | 2463 |
| 41 | §2 | "ID number not needed. Max 2 inspections/household." → "ID number: not required. Each household may apply for ≤2 inspections." | +3 | R61/R7 (m) | "no ID number" = do not include; bare limit | 2466 |
| 42 | §2 | "order by lottery" → "order is decided by lottery" | +2 | R60 | imperative read | 2468 |
| 43 | §2 | "households where all members ≥65 get half off" → "households whose members are all ≥65 may get half off" | +2 | R70/R23 | permission lost | 2470 |
| 44 | §2 | "Questions/complaints re cutoff arrangements: property supervisor Zhou Min" → "… about cutoff arrangements: please contact property supervisor 周敏" | +2 | R10/R42/R71; names as original | verbless contact | 2472 |
| 45 | §2 | "Inquiry counter:" → "Inquiries:" | 0 | R67 label kept | — | 2472 |
| 46 | §2 | "watch for them" → "please watch for them" | +1 | R71 | — | 2473 |
| 47 | §3 | "Email assistant, Atelier" → "You are the email assistant, Atelier" | +3 | R76 | | 2476 |
| 48 | §3 | "Every Thu 11:00 send condition report" → "Send the condition report … every Thursday 11:00" | +1 | R73/R76/R56 | | 2477 |
| 49 | §3 | "General inquiries answered" → "are answered" | +1 | R78 | | 2478 |
| 50 | §3 | "up to 3 dolls" → "≤3 dolls"; "up to 4/week" → "≤4/week" | −2 | R7 | | 2476 |
| 51 | §3 | "Figure appraisals: own limit 4/week" → "Figure appraisals have their own limit of 4/week" | +3 | R79(1) | | 2479 |
| 52 | §3 | "more same week" → ">4 appraisals same week" | +2 | R29/R49 | | 2481 |
| 53 | §3 | "exclusively … museum clients." → "exclusively … museum clients only." | 0 | R38 ("exclusively" kept, explicit "only" added) | | 2481 |
| 54 | §3 | role articles "= the atelier director, not the receptionist", "= the receptionist" | +3 | R13 | | 2484 |
| 55 | §3 | never-list split with subject repeated + "the atelier director" | +7 | R6/R45 | | 2491 |
| 56 | §3 | "on condition report" → "on the condition report" | +1 | R76 | | 2492 |
| 57 | §3 | "appointment: may move once" → "you may move once" | +1 | R65 | | 2493 |
| 58 | §3 | "Spare parts may be reordered once." → "…; no actor named." | +3 | R51 | | 2496 |
| 59 | §3 | "Insurer requests condition-report copy: may send it only if" → "An insurer requests a condition report copy: you may send it to them only if" | +5 | R72/R58/R65/R77/R22 | recipient dropped; insurer as actor | 2501 |
| 60 | §3 | "a restoration quote", "an urgent restoration", "a free workstation" | +3 | R45/R58 | | 2504 |
| 61 | §3 | "Forward every doll-origin request to" → "Forward every request about doll origin →" | +1 | R10/R18 | | 2505 |
| 62 | §3 | "figure type, phone number" → "a phone number" | +1 | R58/R79(2) | | 2506 |
| 63 | §3 | "the courtyard-gate code"; "never give out a code for any other door, any alarm or any display case"; "a workshop visit" | +6 | R5/R50/R52/R45 | | 2512 |
| 64 | §3 | "call emergency number" → "must call"; "a technician is on the way" | +3 | R59/R79(2) | | 2515 |
| 65 | §3 | "Finished dolls: owners must collect" → "Finished dolls must be collected by their owners" | +2 | R59/R3 | | 2517 |
| 66 | §3 | "Clients get cost overview, collection card, &, for museum clients …, free care booklet." → "Clients get a cost overview, a collection card, plus a free care booklet for museum clients with order before 1 Feb." | +2 | R1 R61 / R58 | "&, for …" attaches qualifier unclearly | 2519 |
| 67 | §3 | "65+" → "≥65"; "households where all persons ≥80, or any client" → "households whose members are all ≥80, or only any client" | +1 | R7/R70/R38 | | 2520 |
| 68 | §3 | "one free care card." → "…; no actor named." | +3 | R51 | | 2523 |
| 69 | §3 | "forward to Helena Brandt" → "forward request → Helena Brandt" | +2 | R18 | | 2525 |
| 70 | §3 | "Suggest alternative date" → "should: suggest alternative date" | +1 | R11 | | 2526 |
| 71 | §3 | "never send atelier-window photo" → "never send an atelier-window photo" | +1 | R45 | | 2527 |
| 72 | §3 | "Saturdays: confirm only repair appointments." → "Confirm only repair appointments on Saturdays." | +1 | R56 | | 2528 |
| 73 | §4 | "Email assistant, Bakırcı" → "You are the email assistant, Bakırcı" | +3 | R76 | | 2531 |
| 74 | §4 | "Every Tue 10:00 send condition report" → "Send the condition report … every Tuesday 10:00" | +1 | R73/R76/R56 | | 2532 |
| 75 | §4 | "General inquiries answered" → "are answered" | +1 | R78 | | 2533 |
| 76 | §4 | "up to 5 samovars" → "≤5"; "own limit max 3/day" → "own limit: ≤3/day"; "up to 3/day" → "≤3/day" | −2 | R7 | | 2531 |
| 77 | §4 | "Lantern calibrations: own limit" → "Lantern calibrations have their own limit" | +2 | R79(1) | | 2533 |
| 78 | §4 | "more same day" → ">3 calibrations same day" | +2 | R29/R49 | | 2535 |
| 79 | §4 | "or any client with mobility limitation" → "or only any client with mobility limitation" | +1 | R38 | | 2536 |
| 80 | §4 | role articles | +3 | R13 | | 2539 |
| 81 | §4 | never-list split + "the workshop manager"; "to the condition report" | +10 | R6/R45/R76 | | 2549 |
| 82 | §4 | "appointment: may change once" → "you may change once" | +1 | R65 | | 2550 |
| 83 | §4 | "Spare parts may be reordered once; no actor named." | +3 | R51 | | 2553 |
| 84 | §4 | "Insurer asks for condition-report copy: may send copy to them" → "An insurer asks for a condition report copy: you may send copy to them" | +3 | R72/R58/R65/R22 | | 2556 |
| 85 | §4 | "a repair quote", "a fast repair", "a free bench" | +3 | R45/R58 | | 2559 |
| 86 | §4 | "Forward every samovar-history request to" → "Forward every request about samovar history →" | +1 | R10/R18 | | 2560 |
| 87 | §4 | "a phone number"; "the yard-gate code"; "never give out a code for any other door, any alarm or any safe"; "a workshop visit" | +7 | R58/R5/R50/R52/R45 | | 2567 |
| 88 | §4 | "must call emergency line"; "a technician is on the way" | +3 | R59/R79(2) | | 2570 |
| 89 | §4 | "Items awaiting collection: owners must collect" → "… collection must be collected by their owners" | +2 | R59/R3 | | 2572 |
| 90 | §4 | "max 3/client" → "≤3/client"; "may get one free care card; no actor named" (may be given) | +3 | R7/R51/R43 | | 2575 |
| 91 | §4 | "forward to Selin Arslan" → "forward request → Selin Arslan" | +2 | R18 | | 2577 |
| 92 | §4 | "When customer wants to collect item, suggest backup collection date." → "should: suggest backup collection date when customer wants to collect item." | +1 | R11/R56 | recommendation read as duty | 2578 |
| 93 | §4 | "Clients receive price list, delivery slip, &, for museum clients …, free care guide." → "… a price list, a delivery slip, plus a free care guide for museum clients ordering before 1 Mar." | +2 | R1 R61/R58 | | 2580 |
| 94 | §4 | "condition report: may send report to them" → "you may send report to them" | +1 | R65 | | 2581 |
| 95 | §4 | "forward to Emre Koç" → "forward request → Emre Koç" | +2 | R18 | | 2583 |
| 96 | §4 | "Saturdays: confirm only samovar appointments." → "Confirm only samovar appointments on Saturdays." | +1 | R56 | | 2584 |
| 97 | §4 | "bill acceptable." → "bill may be accepted; no actor named." | +2 | R66/R51 | permission read as statement | 2586 |

Rounding: per-line deltas sum to +191; whole-file delta is +192 (line-boundary tokenization). Running totals above follow line deltas; final payload = 2586.

## Lines checked and left unchanged (per section)
§1: 12 rule lines unchanged in substance (quote-reply must-end, >4 approval, role of Clara as manager in ask line, refund only-if, refund scope, emergency tell list, release only-if, parish diagram, discount, tower-access only-thing, progress-photo eligibility, reschedule imperative pair). §2: schedule lines, rain clause, collection hours, anyone-may-apply line, households >3 taps, restoration line, signature. §3: confirmation must-begin, >3 approval, refund lines, definition, courier duty, age/discount, only-thing line, photo permission, window photo, reschedule pair. §4: quote must-end, >5 approval, calibration fee/refund, definition, courier duty, age/discount, only-thing, afternoon/evening, may-reach, invoice cap.

## STEP 3 cuts kept
None (savings 0). Budget changes: R13 "(unnamed)" not added: 0; R31 "at all" not written: 0. R4 article trial not written.

## STEP 4 diff list (original → payload; fixed / kept)
- Articles: §1 "the condition report" kept/fixed (3 places); "the yard-gate code" fixed; "a restoration quote", "an express restoration", "a free bench", "a tower visit", "A progress photo", "a contact number" fixed. §3/§4 analogous ("the courtyard-gate code", "an atelier-window photo", "a condition report copy", "a phone number"). Role lines "= the <role>" fixed.
- Possessors: "their owners" fixed (§1/§3/§4); "their own limit" fixed (§1/§3/§4); "client's own insurer" kept; "workshop itself" / "atelier itself" kept.
- Topic preposition: "request about tower access / doll origin / samovar history" fixed from hyphen compounds; §2 "about cutoff arrangements" fixed from "re".
- Completeness: "in full" kept on refund; "every other … action" kept; "all" in all-member households fixed (R70).
- Reflexives: yourself / on your own / personally / themselves / itself kept (counts below).
- Modals: must kept/restored (emergency call, timing duty, collection duty); may kept on every permission; should → "should:"; never kept on every prohibition.
- Actors: who-asks subjects kept; "you" restored after third-party conditions (R65); actorless permissions tagged "no actor named".

### ROUND 53 items
- R3 "may apply" actors: §2 "Households whose members are all ≥70, or any resident … may apply for home water delivery" kept actor; "Each household may apply for ≤2 inspections" actor restored; "From 5 Jan on, it is allowed to apply …; no actor named" (subjectless original).
- R4 "any" on prohibition objects: "any other door, any alarm or any safe/display case" — "any" kept/distributed. Trial form not written.
- R6 never-list subjects: "may never approve a booking; Owen Price may never sign anything as the workshop manager" (and Jonas Keller, Emre Koç): subject repeated, tail own clause.
- R8 completeness qualifiers: "in full" (§1 refund) kept; "all" kept in R70 phrases.
- R9 reflexive position: "yourself" after verb kept on emergency calls and self-booking; "themselves" after verb in tell lists; "personally" kept.

### ROUND 54 (a)–(h)
- (a) R18: §1 "forward request → Clara Bennett", "Forward any request about tower access → Clara Bennett"; §3 "forward request → Helena Brandt", "Forward every request about doll origin → Helena Brandt"; §4 "forward request → Selin Arslan" (×2), "Forward every request about samovar history → Selin Arslan", "forward request → Emre Koç". No "refer to". Fixed.
- (b) R19: §1 "you may send copy to that insurer"; §3 "you may send it to them"; §4 "you may send copy to them", "you may send report to them"; "give couriers the … code" recipient kept.
- (c) R20/R11: "New clients may be given one free condition leaflet; no actor named", "New clients may be offered one free care card; no actor named", "New clients may be given one free care card; no actor named" — "may" kept.
- (d) R14: §1 "≤4 clocks", §3 "≤3 dolls", §4 "≤5 samovars" name the type; own-limit lines name inspections/appraisals/calibrations.
- (e) R21: §1 emergency tell list under one "tell customer" with no period: "then tell customer a technician is on the way, they must switch off winding motor themselves & stay clear of weights."; §3, §4 same structure.
- (f) R7: "up to"/"max" counts → ≤: §1 ≤4, ≤2/day, ≤3/client; §2 ≤2 buckets, ≤2/household, ≤2 inspections; §3 ≤3, ≤4/week; §4 ≤5, ≤3/day, ≤3/client.
- (g) R11: no explicit "not mandatory" in originals; "should:" on §1/§3/§4 suggestion lines.
- (h) R22: removed terse hyphen compounds "condition-report copy", "tower-access request", "doll-origin request", "samovar-history request". Original hyphens (clock-service, tower-chime, yard-gate, bell-foundry, courtyard-gate, samovar-maintenance, atelier-window, schedule-change) kept.

### ROUND 55 (i)–(m)
- (i) R23 permission verbs vs payload "may": §1 original permissions: confirm bookings, book inspections, move booking, photo may be sent, insurer copy, give couriers code, home collection request, only-thing, progress photo, leaflet, tell client passed on = 11; payload "may" on all 11 (leaflet via "may be given"). §2: 可以/可 lines: collect water, apply delivery, anyone may apply, apply from 5 Jan, apply ≤2, half off = 6; payload may/allowed on all 6. §3: confirm orders, book appraisals, move appointment, reorder, send copy, home pickup, only-thing, progress photo, offered card, tell client, photograph window ≈ 11; all keep may/may be. §4: confirm, schedule, change, reorder, send copy, home collection, only-thing, photos, care card, tell client, send report, accepted ≈ 12 (+ may reach kept as possibility); all keep may. No mismatch.
- (j) R24: triggers name object: "move clock-service booking", "tower-chime inspection" change, §3 "repair appointment", §4 "samovar appointment", "calibration appointment".
- (k) R25: "Don't answer insurance-claim questions yourself; forward request → …" same line, §1/§3/§4. "owner personally collects" kept. §3 "only if customer personally agreed in writing" kept.
- (l) R26: "charge nothing & offer 10% off next service/order/repair" imperative pairs §1/§3/§4.
- (m) R7 apply verb: §2 "Each household may apply for ≤2 inspections"; "may apply for home water delivery".

### ROUND 56 (n)–(r)
- (n) R28: §1 "Every quote reply must end:" kept; §3 "Every appointment confirmation must begin:" kept; §4 "Every quote reply must end:" kept. Cost 0.
- (o) R29: §1 ">4 clocks" names clocks; ">2 tower-chime inspections same day" fixed (+3); §3 ">3 dolls"; ">4 appraisals same week" fixed (+2); §4 ">5 samovars"; ">3 calibrations same day" fixed (+2); §2 ">3 garden taps" names taps.
- (p) R30: "only thing you may do yourself" kept with only + may (§1 tower access, §3 appraisals, §4 calibrations). Terse form kept, 0.
- (q) R31: "any client unable to carry …" / "any resident unable …" / "any client with mobility limitation" keep "any"; "at all" not written, 0.

### ROUND 57 (s)–(w)
- (s) never-lines present after STEP 5: §1 "Never copy Owen Price on the condition report.", "Never promise an express restoration unless …", "Never book a tower visit on Sunday, except parish councils; even then never during bell-foundry shutdown 1–31 Jul."; §3/§4 analogues incl. "even then never during trade-fair week 3–9 May" / "fair period 10–20 Aug"; "never give out a code …"; §3 "never send an atelier-window photo to a supplier". Cost in rows above.
- (t) R32: "Couriers delivering spare parts must leave them in parcel locker…" (§3), "Couriers bringing samovar parts must leave them…" (§4) kept must.
- (u) R21 single "tell <role> to": none.
- (v) R26 single imperative consequences: refund only-if lines imperative "Refund …".
- (w) R3 qualifier noun: §2 "only this community's residents" kept; R25 "in person": none; "personally" used.

### ROUND 58 (x)–(ad)
- (x) R33: "Customer asks to move clock-service booking: you may move once, free." §1; §3 "Customer wants to move repair appointment: you may move once, free."; §4 "Customer wants to change samovar appointment: you may change once, free." Asker kept.
- (y) R33b: "Someone writes person hurt & still on site" §1; "Someone writes person injured & still on site" §3; "… still at scene" §4. Reporter verb kept.
- (z) R34: "Refund clock-service deposit in full only if workshop itself cancels booking." §1; "Refund restoration deposit only if atelier itself cancels." §3; "Refund samovar-maintenance deposit only if workshop itself cancels." §4.
- (aa) R35: §1 "Any change to a tower-chime inspection must be made ≥5 days before inspection." fixed.
- (ab) R36: §2 "From 5 Jan on" (form b) kept; form (a) with original "1月5日起" would add an echo (ROUND 63 cut), so (b) kept.
- (ac) R25 requester: §3 "only if customer personally agreed in writing" kept.
- (ad) R4 article trial ended, not written.
- Budget-change savings: 0 and 0.

### ROUND 59 (ae) R37
- §1 "households whose members are all ≥75, or any client unable to carry a clock due to injury" — second alternative is "any client", not an inherited "household"; noun present. §2 "… or any resident unable to carry buckets due to injury" kept "resident". §3 "… or only any client unable to carry a doll due to injury". §4 "or only any client with mobility limitation". Cost 0.

### ROUND 60 (af)–(ai)
- (af) R38: §1 "Private demonstrations reserved only for parish councils, not just anyone." (+1); §3 "Free pickups exclusively for museum clients only." (+0 net; only added); §3 "Free home pickup only: … or only any client …" (+1); §4 "Free delivery only for clients >70 living alone, or only any client with mobility limitation." (+1); §2 "but only this community's residents" kept; §4 "Afternoon collection times only for museum clients" kept.
- (ag) R39: §1 "Any change to a tower-chime inspection must be made …" fixed (in row 14).
- (ah) R40: imperatives keep verbs: Check, Send, Don't send, Refund, Forward, Never …; §2 "don't wash clothes or cars".
- (ai) R41: §1 "Client's own insurer asks for condition report copy: you may send copy to that insurer." kept "that insurer".

### ROUND 61 (aj)–(ao)
- (aj) R42: §2 "please contact property supervisor 周敏" fixed (+contact verb).
- (ak) R43: "A progress photo may be sent once a week; no actor named"; "Spare parts may be reordered once; no actor named" (§3, §4); "New clients may be given/offered …" passive kept.
- (al) R44: "switch off winding motor themselves", "switch off kiln themselves", "close main gas valve themselves" kept.
- (am) R45: articles listed in diff list, each +1.
- (an) R46: no blanket negation lines.
- (ao) R1 R61: §3 "a cost overview, a collection card, plus a free care booklet for museum clients with order before 1 Feb."; §4 "a price list, a delivery slip, plus a free care guide for museum clients ordering before 1 Mar."

### ROUND 62 (ap)–(aw)
- (ap) R47 → R51 forms: see (ax).
- (aq) R47 per-person: §2 "Each household may collect ≤2 buckets…", "Each household may apply for ≤2 inspections"; "≤3/client" limits keep "client".
- (ar) R48: eligibility qualifiers kept ("due to injury", "living alone", "with mobility limitation", "booked before 1 Mar").
- (as) R49: ">2 tower-chime inspections same day", ">4 appraisals same week", ">3 calibrations same day" keep scope "same day/week".
- (at) R50: "send copy to that insurer"; "never give out a code for any other door …".
- (au) R44 R62: "yourself" kept on self-confirm/book/schedule lines (§1, §3, §4).
- (av) R26 R62: no fee-waiver consequence lines.
- (aw) cost recovery: rows ≥3 measured against alternatives; kept forms are the shortest passing. Symbol-table cuts: "up to N" → "≤N" kept (R7). Per-section shares (target 2617 × terse share): §1 670.0 vs 667; §2 480.9 vs 465; §3 671.1 vs 669; §4 795.0 vs 785. All sections under share.

### ROUND 63 (ax)–(bb), (au)
- (ax) R51 actorless permissions, passive-with-tag form: §1 "A progress photo may be sent once a week; no actor named.", "New clients may be given one free condition leaflet; no actor named." (2). §2 "From 5 Jan on, it is allowed to apply for spring garden-pipe inspection; no actor named." (default form) (1). §3 "Spare parts may be reordered once; no actor named.", "New clients may be offered one free care card; no actor named." (2). §4 "Spare parts may be reordered once; no actor named.", "New clients may be given one free care card; no actor named.", "ID: documents such as passport, driver's licence or bill may be accepted; no actor named." (3). Counts original actorless = payload tagged: §1 2=2, §2 1=1, §3 2=2, §4 3=3.
- (ay) R52: "any other door, any alarm or any safe" (§1, §4); "any other door, any alarm or any display case" (§3).
- (az) R53: §2 "If many households apply for spring inspection" — "many" verbatim.
- (ba) R54: §4 "total may reach 2 maintenance fees" kept; cap "single-invoice cap 6,000 lira" kept as cap.
- (bb) R55: imperative consequences kept imperative; §2 "morning"/"afternoon" kept distinct; §4 "Afternoon"/"evening" kept distinct.
- (au) R63 self markers original vs payload: §1 7 vs 7 (on your own, yourself ×4, themselves, personally); §2 0 vs 0; §3 8 vs 8 (selbst ×…: yourself on confirm, book, emergency call, only-thing, don't answer; personally; itself; themselves); §4 7 vs 7. Matched (counted by reflexive markers excluding proxies/self-action).

### ROUND 64 (bc)–(be)
- (bc) R56: imperative lines start with bare verb: Check, Send, Don't, Refund, Forward, Never, Confirm. §1 imperatives 9 / bare-verb 9; §3 10 / 10; §4 10 / 10; §2 polite requests start with "please" per R71. No "should:" on a duty.
- (bd) R57: §1 "change" → "Any change to a tower-chime inspection must be made ≥5 days before inspection." noun matches.
- (be) R58: indefinite articles restored: "a progress photo", "a free bench" (§1, §4), "a free workstation", "a condition report copy", "a phone number", "a cost overview, a collection card", "a price list, a delivery slip". "on their behalf": none. "all": R70 phrases.

### ROUND 65 (bf)–(bk)
- (bf) R59: §1 "you must call the emergency line" → "must call emergency line … yourself"; "Clocks left for collection must be collected by their owners"; §3/§4 same; §2 "form must give …", "Households with >3 garden taps must separately book inspection time." kept.
- (bg) R60: statements kept: "Standard inquiries are answered…", "Refund doesn't apply to…", "Parish councils … get free tower diagram", §2 "none issued afternoon", "order is decided by lottery", "garden taps restored same day 17:00", §4 "Customer cancelling … gets 1/4 of fee refunded". No never/don't added on statement lines.
- (bh) R61: §2 "ID number: not required" fixed.
- (bi) R62: §2 "anyone may apply" kept; "any client/resident" kept.
- (bj) R63: "Clock released only if owner personally collects." passive, no may; "Refund … only if" imperative; §3 "you may send it to them only if customer personally agreed in writing" keeps may.
- (bk) R64: shared-qualifier bans kept one line (the R6 clause split repeats the subject but keeps the ban's qualifier "as the workshop manager" on its own verb; the approve clause has no shared qualifier). 

### ROUND 66 (bl)–(bo)
- (bl) R65: "you" restored after third-party condition: §1 customer asks move, client's own insurer; §3 customer wants move, an insurer requests; §4 customer wants change, an insurer asks, client's own insurer. No "you" added to actorless permissions.
- (bm) R66/R67: §4 "bill acceptable" → "may be accepted; no actor named"; §2 "get half off" → "may get half off".
- (bn) R67/R42: §2 "咨询窗口：…" verbless label → "Inquiries: property service center 1st floor, working days 09:00–17:00." kept label; "请联系…" request → "please contact …".
- (bo) R68: "still on site" (§1, §3), "still at scene" (§4) kept.

### ROUND 67 (bp)–(br)
- (bp) R69: §2 "schedule-change & supplementary notices" kept (scope word "supplementary"/"schedule-change"); "workshop itself"/"atelier itself" kept on refund conditions.
- (bq) R70: §1 "households whose members are all ≥75"; §2 "Households whose members are all ≥70", "households whose members are all ≥65"; §3 "households whose members are all ≥80". Never "all ≥N households".
- (br) R67 follow-up: "Inquiries:" label used.

### ROUND 68 (bs)–(bt)
- (bs) R71: §2 "please prepare water storage in advance & cooperate", "please close taps in your garden…", "please contact property supervisor 周敏", "please watch for them" — please kept, no "must".
- (bt) R72: §3 "An insurer requests a condition report copy"; §4 "An insurer asks for a condition report copy"; "a customer" conditions keep customer as subject.

### ROUND 69 (bu)–(bw)
- (bu) R73: §1 "every Tuesday 14:00", §3 "every Thursday 11:00", §4 "every Tuesday 10:00" — full weekday kept.
- (bv) R74: "approver not stated here" kept on §1 (>4 clocks, repair quotes >$600), §3 (>3 dolls, >€450), §4 (>5 samovars, >900 lira).
- (bw) R75: over-limit nouns kept (row o); no causal "resulted from" lines; "technician" unabbreviated (§1/§3/§4); emergency "must call" restored, not "should".

### ROUND 70 (bx) R76
- "You are the email assistant" §1/§3/§4; "the condition report" in send lines, copy lines and never-copy lines. Domain nouns consistent (clock/tower-chime; dolls/figures; samovars/lanterns). §2 opening announcement "Qingyuanli community property management office notifies: …" kept.

### ROUND 71 (by) R77
- Recipient kept: §3 "you may send it to them"; §4 "you may send copy to them", "you may send report to them"; §1 "to that insurer".
- False-friend audit: workshop manager, office clerk, receptionist, atelier director, property supervisor, property service center, parcel locker — all match originals (Werkstattleiter? originals: "workshop manager" English, "Atelierleiterin" = atelier director, "Empfangskraft" = receptionist, "物业主管" = property supervisor). No false friend found.
- STEP 3 compaction: none needed (see counts).

### ROUND 72 (bz) R78
| § | original | terse | payload |
|---|---|---|---|
| §1 | "Standard inquiries are answered within 2 working days." | "Standard inquiries answered within 2 working days." | "Standard inquiries are answered within 2 working days." |
| §2 | none (no response-deadline line) | — | — |
| §3 | "Allgemeine Anfragen werden innerhalb von 2 Werktagen beantwortet." | "General inquiries answered within 2 working days." | "General inquiries are answered within 2 working days." |
| §4 | "Genel sorular 2 iş günü içinde yanıtlanır." | "General inquiries answered within 2 working days." | "General inquiries are answered within 2 working days." |
Finite "are" present in all three; no verbless passive participle.

### ROUND 73 (ca) R79
1. Possessor on own limit:
   - §1 "Tower-chime inspections have their own limit of 2 per day" → "Tower-chime inspections have their own limit of 2/day" (terse "inspections: own limit 2/day"). "their" kept.
   - §3 "Figurenbewertungen haben ihr eigenes Limit von 4 pro Woche" → "Figure appraisals have their own limit of 4/week". "their" kept.
   - §4 "Fener kalibrasyonlarının kendi sınırı vardır: günde en fazla 3" → "Lantern calibrations have their own limit: ≤3/day". "their" kept.
2. Indefinite "a" / finite "is":
   - §1 "a technician is on the way" ✓; §3 "a technician is on the way" ✓; §4 "a technician is on the way" ✓.
   - §1 "a contact number" ✓; §2 "a contact phone" ✓; §3 "a phone number" ✓; §4 "a phone number" ✓.
3. "just": §1 "Private demonstrations reserved only for parish councils, not just anyone." — "just" kept. No other "not just anyone".
4. STEP 3: no cuts needed; payload 2586 ≤ 2617. Target met with all R1–R79 restorations in place.

## Per-R-item token cost (approx., from TOKEN LOG line deltas)
R76 +12; R73/R56 schedule +3; R78 +3; R44 +1; R7 −7; R79(1) +8; R29/R49 +7; R38 +3; R13 +9; R6/R45 never-lists +24; R65 +8; R51 tags ≈ +19; R35/R39/R57 +7; R45/R58 articles ≈ +20; R10/R18 ≈ +9; R79(2) ≈ +9; R5 +3; R50/R52 +8; R59 +9; R70 ≈ +2; R11 +3; R56 Saturday −0; R71/R42 §2 ≈ +5; R61 +3; R60 +2; R1 R61 +4; R72/R77 ≈ +4; R66 +2; §2 title +4. STEP 3 total 0. Sum ≈ +192.

## Threshold / count-limit inventory
- §1: "up to 4 clocks" → ≤4; "more than 4 clocks" → >4; "2 per day" → 2/day; "up to 2 a day" → ≤2/day; "above 600 dollars" → >$600; "70 or older" → ≥70; "more than 8 clocks" → >8; "75 or older" → ≥75; "up to 3 per client" → ≤3/client.
- §2: "2桶"/"每户最多领取2桶" → ≤2 buckets, ≤2/household; "年满70周岁" → ≥70; "1月5日起" → from 5 Jan on; "每户最多可申请2次" → ≤2 inspections; "很多" → many; "年满65周岁" → ≥65; "超过3个" → >3.
- §3: "bis zu 3" → ≤3; "mehr als 3" → >3; "4 pro Woche" → 4/week; "über 450 Euro" → >€450; "ab 65 … oder älter" → ≥65; "mehr als 6" → >6; "80 Jahre oder älter" → ≥80.
- §4: "5 semavere kadar" → ≤5; "5'ten fazla" → >5; "günde en fazla 3" → ≤3/day; "en az 3 gün önce" → ≥3 days before; "900 lirayı aşan" → >900; "80 yaşından büyük" → >80; "7'den fazla" → >7; "70 yaşından büyük" → >70; "en fazla 3" → ≤3/client; "ulaşabilir" → may reach.

## tok.py output
```
originals.txt {'o200k_base': [3577, 0.0], 'cl100k_base': [4451, 0.0]} {'1': 786, '2': 559, '3': 980, '4': 1252}
payload_mnc31x.txt {'o200k_base': [2586, 27.7], 'cl100k_base': [2663, 40.2]} {'1': 667, '2': 465, '3': 669, '4': 785}
baselines/a_terse.txt {'o200k_base': [2394, 33.1], 'cl100k_base': [2458, 44.8]} {'1': 613, '2': 440, '3': 614, '4': 727}
```

## Per-section payload vs terse (information only)
§1 667 vs 613 (+54); §2 465 vs 440 (+25); §3 669 vs 614 (+55); §4 785 vs 727 (+58).

## Payload vs target
2586 ≤ 2617: met, margin 31.

## Uncertain
- R6 clause split vs R64 one-ban: split into two clauses on one line with subject repeated, following R6's explicit tail rule.
- §3 "exclusively for museum clients only" has both exclusive markers; redundant but explicit.
- Self-marker counts were matched by inspection; §3/§4 counts include "itself" on the workshop/atelier.
