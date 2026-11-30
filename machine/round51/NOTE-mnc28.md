# NOTE — MNC28 encoder, round51

## Files opened
- MNC28-RULES.md, ENCODER-CHECKLIST.md, originals.txt (read only). Written: payload_mnc28.txt, NOTE-mnc28.md.
- Not opened: questions.json, *_sealed, other rounds' files, round29/round30 rule files referenced by MNC28 (MNC26 R1-R20 applied only as summarized inline: R21 'at A + B h' times, R22 one order type/permission scope per line, no inferred approver, aggressive one 'never:' line/section, no 'yourself' on may lines, short subjects, '/' units in everyday sections, R23 no added year/weekday/unit/approver, exception prohibitions on own line, R24 keep modality + every listed noun).

## Tokens (tiktoken o200k_base)
- originals.txt: 3524
- payload_mnc28.txt: 2439 -> 30.8% saved

## Threshold inventory (original -> payload)
§1
- "up to 45 minutes" -> ≤45 min
- "up to 60 euros per booking" -> ≤60 €/booking; "over 60 euros" -> >60 €
- "whatever the amount" -> any amount
- "by up to 3 months" -> ≤3 months; "any longer extension" -> >3 months
- "at least 10 days before" -> ≥10 days before
- "up to 2 times per booking" -> ≤2 times/booking
- "taller than 195 cm" -> >195 cm
- "aged 70 or older" -> ≥70
- "booked before 1 March" -> <1 March
- "within 24 hours" / "within 3 days" -> ≤24 h / ≤3 days
- "at least 30 metres" -> ≥30 m
- times 06:30, 13:00, Mon 10:00, Sun 20:00, Fri 17:00 kept
§2
- 1.2m/1m/2m size kept; "12월 7일부터 12월 18일까지" -> Dec 7–Dec 18
- 오전 9시~오후 6시 / 오전 10시~오후 1시 -> 9:00–18:00 / 10:00–13:00
- "세대당 1장만" -> only 1 form/household
- "최대 2칸까지" -> max 2 units incl. existing
- "40세대 이상" -> ≥40
- "만 70세 이상" -> 만 ≥70
- "월 9,000원", "40% 할인", "첫 3개월분" -> 9,000원/unit/month, 40% off, first 3 months
- "1.8m를 초과" -> >1.8m
- "11월 이후" -> in/after November (11월 이후) (inclusive)
- "12월 28일 오전 10시부터" -> from Dec 28 at 10:00; "12월 23일까지" -> by Dec 23; "6월 10일까지" -> by Jun 10; Jan 1–Jun 30
§3
- 8 h 30 + 17 h 00, lundi–samedi -> at 8:30 + 17:00, Mon–Sat
- "jusqu'à 300 euros inclus" (x2) -> ≤300 € incl.; "plus de 300 euros" / "au-delà de 300 euros" -> >300 €
- "5 jours ouvrés", "majoré de 20 %" -> 5 working days, +20%
- 25 € / "dépasse 400 euros" -> 25 €; >400 €; 40 € no exception; 30% deposit
- "moins de 7 jours avant" -> <7 days before
- "plus de 16 ans" -> >16 yrs
- "4 personnes ou plus" -> ≥4 people
- "jusqu'à 5" -> ≤5
- "avant le 1er septembre" -> <1 Sept
- "sous 48 heures" / "sous 24 heures" -> ≤48 h / ≤24 h
- Sat 18:00, Tue 9:00 kept
§4
- 07:00 + 15:00; Fri once at 10:00
- "حتى 10% شاملة" -> ≤10% incl.; "يزيد على 10%" -> >10%
- "حتى 5% شاملة" -> ≤5% incl.; "ما يزيد على ذلك" -> >5%
- 120 / 480 riyal; "5 أمتار أو أكثر" -> ≥5 m (+50 riyal); 60 riyal urgent fee
- "أكثر من 5 سيارات" -> >5 cars; 15% fleet discount
- "قبل أقل من 12 ساعة" -> <12 h; 25% fee
- "مرة واحدة لكل حجز" -> once/booking; "مرة واحدة في الشهر" -> once/month
- "لا تحجز أكثر من 4 سيارات" -> do not book >4 cars
- "خلال ساعتين" / "خلال 24 ساعة" -> ≤2 h / ≤24 h
- Thu 18:00, daily 21:00 kept

## Checklist items
1. Thresholds exact — inventory above. EDIT: §4 Saturday line first drafted "book ≤4 cars" (read as an order); changed to "do not book >4 cars" (keeps the exclusive "more than 4" + prohibition).
2. OR-alternative splits (no edit needed after drafting; done in first pass):
   - §1 seated harness: "aged ≥70 who booked directly with us" / "any passenger with mobility impairment" — two lines.
   - §1 sparkling wine "booked before 1 March" on its own line, separate from boarding card + photo.
   - §2 priority: "only people 만 ≥70" household / "registered disabled member" household — two lines.
   - §2 boxing: bicycles / electronics bought in/after November — two lines (date qualifies electronics only).
   - §3 wooden shuttle "enrolled <1 Sept" on its own line.
   - §4 fleet discount: company with >5 cars / any registered charity — two lines.
3. Condition actors: §1 "company cancels", "passenger cancels", "travel-agency booking, passenger cancels"; §3 "workshop cancels order" (registration cancellation kept passive as in original — no actor there); §4 "customer cancels", "company cancels"; §1/§3/§4 emergency lines "someone writes"/"customer writes"; §4 scratch exception "if كريم writes". No edits.
4. Who-asks actors as line subject: §1 "passenger asks to move booking", "travel agency asks to move booking"; §3 "student asks attendance certificate", "student's employer asks", "private customer asks wool samples", "reseller asks samples", photo exception "customer who ordered it asks"; §4 "customer asks to change appointment", "customer asks tax invoice", "fleet manager asks monthly schedule", "جمعية سكان مجمع الواحة asks group quote", "customer asks before/after-cleaning photos". No edits.
5. Open-list markers: §2 "such as gasoline, butane gas etc. (등)"; §3 "e.g. wool, cotton, linen" (par exemple). No edits.
6. Modality words: should kept (§1 backup date); must kept on all quoted-sentence lines, §1 items collected by owners / keep ≥30 m, §2 form contents / priority documents / boxing / keys in person / own lock / reapply, §3 Bastien approval / take back fibres / vitrine forwarding / close gas valve, §4 owner removes items / breaker; only kept (§1 vouchers Mon, chief pilot cancel, weather refund; §2 accepted only at 관리사무소, 1 form, priority only-70 household, results board, objections in writing; §3 manager approval, deposit, evening courses, Wednesday; §4 Fri once, owner compensation); may kept on all permissions; "need not attend" (§2) and "cannot store/receive" (§2) kept non-imperative. Edit: §4 Saturday line (see item 1).

## Uncertain
- §2 "11월 이후" encoded as inclusive (in/after November) with Korean kept in parentheses.
- §2 times converted 오전/오후 to 24h (no units added).
- §3 "plus de 16 ans" -> ">16 yrs" ("ans" is in the original).
- MNC26 R1-R20 details not visible (other-folder file not opened); applied only the inline summary.
