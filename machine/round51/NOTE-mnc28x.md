# NOTE — MNC28x-R51 encoder, round51

## Files opened
- /workspace/jordan-context/ailang/machine/round51/MNC28x-R51-RULES.md
- /workspace/jordan-context/ailang/machine/round51/originals.txt
- /workspace/jordan-context/ailang/machine/round51/baselines/a_terse.txt
(Nothing else. I did not open questions.json, any *_sealed folder, or files from other rounds. Scratch work went to /workspace/r51work.)

## o200k_base counts
- originals.txt: 3524
- a_terse.txt: 2088
- payload_mnc28x.txt: 2192 (**+104 vs terse**)
- TARGET = 2088 + round(0.01 × 3524) = 2123 → **target NOT met (+69 over)**.
- Why it is over: the STEP B / ROUND 48–51 restorations cost about +172 gross. The STEP C cuts saved about −68 (times written as bare hours or "h", "Every X msg" changed to plural "X msgs", "1st/2nd" changed to "1)/2)", the unit dimensions compressed, the repeated noun "management office" shortened to "office", "Limit is goodwill-only", and merging the two inbox checks). The rules say never to cut a ROUND 50 or ROUND 51 restoration to reach the target. I could not find any more cuts that keep every fact.

## STEP A — qualifier / OR-alternative / referent checklist (ORIGINAL)
1. §1 seated harness: "aged 70 or older **who booked directly**" limits only alternative 1, not "any passenger with a mobility impairment". Fixed: "to any passenger with mobility impairment; also to passengers aged ≥70 only if booked direct". The terse text's "A, or B" form was ambiguous.
2. §1 "for passengers who booked before 1 March" limits only the glass of sparkling wine. The terse text already had it as its own clause ("Booked before 1 Mar: also glass…"). Kept.
3. §1 the 10-day exception does not apply to travel-agency bookings. Separate clause kept, and the actor was restored ("passenger cancels ≥10 days…").
4. §1 "That limit applies only to goodwill refunds". Referent: kept adjacent to the goodwill rule on the same line ("Limit is goodwill-only").
5. §1 referents "move it" and "forward the request": kept in the same clause as "booking".
6. §2 "자전거, 그리고 11월 이후에 구입한 전자제품": "bought from November" limits only the electronics. The terse "Bicycles & electronics bought Nov onward" was "A + B <qualifier>". Fixed: "Bicycles must be boxed; also electronics only if bought Nov onward."
7. §2 priority: "only of people aged ≥70" limits only alternative 1, not "a registered disabled member". Split with "; also households with a registered disabled member".
8. §2 "기존 칸을 포함해 최대 2칸": the holding limit applies to newly allocated households that already use 1 unit. Kept as its own clause.
9. §3 "pour les élèves inscrits avant le 1er septembre" limits only the wooden shuttle. The terse text already had it as a separate clause. Kept.
10. §3 the medical-certificate exception does not apply to an already started summer course. Referent "Certificate" kept adjacent.
11. §3 fibres referent ("Ces fibres… les siennes… ne les stocke pas"): kept on the same line as the fibres.
12. §4 fleet discount: ">5 cars registered in their name" limits only the companies. In the terse text the qualifier sits directly on "companies", with "or any registered charity" after it, so it does not scope over the charity. Kept.
13. §4 same-day exception for monthly subscribers, but not for a full polish. Referent "Even they" kept adjacent.
14. §4 urgent fee waived only for monthly subscribers. Kept. "Unused doesn't carry over", "Technician never touches them" and "Never send to anyone else" are each kept adjacent to their referent.
15. §4 group-quote referent "don't send it. Refer the request…": same line as "group quote".

## STEP B edits ('before' -> 'after' (+N o200k) — rule) and STEP C cuts kept [C]
Each edit was measured on its own line snippet. Where a STEP C cut sits inside the same line, the figure includes it, as noted.
- [B] 'Mirela Dancey: owner, not chief pilot.' -> 'Mirela Dancey = THE owner, NOT THE chief pilot.' (+2) — R50(2)
- [B] 'Tobias Wren: chief pilot, not just pilot.' -> 'Tobias Wren = THE chief pilot, not just a pilot.' (+2) — R50(2)
- [B] 'Only chief pilot may cancel flight for weather.' -> 'Only THE chief pilot may cancel a flight for weather.' (+2) — R50(2)/R50(1)
- [B] 'may postpone launch ≤45 min.' -> 'may postpone a launch ≤45 min.' (+1) — R50(1); R50(7) up to 45 -> ≤45 kept
- [B] 'Lukas Ferrant: pilot, not chief pilot. He never signs any message/approval as chief pilot.' -> 'Lukas Ferrant = a pilot, NOT THE chief pilot. He MUST NOT sign any message/approval as THE chief pilot.' (+4) — R50(2)+R50(3)
- [B] 'Goodwill refund: you approve ≤€60/booking.' -> 'May approve a goodwill refund ≤€60/booking.' (-1) — STEP B may + R50(1)+R50(6)
- [B] '>€60 needs Mirela (owner).' -> '>€60 goodwill refund needs Mirela's approval (owner).' (+4) — R51(3)+R50(6)
- [C] 'Limit applies to goodwill refunds only.' -> 'Limit is goodwill-only.' (-2) — STEP C
- [B] 'you send them, any amount.' -> 'may send them, any amount.' (+0) — STEP B may (0)
- [C] 'Sun 20:00: send' -> 'Sun 20h: send' (-1) — STEP C time
- [B] 'Gift-voucher extension: you extend ≤3 months. Longer needs approval.' -> 'May extend a gift voucher ≤3 months; longer extension needs approval (unnamed).' (+2) — STEP B approval (unnamed) sibling rule names Mirela + R51(3) noun + R50(1)
- [B] 'Passenger cancels (even for forecast): voucher. Exception: cancels ≥10 days' -> 'Passenger cancels, even for forecast: voucher. Exception: passenger cancels ≥10 days' (+1) — no condition in parentheses + R48(2) actor
- [C] 'Exception doesn't apply to travel-agency bookings: always voucher on passenger cancel.' -> 'Travel-agency bookings: no exception; always voucher on passenger cancel.' (-1) — STEP C
- [B] 'you move it, max 2×/booking.' -> 'may move it, ≤2×/booking.' (-1) — STEP B may + R50(7) up to 2 -> ≤2
- [B] 'Passenger >195 cm: chief pilot's written approval before confirming.' -> 'Passengers >195 cm need THE chief pilot's written approval before you confirm the booking.' (+4) — R48(2) actor + R51(1) + must-need
- [B] 'Free seated harness: passengers aged ≥70 who booked direct, or any passenger with mobility impairment.' -> 'May offer the seated harness free to any passenger with mobility impairment; also to passengers aged ≥70 only if booked direct.' (+5) — STEP A/R48(1) OR-split + R51(1) + may offer
- [B] 'Never share launch-site address with anyone unpaid, except journalist confirmed by Mirela.' -> 'Never share the address of a launch site with anyone unpaid, except a journalist confirmed by Mirela.' (+4) — R50(1)
- [B] 'Booked passengers may get visitor car-park gate code 4417.' -> 'May give booked passengers the visitor car-park gate code 4417.' (+1) — R51(1) + actor (you may give)
- [B] 'Items left in chase van: owners' property. Owners collect at office in person. Never post. Never hand to booking contact who isn't owner.' -> 'Items left in chase van: their owners' property. Owners must collect at office themselves. Never post them. Never hand them to a booking contact who isn't THE owner.' (+5) — R46(2)/R50(5) their owners + must/themselves + R50(1)+R50(2)
- [B] 'Complaint re pilot of own flight → Tobias.' -> 'Passenger complains re the pilot of their own flight → Tobias.' (+3) — R49(1) who-asks + R50(5) + R51(1)
- [B] 'Complaint re pilot in general → Mirela.' -> 'Complaint re a pilot in general → Mirela.' (+1) — R50(1)
- [B] 'Every cancellation msg: suggest backup date. Start: "We are sorry your flight could not go ahead."' -> 'should: suggest backup date in every cancellation msg. / Cancellation msgs must start: "We are sorry your flight could not go ahead."' (+5) — R48(3) should: + must
- [B] 'Every flight-confirmation msg ends:' -> 'Flight-confirmation msgs must end:' (+0) — must
- [B] 'Report of balloon landed + person injured: call recovery line 0161 555 0198 yourself at once. Then tell writer: 1st, recovery crew on way; 2nd, keep everyone ≥30 m from balloon envelope.' -> 'Report of balloon landed + person injured: call the recovery line 0161 555 0198 yourself at once. Then tell the writer: 1) recovery crew on way; 2) they must keep everyone ≥30 m from the balloon envelope.' (+3) — R51(1) + who-acts 'they must' (STEP C 1)/2) -2 included)
- [C] 'Fri 17:00: send' -> 'Fri 17h: send' (-1) — STEP C time
- [B] 'Haetsal Village Complex 2 management office' -> '햇살마을 2단지 management office' (+2) — Keep: CJK names original script
- [C] 'B1, next to parking. Unit 1.2 m W × 1 m D × 2 m H.' -> 'B1 beside parking. Unit W1.2×D1×H2 m.' (-7) — STEP C
- [C] 'Hours: weekdays 09:00–18:00, Sat 10:00–13:00.' -> 'Hours: weekdays 9–18, Sat 10–13.' (-8) — STEP C time
- [B] 'Forms at complex small library or management office website. Completed forms accepted at management office only.' -> 'Forms available at complex small library & management office website. Completed forms accepted at office only.' (+0) — R51(2) forms available at; original 과 = and (STEP C office -1 included)
- [B] '1 form/household.' -> '≤1 form submitted/household.' (+2) — R51(2) application limit
- [B] 'If allocated, max 2 units incl. existing.' -> 'If allocated, may use ≤2 units incl. existing.' (+1) — R51(2) holding limit + R50(7) 최대 2 -> ≤2
- [C] 'lottery Dec 21 19:00, management office meeting room' -> 'lottery Dec 21 19h, office meeting room' (-2) — STEP C time + repeated noun
- [B] 'households made up only of people aged 70+ (full age), or with registered disabled member.' -> 'households made up only of people aged ≥70 (full age); also households with a registered disabled member.' (+1) — R50(7) never N+ + R48(1) OR-split
- [B] 'Prohibited: flammables (gasoline, butane etc.), food, items >1.8 m tall. Bicycles & electronics bought Nov onward must be boxed.' -> 'Prohibited: flammables (gasoline, butane etc.), food, items >1.8 m tall. Bicycles must be boxed; also electronics only if bought Nov onward.' (+3) — STEP A split
- [C] 'Keys from Dec 28 10:00 at office.' -> 'Keys from Dec 28 10h at office.' (-1) — STEP C time
- [B] 'Staff attach unit-number stickers.' -> 'Office staff attach unit-number stickers.' (+1) — R50(5) actor noun
- [B] 'Facilities Manager Kim Do-yun' -> 'Facilities Manager 김도윤' (-1) — Keep: CJK name original script
- [C] '08:30 & 17:00, Mon–Sat. Never Sun.' -> '08:30 & 17h, Mon–Sat. Never check Sun.' (+0) — STEP C time (-) + prohibition verb (+)
- [B] 'Hélène Marchais: manager, not workshop head. Bastien Ollivier: workshop head, not just weaver. Inès Garnier: weaver, not workshop head. She never signs quote/approval as workshop head.' -> 'Hélène Marchais = THE manager, NOT THE workshop head. Bastien Ollivier = THE workshop head, not just a weaver. Inès Garnier = a weaver, NOT THE workshop head. She MUST NOT sign a quote/an approval as THE workshop head.' (+9) — R50(2)+R50(3)+R50(1)
- [B] 'on customer complaint.' -> 'on a customer complaint.' (+1) — R50(1)
- [B] 'Rug-repair quote: you send ≤€300 incl. >€300 needs Bastien (workshop head). Custom-tapestry quote: you send ≤€300 incl. >€300: only manager approves.' -> 'Rug-repair quote: may send ≤€300 incl. >€300 rug-repair quote needs Bastien's approval (workshop head). Custom-tapestry quote: may send ≤€300 incl. >€300 custom-tapestry quote: only THE manager may approve.' (+13) — R51(3)+R50(6)+R50(2)+may
- [B] 'cancelled <7 days before: no refund' -> 'cancelled <7 days before class: no refund' (+1) — STEP B time anchor
- [C] 'Evening classes: over-16s only.' -> 'Evening classes: >16 only.' (-2) — R50(7) plus de 16 -> >16 (also a cut)
- [B] 'Attendance certificate: student asks → send.' -> 'Attendance certificate: student asks → may send.' (+1) — exact may
- [B] 'Wool samples: private customer → up to 5 free. Reseller → forward to Hélène.' -> 'Wool samples: private customer asks → may send ≤5 free. Reseller asks → forward to Hélène.' (+2) — R49(1) who-asks + may + R50(7)
- [B] 'Each student takes own back at class end.' -> 'Each student must take own back themselves at class end.' (+2) — must + themselves (lui-même)
- [B] 'Never send photos of piece being woven unless client who ordered it asks.' -> 'Never send photos of a piece being woven unless the client who ordered it asks.' (+2) — R50(1)+R50(5)
- [B] 'Never give any workshop room access code. Enrolled students may get class-entrance key-box code 2580.' -> 'Never give any access code to a room of the workshop. Enrolled students may get the class-entrance key-box code 2580.' (+5) — R50(1) scope + R51(1)
- [B] 'tell carrier to use service door, rue des Tanneurs.' -> 'tell the carrier to use the service door, rue des Tanneurs.' (+2) — R51(1)
- [B] 'You may book classroom loom for student. Any shop-window loom request → Bastien.' -> 'May book a loom of the classroom for a student. Any request for the shop-window loom → Bastien.' (+5) — R50(1)/R46(2) scope + R51(1)
- [B] 'Every quote ends:' -> 'Quotes must end:' (+0) — must (STEP C Every->plural included)
- [B] 'Report of person burned in dye room: call 04 75 555 0172 yourself immediately. Then tell writer: 1st, help coming; 2nd, they must shut dye-stove gas valve themselves.' -> 'Report of person burned in dye room: call 04 75 555 0172 yourself immediately. Then tell the writer: 1) help coming; 2) they must shut the dye-stove gas valve themselves.' (+0) — R51(1) (1)/2) cut included)
- [B] 'Sat 18:00: send Hélène list of week's quotes sent. Tue 09:00: send Bastien wool stock status.' -> 'Sat 18h: send Hélène the list of week's quotes sent. Tue 9h: send Bastien the wool stock status.' (+0) — R51(1) (time cut included)
- [B] 'Email assistant, Lamaa (small' -> 'Email assistant, لمعة (small' (+0) — Keep: names as in original
- [C] 'daily 07:00 & 15:00. Fri: once only, 10:00.' -> 'daily 07h & 15h. Fri: once only, 10h.' (-3) — STEP C time
- [B] 'Salma Al-Haddad: owner, not field-team supervisor. Karim Mansour: field-team supervisor, not owner. Youssef Al-Attar: technician, not supervisor. He never signs any message/approval as supervisor.' -> 'سلمى الحداد = THE owner, NOT THE field-team supervisor. كريم منصور = THE field-team supervisor, NOT THE owner. يوسف العطار = a technician, NOT THE supervisor. He MUST NOT sign any message/approval as THE supervisor.' (+4) — R50(2)+R50(3)+names
- [B] 'Nader Qasim (Al-Waha complex parking manager)' -> 'نادر قاسم (الواحة complex parking manager)' (+0) — names as in original
- [B] 'Wash discount: you grant ≤10% incl. >10% needs Salma (owner). Polish discount: you grant ≤5% incl. Above needs Karim (field supervisor).' -> 'May grant a wash discount ≤10% incl.; >10% wash discount needs سلمى's approval (owner). May grant a polish discount ≤5% incl.; >5% polish discount needs كريم's approval (field-team supervisor).' (+11) — R51(3)+R50(6)+R50(7)+R50(1)+exact role noun
- [B] 'Car-damage compensation: only owner approves. Karim may offer free rewash.' -> 'Car-damage compensation: only THE owner may approve. كريم may offer free rewash.' (+2) — R50(6)+R50(2)+name
- [B] 'No same-day bookings except monthly subscribers.' -> 'Don't accept same-day bookings except monthly subscribers.' (+1) — prohibition verb+object
- [B] 'Customer asks to reschedule: you change it, 1×/booking.' -> 'Customer asks to reschedule: may change it, 1×/booking.' (+0) — may
- [B] 'Car owner removes personal items before technician arrives.' -> 'Car owner must remove own personal items himself before technician arrives.' (+3) — must + himself (STEP B who acts)
- [B] 'Never promise scratch removal unless Karim writes' -> 'Never promise scratch removal unless كريم writes' (+0) — name
- [B] 'Never give any Al-Waha residential building door code. May give technician visitor-parking gate code 7731.' -> 'Never give any الواحة residential building door code. May give the technician the visitor-parking gate code 7731.' (+1) — R51(1)+name
- [B] 'Al-Waha residents' association asks for group quote: don't send it. Refer to Salma.' -> 'الواحة residents' association asks for group quote: don't send it. Refer the request to سلمى.' (+2) — R51(1)+name
- [B] 'Before/after car photos: send to customer if he asks. Never to anyone else, incl. complex management.' -> 'Customer asks for before/after car photos: may send to him. Never send to anyone else, incl. complex management.' (+2) — R49(1) who-asks + may + prohibition verb
- [B] 'Saturdays: max 4 cars per address.' -> 'Saturdays: never book >4 cars per address.' (+1) — R50(7) أكثر من 4 -> >4 + prohibition verb
- [B] 'Tell technician to park truck in visitor bay B-12 specifically.' -> 'Tell the technician to park the truck in visitor bay B-12 specifically.' (+2) — R51(1)
- [B] 'Technician may use parking-lot taps. Never complex garden tap.' -> 'Technician may use a parking-lot tap. Never use the complex garden tap.' (+3) — R50(1) (صنبور من صنابير = a tap) + R51(1) + prohibition verb
- [B] 'Every booking confirmation starts:' -> 'Booking confirmations must start:' (+0) — must
- [B] 'Every complaint reply ends:' -> 'Complaint replies must end:' (+0) — must
- [B] 'Customer reports wash water reached garage electrical socket: call emergency line 055 555 0143 yourself immediately. Then tell customer: 1st, supervisor on way; 2nd, he must switch off garage main breaker himself. Water reached floor only: ask for photo.' -> 'Customer reports wash water reached an electrical socket in his garage: call the emergency line 055 555 0143 yourself immediately. Then tell the customer: 1) supervisor on way; 2) he must switch off the garage main breaker himself. Water reached floor only: ask him to send photo.' (+6) — R50(1)/R50(5) + R51(1) + who acts (1)/2) cut included)
- [B] 'Thu 18:00: send Salma report of week's cancellations & fees deducted. Daily 21:00: send Karim next day's appointments.' -> 'Thu 18h: send سلمى report of week's cancellations & fees deducted. Daily 21h: send كريم the list of next day's appointments.' (+1) — R51(1) قائمة = the list + names (time cut included)
STEP C cuts that were tried and dropped, or reverted:
- "no 10-day exception" (+3): reverted. The referent is on the same line, so it was not needed.
- M/D dates: "Dec 7–18"→"12/7–18" (0), "1 Mar"→"3/1" (+1), "1 Sept"→"9/1" (+1), "by Dec 23"→"by 12/23" (+1), "Jan 1–Jun 30"→"1/1–6/30" (0). None saved tokens, so the terse dates were kept.
- "&"→"+" (0). Not applied.
- Lower-case "the" / "must not": 0 difference. Kept the capitals.
- "yourself" in "don't send it yourself" (+1): dropped as non-safety. The terse "don't send it" is not a safety loss.

## Token cost per ROUND change
Approximate split. The exact figures are the line totals above; several items share a line.
- STEP A splits (incl. R48(1) OR-split): ≈ +8 (harness +5 shared with R51(1)/may; bicycles +3; ≥70 split +1).
- R46(2) / R50(5) possessor: see R50(5).
- R48(2) actor restoration: ≈ +3 ("passenger cancels ≥10 days", "before you confirm the booking").
- R48(3) should: label: +2 ("should: suggest backup date in every cancellation msg").
- R49(1) who-asks subject: ≈ +4 ("Passenger complains…", "private customer asks / Reseller asks", "Customer asks for before/after car photos").
- R49(2) open-list markers: 0. "etc." in §2 and "e.g." in §3 were kept.
- "approval (unnamed)": +1 (§1 gift voucher; the sibling rule names Mirela).
- Names in original script (Keep rule / task instruction): 햇살마을 2단지 +2, 김도윤 −1, the Arabic names ≈ +1 net.

### ROUND 50 items
(1) **Definiteness of prohibition/permission objects** (≈ +18):
- "may cancel flight" -> "may cancel a flight"
- "may postpone launch" -> "may postpone a launch"
- "you approve ≤€60" -> "May approve a goodwill refund ≤€60"
- "you extend ≤3 months" -> "May extend a gift voucher ≤3 months"
- "Never share launch-site address" -> "Never share the address of a launch site"
- "except journalist" -> "except a journalist"
- "Never hand to booking contact" -> "Never hand them to a booking contact"
- "Complaint re pilot in general" -> "Complaint re a pilot in general"
- "never signs quote/approval" -> "MUST NOT sign a quote/an approval"
- "on customer complaint" -> "on a customer complaint"
- "photos of piece being woven" -> "photos of a piece being woven"
- "any workshop room access code" -> "any access code to a room of the workshop"
- "book classroom loom for student" -> "book a loom of the classroom for a student"
- "Wash discount: you grant" -> "May grant a wash discount"
- "Polish discount: you grant" -> "May grant a polish discount"
- "may use parking-lot taps" -> "may use a parking-lot tap"
- "garage electrical socket" -> "an electrical socket in his garage"
- Kept: "Never give any farm-track gate code" and "Never give any الواحة residential building door code" are indefinite with "any", matching the original's "a code for any gate" / "رمز أي باب".

(2) **Exact role nouns in role negations / identity lines** (≈ +15):
- "Mirela Dancey: owner, not chief pilot" -> "= THE owner, NOT THE chief pilot"
- "Tobias Wren: chief pilot, not just pilot" -> "= THE chief pilot, not just a pilot"
- "Only chief pilot" -> "Only THE chief pilot"
- "Lukas Ferrant: pilot, not chief pilot" -> "= a pilot, NOT THE chief pilot"; "as chief pilot" -> "as THE chief pilot"
- "chief pilot's written approval" -> "THE chief pilot's written approval"
- "booking contact who isn't owner" -> "who isn't THE owner"
- Hélène / Bastien / Inès: "manager, not workshop head" -> "= THE manager, NOT THE workshop head"; "workshop head, not just weaver" -> "= THE workshop head, not just a weaver"; "weaver, not workshop head" -> "= a weaver, NOT THE workshop head"; "as workshop head" -> "as THE workshop head"
- "only manager approves" -> "only THE manager may approve"
- سلمى / كريم / يوسف: "owner, not field-team supervisor" -> "= THE owner, NOT THE field-team supervisor"; "field-team supervisor, not owner" -> "= THE field-team supervisor, NOT THE owner"; "technician, not supervisor" -> "= a technician, NOT THE supervisor"; "as supervisor" -> "as THE supervisor"
- "only owner approves" -> "only THE owner may approve"

(3) **"may never" stays prohibitive** (+3):
- "He never signs any message/approval as chief pilot" -> "He MUST NOT sign any message/approval as THE chief pilot"
- "She never signs quote/approval as workshop head" -> "She MUST NOT sign a quote/an approval as THE workshop head"
- "He never signs any message/approval as supervisor" -> "He MUST NOT sign any message/approval as THE supervisor"
- Not changed: "Technician never touches them". The original "لا يلمسها الفني أبدًا" is descriptive, not "may never".

(4) **Definition scopes** (0 / −2):
- '"Express repair" = rug repair done in 5 working days … Caps apply to final amount incl. surcharge': scope and noun already exact. Kept.
- "Limit applies to goodwill refunds only" -> "Limit is goodwill-only" (−2, STEP C). The scope noun "goodwill" is kept, on the same line as the goodwill rule.
- No other definition scopes.

(5) **Possessor/actor nouns** (≈ +6):
- "owners' property" -> "their owners' property"
- "Owners collect at office in person" -> "Owners must collect at office themselves"
- "Complaint re pilot of own flight" -> "Passenger complains re the pilot of their own flight"
- "unless client who ordered it asks" -> "unless the client who ordered it asks"
- "Each student takes own back" -> "Each student must take own back themselves"
- "Staff attach" -> "Office staff attach" (관리사무소 직원)
- "Car owner removes personal items" -> "Car owner must remove own personal items himself"
- "garage electrical socket" -> "an electrical socket in his garage"

(6) **Approve vs handle; verbs of authority** (≈ +8):
- "you approve ≤€60" -> "May approve a goodwill refund ≤€60"
- ">€60 needs Mirela" -> ">€60 goodwill refund needs Mirela's approval"
- ">€300 needs Bastien" -> ">€300 rug-repair quote needs Bastien's approval"
- "only manager approves" -> "only THE manager may approve"
- ">10% needs Salma" -> ">10% wash discount needs سلمى's approval"
- "Above needs Karim" -> ">5% polish discount needs كريم's approval"
- "only owner approves" -> "only THE owner may approve"
- Degree word "only" was kept everywhere it appears.

(7) **Thresholds explicit** (≈ +2: 70+→≥70 +0, max 2→≤2 0, over-16s→>16 −2, up to 5→≤5 +0, max 4→never book >4 +1, max 2×→≤2× −1, plus shared edits). Inventory, original wording -> payload form:
- §1: up to 45 minutes -> ≤45 min; up to 60 euros -> ≤€60; over 60 euros -> >€60; up to 3 months -> ≤3 months; at least 10 days -> ≥10 days; up to 2 times -> ≤2×; taller than 195 cm -> >195 cm; aged 70 or older -> ≥70; within 24 hours -> ≤24 h; within 3 days -> ≤3 days; at least 30 metres -> ≥30 m.
- §2: 40세대 이상 -> ≥40; 최대 2칸까지 -> ≤2 units; 만 70세 이상 -> ≥70 (full age) (terse "70+" fixed); 1.8m를 초과 -> >1.8 m; 세대당 1장만 -> ≤1 form submitted/household.
- §3: jusqu'à 300 euros inclus -> ≤€300 incl. (×2); de plus de 300 euros -> >€300; au-delà de 300 euros -> >€300; dépasse 400 euros -> >€400; moins de 7 jours -> <7 days; plus de 16 ans -> >16 (terse "over-16s" fixed); 4 personnes ou plus -> ≥4; jusqu'à 5 -> ≤5; sous 48 / 24 heures -> ≤48 h / ≤24 h.
- §4: حتى 10% شاملة -> ≤10% incl.; يزيد على 10% -> >10%; حتى 5% شاملة -> ≤5% incl.; ما يزيد على ذلك -> >5% (polish discount); 5 أمتار أو أكثر -> ≥5 m; أكثر من 5 سيارات -> >5 cars; أقل من 12 ساعة -> <12 h; لا تحجز أكثر من 4 -> never book >4 (terse "max 4" fixed); خلال ساعتين -> ≤2 h; خلال 24 ساعة -> ≤24 h; مرة واحدة لكل حجز -> 1×/booking; مرة واحدة في الشهر -> 1×/month.

### ROUND 51 items
(1) **Post-encode a/the diff** (≈ +17). Every imperative or permission line in the payload, shown as original article -> payload article, with the result:
- §1 Check the bookings inbox / the vouchers inbox -> "Check bookings@… , vouchers@…": the address replaces the noun, kept.
- §1 never open either inbox -> either inbox: OK.
- §1 may cancel **a** flight -> a: fixed. Postpone **a** launch -> a: fixed.
- §1 MUST NOT sign **any** message or approval -> any: OK.
- §1 never contact **any** passenger complaint -> any: OK.
- §1 approve **a** goodwill refund -> a: fixed. Send them -> them: OK.
- §1 send Tobias **a** list of **the** week's -> "list of week's": not "the" on the object (the object is indefinite "a list"). Kept bare. Uncertain, see below.
- §1 extend **a** voucher -> a gift voucher: fixed.
- §1 move it -> it: OK. Forward **the** request to Mirela -> "forward to Mirela": no object noun, kept from terse.
- §1 before you confirm **the** booking -> the booking: fixed.
- §1 offer **the** seated harness -> the: fixed. **any** passenger -> any: OK.
- §1 share **the** address of **a** launch site -> the address of a launch site: fixed. **a** journalist -> a: fixed.
- §1 give **a** code for **any** gate -> any farm-track gate code: OK. Give booked passengers **the** code of the visitor car-park gate -> the: fixed.
- §1 never post them / hand them to **a** booking contact … **the** owner -> them / a / THE: fixed.
- §1 forward **the** complaint to Tobias -> "→ Tobias": no object noun, kept. "**the** pilot of their own flight" -> the: fixed. "**a** pilot in general" -> a: fixed.
- §1 reply to booking/voucher enquiries -> no article: OK.
- §1 suggest **a** backup date -> "suggest backup date": "a" (indefinite, not a prohibition/permission object) dropped by STEP C. Kept.
- §1 call **the** recovery line -> the: fixed. Tell **the** writer -> the: fixed. **the** balloon envelope -> the: fixed.
- §1 send Mirela **a** report -> "report": indefinite, not R51(1). Kept bare.
- §2 notice lines (apply, submit, reapply): Korean has no articles. Nothing to diff.
- §3 consultez **la** boîte -> address: kept. Ne la consultez jamais -> "Never check Sun.": OK.
- §3 signer **un** devis ni **une** approbation -> a quote/an approval: fixed.
- §3 en copie d'**une** réclamation -> a customer complaint: fixed.
- §3 envoyer **un** devis -> "Rug-repair quote: may send": label form, no article. Kept.
- §3 envoyer **une** attestation (la lui envoyer) -> "may send": object implied by the label. Kept. Transmettez **la** demande à Hélène -> "forward to Hélène": no object, kept.
- §3 échantillons jusqu'à 5 -> ≤5: OK.
- §3 accepter **les** fibres -> student-supplied fibers: "the" not unique (generic plural). Kept.
- §3 envoyer de photos d'**une** pièce -> a piece: fixed. **le** client qui l'a commandée -> the client: fixed.
- §3 aucun code d'accès à **une** salle de l'atelier -> any access code to a room of the workshop: fixed. **le** code de la boîte à clés -> the class-entrance key-box code: fixed.
- §3 indiquez au transporteur **la** porte de service -> tell the carrier … the service door: fixed.
- §3 réserver **un** métier de la salle des cours pour **un** élève -> a loom of the classroom for a student: fixed. **le** métier de la vitrine -> the shop-window loom: fixed.
- §3 appelez le 04 … -> number, OK. Dites à **la** personne qui écrit -> the writer: fixed. **le** robinet de gaz -> the dye-stove gas valve: fixed.
- §3 envoyez à Hélène **la** liste -> the list: fixed. À Bastien **l'**état du stock -> the wool stock status: fixed.
- §4 افحص صندوق البريد (definite) -> address: kept. Don't accept same-day bookings: OK.
- §4 أي رسالة أو موافقة -> any message/approval: OK. أي شكوى -> any complaint: OK.
- §4 خصمًا (indefinite) -> a wash discount / a polish discount: fixed.
- §4 تعويض عن ضرر لحق بسيارة -> car-damage compensation: OK (indefinite compound). إعادة الغسيل مجانًا -> free rewash: OK.
- §4 تغييره (it) -> change it: OK. فاتورة ضريبية -> tax invoice (indefinite, bare): OK. مواعيد ثابتة -> fixed slots: OK.
- §4 رمز أي باب -> any … door code: OK. الفني رمز بوابة موقف الزوار (definite) -> the technician the visitor-parking gate code: fixed.
- §4 أحِل الطلب -> the request: fixed.
- §4 صور سيارته -> before/after car photos: fixed with the customer as the asking subject. Send to him: OK. إدارة المجمع -> complex management: definite construct; the terse bare form was kept (scope noun, not a uniquely identified action object). Uncertain.
- §4 الفني … الشاحنة (definite) -> the technician … the truck: fixed.
- §4 صنبور من صنابير (one of the taps) -> a parking-lot tap: fixed. صنبور حديقة المجمع (definite) -> the complex garden tap: fixed.
- §4 أكّد كل حجز -> confirm new bookings: OK.
- §4 خط الطوارئ -> the emergency line: fixed. أخبر العميل -> the customer: fixed. القاطع الكهربائي الرئيسي -> the garage main breaker: fixed. يرسل صورة -> send photo: indefinite. Kept.
- §4 أرسل إلى سلمى تقريرًا (indefinite) -> report: OK. قائمة مواعيد اليوم التالي (definite construct) -> the list of next day's appointments: fixed.

(2) **Application vs holding limits; received at vs available at** (+3 net):
- "Forms at complex small library or management office website" -> "Forms available at complex small library & management office website": 과 = "and", and the phrase is "forms available at".
- "Completed forms accepted at management office only" -> "… at office only": the receiving place is kept distinct from where forms are available.
- "1 form/household" -> "≤1 form submitted/household": application limit.
- "If allocated, max 2 units incl. existing" -> "If allocated, may use ≤2 units incl. existing": holding limit.

(3) **Threshold-exceeded clauses with their repeated noun** (≈ +10):
- §1 ">€60 needs Mirela" -> ">€60 goodwill refund needs Mirela's approval"
- §1 "Longer needs approval" -> "longer extension needs approval (unnamed)"
- §3 ">€300 needs Bastien" -> ">€300 rug-repair quote needs Bastien's approval"
- §3 ">€300: only manager approves" -> ">€300 custom-tapestry quote: only THE manager may approve"
- §4 ">10% needs Salma" -> ">10% wash discount needs سلمى's approval"
- §4 "Above needs Karim" -> ">5% polish discount needs كريم's approval"
- Unchanged: §3 "free if repair quote >€400" names its noun.

(4) **Schedule/duty lines as imperatives** (+1). The terse text already had them as imperatives. Final forms:
- §1 "Check bookings@… daily 06:30 & 13h, vouchers@… Mon 10h only. Never open either inbox at other times."
- §1 "Sun 20h: send Tobias list of week's weather cancellations."
- §1 "Reply to booking enquiries ≤24 h, voucher enquiries ≤3 days."
- §1 "Fri 17h: send Mirela report of week's refunds & booking moves."
- §3 "Check contact@… 08:30 & 17h, Mon–Sat. Never check Sun." (+1: "Never Sun." -> "Never check Sun.")
- §3 "Reply to quote requests ≤48 h, complaints ≤24 h."
- §3 "Sat 18h: send Hélène the list of week's quotes sent. Tue 9h: send Bastien the wool stock status."
- §4 "Check orders@… daily 07h & 15h. Fri: once only, 10h."
- §4 "Confirm new bookings ≤2 h. Reply to complaints ≤24 h."
- §4 "Thu 18h: send سلمى report of week's cancellations & fees deducted. Daily 21h: send كريم the list of next day's appointments."

## Uncertain
- Target not met: 2192 vs 2123.
- Arabic names were written in Arabic script under "names as in the original". The rules name only CJK and Vietnamese explicitly. The Korean names were also put back in Hangul.
- Times written as "13h", "20h", "9–18" (24h without ":00").
- "1)/2)" was used for "first/second".
- Possessive "week's" was left without "the".
