# NOTE — MNC30 encoder, round61
Encoded 2026-12-09 (~10:00 HST).

## Files opened
- dispatch/enc_mnc30.txt (the dispatch instruction)
- MNC30-RULES.md (RULES), ENCODER-CHECKLIST-MNC30.md (CHECKLIST), originals.txt (ORIGINAL)
- No other file was opened. The `ls` of the round folder listed file names only.
- Wrote payload_mnc30.txt and NOTE-mnc30.md.

## Tokens (o200k_base, tiktoken)
| | originals.txt | payload_mnc30.txt | saved |
|---|---|---|---|
| total | 3550 | 2643 | 25.5% |
| §1 | 807 | ~732 | ~9% (English original, kept dense) |
| §2 | 501 | ~449 | ~10% |
| §3 | 993 | ~688 | ~31% |
| §4 | 1249 | ~774 | ~38% |

## Threshold inventory (original -> payload)
§1: twice a day at 08:30 and 13:30 -> 2×/day at 08:30 + 13:30; up to 8 seats per group -> ≤8 seats/group; more than 8 -> class group >8; up to 12 seats per group (May 1-14) -> ≤12 seats/group; up to 3 kites per order -> ≤3 kites/order; more than 3 kites in one order -> custom order >3 kites; up to $60 -> ≤$60; above $60 -> >$60; within 5 working days -> within 5 working days; $40 extra -> $40 extra; customers over 70 -> >70; $12 -> $12; second move $15 -> $15; $20 materials fee -> $20; at least 72 hours before -> ≥72h before; later than that -> <72h before; aged 16 or older -> ≥16; within 30 days -> within 30 days; group of more than 10 -> group >10; at least 10 days before -> ≥10 days before; Friday at 16:00 -> Friday 16:00; joined before March 1 -> joined before March 1.
§2: 12月15日起 / 12月20日起 -> from Dec 15 / starts Dec 20; 7:30至19:00 -> 7:30-19:00; 周日9:00至12:00 -> Sunday 9:00-12:00; 未满16岁 -> <16; 每户最多2张 -> ≤2 cards; 每张卡最多1把 -> ≤1 umbrella; 1.2米以下 -> ≤1.2 m (1.2米以下 kept); 超过1米 -> >1 m; 押金20元 -> 20 yuan; 年满70岁（含70岁）-> ≥70 (70 included); 借用期7天 / 超过7天 / 每超1天1元 -> 7 days / >7 days / 1 yuan per each extra day; 赔偿30元 -> 30 yuan; 工作日9:00至17:00 -> weekdays 9:00-17:00.
§3: 9:00 e 17:00 -> 9:00 + 17:00; fino a 10 posti -> ≤10; più di 10 -> >10; al massimo 4 tavoli -> ≤4; si superano i 4 tavoli -> >4; superiori a 100 euro -> >100 euro; almeno 48 ore prima (×2) -> ≥48h before; più tardi -> later; 10% -> 10%; 15 euro -> 15 euro; prima del 1° marzo -> before 1 March; più di 12 anni -> >12; fino a 8 persone -> ≤8; entro 2 settimane -> within 2 weeks; al massimo 20 -> ≤20; almeno 3 giorni prima -> ≥3 days before; 24 ore -> 24h; lunedì 10:00 / giovedì 18:00 -> kept.
§4: 8:00 i 15:00 -> 8:00 + 15:00; do 4 sztuk / do 10 sztuk na osobę -> ≤4 / ≤10 per person; powyżej 14 lat -> >14; dzieci do lat 7 -> "do lat 7" (up to age 7) kept with original words (inclusivity not stated); do 25 osób -> ≤25; większe grupy -> >25; do 30 osób -> ≤30; co najmniej 5 dni wcześniej -> ≥5 days before; 50 zł -> 50 zł; co najmniej 7 dni -> ≥7 days; później -> later; 40% -> 40%; 10% (×2) -> 10%; w ciągu 14 dni -> within 14 days; w ciągu 3 dni roboczych -> within 3 working days; najwyżej 15 osób -> ≤15; większe niż 15 -> >15; od 1 marca -> from 1 March; 60 dni -> 60 days; piątek 14:00 / co drugi wtorek 9:00 -> kept.

## Checklist items
1. Thresholds: see inventory; Chinese 以下 written ≤ with original words kept; Polish "do lat 7" kept verbatim. No edits after check.
2. OR-alternative splits: §1 free delivery (>70 ; or any badge holder), §2 deposit waiver (≥70 ; or any disability-certificate holder), §3 evening vs Saturday-morning courses, §4 building plan (only Anna ; only Kamil).
3. Condition actors: §1 "only if the workshop itself cancels", customer cancels; §3 client cancels / we must move; §3 voucher holder personally requests; §4 group cancels / museum cancels.
4. Who-asks actors as subject: §1 student's own parent writes asking…, supplier asks…, students ≥16 may ask; §3 participant's employer asks…; §4 travel agency asks…, school group's teacher asks…, client asks directions….
5. Open lists kept: §2 "e.g. … etc." (例如…等); §3 "(prices, photos, accessibility, events)" kept as given; §4 "such as camera, binoculars or water bottle" (takie jak).
6. Modality: §1 "should suggest" kept as should; "may never" kept on Priya/Tommaso/Paweł; "never" lines kept.
7. Recipients (R25), line by line: §1 may send parent the sheet; never send supplier the figures + forward request → Hazel; may give couriers the code; send Owen report; tell customer…. §3 may send participants the recipes; forward request → Marta (invoices, private room); forward → Lorenzo; may send employer the invoice; may send … to the agency that booked the group; may give suppliers the gate code; send Marta / send Giulia summaries. §4 forward request → Marek; forward → Anna; forward → Kamil; may send client an apology…; may give guides the code; may give school-group children a postcard; may send client the map; send building plan only to Anna and only to Kamil; send Marek / send Anna reports. §4 "may grant 10%" has no recipient because the original names none (not added).
8. Reflexives (R26): don't-answer-yourself lines are one line each, not in a never: list: §1 (power lines/airports → Bruno), §3 (allergies → Lorenzo), §4 (shipwrecks → Kamil). In-person: §2 "Any card applicant must come to service desk in person" (本人亲自). Personally: §3 "only if the voucher holder personally requests it". The only thing you may do yourself: §4 "Complaints, yourself: may only send client an apology…; all other complaint matters: forward → Anna". Emergency "call … yourself" kept §1/§3/§4; §4 victim helper "client must personally stay" (sam musi); §1 "customer must keep firm pressure on the wound themselves".
9. Roles/articles (R27): who-is-who line second line of §1/§3/§4 (after the inbox line, before any rule naming a person): "a tutor", "an assistant cook" (un aiuto cuoco), "a guide" kept with indefinite article; THE owner/manager/head tutor/course chef/director/tour manager/head guide. "the blue cage", "the loading door", "the courtyard door/gate code", "the flashlight locker" with "the"; prohibition objects "a code for any other lock", "any other code". Possessors: "student's own parent", "their owners", "participant's employer", "holder's own email address".
10. may count per section (original permission verbs -> payload may on matching lines): §1 10 (may confirm ×2, may accept ×2, may move, may approve [Hazel, Bruno], may sign, may send, may ask, may give, may tell) -> 13 may lines incl. "Priya may never" ×2 kept as in original (not changed). §2 permission words 可以/均可/可 ×7 (may apply ×2, may return, may apply ≤2, may borrow, may be left blank, may borrow without deposit, may receive) -> 8 "may" incl. "each card may borrow ≤1" (最多借1把). §3 può/possono/si può 13 -> 13 may (incl. Tommaso may never ×2, school groups may have ≤20, no family member may). §4 możesz/może/można 9 -> 10 (incl. Paweł may never ×2, one guide may have ≤15). Imperatives kept imperative: refund/keep/charge/offer/return/call/tell/let in/direct/send. Edit: §4 "Gallery: visitors may take" -> "small items may be taken" (impersonal można, actor not added); §4 "may grant 10% yourself" -> "may grant 10%" (no-yourself-on-may trick; not one of the R26 line types).
11. must: §1 certificate, Owen must approve, must end with, couriers must leave, students must never sign, owners must collect, must be confirmed by the customer, customer must keep pressure; §2 must be accompanied, must come in person, form must include, compensation must be paid; §3 we must move (dobbiamo), owners must collect, must arrive, must begin with, client must leave; §4 must be made ≥5 days, owners must collect, must end with, client must personally stay. Prohibitions keep verb: never book …, except school groups; even then never during spring festival; never copy/cc/contact; never reply from director's private mailbox.
12. Limit scope: "class group >8", "custom order >3 kites", "repair quoted >$60", ">10 places in the same course", ">4 dinner tables in one evening", "group >25 persons", "any further individual-ticket move", "groups >15 persons". Apply verb: "Each household may apply for ≤2 cards". Festival limit: "applies only to class bookings". Triggers name object: "customer cancels a class", "client cancels a course / a dinner", "group cancels a tour", "museum cancels a tour".
13. No rule in parentheses or after "|"; folded prohibitions: §1 "never send supplier the figures; forward …", "offered only for custom kites, never for repairs"; §3 "let couriers in by the courtyard door, never by the shop entrance"; §4 "direct suppliers only to the parking-side gate, never to the main entrance", "sign as „Dział Rezerwacji”, never with the director's name". (Parentheses used only for identity/description and original-language terms, not rules.)
14. EXCLUSIVITY (original -> payload):
  - §1 "this festival limit applies only to class bookings" -> "applies only to class bookings"
  - §1 "offered only for custom kites" -> "offered only for custom kites"
  - §1 "reserved for customers over 70, or for any customer who holds a disability parking badge" -> "only customers >70; or only any customer who holds a disability parking badge"
  - §1 "only Hazel may approve it" -> "only Hazel may approve a second move"
  - §1 "Refund … only if the workshop itself cancels" -> kept "only if" (condition)
  - §2 "仅指伞面直径超过1米的长柄伞" -> "only long-handle umbrella with canopy diameter >1 m"
  - §2 "申请只在社区服务中心一楼服务台受理" -> "applications accepted only at service center 1F service desk"
  - §3 "Solo Marta può approvare rimborsi superiori a 100 euro" -> "Only Marta may approve refunds >100 euro"
  - §3 "riservati solo a chi ha più di 12 anni" -> "Evening courses: only people >12"
  - §3 "solo se l'intestatario del buono lo chiede personalmente" -> "only if the voucher holder personally requests it"
  - §3 "e a nessun altro" -> "and to no one else" (no "only" added: no exclusive word listed in R30)
  - §4 "tylko dla osób powyżej 14 lat" -> "only persons >14"
  - §4 "tylko od poniedziałku do czwartku" -> "only Monday-Thursday"
  - §4 "Jedyne, co możesz zrobić samodzielnie" -> "yourself: may only send…"
  - §4 "wyłącznie do bramy od strony parkingu" -> "only to the parking-side gate"
  - §4 "tylko Annie i Kamilowi" -> "only to Anna and only to Kamil"
15. STANDALONE-DUTY SCOPE:
  - §1 "class certificates must be signed by the head tutor" -> "Any class certificate must be signed by THE head tutor" (edit: any added)
  - §1 "Every booking confirmation must end…" -> "Every booking confirmation must end with"
  - §1 "Custom kite designs must be confirmed…" -> "Any custom kite design must be confirmed…" (edit)
  - §1 "a second move costs $15" right after move permission -> kept "second move" (specific instance); "only Hazel may approve a second move"
  - §2 "办理借用卡必须本人亲自" -> "Any card applicant must come … in person"; "每户/每张卡" -> "Each household / each card"; "借用超过7天的" -> "any loan >7 days … per each extra day"; "雨伞损坏或遗失的" -> "Any umbrella damaged or lost"
  - §3 "Ogni corso comprende" -> "Every course includes"; "Qualsiasi richiesta riguardante la sala privata" -> "Any request about the private room"; "Le richieste di menù senza glutine … devono arrivare" -> "Any gluten-free menu request for a dinner must arrive" (edit); "Ogni risposta a un reclamo deve cominciare" -> "Every reply to a complaint must begin"
  - §4 "Zmiana terminu wycieczki grupowej musi nastąpić co najmniej 5 dni wcześniej" (right after move/discount permissions) -> "Any group-tour date change must be made ≥5 days before" (edit); "kolejne przełożenie" -> "any further individual-ticket move"; "Każde potwierdzenie rezerwacji nocnej musi" -> "Every night-entry booking confirmation must end"

## Uncertain
- §2 "1.2米以下" written ≤1.2 m with original words kept (以下 normally inclusive in Chinese; not listed in checklist item 1).
- §2 30-yuan compensation: no payer named in original; written passive "must be paid" to avoid adding an actor.
- §3 "a nessun altro" not given an "only" (R30 list does not include it); §3 "inviare lei stesso le ricette" and §4 "możesz sam przyznać" written without "yourself" under the inherited no-yourself-on-may trick.
- §1 saves little (~9%) because the original is English; accuracy was kept first.
