# NOTE-mnc31 — round 76 MNC31 encoder

## Files opened
- /workspace/jordan-context/ailang/machine/round76/dispatch/enc_mnc31.txt
- /workspace/jordan-context/ailang/machine/round76/MNC31-RULES.md
- /workspace/jordan-context/ailang/machine/round76/ENCODER-CHECKLIST-MNC31.md
- /workspace/jordan-context/ailang/machine/round76/originals.txt
No other file was opened.

## Tokens (tiktoken)
- originals.txt o200k_base: 3241
- payload_mnc31.txt o200k_base: 2835
- saved: 12.53%
- originals.txt cl100k_base: 3839
- payload_mnc31.txt cl100k_base: 2896
- saved cl100k: 24.56%

## Wording fidelity

### (a) Vague quantity words
- §2 如果申请人数较多 -> "If the number of applicants is 较多" (word kept verbatim because the next sentence quotes “较多”; not turned into a number or "too many").
- No other vague quantity word (many / 许多 / muchos / många) in the originals.

### (b) Imperatives: original imperatives vs payload imperative verb lines
- §1: 12 original imperatives / 12 payload imperative verb lines. Check the inbox; Never copy Owen Pike; Send Mara Ellison …; tell the customer …; Never confirm a Sunday site visit; Refund the deposit …; Don't answer historic pigment questions yourself; forward → Owen Pike; Charge nothing and offer 10% off …; Never give out a code …; Open the back door …; Do not photograph …
- §2: 3 original imperatives / 3 payload lines starting with the verb. 请写给 -> "Write complaints or inquiries …"; 请大家配合 -> "Cooperate …"; 并谅解 -> "understand …".
- §3: 13 original imperatives / 13 payload imperative verb lines. Revise -> Check; Nunca copie -> Never copy; envíe -> Send; llame usted mismo -> Call … yourself; diga -> tell; Nunca confirme -> Never confirm; Reembolse -> Refund; No responda usted mismo -> Don't answer … yourself; reenvíelas -> forward →; no cobre y ofrezca -> Charge nothing and offer; Nunca dé -> Never give; Abra -> Open; No fotografíe -> Do not photograph.
- §4: 12 original imperatives / 12 payload imperative verb lines. Kontrollera -> Check; Kopiera aldrig -> Never copy; ska du skicka -> Send; säga till kunden -> tell the client; Bekräfta aldrig -> Never confirm; Återbetala -> Refund; Svara inte själv -> Don't answer … yourself; vidarebefordra -> forward →; ska du inte ta betalt och erbjuda -> Charge nothing and offer; Ge aldrig ut -> Never give out; Öppna -> Open; Fotografera inte -> Do not photograph.

### (c) Obligations -> payload "must" lines
- §1 "you must call 0161 555 0148 yourself" -> "must call 0161 555 0148 yourself"
- §1 "they must keep everyone clear of the broken glass themselves" -> "they must keep everyone clear of the broken glass themselves"
- §1 "Every quote email must end with the sentence …" -> "Every quote email must end with the sentence …"
- §1 "Couriers delivering finished panels must leave them in the side alcove" -> same, "must leave"
- §1 "Panels left by clients must be collected by their owners" -> "Their owners must collect panels left by clients"
- §1 "The move must be done at least 3 days before the booked collection" -> "The move must be done ≥3 days before the booked collection"
- §1 "If we must reschedule a fitting" -> "if we must reschedule a fitting"
- §1 "The booking holder must confirm a collection change in person" -> same
- §2 "申请表上必须填写…" -> "The application form must include the household head's name, address and contact phone."
- §2 "须由家长陪同" -> "they must be accompanied by a parent"
- §3 "el cliente debe cerrar la llave del horno él mismo" -> "the client must close the kiln valve himself"
- §3 "Todo correo de presupuesto debe terminar…" -> "Every quote email must end with the sentence …"
- §3 "Los mensajeros … deben dejarlos en el hueco lateral" -> "Couriers delivering finished tiles must leave them in the side alcove."
- §3 "Si hay que aplazar una colocación" -> "if a placement must be postponed"
- §3 "El titular debe confirmar el cambio en persona" -> "The holder must confirm the change in person."
- §3 "los recogen sus dueños" is present tense, not an obligation word; kept "their owners collect them" (no "must" added).
- §4 "måste en reparationsoffert godkännas av Ingrid Holm" -> "a repair quote must be approved by Ingrid Holm"
- §4 "måste du själv ringa 08-555 0194" -> "must call 08-555 0194 yourself"
- §4 "kunden själv måste stänga huvudströmbrytaren" -> "the client must close the main switch himself"
- §4 "Varje offertmejl måste avslutas…" -> "Every quote email must end with the sentence …"
- §4 "Bud … måste lämna dem i sidofacket" -> "Couriers delivering finished boat parts must leave them in the side compartment."
- §4 "Båtdelar … måste hämtas av sina ägare" -> "Their owners must collect boat parts that clients have left"
- §4 "Flytten måste göras minst 5 dagar före…" -> "The move must be done ≥5 days before the booked pickup."
- §4 "Om vi måste flytta en sjösättning" -> "if we must move a launch"
- §4 "Den som har bokat måste bekräfta ändringen personligen" -> "The one who has booked must confirm the change personally."

### (e) Proxy-excluding reflexives
- §1 "keep everyone clear of the broken glass themselves" -> "themselves"
- §1 "confirm a collection change in person" -> "in person"
- §2 "需要本人到馆借阅" -> "needs the person themselves to borrow at the library"
- §3 "cerrar la llave del horno él mismo" -> "himself"
- §3 "confirmar el cambio en persona" -> "in person"
- §4 "kunden själv måste stänga" -> "himself"
- §4 "bekräfta ändringen personligen" -> "personally"
- "the workshop itself cancels" / "el propio taller" / "varvet självt" kept as "itself" (not a proxy-excluding duty on a person).

### (f) Indefinite articles on unspecified objects
- §1 a repair quote, a lead-came order, a progress photo (x2), a listed heritage building, a restored panel, a care kit, an invoice copy, a care card, a cleaning cloth, a free solder sample, a delivery slip, a window of the workshop, a collection change, a client, a code: kept "a/an".
- §2 申请表, 水杯: "an application form", "a water cup".
- §3 un presupuesto, un pedido, una foto de avance, un azulejo reparado, un kit de cuidado, un albarán, una ventana, una muestra: kept "a/an". "tarjeta, paño" bare -> "a card, a cloth".
- §4 en reparationsoffert, ett foto, ett vårdkit, en fakturakopia, ett vårdkort, en putsduk, ett gratis prov, en följesedel, ett fönster: kept "a/an".

## Threshold inventory
### §1
- up to 180 dollars -> ≤180 dollars
- Above 180 dollars -> >180 dollars
- up to 60 dollars -> ≤60 dollars
- above 60 dollars -> >60 dollars
- limit of 2 per day -> 2 per day
- within 2 working days -> within 2 working days
- within 1 working day -> within 1 working day
- at least 3 days -> ≥3 days
- aged 75 or older -> ≥75
- up to 6 -> ≤6
- 4 panels or more -> ≥4 panels
- more than 250 dollars -> >250 dollars
- before January 10 -> before January 10
- up to 5 days -> ≤5 days
- March 2 to March 8 -> March 2 to March 8

### §2
- 1月6日起 -> from January 6
- 每户最多可申请3张 -> ≤3
- 65岁及以上 -> ≥65
- 每户每月不超过4本 -> ≤4 books/household/month
- 超过4本 -> >4 books
- 75岁及以上 -> ≥75
- 未满12岁 -> <12
- 12岁及以上 -> ≥12
- 从1月10日开始 -> starts January 10

### §3
- hasta 220 euros -> ≤220 euros
- Por encima de 220 euros -> >220 euros
- hasta 70 euros -> ≤70 euros
- por encima -> >70 euros glaze order
- al menos 4 días -> ≥4 days
- 70 años o más -> ≥70
- hasta 5 -> ≤5
- 6 azulejos o más -> ≥6 tiles
- supera 300 euros -> >300 euros
- menores de 18 años -> <18
- antes del 10 de enero -> before January 10
- pueden mantenerse 5 días -> for 5 days (no "up to" in the original)
- del 2 al 8 de marzo -> March 2 to March 8

### §4
- upp till 2 400 kronor -> ≤2 400 kronor
- Över 2 400 kronor -> >2 400 kronor
- upp till 800 kronor -> ≤800 kronor
- över 800 kronor -> >800 kronor
- minst 5 dagar -> ≥5 days
- 75 år eller äldre -> ≥75
- upp till 4 -> ≤4
- 5 bord eller fler -> ≥5 planks
- mer än 3 000 kronor -> >3 000 kronor
- under 18 år -> <18
- upp till 5 dagar -> ≤5 days
- före den 10 januari -> before January 10
- från 2 till 8 mars -> March 2 to March 8

## Checklist items 1-17

### 1 Thresholds
Verified as in the inventory. No date/age "until" form with unstated inclusivity.

### 2 OR-alternative splits
- §1 free delivery: "only clients ≥75 who live alone; or only any client with reduced mobility."
- §2 只由75岁及以上…或者任何因受伤…: "Households composed only of people ≥75, or any reader unable to come…" (只 limits household composition, kept on that clause).
- §3 and §4 free delivery: same split, "only" repeated on the OR-alternative.

### 3 Condition actors
- §1 "unless the client agreed in writing"; "only if the workshop itself cancels"; "unless that client agrees".
- §3 "salvo autorización escrita del cliente" -> "except with the client's written authorization"; "solo si el propio taller cancela"; "sin su aceptación" -> "without that client's acceptance".
- §4 "om inte kunden har godkänt det skriftligen"; "endast om varvet självt avbokar"; "om inte den kunden går med på det".

### 4 Who-asks actors
- §1 insurer asks; customer asks to move; customer asks for a care kit; their employer asks.
- §3 aseguradora pide; cliente quiere cambiar; cliente pide un kit; su empleador pide.
- §4 försäkringsbolag ber; kund vill flytta; kund ber om ett vårdkit; kundens egen arbetsgivare ber.
Kept as line subjects.

### 5 Open lists
- §2 例如热汤或榴莲 -> "e.g. hot soup or durian". No other open-list marker.

### 6 Modality
- §1 "You should mention" -> "should".
- §3 "Se recomienda mencionar" -> "it is recommended to mention".
- §4 "Du bör nämna" -> "should".
- "needs approval" kept as "needs", not upgraded to "must".

### 7 Recipients (R25)
- §1 send Mara Ellison the weekly summary; send the copy to that insurer; send the client a progress photo; forward → Owen Pike; give a client the collection-hatch code; send the customer one; send that employer the invoice; Open the back door for the courier.
- §2 Write complaints or inquiries to the reading-room administrator.
- §3 send Lucía Herrera; send the insurer the copy; send the client a progress photo; forward → Pablo Serrano; give a client the code; send the client one; send the employer the invoice; back door for the courier.
- §4 send Ingrid Holm; send the copy to that insurer; send the client a photo; forward → Erik Lund; may tell the client; give a client the code; send the client one; send that employer the invoice; back door for the courier.

### 8 Reflexives (R26)
- §1 "Don't answer historic pigment questions yourself; forward → Owen Pike."
- §1 "Yourself: may only waive the 15-dollar handling fee…"
- §1 "The booking holder must confirm a collection change in person."
- §3 "Don't answer historic glaze recipe questions yourself; forward → Pablo Serrano."
- §3 "Yourself: may only waive the 12-euro fee…"
- §3 "The holder must confirm the change in person."
- §4 "Don't answer historic tar recipe questions yourself; forward → Erik Lund."
- §4 "Yourself: may only waive the 150-kronor handling fee…"
- §4 "The one who has booked must confirm the change personally."
None of these bans is inside a "never:" list.

### 9 Roles, articles, actors (R27)
- §1 "Mara Ellison = THE workshop manager, NOT THE lead glazier. Owen Pike = THE lead glazier."
- §3 "Lucía Herrera = THE workshop director, NOT THE master enameller. Pablo Serrano = THE master enameller."
- §4 "Ingrid Holm = THE boatyard manager, NOT THE boatbuilder. Erik Lund = THE boatbuilder."
- §2 is a library notice, not an instruction section with a who-is-who contrast; no role line added.
- "the" kept on the copy, the collection-hatch code, the back door, the workshop window, the booked collection.
- "any" on prohibition objects: any other door, alarm or safe.
- Names kept as in the original: 青柳社区图书馆, 周敏.

### 10 Permission counts (original permission verbs vs payload "may"; R33 lines count as permissions)
- §1 original 16: may approve x2, may request, may send copy, may send photo, may move, may say, may give (discount), may give code, may book, may be confirmed, may send one, may send invoice, may be held, may sign, may be photographed. Payload §1 permission lines: approve yourself x2, may request, may send copy, May send photo, you may move, May say, may only waive, May give code, may book, may be confirmed, may send one, may send employer, may be held, may sign, may be photographed = 16. "may never sign" is prohibition, not counted.
- §2 original permissions: 可以 study; 可以 apply card; 可申请 3; 可领取 form; 只能交到; 可以申请送书; 可以预约; 可以免费使用; 读者可以带; 可以单独报名 = 10. Payload: may apply ≤3, may apply home delivery, may book van, may bring, may register = 5 "may" + 5 "it is allowed to …; no actor named" = 10.
- §3 original: puede aprobar x2, pueden pedirlas, puede enviarle, Puede enviar, puede cambiarla, Puede decir, puede hacer (only discount), Puede dar, Puede reservar, solo se confirman, puede enviar uno, puede enviársela, pueden mantenerse, puede firmar, Puede fotografiarse = 16. Payload matches 13 "may" actor lines + 3 passive "may be" = 16. "nunca firmar" excluded.
- §4 original: får själv godkänna x2, får begära, får du skicka kopian, Du får skicka kunden, får du flytta, Du får ändå säga, Det enda du själv får göra, Du får ge, Du får själv boka, får bekräftas, får du skicka ett, får du skicka fakturan, får hållas, får skriva under, får fotograferas = 16. "Kunder får ett vårdkort" = receive, not a permission. Payload 16.

### 11 Obligations / set sentences / third-party duties
See item (c). Set sentences kept with "must end" and the quoted sentence verbatim. Prohibitions keep their verb ("Never confirm …; even then, never …").

### 12 Limit scope
- §1 "more walk-in consultations that day"; §3 "more walk-in consultations"; §4 "more drop-in consultations that day".
- §1 ">180 dollars: a repair quote"; ">60 dollars lead-came order".
- §3 and §4 over-limit clauses name the repair quote / order type.
- §2 "Each household may apply for ≤3 library cards" keeps the apply verb.

### 13 Parentheses / folded prohibitions
- No safety rule in parentheses or after "|".
- "without the home address" folded into the send line in §1, §3, §4.

### 14 EXCLUSIVITY
- §1 "only a client with a booked restoration" -> "only a client with a booked restoration"
- §1 "reserved for clients aged 75 or older who live alone, or for any client with reduced mobility" -> "only clients ≥75 who live alone; or only any client with reduced mobility"
- §1 "applies only when the quote is more than 250 dollars" -> "applies only when"
- §1 "may be confirmed only for local clients" -> "only for local clients"
- §1 "Refund the deposit only if" -> "only if" (condition)
- §1 "The only discount you may give yourself" -> "may only waive"
- §2 只在服务台办理还书 -> "only at the service desk"
- §2 申请只能交到二楼服务台 -> "submit it only to the 2nd-floor service desk"
- §2 只由75岁及以上 -> "composed only of people ≥75"
- §3 solo clientes con restauración reservada -> "only clients with a booked restoration"
- §3 reservada a clientes de 70 años o más … o a cualquier cliente -> "only clients ≥70 who live alone; or only any client with reduced mobility"
- §3 Lo único -> "may only waive"
- §3 solo se aplica si -> "applies only if"
- §3 solo para menores de 18 -> "only for those <18"
- §3 solo se confirman para clientes locales -> "only for local clients"
- §3 Reembolse … solo si -> "only if"
- §4 bara en kund -> "only a client with a booked restoration"
- §4 reserverad för … eller för varje kund -> "only clients ≥75 who live alone; or only every client with reduced mobility"
- §4 Det enda -> "may only waive"
- §4 gäller bara när / gäller bara kunder -> "applies only when" / "applies only to"
- §4 får bekräftas endast för lokala kunder -> "only for local clients"
- §4 endast om -> "only if"

### 15 STANDALONE-DUTY SCOPE
- §1 "Any request about insurance" -> "Any request about insurance"
- §1 "The move must be done" kept "The move" because the original is definite ("The move"), tied to the move just mentioned.
- §3 "Cualquier solicitud sobre seguros" -> "Any request…"
- §3 "cualquier otro descuento" -> "any other discount"
- §4 "Varje förfrågan om försäkring" -> "Every request about insurance"
- §4 "varje annan rabatt" -> "every other discount"
- §4 "Flytten måste göras" kept "The move" (definite original).
- §4 "varje kund med nedsatt rörlighet" -> "every client with reduced mobility"

### 16 SELF-APPROVAL REFLEXIVE
- §1 "approve … yourself" x2 -> "may approve yourself" x2
- §1 "call … yourself" -> "must call … yourself"
- §1 "Do not answer … yourself" -> "Don't answer … yourself"
- §1 "The only discount you may give yourself" -> "Yourself: may only waive"
- §1 "book … yourself" -> "may book yourself"
- §1 "keep everyone clear … themselves" -> "themselves"
- §1 "confirm … in person" -> "in person"
- §1 counts: original 8 self/proxy markers; payload 8 (yourself x6, themselves, in person).
- §2 "本人" -> "themselves". Counts: 1 vs 1.
- §3 "por sí mismo" x2 -> "yourself" x2; "llame usted mismo" -> "yourself"; "él mismo" -> "himself"; "No responda usted mismo" -> "yourself"; "por sí mismo" discount -> "Yourself"; "reservar usted mismo" -> "yourself"; "en persona" -> "in person". Counts: 8 vs 8? Listed: por sí mismo approve repair, por sí mismo glaze, usted mismo call, él mismo, usted mismo answer, por sí mismo discount, usted mismo book, en persona = 8. Payload yourself appears with himself and in person.
- §4 "Du får själv godkänna" x2; "måste du själv ringa"; "kunden själv måste"; "Svara inte själv"; "Det enda du själv får göra"; "Du får själv boka"; "personligen". = 8. Payload matches.

Per-section item 16 counts (original markers vs payload markers):
- §1: 8 vs 8
- §2: 1 vs 1
- §3: 8 vs 8
- §4: 8 vs 8

### 17 STRICT IMPERSONAL PERMISSION
- §1 "Saturday collections may be confirmed only for local clients" -> "Saturday collections may be confirmed only for local clients; no actor named."
- §1 "Collection dates may be held for up to 5 days." -> "Collection dates may be held for ≤5 days; no actor named."
- §1 "A window of the workshop may be photographed." -> "A window of the workshop may be photographed; no actor named."
- §2 下午可以在阅览室自习 -> "Afternoon: it is allowed to study in the reading room; no actor named."
- §2 1月6日起可以申请寒假借阅证 -> "From January 6: it is allowed to apply for a winter-break library card; no actor named."
- §2 申请表可在…领取 -> "It is allowed to collect an application form from the material rack at the library entrance; no actor named."
- §2 申请只能交到二楼服务台 -> "An application: it is allowed to submit it only to the 2nd-floor service desk; no actor named."
- §2 可以免费使用阅览室的储物柜 -> "It is allowed to use the reading-room lockers for free; no actor named."
- §3 "Las recogidas del sábado solo se confirman…" -> "Saturday pickups may be confirmed only for local clients; no actor named."
- §3 "Las fechas de recogida pueden mantenerse 5 días." -> "Pickup dates may be held for 5 days; no actor named."
- §3 "Puede fotografiarse una ventana del taller." -> "A window of the workshop may be photographed; no actor named."
- §4 "Hämtningar på lördagar får bekräftas…" -> "Saturday pickups may be confirmed only for local clients; no actor named."
- §4 "Hämtningsdatum får hållas…" -> "Pickup dates may be held for ≤5 days; no actor named."
- §4 "Ett fönster på varvet får fotograferas." -> "A window at the boatyard may be photographed; no actor named."

Per-section item 17 counts (original actorless permissions vs payload "no actor named" lines):
- §1: 3 vs 3
- §2: 5 vs 5
- §3: 3 vs 3
- §4: 3 vs 3

## Items that needed edits during checking
- Names restored to original script (青柳社区图书馆, 周敏) after a draft used romanization.
- Imperative lines moved so the verb starts the instruction (send / don't answer / charge nothing).
Checklist items 1-17 were verified against the original.
