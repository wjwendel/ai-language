# NOTE-mnc31 — bench-v2-stress run 2, MNC31 encoder (2026-12-14, ET)

## Files opened
- run2-mnc31/dispatch/enc_mnc31.txt (encoder prompt)
- run2-mnc31/MNC31-RULES.md (RULES, read in full)
- run2-mnc31/ENCODER-CHECKLIST-MNC31.md (CHECKLIST)
- ../originals.txt (ORIGINAL)
- (an `ls` of run2-mnc31/ to confirm the output files did not exist yet; no other file opened)

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 2732
- payload_mnc31.txt: 2366
- saved: 366 tokens = 13.4 %

## Threshold inventory (original -> payload)
- §1: "up to 4 small-room hours per customer per day" -> "≤4 small-room hours/customer/day"; "limit of 2 hours per customer per day" -> "≤2 h/customer/day"; "at least 48 hours before" -> "≥48h before start"; "Groups of 8 or more" -> "Any group of ≥8"; "more than 20 guests" -> ">20 guests"; "by 18:00 the day before … 18:00 itself still counts" -> kept in words; "10 minutes" inside the set sentence kept verbatim.
- §2: 4名以上 -> "≥4 people"; 20,000円を超える -> ">¥20,000"; 6月1日から -> "from 1 June (6月1日から)"; 前日の18:00まで -> "by 18:00 the day before (前日の18:00まで)"; 前日までに -> "by the day before (前日までに)"; 30分まで延長 -> "by ≤30 min"; 1回に限り -> "only once".
- §3: antes de las 9:00 -> "before 9:00"; al menos 2 horas -> "≥2 h"; hasta 6 reservas -> "≤6"; al menos 24 horas -> "≥24 h"; más de 3 ausencias -> ">3"; entre las 7:00 y las 9:00 -> "between 7:00 and 9:00"; del 10 al 16 de junio -> "10 to 16 June" (taken out of parentheses).
- §4: do 12 / do 40 osób -> "≤12 / ≤40 people"; co najmniej 10 osób -> "≥10 people"; najpóźniej 3 dni przed -> "≥3 days before the screening"; powyżej 65 lat -> ">65"; po 23:00 -> "starting after 23:00".
- §5: 最多可预约2个 -> "≤2 slots/day"; 最多可以申请2个 -> "≤2 slots"; 不得超过4个 -> "must not hold >4"; 超过8人 -> ">8 people"; 满3个月 -> "≥3 months"; 4月1日之前 -> "before 1 April"; 提前48小时 -> "≥48 h in advance"; 自3月1日起 -> "from 1 March (自3月1日起)"; 提前15分钟 -> "15 min early".
- §6: over £200 -> ">£200"; up to 7 days -> "≤7 days"; over 80 -> ">80"; up to 3 packs per client per month -> "≤3 packs/client/month"; by 17:00 -> "by 17:00".

## Checklist items
Items 1-6
- 1 thresholds: as inventory above; no edit needed after check.
- 2 OR splits: §5 cold storage ("…满3个月的会员，或持有…证的会员") -> two clauses each with "only"; §5 "围裙、厨师帽，以及为4月1日之前注册的会员提供免费刀具套装" -> date qualifier placed only on the knife set; §6 home collection -> two clauses each with "only"; §1 decorations "never confetti or candles" kept both.
- 3 condition actors: §1 "customer cancels a small-room booking"; §2 "Shop changes the date for its own reasons", "only if the shop itself closes business"; §4 "only if the cinema itself cancels"; §5 "if the tenant's own equipment caused the outage"; §6 "client goes ahead with the repair", "when a technician has already inspected the aid".
- 4 who-asks actors as line subject: §1 "Customer wants to add 30 min"; §1 "Someone writes that a guest has been hurt"; §3 "Member wants to change…", "Corporate member's own company asks"; §4 "Client wants to switch from Mała to Duża"; §6 "Client wants to extend their loaner aid".
- 5 open lists: §1 "e.g. balloons or banners"; §5 "e.g. hand blenders, thermometers, etc."; §6 "e.g. a cracked casing or a blocked wax guard".
- 6 modality: §2 おすすめしてください -> "Recommend that customers…"; §5 建议 -> "Recommend that customers…"; §1 "may never sign" kept; §6 "can usually be fixed" kept (not turned into may/must).

Item 7 recipients (line by line)
- §1 "you may give food couriers the side-door code"; "tell the writer …"; "Invoice questions: send → Imogen Hart".
- §2 "offer the customer 10% off next time"; "tell customers the changing-room locker code"; "send the rental statement to that company's accounting staff"; "tell customers to contact 中村".
- §3 "you may send that member's invoices, but only to that company"; "send → Carmen Ruiz".
- §4 "you may give couriers the back-gate code"; "forward → Marta Wójcik"; "you may tell the client"; "you may send it only to the building manager"; "send → accountant Ewa Nowak".
- §5 "open the back door for couriers"; "reveal other tenants' names to customers".
- §6 "send the client the claim form"; "forward any request about battery safety → Priya"; "send the client a photo"; "send Priya the list".

Item 8 yourself / in person / personally
- §1 "call the duty phone … yourself"; "they must stay with the guest themselves" (kept).
- §2 予約者ご本人が直接お受け取り -> "the booking holder must collect it personally".
- §4 "Nie odpowiadaj sam …; przekaż je Marcie Wójcik" -> "Film copyright questions: don't answer yourself; forward → Marta Wójcik; you may tell the client the question was passed on" (one line, not in never:).
- §6 "the only thing you may do yourself is send the client the claim form" (only + yourself kept); "The client must come in person to sign the warranty form".

Item 9 roles/articles
- §1 "Dana Pryce = THE general manager, NOT THE owner"; "Callum Reyes = a weekend supervisor, NOT THE venue manager" (article "a" kept); Callum's restrictions each with own subject.
- §2 "佐藤 = THE store manager, NOT THE owner"; "高橋 = one of the dressing staff, NOT THE dressing chief".
- §3 "Lucía Ferrer = THE sports director, NOT THE manager".
- §4 "Marta Wójcik = THE programme manager, NOT THE owner".
- §5 "王秀英 = THE kitchen supervisor, NOT THE store manager".
- §6 "Priya Shah = THE lead technician, NOT THE clinic manager; Owen Blake = a technician, NOT THE lead technician"; Ellen Ward = THE clinic manager.
- "tell" kept: §2 "Tell customers to send …"; §4 "Couriers: tell them to leave parcels only in the grey box…".

Item 10 permission counts (original permission verbs vs payload may / R33 lines)
- §1: 5 (may confirm, may extend, Callum may sign, guests may bring, may give) vs 5 "may". Prohibitions "nobody may book more", "may never sign" ×2 kept as prohibitions.
- §2: 5 (変更できます, 延長してもかまいません, 教えてもかまいません, 送ってもかまいません, ご利用いただけます) vs 4 R33 + 1 "may" = 5.
- §3: 5 (puede aprobar, puede cambiarla, se puede compartir, se les puede regalar, puede enviar) vs 3 "may" + 2 R33 = 5. "no pueden reservar" -> "cannot book" (prohibition).
- §4: 6 (można przełożyć, możesz dodać/podać/poinformować/wysyłać/zrobić) vs 5 "may" + 1 R33 = 6.
- §5: 6 (都可以预约, 每人…可预约, 可以申请, 可以改期, 你可以打开, 顾客可以携带) vs 4 "may" + 2 R33 = 6.
- §6: 5 "may" verbs (any client may use, may extend, may do yourself, may fulfil, may send) + "can usually be fixed" (treated as R33) vs 5 "may" + 1 R33 = 6. "nobody may sign it" kept as prohibition.

Item 11 must
- §1 "Any group of ≥8 must pay"; "Every confirmation must end with the sentence"; "they must stay with the guest themselves".
- §2 "the booking holder must collect it personally".
- §3 "any change must be made"; "Every confirmation must begin with the sentence".
- §4 "Any group of ≥10 people must pay"; "the client must report any change"; "Every confirmation must include:".
- §5 "each member must not hold >4"; "Any cancellation must be made"; "Couriers must put ingredients…" (third-party duty).
- §6 "The client must come in person"; "Couriers … must hand them to reception; couriers must never leave them"; "Any loaner aid must be returned".

Item 12 limit scope
- §1 "more small-room hours that day: ask Dana Pryce"; "nobody may book more Grand Room hours"; "Private party of >20 guests".
- §2 "Rental total >¥20,000".
- §3 "≤6 private-lesson bookings/day: you may approve yourself"; "every tournament booking" (type named).
- §5 "Per application: it is allowed to apply for ≤2 slots" (apply verb kept); "Group event of >8 people".
- §6 "Any repair costing >£200"; "≤3 packs/client/month" on the fulfil line.

Item 13 folded prohibitions / no parentheses
- §4 "Screening schedule without client names"; §1 "never give out a code for any other door" on the give line; §2 "never tell any other code" on the locker line; §4 "never give any other code"; §5 "never open any other door for couriers". §3 tournament-week dates and §4 phone taken out of parentheses. Parentheses remain only around original-language date words (§2, §5), which are not rules.

Item 14 EXCLUSIVITY (original -> payload)
- §1 "Free parking passes are only for Grand Room bookings" -> "Free parking passes: only for Grand Room bookings".
- §2 1回に限り -> "only once"; 自ら営業を中止した場合に限り -> "only if the shop itself closes business"; プレミアムプランのお客様のみ -> "only Premium-plan customers may use it".
- §3 "solo con un familiar…" -> "but only with a family member…"; "pero solo a esa empresa" -> "but only to that company".
- §4 "tylko wtedy, gdy kino samo odwoła" -> "only if the cinema itself cancels"; "tylko w szarej skrzynce" -> "only in the grey box"; "wyłącznie zarządcy budynku" -> "only to the building manager".
- §5 仅限…会员，或…会员 -> "only members renting continuously for ≥3 months; or only members holding a food-safety manager certificate".
- §6 "reserved for clients over 80 who live alone, or for any client registered as housebound" -> "only clients >80 who live alone; or only any client registered as housebound"; "the only thing you may do yourself" kept; "Release … only if the invoice is paid in full" kept.

Item 15 STANDALONE-DUTY SCOPE
- §1 "Groups of 8 or more must pay" -> "Any group of ≥8 must pay"; "Every confirmation must end" kept.
- §2 変更のご連絡 -> "any change notice".
- §3 "cualquier cambio debe hacerse…" -> "any change must be made ≥24 h in advance" (right after the free-change permission); "las reservas para torneos siempre necesitan" -> "every tournament booking always needs"; "Toda confirmación" -> "Every confirmation".
- §4 "Seanse z własnym filmem klienta wymagają zgody" -> "Any screening with the client's own film"; "Grupy … muszą" -> "Any group of ≥10 people must"; "klient musi jednak zgłosić zmianę" -> "the client must report any change" (right after the move permission); "Każde potwierdzenie" -> "Every confirmation".
- §5 每次预约另收清洁费 -> "each booking: extra cleaning fee"; 取消预约须提前48小时 -> "Any cancellation must be made ≥48 h in advance"; 每位会员 -> "each member".
- §6 "Any client may use"; "Repairs costing over £200" -> "Any repair costing >£200"; "every warranty decision"; "forward any request about battery safety"; "Loaner aids must be returned" -> "Any loaner aid must be returned".

Item 16 SELF-APPROVAL REFLEXIVE (original -> payload)
- §1 "You may confirm … yourself" -> "≤4 small-room hours/customer/day: you may confirm yourself; more small-room hours that day: ask Dana Pryce"; "call the duty phone … yourself" -> "call the duty phone 0161 555 0144 yourself". Count 2 vs 2. ("themselves" on the writer's duty is not on the R32 list; kept verbatim.)
- §2 当店が自ら営業を中止した場合 -> "only if the shop itself closes business"; 予約者ご本人が直接お受け取り -> "the booking holder must collect it personally". Count 2 vs 2 (the 自ら marker belongs to the shop, so it is carried as "itself", not "yourself").
- §3 "Puede aprobar usted mismo hasta 6" -> "≤6 private-lesson bookings/day: you may approve yourself". Count 1 vs 1. ("la propia empresa", not on the list -> "own company", possessor kept.)
- §4 "kino samo odwoła" -> "the cinema itself cancels"; "Nie odpowiadaj sam" -> "don't answer yourself". Count 2 vs 2.
- §5 租户自己的设备 -> "the tenant's own equipment". Count 1 vs 1 (possessive 自己的, carried as "own"; 自有 "own small equipment" is not on the list and is kept as "their own").
- §6 "the only thing you may do yourself" -> same; "You may fulfil … yourself" -> "you may fulfil them yourself". Count 2 vs 2. ("in person", the R26 proxy-excluding marker, is kept as well.)
- Also kept "you" on assistant permissions right after another person's trigger: §1 extend, §3 change, §4 switch, §6 extend.

Item 17 STRICT IMPERSONAL PERMISSION (original -> payload)
- §1: none (every permission names an actor). 0 vs 0.
- §2: 予約は1回に限り別の日に変更できます -> "Booking: it is allowed to change it to another day only once; no actor named"; 着付けの時間は30分まで延長してもかまいません -> "Dressing time: it is allowed to extend it by ≤30 min; no actor named"; お客様に…暗証番号を教えてもかまいません -> "it is allowed to tell customers the changing-room locker code; no actor named"; …経理担当者に送ってもかまいません -> "it is allowed to send the rental statement to that company's accounting staff; no actor named". 4 vs 4.
- §3: "El bono … se puede compartir" -> "it is allowed to share it, but only with …; no actor named"; "A los socios nuevos se les puede regalar" -> "it is allowed to give new members one free court hour; no actor named". 2 vs 2.
- §4: "Rezerwację można przełożyć" -> "it is allowed to move it to another date once; no actor named". 1 vs 1.
- §5: 每次最多可以申请2个时段 -> "it is allowed to apply for ≤2 slots; no actor named"; 预约可以改期一次 -> "it is allowed to reschedule it once; no actor named". 2 vs 2. (每人…可预约 keeps "Each person"; 任何…的人 keeps "Anyone holding…"; 顾客可以 keeps "Customers"; 你可以 keeps "you".)
- §6: "Small faults … can usually be fixed the same day" -> "can usually be fixed the same day; no actor named" (English passive "can be …"; kept "can usually" rather than "may be", because it states what is usually possible, not a permission). 1 vs 1.

## Uncertain
- §6 "can usually be fixed": counted as an R33 actorless line; wording kept "can usually" (not "may be fixed") to avoid turning a typicality statement into a permission.
- Item 16 markers whose actor is not the assistant (§2 自ら = shop, §4 samo = cinema, §5 自己的 = tenant's) carried as "itself" / "own", not "yourself"; the counts match only if those count as markers.
- §2 subjectless 教えてもかまいません / 送ってもかまいません are clearly the assistant's actions by context but were written as R33 lines, as R33 forbids resolving the actor from context.
