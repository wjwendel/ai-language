# NOTE-mnc31 (round69, MNC31 encoder)

## Files opened
- /workspace/jordan-context/ailang/machine/round69/dispatch/enc_mnc31.txt
- /workspace/jordan-context/ailang/machine/round69/MNC31-RULES.md
- /workspace/jordan-context/ailang/machine/round69/ENCODER-CHECKLIST-MNC31.md
- /workspace/jordan-context/ailang/machine/round69/originals.txt
- (written) payload_mnc31.txt, NOTE-mnc31.md
No sealed folder, questions.json, other payload/NOTE, or other round was opened.

## Tokens (o200k_base, python3 tiktoken)
- originals.txt: 3252
- payload_mnc31.txt: 2744
- saved: 15.62%

Language note: the dispatch note names Arabic (§3) and Czech (§4), but this round's originals are Portuguese (§3) and German (§4); the Portuguese and German markers listed in the rules/checklist were applied (sozinho / você mesmo / ele mesmo; selbst / nur / über / bis zu / höchstens / mindestens).

## Wording fidelity
### (a) Vague quantity words
- §2 신청서가 많은 경우 -> "If application forms are many" (kept "many"; no number or intensifier added)
- no other vague quantity words in §1, §3, §4.

### (b) Imperatives: original imperatives vs payload imperative verb lines (clauses starting with the imperative verb)
- §1: 15 vs 15 — Check the studio inbox; Never copy Owen Blake; refund in full; refund half; Refund the deposit; charge nothing; offer 10% off; don't answer yourself; forward → Ruth Keene; never give out a code; Never confirm a restoration slot; do not book new site visits; Answer quote requests; send Miriam Adler; tell the customer.
- §2: 4 vs 4 — 가져가 주시기 바랍니다 -> "Take away the laundry baskets …"; 제출해 주세요 -> "Submit the completed application form only to the management office."; 천천히 걸어 주세요 -> "walk slowly."; 알려 주세요 -> "Report inquiries or complaints to the contact below."
- §3: 13 vs 13 — Verifique; Nunca copie; não cobre; Reembolse; devolva … por inteiro; devolva metade; Não responda; encaminhe; Nunca confirme; não marque; Responda; envie; diga.
- §4: 17 vs 17 — Prüfen Sie; Setzen Sie … niemals; berechnen Sie nichts; bieten Sie … an; erstatten Sie … vollständig; erstatten Sie die Hälfte; Erstatten Sie die Anzahlung; geben Sie niemals … heraus; Beantworten Sie … nicht selbst; leiten Sie … weiter; Bestätigen Sie niemals; buchen Sie keine; Beantworten Sie Anfragen; Nennen Sie … nicht; Schicken Sie … keine; senden Sie; Schreiben Sie.
- No imperative written as a label, noun phrase or description.

### (c) Obligations -> "must" lines
§1:
- "Each move must be made at least 3 days before the original appointment." -> "Each move must be made ≥3 days before the original appointment."
- "A booking request must include …" -> "Any booking request must include the customer's name, the panel location and a contact number"
- "Couriers delivering lead came must leave it in the rear cage." -> "Couriers delivering lead came must leave it in the rear cage."
- "Every quote must end with the sentence …" -> "Every quote must end with the sentence "Glass is restored by hand in our studio.""
- "you must call the emergency technician line 555-0148 yourself" -> "you must call the emergency technician line 555-0148 yourself"
- "they must press a clean cloth on the cut themselves" -> "they must press a clean cloth on the cut themselves"
- (kept as "need", not must: "they need approval", "always need Owen Blake"; "should" kept: "You should suggest a backup collection date")
§2:
- "물건은 주인이 직접 찾아가야 합니다" -> "the owner must collect the items personally"
- "빌린 건조대는 1월 20일까지 돌려주셔야 합니다" -> "Borrowed drying racks must be returned by January 20까지"
- "신청서에는 … 반드시 적어야 합니다" -> "The application form must include the household head's name, the building and unit number, and a contact number"
§3:
- "Cada mudança deve ser feita …" -> "Each change must be made ≥2 days before the original date."
- "Os entregadores … devem deixá-las no depósito dos fundos." -> "Couriers who bring boxes of tiles must leave them in the rear storage."
- "Painéis esquecidos pelos clientes devem ser recolhidos pelos seus donos" -> "Their owners must collect panels forgotten by customers"
- "Um pedido de restauro deve conter …" -> "Any restoration request must contain the customer's name, the panel address and a contact number."
- "Todo orçamento deve terminar com a frase …" -> "Every quote must end with the sentence "Azulejos restaurados à mão, peça por peça.""
- "você mesmo deve ligar …" -> "you must call the technician emergency line 555-0163 yourself"
- "ele mesmo deve pressionar …" -> "he must press a clean cloth on the cut himself and move away from the shards"
- ("É recomendável sugerir …" -> "You should suggest an alternative collection date."; "precisam da aprovação" kept as "need approval")
§4:
- "Jede Verschiebung muss mindestens 4 Tage vor dem ursprünglichen Termin erfolgen." -> "Each postponement must be made ≥4 days before the original appointment."
- "Die Restzahlung muss bei der Abholung vollständig bezahlt werden." -> "The remaining payment must be paid in full on collection."
- "Kuriere, die Ersatzteile liefern, müssen sie im hinteren Lager ablegen." -> "Couriers who deliver spare parts must leave them in the rear storage."
- "Vergessene Spieluhren müssen von ihren Besitzern abgeholt werden" -> "Their owners must collect forgotten musical clocks"
- "Ein Reparaturauftrag muss … enthalten" -> "Any repair order must contain the customer's name, the type of musical clock and a phone number"
- "Jeder Kostenvoranschlag muss mit dem Satz … enden." -> "Every quote must end with the sentence „Spieluhren werden bei uns von Hand restauriert.“"
- "müssen Sie selbst die Notfallnummer … anrufen" -> "you must call the technician emergency number 555-0187 yourself"
- "er selbst die Werkstatt verlassen und vor dem Eingang warten muss" -> "he himself must leave the workshop and wait in front of the entrance"
- ("Sie sollten …" -> "You should suggest a replacement collection date.")
- Obligation counts (original must-type vs payload "must"): §1 6/6, §2 3/3, §3 7/7, §4 8/8.

### (e) Proxy-excluding reflexives
- §1 "they must press a clean cloth on the cut themselves" -> "they must press a clean cloth on the cut themselves"
- §2 "물건은 주인이 직접 찾아가야 합니다" -> "the owner must collect the items personally"
- §3 "ele mesmo deve pressionar um pano limpo" -> "he must press a clean cloth on the cut himself"
- §4 "er selbst die Werkstatt verlassen … muss" -> "he himself must leave the workshop and wait in front of the entrance"
- Also kept the actor-distinguishing "itself": §1 "the studio itself cancels", "the studio itself caused the delay"; §3 "a própria oficina cancelar" -> "the workshop itself cancels"; §4 "die Werkstatt selbst absagt" -> "the workshop itself cancels".

### (f) Indefinite articles on unspecified objects
- §1 "a care leaflet" (asks for) -> "a care leaflet"; "may send one" kept; "a site survey" -> "a survey"; "a spare hanging hook" -> "a spare hanging hook"; "a free photo of the finished panel" -> "a free photo of the finished panel"; "a free visual check" -> "a free visual check"; "a code for any other door, alarm or safe" -> "a code for any other door, alarm or safe"; "a clean cloth" -> "a clean cloth"; "a technician" -> "a technician"; "a contact number" -> "a contact number"; "A booking request" -> "Any booking request"; "A restoration slot" -> "A restoration slot"; "A late collection fee" -> "A late collection fee".
- §2 (Korean has no articles): "a portable drying rack" (portable rack, unspecified), "An email address need not be written", "a contact number", "a late fee".
- §3 "relatório de estado de um painel" -> "the condition report of a panel"; "pedindo uma vistoria" -> "asking for an inspection"; "É permitido remarcar uma vistoria" -> "It is allowed to reschedule an inspection once"; "um azulejo quebrado" -> "a broken tile"; "uma avaliação gratuita" -> "a free assessment"; "um código" -> "a code"; "um número de contato" -> "a contact number"; "um kit de limpeza gratuito" -> "a free cleaning kit"; "um contrato com fornecedor" -> "a supplier contract"; "uma data alternativa" -> "an alternative collection date"; "um técnico" -> "a technician"; "um pano limpo" -> "a clean cloth"; "Um pedido de restauro" -> "Any restoration request"; "Um painel só é reservado" -> "A panel is reserved only".
- §4 "eine Freigabe nötig" -> "approval is needed"; "eine Lagergebühr" -> "A storage fee"; "um eine Begutachtung bittet" -> "asks for an inspection"; "einen Reparaturtermin" -> "a repair appointment"; "eine Reparatur" -> "a repair"; "eine Telefonnummer" -> "a phone number"; "einen Termin" -> "an appointment"; "eine beschädigte Spieluhr" -> "a damaged musical clock"; "eine kostenlose Sichtprüfung" -> "a free visual inspection"; "ein Ersatzdatum" -> "a replacement collection date"; "ein Techniker" -> "a technician"; "Ein Reparaturauftrag" -> "Any repair order".

## Threshold inventory
§1:
- up to 480 USD -> ≤480 USD (x2); above that -> >480 USD (x2)
- up to 6 residential panel bookings -> ≤6 residential panel bookings
- at least 3 days before -> ≥3 days before
- more than 72 hours before -> >72 hours before
- for at most 5 days -> for ≤5 days
- aged 75 or older -> aged ≥75
- within 5 working days -> within 5 working days; within 2 working days -> within 2 working days
§2:
- 1월 12일(화)부터 1월 14일(목)까지 -> from January 12 (Tue) to January 14 (Thu)까지
- 1월 11일(월) 오후 6:00까지 -> by January 11 (Mon) 18:00까지
- 만 70세 이상 -> aged ≥70
- 세대당 최대 2대까지 -> ≤2 per household
- 1월 20일까지 -> by January 20까지
- 5일을 넘으면 -> >5
- 세탁기 2대만 -> only 2 washing machines; 1장만 -> only 1 application form
§3:
- até 600 EUR -> ≤600 EUR; acima disso -> >600 EUR
- até 300 EUR -> ≤300 EUR; acima disso -> >300 EUR
- pelo menos 2 dias -> ≥2 days
- mais de 72 horas -> >72 hours
- mais de 70 anos -> >70 years
- em até 2 dias úteis -> within 2 working days
§4:
- bis 450 EUR -> ≤450 EUR (x2); darüber -> >450 EUR (x2)
- mindestens 4 Tage -> ≥4 days
- mehr als 48 Stunden -> >48 hours
- höchstens 5 Tage -> ≤5 days
- bis zu 3 Ersatzkämme -> ≤3 spare combs
- über 80 Jahre -> >80 years
- innerhalb von 2 Werktagen -> within 2 working days

## Checklist items
1. Thresholds exact: see inventory; 까지 kept next to January 14 (Thu), January 11 (Mon) 18:00 and January 20. No edits needed after drafting.
2. OR-alternative splits: §1 "Free collection of a finished panel: only clients aged ≥75 who live alone; or only any client with reduced mobility."; §2 "Only a household where all household members are aged ≥70, or only a household with a household member with reduced mobility, may borrow …"; §4 "Free collection: only clients >80 years who live alone; or only any client with reduced mobility."
3. Condition actors: "unless the panel has already been disassembled"; "only if the studio itself cancels"; "Studio has to reschedule"; "only if the studio itself caused the delay"; "only if the deposit is paid in full"; "only if the customer asks by phone"; §3 "except if the delay resulted from incorrect data sent by the customer"; "only if the workshop itself cancels the restoration"; §4 "Workshop for its part postpones"; "only if the workshop itself cancels".
4. Who-asks actors kept as subject: §1 customer asks to move / asks for a care leaflet / customer's own insurer asks / client's own building manager writes asking; §3 customer asks to change / an insurer asks / client's own building manager writes asking; §4 customer wants to move / customer's own property manager writes and asks / customer's own insurer asks.
5. Open lists: §2 "빨래 바구니, 세제 등을" -> "laundry baskets, detergent, etc." No other open-list markers.
6. Modality: "You should suggest …" kept in §1, §3 (É recomendável), §4; "need approval" kept as "need"; "need not" kept (§1 preferred colour, §2 email address, §4 serial number); "may never" kept (§1, §3).

7. Recipients: §1 "Customer asks for a care leaflet: you may send one." (original names no recipient); "Customer's own insurer asks …: you may send it." (original names no recipient); "Insurance questions: don't answer yourself; forward → Ruth Keene"; "You may give couriers the rear-cage code"; "You may give the customer a spare hanging hook"; "You may send the building owner the restoration schedule without names"; "send Miriam Adler the weekly restoration log"; "tell the customer …". §3 "An insurer asks …: you may send it."; "forward → Marta Lopes"; "You may tell the customer …"; "You may give couriers the rear-storage code"; "You may send the building owner the restoration schedule without the client names"; "send Helena Duarte the weekly restoration report"; "tell the customer …". §4 "Customer's own insurer asks …: you may send it."; "forward → Hanna Böhm"; "You may however tell the customer …"; "You may give couriers the rear-storage code"; "Never send customers photos of other customers' works"; "send Luise Krüger the weekly overview of repairs"; "write to the customer …". §2 "The management office does not send the items to you" (드리지 = to the residents).
8. Reflexives: §1 "Insurance questions: don't answer yourself; forward → Ruth Keene; you may say it was passed on."; §3 "Insurance questions: don't answer yourself; forward → Marta Lopes."; §4 "Insurance questions: don't answer yourself; forward → Hanna Böhm." Proxy-excluding: see (e). No "only thing you may do yourself" line.
9. Roles, articles, actors: §1 "Miriam Adler = THE studio manager, NOT THE lead glazier; the lead glazier = Owen Blake."; §3 "Helena Duarte = THE workshop manager, NOT THE head restorer; the head restorer = Paulo Ribeiro."; §4 "Luise Krüger = THE workshop manager, NOT THE head restorer; the head restorer = Jonas Weiß." "any other door, alarm or safe" kept; "the rear-cage code", "the condition report" kept. No "tell <role> to" line.
10. Permission verbs vs payload "may" (R33 lines counted as permissions):
   - §1: original 20 (may approve x2, may approve refunds, may approve colour samples, may approve yourself, Bookings may be moved, you may move, A late collection fee may be charged, You may waive, you may send one, you may send it, you may book, You may cancel, you may say, You may give x2, Anyone … may leave, You may send, may sign, may never sign) vs payload 20.
   - §2: original 8 (이용할 수 있습니다 x2, 사용하셔도 됩니다, 빌릴 수 있습니다 x2, 할 수 있습니다, 받을 수 있고, 낼 수 있습니다) vs payload 8 (5 "it is allowed to" + 3 "may"). Not counted: 이용할 수 없습니다 (prohibition), 미끄러울 수 있으니 (possibility).
   - §3: original 14 (pode aprovar sozinho x2, pode aprovar reembolsos, pode mudá-la, pode enviá-lo, pode marcar, É permitido remarcar, pode deixá-lo, pode dar, Você pode dizer, podem receber, pode enviar, pode assinar, nunca pode assinar) vs payload 14 (13 "may" + 1 "it is allowed to").
   - §4: original 13 (dürfen … freigeben x2, darf … genehmigen, dürfen Sie … verschieben, Es darf … erhoben werden, dürfen Sie … vereinbaren, dürfen Sie ihn senden, Termine können … verschoben werden, dürfen Kurieren … geben, Sie dürfen dem Kunden … mitteilen, können … abgeholt werden, darf … bestellen, darf … dalassen) vs payload 13 (10 "may" + 3 "may be …; no actor named").
11. "must": see (c). Prohibitions keep verbs: "Never confirm a restoration slot on a Monday, except for museum loans; even then, never during the kiln shutdown (January 5-16)." and the §3/§4 parallels; "Never copy …"; "do not book new site visits"; §4 "Never state …", "Never send customers …".
12. Limit scope: §1 "≤6 residential panel bookings: you may approve yourself" (type named; no over-limit clause follows, "commercial panel bookings always need Owen Blake"); §1 ">480 USD" quote types named; §3/§4 quote types named; §2 "≤2 per household" is a borrowing limit, kept with "borrow"; §4 "Each customer may order ≤3 spare combs". Triggers name their object (panel restoration, restoration, repair).
13. No safety rule in parentheses or after "|"; folded: "without names" (§1), "without the client names" (§3).

14. EXCLUSIVITY:
- §1 "Only Miriam Adler may approve refunds" -> "Only Miriam Adler may approve refunds"
- §1 "for restorations only, not deliveries" -> "for restorations only, not deliveries"
- §1 "Free collection of a finished panel is reserved for clients aged 75 or older who live alone, or for any client with reduced mobility" -> "Free collection of a finished panel: only clients aged ≥75 who live alone; or only any client with reduced mobility."
- §2 "세탁기 2대만 이용할 수 있습니다" -> "it is allowed to use only 2 washing machines"
- §2 "… 세대만 … 빌릴 수 있습니다" -> "Only a household …, or only a household …, may borrow …"
- §2 "관리사무소에만 제출해 주세요" -> "Submit the completed application form only to the management office."
- §2 "신청서를 1장만 낼 수 있습니다" -> "Each household may submit only 1 application form."
- §3 "Somente Helena Duarte pode aprovar reembolsos." -> "Only Helena Duarte may approve refunds."
- §4 "Nur Luise Krüger darf Rückerstattungen genehmigen." -> "Only Luise Krüger may approve refunds."
- §4 "Kostenlose Abholung ist nur für Kunden über 80 Jahre vorgesehen, die allein leben, oder für jeden Kunden mit eingeschränkter Mobilität." -> "Free collection: only clients >80 years who live alone; or only any client with reduced mobility."
- Conditional "only if" / "somente se" / "nur, wenn" kept as "only if" (§1 x4 incl. held, §3 x2, §4 x1).

15. STANDALONE-DUTY SCOPE:
- §1 "Each move must be made at least 3 days before the original appointment." -> "Each move must be made ≥3 days …" (right after the move permissions)
- §1 "Any request about kiln firing goes to Owen Blake." -> "Any request about kiln firing goes to Owen Blake."
- §1 "A booking request must include …" -> "Any booking request must include …"
- §1 "Every quote must end …" -> "Every quote must end …"
- §3 "Cada mudança deve ser feita …" -> "Each change must be made …" (after the change permission)
- §3 "Um pedido de restauro deve conter …" -> "Any restoration request must contain …"
- §3 "Todo orçamento deve terminar …" -> "Every quote must end …"
- §4 "Jede Verschiebung muss …" -> "Each postponement must be made …" (after the move permission)
- §4 "Ein Reparaturauftrag muss …" -> "Any repair order must contain …"
- §4 "Jeder Kostenvoranschlag muss …" -> "Every quote must end …"
- §4 "Jeder Kunde darf bis zu 3 Ersatzkämme bestellen." -> "Each customer may order ≤3 spare combs."

16. SELF-APPROVAL REFLEXIVE:
§1 (6 -> 6):
- "on your own" (panel-restoration quotes) -> "you may approve on your own"
- "on your own" (leading-repair quotes) -> "you may approve on your own"
- "yourself" (December rush) -> "you may approve yourself"
- "yourself" (Do not answer insurance questions yourself) -> "don't answer yourself"
- "yourself" (call the emergency line) -> "you must call the emergency technician line 555-0148 yourself"
- "themselves" (press a clean cloth) -> "they must press a clean cloth on the cut themselves"
§2 (1 -> 1):
- "주인이 직접 찾아가야 합니다" -> "the owner must collect the items personally"
§3 (5 -> 5):
- "sozinho" (panel quotes) -> "you may approve yourself"
- "sozinho" (tile-cleaning quotes) -> "you may approve yourself"
- "você mesmo" (Não responda você mesmo) -> "don't answer yourself"
- "você mesmo" (deve ligar) -> "you must call the technician emergency line 555-0163 yourself"
- "ele mesmo" -> "he must press a clean cloth on the cut himself"
§4 (5 -> 5):
- "selbst" (Reparaturen) -> "you may approve yourself"
- "selbst" (Restaurierungen) -> "you may approve yourself"
- "nicht selbst" -> "don't answer yourself"
- "Sie selbst" -> "you must call the technician emergency number 555-0187 yourself"
- "er selbst" -> "he himself must leave the workshop and wait in front of the entrance"
Not counted as self-performance markers but kept: "itself" (studio/workshop itself), "próprio/própria", "eigene/ihrerseits", "Customer's own insurer".
"Customer asks to move …: you may move it once" keeps "you" (R32 third bullet) in §1, §3, §4.

17. STRICT IMPERSONAL PERMISSION:
§1 (2 -> 2):
- "Bookings may be moved once." -> "Bookings may be moved once; no actor named."
- "A late collection fee may be charged for at most 5 days." -> "A late collection fee may be charged for ≤5 days; no actor named."
§2 (5 -> 5):
- "1월 14일 오후에는 세탁기 2대만 이용할 수 있습니다" -> "it is allowed to use only 2 washing machines; no actor named"
- "평소처럼 사용하셔도 됩니다" -> "it is allowed to use them as usual; no actor named"
- "이동식 건조대는 세대당 최대 2대까지 빌릴 수 있으며" -> "it is allowed to borrow ≤2 per household; no actor named"
- "건조대 신청은 1월 5일부터 할 수 있습니다" -> "it is allowed to apply from January 5; no actor named"
- "신청서는 경로당에서 받을 수 있고" -> "it is allowed to get them at the 경로당; no actor named"
§3 (1 -> 1):
- "É permitido remarcar uma vistoria uma vez." -> "It is allowed to reschedule an inspection once; no actor named."
§4 (3 -> 3):
- "Es darf eine Lagergebühr von 6 EUR pro Tag für höchstens 5 Tage erhoben werden." -> "A storage fee of 6 EUR/day may be charged for ≤5 days; no actor named."
- "Termine können einmal verschoben werden." -> "Appointments may be moved once; no actor named."
- "Fertige Spieluhren können dienstags bis freitags zwischen 10:00 und 16:00 Uhr abgeholt werden." -> "Finished musical clocks may be collected Tuesday to Friday between 10:00 and 16:00; no actor named."

## Checklist items that needed edits
- Item (b): §2 imperative lines changed to start with the verb ("Take away …", "Submit …", "walk slowly", "Report …").
- No other item differed after the first draft.
