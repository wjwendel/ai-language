# NOTE — MNC28x-R53 encoder, round 53

## Files opened
- /workspace/jordan-context/ailang/machine/round53/MNC28x-R53-RULES.md
- /workspace/jordan-context/ailang/machine/round53/originals.txt (the Read tool cut off lines 4–8 and pointed to a copy of the same file in its own asset store; I read the cut-off part from originals.txt itself, with Read offset and `sed`, and did not use that copy)
- /workspace/jordan-context/ailang/machine/round53/baselines/a_terse.txt
- I ran the tools2/tok.py command from the rules but did not open the script. Scratch scripts are in /workspace/r53x/.

## o200k counts (python3 tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3173 |
| baselines/a_terse.txt | 2046 |
| payload_mnc28x.txt | **2043 (−3 vs terse)** |
| target = 2046 + round(0.01×3173) = 2046 + 32 | 2078 → **met (35 under target, 3 under terse)** |

Path: terse 2046 → after STEP 2: 2237 (+191 measured on the whole text; the per-line deltas below add up to +188 because line boundaries tokenize a little differently) → after STEP 3: 2043 (−194). STEP 4 fixed two things at 0 tokens: lower-case "client" capitalised in §3, and "own voucher ≤£15" changed to "voucher ≤£15 yourself", because "own voucher" could be read as the customer's own voucher.

## STEP 1
I copied a_terse.txt as the starting payload and kept the "§N" lines.

## STEP 2 — R-list diff (edit table)
"Keep(names)" rows are not R-list items. They come from the rules' Keep line (names as in the original: CJK and Cyrillic names in their own script). They are listed here because they change tokens.
| § | before | after | +N | R-item | how a reader of the terse line could act wrongly |
|---|---|---|---|---|---|
| 1 | '(dispatch lead, not just a driver) approves' | '(the dispatch lead, not just a driver) approves' | +1 | R13 | bare role noun lets Marcus read as one of several dispatch leads |
| 1 | 'Lena Ortiz: assistant dispatcher, not dispatch lead. Can't approve' | 'Lena Ortiz = an assistant dispatcher, NOT THE dispatch lead. May not approve' | +3 | R13 (+R6 modal 'may not') | identity without THE/NOT THE; 'can't' reads as inability, not a prohibition |
| 1 | 'Dana: operations manager. Not owner (Gregor Hale), not safety officer (Ruth Osei).' | 'Dana = THE operations manager, NOT THE owner (Gregor Hale), not the safety officer (Ruth Osei).' | +3 | R13 | role identity without articles; owner/officer roles blur |
| 1 | 'Refunds, any size: Gregor only. Vouchers above your limits: Dana.' | 'Refunds, any size: only Gregor may approve. Vouchers above your limits: Dana may approve.' | +4 | R14 | no authority verb: Gregor/Dana could be read as handling/deciding rather than approving |
| 1 | 'Your own vouchers: apology for late delivery up to £15. Damaged cylinder up to £25.' | 'Customer asks apology for late delivery: own voucher up to £15. Damaged cylinder up to £25.' | +1 | R3 | trigger had no asker: could issue apology voucher unasked |
| 1 | '- Reschedule: once, yourself.' | '- Customer asks to reschedule: once, yourself.' | +3 | R3 | no asker: could reschedule on anyone's request |
| 1 | 'asks for gas safety certificate' | 'asks for the gas safety certificate' | +1 | R5 | bare object in permission |
| 1 | 'Safety-check result enquiries go to Ruth.' | 'All enquiries about safety-check results go to Ruth.' | +2 | R8+R10 | noun-adjunct narrows scope; 'all' dropped—some enquiries could be kept |
| 1 | 'contract change: approval needed' | 'contract change: approval (unnamed) needed' | +4 | R13 | sibling rules name Dana/Marcus; decoder could assign one as approver |
| 1 | 'on prices.' | 'on anything about prices.' | +2 | R4+R10 | 'on prices' narrower than anything about prices |
| 1 | 'Never promise delivery time' | 'Never promise a delivery time' | +1 | R4 | prohibition object lost its indefinite article |
| 1 | '- No delivery after 18:00,' | '- Never schedule a delivery after 18:00,' | +2 | R16 | verb 'schedule' lost; 'no delivery' could be read as no deliveries arriving vs not scheduling |
| 1 | 'Drivers may get yard gate code. No other lock codes.' | 'May give drivers the yard gate code; never give out any code for other locks.' | +5 | R5+R4+R16 | 'no other lock codes' not a prohibition on giving out; bare code |
| 1 | 'Café Morro drivers: use back door' | 'Tell Café Morro drivers: use the back door' | +1 | R5+R3 | assistant duty to tell lost; bare door |
| 1 | 'Never approves vouchers or signs as dispatch lead.' | 'Priya MUST NOT approve vouchers; Priya MUST NOT sign anything as the dispatch lead.' | +9 | R6 | descriptive never-list, one subject two verbs, 'anything as' tail missing |
| 1 | 'Cylinder left unattended only with account holder's own written authorisation.' | 'Cylinder left unattended only if account holder has themselves authorised it in writing.' | +1 | R9 | 'own' on noun, not verb: proxy-signed authorisation could pass |
| 1 | '- Should suggest' | '- should: suggest' | +1 | R11 | sentence-start 'Should' not the should: label |
| 1 | 'listing week's vouchers and cancellations' | 'listing all vouchers and cancellations of the week' | +3 | R8 | 'all' dropped |
| 1 | 'Emergency, gas smell:' | 'Emergency, customer reports gas smell:' | +2 | R3 | trigger without reporter |
| 1 | 'call emergency line' | 'call the emergency line' | +1 | R5 | bare object in emergency step |
| 1 | 'technician on way. They must close cylinder valve' | 'technician on way. Customer must close the cylinder valve' | +1 | R3+R5 | 'They' after technician blurs who closes the valve |
| 2 | 'Midoridai housing complex residents'' | 'みどり台団地 residents'' | +1 | Keep(names) | name not in original script |
| 2 | 'Kerosene: any age. Free fuel pump: 65+ only.' | 'Anyone may apply for kerosene, any age. Free fuel pump: only people ≥65.' | +4 | R3+R7 | 'Kerosene: any age' has no applicant (r52 failure pattern); 65+ not an inclusivity symbol |
| 2 | '- Forms at management' | '- Forms available at management' | +1 | R14 | 'forms at' can be read as where forms are handed in |
| 2 | '- Required: room number' | '- Form must include: room number' | +2 | R11 | bare label for a must-include list |
| 2 | 'Association loan polytanks: max 3 per household.' | 'Association loan polytanks: may hold max 3 (3個まで) per household.' | +7 | R14+R7 | holding limit reads as an application limit; まで kept |
| 2 | 'Full payment by Dec 1: 5% off.' | 'Households paying in full by Dec 1 (までに): 5% off.' | +6 | R3+R7 | no payer as subject; ambiguous までに deadline not kept |
| 2 | 'households of only people 75+, or with someone' | 'households where only people ≥75 live; or households with someone' | +2 | R1+R7 | 'only' could scope both alternatives; 75+ not a symbol |
| 2 | 'phone only, until Dec 6, 17:00.' | 'phone only, until Dec 6, 17:00 (まで).' | +2 | R7 | ambiguous まで deadline |
| 2 | 'Damaged loan polytanks and fuel pumps received before Nov 15: exchanged for new at delivery.' | 'Damaged loan polytanks: exchanged for new at delivery; also fuel pumps only if received before Nov 15.' | +3 | R1 | date/damage qualifiers could apply to both items |
| 2 | 'Hiroshi Morita' | '森田 浩' | -1 | Keep(names) | name not in original script |
| 2 | 'Keiko Sasaki' | '佐々木 恵子' | +2 | Keep(names) | name not in original script |
| 3 | '- Lucía: head of stables, not school director.' | '- Lucía Ferrer = THE head of stables, NOT THE school director.' | +4 | R13 | identity line without THE/NOT THE |
| 3 | 'Raúl Vega: head instructor. Andrés Pino: instructor, not head instructor.' | 'Raúl Vega = the head instructor. Andrés Pino = an instructor, NOT THE head instructor.' | +3 | R13 | identity line without articles |
| 3 | 'Never approves discounts or signs as head instructor.' | 'Andrés MUST NOT approve discounts; Andrés MUST NOT sign anything as head instructor.' | +7 | R6 | descriptive never-list, one subject two verbs, 'anything as' tail missing |
| 3 | '(former partner) on prices.' | '(former partner) on any email about prices.' | +3 | R4+R10 | 'ningún correo sobre' → any email about |
| 3 | 'move lesson time' | 'move their lesson time' | +1 | R3 (possessor) | 'su clase' dropped: could move another student's lesson |
| 3 | 'only with student's own written authorisation.' | 'only if student has themselves authorised it in writing.' | +2 | R9 | 'own' on noun, not verb |
| 3 | 'All livery enquiries' | 'All enquiries about livery' | +1 | R10 | noun-adjunct instead of 'about' |
| 3 | 'Feed delivery drivers may get hayloft door code. No other codes.' | 'May give feed delivery drivers the hayloft door code; never give out any other code.' | +4 | R5+R4+R16 | 'no other codes' not a prohibition on giving; bare code |
| 3 | 'Horse transporter: always use rear entrance' | 'Always tell horse transporter: use the rear entrance' | +2 | R5+R3 | assistant duty to tell lost; bare entrance |
| 3 | 'only when student themselves cancels' | 'only when student cancels themselves' | +0 | R9 | reflexive after subject, not on verb |
| 3 | '- No rides in rain,' | '- Never accept rides in rain,' | +1 | R16 | verb 'accept' lost |
| 3 | '- Should remind' | '- should: remind' | +1 | R11 | sentence-start 'Should' |
| 3 | 'with previous week's bookings' | 'with all previous week's bookings' | +1 | R8 | 'todas' dropped |
| 3 | 'Emergency, fall with injured rider:' | 'Emergency, someone reports fall with injured rider:' | +2 | R3 | trigger without reporter |
| 3 | 'They must keep injured rider still,' | 'client must keep the injured rider still themselves,' | +2 | R3+R9+R5 | 'él mismo' dropped; 'They' blurs actor |
| 4 | 'Chisty Rodnik' | '«Чистый Родник»' | +3 | Keep(names) | name not in original script |
| 4 | 'Irina Sokolova' | 'Ирина Соколова' | +0 | Keep(names) | name not in original script |
| 4 | 'Oleg Morozov' | 'Олег Морозов' | +0 | Keep(names) | name not in original script |
| 4 | '- Irina: warehouse manager, not company director. Director: Pavel Lebedev.' | '- Ирина Соколова = THE warehouse manager, NOT THE company director. Director: Павел Лебедев.' | +8 | R13+Keep(names) | identity line without THE/NOT THE |
| 4 | '- Artyom Kim: dispatcher, not senior dispatcher. May sign waybills. Never approves orders or discounts.' | '- Артём Ким = a dispatcher, NOT THE senior dispatcher. May sign waybills. Артём MUST NOT approve orders; Артём MUST NOT approve discounts.' | +13 | R13+R6+Keep(names) | descriptive never, one verb two objects |
| 4 | 'Viktor Zuev (former co-owner) on prices.' | 'Виктор Зуев (former co-owner) on emails about prices.' | +2 | R10+Keep(names) | 'on prices' vs 'в письмах о ценах' |
| 4 | '- Lost bottle:' | '- Client lost bottle:' | +1 | R3 | condition without actor |
| 4 | '- Rented cooler returned within' | '- Client returns rented cooler within' | +0 | R3 | passive condition, no actor |
| 4 | 'Pavel approves.' | 'Павел approves.' | +1 | Keep(names) | name not in original script |
| 4 | 'No free electric pump.' | 'Don't give an electric pump free.' | +2 | R16+R4 | prohibition lost verb and indefinite object |
| 4 | 'to Natalya Belova same day. Driver complaints: to Oleg by 18:00 same day.' | 'to Наталья Белова same day. Driver complaints: to Олег by 18:00 (до 18:00) same day.' | +8 | R7+Keep(names) | bare до deadline not kept |
| 4 | '- Water-quality certificate request: may send latest lab analysis report yourself. Never send internal warehouse documents.' | '- Client asks for water-quality certificate: may send the latest lab analysis report yourself. Never send any internal warehouse documents.' | +4 | R3+R5+R4 | no asker; 'никакие' any dropped |
| 4 | '- Should offer' | '- should: offer' | +1 | R11 | sentence-start 'Should' |
| 4 | 'refer to Oleg.' | 'refer to Олег.' | +0 | Keep(names) | name not in original script |
| 4 | 'only when client themselves asks' | 'only when client asks themselves' | +0 | R9 | reflexive after subject |
| 4 | 'All cooler sanitisation enquiries' | 'All enquiries about cooler sanitisation' | +1 | R10 | noun-adjunct instead of 'about' |
| 4 | 'technician Natalya Belova.' | 'technician Наталья Белова.' | +1 | Keep(names) | name not in original script |
| 4 | 'Owner takes them to service centre.' | 'Their owner takes them to service centre themselves.' | +2 | R9+R3 | 'сам' dropped; 'their owners' possessor |
| 4 | 'Client puts empty bottles outside door before delivery.' | 'Client puts empty bottles outside door themselves before delivery.' | +1 | R9 | 'сам клиент' dropped |
| 4 | 'Couriers may get warehouse intercom code. No other codes.' | 'May tell couriers the warehouse intercom code; never tell any other codes.' | +3 | R5+R4+R16 | 'no other codes' not a prohibition on telling; bare code |
| 4 | '- Driver to Sever business centre: use building B freight lift.' | '- Tell driver to «Север» business centre: use the building Б freight lift.' | +5 | R5+R3+Keep(names) | assistant duty to tell lost; bare lift |
| 4 | '- No Sunday delivery orders unless' | '- Never accept Sunday delivery orders unless' | +1 | R16 | verb 'accept' lost |
| 4 | 'accepted until 16:00. Free cancellation until 20:00' | 'accepted until 16:00 (до 16:00). Free cancellation until 20:00 (до 20:00)' | +13 | R7 | bare до deadlines not kept |
| 4 | 'report to Pavel on' | 'report to Павел on' | +1 | Keep(names) | name not in original script |
| 4 | 'report to Irina Fridays' | 'report to Ирина Fridays' | +0 | Keep(names) | name not in original script |
| 4 | 'Emergency, cooler leaking' | 'Emergency, client reports cooler leaking' | +2 | R3 | trigger without reporter |
| 4 | 'call on-duty technician' | 'call the on-duty technician' | +1 | R5 | bare object in emergency step |

STEP 2 total: +188 tokens over 74 edits. Edits per item (an edit can count under more than one item): Keep(names) 16, R1 2, R10 6, R11 4, R13 8, R14 3, R16 7, R3 17, R4 8, R5 12, R6 4, R7 7, R8 3, R9 7


## Rule-bearing lines checked and left unchanged in STEP 2 (count per section)
- §1: 12 rule lines passed every R-item unchanged: role; check times (R15 already a command); same-day cutoff; free/late cancellation (R3 actor "customer cancels" present, R8 "only" present); residential limits (R7 "up to" = inclusive per the table, later turned into a symbol in STEP 3); express definition ("only" kept); landlord certificate actor and possessor (R3; only R5 was edited); "Book annual safety check for any customer yourself"; Saturday residential-only; Winter Priority exception; "ends exactly" quote line (modal "must" not restored: a reader cannot act wrongly); Marcus approval ("approves", modal not restored for the same reason).
- §2: 8 lines unchanged: header facts; price; one application per household (R14 application limit already right); ≤4 / <2 cans (symbols only, STEP 3); deadline Dec 4, 18:00 (no まで; "12/4" saved 0 tokens); "Applicant pays in person" (R9 marker already on the verb); family may pay (actor kept); delivery dates/schedule board; president/enquiries (only names changed).
- §3: 12 lines unchanged: header; check times; group lesson / trail ride limits (symbols only, STEP 3); discounts; mountain ride ("only students with >10…" already has its actor); free trial (R1: the qualifier "enrolled before March 1" already sits directly on "members", and the voucher alternative has no qualifier, so it was left unchanged); minor's own parent asks (R3 possessor present); weather make-up (R12 "e.g." present); school groups; Saturday/Sunday deadlines ("before" is exclusive, not one of the table's ambiguous forms); Monday report (only R8 edited); quote line.
- §4: 11 lines unchanged: header (only the name changed); check times; apartment / office limits; prices; discounts (R12 "e.g." present; R14 over-limit clause names the client type); kindergartens 7:00–9:00; client reschedule / management company (actors present); employer copy (R3 possessor "Client's own employer" present; "others' invoices" matches чужие счета, no никакие, so no "any"); quote line; Wednesday report; discount report.

## STEP 3 — token cuts (each measured one at a time on the running text; kept only if it saved ≥1 token)
| before | after | saved | occurrences |
|---|---|---|---|
| '\n- ' (bullet) | '\n' | 86 | 94 |
| ' Not between.' | '' | 3 | 1 |
| 'confirm up to 6' | 'confirm ≤6' | 2 | 1 |
| 'up to 8 yourself' | '≤8 yourself' | 2 | 1 |
| 'unless over 10 cylinders' | 'unless >10 cylinders' | 1 | 1 |
| 'own voucher up to £15' | 'own voucher ≤£15' | 1 | 1 |
| '¥2,160 per 18L' | '¥2,160/18L' | 1 | 1 |
| 'may hold max 3 (3個まで) per household' | 'may hold ≤3 (3個まで)/household' | 1 | 1 |
| 'Max 4 cans. Under 2 cans' | '≤4 cans. <2 cans' | 2 | 1 |
| 'by Dec 1 (までに)' | '12/1までに' | 1 | 1 |
| 'until Dec 6, 17:00 (まで)' | '12/6 17:00まで' | 2 | 1 |
| 'confirm up to 4 students' | 'confirm ≤4 students' | 2 | 1 |
| '5 or more need' | '≥5 need' | 2 | 1 |
| 'unless over 6 riders' | 'unless >6 riders' | 1 | 1 |
| 'up to €10 per lesson, up to €20 per ride' | '≤€10/lesson, ≤€20/ride' | 2 | 1 |
| 'with over 10 completed' | 'with >10 completed' | 1 | 1 |
| 'cancels themselves under 24h' | 'cancels themselves <24h' | 1 | 1 |
| 'Short ride = under 2h' | 'Short ride = <2h' | 1 | 1 |
| 'at least 7 days' | '≥7 days' | 2 | 1 |
| ' Not mandatory.' | '' | 6 | 2 |
| ' ("Remember to bring helmet and heeled boots.")' | '' | 10 | 1 |
| ' ("Thank you for choosing clean water!")' | '' | 8 | 1 |
| 'confirm up to 10 bottles' | 'confirm ≤10 bottles' | 2 | 1 |
| '11 or more need' | '≥11 need' | 2 | 1 |
| 'Over 30 bottles' | '>30 bottles' | 1 | 1 |
| 'orders over 5 bottles' | 'orders >5 bottles' | 1 | 1 |
| 'up to 5% for' | '≤5% for' | 2 | 1 |
| 'Up to 3% for' | '≤3% for' | 2 | 1 |
| 'Over 3% for' | '>3% for' | 1 | 1 |
| 'by 18:00 (до 18:00)' | 'до 18:00' | 7 | 1 |
| 'asks themselves under 12h' | 'asks themselves <12h' | 1 | 1 |
| 'unless client over 80' | 'unless client >80' | 1 | 1 |
| 'until 16:00 (до 16:00)' | 'до 16:00' | 6 | 1 |
| 'until 20:00 (до 20:00)' | 'до 20:00' | 7 | 1 |
| 'complaints: to Наталья' | 'complaints → Наталья' | 1 | 1 |
| 'complaints: to Олег' | 'complaints → Олег' | 1 | 1 |
| 'Free cancellation: by 9:00' | 'Free cancellation by 9:00' | 1 | 1 |
| 'Refunds, any size: only Gregor may approve.' | 'Only Gregor may approve refunds, any size.' | 2 | 1 |
| 'Vouchers above your limits: Dana may approve.' | 'Dana may approve vouchers above your limits.' | 2 | 1 |
| 'Over 6 needs' | '>6 needs' | 1 | 1 |
| 'Damaged cylinder up to £25' | 'Damaged cylinder ≤£25' | 1 | 1 |
| 'Your own discounts:' | 'Own discounts:' | 2 | 1 |
| 'also runs horseback trail rides' | 'also runs trail rides' | 1 | 1 |
| 'never give out any code for other locks' | 'never give out any other lock code' | 1 | 1 |
| 'Tell driver to «Север» business centre:' | 'Tell «Север» business centre driver:' | 1 | 1 |
| 'Check orders@harlowgas.example only at' | 'Check orders@harlowgas.example only' | 1 | 1 |
| 'Ирина Соколова = THE warehouse' | 'Ирина = THE warehouse' | 3 | 1 |
| 'Lucía Ferrer = THE head' | 'Lucía = THE head' | 2 | 1 |
| 'reservas@losalmendros.example at 8:00' | 'reservas@losalmendros.example 8:00' | 1 | 1 |
| 'zakaz@rodnik.example at 9:00' | 'zakaz@rodnik.example 9:00' | 1 | 1 |
| 'Even those: never after 21:00' | 'Even those never after 21:00' | 1 | 1 |

STEP 3 total saved: 194 tokens.

### STEP 3 cuts measured and rejected (saved 0 or cost tokens)
| tried | result |
|---|---|
| 'Over 6 needs' -> '; >6 needs' | 0 |
| 'Damaged cylinder up to £25' -> 'Damaged cylinder: ≤£25' | 0 |
| 'One application per household' -> '≤1 application/household' | -2 |
| 'Deadline Dec 4, 18:00' -> 'Deadline 12/4 18:00' | 0 |
| 'Delivery Dec 10 and 11' -> 'Delivery 12/10 & 12/11' | -3 |
| 'before Nov 15' -> 'before 11/15' | -1 |
| '(e.g., injury)' -> '(e.g. injury)' | 0 |
| 'before March 1' -> 'before 3/1' | -1 |
| '(e.g., heavy rain, wind)' -> '(e.g. heavy rain, wind)' | 0 |
| '₽800 per bottle' -> '₽800/bottle' | 0 |
| '(e.g., schools, libraries)' -> '(e.g. schools, libraries)' | 0 |
| 'orders@harlowgas.example only at 7:30 and 13:00' -> 'orders@harlowgas.example only at 7:30 & 13:00' | 0 |
| 'Customer asks to reschedule: once, yourself.' -> 'Customer asks to reschedule: once, yourself.' | 0 |
| 'Then tell customer: technician on way.' -> 'Then tell customer: technician on way;' | 0 |
| 'Then tell client: help on way.' -> 'Then tell client: help on way;' | 0 |
| 'Then tell client: technician already on way.' -> 'Then tell client: technician already on way;' | 0 |
| 'Email assistant, Harlow' -> 'Email assistant: Harlow' | 0 |
| 'Group purchase again this year.' -> 'Group purchase again this year;' | 0 |
| 'Saturday bookings confirmed before Thursday 18:00. Sunday bookings before Friday 12:00.' -> 'Saturday bookings confirmed before Thursday 18:00, Sunday ones before Friday 12:00.' | 0 |
| 'and wait outside' -> '& wait outside' | 0 |
| 'bookings and discounts' -> 'bookings & discounts' | 0 |
| 'vouchers and cancellations' -> 'vouchers & cancellations' | 0 |
| 'orders and returns' -> 'orders & returns' | 0 |
| 'Check reservas@losalmendros.example at 8:00 and 14:30' -> 'Check reservas@losalmendros.example at 8:00 & 14:30' | 0 |
| 'Check zakaz@rodnik.example at 9:00 and 15:00' -> 'Check zakaz@rodnik.example at 9:00 & 15:00' | 0 |
| 'Bottle ₽350. Deposit' -> 'Bottle ₽350; deposit' | 0 |
| 'on way' -> 'en route' | 0 |
| ' yourself. Damaged' -> ' yourself; damaged' | NOT FOUND |
| 'Then Marcus Reyes' -> 'then Marcus Reyes' | 0 |
| 'delivering/exchanging propane cylinders for homes, restaurants' -> 'delivering/exchanging propane cylinders for homes & restaurants' | 0 |
| 'or households with someone' -> 'or those with someone' | 0 |
| 'report to Gregor listing all' -> 'report to Gregor: all' | 0 |

## STEP 4 — post-encode diff (original -> payload; fixed or kept)
### Round 53 items, one by one
**R3 "may apply / eligible" actors**
- §2 灯油は年齢に関係なく申し込めます -> "Anyone may apply for kerosene, any age." (FIXED; terse was "Kerosene: any age")
- §2 給油ポンプの無料配布は65歳以上の方のみ -> "Free fuel pump: only people ≥65." (FIXED; actor "people")
- §2 すでに…お持ちの世帯も申し込めます -> "Households already holding loan polytanks may still apply." (kept)
- §2 運び入れサービスの対象は…世帯 -> "households where only people ≥75 live; or households with someone…" (kept actor; R1 fix)
- §2 ご家族による支払いも可能 -> "family may pay" (kept)
- §2 12月1日までに…全額支払った世帯 -> "Households paying in full 12/1までに" (FIXED)
- §1 Winter Priority list customers -> kept; §3 alumnos con más de 10 clases -> "only students with >10 completed lessons" (kept); §3 socios… o cualquier persona que presente un vale -> "members enrolled before March 1, or anyone with gift voucher" (kept)
- Other R3 trigger actors fixed: §1 "customer asks apology", "Customer asks to reschedule", "customer reports gas smell", "Customer must close" (was "They"); §3 "Student asks to move their lesson time" (su clase), "someone reports fall", "Client must keep…" (was "They"); §4 "Client lost bottle", "Client returns rented cooler", "Client asks for water-quality certificate", "client reports cooler leaking", "Their owner" (их владелец)
**R4 "any" on prohibition objects**
- §1 never give out a code for any other lock -> "never give out any other lock code" (FIXED)
- §1 Never copy … on anything about prices -> "on anything about prices" (FIXED)
- §1 Never promise a delivery time -> "a delivery time" (FIXED: article restored. Not widened to "any" because the original says "a")
- §1 Never schedule a delivery -> "a delivery" (FIXED)
- §3 nunca facilite ningún otro código -> "never give out any other code" (FIXED)
- §3 en ningún correo sobre precios -> "on any email about prices" (FIXED)
- §4 никогда не сообщайте никакие другие коды -> "never tell any other codes" (FIXED)
- §4 никакие внутренние документы склада не отправляйте -> "Never send any internal warehouse documents" (FIXED)
- §4 электрическую помпу бесплатно не выдавайте -> "Don't give an electric pump free" (FIXED: verb and indefinite object; one class, so no "any" was added)
- §4 другим компаниям чужие счета не отправляйте -> "Never send others' invoices to other companies" (kept; no никакие in the original)
- §3 nunca puede aprobar descuentos -> "MUST NOT approve discounts" (bare plural, same as original); §1 approve vouchers (same)
**R6 never-list subjects**
- §1 Priya … may never approve vouchers or sign anything as the dispatch lead -> "Priya MUST NOT approve vouchers; Priya MUST NOT sign anything as the dispatch lead." (FIXED)
- §3 Andrés … nunca puede aprobar descuentos ni firmar nada como instructor jefe -> "Andrés MUST NOT approve discounts; Andrés MUST NOT sign anything as head instructor." (FIXED; the original has no article before instructor jefe, so none was added)
- §4 Артём … никогда не может одобрять заказы или скидки -> "Артём MUST NOT approve orders; Артём MUST NOT approve discounts." (FIXED; one verb with two objects split)
- §1 Lena may not approve restaurant orders -> "May not approve restaurant orders." (FIXED: was "Can't"; one verb, one object)
**R8 completeness qualifiers**
- §1 all enquiries regarding -> "All enquiries about" (FIXED); all vouchers and cancellations -> "all vouchers and cancellations of the week" (FIXED); only Gregor / only when / only to cylinder deliveries / only residential / only if -> kept; Every delivery confirmation -> kept
- §2 全額 -> "in full" (kept); のみ ×4 (65歳以上の方のみ, 申込箱でのみ, 75歳以上の方のみ, 電話でのみ) -> "only" ×4 (kept); 必ず (form) -> "must include" (R11 fix); 必ず在宅 -> "Must be home" (kept)
- §3 todas las reservas -> "all previous week's bookings" (FIXED); solo ×3 -> "only" (kept); al menos 7 -> "≥7" (R7 symbol; the table maps "al menos N" to ≥N exactly); cualquier consulta -> "All enquiries" (kept); Toda confirmación -> "Every" (kept)
- §4 только ×4 -> "only" ×4 (kept); любой запрос -> "All enquiries" (kept); Каждое письмо -> "Every" (kept)
**R9 reflexive position**
- §1 the account holder themselves has authorised it -> "only if account holder has themselves authorised it in writing" (FIXED: was "account holder's own written authorisation"); call … yourself -> kept; they must close … themselves -> "Customer must close the cylinder valve themselves" (kept on the verb)
- §2 申込者ご本人が直接 -> "Applicant pays in person" (kept, on the verb)
- §3 si el propio alumno lo autoriza -> "only if student has themselves authorised it in writing" (FIXED); sea el propio alumno quien cancela -> "student cancels themselves" (FIXED: moved from after the subject to the verb); él mismo debe mantener -> "Client must keep the injured rider still themselves" (FIXED: was missing); llame usted mismo -> "call … yourself" (kept); el propio padre -> "own parent" (kept: R3 possessor on the asker)
- §4 сам клиент (перенос) -> "client asks themselves" (FIXED: moved); владелец сам отвозит -> "Their owner takes them to service centre themselves" (FIXED); выставляет за дверь сам клиент -> "Client puts empty bottles outside door themselves" (FIXED); клиент должен сам выключить -> "Client must switch off … themselves" (kept); сами позвоните -> "call … yourself" (kept); собственный работодатель -> "Client's own employer" (kept, R3)

### Other STEP 4 diff points per line
- Articles (R5): FIXED "the yard gate code", "the back door", "the gas safety certificate", "the emergency line", "the cylinder valve", "the hayloft door code", "the rear entrance", "the injured rider", "the latest lab analysis report", "the warehouse intercom code", "the building Б freight lift", "the on-duty technician". R13 identity: FIXED "Lena Ortiz = an assistant dispatcher, NOT THE dispatch lead", "Dana = THE operations manager, NOT THE owner (Gregor Hale), not the safety officer (Ruth Osei)", "(the dispatch lead, not just a driver)", "Lucía = THE head of stables, NOT THE school director", "Raúl Vega = the head instructor. Andrés Pino = an instructor, NOT THE head instructor", "Ирина = THE warehouse manager, NOT THE company director", "Артём Ким = a dispatcher, NOT THE senior dispatcher". Kept as bare: role words in parentheses after a name (operations manager, school director, head of stables, warehouse manager, senior dispatcher). These are appositions, not identity lines.
- Possessors: "our emergency line" -> "the emergency line" (kept, R5); "your own limits" -> "your limits" (kept: limits, not a proxy-excluding reflexive); "su clase" -> "their lesson time" (FIXED); "Tenant's own landlord", "that tenant's address", "Minor student's own parent", "that student's", "Client's own employer", "that client", "that room's" kept.
- Topic prepositions (R10): §1 regarding -> about (FIXED); §1 about prices (FIXED); §3 sobre precios / sobre el pupilaje -> about (FIXED); §4 о ценах / о санитарной обработке -> about (FIXED); §4 отчёт о заказах -> "report on" (kept: a report's content, not a request scope); Отчёт о скидках -> "Discount report" (kept, same reason); справку о качестве воды -> "water-quality certificate" (kept: name of the document).
- Modals: should -> "should:" §1/§3/§4 (FIXED R11); 必ず記入 -> "Form must include:" (FIXED R11); may / may not / never / MUST NOT kept or restored as above. Required-rule "must" not restored (judged not needed by an R-item, because a reader cannot act wrongly): §1 "Marcus … approves", "ends exactly"; §3 "Lucía … approves", "confirm ≥7 days ahead", "bookings confirmed before", "starts exactly"; §4 ">30 bottles need Олег", "ends exactly". Assistant commands restored where the terse text described them: "Tell Café Morro drivers", "Always tell horse transporter", "Tell «Север» business centre driver".
- Actors: as listed under R3. "Must be home on delivery day" (§2) has no explicit subject. It follows directly after the eligible-household definition and is set against "Others need not be home", so it was kept unchanged.

## Threshold inventory per section (original wording -> payload form)
- §1: up to and including 6 -> "≤6"; above 6 -> ">6"; up to 8 -> "≤8"; limit of 6 stays -> "limit stays 6"; within 3 hours -> "within 3h"; more than 10 -> ">10"; up to £15 -> "≤£15"; up to £25 -> "≤£25"; by 11:00 / by 9:00 / after 9:00 / after 18:00 / after 21:00 -> unchanged words (time points, not counts); to the minute -> kept.
- §2: 18リットル1缶あたり -> "/18L can"; 65歳以上 -> "≥65"; 1世帯につき1回まで -> "One application per household" (count; "≤1 application/household" cost +2 tokens, and "one" is unambiguous); 1世帯3個まで -> "≤3 (3個まで)" (まで kept, as the table asks); 4缶を超える注文は受け付けません -> "≤4 cans" (same as "orders >4 not accepted"); 2缶未満 -> "<2 cans"; 12月4日18:00 締切 -> "Deadline Dec 4, 18:00"; 12月1日までに -> "12/1までに"; 75歳以上 -> "≥75"; 9:00〜15:00 / 9:00〜17:00 -> ranges kept; 12月6日17:00まで -> "12/6 17:00まで"; 11月15日より前 -> "before Nov 15" (exclusive; "11/15" cost +1).
- §3: hasta 4 inclusive -> "≤4"; 5 o más -> "≥5"; más de 6 -> ">6"; hasta 10 € / hasta 20 € -> "≤€10/lesson, ≤€20/ride"; más de 10 clases -> ">10"; antes del 1 de marzo -> "before March 1" (a date with clear exclusive "before"; "3/1" cost +1); menos de 24 horas -> "<24h"; menos de 2 horas -> "<2h"; al menos 7 días -> "≥7 days"; antes del jueves a las 18:00 / antes del viernes a las 12:00 -> "before Thursday 18:00 / before Friday 12:00"; 15 minutos antes -> "15 min early".
- §4: до 10 включительно -> "≤10"; 11 и более -> "≥11"; более чем 30 -> ">30"; более 5 -> ">5"; в течение 14 дней -> "within 14 days"; до 5% -> "≤5%"; до 3% -> "≤3%"; больше 3% -> ">3%"; до 18:00 того же дня -> "до 18:00 same day" (bare до kept); менее чем за 12 часов -> "<12h"; больше 80 лет -> ">80"; с 7:00 до 9:00 -> "7:00–9:00" (range); до 16:00 -> "до 16:00"; до 20:00 накануне -> "до 20:00 day before delivery".

## tok.py output
```
originals.txt {'o200k_base': [3173, 0.0], 'cl100k_base': [4199, 0.0]} {'1': 744, '2': 611, '3': 760, '4': 1058}
payload_mnc28x.txt {'o200k_base': [2043, 35.6], 'cl100k_base': [2136, 49.1]} {'1': 530, '2': 352, '3': 500, '4': 661}
baselines/a_terse.txt {'o200k_base': [2046, 35.5], 'cl100k_base': [2097, 50.1]} {'1': 521, '2': 342, '3': 520, '4': 663}
```

## Per-section payload vs terse (o200k)
| § | terse | payload | Δ |
|---|---|---|---|
| 1 | 521 | 530 | +9 |
| 2 | 342 | 352 | +10 |
| 3 | 520 | 500 | −20 |
| 4 | 663 | 661 | −2 |
| total | 2046 | 2043 | −3 |

§1 and §2 are above terse because of R13/R6/R4 restorations (§1) and the original-script names plus the kept まで words (§2). Removing the translated quotes and the 'Not mandatory' lines made §3 and §4 cheaper.
