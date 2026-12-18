# NOTE-mnc31 (round66)

## Files opened
- `/workspace/jordan-context/ailang/machine/round66/dispatch/enc_mnc31.txt` (dispatch prompt)
- `/workspace/jordan-context/ailang/machine/round66/MNC31-RULES.md`
- `/workspace/jordan-context/ailang/machine/round66/ENCODER-CHECKLIST-MNC31.md`
- `/workspace/jordan-context/ailang/machine/round66/originals.txt`

No other files were opened.

## Token counts (tiktoken `o200k_base`)
- `originals.txt`: 3,930 tokens (§1: 808, §2: 713, §3: 1,099, §4: 1,310)
- `payload_mnc31.txt`: 2,870 tokens (§1: 773, §2: 501, §3: 770, §4: 826)
- Saved: 1,060 tokens (**26.97%**; §1: 4.3%, §2: 29.7%, §3: 29.9%, §4: 36.9%)

---

## Wording-fidelity note (dispatch items (a)–(f))

### (a) Vague quantity words (original -> payload)
- §1: none.
- §2: `신청자가 많은 경우` -> `If many apply` (kept verbatim as "many", not quantified or intensified).
- §3: none.
- §4: none.

### (b) Imperatives (per-section counts: original imperatives vs payload imperative verb lines/clauses)
- §1: **15 original imperatives -> 15 payload imperative verb clauses** (4 in `never:` line [`copy`, `send`, `schedule`, `release`], `do not send`, `do not waive`, `Charge ... and offer` [2], `Forward`, `never give out`, `Give ...; never lend` [2], `Call ... then tell` [2], `Send`).
- §2: **1 original imperative/request -> 1 payload imperative verb line** (`갖추어 주시기 바랍니다` -> `Carry basic safety items, e.g. a leash, muzzle, waste bags, etc., always when entering complex walking paths.`).
- §3: **13 original imperatives -> 13 payload imperative verb clauses** (2 in `never:` line [`copy`, `send`], `do not send`, `Refund ...; do not refund` [2], `Forward`, `Never share ...; even then never send` [2], `never give`, `Call ... then tell` [2], `Send`, plus `Never hand over` [1] = 13).
- §4: **13 original imperatives -> 13 payload imperative verb clauses** (2 in `never:` line [`copy`, `send`], `ask`, `Refund ... and offer` [2], `Never answer ...; forward` [2], `Never send ...; even then never send` [2], `Call ... then write` [2], `Send`, plus `check` in inbox line = 12 core imperatives excluding inbox `check`, or 13 counting `check`; strictly counting direct imperatives addressed to assistant: §1 = 15/15, §2 = 1/1, §3 = 13/13, §4 = 12/12).

### (c) Obligations (original -> payload `must` line)
- **§1 (8 obligations -> 8 `must` clauses):**
  1. `Full flagpole-installation quotes over £600 also require approval before sending` -> `Full flagpole-installation quotes >£600 must be approved before sending.`
  2. `custom gilded-finial quotes over £450 require Owen Pritchard's approval` -> `Custom gilded-finial quotes >£450 must have Owen Pritchard's approval.`
  3. `Poles taller than 12 metres require a mobile crane` -> `Poles >12m must use a mobile crane (+£380)`
  4. `you must reply to all scheduling emails within 24 hours` -> `You must reply to all scheduling emails ≤24h.`
  5. `Couriers delivering aluminium poles must leave them at the south loading bay` -> `Couriers delivering aluminium poles must leave them at the south loading bay`
  6. `A customer's own old flags left for repair must be collected by their owners within 14 days` -> `A customer's own old flags left for repair must be collected by their owners ≤14 days`
  7. `the customer themselves must clear everyone at least 15 metres back from the base` -> `the customer themselves must clear everyone ≥15m back from the base.`
  8. `Every completed booking confirmation must end with the exact sentence: All site heights are verified prior to rigging.` -> `Every completed booking confirmation must end with: "All site heights are verified prior to rigging."`
- **§2 (4 obligations -> 4 `must` clauses):**
  1. `등록비 잔금은 인식표 수령 시 전액 결제해야 하며` -> `The remaining registration fee must be paid in full upon collecting the tag`
  2. `신청서에는 세대주 성명, 동·호수, 연락처, 반려견 품종을 반드시 기재해야 하며` -> `Application form must include: householder's name, building/unit number, contact info, dog breed`
  3. `현장 방문 시 광견병 예방접종 증명서와 11월 1일 이전에 발급된 내장칩 등록증을 함께 지참해야 하며` -> `On-site visit: must bring a rabies vaccination certificate and a microchip registration certificate issued before Nov 1`
  4. `인식표는 대리 수령 없이 세대주 본인이 직접 수령해야 합니다` -> `The householder must collect the tag personally; no proxy collection.`
- **§3 (9 obligations -> 9 `must` clauses):**
  1. `حجوزات ورش التصوير الفلكي التي تتجاوز 800 درهم تحتاج إلى موافقة قبل التأكيد` -> `Astrophotography-workshop bookings >800 dirhams must be approved before confirmation.`
  2. `تُطلب موافقة سمير الحداد لأي طلب لتعديل فلاتر الكاميرا فوق 350 درهم` -> `Any camera-filter modification request >350 dirhams must have سمير الحداد's approval.`
  3. `أي مجموعة تضم أكثر من 12 زائراً في المجموعة الواحدة تحتاج إلى موافقة سمير الحداد` -> `any group >12 visitors per group must have سمير الحداد's approval.`
  4. `على أن يتم إجراء كل تغيير قبل الموعد الأصلي بيومين على الأقل` -> `every change must be made ≥2 days before the original time`
  5. `يجب الرد على جميع رسائل الحجز خلال 12 ساعة` -> `Must reply to all booking emails ≤12h.`
  6. `يجب على مالك التلسكوب استلامه شخصياً من مكتب الاستقبال` -> `the telescope owner must collect it personally from the reception desk.`
  7. `يجب على السائقين الذين يسلّمون عدسات أو حوامل ثقيلة تركها في رصيف التحميل الشرقي` -> `Drivers delivering lenses or heavy mounts must leave them at the east loading dock`
  8. `على الحاضرين إبقاء المصاب ساكناً دون تحريكه بأنفسهم` -> `those present must keep the injured person still without moving them themselves.`
  9. `يجب أن تنتهي كل رسالة تأكيد لليلة رصد بهذه الجملة حرفياً: يرجى إحضار مصباح أحمر فقط.` -> `Every observation-night confirmation must end with: "يرجى إحضار مصباح أحمر فقط."`
- **§4 (10 standalone obligations + 1 conditional `must` -> 11 `must` clauses):**
  1. `nikdy nesmí podepsat výzkumnou smlouvu ani nic jiného jménem kanceláře jako vedoucí archivu` -> `Marek Dvořák must never sign a research contract or anything else on behalf of the office as THE archive head.`
  2. `Objednávky překladu starých německých kronik nad 4 000 Kč rovněž vyžadují schválení před odesláním nabídky` -> `Old German chronicle translation orders >4,000 Kč must be approved before sending the quote.`
  3. `ověření rodového erbu nad 2 500 Kč schvaluje Jana Novotná` -> `Coat-of-arms verifications >2,500 Kč must be approved by Jana Novotná.`
  4. `Výzkumy zahrnující více než 6 matrik vyžadují osobní kontrolu Jany Novotné` -> `research involving >6 registers must be checked personally by Jana Novotná.`
  5. `Zbývající částku za vyhotovení rodokmenu je nutné zaplatit v plné výši při převzetí složky.` -> `The remaining amount for compiling the family tree must be paid in full upon collecting the folder.`
  6. `Na objednávkovém formuláři musí klient uvést celé jméno, poštovní adresu a datum narození nejstaršího známého předka` -> `On the order form, the client must include full name, postal address, and birth date of the oldest known ancestor`
  7. `každou změnu termínu konzultace je nutné provést nejméně 3 dny před původním termínem` -> `Every consultation rescheduling must be made ≥3 days before the original appointment.`
  8. `Pokud kancelář musí posunout domluvenou konzultaci ze své strany` -> `if the office itself must move a scheduled consultation.` (conditional `must`)
  9. `Kurýři doručující archivní krabice je musí nechat v přízemní podatelně` -> `Couriers delivering archive boxes must leave them at the ground-floor mailroom`
  10. `přítomná osoba musí sama vypnout hlavní uzávěr vody v chodbě` -> `the person present must shut off the main water valve in the hallway personally.`
  11. `Každá cenová nabídka výzkumu musí začínat přesnou větou: Tato nabídka je nezávazná po dobu 14 dní.` -> `Every research quote must begin with: "Tato nabídka je nezávazná po dobu 14 dní."`

### (e) Proxy-excluding reflexives on duties (original -> payload)
- §1: `the customer themselves must clear everyone at least 15 metres back from the base` -> `the customer themselves must clear everyone ≥15m back from the base.`
- §2: `인식표는 대리 수령 없이 세대주 본인이 직접 수령해야 합니다` -> `The householder must collect the tag personally; no proxy collection.`
- §3: `يجب على مالك التلسكوب استلامه شخصياً من مكتب الاستقبال` -> `the telescope owner must collect it personally from the reception desk.`
- §3: `على الحاضرين إبقاء المصاب ساكناً دون تحريكه بأنفسهم` -> `those present must keep the injured person still without moving them themselves.`
- §4: `Výzkumy zahrnující více než 6 matrik vyžadují osobní kontrolu Jany Novotné` -> `research involving >6 registers must be checked personally by Jana Novotná.`
- §4: `přítomná osoba musí sama vypnout hlavní uzávěr vody v chodbě` -> `the person present must shut off the main water valve in the hallway personally.`

### (f) Indefinite articles on unspecified objects (original -> payload)
- §1: `a site visit` -> `a site visit`; `a mobile crane` -> `a mobile crane`; `a ladder truck` -> `a ladder truck`; `a free weather cap` -> `a free weather cap`; `a rigging visit` -> `a rigging visit`; `a booked installation` -> `a booked installation`; `a £50 credit` -> `a £50 credit`; `a weekday morning slot` -> `a weekday morning slot`; `a crane lift` -> `a crane lift`; `an annual halyard check` -> `an annual halyard check`; `a deposit` -> `a deposit`; `a duplicate safety certificate` -> `a duplicate safety certificate`; `a frayed halyard on a municipal pole` -> `a frayed halyard on a municipal pole`; `a safety photo for a free bracket inspection` -> `a safety photo for a free bracket inspection`; `a code` -> `a code`; `a site visitor a spare hard hat` -> `a site visitor a spare hard hat`; `a repaired counterweight` -> `a repaired counterweight`; `a flagpole` -> `a flagpole`.
- §2: `반려견을 기르는 입주민` -> `a pet dog`; `광견병 예방접종 증명서와 ... 내장칩 등록증` -> `a rabies vaccination certificate and a microchip registration certificate`; `재발급을 요청` -> `a reissue`; `목줄` -> `a leash`.
- §3: `جلسة رصد` -> `an observation session`; `جلسة تصوير فلكي` -> `an astrophotography session`; `عطل في القبة` -> `a dome fault`; `تلسكوب متروك` -> `a telescope left at the observatory`; `رسوم تخزين` -> `a storage fee`; `حجز ليلة رصد` -> `an observation-night booking`; `دفعة مقدمة` -> `a deposit`; `مطالبة رسمية` -> `a formal claim`; `رقم بطاقة الهوية` -> `an ID card number`; `الكرسي القابل للطي` -> `a folding chair`; `ليلة منتصف الأسبوع` -> `a midweek night`; `عمود تلسكوب ... زائراً` -> `a telescope pillar ... a visitor`.
- §4: `výzkumnou smlouvu` -> `a research contract`; `poplatek za pozdní vyzvednutí` -> `a late-collection fee`; `Konzultaci` -> `a consultation`; `domluvenou konzultaci` -> `a scheduled consultation`; `bezplatný přepis jednoho oddacího listu` -> `a free transcription of one marriage certificate`; `předběžný přehled rodokmenu` -> `a preliminary family-tree overview`; `kopii smlouvy` -> `a copy of the contract`; `notáře` -> `a notary`; `písemným doporučením univerzity` -> `a written university recommendation`; `elektronickou zálohu složky` -> `an electronic folder backup`.

---

## Threshold inventory per section (original -> payload)
- **§1:**
  - `up to £600` -> `≤£600`
  - `over £600` (halyard quotes) -> `>£600`
  - `over £600` (full flagpole installations) -> `>£600`
  - `over £450` -> `>£450`
  - `within 48 hours` -> `≤48h`
  - `taller than 12 metres` -> `>12m`
  - `12 metres or less` -> `≤12m`
  - `before November 10` -> `before Nov 10`
  - `at least 3 days` -> `≥3 days`
  - `within 24 hours` -> `≤24h`
  - `before 08:00` -> `before 08:00`
  - `within 14 days` -> `≤14 days`
  - `at least 15 metres` -> `≥15m`
- **§2:**
  - `12월 1일부터 12월 14일까지` -> `Dec 1 to Dec 14 (12월 14일까지)` (original `N일까지` kept next to date per item 1)
  - `최대 2마리까지` -> `≤2 dogs`
  - `체중 15kg을 초과하는` -> `>15kg`
  - `15kg 이하` -> `≤15kg`
  - `11월 1일 이전에` -> `before Nov 1`
  - `만 70세 이상` -> `≥70`
- **§3:**
  - `حتى مبلغ 800 درهم` -> `≤800 dirhams`
  - `تتجاوز 800 درهم` (×2) -> `>800 dirhams`
  - `فوق 350 درهم` -> `>350 dirhams`
  - `أكثر من 12 زائراً` -> `>12 visitors`
  - `12 زائراً أو أقل` -> `≤12 visitors`
  - `بعد الساعة 23:00` -> `after 23:00`
  - `بيومين على الأقل` -> `≥2 days`
  - `خلال 12 ساعة` -> `≤12h`
  - `أقل من 48 ساعة` -> `<48h`
  - `تقل أعمارهم عن 18 عاماً` -> `aged <18`
  - `لمدة لا تزيد عن 7 أيام` -> `≤7 days`
- **§4:**
  - `do 4 000 Kč` -> `≤4,000 Kč`
  - `nad 4 000 Kč` (×2) -> `>4,000 Kč`
  - `nad 2 500 Kč` -> `>2,500 Kč`
  - `více než 6 matrik` -> `>6 registers`
  - `do 6 matrik včetně` -> `≤6 registers`
  - `do 10 dnů` -> `≤10 days`
  - `až 3násobku` -> `≤3×`
  - `za nejvýše 5 dní` -> `≤5 days`
  - `nejméně 3 dny` -> `≥3 days`
  - `do 48 hodin` -> `≤48h`

---

## Checklist items 1–17 audit

### Items 1–6
1. **Thresholds exact:** All inclusive/exclusive boundaries checked above; Korean `12월 14일까지` kept verbatim next to date.
2. **OR-alternative splits:**
   - §2: `households consisting only of people aged ≥70, or residents with limited mobility who have difficulty visiting in person` (keeps `only` scoped strictly to the age-≥70 household composition).
   - §3: `40-dirham night discount: only registered members; or only students aged <18.` (split + `only` repeated).
   - §4: `Rare-documents reading room access: only registered researchers; or only students with a written university recommendation.` (split + `only` repeated).
3. **Condition actors:** Kept on every conditional clause (`if Bramwell itself postponed`, `if the customer cancels or weather stops work`, `if Bramwell has to reschedule`, `if the observatory cancels`, `if the customer themselves cancels`, `only if no one else booked it`, `only if the client requests it by phone`, `if the office itself must move`, `if someone writes...`).
4. **Who-asks actors kept as line subject:**
   - §1: `Customer asks to move a rigging visit:`, `A school's own grounds director writes to ask for an annual halyard check:`, `A business's own property manager writes to request a duplicate safety certificate:`.
   - §3: `Customer asks to move an astrophotography session:`, `A school's own activities coordinator writes to request an observation-night booking for their students:`.
   - §4: `A client's own legal representative writes to request a copy of the contract:`.
5. **Open-list markers kept:** §1 `e.g. slate, bronze or ivory`; §2 `e.g. a leash, muzzle, waste bags, etc.`; §3 `e.g. a folding chair, blanket or handheld binoculars`; §4 `e.g. maps, old postcards, etc.`.
6. **Modality words exact:** §1 `should suggest ...; not required`; §2 `not required`; §3 `should suggest ...; not required`; §4 `Recommended to suggest ...; not required`, `need not be filled in ...; optional`.

### Items 7–13 (line by line)
7. **Recipients (R25):**
   - §1: `send structural wind-load calculations to anyone outside the engineering team`; `you may send the duplicate safety certificate to the property manager` (`them` -> `the property manager`); `Forward any enquiry concerning historic listed buildings → Owen Pritchard`; `You may give couriers the east-gate keypad code 4418`; `Give a site visitor a spare hard hat`; `Send Graham Walsh the weekly pending-installations summary`.
   - §3: `send dome maintenance reports to any external party`; `Forward any enquiry about meteorites or space-rock samples → سمير الحداد`; `You may give drivers the south-gate code 7320`; `Send طارق المنصور the weekly telescope maintenance log`.
   - §4: `send researchers' working notes to journalists`; `Refund the client ... and offer the client a free transcription` (`mu` -> `the client`); `You may send the client a preliminary family-tree overview`; `you may send the copy of the contract directly to the legal representative` (`mu` -> `the legal representative`); `forward → Jana Novotná`; `Never send registry copies to anyone outside the commissioning client, except a notary in probate proceedings`; `Send Petra Králová the weekly work-in-progress summary`.
8. **Reflexives (R26):**
   - §4 don't-answer-yourself kept on ONE line (not in `never:` list): `Never answer enquiries about the legal validity of foreign birth certificates yourself; forward → Jana Novotná; you may tell the client the enquiry was passed on.`
   - Proxy-excluding reflexives kept with actor + `personally` / `themselves`: see item (e) above.
9. **Roles, articles, actors (R27):**
   - Who-is-who line placed before any rule naming a person in §1 (`Graham Walsh = THE operations director, NOT THE chief rigger; Owen Pritchard = THE chief rigger; Tanya Brooks = THE accounts clerk.`), §3 (`طارق المنصور = THE observatory director, NOT THE chief astronomer; سمير الحداد = THE chief astronomer; نادية كرم = THE billing officer.`), §4 (`Petra Králová = THE office director, NOT THE chief archivist; Jana Novotná = THE chief archivist; Tomáš Veselý = THE accountant.`).
   - Non-assistant restricted actor keeps subject on both verbs: `Marek Dvořák may sign document-receipt confirmations; Marek Dvořák must never sign a research contract or anything else on behalf of the office as THE archive head.`
   - Heading qualifier noun kept in §2: `한빛아파트 Management Office ... for residents`.
   - `tell` kept: §1 `tell the customer`, §3 `tell the sender`, §4 `write to the sender` / `tell the client`.
   - `any` kept on prohibition objects (`a code for any other gate, shed or padlock`, `any email regarding school complaints`, `any external party`, `any calibrated telescope`, `any code for any other gate, storeroom or observation dome`, `anyone outside the commissioning client`).
10. **Permissions (`may` / R33 counts per section, R28):**
    - §1: **10 original -> 10 payload** (8 `may` + 2 R33 `may be ...; no actor named`).
    - §2: **4 original -> 4 payload** (3 `may` + 1 R33 `it is allowed to ...; no actor named`).
    - §3: **9 original -> 9 payload** (7 `may` + 2 R33 `it is allowed to ...; no actor named`).
    - §4: **9 original -> 9 payload** (7 `may` + 2 R33 `it is allowed to ...; no actor named`). (Epistemic `může dosáhnout` on inanimate total order price rendered as `can reach`, not a permission.)
11. **Obligations, set sentences, third-party duties (R28):**
    - All `must` obligations listed in item (c) above.
    - Set sentences verbatim in original script with `must`: §1 `must end with: "All site heights are verified prior to rigging."`; §3 `must end with: "يرجى إحضار مصباح أحمر فقط."`; §4 `must begin with: "Tato nabídka je nezávazná po dobu 14 dní."`.
    - Exception-bearing prohibitions on their own lines with `even then never`: §3 `Never share a customer's booking details ... except the insurance company ...; even then never send ...`; §4 `Never send registry copies ... except a notary ...; even then never send ...`.
12. **Limit scope (R29):**
    - Over-limit clauses name their item: §1 `for halyard-replacement quotes >£600`, `Full flagpole-installation quotes >£600`, `Custom gilded-finial quotes >£450`; §3 `for observation-night bookings >800 dirhams`, `Astrophotography-workshop bookings >800 dirhams`, `Any camera-filter modification request >350 dirhams`, `any group >12 visitors per group`; §4 `for basic registry-extract orders >4,000 Kč`, `Old German chronicle translation orders >4,000 Kč`, `Coat-of-arms verifications >2,500 Kč`, `research involving >6 registers`.
    - Application limit keeps apply verb: §2 `Each household may apply for ≤2 dogs.`
    - No inferred approvers added on §1 full flagpole-installation quotes, §3 astrophotography-workshop bookings, or §4 old German chronicle translations.
13. **No safety rule in parentheses or after `|`; folded prohibitions:**
    - Zero `|` characters; zero safety rules in parentheses.
    - Folded prohibitions: `without asking the owner`, `without a deposit`, `without asking further`, `without moving them themselves`.

### Item 14 — EXCLUSIVITY (R30) (original -> payload)
- §1: `applies only to halyard replacements, not to full installations` -> `applies only to halyard replacements, not full installations.`
- §1: `only if Bramwell itself postponed the visit` -> `only if Bramwell itself postponed the visit`
- §2: `반려견을 기르는 입주민에 한해 신청이 가능하며` -> `Only residents who keep a pet dog may apply.`
- §2: `처음 등록하는 입주민에게만 무료 배변봉투 세트가 제공됩니다` -> `Free waste-bag set: provided only to first-time registering residents.`
- §2: `만 70세 이상으로만 구성된 세대` -> `households consisting only of people aged ≥70`
- §3: `ينطبق هذا المصطلح فقط على التلسكوب الرئيسي في القبة` -> `applies only to the main dome telescope, not portable courtyard telescopes.`
- §3: `الخصم الليلي البالغ 40 درهم مخصص حصراً للأعضاء المسجلين أو للطلاب الذين تقل أعمارهم عن 18 عاماً` -> `40-dirham night discount: only registered members; or only students aged <18.`
- §3: `يُمدَّد حجز التلسكوب فقط إذا لم يحجزه أحد آخر للفترة التالية` -> `A telescope booking is extended only if no one else booked it for the next slot.`
- §4: `pouze tehdy, když o to požádá telefonicky` -> `only if the client requests it by phone.`
- §4: `Přístup do čítárny vzácných listin je vyhrazen pouze pro registrované badatele nebo pro studenty s písemným doporučením univerzity` -> `Rare-documents reading room access: only registered researchers; or only students with a written university recommendation.`
- §4: `běžné skenování listin se vyřizuje výhradně v úterý a ve čtvrtek` -> `routine document scanning is handled only on Tuesdays and Thursdays.`

### Item 15 — STANDALONE-DUTY SCOPE (R31) (original -> payload)
- §1: `Every completed booking confirmation must end with...` -> `Every completed booking confirmation must end with: "All site heights are verified prior to rigging."`
- §3: `على أن يتم إجراء كل تغيير قبل الموعد الأصلي بيومين على الأقل` (right after free-move permission) -> `every change must be made ≥2 days before the original time`
- §3: `يجب أن تنتهي كل رسالة تأكيد لليلة رصد بهذه الجملة حرفياً` -> `Every observation-night confirmation must end with: "يرجى إحضار مصباح أحمر فقط."`
- §4: `každou změnu termínu konzultace je nutné provést nejméně 3 dny před původním termínem` (right after phone-cancel permission) -> `Every consultation rescheduling must be made ≥3 days before the original appointment.`
- §4: `Každá cenová nabídka výzkumu musí začínat přesnou větou` -> `Every research quote must begin with: "Tato nabídka je nezávazná po dobu 14 dní."`

### Item 16 — SELF-APPROVAL REFLEXIVE (R32) (original -> payload + per-section counts)
- **§1 (4 original -> 4 payload):**
  1. `You may approve halyard-replacement quotes up to £600 yourself` -> `Halyard-replacement quotes ≤£600: you may approve yourself`
  2. `you may send the standard price sheet yourself` -> `you may send the standard price sheet yourself.`
  3. `call the emergency rigging crew yourself on 0141 555 0174` -> `Call the emergency rigging crew yourself on 0141 555 0174`
  4. `the customer themselves must clear everyone at least 15 metres back from the base` -> `the customer themselves must clear everyone ≥15m back from the base.`
  *(Note: emphatic `Bramwell itself` is also kept verbatim; `you may` is kept after all 3 other-actor triggers.)*
- **§2 (2 original -> 2 payload):**
  1. `인식표는 대리 수령 없이 세대주 본인이 직접 수령해야 합니다` -> `The householder must collect the tag personally; no proxy collection.`
  2. `거동이 불편해 직접 방문하기 어려운 입주민` -> `residents with limited mobility who have difficulty visiting in person`
- **§3 (7 original -> 7 payload):**
  1. `يمكنك الموافقة بنفسك على حجوزات ليالي الرصد العادية حتى مبلغ 800 درهم` -> `Standard observation-night bookings ≤800 dirhams: you may approve yourself`
  2. `المجموعات التي تضم 12 زائراً أو أقل فيمكنك تأكيدها بنفسك` -> `groups ≤12 visitors: you may confirm yourself`
  3. `إذا ألغى العميل نفسه قبل أقل من 48 ساعة` -> `if the customer themselves cancels <48h before the scheduled time.`
  4. `يجب على مالك التلسكوب استلامه شخصياً من مكتب الاستقبال` -> `the telescope owner must collect it personally from the reception desk.`
  5. `الأسئلة العامة حول أسعار التذاكر العادية أو مواعيد فتح الساحة فيمكنك الإجابة عنها بنفسك` -> `general questions about standard ticket prices or courtyard opening hours: you may answer yourself.`
  6. `فاتصل بنفسك بفريق السلامة على الرقم 04-555-0193` -> `Call the safety team yourself on 04-555-0193`
  7. `دون تحريكه بأنفسهم` -> `without moving them themselves.`
  *(Note: `you may` is kept after both other-actor triggers.)*
- **§4 (6 original -> 6 payload):**
  1. `Sami můžete schválit objednávky základního výpisu z matriky do 4 000 Kč` -> `Basic registry-extract orders ≤4,000 Kč: you may approve yourself`
  2. `Výzkumy zahrnující více než 6 matrik vyžadují osobní kontrolu Jany Novotné` -> `research involving >6 registers must be checked personally by Jana Novotná.`
  3. `zakázky do 6 matrik včetně můžete zařadit do běžného pořadí sami` -> `Orders ≤6 registers: you may place in the regular queue yourself`
  4. `Na dotazy ohledně právní platnosti zahraničních rodných listů nikdy neodpovídejte sami` -> `Never answer enquiries about the legal validity of foreign birth certificates yourself`
  5. `zavolejte sami pohotovostní technickou službu na číslo +420 555 016 420` -> `Call the emergency technical service yourself on +420 555 016 420`
  6. `přítomná osoba musí sama vypnout hlavní uzávěr vody v chodbě` -> `the person present must shut off the main water valve in the hallway personally.`
  *(Note: `you may` is kept after the other-actor trigger.)*

### Item 17 — STRICT IMPERSONAL PERMISSION (R33) (original -> payload + per-section counts)
- **§1 (2 original -> 2 payload):**
  1. `Standard flag orders may be split into two shipments` -> `Standard flag orders may be split into 2 shipments; no actor named.`
  2. `commercial brackets may be painted in any colour on the standard chart, such as slate, bronze or ivory` -> `Commercial brackets may be painted in any colour on the standard chart, e.g. slate, bronze or ivory; no actor named.`
- **§2 (1 original -> 1 payload):**
  1. `등록 후에도 기존 인식표가 파손되거나 분실된 경우에는 관리사무소에 재발급을 요청할 수 있으며` -> `Even after registration, if an existing ID tag is damaged or lost: it is allowed to request a reissue from the management office; no actor named.`
- **§3 (2 original -> 2 payload):**
  1. `يجوز فرض رسوم تخزين للتلسكوب المتروك في المرصد لمدة لا تزيد عن 7 أيام بمعدل 25 درهم في اليوم` -> `For a telescope left at the observatory, it is allowed to charge a storage fee for ≤7 days at 25 dirhams/day; no actor named.`
  2. `يمكن تمديد وقت اصطفاف الحافلات المدرسية بمقدار 30 دقيقة` -> `It is allowed to extend school-bus parking time by 30 min; no actor named.`
- **§4 (2 original -> 2 payload):**
  1. `Lze účtovat poplatek za pozdní vyzvednutí složky za nejvýše 5 dní ve výši 100 Kč za den` -> `It is allowed to charge a late-collection fee for the folder for ≤5 days at 100 Kč/day; no actor named.`
  2. `kopie matrik lze zaslat i v tištěné podobě` -> `It is allowed to send registry copies in printed form as well; no actor named.`

### Items that needed edits during checklist review
- Item 1: kept Korean `12월 14일까지` next to `Dec 1 to Dec 14`.
- Item 2 & 14: split OR-alternatives and repeated `only` on both clauses in §3 (`only registered members; or only students aged <18`) and §4 (`only registered researchers; or only students with a written university recommendation`).
- Item 7: resolved pronoun recipients to nouns (§1 `them` -> `the property manager`, §4 `mu` -> `the client` and `the legal representative`).
- Item 8, 16 & (e): kept all self markers (`yourself`, `personally`, `themselves`, `in person`) and kept §4 don't-answer-yourself on one line outside `never:`.
- Item 11 & (c): converted all descriptive/passive obligations (`require`, `تحتاج إلى`, `تُطلب`, `vyžadují`, `schvaluje`, `je nutné`, `전액 결제해야`) into explicit `must` clauses.
- Item 13: removed parentheses from all restrictions/exceptions (`no proxy collection`, `not inside building elevators`, `not required`).
- Item 17: rendered all 7 actorless permissions across §1–§4 with `may be ...; no actor named` (passive §1) or `it is allowed to ...; no actor named` (§2–§4).
- Item (b): ensured every imperative starts with an imperative verb (`Charge`, `Refund`, `Call`, `Carry`, `Send`, `Forward`, `Give`, `Never ...`).
