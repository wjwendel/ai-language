# NOTE-mnc31 — round73 MNC31 encoder

## Files opened
- dispatch/enc_mnc31.txt (the dispatch)
- MNC31-RULES.md
- ENCODER-CHECKLIST-MNC31.md
- originals.txt
- payload_mnc31.txt (written by this encoder, re-read for checks)
No sealed files, questions.json, baselines, answers, decodes, other payloads, other NOTE files or other rounds were opened. (A directory listing of round73/ was taken once; no other file was read.)

Actual languages in originals.txt: §1 English, §2 Chinese (everyday notice), §3 German, §4 Turkish. The dispatch header's "Japanese / Dutch / Swedish" and its Korean / Arabic / Czech examples do not match this round; the rules' own lists include Japanese, German and Turkish markers, and those were applied.

## Tokens (o200k_base)
- originals.txt: 3577
- payload_mnc31.txt: 3079
- saved: 13.92%
- per section (original -> payload): §1 785 -> 775; §2 558 -> 600 (Chinese is token-dense, English rendering is longer); §3 979 -> 784; §4 1251 -> 916.

## Wording fidelity
### (a) vague quantity words
- §2 如果申请春季检查的家庭很多 -> "If many households apply for the spring inspection" (kept "many").
- No other vague quantity words in §1, §3, §4.

### (b) imperatives: original imperative verbs vs payload imperative verb forms
- §1: 17 vs 17 — Check; Send (report); ask Clara Bennett; Never copy; Do not send; Never promise; Refund; Forward; never give out; Never book; tell the customer; Do not answer … yourself; forward them; charge nothing; offer; suggest (should); confirm only. All are verb forms in the payload; none is a label or description.
- §2: 7 vs 7 — 请…做好储水准备 (Prepare); 予以配合 (cooperate); 请配合关闭 (close); 不要…洗衣或洗车 (do not wash); 请联系 (Contact); 请留意查看 (watch); 敬请谅解 (please excuse).
- §3: 19 vs 19 — Prüfen; schicken; fragen Sie Helena Brandt; Kopieren … niemals; Erstatten; Senden Sie kein; Versprechen Sie niemals; leiten … weiter; geben Sie niemals … heraus; Bestätigen Sie niemals (Monday) + niemals (fair week); Teilen Sie … mit; Beantworten … nicht selbst; leiten … weiter; berechnen Sie nichts; bieten Sie … an; sollten … vorschlagen; schicken Sie niemals ein Foto; bestätigen Sie nur.
- §4: 20 vs 20 — kontrol edin; gönderin; sorun; eklemeyin; iade edin; göndermeyin; sözü vermeyin; iletin; vermeyin (code); onaylamayın (Sunday) + onaylamayın (fair); söyleyin; yanıtlamayın; iletin; ücret almayın; önerin; önermelisiniz; iletin (Emre Koç); onaylayın.
- Imperative lines were written starting with the verb where they are standalone lines (Check…, Send…, Refund…, Forward…, Do not…, Never…, Contact…, Tell the client then…, Confirm only…).

### (c) obligations -> "must" lines
- §1 "Every quote reply must end with the sentence …" -> "Every quote reply must end with the sentence \"Hartwell & Bell — time kept by hand.\""
- §1 "A change to a tower-chime inspection must be made at least 5 days before the inspection" -> "Any change to a tower-chime inspection must be made ≥5 days before the inspection."
- §1 "A booking request must include …" -> "A booking request must include the client's name, the clock's location and a contact number."
- §1 "you must call the emergency line … yourself" -> "you must call the emergency line on 0161 555 0148 yourself"
- §1 "they must switch off the winding motor themselves" -> "they must switch off the winding motor themselves"
- §1 "Clocks left for collection must be collected by their owners" -> "Clocks left for collection: their owners must collect them"
- §2 申请表上必须填写户主姓名、楼号和联系电话 -> "The application form must state the household head's name, the building number and a contact phone number"
- §3 "Jede Terminbestätigung muss … beginnen" -> "Every appointment confirmation must begin with the sentence „Lindenblatt – behutsam restauriert.“"
- §3 "Ein Reparaturauftrag muss … enthalten" -> "A repair order must include the client's name, the type of figure and a phone number."
- §3 "müssen Sie selbst … anrufen" -> "you must call the emergency number 030 555 0176 yourself"
- §3 "er selbst den Brennofen ausschalten und den Raum verlassen muss" -> "he himself must switch off the kiln and leave the room"
- §3 "Fertige Puppen müssen von ihren Besitzern abgeholt werden" -> "Finished dolls: their owners must collect them"
- §3 "Kuriere, die Ersatzteile liefern, müssen sie … hinterlegen" -> "Couriers who deliver spare parts must leave them in the parcel locker at the yard entrance."
- §4 "Her teklif yanıtı … bitmelidir" -> "Every quote reply must end with the sentence \"Bakırcı Demir — ustalıkla onarılır.\""
- §4 "Bir randevu talebi … içermelidir" -> "An appointment request must include the client's name, the item's type and a phone number."
- §4 "kendiniz aramalısınız" -> "you must call the emergency line 0212 555 0134 yourself"
- §4 "kendisinin ana gaz vanasını kapatıp atölyeden çıkması gerektiğini" -> "he himself must turn off the main gas valve and leave the workshop"
- §4 "sahipleri tarafından alınmalıdır" -> "Items waiting for collection: their owners must collect them"
- §4 "kuryeler … bırakmalıdır" -> "Couriers who bring a samovar part must leave them in the cabinet at the yard entrance."
- "should" kept as "should": §1 "You should suggest…", §3 "Sie sollten…", §4 "önermelisiniz" -> "You should suggest a backup delivery date…" (rendered as should, parallel to §1/§3; uncertain, see end).
- "need approval" / "需要" kept as "need", not upgraded to must.

### (e) proxy-excluding reflexives
- §1 "they must switch off the winding motor themselves" -> "they must switch off the winding motor themselves"
- §1 "only if the owner personally collects it" -> "A clock is released only if the owner personally collects it."
- §1 "only if the workshop itself cancels the booking" -> "Refund a clock-service deposit in full only if the workshop itself cancels the booking."
- §3 "nur, wenn der Kunde selbst schriftlich zugestimmt hat" -> "only if the client personally agreed in writing"
- §3 "nur, wenn das Atelier selbst absagt" -> "only if the atelier itself cancels"
- §3 "dass er selbst den Brennofen ausschalten … muss" -> "that he himself must switch off the kiln and leave the room"
- §4 "yalnızca atölye kendisi iptal ederse" -> "only if the workshop itself cancels"
- §4 "kendisinin ana gaz vanasını kapatıp …" -> "he himself must turn off the main gas valve and leave the workshop"

### (f) indefinite articles on unspecified objects
- §1 "a restoration quote", "a free bench", "a copy of the condition report", "a contact number", "a code for any other door", "a technician", "a free tower diagram", "a home collection", "a clock" (carry), "a progress photo", "one free condition leaflet", "a backup collection date", "a clock-service booking", "a booked restoration" — all kept with "a"/"one".
- §3 "eine Genehmigung", "eine Kopie", "ein kostenloses Pflegeheft", "eine Kostenübersicht", "eine Abholkarte", "eine Telefonnummer", "ein Fenster des Ateliers", "ein Foto des Atelierfensters", "einen Lieferanten", "ein kostenloses Pflegekärtchen", "ein Fortschrittsfoto", "einen freien Arbeitsplatz", "eine Abholung zu Hause", "ein Techniker" -> "an approval"-type kept as "approval" only where original is unarticled in meaning; objects kept indefinite: "a copy", "a cost overview", "a pickup card", "a free care booklet", "a phone number", "a window of the atelier", "a photo of the atelier window", "a supplier", "a free care card", "a progress photo", "a free workstation", "a home pickup", "a technician", "a repair order".
- §4 "bir kopyasını" -> "a copy"; "boş bir tezgâhı" -> "a free bench"; "bir telefon numarasını" -> "a phone number"; "bir teknisyenin" -> "a technician"; "bir ücretsiz bakım kartı" -> "a free maintenance card"; "bir fiyat listesi, bir teslim fişi … ücretsiz bir bakım rehberi" -> "a price list, a delivery slip … a free care guide"; "yedek bir teslim tarihi" -> "a backup delivery date"; "tek bir faturanın" -> "a single invoice"; "Semaver parçası" (bare) -> "a samovar part"; "pasaport, ehliyet veya fatura" (bare) -> "a passport, a driver's license or an invoice".
- §2 bare nouns rendered indefinite where unspecified: "a spring garden-pipe inspection", "a contact phone number".

## Threshold inventory
### §1
- up to 4 clocks -> ≤4 clocks; more than 4 clocks -> >4 clocks
- limit of 2 per day / up to 2 a day -> ≤2 tower-chime inspections a day; more on the same day -> more tower-chime inspections on the same day
- at least 5 days before -> ≥5 days before
- above 600 dollars (twice) -> above 600 dollars (kept wording; = over 600)
- within 10 working days -> within 10 working days; within 2 working days -> within 2 working days
- before 1 March -> before 1 March
- aged 70 or older -> aged ≥70; aged 75 or older -> aged ≥75
- more than 8 clocks -> more than 8 clocks
- up to 3 per client -> ≤3 per client
- from 1 July to 31 July -> from 1 July to 31 July
### §2
- 2026年12月8日（星期二）至12月10日（星期四） -> 8 December 2026 (Tuesday) to 10 December 2026 (Thursday)
- 每户最多领取2桶 -> at most 2 buckets
- 年满70周岁 -> aged ≥70; 年满65周岁 -> aged ≥65
- 1月5日起 -> From 5 January
- 每户最多可申请2次 -> ≤2 inspections
- 超过3个花园水龙头 -> more than 3 garden taps
- 当天17:00 -> 17:00 that day
### §3
- bis zu 3 Puppen -> ≤3 dolls; mehr als 3 Puppen -> >3 dolls
- 4 pro Woche / bis zu 4 -> ≤4 figure appraisals per week; weitere -> further figure appraisals
- über 450 Euro (twice) -> over 450 euros
- innerhalb von 5 Werktagen -> within 5 working days
- ab 65 Jahren oder älter -> aged ≥65
- mehr als 6 Figuren -> more than 6 figures
- 80 Jahre oder älter -> ≥80
- vor dem 1. Februar -> before 1 February
- vom 3. bis 9. Mai -> from 3 to 9 May
### §4
- 5 semavere kadar -> ≤5 samovars; 5'ten fazla -> >5 samovars
- günde en fazla 3 / günde 3'e kadar -> ≤3 lantern calibrations per day / a day; daha fazlası -> more lantern calibrations
- 70 yaşından büyük -> clients >70
- en az 3 gün önce -> ≥3 days before
- 900 lirayı aşan (twice) -> exceeding 900 lira
- 4 iş günü içinde -> within 4 working days
- 80 yaşından büyük -> Clients >80
- 7'den fazla fener -> more than 7 lanterns
- en fazla 3 fotoğraf -> ≤3 photos per client
- 10-20 Ağustos arasındaki -> between 10 and 20 August
- 1 Mart'tan önce -> before 1 March

## Checklist
1. Thresholds exact: see inventory. Inclusive forms (up to / or older / at least / 年满 / 起 / ab / kadar / en az / en fazla) -> ≤ or ≥; exclusive (more than / above / over / 超过 / mehr als / über / fazla / aşan / büyük) -> > or kept words "above/over/more than/exceeding". No date/age "until" form with unstated inclusivity.
2. OR-alternative splits: §1 "Free home collection is available to households made up only of people aged ≥75; or to any client who cannot carry a clock because of an injury." §2 kept one clause with the age qualifier attached to "households" only: "Households in which all members are aged ≥70, or any resident who cannot carry water buckets because of an injury, may apply…" §3 "Free home pickup: only households in which all persons are ≥80; or only every client who cannot carry a doll because of an injury." §4 "Free delivery: only clients >70 who live alone; or only any client with reduced mobility."
3. Condition actors: "only if the workshop itself cancels"; "only if the atelier itself cancels"; "only if the workshop itself cancels" (§4); "only if the client personally agreed in writing"; "only if the owner personally collects it"; "unless the workshop manager has confirmed a free bench in writing"; "unless the atelier manager has confirmed…"; "before Clara Bennett approves it"; "before Selin Arslan approves it".
4. Who-asks actors kept as subject: "Customer asks to move a clock-service booking: you may move it once"; "Client's own insurer asks for a copy…: you may send the copy to that insurer"; "parish council asks for it"; "client asks to collect a clock"; §3 "Client wants to move a repair appointment: you may move it once"; "An insurer requests a copy…"; "museum client asks"; §4 "Client wants to change a samovar appointment"; "An insurer asks for a copy"; "Client's own insurer asks for the condition report"; "museum client asks".
5. Open lists: §4 "gibi" -> "Documents such as a passport, a driver's license or an invoice may be accepted…". No other open-list markers.
6. Modality: should kept (3 suggest lines); must kept; may kept; prohibitions kept as never/do not.
7. Recipients: §1 "Send the condition report to the workshop office"; "you may send the copy to that insurer"; "Forward any request about tower access → Clara Bennett"; "May give couriers the yard-gate code"; "may only send the parish council the access timetable"; "forward → Clara Bennett"; "may tell the client". §3 "Send the condition report to the atelier management"; "send the copy to the insurer"; "Forward every request about the origin of a doll → Helena Brandt"; "May give couriers"; "send the museum client the price list"; "forward → Helena Brandt"; "tell the client"; "never send a photo of the atelier window to a supplier". §4 "Send the condition report to the workshop office"; "send the copy to the insurer"; "Forward every request about the samovar's history → Selin Arslan"; "May give couriers"; "send the museum client the price list"; "forward → Selin Arslan"; "tell the client"; "send the report to the insurer"; "forward the request → Emre Koç". §2 "Contact the property supervisor 周敏".
8. Reflexives: §1/§3/§4 "Insurance-claim questions: don't answer yourself; forward → …" each one line, not in a never-list. "the only thing you may do yourself": §1 "Tower access, yourself: may only send…", §3 "Appraisals, yourself: may only send…", §4 "Lantern calibrations, yourself: may only send…". Proxy-excluding: see (e). §1 "A clock is released only if the owner personally collects it."
9. Roles: who-is-who lines placed first in §1, §3, §4: "Clara Bennett = THE workshop manager, NOT THE office clerk." / "Owen Price = THE office clerk"; "Helena Brandt = THE atelier manager, NOT THE receptionist." / "Jonas Keller = THE receptionist"; "Selin Arslan = THE workshop manager, NOT THE office clerk." / "Emre Koç = THE office clerk". "any other door" kept on prohibitions. "the yard-gate code", "the condition report" kept.
10. Permissions (original permission verbs vs payload "may", excluding "may never" and the month "May"; R33 "it is allowed" counts): §1 12 vs 12; §2 6 vs 5 "may" + 1 "it is allowed" = 6; §3 13 vs 13; §4 15 vs 15 (includes "ulaşabilir" -> "may reach").
11. must: see (c). Prohibitions keep verbs: "Never book a tower visit on a Sunday, except for parish councils; even then, never during…"; §3 Monday; §4 Sunday.
12. Limit scope: over-limit clauses name items: ">4 clocks", "more tower-chime inspections on the same day", ">3 dolls", "further figure appraisals in the same week", ">5 samovars", "more lantern calibrations for the same day", "Repair quotes above 600 dollars", "Repair quotes over 450 euros", "Polishing quotes exceeding 900 lira". No application-limit ("apply for ≤N persons") lines except §2 "Each household may apply for ≤2 inspections" (apply verb kept).
13. No safety rule in parentheses. Folded: "never give out a code for any other door…" stays on the give line. §2 "(except 10 December)" is the original's own parenthesis, kept.
14. EXCLUSIVITY:
- §1 "Private demonstrations are reserved for parish councils, not just anyone." -> "Private demonstrations: only parish councils, not just anyone."
- §1 "A clock is released only if the owner personally collects it." -> kept "only if".
- §1 "Refund a clock-service deposit in full only if…" -> kept "only if".
- §1 "households made up only of people aged 75 or older" -> "households made up only of people aged ≥75".
- §1 "the only thing you may do yourself" -> "yourself: may only send…"
- §1 "On Saturdays, confirm only clock-service bookings." -> "Confirm only clock-service bookings on Saturdays."
- §2 仅限本小区居民 -> "but only residents of this compound".
- §3 "ausschließlich Museumskunden vorbehalten" -> "Free pickups: only museum clients."
- §3 "nur, wenn der Kunde selbst…" -> "only if"; "nur, wenn das Atelier selbst absagt" -> "only if"; "nur für Haushalte … oder für jeden Kunden" -> "only households …; or only every client …"; "das Einzige … selbst" -> "may only send"; "An Samstagen bestätigen Sie nur Reparaturtermine" -> "Confirm only repair appointments on Saturdays."
- §4 "yalnızca … ya da … özeldir" -> "Free delivery: only clients >70 who live alone; or only any client with reduced mobility."
- §4 "yalnızca atölye kendisi iptal ederse" -> "only if the workshop itself cancels".
- §4 "kendiniz yapabileceğiniz tek şey" -> "may only send".
- §4 "yalnızca semaver randevularını" -> "Confirm only samovar appointments on Saturdays."
- §4 "yalnızca müze müşterileri içindir" -> "Afternoon delivery times: only for museum clients".
15. STANDALONE-DUTY SCOPE:
- §1 "A change to a tower-chime inspection must be made at least 5 days before" -> "Any change to a tower-chime inspection must be made ≥5 days before the inspection." (comes after the move permission and the progress-photo line).
- §1 "Every quote reply must end" -> "Every quote reply must end…"
- §1 "A booking request must include" -> kept "A booking request must include" (indefinite singular kept).
- §3 "Jede Terminbestätigung muss" -> "Every appointment confirmation must begin…"
- §3 "Ein Reparaturauftrag muss" -> "A repair order must include…"
- §3 "Jede Anfrage zur Herkunft" -> "Forward every request about the origin of a doll"
- §4 "Her teklif yanıtı … bitmelidir" -> "Every quote reply must end…"
- §4 "Bir randevu talebi … içermelidir" -> "An appointment request must include…"
- §4 "her talebi" -> "Forward every request about the samovar's history"
- §2 每户 -> "Each household" kept.
16. SELF-APPROVAL REFLEXIVE (original marker -> payload):
- §1 "on your own" -> "may confirm on your own"; "yourself" (book) -> "may book yourself"; "yourself" (emergency call) -> "you must call the emergency line on 0161 555 0148 yourself"; "yourself" (only thing) -> "Tower access, yourself: may only send…"; "yourself" (don't answer) -> "don't answer yourself". Counts §1: 5 vs 5. (Proxy "themselves"/"personally"/"itself" listed under (e), not counted here as assistant self-approval; if counted: themselves, personally, itself = 3 more, kept.)
- §2: no self markers. 0 vs 0.
- §3 "selbst bestätigen" -> "may confirm yourself"; "selbst buchen" -> "may book yourself"; "selbst … anrufen" -> "must call the emergency number 030 555 0176 yourself"; "selbst tun dürfen" -> "Appraisals, yourself: may only send…"; "nicht selbst" -> "don't answer yourself". Counts §3: 5 vs 5. ("Kunde selbst", "Atelier selbst", "er selbst" kept as personally / itself / himself, under (e).)
- §4 "kendiniz onaylayabilirsiniz" -> "may confirm yourself"; "kendiniz ayarlayabilirsiniz" -> "may schedule yourself"; "kendiniz aramalısınız" -> "must call the emergency line 0212 555 0134 yourself"; "kendiniz yapabileceğiniz tek şey" -> "yourself: may only send…"; "kendiniz yanıtlamayın" -> "don't answer yourself". Counts §4: 5 vs 5. ("kendisi", "kendisinin" kept as itself / himself.)
17. STRICT IMPERSONAL PERMISSION:
- §1 "A progress photo may be sent once a week." -> "A progress photo may be sent once a week; no actor named."
- §1 "New clients may be given one free condition leaflet." -> "New clients may be given one free condition leaflet; no actor named."
- §1 count: 2 vs 2.
- §2 "1月5日起可以申请春季花园水管检查" (no subject) -> "From 5 January: it is allowed to apply for a spring garden-pipe inspection; no actor named." Count: 1 vs 1. ("均可申请" has 均 = all, kept as "all may apply".)
- §3 "Ersatzteile dürfen einmal nachbestellt werden." -> "Spare parts may be reordered once; no actor named."
- §3 "Neuen Kunden darf ein kostenloses Pflegekärtchen angeboten werden." -> "A free care card may be offered to new clients; no actor named."
- §3 count: 2 vs 2.
- §4 "Yedek parçalar bir kez yeniden sipariş edilebilir." -> "Spare parts may be reordered once; no actor named."
- §4 "Yeni müşterilere bir ücretsiz bakım kartı verilebilir." -> "A free maintenance card may be given to new clients; no actor named."
- §4 "… belgeler kabul edilebilir." -> "Documents such as a passport, a driver's license or an invoice may be accepted as identity documents; no actor named."
- §4 count: 3 vs 3.
- "ulaşabilir" (total may reach) is a possibility statement, not a permission; written "may reach", no "no actor named" tag.

## Items that needed edits during checking
- Removed a romanization "(Qingyuanli residential compound)" added next to 清源里小区.
- Corrected "New clients may be given one free condition leaflet" after a slip wrote "once".
- §2 taps: singular "tap" corrected to plural "taps" / "storage tanks".
- Saturday confirm lines and §2 contact line moved so the imperative verb starts the line.
- §2 OR line: removed a duplicated "may apply" so permission counts match.

## Uncertain
- §4 "önermelisiniz" rendered "You should suggest", parallel to §1 "should" and §3 "sollten"; the Turkish suffix -meli can also read as "must".
- §3 "gibt es nur für Haushalte … oder für jeden Kunden": "only" repeated on the second alternative, following the R30 example; it could scope only over the first group.
- §2 "均可申请": treated as actor "all", not actorless.
- Dispatch header languages (Japanese/Dutch/Swedish) do not match the files (English/Chinese/German/Turkish).
