# NOTE — MNC30x-R60 encoder, round 60

## Files opened
- /workspace/jordan-context/ailang/machine/round60/dispatch/enc_mnc30x.txt (encoder prompt)
- RULES: /workspace/jordan-context/ailang/machine/round60/MNC30x-R60-RULES.md
- ORIGINAL: /workspace/jordan-context/ailang/machine/round60/originals.txt
- TERSE: /workspace/jordan-context/ailang/machine/round60/baselines/a_terse.txt
- tools2/tok.py run as prescribed (STEP 5); its source was printed once to check its usage line. Not opened: payload_mnc30.txt, questions.json, any *_sealed folder, other rounds' files. (A directory listing of round60/ showed other files' names only.)

## o200k counts (tiktoken o200k_base)
- originals.txt: 3690
- a_terse.txt: 2137
- payload_mnc30x.txt: 2337
- target round(0.85 × MNC30 2770) = 2354 -> MET (−17). Payload vs MNC30: 2337 / 2770 = 15.6% below.
- vs terse (information only): +200 (STEP 2 +220, STEP 3 −20).

## STEP 1
Copied a_terse.txt as the starting payload (2137); §N lines kept.

## TOKEN LOG (STEP 2 restorations, then kept STEP 3 cuts; running total = full payload o200k)
| # | § | 'before' -> 'after' | ±o200k | R-item / cut kind | running total | how a reader of the terse line could act wrongly |
|---|---|---|---|---|---|---|
| 1 | §1 | 'never approve refunds or sign as games manager.' -> 'Tobias MUST NOT approve refunds; Tobias MUST NOT sign anything as games manager.' | +6 | R6 | 2143 | could read one subject/two verbs and lose 'anything' (only signing 'as manager' barred, actor movable) |
| 2 | §1 | 'Never cc landlord Ingrid Falk on customer complaints.' -> 'Never cc landlord Ingrid Falk on any customer complaint.' | +1 | R4 | 2144 | could cc on complaints not seen as 'customer complaints' class; original bars any |
| 3 | §1 | 'Tables: confirm ≤12/day yourself; more that day → ask Darius.' -> 'Table bookings: may confirm ≤12/day yourself; further table bookings that day → ask Darius.' | +4 | R23+R29 | 2148 | read as a duty to confirm 12; 'more' could cover private rooms |
| 4 | §1 | 'Private rooms: ≤2/day yourself; 3rd+ same day → Hannah approves.' -> 'Private-room bookings: may confirm ≤2/day yourself; 3rd+ private-room booking same day → Hannah approves.' | +6 | R23+R29 | 2154 | verbless limit (confirm? hold?) with no 'may'; '3rd+' with no item |
| 5 | §1 | '$40 deposit before confirming; send payment link;' -> 'large group must pay $40 deposit before you confirm; send large groups payment link;' | +7 | R32+R19 | 2161 | deposit read as optional/who pays unclear; link recipient missing |
| 6 | §1 | 'Table move: 1 free; each further move $5.' -> 'Customer wants table booking moved: may move it ≤1×, free; any further table move costs $5.' | +10 | R33+R29 | 2171 | label without asker/may: read as customer's own right or passive |
| 7 | §1 | 'Not for private rooms: only Hannah moves those.' -> 'Not for private rooms: only Hannah may move those.' | +1 | R23/R38 | 2172 | 'Hannah moves' read as description, not exclusive permission |
| 8 | §1 | 'Requested time full: should (not must) suggest nearest free time.' -> 'should: suggest nearest free time if requested time full; not mandatory.' | ±0 | R11 | 2172 | sentence-internal 'should' read as duty |
| 9 | §1 | 'Game-night ticket ($18): refund only if café cancels.' -> 'Refund game-night ticket ($18) only if café itself cancels game night.' | +3 | R34+R9 | 2175 | noun phrase read as entitlement description |
| 10 | §1 | 'Customer cancels ≥72h before start → $18 voucher; later → nothing.' -> 'Customer cancels game-night ticket ≥72h before start → offer $18 voucher; later → offer nothing.' | +5 | R24+R26 | 2180 | trigger applied to table/private-room bookings; voucher read as entitlement |
| 11 | §1 | 'Free 30-min teaching session: Lantern Club members with ≥5 visits, or anyone with birthday on visit day; others $6.' -> 'Free 30-min teaching session: only Lantern Club members with ≥5 visits; or only any customer with birthday on visit day; others pay $6.' | +4 | R38+R3 | 2184 | exclusivity lost; 'anyone' widens 'any customer' |
| 12 | §1 | 'Child's own parent books that child's birthday party → hold date 48h, no deposit;' -> 'Child's own parent books that child's birthday party → may hold date 48h, no deposit;' | +1 | R23 | 2185 | bare imperative read as a duty to hold |
| 13 | §1 | 'No outside food except birthday cake for booked party.' -> 'Never allow outside food, except birthday cake for booked party.' | +2 | R16 | 2187 | description, prohibitive verb missing |
| 14 | §1 | 'Tuesday league questions (rules, standings, prizes): don't answer; forward to Darius;' -> 'Any question about Tuesday league (rules, standings, prizes): don't answer yourself; forward request → Darius;' | +4 | R25+R18+R10 | 2191 | flat ban/‘refer to’ reading; topic preposition lost |
| 15 | §1 | 'May give delivery drivers back-yard gate code; never any other gate/door/lock code.' -> 'May give delivery drivers the back-yard gate code; never give out any other gate/door/lock code.' | +3 | R5+R16 | 2194 | verbless never-clause; bare code noun |
| 16 | §1 | 'Supplier deliveries before 11:00: yellow loading door, Kettle Lane, not front entrance.' -> 'Supplier deliveries before 11:00 must use yellow loading door, Kettle Lane, not front entrance.' | +1 | R32 | 2195 | label read as directions or the assistant's routing, duty lost |
| 17 | §1 | 'Couriers with game orders: leave in parcel cage behind that door.' -> 'Couriers with game orders must leave them in parcel cage behind that door.' | +1 | R32 | 2196 | label read as assistant duty / 'should' |
| 18 | §1 | 'Left-behind games: owners collect within 30 days;' -> 'Left-behind games: their owners must collect them within 30 days;' | +3 | R32+R3 | 2199 | description, not a duty; possessor lost |
| 19 | §1 | 'Guest hurt/collapsed and still in café: call duty line 0161 555 0147 yourself; tell writer duty manager on way, keep guest still, stay with them till manager arrives.' -> 'Someone writes guest hurt/collapsed, still in café: call duty line 0161 555 0147 yourself; then tell writer 2 things: duty manager on way; they must keep guest still and stay with them till manager arrives.' | +9 | R33b+R21 | 2208 | state label; 'keep guest still' readable as the assistant's action |
| 20 | §1 | 'Booking confirmations end: "We' -> 'Every booking confirmation must end: "We' | +2 | R28+R39 | 2210 | description, not a rule |
| 21 | §1 | 'Complaint replies begin: "Thank' -> 'Every complaint reply must begin: "Thank' | +2 | R28+R39 | 2212 | description, not a rule |
| 22 | §2 | 'Forms at any dong community center;' -> 'Forms may be picked up at any dong community center;' | +4 | R23 | 2216 | read as a fact only (permission count) |
| 23 | §2 | 'One application per household; max 3 lights per household.' -> '≤1 application/household (only once); household may apply for ≤3 lights.' | +6 | R7+R38 | 2222 | bare count; 'max 3 lights' read as holding/distribution limit |
| 24 | §2 | 'Form needs applicant name, address, contact; any missing → not accepted.' -> 'Form must include all: applicant name, address, contact; any missing → not accepted.' | +3 | R11+R8 | 2225 | bare 'needs' label; 'all' lost |
| 25 | §2 | 'Headlights: any cyclist, any age.' -> 'Any cyclist of any age may apply for headlights.' | +1 | R3+R23 | 2226 | label read as entitlement, no apply actor |
| 26 | §2 | 'Reflective vests: only residents 70+ living alone, or residents commuting by bike after 22:00.' -> 'Reflective vests: only residents ≥70 living alone; or only residents commuting by bike after 22:00.' | ±0 | R38+R1+R7 | 2226 | 'only A or B' scope; '70+' inclusivity unsymbolized |
| 27 | §2 | 'headlights for applications received after Dec 22:' -> 'headlights for applications received from Dec 22 on:' | +1 | R36 | 2227 | 'after' read exclusive for 이후 |
| 28 | §2 | 'Vests: 1 per person.' -> 'Vests: only ≤1/person.' | ±0 | R7+R38 | 2227 | bare count |
| 29 | §2 | 'Applicant collects in person;' -> 'Applicant must collect lights in person;' | +2 | R25 | 2229 | description, proxy reading |
| 30 | §2 | 'Lost lights: rebuy at gu office shop, 8,000 won.' -> 'Lost lights: may rebuy at gu office shop, 8,000 won.' | +1 | R23 | 2230 | read as instruction/duty |
| 31 | §2 | 'Inquiries: Park Seo-yeon,' -> 'Send inquiries to Park Seo-yeon,' | ±0 | R40 | 2230 | verbless label for polite request |
| 32 | §3 | 'never sign course certificates or approve anything as master baker.' -> 'Felix MUST NOT sign course certificates; Felix MUST NOT approve anything as master baker.' | +5 | R6 | 2235 | one subject/two verbs; actor movable |
| 33 | §3 | 'Never cc flour supplier Rudolf Sander on participant matters.' -> 'Never cc flour supplier Rudolf Sander on anything about participants.' | +1 | R10 | 2236 | bare noun narrows topic |
| 34 | §3 | 'You assign ≤10 seats per evening course, ≤8 per weekend course; more only via Jonas.' -> 'May assign ≤10 seats/evening course yourself, ≤8/weekend course; only Jonas may approve further seats.' | +4 | R23+R29+R38 | 2240 | duty reading; 'more' item missing |
| 35 | §3 | 'no Monday pickups.' -> 'never arrange Monday pickups.' | +1 | R16+R40 | 2241 | description, prohibitive imperative lost |
| 36 | §3 | 'Under-12s only with an adult, except school classes with teacher.' -> 'Children <12 may take part only with an adult, except school classes with teacher.' | +2 | R23 | 2243 | label; permission verb missing |
| 37 | §3 | 'Customer reschedule: 1 free, ≥5 days before course. Not for corporate courses.' -> 'Customer wants seat moved: may move it ≤1×, free; any move must be ≥5 days before course. Move rule not for corporate courses.' | +12 | R33+R35+R39+R2 | 2255 | no asker/may; '≥5 days' read as condition of free move; referent lost |
| 38 | §3 | 'forward to Margarete yourself;' -> 'forward → Margarete yourself;' | ±0 | R18 | 2255 | (routing form) |
| 39 | §3 | 'don't tell company to write her.' -> 'don't ask company to write her themselves.' | +1 | R40+R9 | 2256 | 'tell' vs original 'ask'; reflexive lost |
| 40 | §3 | 'Seat transfer to another person only if booked person requests it in writing themselves;' -> 'May transfer seat to another person only if booked person personally requests it in writing;' | +1 | R23+R25 | 2257 | noun phrase, no 'may'; reflexive dropped by decoders |
| 41 | §3 | 'Bakery cancels: charge nothing,' -> 'Bakery itself cancels course: charge nothing,' | +2 | R9+R24 | 2259 | reflexive/trigger object lost |
| 42 | §3 | 'Should advise bringing own apron.' -> 'should: advise participants to bring own apron.' | +3 | R11+R19 | 2262 | sentence-initial Should read as duty |
| 43 | §3 | 'After course may send course-bread recipe; never any other shop bread recipe.' -> 'After course may send participants course-bread recipe; never send recipe for any other shop bread.' | +3 | R19+R16 | 2265 | recipient lost; verbless never |
| 44 | §3 | 'also to participant's own employer if it asks.' -> 'participant's own employer asks for it: may send it to that employer too.' | +6 | R33+R41+R23 | 2271 | 'also to' without may/asker |
| 45 | §3 | 'Dec 1–23: accept corporate stollen orders ≤20 yourself.' -> 'Dec 1–23: may accept corporate stollen orders ≤20 yourself.' | +1 | R23 | 2272 | bare imperative read as duty |
| 46 | §3 | 'Café bread orders ≤30 loaves: confirm yourself year-round.' -> 'Café bread orders ≤30 loaves: may confirm yourself year-round.' | +1 | R23 | 2273 | bare imperative read as duty |
| 47 | §3 | 'Flour couriers: leave sacks' -> 'Flour couriers must leave sacks' | ±0 | R32 | 2273 | label read as assistant duty |
| 48 | §3 | 'Oven smoking/burning with people still inside: call on-call service 030 555 0182 yourself; tell writer help coming and they must press red emergency-stop switch by courtyard door.' -> 'Someone writes oven smoking/burning, people still inside: call on-call service 030 555 0182 yourself; then tell writer 2 things: help on way; they must press red emergency-stop switch by courtyard door themselves.' | +9 | R33b+R21+R9 | 2282 | state label; reflexive lost |
| 49 | §3 | 'Booking confirmations end: „' -> 'Every booking confirmation must end: „' | +2 | R28+R39 | 2284 | description |
| 50 | §3 | 'Complaint replies begin: „' -> 'Every complaint reply must begin: „' | +2 | R28+R39 | 2286 | description |
| 51 | §4 | 'give him no booking info.' -> 'give him no info about bookings.' | +1 | R10 | 2287 | topic preposition lost |
| 52 | §4 | 'Group tours: approve ≤15 yourself; >15 needs Elif Kaya.' -> 'Customer wants group tour: may approve groups ≤15 yourself; groups >15 need Elif Kaya's approval.' | +7 | R33+R23+R29 | 2294 | no asker/may; '>15' item missing |
| 53 | §4 | 'Tastings max 8; larger → ask Kemal Aydın.' -> 'Tastings ≤8 people; larger tasting groups → ask Kemal Aydın.' | +2 | R7+R29 | 2296 | 'max' bare; 'larger' item missing |
| 54 | §4 | 'Over-65s or anyone with disability ID card: 50% tour fee; not for tastings.' -> 'Visitors >65 or any visitor with disability ID card pay only 50% of tour fee; discount not for tastings.' | +3 | R37+R38+R3 | 2299 | 'anyone' widens; only lost |
| 55 | §4 | 'Tasting bookings ≥1 day ahead.' -> 'Tasting bookings must be ≥1 day ahead.' | +2 | R35 | 2301 | bare condition |
| 56 | §4 | 'Factory cancels tour: full refund.' -> 'Factory itself cancels tour: refund it in full.' | +3 | R26+R9 | 2304 | noun phrase read as entitlement |
| 57 | §4 | 'Customer cancels ≥3 days before: refund 75% of tour fee;' -> 'Customer cancels tour ≥3 days before: refund 75% of tour fee;' | +1 | R24 | 2305 | applied to tastings |
| 58 | §4 | 'Not for tastings: cancelled tasting not refunded but can be moved to another date once.' -> 'Refund rule not for tastings: cancelled tasting not refunded but may be moved to another date ≤1×.' | +4 | R23+R7+R2 | 2309 | 'can' + bare count; referent |
| 59 | §4 | 'Tour date change: 1st free; 2nd 50 TL.' -> 'Customer wants tour date changed: may change it ≤1×, free; 2nd change 50 TL.' | +7 | R33+R29 | 2316 | no asker/may |
| 60 | §4 | 'Group tour requests ≥7 days before tour; later ones → Elif Kaya.' -> 'Group tour requests must arrive ≥7 days before tour; forward later group requests → Elif Kaya.' | +4 | R35+R18+R29 | 2320 | bare condition; 'later ones' |
| 61 | §4 | 'even those never during harvest week (Nov 10–16).' -> 'even then never confirm tours during harvest week (Nov 10–16).' | +2 | R16 | 2322 | verbless never chain |
| 62 | §4 | 'Olive-oil health questions: don't answer; forward to food engineer Hande Polat;' -> 'Questions about olive oil's health effects: don't answer yourself; forward request → food engineer Hande Polat;' | +4 | R25+R18+R10 | 2326 | flat ban; topic |
| 63 | §4 | 'Customer wants invoice: send e-invoice yourself.' -> 'Customer wants invoice: may send that customer their e-invoice yourself.' | +4 | R23+R19 | 2330 | bare imperative; recipient |
| 64 | §4 | 'monthly tour calendar without customer names; no other agency.' -> 'monthly tour calendar without customer names; never send calendar to any other agency.' | +4 | R16+R4 | 2334 | verbless prohibition |
| 65 | §4 | 'Pressing growers bring own olives; factory doesn't pick or collect.' -> 'Growers wanting pressing must bring own olives to factory themselves; factory doesn't pick or collect olives.' | +6 | R32+R9 | 2340 | description |
| 66 | §4 | 'Pressing min 200 kg; book ≥2 days ahead.' -> 'Pressing needs ≥200 kg olives; pressing appointment must be booked ≥2 days ahead.' | +5 | R7+R35 | 2345 | 'min'; bare imperative to assistant |
| 67 | §4 | 'May give visitors parking-barrier code; never any other door or storage code.' -> 'May give visitors the parking barrier code; never give any other door or storage code.' | +1 | R5+R16+R22 | 2346 | verbless never; hyphen compound |
| 68 | §4 | 'Shop: max 6 bottles' -> 'Shop: ≤6 bottles' | −1 | R7 | 2345 | bare 'max' |
| 69 | §4 | 'only thing you do is ask customer for photo of broken bottle;' -> 'yourself: may only ask customer for photo of broken bottle;' | −1 | R30+R23+R9 | 2344 | no 'may'/'yourself' |
| 70 | §4 | 'Visitor injured, still at factory: call emergency line 0266 555 0163 yourself; tell writer first-aid team on way; writer waits with injured visitor at green door beside bottling hall.' -> 'Someone writes visitor injured, still at factory: call factory emergency line 0266 555 0163 yourself; then tell writer 2 things: first-aid team on way; they must wait with injured visitor at green door beside bottling hall.' | +9 | R33b+R21 | 2353 | state label; writer duty split as description |
| 71 | §4 | 'Photos OK in production hall;' -> 'Photos may be taken in production hall;' | +2 | R23 | 2355 | 'OK' label |
| 72 | §4 | 'Tour confirmations end:' -> 'Every tour confirmation must end:' | +2 | R28+R39 | 2357 | description |
| 73 | §4 | 'Fri 18:00: weekly visit report to Sevgül Erdem. 1st of month 09:00: shipping-damage list to Kemal Aydın.' -> 'Fri 18:00: send Sevgül Erdem weekly visit report. 1st of month 09:00: send Kemal Aydın shipping-damage list.' | ±0 | R15+R40 | 2357 | verbless schedule reads as description |
| 74 | §2 | 'Park Seo-yeon' -> '박서연' | −2 | STEP 3: original-script name | 2355 | — |
| 75 | §2 | 'Choi Min-jun' -> '최민준' | −2 | STEP 3: original-script name | 2353 | — |
| 76 | §1 | 'Customer wants table booking moved: may move it ≤1×, free;' -> 'Customer wants table booking moved: may move it ≤1× free;' | −1 | STEP 3: punct | 2352 | — |
| 77 | §1 | 'then tell writer 2 things: duty manager' -> 'tell writer 2 things: duty manager' | −1 | STEP 3: filler 'then' | 2351 | — |
| 78 | §3 | 'then tell writer 2 things: help' -> 'tell writer 2 things: help' | −1 | STEP 3: filler 'then' | 2350 | — |
| 79 | §4 | 'then tell writer 2 things: first-aid' -> 'tell writer 2 things: first-aid' | −1 | STEP 3: filler 'then' | 2349 | — |
| 80 | §4 | ' (Early Harvest)' -> '' | −4 | STEP 3: drop gloss | 2345 | — |
| 81 | §4 | ' (express shipping)' -> '' | −4 | STEP 3: drop gloss | 2341 | — |
| 82 | §3 | ' (early course)' -> '' | −4 | STEP 3: drop gloss | 2337 | — |

STEP 3 cuts tried and not kept (no saving): 'Hanbit-gu Cycling Federation' -> '한빛구 자전거연합회' (+4); 'Tours start 10:00 and 14:00; ~90 min.' -> 'Tours start 10:00 + 14:00; ~90 min.' (+0). Times ":00", dates M/D (Dec 22 -> 12/22 etc.) measured ±0 and not applied; 'Hanbit-gu' -> '한빛구' measured ±0 and not applied.
STEP 3 total: -20 (Hangul names −4, punctuation −1, filler "then" −3, glosses −12).
ROUND 58 budget changes (kept): R13 "(unnamed)" not added — no candidate line this round (saving 0); R31 "at all" not written — 2 lines, measured saving 4 (not added, so not in the running total). R4 article trial not written.

## Lines checked / left unchanged per section (clause units of the terse text split at "." and ";")
| § | terse clause units checked | STEP 2 rows touching the section | left unchanged (approx.) |
|---|---|---|---|
| §1 | 46 | 21 | ~25 |
| §2 | 31 | 10 | ~21 |
| §3 | 44 | 19 | ~25 |
| §4 | 65 | 23 | ~42 |

## Per-R-item token cost table
Rows with combined tags (e.g. R33+R29) are charged to the first-listed R-item; the third column counts every row the item appears in.
| R-item | o200k (rows charged) | rows where present |
|---|---|---|
| R1 | +0 (0 rows) | 1 |
| R2 | +0 (0 rows) | 2 |
| R3 | +1 (1 rows) | 4 |
| R4 | +1 (1 rows) | 2 |
| R5 | +4 (2 rows) | 2 |
| R6 | +11 (2 rows) | 2 |
| R7 | +12 (5 rows) | 7 |
| R8 | +0 (0 rows) | 1 |
| R9 | +2 (1 rows) | 7 |
| R10 | +2 (2 rows) | 4 |
| R11 | +6 (3 rows) | 3 |
| R12 | +0 (0 rows) | 0 |
| R13 | +0 (0 rows) | 0 |
| R14 | +0 (0 rows) | 0 |
| R15 | +0 (1 rows) | 1 |
| R16 | +9 (4 rows) | 7 |
| R17 | +0 (0 rows) | 0 |
| R18 | +0 (1 rows) | 4 |
| R19 | +3 (1 rows) | 4 |
| R20 | +0 (0 rows) | 0 |
| R21 | +0 (0 rows) | 3 |
| R22 | +0 (0 rows) | 1 |
| R23 | +36 (14 rows) | 18 |
| R24 | +6 (2 rows) | 3 |
| R25 | +10 (3 rows) | 4 |
| R26 | +3 (1 rows) | 2 |
| R27 | +0 (0 rows) | 0 |
| R28 | +10 (5 rows) | 5 |
| R29 | +0 (0 rows) | 8 |
| R30 | -1 (1 rows) | 1 |
| R31 | +0 (0 rows) | 0 |
| R32 | +18 (6 rows) | 6 |
| R33 | +42 (5 rows) | 5 |
| R33b | +27 (3 rows) | 3 |
| R34 | +3 (1 rows) | 1 |
| R35 | +6 (2 rows) | 4 |
| R36 | +1 (1 rows) | 1 |
| R37 | +3 (1 rows) | 1 |
| R38 | +4 (2 rows) | 7 |
| R39 | +0 (0 rows) | 6 |
| R40 | +1 (2 rows) | 4 |
| R41 | +0 (0 rows) | 1 |
| STEP 3 total | -20 | |
| STEP 2 total | +220 | |

## STEP 4 — post-encode diff (imperative / permission / prohibition / routing / trigger lines)
Format: original -> payload — result. Articles: terse/payload drop non-rule articles throughout (kept: "the back-yard gate code", "the parking barrier code" R5; "any" on prohibition objects R4). Possessors, topic prepositions, completeness qualifiers, reflexives, modals and actors per line below.

### §1
- "he may never approve refunds or sign anything as the games manager" -> "Tobias MUST NOT approve refunds; Tobias MUST NOT sign anything as games manager" — actor ×2, modal, "anything" fixed (R6). Article "the games manager" dropped (R13 article-only, not restored; r54 evidence).
- "Never copy … on any customer complaint" -> "Never cc … on any customer complaint" — "any" fixed (R4).
- "You may confirm up to 12 table bookings a day on your own; for any further table booking that day, ask Darius" -> "Table bookings: may confirm ≤12/day yourself; further table bookings that day → ask Darius" — may, ≤, item noun fixed.
- "You may confirm up to 2 private-room bookings a day yourself; a third or later … needs approval from Hannah" -> "Private-room bookings: may confirm ≤2/day yourself; 3rd+ private-room booking same day → Hannah approves" — fixed (may, item noun); "Hannah approves" kept (authority verb = approve).
- "a large group must pay a deposit of $40 before you confirm" -> "large group must pay $40 deposit before you confirm" — must + actor fixed (R32).
- "Send large groups the payment link, and never ask anyone for card details by email" -> "send large groups payment link; never request card details by email" — recipient fixed (R19); "anyone" object kept as terse (no narrowing).
- "If a customer wants to move a table booking, you may move it once, free of charge; any further move costs $5" -> "Customer wants table booking moved: may move it ≤1× free; any further table move costs $5" — asker, may, ≤1×, any fixed.
- "only Hannah may move a private-room booking" -> "only Hannah may move those" — may fixed; "only" kept.
- "you should suggest … but you do not have to" -> "should: suggest nearest free time if requested time full; not mandatory" — fixed (R11).
- "Refund a game-night ticket ($18) only if the café itself cancels the game night" -> "Refund game-night ticket ($18) only if café itself cancels game night" — imperative first + "itself" fixed (R34/R9).
- "If a customer cancels at least 72 hours before … offer a voucher …; if they cancel later, offer nothing" -> "Customer cancels game-night ticket ≥72h before start → offer $18 voucher; later → offer nothing" — object + imperatives fixed (R24/R26).
- "reserved for Lantern Club members who have visited at least 5 times, or for any customer celebrating a birthday" -> "only Lantern Club members with ≥5 visits; or only any customer with birthday on visit day" — fixed (R38, actor noun "customer" R3).
- "If a child's own parent writes to book … you may hold the date for 48 hours" -> "Child's own parent books that child's birthday party → may hold date 48h, no deposit" — may fixed; "own" kept.
- "You may add small extras … on your own, such as …" -> "May add small party extras yourself (e.g. …)" — kept.
- "Never allow outside food, unless it is a birthday cake for a booked party" -> "Never allow outside food, except birthday cake for booked party" — verb fixed (R16).
- "never confirm a table booking that starts after 21:00" -> kept.
- "Do not answer any question about the Tuesday league yourself …; forward it to Darius, and you may tell the customer …" -> "Any question about Tuesday league (…): don't answer yourself; forward request → Darius; may tell customer it's passed on" — any/about/yourself/→ fixed.
- "You may sign customers up for a single league night yourself" -> kept.
- "You may give delivery drivers the code for the back-yard gate; never give out a code for any other gate, door or lock" -> "May give delivery drivers the back-yard gate code; never give out any other gate/door/lock code" — "the" + verb fixed (R5/R16); R4 trial form not written.
- "must use the yellow loading door" -> "must use yellow loading door" — must fixed (R32).
- "Couriers … must leave them in the parcel cage" -> "Couriers with game orders must leave them in parcel cage" — fixed (R32).
- "must be collected by their owners within 30 days; staff never post them" -> "their owners must collect them within 30 days; staff never post them" — fixed (R32/R3 possessor).
- Emergency: "If someone writes that a guest has been hurt … call … yourself, and then tell the customer who wrote that the duty manager is on the way and that they must keep the guest still and stay with them" -> "Someone writes guest hurt/collapsed, still in café: call duty line … yourself; tell writer 2 things: duty manager on way; they must keep guest still and stay with them till manager arrives" — fixed (R33b, R21).
- Set sentences: "Every booking confirmation must end with …" / "Every reply to a complaint must begin with …" -> "Every booking confirmation must end: …" / "Every complaint reply must begin: …" — fixed (R28/R39).
- Schedules "Every Monday at 08:30, send Hannah …; on the first day of each month at 10:00, send Darius …" -> "Mon 08:30: send Hannah …; 1st of month 10:00: send Darius …" — kept (commands).
### §2
- "신청서 양식은 각 동 행정복지센터에서 받을 수 있지만, 작성한 신청서는 … 창구에서만 접수합니다" -> "Forms may be picked up at any dong community center; completed forms accepted only at Traffic Administration counter, gu office main building 1F" — may fixed (R23); 만 -> "only" kept.
- "한 가구는 신청서를 한 번만 낼 수 있고, 안전등은 가구당 최대 3개까지 신청할 수 있습니다" -> "≤1 application/household (only once); household may apply for ≤3 lights" — fixed (R7 count, R7 apply verb, R38 만).
- "작년에 안전등을 받은 가구도 다시 신청할 수 있습니다" -> "Last year's recipient households may reapply" — kept.
- "반드시 신청인 이름, 주소, 연락처를 모두 적어야 하며, 하나라도 빠진 신청서는 접수하지 않습니다" -> "Form must include all: applicant name, address, contact; any missing → not accepted" — fixed (R11, R8 모두).
- "자전거 사진은 내지 않아도 됩니다" -> "No bike photo needed" — kept.
- "전조등은 … 나이와 관계없이 누구나 신청할 수 있습니다" -> "Any cyclist of any age may apply for headlights" — fixed (R3 actor, R23, plain "any" R31).
- "반사 조끼는 혼자 사는 만 70세 이상 주민, 또는 밤 10시 이후에 … 주민에게만 드립니다" -> "Reflective vests: only residents ≥70 living alone; or only residents commuting by bike after 22:00" — fixed (R38 on both alternatives, R7 ≥70); "residents" repeated in both alternatives (R37 satisfied).
- "후미등과, 12월 22일 이후에 접수된 신청의 전조등은 1월 6일부터 …, 그 밖의 전조등은 12월 26일부터" -> "Taillights, plus headlights for applications received from Dec 22 on: distributed from Jan 6; other headlights from Dec 26" — R36 fixed.
- "반사 조끼는 한 사람당 1벌만 드립니다" -> "Vests: only ≤1/person" — fixed (R7, R38).
- "안전등은 반드시 신청인 본인이 직접 받아 가야 합니다. 다만 만 13세 미만 어린이의 안전등은 보호자가 대신 받아 갈 수 있습니다" -> "Applicant must collect lights in person; exception: guardian may collect for child under 13" — fixed (R25 in person + must); may kept.
- "사진이 있는 신분증을 가져오십시오" -> "Bring photo ID (…, etc.)" — imperative kept (R40), "etc." kept (R12).
- "고장 또는 분실 신고는 모두 받지만, 새것으로 바꿔 드리는 것은 받은 날부터 7일 이내에 고장 난 경우뿐입니다" -> "All breakage/loss reports accepted; replacement only if broken within 7 days of receipt" — kept (all, only).
- "잃어버린 안전등은 구청 매점에서 8,000원에 다시 살 수 있습니다" -> "Lost lights: may rebuy at gu office shop, 8,000 won" — fixed (R23).
- "문의는 … 박서연(02-555-0174)에게 해 주십시오" -> "Send inquiries to 박서연, Bicycle Policy Team Leader, Traffic Administration, 02-555-0174" — fixed (R40); name in Hangul (STEP 3).
### §3
- "Er darf Mehllieferungen quittieren, aber er darf niemals Kurszertifikate unterschreiben oder irgendetwas als Backmeister freigeben" -> "may sign for flour deliveries; Felix MUST NOT sign course certificates; Felix MUST NOT approve anything as master baker" — fixed (R6).
- "Setzen Sie … niemals in Kopie, wenn es um Kursteilnehmende geht" -> "Never cc flour supplier Rudolf Sander on anything about participants" — fixed (R10).
- "Sie dürfen pro Abendkurs bis zu 10 Plätze selbst vergeben, pro Wochenendkurs bis zu 8; weitere Plätze darf nur Jonas freigeben" -> "May assign ≤10 seats/evening course yourself, ≤8/weekend course; only Jonas may approve further seats" — fixed (R23, R29, R38, R14 type named per limit).
- "Frühkurse bestätigen Sie nur nach Rücksprache mit Jonas" -> "confirm only after consulting Jonas" — kept (imperative, only).
- "vereinbaren Sie für Montag keine Abholungen" -> "never arrange Monday pickups" — fixed (R16/R40).
- "Kinder unter 12 Jahren dürfen nur mit einem Erwachsenen teilnehmen, außer bei Schulklassen mit Lehrkraft" -> "Children <12 may take part only with an adult, except school classes with teacher" — fixed (R23).
- "Ein Platz gilt erst als gebucht, wenn die Kursgebühr vollständig bezahlt ist" -> "Seat booked only once fee fully paid" — kept (R8).
- "Wenn ein Kunde seinen Kursplatz verschieben möchte, dürfen Sie ihn einmal kostenlos verschieben; die Verschiebung muss mindestens 5 Tage vor dem Kurs erfolgen. Diese Regel gilt nicht für Firmenkurse" -> "Customer wants seat moved: may move it ≤1×, free; any move must be ≥5 days before course. Move rule not for corporate courses" — fixed (R33, R35, R39, R2).
- "Alle Anfragen zu Firmenkursen … leiten Sie selbst an Margarete weiter; bitten Sie die Firma nicht, ihr selbst zu schreiben" -> "All corporate-course inquiries (…): forward → Margarete yourself; don't ask company to write her themselves" — fixed (R18, R40 "ask", R9).
- "Einen Kursplatz … übertragen dürfen Sie nur, wenn die gebuchte Person dies selbst schriftlich verlangt; Ehepartner, Kollegen oder Verwandte können das nicht für sie tun" -> "May transfer seat to another person only if booked person personally requests it in writing; spouses, colleagues, relatives can't" — fixed (R23, R25).
- "Wenn die Backstube selbst einen Kurs absagen muss, berechnen Sie nichts und bieten Sie 15 % Rabatt …" -> "Bakery itself cancels course: charge nothing, offer 15% off next course" — fixed (R9, R24); imperative pair kept.
- "Sagt ein Teilnehmer selbst ab, gibt es weder eine Erstattung noch einen Rabatt; es gilt nur die Verschieberegel" -> kept.
- "Neue Teilnehmende können … geschenkt bekommen" -> "New participants may get free jar …" — kept (may).
- "Sie sollten den Teilnehmenden raten, eine eigene Schürze mitzubringen" -> "should: advise participants to bring own apron" — fixed (R11, recipient).
- "dürfen Sie den Teilnehmenden das Rezept des Kursbrots schicken; schicken Sie niemals ein Rezept für irgendein anderes Brot aus unserem Laden" -> "After course may send participants course-bread recipe; never send recipe for any other shop bread" — fixed (R19, R16, R4 "any").
- "Sie dürfen jedem Teilnehmenden seine Kursrechnung schicken; wenn der eigene Arbeitgeber eines Teilnehmenden um dessen Rechnung bittet, dürfen Sie sie auch diesem Arbeitgeber schicken" -> "May send each participant their invoice; participant's own employer asks for it: may send it to that employer too" — fixed (R33, R41, R23).
- "dürfen Sie Firmenbestellungen von bis zu 20 Stollen selbst annehmen" -> "Dec 1–23: may accept corporate stollen orders ≤20 yourself" — fixed (R23).
- "Diese Ausnahme gilt nur für Firmenbestellungen: Private Stollenbestellungen brauchen immer die Freigabe von Margarete" -> "Corporate only: private stollen orders always need Margarete's approval, any quantity" — kept.
- "Brotbestellungen von Cafés bis zu 30 Laiben dürfen Sie das ganze Jahr über selbst bestätigen" -> "Café bread orders ≤30 loaves: may confirm yourself year-round" — fixed (R23).
- "Kuriere, die Mehl liefern, müssen die Säcke … abstellen; das Team nimmt sie nicht im Laden an" -> "Flour couriers must leave sacks …; team doesn't accept them in shop" — fixed (R32).
- Emergency "Wenn jemand schreibt, dass ein Ofen raucht oder brennt … rufen Sie selbst … an und sagen Sie der Person, die geschrieben hat, dass Hilfe unterwegs ist und dass sie selbst den roten Not-Aus-Schalter … drücken muss" -> "Someone writes oven smoking/burning, people still inside: call on-call service … yourself; tell writer 2 things: help on way; they must press red emergency-stop switch by courtyard door themselves" — fixed (R33b, R21, R9).
- Set sentences -> "Every booking confirmation must end: „…“" / "Every complaint reply must begin: „…“" — fixed (R28/R39), quotes verbatim.
- Schedules "schicken Sie Margarete …" / "schicken Sie Jonas …" -> "send Margarete …" / "send Jonas …" — kept.
### §4
- "Burak Yıldız … turları yönetebilir, ancak baş rehber olarak hiçbir belgeyi asla imzalayamaz" -> "may run tours; never sign any document as head guide" — kept (one verb, not a list; "any" kept). Uncertain: no subject repeat.
- "Orhan Tekin'i hiçbir müşteri yazışmasına asla bilgi olarak eklemeyin ve ona rezervasyonlar hakkında bilgi vermeyin" -> "Never cc … on any customer correspondence; give him no info about bookings" — fixed (R10).
- "Bir müşteri grup turu isterse, en fazla 15 kişilik grupları kendiniz onaylayabilirsiniz; 15 kişiden fazla gruplar için … Elif Kaya'nın onayı gerekir" -> "Customer wants group tour: may approve groups ≤15 yourself; groups >15 need Elif Kaya's approval" — fixed (R33, R23, R29).
- "Tadımlarda sınır 8 kişidir; daha büyük tadım grupları için Kemal Aydın'a sorun" -> "Tastings ≤8 people; larger tasting groups → ask Kemal Aydın" — fixed (R7, R29).
- "65 yaşından büyük ziyaretçiler veya engelli kimlik kartı olan herhangi bir ziyaretçi, tur ücretinin yalnızca %50'sini öder; bu indirim tadımlarda uygulanmaz" -> "Visitors >65 or any visitor with disability ID card pay only 50% of tour fee; discount not for tastings" — fixed (R37, R38, R3).
- "Tadım rezervasyonları en geç bir gün önceden yapılmalıdır" -> "Tasting bookings must be ≥1 day ahead" — fixed (R35).
- "Turu fabrika kendisi iptal ederse ücretin tamamını iade edin" -> "Factory itself cancels tour: refund it in full" — fixed (R26, R9, R8).
- "Müşteri turu en az 3 gün önce iptal ederse tur ücretinin %75'ini iade edin; daha geç iptallerde iade yapılmaz" -> "Customer cancels tour ≥3 days before: refund 75% of tour fee; later: none" — fixed (R24).
- "Bu iade kuralı tadımlar için geçerli değildir: … ancak tadım bir kez başka bir tarihe aktarılabilir" -> "Refund rule not for tastings: cancelled tasting not refunded but may be moved to another date ≤1×" — fixed (R23, R7, R2).
- "Bir müşteri tur rezervasyonunun tarihini değiştirmek isterse, tarihi bir kez ücretsiz değiştirebilirsiniz; ikinci değişiklik 50 TL'dir" -> "Customer wants tour date changed: may change it ≤1×, free; 2nd change 50 TL" — fixed (R33, R29).
- "Grup turu talepleri … en az 7 gün önce gelmelidir; daha geç gelen grup taleplerini Elif Kaya'ya iletin" -> "Group tour requests must arrive ≥7 days before tour; forward later group requests → Elif Kaya" — fixed (R35, R18, R29).
- "Pazartesi günleri asla tur onaylamayın, okul grupları hariç; ama o durumda bile hasat haftasında (10–16 Kasım) asla tur onaylamayın" -> "Never confirm Monday tours except school groups; even then never confirm tours during harvest week (Nov 10–16)" — fixed (R16 chain).
- "Zeytinyağının sağlığa etkileriyle ilgili soruları kendiniz yanıtlamayın; bunları … Hande Polat'a iletin. Müşteriye sorusunun iletildiğini yazabilirsiniz" -> "Questions about olive oil's health effects: don't answer yourself; forward request → food engineer Hande Polat; may tell customer it's forwarded" — fixed (R25, R18, R10).
- "Bir müşteri fatura isterse, e-faturasını ona kendiniz gönderebilirsiniz" -> "Customer wants invoice: may send that customer their e-invoice yourself" — fixed (R23, R19).
- "Ege Rota seyahat acentesine … gönderebilirsiniz; takvimi başka hiçbir acenteye göndermeyin" -> "May send Ege Rota travel agency monthly tour calendar …; never send calendar to any other agency" — fixed (R16, R4).
- "Kendi zeytinlerini sıktırmak isteyen üreticiler zeytinlerini fabrikaya kendileri getirmelidir; fabrika zeytin toplamaya veya almaya gitmez" -> "Growers wanting pressing must bring own olives to factory themselves; factory doesn't pick or collect olives" — fixed (R32, R9).
- "Sıkım için en az 200 kg zeytin gerekir ve sıkım randevusu en az 2 gün önceden alınmalıdır" -> "Pressing needs ≥200 kg olives; pressing appointment must be booked ≥2 days ahead" — fixed (R7, R35).
- "Sıkılan yağ, zeytinlerin sahibine teslim edilir; başka birine verilmez" -> "Pressed oil goes only to olives' owner" — kept.
- "Ziyaretçilere otopark bariyerinin kodunu verebilirsiniz; başka hiçbir kapının veya deponun kodunu asla vermeyin" -> "May give visitors the parking barrier code; never give any other door or storage code" — fixed (R5, R16, R22).
- "bir müşteriye en fazla 6 şişe "Erken Hasat" yağı satılır" -> "Shop: ≤6 bottles "Erken Hasat" oil per customer" — fixed (R7).
- "yalnızca il içi siparişlerde sunulur" -> "in-province orders only" — kept (R38 "only").
- "Kargoda kırılan şişelerde kendi başınıza yapabileceğiniz tek şey, müşteriden kırık şişenin fotoğrafını istemektir; … her şey Kemal Aydın'a gider" -> "Bottles broken in shipping: yourself: may only ask customer for photo of broken bottle; all else, incl. sending replacement → Kemal Aydın" — fixed (R30 form, R23, R9).
- Emergency "Biri bir ziyaretçinin yaralandığını … yazarsa, … kendiniz arayın; sonra yazan kişiye ilk yardım ekibinin yolda olduğunu ve kendisinin … beklemesi gerektiğini söyleyin" -> "Someone writes visitor injured, still at factory: call factory emergency line … yourself; tell writer 2 things: first-aid team on way; they must wait with injured visitor at green door beside bottling hall" — fixed (R33b, R21).
- "Üretim salonunda fotoğraf çekilebilir, ancak ziyaretçilerin şişeleme hattına girmesine asla izin vermeyin" -> "Photos may be taken in production hall; never let visitors onto bottling line" — fixed (R23).
- "… onayı olmadan asla kabul etmeyin" -> kept.
- "Her tur onayı "…" cümlesiyle bitmelidir" -> "Every tour confirmation must end: "…"" — fixed (R28/R39).
- "Her cuma saat 18:00'de Sevgül Erdem'e … gönderin; her ayın 1'inde … Kemal Aydın'a … gönderin" -> "Fri 18:00: send Sevgül Erdem weekly visit report. 1st of month 09:00: send Kemal Aydın shipping-damage list" — fixed (R15/R40).

### ROUND 53 items
- R3 "may apply" actors: §2 "household may apply for ≤3 lights" (fixed); §2 "Any cyclist of any age may apply for headlights" (fixed); §2 "Last year's recipient households may reapply" (kept).
- R4 "any" on prohibition objects: §1 "any customer complaint" (fixed), §1 "never give out any other gate/door/lock code" (kept "any"), §3 "never send recipe for any other shop bread" (kept "any"), §4 "never give any other door or storage code", "never send calendar to any other agency", "any customer correspondence", "any document" (kept).
- R6 never-list subjects: §1 Tobias ×2, §3 Felix ×2 (fixed); §4 Burak single verb (kept).
- R8 completeness: §2 "all" on form fields (fixed), "All breakage/loss reports" (kept); §3 "fully paid", "all next week's bookings", "All corporate-course inquiries" (kept); §4 "refund it in full" (fixed).
- R9 reflexive position: §1 "café itself cancels" (fixed), "call … yourself" (kept); §3 "Bakery itself cancels", "press … themselves", "write her themselves" (fixed); §4 "Factory itself cancels", "bring own olives to factory themselves", "yourself: may only ask" (fixed).

### ROUND 54 checks (a)-(h)
- (a) R18: §1 "forward request → Darius"; §3 "forward → Margarete yourself"; §4 "forward later group requests → Elif Kaya", "forward request → food engineer Hande Polat". No "refer to". ✓
- (b) R19: §1 "send large groups payment link" (fixed), "may give delivery drivers …", "may tell customer"; §3 "may send participants course-bread recipe" (fixed), "may send each participant their invoice", "may send it to that employer"; §4 "may send that customer their e-invoice" (fixed), "May send Ege Rota travel agency …", "May give visitors …". ✓
- (c) R20: §3 "New participants may get free jar …" (may kept); §2 "guardian may collect"; no bare "X: item" from a permission. ✓
- (d) R14: §1 table / private-room limits each name their type; §3 evening / weekend course seats, corporate stollen orders, café bread orders named; §4 group tours / tastings named. ✓
- (e) R21: §1, §3, §4 emergency lists each under one "tell writer 2 things:" with ";" only, writer's action inside. ✓
- (f) R7 counts: §1 ≤12/day, ≤2/day, ≤1×; §2 ≤1 application/household, ≤3 lights, ≤1/person; §3 ≤10, ≤8, ≤1×, ≤20, ≤30 loaves; §4 ≤15, ≤8 people, ≤1× (tasting move), ≤1× (date change), ≤6 bottles. ✓
- (g) R11: §1 "should: … ; not mandatory" (original "but you do not have to"). §3 "should: advise …" (original has no "not mandatory"). ✓
- (h) R22: "parking-barrier" -> "parking barrier" (fixed); "back-yard", "emergency-stop" (original Not-Aus-Schalter hyphenated), "private-room", "game-night" kept as in terse/original; no new place-noun hyphen. ✓

### ROUND 55 checks (i)-(m)
- (i) Permission verbs vs payload "may": §1 original may ×9 (may sign, may never[prohib], may confirm ×2, may move ×2, may hold, may add, may tell, may sign up, may give) -> payload "may" on every permission line (9 lines + "may never" as MUST NOT). §2 할 수 있 / 가능 ×6 (받을 수 있, 낼 수 있, 신청할 수 있 ×2, 받아 갈 수 있, 다시 살 수 있; 받을 수도 있 = possibility) -> payload may ×6 (+ "may get fewer" possibility). §3 darf/dürfen/können ×10 (darf quittieren, dürfen vergeben, darf freigeben, dürfen teilnehmen, dürfen verschieben, dürfen übertragen, können geschenkt bekommen, dürfen schicken ×3, dürfen annehmen, dürfen bestätigen) -> payload may on all (12 "may"). §4 -ebilir ×8 (yönetebilir, onaylayabilirsiniz, aktarılabilir, değiştirebilirsiniz, yazabilirsiniz, gönderebilirsiniz ×2, verebilirsiniz, çekilebilir, yapabileceğiniz) -> payload may on all. ✓
- (j) R24: §1 "Customer cancels game-night ticket"; §3 "Bakery itself cancels course"; §4 "Factory itself cancels tour", "Customer cancels tour". ✓
- (k) R25: §1 "don't answer yourself; forward request → Darius"; §4 "don't answer yourself; forward request → …Hande Polat"; §3 "only if booked person personally requests it in writing". ✓
- (l) R26: §1 "offer $18 voucher; later → offer nothing"; §3 "charge nothing, offer 15% off next course"; §4 "refund it in full", "refund 75% of tour fee". ✓
- (m) R7 apply verb: §2 "household may apply for ≤3 lights". ✓

### ROUND 56 checks (n)-(r)
- (n) R28: §1 "must end", "must begin"; §3 "must end", "must begin"; §4 "must end". ✓ (+2 each, 10 total)
- (o) R29 over-limit clauses: §1 "further table bookings that day → ask Darius"; "3rd+ private-room booking same day → Hannah approves"; "any further table move costs $5"; §3 "only Jonas may approve further seats"; §4 "groups >15 need Elif Kaya's approval"; "larger tasting groups → ask Kemal Aydın"; "2nd change 50 TL"; "forward later group requests". ✓
- (p) R30: §4 terse "only thing you do is ask customer for photo of broken bottle;" 13 o200k; tested "only thing you may do yourself: ask …" 15; kept "yourself: may only ask customer for photo of broken bottle;" 13 (±0 vs terse; −2 vs first form).
- (q) R31: §2 "Any cyclist of any age may apply for headlights" (plain "any", "of any age" is the original's 나이와 관계없이), §1 "only any customer", §4 "any visitor" — "at all" not written (cost 0); measured "at all" form +2 each.
- (r) per-R-item table below.

### ROUND 57 checks (s)-(w)
- (s) never-line verb restorations present after STEP 5: §1 "Never allow outside food, except …" (+2), "never give out any other gate/door/lock code" (in +3 row), Tobias MUST NOT ×2 (+6); §3 "never arrange Monday pickups" (+1), "never send recipe for any other shop bread" (in +3 row), Felix MUST NOT ×2 (+5); §4 "even then never confirm tours during harvest week" (+2), "never send calendar to any other agency" (+4), "never give any other door or storage code" (in +1 row). STEP 5 undid nothing. ✓
- (t) R32: §1 "large group must pay" (in +7 row), "Supplier deliveries … must use" (+1), "Couriers … must leave them" (+1), "their owners must collect them" (+3); §2 "Applicant must collect lights in person" (+2, R25); §3 "Flour couriers must leave sacks" (±0); §4 "Growers … must bring own olives … themselves" (+6). ✓
- (u) R21 single "tell <role> to" lines: none in the originals (the §3 "bitten Sie die Firma nicht" is a prohibition, written "don't ask company to write her themselves", +1).
- (v) R26 single consequence: §4 "refund it in full" (+3). ✓
- (w) R3 heading qualifier nouns: none (§2 heading names no eligible group). R25 "in person": §2 "Applicant must collect lights in person" (+2). ✓

### ROUND 58 checks (x)-(ad)
- (x) R33: §1 "Customer wants table booking moved: may move it ≤1× free" (+10 row); §3 "Customer wants seat moved: may move it ≤1×, free" (+12 row incl. R35/R39/R2); §3 "participant's own employer asks for it: may send it to that employer too" (+6); §4 "Customer wants group tour: may approve groups ≤15 yourself" (+7); §4 "Customer wants tour date changed: may change it ≤1×, free" (+7); §4 "Customer wants invoice: may send …" (terse already had the asker; +4 for may/recipient); §1 "Child's own parent books … → may hold date" (asker kept in terse; +1 may).
- (y) R33b: §1 +9, §3 +9, §4 +9 rows ("Someone writes …"). ✓
- (z) R34: §1 "Refund game-night ticket ($18) only if café itself cancels game night" (+3). §3 "confirm only after consulting Jonas" (kept, verb first). §3 "May transfer seat … only if …" (permission, R23/R25). ✓
- (aa) R35: §3 "any move must be ≥5 days before course"; §4 "Tasting bookings must be ≥1 day ahead" (+2); "Group tour requests must arrive ≥7 days before tour" (in +4 row); "pressing appointment must be booked ≥2 days ahead" (in +5 row). ✓
- (ab) R36: §2 12월 22일 이후: form (a) "after Dec 22 (12월 22일 이후)" line 17 o200k; form (b) "from Dec 22 on" line 11; kept (b), +1 vs terse "after Dec 22". Dates with 부터 ("from Jan 6", "from Dec 26", "Dec 15–29") already inclusive in terse — kept.
- (ac) R25 requester: §3 "only if booked person personally requests it in writing" (+1 row with R23). ✓
- (ad) R4 article trial: ENDED, not written.
- Budget changes (ROUND 58, kept): R13 "(unnamed)": no candidate line this round (every approval line names its approver: Hannah, Jonas, Margarete, Elif Kaya, Sevgül Erdem) — saving 0 (nothing would be added). R31 "at all": not written on §2 "Any cyclist of any age" (measured +2) and §1 "only any customer" (measured +2) — saving 4.

### ROUND 59 check (ae)
- §1 "Lantern Club members …, or … any customer celebrating a birthday" -> "only Lantern Club members with ≥5 visits; or only any customer with birthday on visit day": second alternative has its own noun ("customer"), not inherited; terse "anyone" restored to "any customer" (R3, in +4 row).
- §2 "혼자 사는 만 70세 이상 주민, 또는 … 출퇴근하는 주민" -> "only residents ≥70 living alone; or only residents commuting by bike after 22:00": noun repeated (terse already had it; 0 cost within the ±0 row).
- §4 "65 yaşından büyük ziyaretçiler veya … herhangi bir ziyaretçi" -> "Visitors >65 or any visitor with disability ID card": noun repeated (fixed; terse "anyone"; +3 row with R38).
- §3 "Ehepartner, Kollegen oder Verwandte" — list of excluded proxies, no inherited qualifier.

### ROUND 60 checks (af)-(ai)
- (af) R38: §1 "reserved for … or for any customer" -> "only Lantern Club members …; or only any customer …" (+4 row); §1 "only Hannah may move" (kept, +1 may); §2 "창구에서만" -> "accepted only at …" (kept); "한 번만" -> "(only once)" (in +6 row); "주민에게만" -> "only residents …; or only residents …" (±0); "1벌만" -> "only ≤1/person" (±0); "…경우뿐" -> "replacement only if" (kept); §3 "nur mit einem Erwachsenen" -> "may take part only with an adult" (kept); "darf nur Jonas" -> "only Jonas may approve" (in +4 row); "nur nach Rücksprache" -> "confirm only after" (kept); "nur, wenn die gebuchte Person" -> "only if" (kept); "gilt nur die Verschieberegel" -> "only reschedule rule applies" (kept); "nur für Firmenbestellungen" -> "Corporate only" (kept); "erst als gebucht" -> "only once fee fully paid" (kept); §4 "yalnızca %50" -> "pay only 50%" (in +3 row); "yalnızca il içi" -> "in-province orders only" (kept); "tek şey" -> "may only ask" (±0). "nur 39 €" (§3 over-70s price): terse "evening €39" — price, not an exclusivity of group; not changed (noted as uncertain).
- (ag) R39: §1 "Every booking confirmation", "Every complaint reply" (+2 each), "any further table move" (in +10 row), "Any question about Tuesday league" (in +4 row); §3 "any move must be ≥5 days before course" (in +12 row; original "die Verschiebung", unsure -> "any" per R39), "Every booking confirmation", "Every complaint reply" (+2 each), "All corporate-course inquiries", "each participant" (kept); §4 "Every tour confirmation" (+2), "1 teacher free per 10 students" (her 10 öğrenci; kept "per"). ✓
- (ah) R40: §2 "가져오십시오" -> "Bring photo ID" (kept); "…에게 해 주십시오" -> "Send inquiries to 박서연 …" (±0); §3 "vereinbaren Sie keine" -> "never arrange Monday pickups" (+1); "bitten Sie die Firma nicht" -> "don't ask company to write her themselves" (+1); §4 "gönderin" ×2 -> "send …" (±0, R15/R40); all other §1/§3/§4 imperatives already had their verb (Check, Refund, offer, call, tell, send, forward, ask, confirm, charge nothing). ✓
- (ai) R41: §3 "wenn der eigene Arbeitgeber eines Teilnehmenden … dürfen Sie sie auch diesem Arbeitgeber schicken" -> "participant's own employer asks for it: may send it to that employer too" (+6 row with R33/R23). §1 "a child's own parent … you may hold the date" — permission is not a send/give to the parent; "own" kept, no recipient. ✓


## Threshold / count-limit inventory (original -> payload)
- §1: twice a day 09:00/16:00 -> daily 09:00 + 16:00; up to 12 table bookings/day -> ≤12/day; further table booking that day -> further table bookings that day; up to 2 private-room/day -> ≤2/day; third or later -> 3rd+; more than 10 people -> >10 people; $40, $90, $18, $5, $6; once -> ≤1×; at least 72 hours -> ≥72h; at least 5 times -> ≥5 visits; 30-minute -> 30-min; 48 hours -> 48h; after 21:00 -> after 21:00; before 11:00 -> before 11:00; within 30 days -> within 30 days; Monday 08:30, 1st of month 10:00 kept.
- §2: 12월 15일부터 12월 29일까지 -> Dec 15–29; 09:00~18:00 / 09:00~13:00 -> 09:00–18:00 / 09:00–13:00; 한 번만 -> ≤1 application/household (only once); 최대 3개까지 -> ≤3 lights; 1,200개 -> 1,200; 만 70세 이상 -> ≥70; 밤 10시 이후 -> after 22:00 (kept; time, R36 covers dates — uncertain); 12월 22일 이후 -> from Dec 22 on; 1월 6일부터 -> from Jan 6; 12월 26일부터 -> from Dec 26; 10:00~17:00; 20명 -> 20; 1벌만 -> only ≤1/person; 만 13세 미만 -> under 13; 7일 이내 -> within 7 days; 12월 27일 14:00; 8,000원 -> 8,000 won.
- §3: 08:00/14:00; 18:00–21:00, 52 €, 10:00–16:00, 89 €; über 70 Jahre -> Over-70s (exclusive); 39 €; bis zu 10 / bis zu 8 -> ≤10 / ≤8; 07:00; unter 12 Jahren -> <12; einmal -> ≤1×; mindestens 5 Tage -> ≥5 days; 15 %; 1. bis 23. Dezember -> Dec 1–23 (kept); bis zu 20 Stollen -> ≤20; bis zu 30 Laiben -> ≤30 loaves; 17:30; 12:00.
- §4: 08:30/17:00; 10:00/14:00; yaklaşık 90 dakika -> ~90 min; 240 TL, 180 TL; en fazla 15 -> ≤15; 15 kişiden fazla -> >15; sınır 8 -> ≤8 people; 65 yaşından büyük -> >65; %50; her 10 öğrenci -> per 10 students; en geç bir gün önceden -> ≥1 day ahead; en az 3 gün -> ≥3 days; %75; bir kez -> ≤1×; ikinci değişiklik 50 TL -> 2nd change 50 TL; en az 7 gün -> ≥7 days; 10–16 Kasım -> Nov 10–16; en az 200 kg -> ≥200 kg; en az 2 gün -> ≥2 days; en fazla 6 şişe -> ≤6 bottles; 18:00; 1'inde 09:00.

## tok.py output (STEP 5)
```
originals.txt {'o200k_base': [3690, 0.0], 'cl100k_base': [4649, 0.0]} {'1': 801, '2': 680, '3': 941, '4': 1268}
payload_mnc30x.txt {'o200k_base': [2337, 36.7], 'cl100k_base': [2396, 48.5]} {'1': 606, '2': 384, '3': 607, '4': 740}
baselines/a_terse.txt {'o200k_base': [2137, 42.1], 'cl100k_base': [2191, 52.9]} {'1': 533, '2': 370, '3': 556, '4': 678}
```

## Per-section payload vs terse (information only)
| § | terse | payload | Δ |
|---|---|---|---|
| §1 | 533 | 606 | +73 |
| §2 | 370 | 384 | +14 |
| §3 | 556 | 607 | +51 |
| §4 | 678 | 740 | +62 |
| total | 2137 | 2337 | +200 |

## Payload vs target
2337 ≤ 2354 (round(0.85 × 2770)) — target met by 17; 15.6% below MNC30. STEP 5 undo not needed; no restoration removed.

## Uncertain points
- §2 names: person names written in Hangul (최민준, 박서연) per the Keep rule; place/organisation names (Hanbit-gu, Traffic Administration Division, Hanbit-gu Cycling Federation) left romanized as in terse (Hangul costs ±0 / +4).
- §2 "밤 10시 이후" left "after 22:00" (R36 is written for start dates; inclusive reading of 이후 not applied to the time).
- §4 Burak "never sign any document as head guide" left without repeated subject (single verb, not a never-list).
- §3 "nur 39 €" (price for over-70s) not given "only" (R38 read as group exclusivity; price word judged non-exclusive).
- §3 "die Verschiebung muss …" written "any move must …" (R39 'if unsure, keep any').
- Per-R-item table charges combined rows to their first-listed item.
