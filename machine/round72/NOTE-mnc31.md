# NOTE-mnc31 (round72)

## Files opened
- /workspace/jordan-context/ailang/machine/round72/dispatch/enc_mnc31.txt
- /workspace/jordan-context/ailang/machine/round72/MNC31-RULES.md
- /workspace/jordan-context/ailang/machine/round72/ENCODER-CHECKLIST-MNC31.md
- /workspace/jordan-context/ailang/machine/round72/originals.txt
No sealed files, questions, baselines, decodes, other payloads or other notes were opened.

Note: the dispatch header names §2 Japanese, §3 Dutch, §4 Swedish, but originals.txt has §2 Korean, §3 Spanish, §4 Polish. Encoded the actual text; language examples from the rules were applied to Korean, Spanish and Polish.

## Tokens (o200k_base)
- originals.txt: 3842
- payload_mnc31.txt: 3055
- saved: 20.48%

## Wording fidelity
### (a) vague quantity
- §2 신청자가 많을 경우 -> "if many apply"
- no other vague quantity words in §1, §3, §4.

### (b) imperatives (original -> payload imperative verb lines)
- §1: 13 original imperatives: Check the studio inbox; send the weekly intake summary; send the condition report; Forward a supplier's request; Forward any request; Never give out; Never send; Never confirm (+ even then never confirm); Refund; call ... yourself (inside "you must call", kept as must); tell the customer; charge nothing; offer 10% off; Do not answer; forward them. Payload keeps each as a verb line (Check / send / Forward / Never / Refund / must call / tell / charge nothing / offer / don't answer / forward). Count match.
- §2 (notice): 6 requests: 이용해 주시기 바랍니다 -> "residents, please use ..."; 제출해 주십시오 -> "Submit the completed application form only ..."; 알려 주시기 바랍니다 -> "Please report ..."; 양해해 주시기 바랍니다 -> "..., please understand"; 협조 부탁드립니다 -> "Please cooperate, residents"; 반드시 적어 -> written as must line (obligation, item c). All kept.
- §3: Revise; anote; Nunca copie; envíe x2; nunca dé; Nunca confirme; Reembolse; diga; No responda; remítalas; no cobre; ofrezca. Payload: Check; log; Never copy; send x2; never give; Never confirm; Refund; tell; don't answer; forward; charge nothing; offer. Match.
- §4: Sprawdzaj; zapisuj; Nigdy nie kopiuj; wyślij x2; nigdy nie podawaj; Nigdy nie potwierdzaj (+ nigdy nie potwierdzaj); Zwróć; powiedzieć (after musisz, kept in must sentence); Nie odpowiadaj; przekaż; zapytaj; Przekaż; nie pobieraj; zaproponuj. Payload keeps verb lines. Match.

### (c) obligations original -> payload "must"
- §1: the move must be made at least 5 days before -> "the move must be made ≥5 days before the booked date"
- §1: Couriers ... must leave them -> "Couriers delivering finished marionettes must leave them in the locked collection cupboard"
- §1: Marionettes left behind must be collected by their owners -> "Marionettes left behind: their owners must collect them, not staff post them"
- §1: The customer must sign the collection slip in person -> "The customer must sign the collection slip in person"
- §1: you must call ... yourself -> "you must call the emergency technician line 0142 555 0188 yourself"
- §1: they must switch off ... themselves -> "they must switch off the main power switch themselves"
- §1: Every repair quote must end -> "Every repair quote must end with the sentence \"This quote is valid for 30 days.\""
- §1: A deposit of more than 300 dollars must be confirmed by Mira Hartwell -> "A deposit >300 dollars: Mira Hartwell must confirm it"
- §1: A booking form must include -> "Any booking form must include ..."
- §2: 반드시 적어 주시기 바랍니다 -> "The application form must state the household head's name, building and unit number, and contact number"
- §3: deben dejarlas -> "Couriers delivering finished machines must leave them in the collection cupboard"
- §3: deben recogerlas sus dueños -> "Forgotten machines: their owners must collect them"
- §3: debe firmar ... en persona -> "The client must sign the collection receipt in person"
- §3: usted mismo debe llamar -> "you must call the technical emergency line 091 555 0164 yourself"
- §3: debe cerrar él mismo -> "they must shut off the main valve themselves"
- §3: Todo presupuesto ... debe terminar -> "Every restoration quote must end with the sentence «...»"
- §3: debe confirmarlo Clara Morel -> "A deposit >250 euros: Clara Morel must confirm it"
- §3: El formulario de reserva debe incluir -> "Any booking form must include ..."
- §4: musi nastąpić -> "Any rescheduling must take place ≥5 days before the booked date"
- §4: muszą zostawić -> "Couriers delivering finished music boxes must leave them ..."
- §4: muszą odebrać ich właściciele -> "Music boxes left by clients: their owners must collect them"
- §4: musi osobiście podpisać -> "The client must personally sign the collection receipt"
- §4: musisz sam zadzwonić -> "you must call the technician emergency number 022 555 0173 yourself"
- §4: klient musi sam zakręcić -> "the client must shut off the main gas valve themselves"
- §4: Każda wycena ... musi kończyć się -> "Every repair quote must end with the sentence „...”"
- §4: musi potwierdzić Anna Zielińska -> "A deposit >300 złoty: Anna Zielińska must confirm it"
- §4: musi zawierać -> "Any order form must include ..."
Obligation counts: §1 9, §2 1, §3 8, §4 8.

### (e) proxy-excluding reflexives
- §1 "the studio itself cancels" -> "only if the studio itself cancels"
- §1 "switch off the main power switch themselves" -> "themselves"
- §1 "sign the collection slip in person" -> "in person"
- §3 "el propio taller la cancela" -> "the workshop itself cancels it"
- §3 "cerrar él mismo" -> "themselves"
- §3 "en persona" -> "in person"
- §4 "pracownia sama ją odwoła" -> "the workshop itself cancels it"
- §4 "przez samą pracownię" -> "by the workshop itself"
- §4 "klient musi sam" -> "themselves"
- §4 "osobiście podpisać" -> "personally"

### (f) indefinite articles on unspecified objects
- §1 "a damaged joint" -> "a damaged joint"; "a window of the studio" -> "a window of the studio"; "a photo of the studio window" -> "a photo"; "a care card, a storage bag, a free stand" kept; "a contact number" kept; "a code for any other door" / "any other door" kept; "a relative" kept.
- §3 "una copia" -> "a copy"; "una tarjeta de cuidados", "una funda", "un soporte gratuito", "una tarjeta de cuidados gratuita", "un número de contacto", "una reparación" -> a/a kept.
- §4 "kopię" -> "a copy"; "kartę pielęgnacji, etui, podstawkę, numer kontaktowy" -> "a care card, a case, a free stand, a contact number".
- §2 Korean has no articles; "1 bundle of clothespins" kept as quantity.

## Threshold inventory
- §1: within 2 / within 4 working days -> within 2 / within 4; up to 3 marionettes -> ≤3; 4 or more -> 4 or more; up to 250 dollars -> ≤250; over 250 dollars -> >250; at least 5 days before -> ≥5; up to 2 photos -> ≤2; aged 75 or older -> ≥75; up to 6 a day -> ≤6; more than 2 -> >2; up to and including 10% -> ≤10%; more than 300 dollars -> >300; before March 1 -> before March 1.
- §2: 1월 5일부터 -> from January 5; 최대 2칸까지 -> ≤2; 만 70세 이상 -> full age ≥70; 만 65세 이상 -> full age ≥65; 만 70세를 초과하는 -> over full age 70; 만 70세인 -> full age 70.
- §3: hasta 3 -> ≤3; 4 o más -> 4 or more; hasta 180 euros -> ≤180; más de 180 -> >180; más de 80 años -> >80; hasta el 10% inclusive -> ≤10%; más de 250 euros -> >250; hasta 2 fotos -> ≤2; antes del 1 de marzo -> before March 1.
- §4: do 3 -> ≤3; 4 lub więcej -> 4 or more; do 200 -> ≤200; powyżej 200 -> >200; co najmniej 5 dni -> ≥5; powyżej 70 lat -> >70; do 4 -> ≤4; więcej niż 2 -> >2; do 10% włącznie -> ≤10%; powyżej 300 -> >300; najwyżej 2 -> ≤2; przed 1 marca -> before March 1.

## Checklist
1. Thresholds: as inventory; inclusive/exclusive kept.
2. OR splits: §1 free return delivery; §2 folding-rack rental; §3 free home pickup; §4 free home pickup — each alternative its own clause. §4 late-fee waiver alternatives kept as "or".
3. Condition actors: "only if the studio itself cancels"; "only if the workshop itself cancels it"; §4 "only if the order was paid in full ... and then the workshop cancels it"; "if the client changes it".
4. Who-asks: customer/client/insurer/owner/caretaker/adjuster kept as subject of trigger lines.
5. Open lists: §3 "como" -> "such as"; §4 "takie jak" -> "such as".
6. Modality: "You should offer/propose" kept as should (§1, §3 Conviene, §4 Warto).
7. Recipients: §1 summary -> Mira Hartwell; condition report -> Owen Pike; send it to that insurer; send the client ≤2 photos; give a visiting courier; forward → Owen Pike / Mira Hartwell. §3 summary -> Clara Morel; report -> Hugo Salas; send it to the insurer; send it to the building owner; give the couriers; tell the client; forward → Clara Morel. §4 summary -> Anna Zielińska; report -> Piotr Mazur; send it to the claims adjuster; send it to the building caretaker; give couriers; write to the client; forward → Anna Zielińska.
8. Reflexives: don't-answer-yourself lines kept as one line with yourself and forward (not in never list); in person / personally on signing; "yourself: may only ..." lines keep only and yourself.
9. Roles: who-is-who lines first in §1, §3, §4 with THE ... NOT THE ...; "any other door" kept.
10. Permissions: §1 original permission verbs: may sign, may confirm, may approve, may move, may be moved, may send, may send photos, may give, may not (relative), may say, may do yourself, may book, may approve discount, may be given, may photograph = 15; payload may/may be/it is allowed: matching 15 (R33 lines counted). §3: puede confirmar, puede aprobar, puede cambiarla, pueden cambiarse, puede enviársela, puede enviárselo, puede dar, no puede, puede decir, puede hacer, puede reservar, puede aprobar, se les puede ofrecer, pueden añadirse, puede pedir = 15; payload 15. §4: możesz potwierdzać, zatwierdzić, przełożyć, mogą być przełożone, przesłać x2, podać, nie może, napisać, rezerwować, zatwierdzić rabat, można zaoferować, można dodać, może poprosić, możesz zrobić = 15; payload 15. §2 everyday: permissions kept with may / "it is allowed to".
11. must kept on obligations (see c). Prohibitions keep verb: never copy, never give, never send, never confirm.
12. Over-limit clauses name item: 4 or more marionettes/machines/music boxes; materials/parts order >N; more walk-in consultations; >2 private demonstrations.
13. No safety rule in parentheses. "without client names" folded.
14. Exclusivity: §1 "applies only to repair bookings" -> only; "reserved for" -> "only clients aged ≥75 ...; or only any client with reduced mobility"; "Refund ... only if" kept. §2 관리사무소에만 -> "only to the management office"; 세대에만 -> "only to households ..."; 세대에 한해 -> "Only households using ... first time"; 세대만 -> "only households ... ≥65; or only households with mobility difficulty"; 두 경우에만 -> "only in the two cases above"; 주민에게만 -> "only to residents over full age 70". §3 solo a citas -> only; reservada -> only ...; or only ...; solo si kept. §4 dotyczy tylko -> only; zastrzeżony -> only ...; or only ...; tylko wtedy kept.
15. Standalone duty: §1 "A booking form must include" -> "Any booking form must include"; §1 "the move must be made" keeps "the" as original is tied with "the". §4 "Przełożenie terminu musi nastąpić" -> "Any rescheduling must take place". §3/§4 forms "must include" -> "Any ... form must include".
16. Self markers original -> payload:
- §1: on your own x2 -> "on your own" x2; yourself (call) -> yourself; themselves -> themselves; yourself (don't answer) -> yourself; yourself (only thing) -> yourself; yourself (book) -> yourself; yourself (discount) -> yourself. Original 8, payload 8. Also in person and "studio itself" kept.
- §2: 직접 -> "themselves". 1 / 1.
- §3: por su cuenta x3 -> "on your own" x3; usted mismo (call) -> yourself; usted mismo (don't answer) -> yourself; usted mismo (only thing) -> yourself; usted mismo (discount) -> yourself; él mismo -> themselves. Original 8, payload 8.
- §4: samodzielnie x6 -> on your own x4 + yourself x2 (don't answer, only thing); sam x2 -> yourself, themselves; osobiście -> personally. Original 9, payload 9.
17. Actorless permissions:
- §1: "Repair bookings may be moved once to another date" -> "...; no actor named"; "New clients may be given one free care card" -> "...; no actor named". 2 / 2.
- §2: 1월 5일부터 할 수 있습니다 -> "it is allowed to apply from January 5; no actor named"; 받을 수 있으며 -> "it is allowed to pick them up ...; no actor named"; 적지 않아도 됩니다 -> "it is allowed not to write it; no actor named". 3 / 3.
- §3: "Las citas de revisión pueden cambiarse una vez" -> "...; no actor named"; "A los clientes nuevos se les puede ofrecer ..." -> "New clients: it is allowed to offer them a free care card; no actor named"; "pueden añadirse" -> "...; no actor named". 3 / 3.
- §4: "mogą być przełożone" -> "...; no actor named"; "można zaoferować" -> "it is allowed to offer ...; no actor named"; "można dodać" -> "it is allowed to add ...; no actor named". 3 / 3.
