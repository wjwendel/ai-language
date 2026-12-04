# NOTE — MNC29 encoder, round58

## Files opened
- dispatch/enc_mnc29.txt (the dispatch), MNC29-RULES.md, ENCODER-CHECKLIST-MNC29.md, originals.txt. Nothing else was opened (no questions.json, no *_sealed folder, no other rounds' files). Wrote payload_mnc29.txt and this note.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3104; payload_mnc29.txt: 2405; saved 22.5 %.
- Per section (orig -> payload): §1 767->711; §2 456->403; §3 847->622; §4 1034->669.

## Threshold inventory (original wording -> payload form)
§1
- check at 8:00, 12:30 and 17:00 -> "check at 8:00, 12:30, 17:00 daily"
- up to 6 lane bookings per day -> "≤6 lane bookings/day: may confirm"; for more lane bookings that day -> "more lane bookings that day: ask Dana"
- up to 3 group lessons per week; any further group lesson that week -> "≤3 group lessons/week"; "any further group lesson that week needs approval"
- Saturdays up to 8 lane bookings -> "may confirm ≤8 lane bookings"
- repair quotes up to $120 -> "≤$120"; bow-fitting quotes over $120 -> ">$120"
- more than 10 people -> ">10 people"
- aged 12 or older -> "≥12"; Level 2 safety card (split clause)
- second move costs $15 -> "a 2nd move of that lane booking costs $15"
- 30 minutes / 60 minutes -> "30 min" / "60 min"
- at least 48 hours before -> "≥48h before start"
- at least 5 days before the party; $20 -> "≥5 days before the party"; "$20"
- competition week (March 9 to March 15) -> "competition week, March 9 to March 15"
- Friday at 16:00 -> "Every Friday 16:00"; within 24 hours / 48 hours -> "within 24h" / "within 48h"
§2
- 12月19日9:00至16:00 -> "Dec 19, 9:00-16:00"
- 2015年以前购买 -> "bought before 2015"
- 200元 / 150元 per unit -> "200元/fridge, 150元/washing machine"
- 10%，每台最多抵扣300元 -> "10% of the new unit's list price, ≤300元/unit"
- 12月1日起 -> "from Dec 1"; 截止12月15日17:00 -> "deadline Dec 15 17:00"
- 每户最多可申请3台 -> "Each household may apply for ≤3 units"; 申请3台并不保证 -> "applying for 3 does not guarantee 3 subsidies"
- 70岁以上（含70岁） -> "aged ≥70"
- 重量超过60公斤 -> ">60kg"; 提前3天 -> "3 days ahead"; 每台30元 -> "30元/unit"
- 报名不足20户 -> "<20 households registered"
- 每天8:30至17:30 -> "daily 8:30-17:30"
§3
- 9:00 y 15:00, de lunes a sábado -> "9:00 and 15:00, Mon-Sat"
- hasta 4 ajustes a domicilio por día; más ese día -> "≤4 home fits/day"; "more home fits that day: ask Lucía"
- hasta 8 por día (studio), por encima -> "≤8 studio fits/day"; ">8 studio fits/day need Andrés's approval"
- descuentos superiores al 10 % -> ">10 %"
- segundo cambio 12 € -> "a 2nd change of that appointment costs 12 €"
- mayores de 70 años; 15 % -> "aged >70"; "15 % off"
- antes del 1 de febrero -> "before Feb 1"
- señal de 30 € -> "30 € deposit"
- al menos 48 horas -> "≥48h ahead"
- 10 % de descuento -> "10 % off"
- del 4 al 10 de mayo -> "May 4 to 10"
- lunes a las 10:00 -> "Every Monday 10:00"; 24 horas -> "24h"
- hasta 150 € / más de 150 € (parts, custom wheels) -> "≤150 €" / ">150 €" (each with its item)
§4
- 9:00 / 18:00 -> same; ₹5000 तक / से अधिक -> "≤₹5000" / ">₹5000"; ₹8000 तक / से अधिक -> "≤₹8000" / ">₹8000"
- जुलाई से सितंबर; 6 विज़िट तक -> "July to September"; "≤6 home-rooftop visits/day"
- 50 से अधिक गमले -> ">50 pots"; कम से कम 20 गमले -> "≥20 pots"
- दूसरी बार ₹150 -> "a 2nd change of that visit date costs ₹150"
- कम से कम 5 दिन पहले; ₹200 -> "≥5 days ahead"; "fee ₹200"
- 24 घंटे से कम पहले; ₹1200 का 25% -> "<24h before"; "25% of the ₹1200 visit fee"
- ₹500 अग्रिम -> "₹500 advance"
- 2 मार्च से 8 मार्च -> "March 2 to March 8"
- बुधवार 17:00; 24 / 48 घंटे -> "Every Wednesday 17:00"; "24h" / "48h"

## Checklist items 1-6
1. Thresholds: all inventoried above; inclusive/exclusive verified (以上（含70岁）->≥, 超过->>, 不足->< , al menos->≥, mayores de->>, से अधिक->>, कम से कम->≥, से कम-><). No unstated-inclusivity "until" forms present. No edits needed after check.
2. OR-alternative splits: §1 juniors "aged 12 or older, or any junior with Level 2 card" -> two sentences; §2 free pickup "≥70 solitary elderly, or any resident unable to carry" -> two "may book" clauses. (§3/§4 none.)
3. Condition actors: §1 "Customer cancels", "range itself cancels", "We must close"; §2 n/a; §3 "studio itself cancels", "Client cancels a studio fit", "client cancels them", "We must cancel", "client attaches the invoice"; §4 "हरी छत itself cancels", "Client cancels a visit", "contract holder personally requests".
4. Who-asks actors as subject: §1 "Customer wants to move…", "Junior member's own parent asks…"; §3 "Client wants to change…", "Client's own company requests…", "Cycling club requests…"; §4 "Client wants to change…", "Building manager asks…". §1 Oakridge secretary line has no asker in original (kept as plain permission, no asker added).
5. Open lists kept: §2 "e.g. 电饭煲, 电风扇, 微波炉 etc."; §4 "e.g. tulsi, mint, coriander etc.".
6. Modality: "should" kept (§1 backup date, §3 second date); "only" kept (§1 head range officer close, lesson refund, north gate; §2 forms only at 居委会, only fully-paid households, subsidy only to householders; §3 Marta discounts, deposit refund, warranty "may only"; §4 advance refund, contract cancel, green chest, Harish waiver); "must" kept everywhere present.

## Items 7-13 line by line
7. Recipients (R25): §1 "may send that parent the record"; "May send the club secretary of the Oakridge Bowmen the monthly lane schedule…"; "May give booked customers the car-park gate code"; "First-time visitors may be given…"; "send Dana a summary"; "forward → Rosa"; repair-quote line: original names no recipient, none added. §2 n/a. §3 "may send that company the invoice" (pronoun "-sela"->company); "may send the club…"; "New clients may be offered…"; "May give clients with an appointment…"; "propose to client"; "refund client the full amount" ("devuélvale"->client); "forward → Raúl/Tomás"; "may only send client the warranty form"; "send Marta a report"; parts-quote line: no recipient in original. §4 "may send building manager the … schedule" ("उन्हें"->building manager); "New clients may be given…"; "May give booked clients the … code"; "forward it yourself → विक्रम"; "forward → हरीश"; "send सुनीता a report"; planting-estimate line: no recipient in original.
8. Reflexives (R26): don't-answer-yourself lines (one line each, not in a never-list): §1 "Children's draw-weight questions: don't answer yourself; forward → Rosa; may still tell customer…"; §3 "Injury or pain questions: don't answer yourself; forward → Tomás; …"; §4 "Pesticide health questions: don't answer yourself; forward → हरीश; …". Proxy-excluding: §2 "householder must come personally with ID card and sign; family members cannot collect on householder's behalf"; §4 "only if contract holder personally requests it in writing; their family member or neighbour cannot request it on their behalf". Only-yourself: §3 "Warranty claims: yourself: may only send client the warranty form, when client attaches the invoice; everything else warranty-related → Marta". Other "yourself" kept on duties: §1/§3/§4 "call … yourself"; §4 "forward it yourself → विक्रम; do not ask client to write to विक्रम"; "themselves"/"himself" kept with explicit subject "customer/client" on the emergency duty lines.
9. Roles/articles: who-is-who line right after the "You =" line in §1, §3, §4: "THE owner", "THE range manager, NOT THE owner", "THE head range officer", "a range officer, NOT THE head range officer"; §3 "THE studio physiotherapist, NOT THE owner", "a technician, NOT THE head technician", "THE head technician", "THE route coordinator"; §4 "THE head of operations, NOT THE owner", "THE head gardener", "a gardener, NOT THE head gardener". "the" on unique objects: "the record", "the monthly lane schedule", "the car-park gate code", "the locked cage", "the north gate", "the invoice", "the warranty form", "the studio car-park code", "the green chest", "the rooftop service-lift code", "the rooftop main valve". "any" on prohibition objects: "any storage locker", "any code for any van", "any code for any store-room". Possessors: "Junior member's own parent", "Client's own company", "their owners must collect". Qualifier from heading: §2 "幸福里小区", "Residents of this 小区". No "tell <role> to" line needed changing (§1 "May tell couriers to use the north gate" keeps "tell").
10. may counts (original permission verbs -> payload "may" on matching lines): §1 17 -> 19 (+1 juniors OR split, +1 Liam "may never approve … or sign" split into two lines); §2 7 distinct permissions (也可以交回, 可在…领取, 还可抵扣, 可申请, 可领取, 均可参加, 可以免费预约) -> 8 (+1 pickup OR split; edit made: "may also deduct", "may be collected" added so 可抵扣/可在…领取 were not left as bare imperative/description); §3 13 -> 13; §4 15 -> 14 "may" + 1 "cannot" (family/neighbour cannot request, a third-party prohibition). Imperatives kept imperative: "ask Dana/Lucía/सुनीता", "refund it in full", "Refund a lesson fee only if", "charge nothing, offer…", "refund client the full amount", "Cancel an annual contract only if", "charge cancellation fee…", "Reply…", "send…".
11. Obligations: "must include:" §2 form; set sentences: §1 "must end with the sentence", "must begin with the sentence"; §3 "must begin…", "must end…"; §4 "must end with the sentence"; third-party duties: §1 "Couriers delivering arrow shipments must leave them in the locked cage…", "customer must keep everyone off the shooting line themselves"; §2 "householder must come personally", "other residents must book pickup 3 days ahead"; §3 "their owners must collect them", "client himself must keep the cyclist lying down"; §4 "Seed and compost couriers must leave packets only in the green chest…", "client must shut the rooftop main valve themselves"; "must be made" kept on §1 party changes and §4 pesticide-date changes; "complaints must be answered" §1; "must forward → Raúl" §3. Prohibitions keep verbs: "Never confirm a booking on a Monday, except school groups; even then never confirm one during…"; "Never confirm an appointment on Sunday, except…; even then never confirm…"; "Never book pesticide spraying on a Sunday, except school rooftops; even then never…"; "Never give out/give … code"; "Never copy …".
12. Limit scope: over-limit clauses with item: "more lane bookings that day", "any further group lesson that week", "bow-fitting quotes >$120", "more home fits that day", ">8 studio fits/day", "parts quotes >150 €", "custom-wheel quotes >150 €", "repair estimates >₹5000", "planting estimates >₹8000", "2nd move of that lane booking", "2nd change of that appointment", "2nd change of that visit date". Application limit with apply verb: §2 "Each household may apply for ≤3 units". One-type limits: Saturday allowance "does not apply to group lessons"; monsoon allowance names "home-rooftop visits" and excludes "commercial rooftops". Triggers name object: "cancels a lane booking", "cancels a studio fit", "cancels a visit".
13. No safety rule in parentheses or after "|" (parentheses removed: competition/exam/tour weeks, 2号楼1层, phone hours, monsoon months). Folded prohibitions: "…monthly lane schedule without member names"; "…month's visit schedule without client names"; "…maintenance schedule without client names"; "this Saturday allowance does not apply to group lessons"; "that refund does not apply to lessons/home fits".

## Items that required edits
- 10 (§2): "also deduct" -> "may also deduct"; "collect at 物业服务中心" -> "may be collected at 物业服务中心".
- 2 (§1, §2): OR splits written in draft (juniors; free pickup).
- 13: parenthetical dates/locations moved out of parentheses.
- Others checked; no further edits.

## Uncertain
- §1 "any further group lesson that week needs approval": approver unnamed in original, none added (R23).
- §2 "提前3天" rendered "3 days ahead" (not "≥3 days"), as inclusivity is not stated.
- §3 "May 4 to 10" contains the word "May" (month) — not a permission.
- §2 encoded in English with Chinese place/person names kept in original script.
