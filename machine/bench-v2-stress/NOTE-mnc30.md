# NOTE — MNC30 encoder, bench-v2-stress

## Files opened
- dispatch/enc_mnc30.txt (the dispatch instructions)
- MNC30-RULES.md
- ENCODER-CHECKLIST-MNC30.md
- originals.txt
No other file was opened (no questions.json, no sealed folders, no other rounds' files).

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 2732
- payload_mnc30.txt: 2139
- Saved: 593 tokens = 21.7%

## Threshold inventory (original -> payload)
§1: "up to 4 small-room hours per customer per day" -> "≤4 small-room hours/customer/day"; "for more small-room hours that day" -> "more small-room hours that day"; "limit of 2 hours per customer per day" -> "≤2 h/customer/day"; "at least 48 hours before" -> "≥48 h before"; "Groups of 8 or more" -> "Groups of ≥8"; "more than 20 guests" -> ">20 guests"; "by 18:00 the day before … 18:00 itself still counts" -> "by 18:00 the day before … 18:00 itself still counts"; "add 30 minutes" -> "add 30 min".
§2: "毎朝9:00までに" -> "every morning by 9:00"; "4名以上" -> "≥4 people"; "6月1日から" -> "from June 1"; "20,000円を超える" -> ">20,000円"; "1回に限り" -> "only once"; "前日の18:00まで" -> "by 18:00 the day before"; "前日まで" -> "by the day before"; "30分まで" -> "≤30 min".
§3: "antes de las 9:00" -> "before 9:00"; "al menos 2 horas" -> "≥2 h"; "hasta 6 reservas … al día" -> "≤6 private-lesson bookings/day"; "al menos 24 horas de antelación" -> "≥24 h in advance"; "más de 3 ausencias" -> ">3 no-shows"; "entre las 7:00 y las 9:00" -> "between 7:00 and 9:00"; "del 10 al 16 de junio" -> "10–16 June".
§4: "mieści do 12 / do 40 osób" -> "≤12 / ≤40 people"; "co najmniej 10 osób" -> "≥10 people"; "najpóźniej 3 dni przed" -> "at the latest 3 days before"; "powyżej 65 lat" -> ">65"; "po 23:00" -> "after 23:00"; "jeden darmowy popcorn na osobę / jeden napój na całą rezerwację" -> "1 free popcorn/person + 1 free drink for the whole booking".
§5: "最多可预约2个时段" -> "may book ≤2 slots/day"; "最多可以申请2个时段" -> "may apply for ≤2 slots" (per application); "不得超过4个" -> "must never hold >4"; "超过8人" -> ">8 people"; "满3个月" -> "≥3 months"; "4月1日之前" -> "before April 1"; "3月1日起" -> "from March 1"; "提前48小时" -> "≥48 h in advance"; "提前15分钟" -> "15 min early".
§6: "over £200" -> ">£200"; "up to 7 days" -> "≤7 days"; "over 80" -> ">80"; "up to 3 packs per client per month" -> "≤3 packs/client/month"; "by 17:00" -> "by 17:00"; "1st of each month at 08:00" -> "1st of each month, 08:00".

## Checklist items 1-6
1. Thresholds: all inclusive/exclusive forms kept (inventory above). No undated "until" forms on dates/ages needed original words; "by"/"before"/"at the latest" kept as words.
2. OR-alternative splits: §5 cold storage (two member groups, each its own clause with its own "only"); §6 home collection (">80 who live alone" vs "any client registered as housebound", split, "only" repeated); §5 knife set kept as its own item so "registered before April 1" scopes only over the knife set.
3. Condition actors: §2 "only if the shop itself stopped operating"; §4 "only if the cinema itself cancels"; §6 "if client goes ahead"; §5 "outage caused by tenant's own equipment"; §1 "Customer cancels".
4. Who-asks actors as line subject: §1 "Customer wants to add 30 min"; §3 "Member wants to change", "Corporate member's own company asks"; §4 "Client wants to switch hall"; §6 "Client wants to extend", "Client requests spare batteries"; §1 "Someone writes a guest is hurt".
5. Open lists kept: §1 "e.g. balloons, banners"; §5 "e.g. hand blender, thermometer, etc."; §6 "Small faults, e.g. …".
6. Modality words: recommendations kept as "Recommend" (§2 height, §5 arrive early); §6 "can usually be fixed" kept; "should"-free original duties kept as must/imperative.

## Items 7-13 (line by line)
7. Recipients: §1 "give customer a new voucher"; "give food couriers the side-door code"; "send → Imogen Hart". §2 "tell customer the … locker code"; "send rental statement to that company's accounting staff". §3 "give new members 1 free court hour"; "send that member's invoices, only to that company"; "send → Carmen Ruiz". §4 "give couriers the back-gate code"; "forward → Marta Wójcik"; "tell client"; "send it only to the building manager"; "direct → accountant Ewa Nowak". §5 "open the back door for couriers". §6 "send client the claim form"; "forward any battery-safety request → Priya"; "send client a photo"; "send Priya the list".
8. Reflexives: §4 "Film copyright questions: don't answer yourself; forward → Marta Wójcik; may tell client …" (one line, not in never-list). §2 "booking holder must collect it personally, in person". §6 "Client must come in person to sign … nobody may sign it for client"; "Warranty claims, yourself: may only send client the claim form" (only + yourself kept). §1 "call duty phone … yourself"; "writer must stay with the guest personally".
9. Roles/articles: who-is-who line second line of every section (after the assistant identity line, before any rule naming a person). Articles kept: §1 "a weekend supervisor", §2 "one of the dressing staff", §6 "a technician". "the" on unique objects (the side-door code, the back-gate code, the back door, the grey box, the blue fridge, the claim form, the warranty form); "any" on prohibition objects (any other door, any other code). Approvers not added/merged.
10. Permission counts (original -> payload "may"): §1 6 (may confirm, nobody may book, may extend, may sign, may bring, may give) -> 6. §2 4 (変更できます, 延長してもかまいません, 教えてもかまいません, 送ってもかまいません) -> 4. §3 6 (puede aprobar, puede cambiarla, se puede compartir, se les puede regalar, no pueden reservar, puede enviar) -> 6 incl. "may not book". §4 6 (można przełożyć, możesz dodać, możesz podać, możesz poinformować, możesz wysyłać, możesz to zrobić) -> 6. §5 6 (都可以预约, 最多可预约, 可以申请, 可以改期, 可以…打开, 可以携带) -> 6. §6 6 (may use, may extend, may do yourself, nobody may sign, may fulfil, may send) -> 6. No imperative/must became may.
11. Obligations: "must" kept on §1 "Groups of ≥8 must pay", "Every confirmation must end: …", "writer must stay"; §3 "any change must be made", "must start: «…»"; §4 "Groups ≥10 must pay", "client must report", "must include:"; §5 "Any cancellation must be made", "Couriers must put", "must be approved", "must never hold >4"; §6 "Couriers … must hand … must never leave", "Client must come in person", "Any loaner aid must be returned". Third-party duties keep their subject (couriers, client, writer, Callum). Prohibitions keep verbs ("never confirm …; even then never confirm …", "never promise …; even then never promise one …").
12. Limit scope: §1 "more small-room hours that day: ask Dana Pryce", "nobody may book more Grand Room hours"; §5 "Per application, may apply for ≤2 slots" (apply verb), "Each person may book ≤2 slots/day"; §6 "may fulfil, ≤3 packs/client/month". §1 trigger names object ("cancels a small-room booking").
13. No safety rule in parentheses or after "|"; folded prohibitions: §4 "Screening schedule without client names"; §1 "never confetti or candles" stays with the decorations permission; §5 "never open any other door for couriers" on the door line.

## Item 14 EXCLUSIVITY (original -> payload)
- §1 "Free parking passes are only for Grand Room bookings" -> "Free parking passes: only for Grand Room bookings".
- §2 "1回に限り別の日に変更できます" -> "Booking may be changed to another day only once".
- §2 "当店が自ら営業を中止した場合に限り返金" -> "Refund cancellation fees only if the shop itself stopped operating".
- §2 "プレミアムプランのお客様のみ" -> "only premium-plan customers".
- §3 "solo con un familiar que viva en el mismo domicilio" -> "only with a family member living at the same home".
- §3 "pero solo a esa empresa" -> "only to that company".
- §4 "tylko wtedy, gdy kino samo odwoła" -> "only if the cinema itself cancels".
- §4 "tylko w szarej skrzynce" -> "only in the grey box".
- §4 "wyłącznie zarządcy budynku" -> "only to the building manager".
- §5 "仅限连续租用满3个月的会员，或持有食品安全管理员证的会员" -> "only members who have rented continuously ≥3 months; or only members holding a food-safety manager certificate".
- §6 "reserved for clients over 80 who live alone, or for any client registered as housebound" -> "only clients >80 who live alone; or only any client registered as housebound".
- §6 "the only thing you may do yourself is send the client the claim form" -> "yourself: may only send client the claim form".
- §6 "Release … only if the invoice is paid in full" -> "only if the invoice is paid in full".
No "only" added where the original has none.

## Item 15 STANDALONE-DUTY SCOPE
- §3 "cualquier cambio debe hacerse con al menos 24 horas" (right after the free-change permission) -> "any change must be made ≥24 h in advance".
- §4 "klient musi jednak zgłosić zmianę najpóźniej 3 dni przed" (right after the move permission) -> "client must report any change at the latest 3 days before screening".
- §2 "変更のご連絡は前日の18:00までに" (right after the change permission) -> "tell customers to send any change notice by 18:00 the day before".
- §5 "取消预约须提前48小时" (right after "Booking may be rescheduled once") -> "Any cancellation must be made ≥48 h in advance".
- §6 "Loaner aids must be returned by 17:00 …" (general) -> "Any loaner aid must be returned by 17:00 …"; "every warranty decision is Priya's" kept "every".
- §1/§3/§4 "Every confirmation must …" kept "Every"; §5 "每位会员" -> "each member"; "每人" -> "Each person"; §6 "Any client may use" kept "Any".

## Items that needed edits on the checklist pass
- Item 10/12 (§5): "each member must hold ≤4 unused bookings" -> "each member must never hold >4 unused bookings at once" (original 不得超过 = prohibition); "Each booking may apply" -> "Per application, may apply for ≤2 slots".
- Item 3/4 (§2): removed an added actor "Customer may change booking" -> "Booking may be changed …" (original impersonal).

## Uncertain
- §3 "horario de tarde" rendered "afternoon/evening (tarde)" (Spanish "tarde" covers both).
- Names of §2/§5 people kept in original script only (no romanization added).
- Aggressive "no 'yourself' on may lines" trick applied: §1 "may confirm" and §3 "may approve" / §6 "may fulfil" dropped the original "yourself" (ordinary self-approval permissions); the over-limit/approval lines carry the distinction.
- Savings (21.7%) are modest because the rules favour explicit actors/recipients/"only"/"any".
