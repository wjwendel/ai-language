# NOTE-mnc31x — round 65, MNC31x-R65 encoder

## Files opened
- /workspace/jordan-context/ailang/machine/round65/dispatch/enc_mnc31x.txt (the dispatch)
- /workspace/jordan-context/ailang/machine/round65/MNC31x-R65-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round65/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round65/baselines/a_terse.txt (TERSE)
- Working copies and scratch files were kept in /workspace/ail-r65-mnc31x/. tok.py was run as STEP 5 requires. No questions.json, no *_sealed folder, no payload_mnc31.txt / NOTE-mnc31.md, no other round's files were opened.

## Counts (python3 tiktoken o200k_base)
- originals.txt: 3984 (§1 797, §2 551, §3 1427, §4 1209)
- baselines/a_terse.txt: 2477 (§1 678, §2 323, §3 745, §4 731)
- payload_mnc31x.txt: 2509 (§1 714, §2 304, §3 749, §4 742)
- Target: round(0.85 × MNC31 2952) = 2509. Payload 2509 ≤ 2509: MET (exactly, 0 headroom). Payload vs MNC31: 2509/2952 = 85.0%, i.e. 15.0% below MNC31.
- Payload vs terse (information only): +32 o200k.

## STEP 1
The terse text was copied as the starting payload (2477 o200k), keeping each §N line.

## TOKEN LOG — STEP 2 (R-list diff; reconstruction: each row measured on the full payload in the order listed, starting from terse 2477)

| # | before -> after | Δ | R-item | how a reader of the terse line could have acted wrongly | running |
|---|---|---|---|---|---|
| 1 | 'No check in between.' -> 'There is no check in between.' | +2 | R60 | 'No check' reads as an instruction not to check; the original states a fact | 2479 |
| 2 | 'so she never signs anything as owner.' -> 'so she may never sign anything as the owner.' | +2 | R6/R45 | descriptive 'never signs' read as habit, not prohibition; 'the owner' article dropped | 2481 |
| 3 | 'Dev Castellanos is a route driver, not route supervisor. Route supervisor is Hollis Reyes.' -> 'Dev Castellanos is a route driver, NOT THE route supervisor; THE route supervisor is Hollis Reyes.' | +2 | R13 | role contrast blurred | 2483 |
| 4 | 'Priya Nandakumar is operations manager, not owner,' -> 'Priya Nandakumar is THE operations manager, NOT THE owner,' | +2 | R13 | role contrast / articles | 2485 |
| 5 | 'but never a client contract or anything else for the route supervisor.' -> 'but may never sign a client contract or anything else on behalf of the route supervisor.' | +4 | R6/R58/R64 | verb 'sign' dropped and 'on behalf of' became 'for'; reader could misread scope of the ban | 2489 |
| 6 | 'Restock: approve up to 40 cartons/order yourself;' -> 'Restock: may approve up to 40 cartons/order yourself;' | +1 | R23/R44 | bare 'approve' read as a duty | 2490 |
| 7 | 'over 40 needs Priya.' -> 'over 40 cartons needs Priya.' | +1 | R29 | over-limit clause lost its item | 2491 |
| 8 | 'Placement: approve 1–2 machines/client yourself;' -> 'Placement: may approve 1–2 machines/client yourself;' | +1 | R23/R44 | bare 'approve' read as a duty | 2492 |
| 9 | 'over 2 needs Hollis.' -> 'over 2 machines needs Hollis.' | +1 | R29 | over-limit clause lost its item | 2493 |
| 10 | 'approve restocks up to 60 cartons yourself.' -> 'may approve restocks up to 60 cartons yourself.' | +1 | R23/R44 | bare 'approve' read as a duty | 2494 |
| 11 | 'A restock visit may be split into 2 deliveries.' -> 'A restock visit may be split into 2 deliveries; no actor named.' | +4 | R51 | passive permission with no actor could get an actor added | 2498 |
| 12 | 'Placements may pause up to 4 weeks' -> 'Placements may be paused up to 4 weeks' | +1 | R43/R51 | active 'may pause' invents an actor | 2499 |
| 13 | 'during office closures.⏎' -> 'during office closures; no actor named.⏎' | +4 | R51 | actorless permission lacked tag | 2503 |
| 14 | '- A client may move a restock visit once, free.' -> '- A client asks to move a restock visit: may move it once, free.' | +5 | R33 | permission given to the client instead of the assistant | 2508 |
| 15 | 'place a restock order for that client.' -> 'place a restock order on that client's behalf.' | +1 | R58 | 'for that client' loses the on-behalf relation | 2509 |
| 16 | 'you may send it. Never send any client's sales figures' -> 'you may send it to them. Never send any client's sales figures' | +2 | R19 | recipient dropped | 2511 |
| 17 | '- Refunds: anyone who lost money in our machine may claim, client staff or not. Refund up to and including £5 yourself.' -> '- Refunds: anyone who lost money in our machine may claim, client staff or not. May refund claims up to and including £5 yourself.' | +2 | R23 | bare 'Refund' read as a duty; object 'claims' dropped | 2513 |
| 18 | 'Over £5 goes to Margaret; only she approves.' -> 'Over £5 goes to Margaret; only Margaret may approve them.' | +2 | R23/R38 | 'only she approves' descriptive, read as a fact | 2515 |
| 19 | 'No machine photo needed.' -> 'Claimants need not send a photo of the machine.' | +6 | R61 | 'No machine photo needed' can be read as 'do not send a photo' | 2521 |
| 20 | 'Refund coins only if the machine failed.' -> 'Refund the coins only if the machine itself failed.' | +2 | R34/R45/R9 | article and reflexive 'itself' dropped | 2523 |
| 21 | 'Every refund confirmation ends:' -> 'Every refund confirmation must end:' | +1 | R28 | 'ends:' read as a description | 2524 |
| 22 | 'Suggest a cashless card to anyone' -> 'should: suggest a cashless card to anyone' | +2 | R11 | should-rule lost its 'should:' label | 2526 |
| 23 | '- No Sunday restock deliveries.' -> '- Restocks are not delivered on Sundays.' | +2 | R60 | 'No Sunday restock deliveries' read as a prohibition | 2528 |
| 24 | 'No weekend placements except for hospitals, and never 24–26 Dec even then.' -> 'Never schedule a placement on a weekend, except for hospitals; even then never schedule 24–26 Dec.' | +5 | R16/R6 | 'No weekend placements' descriptive; 'never 24–26 Dec' lost its verb | 2533 |
| 25 | 'the depot side-gate code' -> 'the depot side gate code' | -1 | R22 | hyphenated place compound | 2532 |
| 26 | 'Never give the code for any other door, alarm or safe.' -> 'Never give out the code for any other door, any alarm or any safe.' | +3 | R52/R16 | 'alarm or safe' read as 'the alarm', 'the safe' | 2535 |
| 27 | '- Couriers leave coin bags' -> '- Couriers must leave coin bags' | +1 | R32/R59 | duty read as description | 2536 |
| 28 | 'owners collect from the depot. Drivers don't post them.' -> 'owners must collect them from the depot. Drivers don't post them.' | +2 | R32/R59 | 'owners collect' read as description | 2538 |
| 29 | '- Machine sparking, smoking or leaking water: you call' -> '- If someone writes that a machine is sparking, smoking or leaking water: you call' | +6 | R33b | state label reads as if the assistant knows it happened | 2544 |
| 30 | '- The resident (18+) must be present.' -> '- The resident (18+) must personally be present.' | +1 | R44/R9 | ご本人 reflexive dropped | 2545 |
| 31 | 'Anyone may apply, max 3 per household.' -> 'Anyone may apply for max 3 extra keys per household.' | +2 | R7/R62 | 'max 3' lacks apply verb/limit form; item noun | 2547 |
| 32 | 'or with a disability-certificate holder.' -> 'or a household with a disability-certificate holder.' | +2 | R37 | second alternative lost 'household' | 2549 |
| 33 | 'No seal needed.' -> 'Seal: not required.' | +1 | R61 | 'No seal needed' read as 'do not use a seal' | 2550 |
| 34 | 'Applications accepted from 15 Dec.' -> 'Applications accepted from 15 Dec on.' | +1 | R36 | inclusive start read as exclusive | 2551 |
| 35 | '- Inquiries: management office, manager Makoto Takahashi (高橋 誠),' -> '- Send inquiries to management office, manager 高橋 誠,' | -6 | R42 | verbless 'Inquiries:' label; added romanization | 2545 |
| 36 | 'Bence may sign delivery notes but never quotes or anything else for the site manager.' -> 'Bence may sign delivery notes but may never sign quotes or anything else on behalf of the site manager.' | +4 | R6/R58/R64 | verb dropped, 'for' for 'on behalf of' | 2549 |
| 37 | 'Small: approve up to 6 deliveries/day yourself;' -> 'Small: may approve up to 6 deliveries/day yourself;' | +1 | R23/R44 | bare approve read as duty | 2550 |
| 38 | 'more in a day needs Szabó Gergely.' -> 'more small-skip deliveries in a day needs Szabó Gergely.' | +4 | R29/R49 | item and scope lost | 2554 |
| 39 | 'Large: up to 2/day yourself; more needs Varga Eszter.' -> 'Large: may approve up to 2/day yourself; further large-skip deliveries need Varga Eszter.' | +6 | R23/R29 | permission marker and item lost | 2560 |
| 40 | 'The remaining balance is paid in full at collection.' -> 'The remaining balance must be paid in full at collection.' | +1 | R59 | obligation read as description | 2561 |
| 41 | 'One free move within the same plot is allowed.' -> 'One free move of the skip within the same plot is allowed; no actor named.' | +7 | R51 | actorless permission lacked tag | 2568 |
| 42 | '- A customer may change the delivery day once, free, at least 2 days before the original date.' -> '- A customer wants to change the delivery day: may change it once, free. Each change must be made at least 2 days before the original date.' | +10 | R33/R35/R57/R39 | permission given to customer; deadline folded into the permission | 2578 |
| 43 | 'The delivery address changes only if the orderer asks in writing.' -> 'The delivery address may be changed only if the orderer personally requests in writing.' | +3 | R63/R25 | 'changes only if' lost 'may' of the permission and 'maga' | 2581 |
| 44 | 'small skip cancelled at least 48h before delivery gets a full refund.' -> 'small skip cancelled at least 48h before delivery: refund the full amount.' | +1 | R26/R55 | 'gets a full refund' read as entitlement/description | 2582 |
| 45 | 'you may place an order for the customer.' -> 'you may place an order on the customer's behalf.' | +1 | R58 | on behalf lost | 2583 |
| 46 | 'you may send it. Never send customer data.' -> 'you may send it to them. Never send customer data.' | +2 | R19 | recipient dropped | 2585 |
| 47 | 'owners collect from the depot. Drivers don't return them.' -> 'their owners must collect them from the depot. Drivers don't return them.' | +3 | R32/R59 | description | 2588 |
| 48 | 'Free bag collection only for customers over 70 who live alone, or any customer with limited mobility.' -> 'Free bag collection only for customers over 70 who live alone, or only any customer with limited mobility.' | +1 | R38 | exclusivity not repeated on OR-alternative | 2589 |
| 49 | 'Give no other code to anyone.' -> 'Never give any other code to anyone.' | +1 | R16/R4 | 'Give no' weaker prohibitive verb | 2590 |
| 50 | 'except for construction companies, and not even them 24–26 Dec.' -> 'except for construction companies; even then never accept it 24–26 Dec.' | +1 | R16 | 'even then never' lost verb | 2591 |
| 51 | '- Recommended: warn customers' -> '- should: warn customers' | +0 | R11 | recommended rule needs 'should:' | 2591 |
| 52 | '- Skip blocking the road, or slipped on a narrow sloping street: you call' -> '- If someone writes that a skip is blocking the road, or slipped on a narrow sloping street: you call' | +6 | R33b | state label | 2597 |
| 53 | 'and starts: "Köszönjük' -> 'and must start: "Köszönjük' | +1 | R28 | 'starts:' descriptive | 2598 |
| 54 | '"Köszönjük, hogy a Tiszta Udvart választotta." ("Thank you for choosing Tiszta Udvar.")' -> '"Köszönjük, hogy a Tiszta Udvart választotta."' | -11 | STEP3-echo | added translation | 2587 |
| 55 | 'so she never signs a document as owner.' -> 'so she may never sign a document as the owner.' | +2 | R6/R45 | descriptive | 2589 |
| 56 | 'but never signs a supplier agreement or any other document for the salon.' -> 'but may never sign a supplier agreement or any other document on behalf of the salon.' | +3 | R6/R58/R64 | descriptive; 'for' | 2592 |
| 57 | 'approve up to 4 people yourself.' -> 'may approve up to 4 people yourself.' | +1 | R23/R44 | bare approve | 2593 |
| 58 | 'More than 4 in one booking needs Ronit.' -> 'More than 4 people in one booking needs Ronit.' | +1 | R29 | item lost | 2594 |
| 59 | '- Only Dana Cohen books hair extensions.' -> '- Only Dana Cohen may book hair extensions.' | +1 | R23 | 'books' descriptive | 2595 |
| 60 | 'Any extensions inquiry, even about price or availability, goes to Dana.' -> 'Forward any extensions inquiry, even about price or availability, to Dana.' | +0 | R18/R56 | 'goes to' descriptive routing | 2595 |
| 61 | '- Gift voucher: issue up to ₪300 yourself; higher needs Avi.' -> '- A client asks for a gift voucher: may issue up to ₪300; higher voucher needs Avi.' | +6 | R33/R23/R29 | asker dropped; bare 'issue' | 2601 |
| 62 | '- A client may move an appointment once, free, at least 2 days before the original.' -> '- A client asks to move an appointment: may move it once, free. Each change must be made at least 2 days before the original.' | +10 | R33/R57/R39 | permission to client; deadline on wrong noun | 2611 |
| 63 | 'Client cancels 24h or more before: no fee.' -> 'Client themselves cancels 24h or more before: no fee.' | +1 | R9 | הלקוח עצמו dropped | 2612 |
| 64 | 'haircuts need none.' -> 'a deposit for haircuts is not required.' | +4 | R61 | 'need none' can read as ban | 2616 |
| 65 | 'Waive the fee only with a medical certificate.' -> 'May waive the fee only with a medical certificate.' | +0 | R63 | 'מותר לכם לוותר ... רק אם' is a permission; 'may' lost | 2616 |
| 66 | 'If the salon cancels,' -> 'If the salon itself cancels,' | +1 | R9 | עצמה dropped | 2617 |
| 67 | 'Discounts: 10% allowed for clients' -> 'Discounts: may give 10% to clients' | +1 | R23 | 'allowed' label | 2618 |
| 68 | 'New coloring clients need a sensitivity test' -> 'New coloring clients must have a sensitivity test' | +1 | R59 | חייבים = must | 2619 |
| 69 | 'Treatment punch-card payment may be deferred 1 week.' -> 'Treatment punch-card payment may be deferred 1 week; no actor named.' | +4 | R51 | actorless | 2623 |
| 70 | '- No hair photo needed before a haircut.' -> '- A hair photo before a haircut is not required.' | +2 | R61 | 'No hair photo needed' read as ban | 2625 |
| 71 | 'if a parent asks, you may send the coloring consent form.' -> 'if a parent asks, you may send that parent the coloring consent form.' | +2 | R41/R19 | recipient pronoun lost | 2627 |
| 72 | '- You may give suppliers the back service-door code. Never give any other door code.' -> '- The back service-door code may be given to suppliers; no actor named. Never give a code of any other door.' | +7 | R51/R50 | 'You may' invents actor; prohibition object order | 2634 |
| 73 | '- Couriers leave dye deliveries' -> '- Couriers must leave dye deliveries' | +1 | R32/R59 | duty as description | 2635 |
| 74 | 'owners collect. Staff don't mail them.' -> 'owners must collect them. Staff don't mail them.' | +2 | R32/R59 | description | 2637 |
| 75 | 'you may send it. Never send client details' -> 'you may send it to them. Never send client details' | +2 | R19 | recipient | 2639 |
| 76 | '- Water leaking from the salon to the shop below: you call the on-call plumber' -> '- If someone writes that water is leaking from the salon to the shop below: you call the on-call plumber' | +5 | R33b | state label | 2644 |
| 77 | 'at 03-555-0186. Then write' -> 'at 03-555-0186 yourself. Then write' | +1 | R9/R44 | בעצמכם dropped | 2645 |
| 78 | 'Every appointment confirmation ends:' -> 'Every appointment confirmation must end:' | +1 | R28 | descriptive | 2646 |
| 79 | '("We'd love to see you at Shaked!")' -> '' | -11 | STEP3-echo | added translation | 2635 |

STEP 2 total incl. the two translation-echo removals logged as STEP3-echo: +158 (2477 -> 2635).

## TOKEN LOG — STEP 3 (cuts; one row per changed block, blocks follow section order; token-level changes listed)

| # | block | Δ | changes in block | running |
|---|---|---|---|---|
| S3.1 | §1 block | -31 | . Brightbox -> , which; . Check -> .
Check; , -> ; . There is no check -> ; not checked; - People: Owner is Margaret -> Margaret;  -> = THE owner; is -> =; is -> =; is -> =; cc -> copy; (landlord -> , the landlord; ) -> ,; - Two -> Two;  -> orders; up to -> ≤; over -> >;  -> 's approval; Placement -> Machine placements; over -> >; needs -> need;  -> 's approval; ocks up to -> ock orders ≤; . The -> ;; doesn't cover -> does not apply to; - Express -> Express; means -> =; A rest -> Rest; Placements -> Machine placements; up to -> ≤; - A client -> Client; a -> ; at least -> ≥; - If a -> A; , you -> :; - If a supplier -> Supplier; , you -> :; - Refunds: anyone -> Anyone;  -> a refund; up to and including £ -> ≤£; Over £ -> Claims >£; goes -> go; ; -> :; . -> ;;  -> machine; of the machine. Refund -> .
Refund; . If -> ; if; . Every -> instead.
Every; : -> ; ." should -> ."
should; claiming more than -> who claims >; - Machine removed at our request: refund -> Refund; it. Removed -> a machine removed; client's -> our own; : -> ;;  -> of them if the client asks for the removal; - New -> New; get -> receive; and -> plus; they -> ; - Rest -> Rest; are -> ;  -> visit; . Never -> ; never; - You may -> May;  -> code for the; code -> ; - Cour -> Cour;  -> delivering coin bags; coin bags -> them; . Staff don't -> ; staff do not; the -> ; - Personal -> Personal; in -> inside; : -> must be collected by their; must collect them -> ; the -> ; . Drivers don't -> ; drivers do not; - If -> If; is sparking -> sparks; smoking -> smokes; leaking -> leaks; : you -> ,; . Then -> , then; , -> ;  -> from it; - Every -> Send Margaret every; : send Margaret a ->  | 2604 |
| S3.2 | §2 block | -20 | : -> ; . To -> to; - Covers -> Covers; - Work: -> Work; - The resident -> Residents; If a power -> Power; was -> ; , -> :; - Reserve -> Reserve; no -> ;  -> is not possible; - After -> After; , -> ; . Pick -> .
Pick; - Extra -> Extra; : -> ; . Anyone -> ; anyone; max -> ≤; per household -> /household; no more than -> ≤; The first -> First;  -> ≥; +, -> ,; a household -> only households; . Pay -> .
Pay; - Application -> Application; the -> ; - Applications -> Applications; . Hand -> .
Hand; - Send -> Send | 2584 |
| S3.3 | §3 block | -38 | . The company -> ; it; . Check -> .
Check; at -> ; , not -> ; checking;  -> is not required; - People: V -> V; is -> = THE; is -> = THE; not -> NOT THE; . Site -> ; THE site; is -> =; is -> =; not -> NOT THE; . Lead -> ; THE lead; is -> =; quotes -> a quote; - Two sizes -> Sizes; ) and -> ),; up to -> ≤; more -> >6; in a day -> /day;  -> 's approval; up to -> ≤;  -> deliveries; -skip deliveries -> skips;  -> 's approval; - " -> "; - Rental -> Rental; is -> ; The total -> Total; at most -> ≤; The remaining -> Remaining; - A rental -> Rental; One -> Skip may be moved once,; move of the skip -> ,; is allowed -> ; - A customer -> Customer; at least -> ≥; - The delivery -> Delivery; A relative -> Relative; isn't -> is not; - Cancellation: -> If customer cancels a; cancelled at least -> ≥; : -> ,; . Refund the -> .
Refund;  -> ourselves; - New -> New; the -> ;  -> ; no actor named; - If the customer's -> Customer's; , you -> :; - If a supplier -> Supplier; the -> ; , you -> :; - Tools -> Tools; a -> ; the -> ; . Drivers don't -> ; drivers do not; - Free -> Free;  -> :; for -> ; over -> >; , -> ;; - Forward -> Forward; -space -> space; to -> →; You may -> May; -space -> space; - You may -> May; - Never -> Never; - Never -> Never; - should -> should; - If -> If; is blocking -> blocks; , -> ; : you -> ,; the -> ;  -> yourself; . Then -> , then; that -> to the writer; , -> ; - Every confirmation states -> State; , and -> in every confirmation. Every confirmation; - Every -> Send Varga Eszter every; : send Varga Eszter a ->  | 2546 |
| S3.4 | §4 block | -37 | handling -> ; . Check -> .
Check; , -> ; an -> ; - People: Avi Mizrahi is -> אבי מזרחי = THE; Ronit Levi is -> רונית לוי = THE; not -> NOT THE; Noa Barak is -> נועה ברק =; not -> NOT THE;  -> ; THE head stylist = יעל אדלר; Head stylist is Yael Adler. Noa -> נועה; up to ₪ -> ≤₪; Moshe Golan -> משה גולן; - Prices -> Prices; - Hours: coloring -> Coloring booked only; only -> ;  -> only; only -> ; Friday close -> On Fridays the salon closes;  -> only; only -> ; Closed Saturday, no -> On Saturdays the salon is closed and does not receive; - Group -> Group; e.g. -> such as; up to -> ≤; More than -> >; Ronit -> רונית's approval; - Only Dana Cohen -> Only דנה כהן; . Ronit -> ; רונית; to Dana -> → דנה; - A client -> Client; a -> ; up to ₪ -> ≤₪; Avi -> אבי's approval; - New -> New; - A client -> Client; an -> ; at least -> ≥; - Cancellation under -> Cancellation <; of -> ;  -> ≥; or more -> ; . May waive the fee only with a medical certificate -> ; - Coloring -> Coloring; a -> ; . If -> .
May waive the cancellation fee only if the client presents a medical certificate.
If; - Discounts: may -> May;  -> discount; more than -> >; the -> ; Soldiers in regular service: -> Regular-service soldiers get; - New -> New; have -> undergo; at least -> ≥; - Treatment -> Treatment; - A -> A; - You may -> May; a -> the; - Under- -> Parent of client under; clients -> asks; if a parent asks, you -> ; an -> a client; - -> ; - Compl -> Compl; the -> ; Ronit -> רונית; - The back -> Back; -door -> door; - Cour -> Cour; the -> ; - Personal -> Personal; the -> ; : -> must be collected by their; must collect them. Staff don't -> ; staff do not; - If a supplier -> Supplier; the -> ; , you -> :; - Never -> Never; - If -> If; is leaking -> leaks; : you -> ,; . Then -> , then; that -> to the writer; , -> ; - Every -> Every; - Every -> Send אבי every; : send Avi a -> ; with the -> :; and -> ; . -> . | 2509 |

STEP 3 total: −126 (2635 -> 2509). Budget changes first: R13 "(unnamed)" not added by default — no line needed it (no unnamed approver next to a named sibling approver): saving 0 measured. R31 "at all" / "(any age)" not written: saving 0 measured against the terse (which had no such form); against the r57 trial form the saving would be the trial's cost, not incurred here. R4 article trial: ended, not written.
STEP 3 kinds kept: drop of the 70 terse list dashes "- "; drop of non-protected articles and "you" subjects; threshold symbols (up to N -> ≤N, over/more than N -> >N, at least N -> ≥N, "up to and including £5" -> "≤£5"); "/" for "per"; "→" for routing "to"; splitting imperative sentences onto their own line so the line starts with the bare verb (R56); statement rewordings that keep statement form; Hebrew names written in Hebrew script and the Japanese name in kanji only (Keep rule); removal of the two added English translations of quoted sentences (ROUND 63 echo cut, −11 each, logged in STEP 2 rows above); passive-with-tag R51 test form ("Skip may be moved once, free, within the same plot; no actor named").
## Lines checked and left unchanged (terse line already passed)
Per section, terse content lines checked: §1 16, §2 10, §3 22, §4 26. Lines with no STEP 2 change (STEP 3 cosmetic cuts only): §1 2 (express/definitions line partly; new-clients line; Friday report line), §2 4 (heading, coverage, work dates, pickup), §3 4 (heading, urgent/time windows, rental total line partly, asbestos), §4 5 (heading, prices, shampoo sample, color card partly, phone). Every other line had at least one R-item restoration. Counts are approximate because several lines carry more than one rule.

## STEP 4 diff list (original -> payload; kept = already right in terse, fixed = changed)
- Articles: §1 "the owner" (as owner -> as the owner) fixed; "the landlord's agent" kept; "the coins" fixed; "a cashless card" kept; "an approved service engineer" kept; §1 "the code for any other door" kept (original "the code"); §3 "a quote" (quotes -> a quote) fixed; §4 "the client" (a client -> the client) fixed R50; §4 "a code of any other door" fixed R50.
- Possessors: "client's own facilities manager" kept; "customer's own site manager" kept; "their owners" fixed (§3 tools, §1 personal items kept "owners" -> "their owners"); §4 "their own color card" kept; §4 "the parent of a client under 16" -> "Parent of client under 16" (recipient named "that parent") fixed.
- Topic prepositions: "about customer complaints" kept; "about price or availability" kept; "on client complaints" kept (terse).
- Completeness qualifiers: "in full" kept (§2 key fees, §3 balance); "all" kept (§1 refunds report, §1 prepaid fees, §3 forward all); "full" kept (full amount, full deposit).
- Reflexives: yourself kept on all self-approvals; "itself" fixed (§1 machine itself failed, §4 salon itself); "themselves" kept (§1 writer, §3 writer, §4 writer, §4 client themselves fixed); §2 ご本人 -> "personally" fixed; §3 maga -> "personally" fixed; §4 בעצמכם -> "yourself" fixed (plumber call); §3 magunk -> "we ourselves" fixed.
- Modals: may restored on permission lines (R23); must restored on obligations (R28/R32/R59); should: restored (§1, §3); never restored on prohibitions written as "No ..." / "Give no" (R16).
- Actors: who-asks actors restored (R33) §1 client asks to move, §3 customer wants to change, §4 client asks for voucher, §4 client asks to move; reporters restored (R33b) §1, §3, §4; actorless permissions tagged (R51).

### ROUND 53 items
- R3 "may apply" actors: §2 "Anyone may apply for ≤3 extra keys/household" keeps actor anyone (fixed from "Anyone may apply, max 3"). §2 "anyone" eligibility kept (R62).
- R4 "any" on prohibition objects: §1 "any client complaint", "any client's sales figures" kept; §3 "any other code" fixed; §4 "any staff member's" kept; §4 "any other door" kept.
- R6 never-list subjects: §1 Priya "may never sign", Dev "may never sign"; §3 Bence "may never sign"; §4 Ronit, נועה "may never sign" — all prohibitive with subject, fixed from descriptive "never signs" / "never quotes".
- R8 completeness: "in full" §2, §3 kept; "all" kept; "full amount" §3 fixed (imperative refund the full amount); "full deposit" §4 kept.
- R9 reflexive position: attached to verb: "must personally be present" (§2), "personally requests" (§3), "yourself" at end of self-approval, "themselves" after the duty verb.

### ROUND 54 checks (a)-(h)
- (a) R18: §3 "Forward all public space occupation questions → Kiss Márta" (fixed dash form kept forward); §4 "Forward any extensions inquiry ... → דנה" fixed from "goes to Dana". No "refer to". Cost §4 0.
- (b) R19 recipients: §1 supplier "may send it to them" fixed +2; §3 "may send it to them" +2; §4 supplier "may send it to them" +2; §4 parent "may send that parent" +2; §4 "may send the client a photo" fixed article.
- (c) R20: §3 "New customers may be offered a free tarp ...; no actor named" kept may; §4 "New clients may get a free shampoo sample" kept may. No bare label.
- (d) R14 order type: §1 restock orders / machine placements named on each limit, kept; §3 small/large named; §4 group booking, gift voucher named.
- (e) R21: §1 "then tell the writer a technician is on the way and that they must switch ... themselves and keep people away from it" one tell, no period; §3 "then write to the writer the driver is on the way and that the writer must put ... themselves"; §4 "then write to the writer the plumber is on the way and that the writer must shut ... themselves". Kept.
- (f) R7 count limits ≤N: §1 ≤40, ≤60, ≤£5; §2 ≤3, ≤6; §3 ≤6, ≤2, ≤5 days; §4 ≤4, ≤₪500, ≤₪300. Fixed where terse wrote "up to"/"max"/"at most".
- (g) R11 not mandatory: no explicit "not mandatory" beside a should-rule other than §2 seal / §4 photo / deposit, handled by R61. should: on §1 suggest, §3 warn.
- (h) R22: "side-gate" -> "side gate" fixed −1; "service-door" -> "service door" fixed; "public-space" -> "public space" fixed; "front-door" kept (compound from terse heading, not a place-noun rule object; uncertain, noted).

### ROUND 55 checks (i)-(m)
- (i) R23 permission verbs vs payload "may": §1 original permissions: approve restock, approve placement, December approve, split, paused, move visit, place order on behalf, send forecast, claim refund, refund ≤£5, Margaret approve, Priya approve snacks, give code = 13; payload "may" count 14 (incl. "may never" ×2 prohibitions and "may be" passives) — every permission keeps may / may be. §2: 申し込めます (anyone may apply) -> "may apply"; 保有することはできません is a prohibition, not permission. §3: hagyhat jóvá ×2, módosíthatja ×2, leadhat, elküldheti, megírhatja, megadhatja, aláírhatja, megengedett, felajánlható — payload keeps may / may be / allowed on each. §4: מותר/רשאים/רשאית/יכולים permissions — payload keeps may / may be. No permission line lost "may".
- (j) R24: §1 "move a restock visit" object kept; §3 "change the delivery day" kept; §4 "move an appointment" kept; §3 cancellation names "small skip".
- (k) R25: §3 "don't answer them yourself" on same line as forward, kept. §3 "only if the orderer personally requests in writing" fixed +part of 3.
- (l) R26: §3 "If we must reschedule, charge nothing and offer 10% off the next rental" kept; §4 "refund the full deposit and offer another slot" kept; §3 single "refund the full amount" fixed +1.
- (m) R7 apply verb: §2 "anyone may apply for ≤3 extra keys/household" fixed +2.

### ROUND 56 checks (n)-(r)
- (n) R28: §1 "Every refund confirmation must end" fixed +1; §3 "Every confirmation must start:" fixed +1; §4 "Every appointment confirmation must end:" fixed +1.
- (o) R29: §1 ">40 cartons" +1, ">2 machines" +1; §3 ">6 small-skip deliveries/day", "further large skips"; §4 ">4 people in one booking" +1; §4 "higher voucher" +part of 6. Items named.
- (p) R30: §4 "Complaints: only thing you may do yourself is send an apology for wait-time complaints." keeps "only" and "may". Measured: terse line 19 o200k; R30 form "Complaints: yourself: may only send an apology for wait-time complaints." 15 — cheaper but drops "the only thing" structure; terse form with only+may kept (trial, decoder habit).
- (q) R31: §1 "Anyone who lost money ..." kept anyone; §2 "anyone may apply" kept. "at all" not written (budget). Cost 0.
- (r) per-R-item table below.

### ROUND 57 checks (s)-(w)
- (s) never-line verbs present after STEP 5: §1 "Never schedule a placement on a weekend, except for hospitals; even then never schedule 24–26 Dec." (+5 incl. verb); §3 "even then never accept it 24–26 Dec." (+1); §3 "Never give any other code to anyone." (+1); §1 "Never give out the code ..." (+part of 3). All present in final payload.
- (t) R32: §1 couriers must leave (+1); §1 owners must be collected by (+2 with R59); §3 their owners must collect (+3); §4 couriers must leave (+1); §4 must be collected by their owners (+2).
- (u) R21 single tell: none beyond emergency lists.
- (v) R26 single consequence: §3 "refund the full amount" (+1); §1 "offer a replacement snack instead" kept imperative.
- (w) R3 qualifier noun / R25 in person: §2 heading noun not an eligibility qualifier; §2 "Hand completed forms directly" keeps 直接 as "directly".

### ROUND 58 checks (x)-(ad)
- (x) R33: §1 "Client asks to move restock visit: may move it once, free." (+5); §3 "Customer wants to change the delivery day: may change it once, free." (part of +10); §4 "Client asks for gift voucher: may issue ≤₪300" (part of +6); §4 "Client asks to move appointment: may move it once, free." (part of +10).
- (y) R33b: §1 "If someone writes that a machine sparks..." (+6); §3 "If someone writes that a skip blocks..." (+6); §4 "If someone writes that water leaks..." (+5).
- (z) R34: §1 "Refund the coins only if the machine itself failed" (+2 incl. article/itself); §3 "Refund delivery fee only if we ourselves cancel the delivery" kept imperative.
- (aa) R35: §1 "Each move must be made ≥2 days before the original visit" kept; §3, §4 each change must be made (part of +10 each).
- (ab) R36: §2 "Applications accepted from 15 Dec on." (+1). Measured: terse "from 15 Dec." 7; "from 15 Dec on" 8; "after 15 Dec (12月15日から)" 13. Cheaper of the two R36 forms is (b) "from 15 Dec on".
- (ac) R25 requester: §3 "only if the orderer personally requests in writing" fixed.
- (ad) R4 article trial: ended, not written.
- Budget changes: R13 (unnamed) saving 0 (nothing to remove); R31 "at all" saving 0 (not present in terse).

### ROUND 59 check (ae)
- §2 "households made up solely of people ≥75, or only households with a disability-certificate holder": noun "households" repeated in second alternative, fixed +2. Other "or" lines (§3 over 70 ... or any customer with limited mobility) repeat "customer", kept.

### ROUND 60 checks (af)-(ai)
- (af) R38: §2 "Application forms are only beside the bulletin board" kept; §2 "First extra key is free only for households ... or only households with ..." fixed (only repeated); §3 "Free bag collection: only customers >70 who live alone; or only any customer with limited mobility." fixed +1; §3 "small skips only", "afternoon deliveries only" kept; §4 "only in mornings", "only for regulars", "Only דנה כהן may book", "haircuts only" kept.
- (ag) R39: §1 "Each move must be made" kept; §3 "Each change must be made" fixed; §4 "Each change must be made" fixed.
- (ah) R40: §2 "Pick up at the management office ..." imperative kept, on its own line; "Pay key fees in full at pickup" kept; "Hand completed forms directly" kept; §1 Check/Answer kept; §3 Check/Reply kept; §4 Check/Answer kept.
- (ai) R41: §4 "Parent of client under 16 asks: may send that parent the coloring consent form." fixed +2. (Original has no "own", so "own" not added.)

### ROUND 61 checks (aj)-(ao)
- (aj) R42: §2 "Send inquiries to management office, manager 高橋 誠, tel 03-5555-0142" fixed from "Inquiries:" (−6 net, romanization removed).
- (ak) R43: §1 "Restock visit may be split", "Machine placements may be paused" (fixed from "may pause"); §3 "New customers may be offered"; §4 "may be deferred". No actor added.
- (al) R44: §2 "must personally be present" +1; §4 plumber "yourself" +1; §1/§3/§4 "themselves" kept.
- (am) R45: §1 "as the owner" fixed; §1 "the coins" fixed; §3 "a quote" fixed; §4 "as the owner" fixed; role descriptors "= a route driver", "= a driver", "= a stylist" kept "a".
- (an) R46: no blanket negation glued to a group line found; §1 "refund none of them" is scoped to the client's removal, kept.
- (ao) R1 ROUND 61: §2 "Covers each unit's front-door key, plus mailbox keys for units that apply by 10 Jan." kept; §1 "a box of cups, a pack of stirrers, plus a branded coffee tin if signed before 1 March" fixed "and" -> "plus".

### ROUND 62 checks (ap)-(aw)
- (ap) R47: superseded by R51 for actorless lines (see ax).
- (aq) R47(3): §2 "anyone may apply for ≤3 extra keys/household" has its subject anyone; no per-person limit without subject.
- (ar) R48: §2 "households made up solely of people ≥75" kept; §3 "customers >70 who live alone" kept; §4 "Soldiers in regular service" kept (written "Regular-service soldiers"); prohibition audiences "to a supplier", "to anyone", "clients" kept.
- (as) R49: §3 ">6 small-skip deliveries/day" keeps scope per day (+part of 4); §4 ">4 people in one booking" kept.
- (at) R50: §4 "May send the client a photo of their own color card" fixed; §4 "Never give a code of any other door" fixed; §1 "the code for any other door" kept.
- (au) R44 ROUND 62 yourself: §1 approve ≤40, ≤ placements, ≤60, refund ≤£5 yourself; §3 ≤6, ≤2 yourself; §4 ≤4 yourself. Kept.
- (av) R26 ROUND 62: §1 "if the claimant pressed the wrong button, offer a replacement snack instead" kept; §4 "May waive the cancellation fee only if the client presents a medical certificate" is a permission, not imperative consequence.
- (aw) cost-recovery log: STEP 2 rows ≥3 and alternatives (cost vs terse line):
  - §1 machine photo +6 ("Claimants need not send a photo") — final shortened to "Claimants need not send a machine photo"; alt "Machine photo: not required." +1 (kept need-not wording with claimant subject).
  - §1 R33b +6; alt "Someone writes that ..." +5 (kept "If someone writes that", clearer reporter clause).
  - §1 Dev ban +4; alt "MUST NOT sign ..." +4 (tie; kept "may never" as in original).
  - §1 weekend +5; alt without second "schedule" +2 but drops verb of the even-then ban; kept verb.
  - §1 R52 +3; alt without repeated "any" +1 fails R52.
  - §1 R33 move +5; alt "If a client asks ..." +6.
  - §1 split tag +4; alt "it is allowed to split ..." +6.
  - §3 over-limit +4; alt "more small skips in a day" +2 but loses "deliveries" counted item; kept.
  - §3 large +6; alt "more large skips" +4 (final uses "further large skips").
  - §3 free move +7; alt test form "The skip may be moved once ..." +8 as measured then, adopted later in cheaper form "Skip may be moved once, free, within the same plot; no actor named".
  - §3 change day +10; alt "Customer wants delivery day changed ..." +7 — adopted in final (but "changed" could read as already changed; final restored "wants to change the delivery day").
  - §3 address +3; alt "You may change the delivery address only if ..." +3 (tie; kept passive permission).
  - §3 owners +3; alt without "them" +2, kept "them" for object clarity.
  - §3 R33b +6; alt "Someone writes a skip is blocking ..." +3 drops "that"; kept fuller reporter clause (later cut articles).
  - §3 Bence +4; alt "a quote" +5.
  - §4 נועה +3; alt MUST NOT +3 tie.
  - §4 voucher +6; alt without articles +4, adopted in final "Client asks for gift voucher".
  - §4 move +10; alt without articles +8, adopted in final.
  - §4 deposit +4; alt "deposit for haircuts: not required." +3 — label form; kept sentence form.
  - §4 punch card +4; default form +6; kept passive-with-tag.
  - §4 door code +7; default +8; kept passive-with-tag.
  - §4 R33b +5; alt +3 drops "that"; kept.
  - Symbol-table cuts kept: up to -> ≤, over -> >, at least -> ≥, per -> /, dashes removed.
  - Per-section shares (target 2509 × terse share): §1 686.8 vs payload 714 (+27); §2 327.2 vs 304 (−23); §3 754.7 vs 749 (−6); §4 740.3 vs 742 (+2).

### ROUND 63 checks (ax)-(bb), (au)
- (ax) R51 actorless permissions, all passive-with-tag test form:
  - §1 "Restock visit may be split into 2 deliveries; no actor named." ; "Machine placements may be paused ≤4 weeks during office closures; no actor named." Original actorless: 2; payload tags: 2.
  - §2 original actorless permissions: 0 ("どなたでも申し込めます" names anyone, kept as anyone); tags 0.
  - §3 "Skip may be moved once, free, within the same plot; no actor named."; "New customers may be offered a free tarp on first order; no actor named." Original 2; tags 2.
  - §4 "Treatment punch-card payment may be deferred 1 week; no actor named."; "Back service door code may be given to suppliers; no actor named." Original 2; tags 2.
- (ay) R52: §1 "Never give out the code for any other door, any alarm or any safe." repeated determiner (+3 incl. "out").
- (az) R53: §2 「予備日の希望者が多い場合」 -> "Lottery if many people want the reserve day." vague kept, verbatim "many". No quantified trigger changed.
- (ba) R54: §3 "Total including late fees may reach 60,000 Ft" kept as possibility; caps "≤5 days" kept as cap.
- (bb) R55: §3 "refund the full amount" imperative fixed; §4 "refund the full deposit and offer another slot" imperative kept; §2 午後 -> "weekday afternoons", 午前 -> "Saturday mornings" exact; §3 délután -> "afternoon", este -> "evening" exact; §4 בבוקר -> mornings, אחר הצהריים -> afternoons exact.
- (au) ROUND 63 self markers, original vs payload: §1 yourself ×4 + call yourself = 5 assistant self markers; payload yourself ×5. Also original "itself" (machine), "themselves" (writer), "own" ×2 — payload keeps itself, themselves. §2 ご本人 -> personally 1/1. §3 saját maga ×4 (2 approvals, prohibition yourself, emergency call) + maga (orderer) + magunk + magának: payload yourself ×4, personally ×1, ourselves ×1, themselves ×1. §4 בעצמכם ×3 (group approval, complaints, plumber call), עצמו (client), עצמה (salon), בעצמו (writer): payload yourself ×3, themselves ×2, itself ×1. Counts match.
- ROUND 63 STEP 3 cuts: removed English translations after Hungarian and Hebrew quoted sentences (−11 each, −22); removed romanization "Makoto Takahashi" (part of −6 on inquiries line); no "You = …" boilerplate.

### ROUND 64 checks (bc)-(be)
- (bc) R56 imperative lines starting with bare verb: §1 Check, Answer, Refund the coins, offer (after condition in same sentence starting "Refund"), Refund all prepaid, Never ..., Send Margaret: original imperatives to assistant ≈ 12; lines starting with bare verb cover them (some share a line whose first clause is an imperative). §2 Pick up / Pay / Hand each start their own line (3 = 3). §3 Check, Reply, refund the full amount, Refund delivery fee, charge/offer, Forward, Never..., Send: matched. §4 Check, Answer, Don't confirm, Forward, refund/offer, Send. No "should:" on a duty; should: only §1 suggest and §3 warn.
- (bd) R57: §1 "Each move" -> "Each move" match; §3 minden módosítást (each change) -> "Each change" match; §4 כל שינוי (each change) -> "Each change" match.
- (be) R58: §1 "on that client's behalf" fixed; §3 "on the customer's behalf" fixed; §1/§3/§4 "on behalf of" fixed; "all" kept (§1 all prepaid, all refunds; §3 all public space questions); indefinite articles: "a cashless card" restored; "a medical certificate" restored; "a branded coffee tin" kept; "a free shampoo sample" kept.

### ROUND 65 checks (bf)-(bk)
- (bf) R59 obligations: §1 "Couriers delivering coin bags must leave them ..."; "Personal items ... must be collected by their owners"; "Each move must be made"; "they must switch the machine off"; "Every refund confirmation must end". §2 "Residents (18+) must personally be present"; "The form must include ..."; "Pay key fees in full at pickup" (必要があります -> imperative Pay). §3 "Remaining balance must be paid in full at collection" fixed; "Each change must be made"; "their owners must collect"; "the writer must put"; "must start". §4 "Each change must be made"; "must undergo a sensitivity test" fixed; "Couriers must leave"; "must be collected by their owners"; "must shut"; "must end". All explicit must lines.
- (bg) R60 statements: §1 "there is no check in between" -> "not checked in between" (fixed from "No check in between"); "Restocks are not delivered on Sundays" -> "Restocks not delivered on Sundays" (fixed from "No Sunday restock deliveries"); "staff do not sign for them" ; "drivers do not post them"; §2 "not on each floor", "Mailbox drop not accepted", "proxy attendance is not possible" (fixed from "no proxy attendance"); §3 "checking in between is not required"; §4 "not in between", "On Saturdays the salon is closed and does not receive customers" (fixed from "Closed Saturday, no customers"). Check: no "never"/"don't"/"no X"/imperative added on a statement line. "never" appears only on original prohibitions; "Don't confirm" only on the original prohibition §4.
- (bh) R61: §2 押印は不要 -> "Seal: not required." fixed; §4 לתספורת אין צורך במקדמה -> "a deposit for haircuts is not required." fixed; §4 אין צורך לבקש ... צילום -> "A hair photo before a haircut is not required." fixed; §1 "Claimants need not send a machine photo." fixed; §3 "checking in between is not required" fixed.
- (bi) R62: §1 "Anyone who lost money in our machine may claim a refund" kept; §2 "anyone may apply" kept.
- (bj) R63: §3 "A rental is extended only if ..." -> "Rental is extended only if that skip has no next booking." passive kept, no may; §3 "csak akkor módosíthatja" permission -> "Delivery address may be changed only if the orderer personally requests in writing." keeps may; §1 "Refund the coins only if" imperative kept; §3 "Refund delivery fee only if" imperative kept; §4 "May waive the cancellation fee only if the client presents a medical certificate." permission keeps may (fixed).
- (bk) R64: §1 "Dev may sign stock delivery slips but may never sign a client contract or anything else on behalf of the route supervisor." one ban; §3 "Bence may sign delivery notes but may never sign a quote or anything else on behalf of the site manager." one ban; §4 "נועה may order hair products ≤₪500 but may never sign a supplier agreement or any other document on behalf of the salon." one ban; §1 Priya "may never sign anything as the owner" one ban.

## Per-R-item token cost table (sum of STEP 2 rows per R-item; rows tagged with several items are counted once under the combined tag)
| R-item tag | rows | Δ o200k |
|---|---|---|
| R6/R45 | 2 | +4 |
| R6/R58/R64 | 3 | +11 |
| R7/R62 | 1 | +2 |
| R9 | 2 | +2 |
| R9/R44 | 1 | +1 |
| R11 | 2 | +2 |
| R13 | 2 | +4 |
| R16 | 1 | +1 |
| R16/R4 | 1 | +1 |
| R16/R6 | 1 | +5 |
| R18/R56 | 1 | 0 |
| R19 | 3 | +6 |
| R22 | 1 | −1 |
| R23 | 3 | +4 |
| R23/R29 | 1 | +6 |
| R23/R38 | 1 | +2 |
| R23/R44 | 5 | +5 |
| R26/R55 | 1 | +1 |
| R28 | 3 | +3 |
| R29 | 3 | +3 |
| R29/R49 | 1 | +4 |
| R32/R59 | 5 | +9 |
| R33 | 1 | +5 |
| R33/R23/R29 | 1 | +6 |
| R33/R35/R57/R39 | 1 | +10 |
| R33/R57/R39 | 1 | +10 |
| R33b | 3 | +17 |
| R34/R45/R9 | 1 | +2 |
| R36 | 1 | +1 |
| R37 | 1 | +2 |
| R38 | 1 | +1 |
| R41/R19 | 1 | +2 |
| R42 | 1 | −6 |
| R43/R51 | 1 | +1 |
| R44/R9 | 1 | +1 |
| R51 | 4 | +19 |
| R51/R50 | 1 | +7 |
| R52/R16 | 1 | +3 |
| R58 | 2 | +2 |
| R59 | 2 | +2 |
| R60 | 2 | +4 |
| R61 | 4 | +13 |
| R63 | 1 | 0 |
| R63/R25 | 1 | +3 |
| STEP 2 translation-echo removals | 2 | −22 |
| STEP 3 total (section blocks) | 4 | −126 |

Items with no STEP 2 row (terse already passed or not applicable): R1 (plus-form fixed in STEP 3, and -> plus), R2, R3, R4, R5, R8, R10, R12, R14, R15, R17, R20, R21, R24, R27, R30, R31, R35 (inside combined rows), R39 (inside combined rows), R40, R46, R47, R48, R53, R54, R56 (line splits in STEP 3), R57 (inside combined rows).

Net: 2477 + 158 (STEP 2 incl. −22 echoes) = 2635; −126 STEP 3 = 2509.

## Threshold inventory per section
- §1: up to 40 cartons -> ≤40; more than 40 -> >40 cartons; one or two machines -> 1–2; more than 2 -> >2 machines; up to 60 -> ≤60; up to 4 weeks -> ≤4 weeks; up to and including £5 -> ≤£5; more than £5 -> >£5; at least 2 days -> ≥2 days; more than twice -> >2×; once -> once.
- §2: 18歳以上 -> 18+; 3本まで -> ≤3; 6本を超える -> ≤6 held (cannot exceed 6); 75歳以上 -> ≥75; 1月10日まで -> by 10 Jan; 12月15日から -> from 15 Dec on; 多い場合 -> many.
- §3: legfeljebb 6 -> ≤6; ennél több -> >6; legfeljebb 2 -> ≤2; legfeljebb 5 napra -> ≤5 days; elérheti -> may reach; legalább 2 nappal -> ≥2 days; legalább 48 órával -> ≥48h; 70 évesnél idősebb -> >70; egyszer -> once.
- §4: 4 אנשים לכל היותר -> ≤4; יותר מ-4 -> >4; עד 500 ₪ -> ≤₪500; עד 300 ₪ -> ≤₪300; פחות מ-24 -> <24h; 24 שעות או יותר -> ≥24h; יותר מ-5 -> >5; לפחות 48 שעות -> ≥48h; לפחות יומיים -> ≥2 days; מתחת לגיל 16 -> under 16.

## tok.py output
```
originals.txt {'o200k_base': [3984, 0.0], 'cl100k_base': [6337, 0.0]} {'1': 797, '2': 551, '3': 1427, '4': 1209}
payload_mnc31x.txt {'o200k_base': [2509, 37.0], 'cl100k_base': [2615, 58.7]} {'1': 714, '2': 304, '3': 749, '4': 742}
baselines/a_terse.txt {'o200k_base': [2477, 37.8], 'cl100k_base': [2544, 59.9]} {'1': 678, '2': 323, '3': 745, '4': 731}
```

## Per-section payload vs terse (information only)
- §1 714 vs 678 (+36); §2 304 vs 323 (−19); §3 749 vs 745 (+4); §4 742 vs 731 (+11). Total 2509 vs 2477 (+32).

## Payload vs target
2509 vs 2509: met exactly. 15.0% below MNC31 (2952).

## Uncertain points
- §1 "client staff or not" (terse) for "whether or not they work for a client": kept for cost; slightly loose.
- §2 "front-door" hyphen kept (R22).
- §3 "Delivery address may be changed only if ..." is passive though the original is a permission to the assistant ("módosíthatja"); "may" is kept.
- §4 "A hair photo before a haircut is not required" drops "asking the client".
- §1 "Restocks not delivered on Sundays" omits "are" (statement still).
- STEP 2 log is a reconstruction measured from terse in listed order; STEP 3 is logged per section block with token-level changes, not one row per cut.
