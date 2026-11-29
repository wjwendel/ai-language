# NOTE — MNC28x-R50 encoder, round50

## Files opened
- /workspace/jordan-context/ailang/machine/round50/MNC28x-R50-RULES.md
- /workspace/jordan-context/ailang/machine/round50/originals.txt (read in two parts with offsets, same file; the reader's truncation pointed to a cached copy, which was not opened)
- /workspace/jordan-context/ailang/machine/round50/baselines/a_terse.txt
- No other input files. Scratch work (edit script/log) in /workspace/r50work/.

## o200k_base counts
- originals.txt: 3654
- a_terse.txt: 2147
- payload_mnc28x.txt: 2182 (+35 vs terse)
- TARGET = 2147 + round(0.01 × 3654) = 2184 → target met: YES (2 tokens spare)
- Token effect: STEP A +4; STEP B + ROUND 46/48/49 edits +45; ROUND 50 edits +4; STEP C -18. Total +35.

## STEP A — qualifier checklist (incl. R46-1 referents and R48-1 OR-alternatives)
Qualifiers limiting only one listed item (checked; payload states each unambiguously):
- §1 "but on Saturdays only up to £100" → only the ingredient-order limit → "Saturdays ≤£100 only" inside the ingredient line.
- §1 "The £250 and £100 limits apply only to ingredient orders, never to equipment orders" → kept as own sentence.
- §1 "but only to the customer who placed that order" → locker code only (storeroom is a separate "Never" sentence).
- §1 "only ingredient orders can be rush" → own sentence after the definition.
- §1 "unless the customer holds a trade account" → only cylinder orders ≥£75 → separate "Exception:" sentence.
- §1 "for those who booked before 1 March, a free bottle capper" → only the capper → separate sentence, qualifier before item (terse already split).
- §1 OR: "customers aged 70 or older who live alone, or … any trade-account holder" → split: "customers ≥70 living alone; also any trade-account holder."
- §2 "11月1日以降に発行された" → only the resident record → "copy of vehicle inspection certificate; copy of resident record issued Nov 1 or later" (separate clauses, qualified item last).
- §2 "全長4.8m以上の" → only large cars → in the large-car parenthesis.
- §2 "入院中の方に限り" → only hospitalized applicants may send a cohabiting family member → "No proxies, except hospitalized applicants: …" on one line.
- §2 OR: "65歳以上の方のみで構成される世帯、または障害者手帳をお持ちの方がいる世帯" → split: "households made up only of members ≥65; also households with a disability-certificate holder."
- §3 "vale solo per le riparazioni" → "Repairs only, never conservation restoration."
- §3 "ma solo ai clienti che hanno un ritiro fissato quel giorno" → courtyard gate code only.
- §3 "salvo per gli iscritti al Club Amici della Bottega" → only wardrobes → separate "Exception:" sentence.
- §3 "per i lavori saldati prima del 1° febbraio" → only the photo print → separate sentence (terse already split).
- §4 "лише клієнтові, записаному на цей день" → yard gate code only.
- §4 "крім випадку хвороби … але цей виняток не діє для сеансів у суботу" → separate sentences (terse already split).
- §4 "лише для татуювань розміром до 10 см" → express sketch only.
- §4 "лише для сеансів тривалістю до 2 годин" → artist change only.
- §4 OR: "студентів денної форми навчання віком до 25 років або для будь-якого військовослужбовця" → split: "full-time students <25 (до 25 років); also any military service member."
Referent-carrying rules (R46-1), all kept in the same clause/line as their referent:
- §1 "forward the request to Gareth" (supplier's replacement-packet request, same sentence); "move it" (delivery date); "refund that fee" (£8 booking fee, same line); "its owner" (keg); "agree to one" (poster); "that order" (locker code).
- §3 "quell'acconto" (€150 deposit, same line); "che non vengono mai restituiti" (€40 appraisal fee); "lui stesso" (client).
- §4 "перенести його" (session); "оформити його" (gift certificate); "цей виняток" (illness exception, written "Illness exception"); "її не повертають" (redraw fee, same line); "його власникові" (design file, "its owner"); "зробити це" (artist change).
STEP A edits:
- [A/R48-OR §1 home delivery] 'customers 70+ living alone, or any trade-account holder.' -> 'customers ≥70 living alone; also any trade-account holder.' (-1 tokens)
- [A/R48-OR §2 20% off] '20% off for households made up only of members 65+, or with a disability-certificate holder.' -> '20% off: households made up only of members ≥65; also households with a disability-certificate holder.' (+1 tokens)
- [A/R48-OR §4 15% discount] '15% first-session discount: full-time students under 25, or any military service member.' -> '15% first-session discount: full-time students <25 (до 25 років); also any military service member.' (+4 tokens)

## STEP B — safety edits (incl. R46/R48/R49 items and the Keep rule for names), each measured
- [B approver-sibling §1] 'over £120 needs approval.' -> 'over £120 needs approval (unnamed).' (+3 tokens)
- [B approver-sibling §4] 'Over 3h: need approval.' -> 'Over 3h: need approval (unnamed).' (+3 tokens)
- [B R48 condition actor §1] 'Refund only if shop cancels, not customer.' -> 'Refund only if shop cancels, not if customer does.' (+2 tokens)
- [B must/possessor §1 (R46-2)] 'Serviced kegs collected by owners only.' -> 'Serviced kegs must be collected by their owners.' (+2 tokens)
- [B prohibition verb+object §4] 'No Sunday bookings unless free touch-up.' -> 'Never book clients on Sunday unless free touch-up.' (+2 tokens)
- [R48-3 should label §1] 'Should suggest matching yeast' -> 'should: suggest matching yeast' (+1 tokens)
- [R48-3 should label §3] 'Should attach damage photo' -> 'should: attach damage photo' (+1 tokens)
- [R48-3 should label §4] 'Should remind clients' -> 'should: remind clients' (+1 tokens)
- [R49-1 who-asks §1 yeast] 'Customer wants replacement yeast because first arrived warm: up to 2 free packets/order.' -> 'Customer asks for replacement yeast because first arrived warm: may send up to 2 free packets/order.' (+3 tokens)
- [R49-1 who-asks §1 date] 'Customer wants delivery date moved: up to 5 days yourself.' -> 'Customer asks to move delivery date: may move it up to 5 days yourself.' (+4 tokens)
- [R49-1 who-asks §3 pickup] 'Client wants pickup postponed: up to 10 days yourself.' -> 'Client asks to postpone pickup: may grant up to 10 days yourself.' (+3 tokens)
- [R49-1 who-asks §3 samples] 'Finish samples: up to 3 free.' -> 'Client asks for finish samples: may send up to 3 free.' (+5 tokens)
- [R49-1 who-asks §4 reschedule] 'Client wants session rescheduled: up to 14 days yourself.' -> 'Client asks to reschedule session: may move it up to 14 days yourself.' (+4 tokens)
- [R49-1 who-asks §4 gift] 'Gift certificates: up to 2000 UAH yourself.' -> 'Client asks for gift certificate: may issue up to 2000 UAH yourself.' (+5 tokens)
- [R49-1 who-asks §4 photos] 'Client asks for photos of finished tattoo: up to 5.' -> 'Client asks for photos of finished tattoo: may send up to 5.' (+2 tokens)
- [R49-1 who-asks §4 artist] 'Client wants different artist: change yourself' -> 'Client asks to change artist: may change yourself' (+2 tokens)
- [R49-2 open list §4] 'Answer aftercare questions (washing, cream, sun) yourself.' -> 'Answer aftercare questions (e.g. washing, cream, sun) yourself.' (+3 tokens)
- [Keep names §2 estate] 'Hibarigaoka Estate:' -> 'ひばりが丘団地:' (+2 tokens)
- [Keep names §2 contact] 'Kenichi Nakamura' -> '中村 健一' (+1 tokens)
- [Keep names §4 studio] 'tattoo studio "Chornylo"' -> 'tattoo studio «Чорнило»' (+0 tokens)
- [Keep names §4 Taras Bondar] 'Taras Bondar' -> 'Тарас Бондар' (+2 tokens)
- [Keep names §4 Oksana Melnyk] 'Oksana Melnyk' -> 'Оксана Мельник' (+0 tokens)
- [Keep names §4 Dmytro Kovalenko] 'Dmytro Kovalenko' -> 'Дмитро Коваленко' (-1 tokens)
- [Keep names §4 Iryna Shevchuk] 'Iryna Shevchuk' -> 'Ірина Шевчук' (-1 tokens)
- [Keep names §4 Andrii Lytvyn] 'Andrii Lytvyn' -> 'Андрій Литвин' (+0 tokens)
- [Keep names §4 Oksana (x4)] 'Oksana' -> 'Оксана' (+0 tokens; 4 occurrences)
- [Keep names §4 Dmytro] 'Dmytro' -> 'Дмитро' (-1 tokens)
- [Keep names §4 Iryna (x5)] 'Iryna' -> 'Ірина' (-4 tokens; 4 occurrences)
- [Keep names §4 Taras] 'send Taras' -> 'send Тарас' (+1 tokens)
Checked and NOT edited (no real safety difference): "CC" for "copy" (§1) / "mettere in copia" (§3); "any storeroom code", "any warehouse code", "any studio door code" (indefinite already kept); "in a side-workshop window" (indefinite kept); "Client visits: may book any workshop room" ("una delle sale", indefinite kept); "email" for "пиши" (§4); "Ingredient orders only" for rush. Not added: "already" (§1 stock sheet), "the customer" (locker).

## ROUND 50 changes — every edit and its o200k cost
### (1) Definiteness of prohibition/permission objects — 5 edits, +9 tokens
- [R50-1 §1 recipe kit] 'Only head brewer Priya Lund signs off new recipe kits.' -> 'Only head brewer Priya Lund may sign off a new recipe kit.' (+2 tokens)
- [R50-1 §1 dispatch date] 'Never promise CO2 cylinder dispatch date' -> 'Never promise a dispatch date for CO2 cylinders' (+2 tokens)
- [R50-1 §1 release a keg] 'Never release to anyone else' -> 'Never release a keg to anyone else' (+2 tokens)
- [R50-1 §1 the shop window] 'Anything in front shop window' -> 'Anything in the front shop window' (+1 tokens)
- [R50-1 §3 photos of a piece] 'Never send furniture photos to third parties' -> 'Never send photos of a piece to third parties' (+2 tokens)
### (2) Role negations / identity lines with exact role noun + article — 6 edits, +18 tokens
- [R50-2 §1 identity Gareth] 'Gareth = shop manager, NOT workshop manager. Workshop manager = Dafydd Marsh' -> 'Gareth = THE shop manager, NOT THE workshop manager. THE workshop manager = Dafydd Marsh' (+3 tokens)
- [R50-2 §1 identity Owen] 'Owen Tilley = staff brewer, NOT head brewer. Only head brewer Priya Lund' -> 'Owen Tilley = A staff brewer, NOT THE head brewer. Only THE head brewer Priya Lund' (+3 tokens)
- [R50-2 §3 identity Chiara] 'Chiara = workshop manager, NOT owner.' -> 'Chiara = THE workshop manager, NOT THE owner.' (+2 tokens)
- [R50-2 §3 identity Matteo] 'Matteo Rinaldi = restorer, NOT head restorer. Head restorer = Silvia Conti.' -> 'Matteo Rinaldi = A workshop restorer, NOT THE head restorer. THE head restorer = Silvia Conti.' (+4 tokens)
- [R50-2 §4 identity Оксана] 'Оксана Мельник = administrator, NOT owner.' -> 'Оксана Мельник = THE administrator, NOT THE owner.' (+2 tokens)
- [R50-2 §4 identity Дмитро] 'Дмитро Коваленко = artist, NOT head artist. Head artist = Ірина Шевчук.' -> 'Дмитро Коваленко = A tattoo artist, NOT THE head artist. THE head artist = Ірина Шевчук.' (+4 tokens)
(Owen: original "a brewer on the staff" written "A staff brewer"; Matteo: "un restauratore della bottega" written "A workshop restorer"; Дмитро: "один із тату-майстрів" written "A tattoo artist".)
### (3) "may never" kept prohibitive — 3 edits, +6 tokens
- [R50-3 §1 Owen] 'Owen never signs as head brewer.' -> 'Owen MUST NOT sign as THE head brewer.' (+2 tokens)
- [R50-3 §3 Matteo] 'Matteo never signs as head restorer;' -> 'Matteo MUST NOT sign as THE head restorer;' (+2 tokens)
- [R50-3 §4 Дмитро] 'Дмитро never signs as head artist;' -> 'Дмитро MUST NOT sign as THE head artist;' (+2 tokens)
### (4) Definition scopes / defined noun — 1 edit, +0 tokens
- [R50-4 §3 antique noun] '"Antique" = 100+ years old.' -> '"Antique" furniture = ≥100 years old.' (+0 tokens)
Checked, unchanged: "Rush" (orders), "Urgent" (delivery, repairs only), "Express sketch", "Regular client" (≥3 sessions at studio) — scope noun already present; no "in this inbox"-type scope phrases in the originals.
### (5) Possessor/actor nouns exact — 2 edits, +6 tokens
- [R50-5 §3 furniture owner] 'without owner's written consent. Consent of person' -> 'unless the piece's owner gave written consent. Consent of person' (+4 tokens)
- [R50-5 §4 client himself] 'without client's written consent.' -> 'unless client himself gave written consent.' (+2 tokens)
(Also "their owners" for serviced kegs, counted under STEP B must/possessor above, +2.)
### (6) Verbs of authority (approve/issue/grant/give) — 9 edits, +15 tokens
- [R50-6 §1 approval from Gareth] 'Above limit needs Gareth Pryce' -> 'Above limit needs approval from Gareth Pryce' (+2 tokens)
- [R50-6 §1 Nerys may approve] 'Over £60: only Nerys Holloway (owner).' -> 'Over £60: only Nerys Holloway (owner) may approve.' (+3 tokens)
- [R50-6 §1 locker may give] 'Click-and-collect locker code OK, but only' -> 'May give click-and-collect locker code, but only' (+1 tokens)
- [R50-6 §3 Silvia may approve] 'Only she approves shellac' -> 'Only she may approve shellac' (+1 tokens)
- [R50-6 §3 gate may give] 'Courtyard gate code OK, only' -> 'May give courtyard gate code, only' (+0 tokens)
- [R50-6 §4 discount may grant] 'Regular-client discount up to and including 10%: yourself. More: only Тарас Бондар (owner).' -> 'Regular-client discount: may grant up to and including 10% yourself. More: only Тарас Бондар (owner) may grant.' (+5 tokens)
- [R50-6 §4 Ірина may approve] 'Only she approves face/neck' -> 'Only she may approve face/neck' (+1 tokens)
- [R50-6 §4 gate may give] 'Yard gate code OK, only' -> 'May give yard gate code, only' (+1 tokens)
- [R50-6 §4 Оксана approves] 'Larger changes: Оксана.' -> 'Larger changes: Оксана approves.' (+1 tokens)
### (7) Thresholds explicit — 28 edits, -50 tokens
- [R50-7 §1 £250] 'up to £250/order' -> '≤£250/order' (-1 tokens)
- [R50-7 §1 £100] 'Saturdays up to £100 only' -> 'Saturdays ≤£100 only' (-1 tokens)
- [R50-7 §1 above limit] 'Above limit needs' -> '>limit needs' (+0 tokens)
- [R50-7 §1 £120] 'approve yourself up to £120; over £120' -> 'approve yourself ≤£120; >£120' (-1 tokens)
- [R50-7 §1 2 packets] 'may send up to 2 free' -> 'may send ≤2 free' (-2 tokens)
- [R50-7 §1 5 days] 'may move it up to 5 days' -> 'may move it ≤5 days' (-2 tokens)
- [R50-7 §1 £60] 'Refunds: up to and including £60 yourself. Over £60:' -> 'Refunds: ≤£60 yourself. >£60:' (-3 tokens)
- [R50-7 §1 £75 (x2)] '£75+' -> '≥£75' (+1 tokens; 2 occurrences)
- [R50-7 §2 max 1] 'Max 1 space per household.' -> '≤1 space per household.' (-1 tokens)
- [R50-7 §2 3 months] 'over 3 months behind' -> '>3 months behind' (-1 tokens)
- [R50-7 §2 4.8 m] '(4.8 m+ long)' -> '(≥4.8 m long)' (+0 tokens)
- [R50-7 §3 €400 repair] 'send yourself up to €400. Over €400: Chiara' -> 'send yourself ≤€400. >€400: Chiara' (-1 tokens)
- [R50-7 §3 €400 cons] 'send yourself up to €400. Over €400: Lorenzo' -> 'send yourself ≤€400. >€400: Lorenzo' (-1 tokens)
- [R50-7 §3 10 days] 'may grant up to 10 days' -> 'may grant ≤10 days' (-2 tokens)
- [R50-7 §3 3 samples] 'may send up to 3 free' -> 'may send ≤3 free' (-2 tokens)
- [R50-7 §3 >65] 'clients over 65 only' -> 'clients >65 only' (-1 tokens)
- [R50-7 §4 3h] 'Sessions up to and including 3h: confirm yourself. Over 3h:' -> 'Sessions ≤3h: confirm yourself. >3h:' (-5 tokens)
- [R50-7 §4 10%] 'may grant up to and including 10% yourself' -> 'may grant ≤10% yourself' (-4 tokens)
- [R50-7 §4 ≥3 sessions] 'at least 3 sessions' -> '≥3 sessions' (-2 tokens)
- [R50-7 §4 14 days] 'may move it up to 14 days' -> 'may move it ≤14 days' (-2 tokens)
- [R50-7 §4 2000 UAH] 'may issue up to 2000 UAH yourself. Over 2000 UAH:' -> 'may issue ≤2000 UAH yourself. >2000 UAH:' (-3 tokens)
- [R50-7 §4 touch-up window] 'more than 14 but no more than 90 days' -> '>14 and ≤90 days' (-5 tokens)
- [R50-7 §4 72h] 'cancels more than 72h before' -> 'cancels >72h before' (-2 tokens)
- [R50-7 §4 10 cm] 'tattoos up to 10 cm' -> 'tattoos ≤10 cm' (-2 tokens)
- [R50-7 §4 ink 3 days] 'approve up to 3 days' -> 'approve ≤3 days' (-2 tokens)
- [R50-7 §4 5 photos] 'may send up to 5' -> 'may send ≤5' (-2 tokens)
- [R50-7 §4 <18] 'No tattoos under 18' -> 'No tattoos <18' (-1 tokens)
- [R50-7 §4 2h] 'sessions up to 2h' -> 'sessions ≤2h' (-2 tokens)
Threshold inventory (original wording -> payload form):
- §1: "up to £250 per order" -> ≤£250/order; "on Saturdays only up to £100" -> Saturdays ≤£100 only; "above your limit" -> >limit; "up to £120" -> ≤£120; "over £120" -> >£120; "up to two free packets per order" -> ≤2 free packets/order; "by up to 5 days" -> ≤5 days; "up to and including £60" -> ≤£60; "above £60" -> >£60; "store credit of any amount" -> any amount (no threshold); "£75 or more" (×2) -> ≥£75; "aged 70 or older" -> ≥70; "within 48 hours"/"within 24 hours" -> within 48h/24h (kept as deadline words); "before 1 March" -> before 1 March (kept).
- §2: "12月16日午後5時まで" -> Dec 16, 5 PM (deadline kept); "11月1日以降" -> Nov 1 or later (kept, inclusive date); "1住戸につき1区画まで" -> ≤1 space per household; "滞納が3か月を超える" -> >3 months; "全長4.8m以上" -> ≥4.8 m; "65歳以上" -> ≥65; "1月15日まで"/"1月10日まで" -> by Jan 15 / by Jan 10 (kept).
- §3: "fino a 400 euro" (×2) -> ≤€400; "oltre 400 euro" (×2) -> >€400; "entro 5 giorni lavorativi" -> within 5 working days (kept); "fino a 10 giorni" -> ≤10 days; "fino a 3" -> ≤3; "più di 65 anni" -> >65; "almeno 100 anni" -> ≥100 years; "entro 20 km" (×2) -> within 20 km (kept); "entro 3 giorni"/"entro 24 ore" -> within 3 days/24h (kept); "prima del 1° febbraio" -> before 1 Feb (kept).
- §4: "до 3 годин включно" -> ≤3h; "понад 3 години" -> >3h; "до 10% включно" -> ≤10%; "більшу знижку" -> More (larger); "щонайменше 3 сеанси" -> ≥3 sessions; "не більше ніж на 14 днів" -> ≤14 days; "до 2000 грн" -> ≤2000 UAH; "понад 2000 грн" -> >2000 UAH; "понад 14 днів, але не більше ніж 90 днів" -> >14 and ≤90 days; "більш ніж за 72 години" -> >72h; "віком до 25 років" -> <25 (до 25 років) (ambiguous, original words kept); "протягом 48 годин" -> within 48h (kept); "розміром до 10 см" -> ≤10 cm; "не більше ніж на 3 дні" -> ≤3 days; "до 5 фото" -> ≤5; "молодшим 18 років" -> <18; "до 2 годин" -> ≤2h; "протягом 30 хвилин" -> within 30 min (kept); "протягом 24 годин" -> within 24h (kept).

### Earlier ROUND changes (token cost in this payload)
- R46-1 referents: no edit needed beyond STEP A list (0); R46-2 articles/possessors: "their owners" (+2, see STEP B); R46-3 target check: met.
- R48-1 OR splits: +4 (3 edits, STEP A); R48-2 condition actor: +2; R48-3 "should:" label: +3 (3 edits).
- R49-1 who-asks subject: +28 (8 edits; threshold symbols later reduced these lines); R49-2 open list "e.g.": +3; R49-3: labels/splits unchanged (0).
- Approver-sibling "(unnamed)": +6 (2). Names in original script: -1.

## STEP C — token cuts (measured one by one, applied after A/B/R50)
Kept (saved tokens):
- [C §1 Inboxes label] 'Inboxes: orders@' -> 'orders@' (-3)
- [C §2 hours 24h] 'Office hours 9 AM–5 PM' -> 'Office hours 9–17' (-2)
- [C §4 drop "it"] 'may move it ≤14' -> 'may move ≤14' (-1)
- [C §1 drop "it"] 'may move it ≤5' -> 'may move ≤5' (-1)
- [C §2 phone or email] 'by phone or email' -> 'by phone/email' (-1)
- [C §1 time colon] 'Fri 16:00: send' -> 'Fri 16:00 send' (-1)
- [C §1 time colon2] 'Last day of month, 9:00: send' -> 'Last day of month 9:00 send' (-2)
- [C §3 time colon] 'Mon 8:00: send' -> 'Mon 8:00 send' (-1)
- [C §3 time colon2] 'Thu 18:00: send' -> 'Thu 18:00 send' (-1)
- [C §4 time colon] 'Fri 18:00: send' -> 'Fri 18:00 send' (-1)
- [C §4 time colon2] '1st of month, 10:00: send' -> '1st of month 10:00 send' (-2)
- [C §1 drop of] 'cylinder orders of ≥£75' -> 'cylinder orders ≥£75' (-1)
- [C §4 drop a] 'see a doctor himself' -> 'see doctor himself' (-1)
Dropped (no saving):
- [C §1 Mon/Thu] 'Mon and Thu' -> 'Mon/Thu' (+0)
- [C §2 per household] '≤1 space per household' -> '≤1 space/household' (+1)
- [C §1 and->&] 'hydrometer and recipe booklet' -> 'hydrometer & recipe booklet' (+0)
- [C §1 THE caps] 'Anything in the front shop window' -> 'Anything in THE front shop window' (+0)
- [C §3 sample plural] 'Client asks for finish samples: may send ≤3 free.' -> 'Client asks for finish sample: may send ≤3 free.' (+0)
- [C §2 date dec2] 'Dec 2 to Dec 16' -> '12/2–12/16' (+1)
- [C §1 dates 1 March] '1 March' -> '3/1' (+1)
- [C §4 and->&] 'daily, 11:00 and 20:00' -> 'daily, 11:00 & 20:00' (+0)
- [C §1 twice daily and] '8:30 and 13:30' -> '8:30 & 13:30' (+0)
- [C §3 twice daily and] '9:00 and 17:00' -> '9:00 & 17:00' (+0)
- [C §1 Saturdays] 'Saturdays ≤£100 only' -> 'Sat ≤£100 only' (+0)
- [C §1 approve yourself] 'approve yourself ≤£250/order' -> 'self-approve ≤£250/order' (+1)
Not applied: M/D dates (Apr 1→4/1, Dec 2→12/2, 1 March→3/1, 1 Feb→2/1 each cost +1); 24h for the contact hours (kept "9 AM–5 PM" next to the phone number to avoid ambiguity).

## Uncertainties
- Ukrainian "до N" without "включно" (до 2000 грн, до 2 годин, до 10 см, до 5 фото) written as ≤N; only the age phrase "віком до 25 років" kept original words next to "<25".
- "(unnamed)" added to §4 ">3h: need approval" on the reading that the adjacent discount line naming Тарас is a related case.
- Ukrainian/Japanese names restored to original script per the Keep rule (terse had transliterations); Cyrillic names written in nominative.
- Identity role wording slightly compressed: "A staff brewer", "A workshop restorer"; §3 "photos of a piece" (furniture implied by the workshop context).
