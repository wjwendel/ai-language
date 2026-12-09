# NOTE — MNC30 encoder, round 60

## Files opened
- dispatch/enc_mnc30.txt (dispatch instructions)
- MNC30-RULES.md (RULES)
- ENCODER-CHECKLIST-MNC30.md (CHECKLIST)
- originals.txt (ORIGINAL)
No other file opened (no questions.json, no *_sealed, no other rounds).

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3690
- payload_mnc30.txt: 2770 → 24.9% saved
- Per section (orig → payload): §1 801→718; §2 680→452; §3 941→728; §4 1268→872

## Threshold inventory (original wording → payload form)
§1: "twice a day, at 09:00 and at 16:00" → "2×/day: at 09:00 + 16:00"; "up to 12 table bookings a day" → "≤12 table bookings/day"; "any further table booking that day" → "13th+ table booking that day"; "up to 2 private-room bookings a day" → "≤2 private-room bookings/day"; "a third or later private-room booking on the same day" → "3rd+ private-room booking same day"; "more than 10 people" → ">10 people"; "$40" → "$40 deposit"; "flat $90" kept; "once, free … any further move costs $5" → "once, free; any further table-booking move: $5"; "$18" kept; "at least 72 hours before" → "≥72h before"; "30-minute" → "30-min"; "at least 5 times" → "≥5 times"; "$6" kept; "48 hours" → "48h"; "after 21:00" kept as "after 21:00"; "before 11:00" → "<11:00"; "within 30 days" kept; times 08:30, 10:00 kept.
§2: "12월 15일부터 12월 29일까지" kept in original words (until-form, item 1); 09:00~18:00 / 09:00~13:00 → "09:00–18:00", "09:00–13:00"; "한 번만" → "only once"; "가구당 최대 3개까지 신청" → "household may apply for ≤3 lights"; "1,200개" → "1,200 lights"; "만 70세 이상" → "만 70+" (original age word kept); "밤 10시 이후" → "after 22:00"; "12월 22일 이후" kept in original words; "1월 6일부터" → "from Jan 6"; "12월 26일부터" → "from Dec 26"; 10:00~17:00 kept; "20명" → "20 … members"; "1벌만" → "only 1/person"; "만 13세 미만" → "<13 (만 13세 미만)"; "7일 이내" → "≤7 days from day received"; "12월 27일 14:00" → "Dec 27 14:00"; "8,000원" → "8,000 won".
§3: "08:00 und um 14:00 Uhr" → "at 08:00 + 14:00"; 18:00–21:00, 10:00–16:00, 52 €, 89 € kept; "über 70 Jahre" → ">70"; "nur 39 €" → "only €39"; "bis zu 10 Plätze … bis zu 8" → "≤10 places/evening course … ≤8 places/weekend course"; "weitere Plätze" → "further places on any course"; "07:00" kept; "unter 12 Jahren" → "<12"; "mindestens 5 Tage vor" → "≥5 days before"; "15 %" → "15%"; "Vom 1. bis 23. Dezember" → "Dec 1–23 (vom 1. bis 23. Dezember)" (original words kept); "bis zu 20 Stollen" → "≤20 Stollen"; "bis zu 30 Laiben" → "≤30 loaves"; 17:30, 12:00 kept.
§4: 08:30, 17:00, 10:00, 14:00 kept; "yaklaşık 90 dakika" → "~90 min"; 240 TL / 180 TL "/person"; "en fazla 15 kişilik" → "≤15 people"; "15 kişiden fazla" → ">15 people"; "sınır 8 kişidir; daha büyük" → "limit 8 people; tasting group >8 people"; "65 yaşından büyük" → ">65"; "yalnızca %50" → "only 50%"; "her 10 öğrenci için bir öğretmen" → "1 teacher free per 10 students"; "en geç bir gün önceden" → "at latest 1 day before"; "en az 3 gün önce" → "≥3 days before"; "%75" → "75%"; "ikinci değişiklik 50 TL" → "2nd tour-date change: 50 TL"; "en az 7 gün önce" → "≥7 days before"; "(10–16 Kasım)" kept; "en az 200 kg" → "≥200 kg"; "en az 2 gün önceden" → "≥2 days ahead"; "en fazla 6 şişe" → "≤6 bottles"; "ertesi iş günü" → "next business day"; 18:00, 09:00 kept.

## Checklist items 1-6
1. Thresholds: see inventory; until-forms kept in original words (§2 Dec 15–29 까지, 12월 22일 이후; §3 vom 1. bis 23. Dezember). Edit made while drafting: §3 date range given original words.
2. OR-alternative splits: §1 teaching session (≥5 visits limits members only) → two clauses each with "only"; §2 reflective vest (만 70+ who live alone; or commuters after 22:00) → two clauses; §4 discount (">65; or any visitor with a disability ID card").
3. Condition actors: §1 "only if café itself cancels"; "Customer cancels …"; §3 "Bakery itself must cancel", "Participant cancels themselves", "only if booked person personally requests"; §4 "Factory itself cancels tour", "Customer cancels tour".
4. Who-asks actors as subject: §1 "Customer wants to move …", "Child's own parent writes …", "Someone writes …"; §3 "Customer wants to move …", "participant's own employer asks …"; §4 "Customer asks group tour", "Customer wants to change …", "Customer asks invoice", "Someone writes …".
5. Open lists: §1 "e.g. balloons, a name card …, a candle"; §2 "e.g. resident registration card, driver's license" (등); §4 "e.g. bread, tomatoes, white cheese" (gibi). §1 league "(rules, standings or prizes)" and §3 "(date, price or past courses)" are closed "whether" lists in the original, kept closed.
6. Modality: "should suggest … but not required" (§1), "Should advise … apron" (§3) kept as should; possibility "may get fewer" (§2) kept as possibility. Edits: §3 "vereinbaren Sie keine" and "bitten Sie … nicht" changed from "never" to "don't"; §4 "gitmez" changed from "never goes" to "doesn't go".

## Items 7-13 (line by line)
7. Recipients (R25):
- §1 "Send large groups the payment link"; "offer customer $18 voucher"; "may tell customer …"; "May give delivery drivers the code …"; "send Hannah summary …"; "send Darius the list …"; "forward → Darius".
- §2 no send lines (gives to applicants: "guardian may collect for the child").
- §3 "forward request yourself → Margarete"; "May give new participants a jar …"; "may send participants the recipe"; "May send each participant their course invoice"; "may send it to that employer too"; "send Margarete list …"; "send Jonas the list …"; "offer 15% off next course" (recipient implicit in original = the participants; not added).
- §4 "refund customer full fee", "refund customer 75%"; "forward → Elif Kaya"; "forward → our food engineer Hande Polat"; "may tell customer"; "may send customer their e-invoice" (ona → customer); "May send Ege Rota travel agency the monthly tour calendar"; "Pressed oil: delivered to the olives' owner"; "May give visitors the code"; "→ Kemal Aydın"; "send Sevgül Erdem …"; "send Kemal Aydın …".
8. Reflexives (R26):
- §1 "Any Tuesday league question …: don't answer yourself; forward → Darius; may tell customer …" (one line, not in never-list); "call our duty line … yourself".
- §2 "Applicant must personally collect lights in person" (본인이 직접).
- §3 "forward request yourself → Margarete; don't ask the company to write to Margarete itself"; "only if booked person personally requests it in writing"; "Participant cancels themselves"; "call … yourself"; "that person must personally press …"; "Bakery itself".
- §4 "Olive-oil health-effect questions: don't answer yourself; forward → … Hande Polat" (one line); "Bottles broken in shipping — yourself: may only ask customer for a photo …; everything else … → Kemal Aydın"; "Producers … must personally bring their olives"; "call … yourself"; "that person must personally wait …".
- "yourself" dropped on ordinary may lines (inherited trick): §1 private-room confirm, league sign-up; §3 place allocation, Stollen; §4 group confirm, e-invoice.
9. Roles/articles/actors (R27): who-is-who lines first in §1, §3, §4 ("a weekend host", "a baker on the team", "a guide" articles kept; "THE owner of the café/bakery/factory", "THE games manager / master baker / head guide / operations manager"); §2 is a public notice (no persons with roles to disambiguate; names kept: 최민준, 박서연). Never-lists keep own subjects (Tobias/Felix/Burak MUST NEVER …). Articles: "the code for the back-yard gate" / "a code for any other gate, door or lock"; "the code for the car-park barrier" / "a code for any other gate or storeroom"; "the recipe of the course bread" / "a recipe for any other bread"; "the monthly tour calendar"; "the yellow loading door". Possessors: "Child's own parent … that child", "participant's own employer … that participant's invoice", "their owners must collect", "the olives' owner". No "tell <role> to" lines in originals.
10. may / must / imperative (R28), permission verbs per section (original → payload "may"):
- §1: 10 → 10 (Tobias may sign; may confirm ≤12; may confirm ≤2; may move once; only Hannah may move; may hold; may add extras; may tell customer; may sign up; may give drivers code).
- §2: 7 → 7 (form may be picked up; household may submit only once [낼 수 있고]; may apply ≤3; may apply again; anyone may apply headlights; guardian may collect; may buy again). Plus "may get fewer" = possibility (수도 있습니다), kept.
- §3: 12 → 12 (Felix may sign; may allocate ×2 [one verb in original, written on both limits]; only Jonas may release; children may take part only; may move once; may [transfer] only if; may give starter [können … geschenkt bekommen → may give]; may send recipe; may send invoice; may send to employer; may accept Stollen; may confirm café bread). Counted 12 original verb instances incl. the doubled allocate.
- §4: 10 → 10 (Burak may run tours; may confirm ≤15; customer may move tasting [aktarılabilir]; may change date; may tell customer [yazabilirsiniz]; may send e-invoice; may send agency; may give visitors code; may only ask photo; visitors may take photos [çekilebilir]).
- Imperative consequences kept: "Refund … only if", "offer customer $18 voucher", "offer nothing", "charge nothing; offer 15% off", "refund customer full fee / 75% / refund nothing", "ask Darius", "ask Kemal Aydın", "confirm early courses only after consulting Jonas".
11. Obligations (R28): "must" on: §1 large group must pay; supplier deliveries must use; couriers must leave; their owners must collect; that customer must keep … stay; must end / must begin set sentences; Hannah must approve. §2 form must include all; applicant must personally collect. §3 any move must be made; couriers … must put the sacks; that person must personally press; must end / must begin; Bakery itself must cancel. §4 Elif Kaya must approve; every tasting booking must be made; every group-tour request must arrive; producers must personally bring; every pressing appointment must be made; must end. Prohibitions keep verbs: "never confirm a table booking that starts after 21:00"; "never confirm a tour on Monday, except school groups; even then never confirm a tour in harvest week"; "never allow outside food, except …"; "never accept press or film-shoot requests without approval …"; "never let visitors enter the bottling line".
12. Limit scope (R29): over-limit clauses with item: §1 "13th+ table booking that day: ask Darius", "3rd+ private-room booking same day: Hannah must approve", "any further table-booking move: $5"; §3 "further places on any course: only Jonas may release"; §4 "group tour >15 people", "tasting group >8 people", "2nd tour-date change: 50 TL", "later group-tour requests", "later tour cancellations". Application limits with apply verb: §2 "household may apply for ≤3 lights"; "Each household may submit a form only once". One-type limits: §3 "may accept company orders of ≤20 Stollen" + "That exception only for company orders"; "Café bread orders ≤30 loaves". Triggers name object: §1 "move a table booking", §4 "cancels tour", "move a tasting".
13. No safety rule in parentheses or after "|" (emergency lines are plain clauses; §4 phone number written inline, not in parentheses). Folded prohibitions: "Send large groups the payment link; never ask anyone for card details by email"; "May give delivery drivers the code …; never give out a code for any other …"; "may send participants the recipe …; never send a recipe for any other bread"; "May send Ege Rota … without customer names; never send the calendar to any other agency"; "May give visitors the code …; never give a code for any other gate or storeroom"; "visitors may take photos, but never let visitors enter the bottling line".

## Item 14 EXCLUSIVITY (R30), line by line (original → payload)
- §1 "only Hannah may move a private-room booking" → "only Hannah may move a private-room booking".
- §1 "Refund … only if the café itself cancels" → "Refund … only if café itself cancels" (condition "only if", kept).
- §1 "is reserved for Lantern Club members who have visited at least 5 times, or for any customer celebrating a birthday …" → "only Lantern Club members who have visited ≥5 times; or only any customer celebrating a birthday …" (only repeated on OR-alternative). EDIT applied (R30 core case).
- §2 "창구에서만 접수" → "accepted only at … counter".
- §2 "신청서를 한 번만" → "may submit a form only once".
- §2 "…주민에게만 드립니다" → "only residents aged 만 70+ who live alone; or only residents who commute …" (only repeated).
- §2 "1벌만" → "only 1/person".
- §2 "7일 이내에 고장 난 경우뿐" → "replacement … only if broken ≤7 days …".
- §3 "nur 39 €" → "pay only €39".
- §3 "weitere Plätze darf nur Jonas freigeben" → "only Jonas may release".
- §3 "bestätigen Sie nur nach Rücksprache mit Jonas" → "confirm early courses only after consulting Jonas".
- §3 "dürfen nur mit einem Erwachsenen" → "may take part only with an adult".
- §3 "gilt erst als gebucht, wenn" → "counts as booked only once" (temporal "erst"; kept as only).
- §3 "übertragen dürfen Sie nur, wenn" → "may only if booked person personally requests".
- §3 "es gilt nur die Verschieberegel" → "only the move rule applies".
- §3 "Diese Ausnahme gilt nur für Firmenbestellungen" → "That exception only for company orders".
- §4 "yalnızca %50'sini öder" → "pay only 50% of tour fee".
- §4 "yalnızca il içi siparişlerde sunulur" → "offered only for in-province orders".
- §4 "yapabileceğiniz tek şey" → "yourself: may only ask customer for a photo".
- No "only" added where the original has none (§4 "Sıkılan yağ, zeytinlerin sahibine teslim edilir; başka birine verilmez" → "delivered to the olives' owner; not given to anyone else", no "only" added per R30 bullet 3).

## Item 15 STANDALONE-DUTY SCOPE (R31), line by line
- §1 "a large group must pay a deposit of $40" → "any large group must pay $40 deposit". EDIT applied.
- §1 "any further move costs $5" (right after "may move it once, free") → "any further table-booking move: $5".
- §1 "Every booking confirmation must end …" / "Every reply to a complaint must begin …" → "Every …" kept.
- §1 "Do not answer any question about the Tuesday league" → "Any Tuesday league question …".
- §3 "die Verschiebung muss mindestens 5 Tage vor dem Kurs erfolgen" (right after "dürfen Sie ihn einmal kostenlos verschieben") → "any move must be made ≥5 days before the course". EDIT applied (R31 core case; original uses definite "die", but since no other move is permitted and R31 says keep "any" if unsure, written as "any").
- §3 "Alle Anfragen zu Firmenkursen" → "Any company-course inquiry".
- §3 "Jede Buchungsbestätigung … jede Antwort" → "Every …".
- §4 "Tadım rezervasyonları en geç bir gün önceden yapılmalıdır" → "Every tasting booking must be made at latest 1 day before". EDIT applied.
- §4 "Grup turu talepleri … en az 7 gün önce gelmelidir" → "Every group-tour request must arrive ≥7 days before tour date". EDIT applied.
- §4 "sıkım randevusu en az 2 gün önceden alınmalıdır" → "every pressing appointment must be made ≥2 days ahead". EDIT applied.
- §4 "Her tur onayı … bitmelidir" → "Every tour confirmation must end …".
- §2 "신청서에는 반드시 … 적어야 하며" → "Form must include all …; any form missing even one: not accepted" ("any" on rejection clause).

## Uncertain
- §3 move deadline: original "die Verschiebung" (definite) written as "any move" under R31's "if unsure, keep any"; semantically equivalent since only one move is allowed.
- §2 "밤 10시 이후" written as "after 22:00" (inclusivity of 이후 at an exact clock time unstated; "after" kept as in original rather than ≥/>).
- §2 "본인이 직접 받아 가야" written "must personally collect lights in person" (slightly redundant on purpose per R26).
- Savings 24.9% is modest; fidelity prioritized per R25-R31.
