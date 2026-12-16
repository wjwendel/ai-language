# NOTE-mnc31x (round 63, MNC31x-R63 encoder)

## Files opened
- /workspace/jordan-context/ailang/machine/round63/dispatch/enc_mnc31x.txt (the dispatch prompt)
- RULES: /workspace/jordan-context/ailang/machine/round63/MNC31x-R63-RULES.md (read in full; split into working copies under /workspace/r63x/ only for paging)
- ORIGINAL: /workspace/jordan-context/ailang/machine/round63/originals.txt
- TERSE: /workspace/jordan-context/ailang/machine/round63/baselines/a_terse.txt
- tool run as instructed: tools2/tok.py (STEP 5). Not opened: questions.json, any *_sealed folder, payload_mnc31.txt, NOTE-mnc31.md, other rounds' files, MNC31-RULES.md / checklist. (A plain `ls` of round63/ showed those file names; none was read.)

## Counts (o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3714 |
| baselines/a_terse.txt | 2088 |
| payload_mnc31x.txt | **2374** |
| target = round(0.85 × MNC31 2858) | 2429 |

- Target: **met** (2374 ≤ 2429, −55 under target). Payload vs MNC31 2858: −484 = **16.9 % below MNC31**.
- Payload vs terse (information only): **+286** (2374 vs 2088).
- STEP 2: 75 restoration rows, +309. STEP 3: 6 kept cuts, -23. 2088 + 309 − 23 = 2374.

## Method summary
STEP 1 copied terse (87 lines, 4 sections, "§N" lines kept). STEP 2 checked every rule-bearing original sentence against R1-R55 (incl. R33b) and edited only failing terse lines; every edit was measured in full-file context, one by one, in order; for every candidate with a second wording both were measured and the cheaper passing one kept (ROUND 62 cheapest-form rule; the alt column shows the rejected wording and its Δ; where the rejected alt was cheaper, it failed an R-item, e.g. dropped an R45 article). STEP 3 applied the two ROUND 58 budget changes first (nothing to remove: no "(unnamed)" and no "at all" were written; measured avoided cost "(unnamed)" on the §1 booth line +4, "at all" on §4 evening league +2), then the no-risk cuts. STEP 4 diff below. STEP 5 count: target met on the first count, so no STEP 5 undo was needed.

Judgment calls (uncertain):
1. §2 "한 장에 최대 4명까지 적을 수 있습니다" was treated as a per-household form limit (same implied actor as the preceding household clause), not as an R51 actorless permission; written "Each household may submit only 1 form, ≤4 names per form". If the judge counts it as actorless, §2 would be 1 R51 line short (+3–4 o200k to add "; no actor named" form).
2. §4 "Wanachama wapya … wanaweza kupewa raketi" (new members may be given a racket; giver unnamed) was treated as an actorless passive permission → R51 test form with the tag.
3. The English glosses after the two quoted set sentences (§3, §4) were removed in STEP 3 as added echoes (−18); the quoted sentences themselves are verbatim.
4. §3 "paling lambat tanggal 5" kept as "by the 5th" (inclusive "by"), no original-words echo (ROUND 63 cost note 4); the Ambiguous-rule echo would cost about +6.
5. §1 "Booking confirmations must end:" and §3/§4 "… emails must start/end:" use the plural general subject (R28 "must" kept) instead of "Every … must end with:" (+2 per line measured); R39 every-instance is carried by the plural generic.
6. "Mr." in terse replaced by the original's own titles ("Bapak Gunawan", "Bw. Juma Kitwana"); romanized "Han Ji-su" replaced by Hangul "한지수" (ROUND 63 names rule).

## TOKEN LOG (STEP 2 rows S2-n, then STEP 3 cuts S3-n; running total = full payload o200k)
| # | line | 'before' -> 'after' | Δ o200k | R-item | running total | how a reader of the terse line could act wrongly | alt measured (Δ) |
|---|---|---|---|---|---|---|---|
| S2-1 | 3 | 'Rooms: confirm up to 6/day yourself.' -> 'Rooms: may confirm ≤6/day yourself.' | -1 | R23/R7 | 2087 | bare imperative 'confirm' reads as a duty; 'up to' on a count | — |
| S2-2 | 3 | '7th+ same day: ask' -> '7th+ room same day: ask' | +1 | R29 | 2088 | '7th+ same day' does not name rooms; could be applied to booth bookings | alt: "7th+ room booking same day: ask" +2 |
| S2-3 | 3 | 'Saturdays only: up to 9 rooms; booth excluded.' -> 'Saturdays only: may confirm ≤9 rooms yourself; booth excluded.' | +1 | R23/R44/R7 | 2089 | label 'up to 9 rooms' has no permission or self marker (could read as capacity, or as still needing Priya) | alt: "Saturdays only: may confirm ≤9 room bookings yourself; booth excluded." +2 |
| S2-4 | 3 | 'Booth: up to 3/day yourself; more need approval before confirming.' -> 'Booth: may confirm ≤3/day yourself; more booth bookings that day need approval before confirming.' | +4 | R23/R7/R29 | 2093 | 'more need approval' names no item and no 'that day' scope | alt: "Booth: may confirm ≤3/day yourself; any further booth booking that day needs approval before you confirm it." +7 |
| S2-5 | 6 | 'Move session: once, free, at least 24h before original start.' -> 'Band wants session moved: may move it once, free; must be ≥24h before original start.' | +5 | R33/R23/R35 | 2098 | no asker, no 'may'; the 24h rule reads as a condition of 'free', not a duty | alt: "Band wants session moved: may move it once, free; the move must be ≥24h before original start." +7 |
| S2-6 | 6 | 'Extend up to 30 min if next slot free.' -> 'Sessions may be extended by ≤30 min if next slot free; no actor named.' | +6 | R51/R43/R7 | 2104 | bare imperative 'Extend' reads as an assistant duty | alt: "it is allowed to extend sessions by ≤30 min if next slot free; no actor named." +8 |
| S2-7 | 7 | 'band cancels room >48h before start: full; later: none.' -> 'band cancels room >48h before start: refund it in full; later: none.' | +3 | R26/R55 | 2107 | 'full' noun label reads as an entitlement, not an instruction to refund | alt: "band cancels room session >48h before start: refund it in full; later cancellations: nothing back." +6 |
| S2-8 | 7 | 'Loudbox cancels: full refund + 1 free drum-booth hour.' -> 'Loudbox itself cancels: refund it in full, offer the band 1 free drum booth hour.' | +5 | R26/R50/R9/R22 | 2112 | 'full refund + …' noun phrase read as entitlement; 'itself' dropped; hyphen compound | alt: "Loudbox itself cancels: refund it in full, offer the band 1 free hour in the drum booth." +7 |
| S2-9 | 7 | 'Refund >£150: Priya approves before sending.' -> 'Never send any refund >£150 before Priya approves it.' | +2 | R16/R4 | 2114 | description 'Priya approves' loses the prohibition on sending | alt: "Don't send any refund >£150 before Priya approves it." +2 |
| S2-10 | 8 | 'Priya = ops manager, not owner. Owner Graham Pike: never cc on refund/complaint emails.' -> 'Priya = the ops manager, not the owner. Owner Graham Pike: never cc him on refund/complaint emails.' | +3 | R13/R45 | 2117 | identity line without articles; 'never cc' has no object | — |
| S2-11 | 8 | 'Tomasz Kerr = sound tech, not head tech (Della Osei). Tomasz may sign equipment-loan slips; never approves repairs or signs as head tech.' -> 'Tomasz Kerr = a sound tech, not the head tech (Della Osei). Tomasz may sign equipment-loan slips; Tomasz may never approve repairs; Tomasz may never sign anything as the head tech.' | +11 | R45/R6 | 2128 | 'never approves …' is descriptive, one subject with two verbs; 'a' dropped on role descriptor | alt: "Tomasz Kerr = a sound tech, not the head tech; the head tech is Della Osei. Tomasz may sign equipment-loan slips; Tomasz may never approve repairs; Tomasz may never sign anything as the head tech." +15 |
| S2-12 | 9 | 'Front-door code: booked band, session day only. Never other door/alarm/locker codes.' -> 'You may give a booked band the front door code on its session day; never give out a code for any other door, any alarm or any locker.' | +11 | R23/R19/R22/R50/R52 | 2139 | label reads as entitlement; slash list lets 'any' attach to door only | alt: "May give a booked band the code for the front door on its session day; never give out a code for any other door, any alarm or any locker." +12 |
| S2-13 | 10 | 'Couriers (hired equipment): cage behind side gate, Mill Lane. Never send them to front door.' -> 'Couriers delivering hired equipment must leave it in the cage behind the side gate, Mill Lane; never direct a courier to the front door.' | +6 | R32/R48/R45 | 2145 | label loses the couriers' 'must leave' duty | alt: "Couriers delivering hired equipment must leave it in cage behind side gate, Mill Lane; never direct a courier to the front door." +4 |
| S2-14 | 11 | 'Left instruments: owners collect within 14 days; staff don't post.' -> 'Left instruments: their owners must collect within 14 days; staff don't post.' | +2 | R32/R3 | 2147 | 'owners collect' reads as a description | alt: "Instruments left behind: their owners must collect them within 14 days; staff don't post." +5 |
| S2-15 | 13 | 'Student's own music school requests attendance: may send dates student used room.' -> 'Student's own music school requests attendance: may send that school dates student used room.' | +2 | R41/R19 | 2149 | recipient missing: 'may send' to anyone | alt: "Student's own music school asks for attendance records: may send that school the dates the student used a room." +7 |
| S2-16 | 14 | 'Never forward band phone/home address to other bands or promoters.' -> 'Never forward a band's phone/home address to another band or any promoter.' | +2 | R4/R52 | 2151 | 'promoters' without 'any' reads as a class list, not every promoter | alt: "Never forward a band's phone number or home address to another band or to any promoter." +5 |
| S2-17 | 15 | 'Neighbour noise complaints: don't answer; forward to Della Osei; may tell sender passed on.' -> 'Neighbour noise complaints: don't answer yourself; forward → Della Osei; may tell sender it's passed on.' | +2 | R25/R18/R44 | 2153 | 'don't answer' without 'yourself' reads as a flat ban | alt: "Complaints about noise from neighbours: don't answer them yourself; forward them → Della Osei; may tell the sender it has been passed on." +10 |
| S2-18 | 16 | 'No room bookings after 23:00 except late-night-pass bands. Booth never after 23:00.' -> 'Never book any room after 23:00, except late-night pass bands; even then, never book the drum booth after 23:00.' | +8 | R16/R6/R22 | 2161 | descriptive 'No room bookings' / 'Booth never' loses the prohibitive verb | alt: "Never book any room after 23:00, except for bands holding the late-night pass; even then, never book the drum booth after 23:00." +11 |
| S2-19 | 17 | 'Requested evening full: suggest backup date.' -> 'should: suggest backup date if requested evening full.' | +2 | R11 | 2163 | bare imperative reads as a required step | alt: "should: suggest a backup date when the requested evening is full." +5 |
| S2-20 | 18 | 'Water through ceiling, or person hurt and still in building: call caretaker 0113 555 0147 yourself immediately. Tell band caretaker coming; they switch amps off at wall themselves, wait in foyer.' -> 'Someone writes water through ceiling or person hurt and still in building: call caretaker 0113 555 0147 yourself immediately, then tell band 2 things: caretaker on way; they must switch amps off at wall themselves and wait in foyer.' | +8 | R33b/R21/R44 | 2171 | bare state label; band's own duty in a new sentence without 'must' | alt: "Someone writes that water is coming through a ceiling or a person is hurt and still in the building: call caretaker line 0113 555 0147 yourself immediately, then tell the band 2 things: caretaker on the way; they must switch off the amps at the wall themselves and wait in the foyer." +21 |
| S2-21 | 19 | 'Booking confirmations end:' -> 'Booking confirmations must end:' | +1 | R28 | 2172 | 'end:' reads as a description | alt: "Every booking confirmation must end with:" +3 |
| S2-22 | 23 | 'Table tennis: age 15+ only. Yut: any age. Under 10: no tug-of-war.' -> 'Table tennis: only ages ≥15 may enter. Yut: may be applied for at any age; no actor named. Children <10 may not enter tug-of-war.' | +11 | R38/R23/R7/R51/R48 | 2183 | labels lack permission / prohibition verbs; 'Under 10' lacks head noun | alt: "Table tennis: only ages ≥15 may enter. It is allowed to apply for yut at any age; no actor named. Children <10 may not enter tug-of-war." +12 |
| S2-23 | 24 | '1 form/household, max 4 names. Max 2 events/household.' -> 'Each household may submit only 1 form, ≤4 names per form, and may apply for ≤2 events.' | +3 | R7/R47(3)/R38 | 2186 | bare counts with 'max' and no apply verb read as holding limits | alt: "Each household may submit only 1 form; ≤4 names may be written per form; no actor named. Each household may apply for ≤2 events." +11 |
| S2-24 | 24 | 'Table tennis oversubscribed: lottery; results posted Dec 16, main-gate board.' -> 'Table tennis: if many apply, lottery; results posted Dec 16, main gate board.' | +0 | R53/R22 | 2186 | 'oversubscribed' implies a capacity comparison; hyphen place compound | — |
| S2-25 | 25 | 'Applicant pays in person at management office; no neighbour/relative proxy.' -> 'Applicant must pay personally at management office; neighbour or relative may not pay for them.' | +3 | R25/R44/R32 | 2189 | 'pays' description; proxy ban as noun label | alt: "The applicant must personally pay at the management office; a neighbour or relative may not pay for them." +6 |
| S2-26 | 25 | '65+ free.' -> '≥65 free.' | -1 | R7 | 2188 | '65+' does not fix inclusivity by symbol | — |
| S2-27 | 26 | 'supporters ₩6,000 each.' -> 'supporters may buy for ₩6,000 each.' | +3 | R23 | 2191 | price label loses 'may buy' | alt: "supporters may buy one for ₩6,000 each." +4 |
| S2-28 | 26 | '3+ = ₩1,000 off each.' -> '≥3: ₩1,000 off each.' | -1 | R7 | 2190 | '3+' symbol | — |
| S2-29 | 27 | 'Shuttle: only all-70+ households or people with leg injury, hard to walk.' -> 'Shuttle: only households all aged ≥70, or only people with a leg injury who find walking hard, may use it.' | +7 | R38/R23/R48/R22 | 2197 | 'only' not on second alternative; hyphen compound; no permission verb | alt: "Shuttle: may be used only by households of only people ≥70, or only by people who hurt a leg and find walking hard." +9 |
| S2-30 | 27 | 'injured Dec 15 or later: phone by 08:00 event day.' -> 'people injured Dec 15 or later may apply by phone by 08:00 event day.' | +3 | R23/R7 | 2200 | 'phone by 08:00' reads as a duty; apply verb missing | alt: "people injured Dec 15 or later may apply by phone by 08:00 on event day." +4 |
| S2-31 | 28 | 'Family/relatives living outside complex: cheer only, can't compete.' -> 'Family/relatives living outside complex: may not compete; may only cheer.' | +2 | R23/R38 | 2202 | 'can't' / 'cheer only' labels | alt: "Family or relatives living outside the complex may not compete as players; they may only cheer." +4 |
| S2-32 | 29 | 'Inquiries/cancellations: Han Ji-su,' -> 'For inquiries/cancellations, contact 한지수,' | +1 | R42/names | 2203 | verbless contact label; romanized name | alt: "Contact 한지수 for inquiries/cancellations," +0 |
| S2-33 | 31 | 'Indoor shoes required in gym; none: vinyl shoe covers at entrance.' -> 'Indoor shoes required in gym; those without may get vinyl shoe covers at entrance.' | +2 | R23 | 2205 | 'none:' label reads as entitlement/instruction | alt: "Indoor shoes must be worn in gym; people without them may get vinyl shoe covers at entrance." +5 |
| S2-34 | 36 | 'Courts: up to 12/day yourself. 13th+ same day: Ratna Sari (club manager). Saturdays: up to 15 courts; lessons excluded. Lessons: up to 5/week yourself; more: Hendra Wijaya (head coach).' -> 'Courts: may approve ≤12/day yourself; 13th+ court same day: ask Ratna Sari (club manager) to approve. Saturdays: may approve ≤15 courts yourself; lessons excluded. Lessons: may approve ≤5/week yourself; more lessons: ask Hendra Wijaya (head coach) to approve.' | +11 | R23/R7/R29/R40/R44 | 2216 | no permission marker; 'more: Hendra' verbless (approve? handle?) | alt: "Courts: may approve ≤12/day yourself; 13th+ court booking same day: ask Ratna Sari (club manager) for approval. Saturdays: may approve ≤15 court bookings yourself; lessons excluded. Lessons: may approve ≤5/week yourself; more lessons that week: ask Hendra Wijaya (head coach) for approval." +15 |
| S2-35 | 37 | 'Dewi Lestari = coach, not head coach. May set own training schedule; never approves extra lessons or signs as head coach.' -> 'Dewi Lestari = a coach, not the head coach. Dewi may set own training schedule; Dewi may never approve extra lessons; Dewi may never sign anything as the head coach.' | +13 | R45/R6/R3 | 2229 | bare 'May' has no actor; 'never approves' descriptive with shared subject | alt: "Dewi Lestari = a coach, not the head coach. Dewi may set her own training schedule; Dewi may never approve extra lessons; Dewi may never sign anything as the head coach." +14; alt: "Dewi Lestari = a coach, not the head coach. Dewi may set own training schedule; Dewi may never approve extra lessons; Dewi may never sign anything as head coach." +12 |
| S2-36 | 38 | 'Ratna = manager, not owner. Owner Mr. Gunawan: never cc on complaint emails.' -> 'Ratna = the club manager, not the owner. Owner Bapak Gunawan: never cc him on any complaint email.' | +5 | R45/R13/R4/names | 2234 | role articles; 'apa pun' (any) lost; name title translated | — |
| S2-37 | 39 | 'Court fee refunded only if club cancels (e.g. light/surface repair). Rain-cancelled: reschedule once, no refund. Lesson cancelled at least 24h before: full refund. Refund >Rp 500,000: Ratna approves first.' -> 'Court fee refunded only if club itself cancels, e.g. light/surface repair. Rain cancels play: court booking may be rescheduled once; no actor named; no refund. Customer cancels lesson ≥24h before start: lesson fee refunded in full. Never send any refund >Rp 500,000 before Ratna approves it.' | +16 | R9/R12/R51/R33/R8/R16 | 2250 | 'reschedule once' bare imperative; 'Ratna approves first' description; 'full refund' label | alt: "Court fee refunded only if the club itself cancels, e.g. for light or surface repair. Rain cancels play: court booking may be rescheduled once; no actor named; fee not refunded. Customer cancels a lesson ≥24h before it starts: that lesson fee refunded in full. Never send any refund >Rp 500,000 before Ratna approves it." +22 |
| S2-38 | 40 | '30% discount only for members over 65 or anyone playing wheelchair tennis.' -> '30% discount: only members >65; or only anyone who plays wheelchair tennis.' | +2 | R38/R7 | 2252 | 'only' not repeated on the OR-alternative | — |
| S2-39 | 41 | 'Under-12 lessons: parent/guardian present throughout.' -> 'Lessons for children <12: a parent/guardian must be present throughout.' | +4 | R32/R48 | 2256 | label without 'must' | — |
| S2-40 | 44 | 'Group bookings of 4+ players:' -> 'Group bookings of ≥4 players:' | -1 | R7 | 2255 | '4+' symbol | — |
| S2-41 | 45 | 'Membership form: full name, phone, date of birth.' -> 'Membership form must include: full name, phone, date of birth.' | +2 | R11 | 2257 | bare label, not a must-include | — |
| S2-42 | 46 | 'Member card: member only, in person, front desk. Never family/friends.' -> 'Member card: only to that member personally, at front desk; never give it to family or friends.' | +4 | R25/R16 | 2261 | proxy-excluding reflexive lost; never-line verbless | alt: "Member card: hand only to that member personally at the front desk; never hand it to family or friends." +5 |
| S2-43 | 47 | 'Member's employer requests receipt: may send.' -> 'Member's employer requests receipt: may send that employer the receipt.' | +4 | R19/R41 | 2265 | recipient missing | alt: "Member's employer asks for a receipt: may send that employer the receipt." +6 |
| S2-44 | 50 | 'Year-end tournament questions (schedule, prizes, rules): don't answer; forward to Ratna; may tell sender forwarded. Record tournament entries yourself until Dec 15.' -> 'Year-end tournament questions, e.g. schedule, prizes, rules: don't answer yourself; forward → Ratna; may tell sender forwarded. May record tournament entries yourself until Dec 15.' | +5 | R25/R12/R23 | 2270 | flat ban without 'yourself'; closed list; 'Record' imperative reads as a duty | alt: "Any question about the year-end tournament, e.g. schedule, prizes or rules: don't answer yourself; forward it → Ratna; may tell the sender it was forwarded. May record tournament entries yourself until Dec 15." +12 |
| S2-45 | 51 | 'Court-surface complaints: only log in complaint book. Repairs, compensation, closure: Joko Prasetyo (head of maintenance) decides.' -> 'Court surface complaints: may only log them in complaint book yourself; repairs, compensation, closure: Joko Prasetyo (head of maintenance) decides.' | +2 | R30/R23/R44/R22 | 2272 | 'only log' imperative without may/yourself; hyphen compound | alt: "Complaints about the court surface: may only log them in the complaint book yourself; repairs, compensation or court closure: Joko Prasetyo (head of maintenance) decides." +7 |
| S2-46 | 52 | 'Small gear (balls, grips, towels) sellable by email.' -> 'Small gear such as balls, grips, towels may be sold by email; no actor named.' | +5 | R51/R12 | 2277 | 'sellable' adjective; no actorless tag; closed list | alt: "Small gear such as balls, grips and towels may be sold by email; no actor named." +5 |
| S2-47 | 53 | 'Side-gate padlock code: booked players, play day. Never locker/storeroom codes.' -> 'You may give booked players the side gate padlock code on play day; never give a code for any locker or any storeroom.' | +8 | R23/R19/R22/R52 | 2285 | label read as entitlement; slash list without 'any' | alt: "May give booked players the side gate padlock code on their play day; never give a code for any locker or any storeroom." +8 |
| S2-48 | 54 | 'Outside guest coaches: no court 6 for coaching own students.' -> 'Outside guest coaches may not use court 6 to coach own students.' | +1 | R6 | 2286 | 'no court 6' verbless label | alt: "Guest coaches from outside the club may not use court 6 to coach their own students." +5 |
| S2-49 | 55 | 'Non-member guests registered by inviting member.' -> 'Non-member guests must be registered by inviting member.' | +2 | R32 | 2288 | description without 'must' | — |
| S2-50 | 56 | 'Court 1 never booked Mondays except junior clinics; even then not before 15:00.' -> 'Never book court 1 on Mondays, except junior clinics; even then, never book it before 15:00.' | +5 | R16/R6 | 2293 | descriptive 'never booked'; 'not before' without verb | — |
| S2-51 | 57 | 'Player fainted and still on court: phone duty officer 0812-555-0193 yourself. Tell sender officer coming; they move player to shade themselves.' -> 'Someone writes player fainted and still on court: phone duty officer 0812-555-0193 yourself, then tell sender 2 things: officer on way; they must move player to shade themselves.' | +9 | R33b/R21/R44 | 2302 | bare state label; sender's duty in a separate sentence without 'must' | alt: "Someone writes that a player fainted and is still on court: phone duty officer 0812-555-0193 yourself, then tell the sender 2 things: officer on the way; they must move the player into shade themselves." +15 |
| S2-52 | 58 | 'Cancellation emails start:' -> 'Cancellation emails must start:' | +1 | R28 | 2303 | 'start:' description | alt: "Every cancellation email must start with:" +3 |
| S2-53 | 60 | 'Recommend reminding players to bring flat-soled shoes.' -> 'should: remind players to bring flat-soled shoes.' | +1 | R11 | 2304 | 'Recommend' sentence form instead of the should: label | — |
| S2-54 | 64 | 'Refunds: approve up to TSh 15,000 yourself. Above: don't send before Amina Mwakyusa (treasurer) approves.' -> 'Refunds: may approve ≤TSh 15,000 yourself; refunds >TSh 15,000: don't send before Amina Mwakyusa (treasurer) approves.' | +7 | R23/R29 | 2311 | imperative reads as duty; 'Above' item unnamed | — |
| S2-55 | 65 | 'League registrations: up to 10/week yourself; more: Baraka Otieno (club secretary). Baraka = secretary, not treasurer (Amina). Baraka may sign registration forms; never approves refunds or signs as treasurer.' -> 'League registrations: may accept ≤10/week yourself; more registrations: ask Baraka Otieno (club secretary). Baraka = the club secretary, not the treasurer (Amina Mwakyusa). Baraka may sign registration forms; Baraka may never approve refunds; Baraka may never sign anything as the treasurer.' | +17 | R23/R7/R29/R40/R45/R6 | 2328 | no 'may'; verbless 'more: Baraka'; descriptive never-list | alt: "League registrations: may accept ≤10/week yourself; more registrations: ask Baraka Otieno (club secretary). Baraka = the club secretary, not the treasurer; the treasurer is Amina Mwakyusa. Baraka may sign registration forms; Baraka may never approve refunds; Baraka may never sign anything as the treasurer." +21 |
| S2-56 | 66 | 'Chairman Mr. Juma Kitwana: never cc on complaint emails.' -> 'Chairman Bw. Juma Kitwana: never cc him on complaint emails.' | +1 | names | 2329 | name title translated; cc object missing | — |
| S2-57 | 68 | 'Withdraw at least 7 days before: 75% refund; later: none. Club postpones: full refund + 1 free practice session.' -> 'Player withdraws ≥7 days before: refund 75% of fee; later: none. Club itself postpones: refund whole fee, give the player 1 free practice session.' | +7 | R26/R55/R8/R50 | 2336 | noun-phrase consequences read as entitlements | alt: "Player withdraws ≥7 days before tournament: refund them 75% of the fee; later: no refund. Club itself postpones tournament: refund the whole fee, give the player 1 free practice session." +13 |
| S2-58 | 69 | 'Late rental-racket return fine:' -> 'Late rental racket return fine:' | -1 | R22 | 2335 | hyphen compound | — |
| S2-59 | 70 | 'Rental date change: first free, second TSh 5,000. Each change at least 2 days before original date.' -> 'Customer wants rental date changed: may change it once, free; 2nd TSh 5,000; every change must be ≥2 days before original date.' | +8 | R33/R23/R35/R39 | 2343 | no asker / may; timing not a duty | alt: "Customer wants table rental date changed: may change it once, free; 2nd change TSh 5,000; every change must be ≥2 days before original date." +10 |
| S2-60 | 71 | 'Extend rental up to 1h if no one booked table after.' -> 'Rental may be extended by ≤1h if no one else booked the table after; no actor named.' | +7 | R51/R48/R7 | 2350 | bare imperative 'Extend' reads as an assistant duty | alt: "Rental time may be extended by ≤1h if no one else has booked the table after; no actor named." +9 |
| S2-61 | 72 | 'Evening league: anyone living/working in Mwanga ward, member or not; no one else. Needs at least 8 players to start.' -> 'Anyone living/working in Mwanga ward may join evening league, member or not; no one else may. Evening league needs ≥8 players to start.' | +1 | R23 | 2351 | no permission verb | alt: "Anyone living/working in Mwanga ward may join evening league, member or not; no one else may. Needs ≥8 players to start." -1 |
| S2-62 | 74 | 'Trainees' parents watch from back benches only, not beside tables.' -> 'Trainees' parents may watch only from back benches, not beside tables.' | +1 | R23/R38 | 2352 | 'watch' description | — |
| S2-63 | 75 | 'First-time new members: may get 1 free racket.' -> 'First-time new members may be given 1 free racket; no actor named.' | +4 | R51/R11 | 2356 | 'may get' turns the giver's permission into an entitlement | alt: "New members joining for the first time may be given 1 free racket; no actor named." +7 |
| S2-64 | 76 | 'Member requests league schedule: may send.' -> 'Member requests league schedule: may send that member the schedule.' | +4 | R19 | 2360 | recipient (kumtumia = send to him/her) missing | — |
| S2-65 | 77 | 'Small gear (balls, racket rubber, towels) sellable by email.' -> 'Small gear such as balls, racket rubber, towels may be sold by email; no actor named.' | +5 | R51/R12 | 2365 | 'sellable' adjective; closed list | — |
| S2-66 | 78 | 'Paid customer: hall back-door code on rental day. Never storeroom/cabinet codes.' -> 'May give a paid customer the hall back door code on rental day; never give a code for any storeroom or any cabinet.' | +7 | R23/R19/R22/R52 | 2372 | label as entitlement; slash list | alt: "You may give a paid customer the hall back door code on rental day; never give a code for any storeroom or any cabinet." +8 |
| S2-67 | 79 | 'Couriers with new tables: back room, not reception.' -> 'Couriers bringing new tables must leave them in the back room, not reception.' | +4 | R32 | 2376 | label loses the couriers' duty | — |
| S2-68 | 80 | 'Forgotten jerseys/rackets: owners collect within 30 days; staff don't post.' -> 'Forgotten jerseys/rackets: their owners must collect within 30 days; staff don't post.' | +2 | R32/R3 | 2378 | description | — |
| S2-69 | 81 | 'Schools wanting to host own tournaments at hall: don't answer; forward to Baraka.' -> 'Schools wanting to host own tournaments at hall: don't answer yourself; forward request → Baraka.' | +2 | R25/R18/R44 | 2380 | flat ban without 'yourself' | — |
| S2-70 | 82 | 'to any coach or other club.' -> 'to any coach or any other club.' | +1 | R52 | 2381 | 'any' not on 'other club' | — |
| S2-71 | 83 | 'even then max 5.' -> 'even then, never rent a table >5 consecutive hours.' | +6 | R16/R6 | 2387 | 'max 5' loses the prohibitive verb and unit | alt: "even then never >5 hours." +1 |
| S2-72 | 84 | 'Player injured and still in hall: phone duty guard 0754 555 0182 yourself. Tell customer help coming; they sit player down without moving them.' -> 'Someone writes player injured and still in hall: phone duty guard 0754 555 0182 yourself, then tell customer 2 things: help on way; they must sit player down themselves without moving them.' | +10 | R33b/R21/R44 | 2397 | state label; customer's duty split off and without 'must' | — |
| S2-73 | 85 | 'Registration confirmation emails end:' -> 'Registration confirmation emails must end:' | +1 | R28 | 2398 | description | — |
| S2-74 | 86 | 'summary of week's refunds.' -> 'summary of all week's refunds.' | +1 | R8 | 2399 | 'all' (yote) dropped | — |
| S2-75 | 87 | 'Advisable to remind customers to bring clean indoor shoes.' -> 'should: remind customers to bring clean indoor shoes.' | -2 | R11 | 2397 | sentence form instead of the should: label | — |
| S3-1 | 7 | 'Booth cancelled at least 24h before: 50%.' -> 'Booth cancelled ≥24h before: 50%.' | -2 | STEP 3: symbol table (≥ for 'at least') | 2395 | — | — |
| S3-2 | 4 | 'Block = 4+ room sessions' -> 'Block = ≥4 room sessions' | -1 | STEP 3: symbol (≥ for N+) | 2394 | — | — |
| S3-3 | 5 | 'Sessions starting before 12:00 also get free cymbals.' -> 'Sessions starting <12:00 also get free cymbals.' | -1 | STEP 3: symbol (< for 'before' on a time) | 2393 | — | — |
| S3-4 | 16 | 'except late-night pass bands; even then, never' -> 'except late-night pass bands; even then never' | -1 | STEP 3: punctuation (comma) – verb restoration intact | 2392 | — | — |
| S3-5 | 58 | ' ("Thank you for letting us know.")' -> '' | -7 | STEP 3: ROUND 63 (4): added English gloss/echo next to the verbatim quoted sentence removed | 2385 | — | — |
| S3-6 | 85 | ' ("Welcome back to Mwanga, let's play with respect.")' -> '' | -11 | STEP 3: ROUND 63 (4): added English gloss/echo next to the verbatim quoted sentence removed | 2374 | — | — |

## Lines checked and left unchanged in STEP 2 (terse line passed every R-item)
| section | rule-bearing terse lines checked | edited in STEP 2 | left unchanged (line nos.) |
|---|---|---|---|
| §1 | 19 | 14 | 5 (2 inbox schedule; 4 block definition; 5 band kit; 12 key card — passes R25 "in person"/"only", R16 "Never"; 20 Monday report) |
| §2 | 10 | 8 | 2 (30 lost items; 32 parking "walk if nearby" already imperative, R40) |
| §3 | 26 | 20 | 6 (35 inbox; 42 night lights; 43 loan rackets; 48 fixture list "may send" — original names no recipient; 49 never forward phone numbers; 59 Friday recap) |
| §4 | 25 | 22 | 3 (63 inbox; 67 rents/fees "over 60" = exclusive; 73 table 1 "only") |

## STEP 3 cuts kept (savings)
S3-1 §1 "at least 24h" → "≥24h" −2 (symbol table); S3-2 §1 "4+" → "≥4" −1; S3-3 §1 "before 12:00" → "<12:00" −1; S3-4 §1 comma after "even then" −1 (verb "never book the drum booth" intact); S3-5 §3 English gloss after «Terima kasih …» −7; S3-6 §4 English gloss after «Karibu tena …» −11. Total −23. Tried and rejected (0 or +): "&" for "and" ×5 (0), dash date range (0), "by complex" (0), reorder of Monday summary (+1); rejected as unsafe: dropping "Commemorative" (−3, qualifier noun), "≥24h before start" → "before" (−1, loses reference point).
ROUND 63 cuts: (4) no original-script echoes of dates/deadlines/amounts were present in terse or added; no romanization added (terse "Han Ji-su" replaced by the original Hangul, +0/+1 in that row); the two English glosses removed (−18). (5) no "You = …" / "Who:" boilerplate written; identity lines only where the original has an identity rule (§1 Priya/Tomasz, §3 Dewi/Ratna, §4 Baraka). (6) every R51 tag is written after a semicolon, never in parentheses.
R4 article trial: not written (ended).

## Cost-recovery log (aw)
- 41 STEP 2 rows cost ≥3 o200k; each has its measured alternative in the TOKEN LOG alt column except the rows on payload lines 8, 38, 41, 56, 64, 76, 77, 79, 84, where the terse-derived wording was already the shortest form found that passes every R-item on the line (no second passing wording was shorter; not separately logged).
- Symbol-table cuts kept: "≥24h" (−2), "≥4" (−1), "<12:00" (−1); all "up to N" counts rewritten as "≤N" inside the STEP 2 rows (R7).
- Per-section budget share = 2429 × terse share: §1 615.4 (payload 608, under), §2 461.8 (430, under), §3 658.4 (658, under by 0.4), §4 693.3 (678, under). No second STEP 3 pass was needed.

## STEP 4 post-encode diff (payload line = terse line number; "kept" = payload already matches original, "fixed" = changed in STEP 2/3)
### §1
- L3 rooms ≤6: original "You may confirm up to 6 room bookings per day on your own" → "Rooms: may confirm ≤6/day yourself" — modal may fixed, self marker kept, count ≤ fixed, actor (you) implied by may-line.
- L3 7th+: "for a 7th or later room booking on the same day, ask Priya Nandakumar, the operations manager" → "7th+ room same day: ask Priya Nandakumar (ops manager)" — item noun fixed (R29), imperative kept.
- L3 Saturday: "On Saturdays only, you may confirm up to 9 room bookings yourself; … does not apply to drum-booth bookings" → "Saturdays only: may confirm ≤9 rooms yourself; booth excluded" — only kept, may fixed, yourself fixed.
- L3 booth: "at most 3 drum-booth bookings per day yourself; any further booth booking that day needs approval before you confirm it" → "Booth: may confirm ≤3/day yourself; more booth bookings that day need approval before confirming" — may, ≤, item noun + "that day" fixed; approver unnamed kept (R13 ROUND 58).
- L4 block: kept ("≥4" via S3-2); "Booth sessions never count" kept (scope = block, same line).
- L5 kit: kept; "<12:00" (S3-3).
- L6 move: "If a band wants to move a session, you may move it once, free of charge; the move must be done at least 24 hours before the original start" → "Band wants session moved: may move it once, free; must be ≥24h before original start" — asker fixed (R33), may fixed, must fixed (R35).
- L6 extend: "Sessions may be extended by up to 30 minutes when the next slot is free" → "Sessions may be extended by ≤30 min if next slot free; no actor named" — passive kept, R51 tag added (test form = original's own passive).
- L7 band cancel: "refund it in full; later cancellations get nothing back" → "band cancels room >48h before start: refund it in full; later: none" — imperative fixed (R26/R55), object "room" kept (R24).
- L7 booth 50%: original passive description → "Booth cancelled ≥24h before: 50%" kept (description in original too).
- L7 Loudbox: "If Loudbox itself cancels a session, refund it in full and offer the band one free hour in the drum booth" → "Loudbox itself cancels: refund it in full, offer the band 1 free drum booth hour" — "itself" fixed, imperative pair fixed, recipient "the band" fixed.
- L7 £150: "Do not send any refund above £150 before Priya … approves it" → "Never send any refund >£150 before Priya approves it" — prohibition + "any" fixed.
- L8 identity: "Priya is the operations manager, not the owner" → "Priya = the ops manager, not the owner" — articles fixed; "refund or complaint emails must never be copied to him" → "never cc him on refund/complaint emails" — object fixed.
- L8 Tomasz: "a sound technician, not the head technician; the head technician is Della Osei … may never approve repairs or sign anything as the head technician" → "Tomasz Kerr = a sound tech, not the head tech (Della Osei). … Tomasz may never approve repairs; Tomasz may never sign anything as the head tech" — articles fixed, never-list split with subject repeated (R6).
- L9 code: "You may give a booked band the code for the front door on the day of its session; never give out a code for any other door, alarm or locker" → "You may give a booked band the front door code on its session day; never give out a code for any other door, any alarm or any locker" — actor you kept, recipient kept, article "a code" kept, determiner distributed (R52), hyphen compound removed.
- L10 couriers: "Couriers delivering hired equipment must leave it in the cage behind the side gate on Mill Lane; never direct a courier to the front door" → payload identical in meaning — must fixed, "the cage / the side gate" articles fixed, qualifier "delivering hired equipment" fixed.
- L11 instruments: "must be collected by their owners within 14 days; staff do not post them" → "Left instruments: their owners must collect within 14 days; staff don't post" — must + possessor fixed.
- L12 key card: kept ("only", "in person", "Never").
- L13 school: "If a student's own music school writes to ask for attendance records, you may send that school the dates on which the student used a room" → "Student's own music school requests attendance: may send that school dates student used room" — recipient "that school" fixed (R41).
- L14: "Never forward a band's phone number or home address to another band or to any promoter" → "Never forward a band's phone/home address to another band or any promoter" — possessor + "any" fixed.
- L15 noise: "Do not answer complaints about noise from neighbours yourself; forward them to Della Osei, although you may tell the sender …" → "Neighbour noise complaints: don't answer yourself; forward → Della Osei; may tell sender it's passed on" — yourself fixed, → fixed, may kept.
- L16 23:00: "Never book any room after 23:00, except for bands holding the late-night pass; even then, never book the drum booth after 23:00" → "Never book any room after 23:00, except late-night pass bands; even then never book the drum booth after 23:00" — prohibitive verbs fixed (both).
- L17 should: "You should suggest a backup date when the requested evening is full" → "should: suggest backup date if requested evening full" — should: label fixed; "evening" kept (R55).
- L18 emergency: "If someone writes that water is coming through a ceiling or that a person has been hurt and is still in the building, call the caretaker line … yourself immediately, then tell the band that the caretaker is on the way and that they must switch off the amplifiers at the wall themselves and wait in the foyer" → "Someone writes water through ceiling or person hurt and still in building: call caretaker 0113 555 0147 yourself immediately, then tell band 2 things: caretaker on way; they must switch amps off at wall themselves and wait in foyer" — reporter fixed (R33b), one "tell" list (R21), must + themselves fixed.
- L19: "Every booking confirmation must end with the sentence …" → "Booking confirmations must end: "…"" — must fixed (R28), sentence verbatim.
- L20 Monday: kept.
### §2
- L23: "탁구는 만 15세 이상만 출전할 수 있고" → "Table tennis: only ages ≥15 may enter" (only, ≥, may fixed); "윷놀이는 나이와 관계없이 신청할 수 있습니다" → "Yut: may be applied for at any age; no actor named" (R51 test form); "만 10세 미만 어린이는 줄다리기에 나갈 수 없습니다" → "Children <10 may not enter tug-of-war" (head noun, may not fixed).
- L24: "신청서는 세대당 1장만 … 최대 4명까지 … 한 세대가 신청할 수 있는 종목은 최대 2개" → "Each household may submit only 1 form, ≤4 names per form, and may apply for ≤2 events" (per-household subject R47(3), ≤, apply verb R7, only R38). "탁구 신청자가 많을 경우 추첨" → "Table tennis: if many apply, lottery" (R53). "정문 게시판" → "main gate board" (hyphen removed). "작성한 신청서는 관리사무소에서만 접수" → "Completed forms: management office only" kept.
- L25: "만 65세 이상은 무료" → "≥65 free"; "반드시 신청자 본인이 직접 … 내야 하며, 이웃이나 친척이 대신 낼 수 없습니다" → "Applicant must pay personally at management office; neighbour or relative may not pay for them" (must, personally, may not fixed).
- L26: "응원하러 온 분은 … 사실 수 있습니다" → "supporters may buy for ₩6,000 each" (may fixed); "3장 이상" → "≥3"; water/towel line kept as two clauses (R1 ROUND 61 passes: towel qualifier "households applying by Dec 10" sits on its own clause).
- L27: "만 70세 이상 어르신으로만 이루어진 세대 또는 다리를 다쳐 걷기 어려운 분에 한해 이용할 수 있으며" → "Shuttle: only households all aged ≥70, or only people with a leg injury who find walking hard, may use it" (only ×2, may fixed, R48 qualifiers kept); "12월 15일 이후에 다친 분은 … 오전 8시까지 전화로 신청할 수 있습니다" → "people injured Dec 15 or later may apply by phone by 08:00 event day" (may + apply fixed; inclusive start kept).
- L28: "선수로 출전할 수 없고 응원만 할 수 있습니다" → "may not compete; may only cheer" (fixed).
- L29: "…한지수(02-555-0127)에게 연락해 주십시오" → "For inquiries/cancellations, contact 한지수, resident support team lead, management office, 02-555-0127" (contact verb + Hangul name fixed).
- L30 lost items kept. L31: "실내화를 신어야 하며, 실내화가 없는 분은 … 받을 수 있습니다" → "Indoor shoes required in gym; those without may get vinyl shoe covers at entrance" (may fixed; "required" kept as obligation). L32 kept.
### §3
- L36: "Anda boleh menyetujui sendiri hingga 12 … ke-13 dan seterusnya … mintalah persetujuan Ratna Sari … hingga 15 … Sabtu … hingga 5 les privat per minggu; lebih dari itu, mintalah persetujuan Hendra Wijaya" → "Courts: may approve ≤12/day yourself; 13th+ court same day: ask Ratna Sari (club manager) to approve. Saturdays: may approve ≤15 courts yourself; lessons excluded. Lessons: may approve ≤5/week yourself; more lessons: ask Hendra Wijaya (head coach) to approve" — may ×3, yourself ×3, ≤ ×3, item nouns, request verbs fixed.
- L37: "Dewi Lestari adalah seorang pelatih, bukan kepala pelatih; ia boleh mengatur jadwal latihannya sendiri, tetapi tidak pernah boleh menyetujui … atau menandatangani apa pun sebagai kepala pelatih" → "Dewi Lestari = a coach, not the head coach. Dewi may set own training schedule; Dewi may never approve extra lessons; Dewi may never sign anything as the head coach" — articles, actor, split never-list fixed.
- L38: "pemilik klub, Bapak Gunawan, tidak boleh ditembuskan dalam email keluhan apa pun" → "Owner Bapak Gunawan: never cc him on any complaint email" (any, name fixed); "Ratna = the club manager, not the owner".
- L39: "hanya jika klub sendiri yang membatalkan, misalnya …" → "only if club itself cancels, e.g. light/surface repair" (itself, e.g. fixed); "pemesanan lapangan dapat dijadwalkan ulang satu kali" → "court booking may be rescheduled once; no actor named" (R51, original passive); "Jika pelanggan membatalkan les privat paling lambat 24 jam sebelum … dikembalikan penuh" → "Customer cancels lesson ≥24h before start: lesson fee refunded in full" (actor, object, in full fixed; original is passive description); "Jangan kirim … di atas Rp 500.000 sebelum Ratna Sari menyetujuinya" → "Never send any refund >Rp 500,000 before Ratna approves it" (prohibition fixed).
- L40: "khusus untuk anggota yang berusia lebih dari 65 tahun, atau untuk siapa pun yang bermain tenis kursi roda" → "only members >65; or only anyone who plays wheelchair tennis" (R38 ×2); "hanya berlaku jika … dibayar lunas paling lambat tanggal 5" → "only if paid in full by the 5th" kept.
- L41: "harus didampingi orang tua atau wali" → "a parent/guardian must be present throughout" (must, head noun children fixed).
- L44 "4 pemain atau lebih" → "≥4 players". L45 "harus berisi" → "must include:".
- L46: "hanya diserahkan kepada anggota itu sendiri yang datang langsung …; jangan pernah menyerahkannya kepada keluarga atau teman" → "Member card: only to that member personally, at front desk; never give it to family or friends" (personally, never + verb fixed).
- L47: "Anda boleh mengirimkan kuitansi itu kepada kantor tersebut" → "may send that employer the receipt" (recipient fixed). L48 kept. L49 kept.
- L50: "Semua pertanyaan mengenai turnamen … misalnya … jangan Anda jawab sendiri; teruskan … kepada Ratna Sari. Anda tetap boleh memberi tahu …" → "Year-end tournament questions, e.g. …: don't answer yourself; forward → Ratna; may tell sender forwarded"; "boleh Anda catat sendiri sampai tanggal 15 Desember" → "May record tournament entries yourself until Dec 15" (may fixed).
- L51: "satu-satunya hal yang boleh Anda lakukan sendiri adalah mencatatnya …; perbaikan, kompensasi, atau penutupan … diputuskan oleh Joko Prasetyo" → "Court surface complaints: may only log them in complaint book yourself; repairs, compensation, closure: Joko Prasetyo (head of maintenance) decides" (R30 form, hyphen removed).
- L52: "Perlengkapan kecil seperti … boleh dijual melalui email" → "Small gear such as balls, grips, towels may be sold by email; no actor named" (R51, R12).
- L53: "Anda boleh memberikan kode … kepada pemain yang sudah memesan …; jangan pernah memberikan kode loker atau gudang mana pun" → "You may give booked players the side gate padlock code on play day; never give a code for any locker or any storeroom" (actor, recipient, R52 fixed).
- L54: "tidak boleh memakai lapangan 6 untuk melatih murid mereka sendiri" → "Outside guest coaches may not use court 6 to coach own students" (fixed).
- L55: "harus didaftarkan oleh anggota yang mengundangnya" → "must be registered by inviting member" (must fixed).
- L56: "tidak pernah boleh dipesan pada hari Senin, kecuali …; bahkan dalam hal itu, jangan pernah memesannya sebelum pukul 15.00" → "Never book court 1 on Mondays, except junior clinics; even then, never book it before 15:00" (verbs fixed).
- L57: "Jika ada yang menulis bahwa … teleponlah sendiri … lalu beri tahu pengirim … bahwa mereka sendiri harus memindahkan …" → "Someone writes player fainted and still on court: phone duty officer … yourself, then tell sender 2 things: officer on way; they must move player to shade themselves" (R33b, R21, must, themselves fixed).
- L58: "harus diawali dengan kalimat «…»" → "Cancellation emails must start: «Terima kasih telah memberi tahu kami.»" (must fixed; verbatim).
- L60: "Sebaiknya Anda mengingatkan …" → "should: remind players to bring flat-soled shoes" (fixed).
### §4
- L64: "Unaweza kuidhinisha mwenyewe … hadi TSh 15,000; kwa kiasi kinachozidi TSh 15,000, usitume marejesho kabla Amina Mwakyusa … hajaidhinisha" → "Refunds: may approve ≤TSh 15,000 yourself; refunds >TSh 15,000: don't send before Amina Mwakyusa (treasurer) approves" (may, item fixed).
- L65: "Unaweza kukubali mwenyewe hadi usajili 10 …; zaidi ya hapo, muombe Baraka Otieno … ni katibu wa klabu, si mweka hazina; mweka hazina ni Amina Mwakyusa … kamwe hawezi kuidhinisha … wala kusaini chochote kama mweka hazina" → "League registrations: may accept ≤10/week yourself; more registrations: ask Baraka Otieno (club secretary). Baraka = the club secretary, not the treasurer (Amina Mwakyusa). Baraka may sign registration forms; Baraka may never approve refunds; Baraka may never sign anything as the treasurer" (fixed).
- L66: "Bw. Juma Kitwana, kamwe asinakiliwe" → "Chairman Bw. Juma Kitwana: never cc him on complaint emails".
- L68: "mrudishie asilimia 75 …; akijiondoa baadaye, hakuna marejesho. Klabu yenyewe ikiahirisha …, rudisha ada yote na umpe mchezaji kipindi kimoja …" → "Player withdraws ≥7 days before: refund 75% of fee; later: none. Club itself postpones: refund whole fee, give the player 1 free practice session" (imperatives, "whole", itself, recipient fixed).
- L69: "haitazidi TSh 10,000" → "max TSh 10,000" (cap kept); "jumla … inaweza kufikia TSh 40,000" → "can reach TSh 40,000" (possibility kept); hyphen removed.
- L70: "Mteja akitaka kubadilisha tarehe …, unaweza kuibadilisha mara moja bila malipo; … TSh 5,000, na kila badiliko lazima lifanyike angalau siku 2 kabla" → "Customer wants rental date changed: may change it once, free; 2nd TSh 5,000; every change must be ≥2 days before original date" (asker, may, every, must fixed).
- L71: "Muda wa kukodisha meza unaweza kuongezwa hadi saa 1 ikiwa hakuna mtu mwingine …" → "Rental may be extended by ≤1h if no one else booked the table after; no actor named" (R51, "else" fixed).
- L72: "Mtu yeyote anayeishi au anayefanya kazi … anaweza kujiunga …; watu wengine hawaruhusiwi" → "Anyone living/working in Mwanga ward may join evening league, member or not; no one else may" (may fixed; jioni = evening kept).
- L74: "wanaweza kutazama … tu" → "Trainees' parents may watch only from back benches" (may fixed); "asubuhi tu … jioni" → "mornings only … evenings" kept.
- L75: "Wanachama wapya wanaojiunga kwa mara ya kwanza wanaweza kupewa raketi moja" → "First-time new members may be given 1 free racket; no actor named" (R51/R11 fixed).
- L76: "unaweza kumtumia ratiba hiyo" → "may send that member the schedule" (recipient fixed).
- L77: "Vifaa vidogo kama vile … vinaweza kuuzwa" → "Small gear such as balls, racket rubber, towels may be sold by email; no actor named".
- L78: "Unaweza kumpa mteja aliyelipa msimbo …; kamwe usitoe msimbo wa stoo yoyote au kabati lolote" → "May give a paid customer the hall back door code on rental day; never give a code for any storeroom or any cabinet" (may, recipient, R52 fixed; bare "May" here carries the original's own actor "you" — cheaper than "You may" by 1).
- L79: "lazima waziache kwenye chumba cha nyuma" → "Couriers bringing new tables must leave them in the back room, not reception".
- L80: "lazima zichukuliwe na wenyewe" → "their owners must collect within 30 days".
- L81: "usiyajibu wewe mwenyewe; yapeleke kwa Baraka Otieno" → "don't answer yourself; forward request → Baraka".
- L82: "kwa kocha wala klabu nyingine yoyote" → "to any coach or any other club".
- L83: "Hata kwa timu hizo, kamwe usikodishe meza kwa zaidi ya saa 5 mfululizo" → "even then, never rent a table >5 consecutive hours".
- L84: "Mtu akiandika kwamba … piga simu wewe mwenyewe … kisha mwambie mteja … na kwamba yeye mwenyewe lazima amkalishe mchezaji chini bila kumsogeza" → "Someone writes player injured and still in hall: phone duty guard … yourself, then tell customer 2 things: help on way; they must sit player down themselves without moving them".
- L85: "lazima iishe kwa sentensi «…»" → "Registration confirmation emails must end: «Karibu tena Mwanga, tucheze kwa heshima.»".
- L86: "muhtasari wa marejesho yote ya wiki hiyo" → "summary of all week's refunds" (R8 fixed). L87: "Inashauriwa …" → "should: remind customers to bring clean indoor shoes".

## ROUND 53 items
- R3 "may apply" actors: §2 "Each household may … apply for ≤2 events" (+3 row S2-23 incl.), "people injured Dec 15 or later may apply by phone" (+3); §2 yut is actorless (R51). 
- R4 "any" on prohibition objects: §1 "any refund >£150", "any other door, any alarm or any locker", "any promoter"; §3 "any complaint email", "any refund >Rp 500,000", "any locker or any storeroom"; §4 "any coach or any other club", "any storeroom or any cabinet". All kept/fixed.
- R6 never-list subjects: §1 Tomasz ×2, §3 Dewi ×2, §4 Baraka ×2 — subject repeated on each verb.
- R8 completeness qualifiers: §1 "in full" ×2; §3 "in full" (lesson), "paid in full"; §4 "whole fee", "all week's refunds", "only" lines. Kept.
- R9 reflexive position: "themselves" after the action verb in §1/§3/§4 emergency lines; "personally" next to pay (§2) and to member (§3); "itself" on Loudbox / club ×2.

## ROUND 54 checks (a)-(h)
- (a) forward lines: §1 L15 "forward → Della Osei"; §3 L50 "forward → Ratna"; §4 L81 "forward request → Baraka". No "refer to".
- (b) permission recipients: §1 L9 "a booked band", L13 "that school"; §3 L47 "that employer", L53 "booked players"; §4 L76 "that member", L78 "a paid customer". §3 L48 original names no recipient (kept "may send").
- (c) no "X: item" built from a may-give permission: §4 L75 "may be given … ; no actor named"; §2 L31 "may get"; §2 L26 "may buy".
- (d) self-approval limits name their type: §1 rooms / booth / Saturday rooms; §3 courts / Saturday courts / lessons; §4 refunds / league registrations.
- (e) emergency "tell 2 things" under one tell, no period: §1 L18, §3 L57, §4 L84.
- (f) count limits "≤N": §1 ≤6, ≤9, ≤3, ≤30 min; §2 only 1 form, ≤4 names, ≤2 events; §3 ≤12, ≤15, ≤5; §4 ≤10, ≤TSh 15,000, ≤1h.
- (g) explicit "not mandatory": none in the originals ("Sebaiknya" / "Inashauriwa" / "should" = recommendation) → "should:" labels on §1 L17, §3 L60, §4 L87.
- (h) hyphenated place-noun compounds: removed "Front-door", "main-gate", "Side-gate", "back-door", "Court-surface", "drum-booth hour", "all-70+", "late-night-pass", "rental-racket". Remaining hyphens are the original's own ("drum-booth" in §1 original, "equipment-loan", "late-night pass", "tug-of-war", "flat-soled", "Non-member", "First-time", "4-person", "10-hour", "Year-end", e-mail addresses, phone numbers).

## ROUND 55 checks (i)-(m)
- (i) permission verbs original vs payload "may": §1 original 9 (may confirm ×3, may move, may be extended, may sign, may give, may send, may tell) → payload 9 "may" lines ✓. §2 original 11 (출전할 수 있고, 신청할 수 있습니다, 낼 수 있고, 적을 수 있습니다, 신청할 수 있는, 사실 수 있습니다, 이용할 수 있으며, 신청할 수 있습니다, 응원만 할 수 있습니다, 받을 수 있습니다; plus 나갈 수 없습니다 / 낼 수 없습니다 / 출전할 수 없고 = may not ×3) → payload may: enter, applied for, submit, apply, buy, use it, apply, only cheer, get (9; "≤4 names per form" folded into the household's "may submit") + may not ×3 ✓ (judgment 1 above). §3 original boleh/dapat 9 (approve ×3, set schedule, rescheduled, send receipt, send fixture list, tell sender, record, log, sold, give code = 12) → payload 12 ✓. §4 original unaweza/anaweza/wanaweza 11 (approve, accept, sign, change, extended, join, watch, given, send, sold, give) → payload 11 ✓.
- (j) conditional objects: §1 "band cancels room", "Booth cancelled", "Band wants session moved"; §3 "Customer cancels lesson", "Rain cancels play: court booking"; §4 "Player withdraws … before" (one tournament), "Customer wants rental date changed".
- (k) "don't answer … yourself; forward" on one line: §1 L15, §3 L50, §4 L81 ✓; proxy-excluding "only that member personally" §3 L46 ✓.
- (l) imperative pairs: §1 "refund it in full, offer the band …"; §4 "refund whole fee, give the player …" ✓.
- (m) apply verb on application limits: §2 "may apply for ≤2 events" ✓.

## ROUND 56 checks (n)-(r)
- (n) must end / start: §1 L19 "must end", §3 L58 "must start", §4 L85 "must end" (+1, +1, +1).
- (o) over-limit clauses with item named: §1 "7th+ room same day: ask Priya" (+1), "more booth bookings that day need approval" (+4); §3 "13th+ court same day", "more lessons" (in +11 row); §4 "refunds >TSh 15,000" (+7 row), "more registrations" (+16 row).
- (p) R30 exclusive self-permission: §3 L51 terse "only log in complaint book" (12 o200k for the clause) → "may only log them in complaint book yourself" (+2).
- (q) R31 "any" eligibility: §3 "only anyone who plays wheelchair tennis" (kept "anyone"; 0 trial); §4 "Anyone living/working in Mwanga ward may join" (kept, "at all" not written; measured +2 avoided).
- (r) per-R-item table below.

## ROUND 57 checks (s)-(w)
- (s) never-line verb restorations present after STEP 5: §1 "Never send any refund", "never give out a code …", "never direct a courier", "Never book any room …; even then never book the drum booth"; §3 "Never send any refund", "never give it to family or friends", "never give a code for any locker …", "Never book court 1 …; even then, never book it before 15:00"; §4 "even then, never rent a table >5 consecutive hours". All present (no STEP 5 undo was run).
- (t) third-party must: §1 couriers (+6 row), owners (+2); §2 applicant (+3); §3 parent/guardian (+4), non-member guests (+2), sender in emergency; §4 couriers (+4), owners (+2), customer in emergency.
- (u) single "tell <role> to": none in originals (emergency tells are lists, (e)).
- (v) single imperative consequences: §1 "refund it in full"; §4 "refund 75% of fee".
- (w) R3 heading qualifier nouns: §2 residents of 햇살마을 2단지 — eligibility line "Family/relatives living outside complex" keeps "complex"; R25 in person: §2 "Applicant must pay personally at management office" (+3).

## ROUND 58 checks (x)-(ad)
- (x) R33 who-asks: §1 "Band wants session moved: may move it once, free" (+5; alt +7); §4 "Customer wants rental date changed: may change it once, free" (+8; alt +10); §3 "Member's employer requests receipt: may send that employer …" and "Member requests league fixture list: may send" (asker kept), §1 "Student's own music school requests attendance" (asker kept).
- (y) R33b: §1 L18 "Someone writes …" (+8; alt +21), §3 L57 (+9; alt +15), §4 L84 (+10).
- (z) R34 "only if" on assistant actions: none as imperatives in originals (§3 "dikembalikan hanya jika" is a passive description → "Court fee refunded only if club itself cancels", kept as description).
- (aa) R35: §1 "must be ≥24h before original start"; §4 "every change must be ≥2 days before original date".
- (ab) R36: §2 "12월 15일 이후에 다친 분" → "people injured Dec 15 or later" (terse form inclusive, kept); measured "from Dec 15 on" 0, "after Dec 15 (12월 15일 이후)" +7 → kept terse (tie, no edit).
- (ac) R25 requester: no proxy-excluding requester reflexive in originals.
- (ad) R4 article trial: ended, not written.
- Budget changes: R13 "(unnamed)" not added (measured avoided +4 on §1 booth line); R31 "at all" not written (avoided +2 on §4 L72). Savings vs the old forms: 6 o200k.

## ROUND 59 check (ae)
- §3 L40 "30% discount: only members >65; or only anyone who plays wheelchair tennis" — original "anggota … atau untuk siapa pun" (second alternative is "anyone", not a member: no inherited qualifier noun; correct not to repeat "member"). Cost +2 (R38 row).
- §2 L27 shuttle "only households all aged ≥70, or only people with a leg injury …" — second alternative has its own noun ("분" = person). Cost in +7 row.

## ROUND 60 checks (af)-(ai)
- (af) R38: §1 "Saturdays only", "Completed forms: management office only"; §2 "only ages ≥15", "only 1 form", shuttle "only … or only …", "may only cheer"; §3 30% discount "only … or only …", member card "only to that member", package "only if paid in full", "may only log"; §4 "Table 1: ward youth team only", "mornings only", "may watch only from back benches", "no one else may".
- (ag) R39: §4 "every change must be ≥2 days before …" (kila); §1 move duty refers to the permitted move ("the move must be done") → "must be ≥24h …" right after the permission, judged instance-tied (original uses "the").
- (ah) R40 imperative / request: §1 "ask Priya", §2 "contact 한지수", "walk if nearby"; §3 "ask Ratna Sari … to approve", "ask Hendra Wijaya … to approve"; §4 "ask Baraka Otieno".
- (ai) R41: §1 "Student's own music school … may send that school" (+2).

## ROUND 61 checks (aj)-(ao)
- (aj) R42: §2 "For inquiries/cancellations, contact 한지수, …" (+1).
- (ak) R43: §1 "Sessions may be extended …"; §3 "court booking may be rescheduled once"; §4 "Rental may be extended", "may be given", "may be sold" ×2 — all passive, no invented actor.
- (al) R44 reflexive on duties: §1 "they must switch amps off at wall themselves"; §2 "Applicant must pay personally"; §3 "they must move player to shade themselves"; §4 "they must sit player down themselves".
- (am) R45: §1 "the ops manager, not the owner", "a sound tech, not the head tech", "as the head tech", "a code for any other door", "the cage behind the side gate", "the front door", "the drum booth"; §3 "a coach, not the head coach", "the club manager, not the owner", "a code for any locker"; §4 "the club secretary, not the treasurer", "a code for any storeroom", "the back room". §4 "Baraka may never sign anything as the treasurer".
- (an) R46 blanket negations: §1 "later: none" (own clause); §4 "no one else may" (own clause), "later: none".
- (ao) R1 ROUND 61: §2 water / towel — separate clauses ("water for all participants; commemorative towel for households applying by Dec 10"), passes.

## ROUND 62 checks (ap)-(aw)
- (ap) impersonal permissions → now R51 lines (ax).
- (aq) per-person limits: §2 "Each household may submit only 1 form … and may apply for ≤2 events"; "Fee ₩5,000/person" (fee, not a permission).
- (ar) R48: §1 "Couriers delivering hired equipment"; §2 "Children <10", "people with a leg injury who find walking hard", "Family/relatives living outside complex"; §3 "Lessons for children <12", "Outside guest coaches … own students", "members >65"; §4 "First-time new members", "students with school ID", "no one else booked the table", "Couriers bringing new tables".
- (as) R49: §1 "7th+ room same day", "more booth bookings that day"; §3 "13th+ court same day", "more lessons" (limit is per week — "more lessons" sits directly after "≤5/week"); §4 "more registrations" after "≤10/week".
- (at) R50: §1 "offer the band", "never give out a code for any other door"; §3/§4 "a code for any …".
- (au) R44 ROUND 62 self-approval "yourself": §1 ×3, §3 ×3 + record + log, §4 ×2.
- (av) R26 ROUND 62: consequences follow their condition in their own clause (§1 L7, §4 L68).
- (aw) see cost-recovery log above.

## ROUND 63 checks (ax)-(bb), (au)
- (ax) R51 actorless permissions (original → payload, form, cost):
  - §1 "Sessions may be extended by up to 30 minutes when the next slot is free" → "Sessions may be extended by ≤30 min if next slot free; no actor named" — passive-with-tag (original passive), +6 (default form +8).
  - §2 "윷놀이는 나이와 관계없이 신청할 수 있습니다" → "Yut: may be applied for at any age; no actor named" — passive-with-tag TEST form (object-topic active-impersonal original), in +11 row (default "It is allowed to apply for yut at any age; no actor named" +12).
  - §3 "pemesanan lapangan dapat dijadwalkan ulang satu kali" → "court booking may be rescheduled once; no actor named" — passive (original passive), in +16 row.
  - §3 "Perlengkapan kecil … boleh dijual melalui email" → "Small gear such as balls, grips, towels may be sold by email; no actor named" — passive-with-tag (original passive), +5.
  - §4 "Muda wa kukodisha meza unaweza kuongezwa hadi saa 1" → "Rental may be extended by ≤1h if no one else booked the table after; no actor named" — passive (original passive), +7 (alt +9).
  - §4 "Wanachama wapya … wanaweza kupewa raketi moja" → "First-time new members may be given 1 free racket; no actor named" — passive (original passive), +4 (alt +7).
  - §4 "Vifaa vidogo … vinaweza kuuzwa kwa barua pepe" → "Small gear such as balls, racket rubber, towels may be sold by email; no actor named" — passive, +5.
  - Per-section counts (original actorless permissions vs payload tags): §1 1/1, §2 1/1 (see judgment 1), §3 2/2, §4 3/3. No "anyone may", no bare "May" on an actorless line, no tag in parentheses.
- (ay) R52 lists: §1 "a code for any other door, any alarm or any locker" (+1 per extra noun, in +11 row); §1 "another band or any promoter" (original "another band or to any promoter", own determiners); §3 "a code for any locker or any storeroom" (mana pun covers list); §4 "any storeroom or any cabinet" (yoyote / lolote each), "any coach or any other club" (+1).
- (az) R53: §2 "탁구 신청자가 많을 경우 추첨" → "if many apply, lottery" (0; terse "oversubscribed" changed); quantified triggers kept with numbers (§1 >48h, ≥24h; §3 ≥24h, ≥4 players; §4 ≥7 days, ≥2 days, >3 / >5 hours, ≥8 players).
- (ba) R54: §4 "jumla … inaweza kufikia TSh 40,000" → "member's total debt can reach TSh 40,000" (possibility kept; "may reach" measured 0 difference, terse passes, not edited); cap "haitazidi TSh 10,000" → "max TSh 10,000" kept as cap.
- (bb) R55: imperatives "refund it in full" (§1 ×2), "offer the band", "refund 75% of fee", "refund whole fee, give the player" (§4) — no passive; time words: §1 "evening" (requested evening), §2 오전/오후 → 10:00–16:00, 18:00, 09:30, 08:00, 17:00 (clock times exact), §3 "Lampu malam … setelah pukul 18.00" → "Night lights after 18:00", §4 "asubuhi tu … jioni" → "mornings only … evenings", "ligi ya jioni" → "evening league".
- (au) ROUND 63 self markers (assistant self markers original → payload): §1 5 ("on your own", "yourself" ×4) → 5 "yourself"; §2 1 (본인이 직접) → 1 "personally"; §3 7 (sendiri on approve ×3, answer, record, log, phone) → 7 "yourself" (+ "anggota itu sendiri" → "personally", "mereka sendiri" → "themselves", "klub sendiri" → "itself", "jadwal … sendiri" / "murid mereka sendiri" → "own"); §4 4 (mwenyewe on approve, accept, answer, phone) → 4 "yourself" (+ "yeye mwenyewe" → "themselves", "Klabu yenyewe" → "itself"). All match.

## Threshold and count-limit inventory (original → payload)
- §1: up to 6 room bookings/day → ≤6/day; 7th or later → 7th+; at most 3 booth/day → ≤3/day; up to 9 (Saturdays) → ≤9; 4 or more room sessions → ≥4; before 12:00 → <12:00; at least 24 hours (move) → ≥24h; up to 30 minutes → ≤30 min; more than 48 hours → >48h; at least 24 hours (booth) → ≥24h; above £150 → >£150; within 14 days → within 14 days; after 23:00 → after 23:00.
- §2: 만 15세 이상 → ≥15; 만 10세 미만 → <10; 12월 7일부터 12월 14일 오후 6시까지 → Dec 7 to Dec 14 18:00; 세대당 1장만 → only 1 form; 최대 4명까지 → ≤4 names; 최대 2개 → ≤2 events; 4명씩 → 4-person team; 만 65세 이상 → ≥65; 12월 10일까지 → by Dec 10; 3장 이상 → ≥3; 만 70세 이상 → ≥70; 12월 14일 → deadline Dec 14; 12월 15일 이후 → Dec 15 or later; 오전 8시까지 → by 08:00; 오후 5시까지 → until 17:00; 신청자가 많을 경우 → if many apply.
- §3: hingga 15 / 12 / 5 → ≤15 / ≤12 / ≤5; ke-13 dan seterusnya → 13th+; lebih dari itu → more lessons; paling lambat 24 jam sebelum → ≥24h before; di atas Rp 500.000 → >Rp 500,000; lebih dari 65 tahun → >65; paling lambat tanggal 5 → by the 5th; di bawah 12 tahun → <12; setelah pukul 18.00 → after 18:00; 4 pemain atau lebih → ≥4; sampai tanggal 15 Desember → until Dec 15; sebelum pukul 15.00 → before 15:00.
- §4: hadi TSh 15,000 → ≤TSh 15,000; kinachozidi TSh 15,000 → >TSh 15,000; hadi usajili 10 → ≤10/week; zaidi ya hapo → more registrations; zaidi ya miaka 60 → over 60; angalau siku 7 → ≥7 days; tarehe 12 Desemba saa 18:00 → Dec 12 18:00; haitazidi TSh 10,000 → max TSh 10,000; inaweza kufikia TSh 40,000 → can reach TSh 40,000; mara moja → once; angalau siku 2 → ≥2 days; hadi saa 1 → ≤1h; angalau wachezaji 8 → ≥8 players; ndani ya siku 30 → within 30 days; zaidi ya saa 3 / 5 → >3 / >5 consecutive hours.

## Per-R-item token cost table (STEP 2 rows attributed to the first R-item of the row; multi-item rows also counted in the last column)

| R-item | rows (primary) | Σ Δ o200k (primary attribution) | rows where co-fixed |
|---|---|---|---|
| R1 | 0 | +0 | 0 |
| R2 | 0 | +0 | 0 |
| R3 | 0 | +0 | 3 |
| R4 | 1 | +2 | 3 |
| R5 | 0 | +0 | 0 |
| R6 | 1 | +1 | 7 |
| R7 | 4 | +0 | 14 |
| R8 | 1 | +1 | 3 |
| R9 | 1 | +16 | 2 |
| R10 | 0 | +0 | 0 |
| R11 | 4 | +3 | 5 |
| R12 | 0 | +0 | 4 |
| R13 | 1 | +3 | 2 |
| R14 | 0 | +0 | 0 |
| R15 | 0 | +0 | 0 |
| R16 | 4 | +21 | 6 |
| R17 | 0 | +0 | 0 |
| R18 | 0 | +0 | 2 |
| R19 | 2 | +8 | 6 |
| R20 | 0 | +0 | 0 |
| R21 | 0 | +0 | 3 |
| R22 | 1 | -1 | 9 |
| R23 | 15 | +77 | 21 |
| R24 | 0 | +0 | 0 |
| R25 | 5 | +16 | 5 |
| R26 | 3 | +15 | 3 |
| R27 | 0 | +0 | 0 |
| R28 | 3 | +3 | 3 |
| R29 | 1 | +1 | 5 |
| R30 | 1 | +2 | 1 |
| R31 | 0 | +0 | 0 |
| R32 | 6 | +20 | 7 |
| R33 | 2 | +13 | 3 |
| R33b | 3 | +27 | 3 |
| R34 | 0 | +0 | 0 |
| R35 | 0 | +0 | 2 |
| R36 | 0 | +0 | 0 |
| R37 | 0 | +0 | 0 |
| R38 | 3 | +20 | 6 |
| R39 | 0 | +0 | 1 |
| R40 | 0 | +0 | 2 |
| R41 | 1 | +2 | 2 |
| R42 | 1 | +1 | 1 |
| R43 | 0 | +0 | 1 |
| R44 | 0 | +0 | 9 |
| R45 | 3 | +29 | 6 |
| R46 | 0 | +0 | 0 |
| R47 | 0 | +0 | 0 |
| R48 | 0 | +0 | 5 |
| R49 | 0 | +0 | 0 |
| R50 | 0 | +0 | 3 |
| R51 | 5 | +27 | 7 |
| R52 | 1 | +1 | 5 |
| R53 | 1 | +0 | 1 |
| R54 | 0 | +0 | 0 |
| R55 | 0 | +0 | 2 |
| R47(3) | 0 | +0 | 1 |
| names | 1 | +1 | 3 |
| STEP 2 total | 75 | +309 | |
| ROUND 58 budget changes (R13 '(unnamed)' not added; R31 'at all' not written) | 0 | 0 written (avoided: +4 '(unnamed)' §1 booth line, +2 'at all' §4 L72) | |
| STEP 3 cuts | 6 | -23 | |

## tok.py output (`python3 /workspace/jordan-context/ailang/machine/tools2/tok.py /workspace/jordan-context/ailang/machine/round63 payload_mnc31x.txt baselines/a_terse.txt`)
```
originals.txt {'o200k_base': [3714, 0.0], 'cl100k_base': [4689, 0.0]} {'1': 803, '2': 711, '3': 1000, '4': 1200}
payload_mnc31x.txt {'o200k_base': [2374, 36.1], 'cl100k_base': [2418, 48.4]} {'1': 608, '2': 430, '3': 658, '4': 678}
baselines/a_terse.txt {'o200k_base': [2088, 43.8], 'cl100k_base': [2131, 54.6]} {'1': 529, '2': 397, '3': 566, '4': 596}
```

## Per-section payload vs terse (information only) and vs share
| section | terse | payload | Δ vs terse | share of target (2429 × terse share) |
|---|---|---|---|---|
| §1 | 529 | 608 | +79 | 615.4 |
| §2 | 397 | 430 | +33 | 461.8 |
| §3 | 566 | 658 | +92 | 658.4 |
| §4 | 596 | 678 | +82 | 693.3 |
| total | 2088 | 2374 | +286 | 2429 |

## Payload vs target
2374 o200k vs target 2429 (= round(0.85 × MNC31 2858)): **met, 55 under**; 16.9 % below MNC31; +286 vs terse (information only). No STEP 5 undo was needed and no restoration was cut.
