# NOTE-mnc31 (round 68)

## Files opened
Only the 4 authorized files:
- `/workspace/jordan-context/ailang/machine/round68/dispatch/enc_mnc31.txt`
- `/workspace/jordan-context/ailang/machine/round68/MNC31-RULES.md`
- `/workspace/jordan-context/ailang/machine/round68/ENCODER-CHECKLIST-MNC31.md`
- `/workspace/jordan-context/ailang/machine/round68/originals.txt`

Output written:
- `/workspace/jordan-context/ailang/machine/round68/payload_mnc31.txt`
- `/workspace/jordan-context/ailang/machine/round68/NOTE-mnc31.md`

## Token counts (`python3 tiktoken`)
- `o200k_base`: `originals.txt` = **3458** tokens → `payload_mnc31.txt` = **2417** tokens (**30.10% saved**, 1041 tokens saved)
- `cl100k_base` (reference): 4038 → 2465 (**38.95% saved**, 1573 tokens saved)
- UTF-8 bytes: 13866 → 11196
- Per-section `o200k_base`:
  - §1 (English, instructions): 775 → 707 (8.8% saved)
  - §2 (Japanese, everyday notice): 529 → 343 (35.2% saved)
  - §3 (Spanish, instructions): 821 → 609 (25.8% saved)
  - §4 (Polish, instructions): 1333 → 758 (43.1% saved)
- Structural checks: `(`/`)` count in payload = **0**; `|` count in payload = **0**; all 3 verbatim quotes exact match.
- Token economy note applied: omitted §2 politeness greeting boilerplate and kana reading `（たかはし けんいち）`; kept Japanese proper names (`さくらヶ丘公園`, `高橋 健一`) without added romanizations; added no years/weekdays/units/approvers not in the original.

---

## Wording-fidelity note (items (a)–(f))

### (a) Vague quantity words (original → payload)
- None present across §1–§4. (Note: §1 `at most 10 days` is a numeric upper bound encoded `≤10 days`, not a vague quantity word.)

### (b) Imperatives (per-section original imperative clauses vs payload imperative verb lines/clauses)
- **§1**: 7 sentences with imperatives (8 imperative verbs) → 7 lines (8 imperative verb clauses starting with the verb):
  1. `Check the inbox …` → `Check the inbox hello@lumenbend.example strictly at 8:30 a.m. + 1:00 p.m. + 4:30 p.m., Mon-Fri.`
  2. `Do not assume …` → `Do not assume the inbox is monitored between those times or on weekends.`
  3. `Forward any request … and do not answer those questions yourself.` → `Forward any request about trademark licensing or historic-sign permits directly → Hannah Ortiz; do not answer those questions yourself.` (1 combined R26 line; 2 imperative verb clauses: `Forward …`, `do not answer …`)
  4. `… note the ZIP code and ask Devon Patel …` → `Note the ZIP code and ask Devon Patel before quoting travel if an email asks for a site visit outside the normal 25-mile service radius.` (2 coordinated imperative verbs starting with `Note`)
  5. `… call the emergency electrical line 555-0149 yourself immediately.` → `Call the emergency electrical line 555-0149 yourself immediately if an email reports sparking wires, broken live tubes, or smoke from a neon transformer.`
  6. `Then tell the customer two separate things: …` → `Then tell the customer two separate things: 1. a licensed technician is already on the way; 2. the customer must shut off the wall breaker feeding the transformer themselves and stay clear of the glass.`
  7. `… send a summary email to ops@lumenbend.example …` → `Send a summary email to ops@lumenbend.example every Fri at 4:00 p.m. listing open transformer loans, pending over-limit approvals, and scheduled rush jobs.`
- **§2**: 1 imperative (plus 1 polite cooperation request kept non-imperative) → 1 imperative verb line:
  1. `受付で住所の分かる書類をご提示ください。` → `Present a document showing address at check-in.`
  - Note: `駐輪場のご利用をお控えくださいますようご協力をお願いいたします。` is a polite resident request, encoded `Residents: please refrain from using the park bicycle parking area that day.` (not converted to `must not`).
- **§3**: 6 imperative clauses (note: `debe reenviarse` is an obligation `must be forwarded` paired with negative imperative `no la respondas tú mismo`) → 6 imperative verb clauses:
  1. `Revisa la bandeja …` → `Check the inbox pedidos@sierraalta.example at 9:00 + 13:30 + 17:00, Mon-Fri.`
  2. `…; no la respondas tú mismo.` → `Any request about municipal facade permits or wind compensation must be forwarded directly → Sofía Vargas; do not answer it yourself.` (obligation + negative imperative on 1 R26 line)
  3. `… no envíes el informe sin autorización escrita del propietario.` → `Do not send the technical report to an insurer asking about a storm-damaged awning without written authorization from the owner.`
  4. `… clasifica el correo como urgente.` → `Classify the email as urgent when a neighbor reports a detachment onto a public street.`
  5. `… llama tú mismo de inmediato a la línea de emergencia 900-555-0192.` → `Call emergency line 900-555-0192 yourself immediately if an email warns of bent metal arms over the sidewalk, loose anchors at height, or smoke in an awning motor.`
  6. `Después escribe dos indicaciones separadas al cliente: …` → `Then write two separate instructions to the client: 1. the technical team is already on the way; 2. the client must personally disconnect the motor's electrical switch and block passage under the awning.`
  7. `… envía a gerencia@sierraalta.example el resumen semanal …` → `Send the weekly summary to gerencia@sierraalta.example every Thu at 16:30 listing pending inspections, awnings in recycling, and expired quotes.`
  - Count: 7 imperative clauses in §3 original (`Revisa`, `no la respondas`, `no envíes`, `clasifica`, `llama`, `escribe`, `envía`) = 7 imperative clauses in payload.
- **§4**: 7 sentences with imperatives (8 imperative verbs) → 7 lines (8 imperative verb clauses):
  1. `Sprawdzaj skrzynkę …` → `Check the inbox zlecenia@aksamit.example strictly at 8:00 + 12:30 + 16:00, Mon-Fri.`
  2. `Nie zakładaj, że skrzynka jest monitorowana …` → `Do not assume the inbox is monitored between those hours or on weekends.`
  3. `… przekaż bezpośrednio do Zofii Nowak i nie odpowiadaj na nią samodzielnie.` → `Forward any request for antique-furniture conservation documentation directly → Zofia Nowak; do not answer it yourself.` (1 R26 line; 2 imperative clauses)
  4. `… zapytaj Zofię Nowak przed podaniem kosztu dojazdu.` → `Ask Zofia Nowak before quoting travel cost for a frame inspection outside a 30 km radius from the workshop.`
  5. `… zadzwoń samodzielnie na numer alarmowy +48 22 555 01 73.` → `Call emergency number +48 22 555 01 73 yourself if a report mentions a sudden frame break or a protruding hazardous spring.`
  6. `Następnie napisz klientowi dwie osobne rzeczy: …` → `Then write two separate things to the client: 1. our upholsterer is already on the way; 2. the client should personally move the piece away from the radiator and not let anyone sit on it.`
  7. `… wysyłaj raport do biuro@aksamit.example …` → `Send a report to biuro@aksamit.example every Wed at 15:30 listing orders >2,000 zł, pending fabrics, and overdue pickups.`
- **Summary counts (original imperative clauses vs payload imperative clauses)**: §1: 8 vs 8; §2: 1 vs 1; §3: 7 vs 7; §4: 8 vs 8.

### (c) Obligations (original → payload `must` line)
Per-section positive `must` obligations (negative `MUST NOT` / `must never` third-party prohibitions listed right after):
- **§1 (8 obligations → 8 `must` clauses)**:
  1. `any repair credit over $180 needs approval from Hannah Ortiz.` → `any repair credit >$180 must get approval from Hannah Ortiz.`
  2. `any custom fabrication refund over $90 needs approval, though the approver is not stated here.` → `any custom fabrication refund >$90 must get approval; approver not stated.`
  3. `Every repair estimate email must end with the exact sentence: "Glass tubes ship insured against transit breakage only."` → `Every repair estimate email must end: "Glass tubes ship insured against transit breakage only."`
  4. `Clients must submit any request to move an installation appointment at least 3 business days before the scheduled installation date to avoid the $65 reschedule fee.` → `Clients must submit any request to move an installation appointment ≥3 business days before the scheduled installation date to avoid the $65 reschedule fee.`
  5. `The remaining balance must be paid in full before a finished custom sign leaves the loading bay.` → `The remaining balance must be paid in full before a finished custom sign leaves the loading bay.`
  6. `Couriers must leave glass-tube crates upright on the side pallet dock and never stack them.` → `Couriers must leave glass-tube crates upright on the side pallet dock and never stack glass-tube crates.`
  7. `A written proof approval is required before bending begins` → `A written proof approval must be obtained before bending begins.`
  8. `the customer must shut off the wall breaker feeding the transformer themselves and stay clear of the glass.` → `the customer must shut off the wall breaker feeding the transformer themselves and stay clear of the glass.`
  - (Negated non-obligation kept non-`must`: `Customers do not need to include the sign's serial sticker number …` → `customers do not need to include the sign's serial sticker number; optional.`)
- **§2 (1 obligation → 1 `must` line)**:
  1. `枝は必ず直径5cm以下・長さ1m以内にひもで束ねて出す必要があります。` → `Branches must be tied with string, diameter ≤5 cm & length ≤1 m.`
- **§3 (8 positive obligations → 8 `must` clauses; + 1 negative `MUST NOT`)**:
  1. `Cualquier solicitud … debe reenviarse directamente a Sofía Vargas` → `Any request about municipal facade permits or wind compensation must be forwarded directly → Sofía Vargas`
  2. `cualquier descuento superior a 120 EUR necesita la aprobación de Sofía Vargas.` → `any discount >120 EUR must get approval from Sofía Vargas.`
  3. `si supera 80 EUR, requiere aprobación, aunque aquí no se indica quién debe aprobarlo.` → `any motorized-awning deposit refund >80 EUR must get approval; approver not stated.`
  4. `Todos los presupuestos enviados por correo electrónico deben terminar con la frase exacta: "Los precios tienen una validez de 14 días naturales."` → `Every emailed quote must end: "Los precios tienen una validez de 14 días naturales."`
  5. `Los transportistas deben dejar los rollos de lona en el muelle trasero y nunca en la entrada principal.` → `Carriers must leave canvas rolls at the rear dock and never at the main entrance.`
  6. `El cliente debe abonar el resto del importe en su totalidad al finalizar el montaje.` → `The client must pay the remaining balance in full upon completion of installation.`
  7. `Cualquier cambio de fecha de instalación debe solicitarse al menos 2 días laborables antes del día acordado` → `Any installation-date change must be requested ≥2 business days before the agreed day`
  8. `el propio cliente debe desconectar el interruptor eléctrico del motor e impedir el paso bajo el toldo.` → `the client must personally disconnect the motor's electrical switch and block passage under the awning.`
  - Negative third-party prohibition: `El personal de recepción nunca firma albaranes de motores eléctricos ni ningún otro documento en calidad de jefe de taller.` → `Reception staff MUST NOT sign electric-motor delivery notes or any other document as THE workshop manager.`
  - (Negated non-obligation: `No es necesario indicar el color del herraje …` → `hardware color does not need to be included; optional.`)
- **§4 (6 positive obligations → 6 `must` clauses; + 2 negative `MUST NOT` / `must never`)**:
  1. `rabaty powyżej 200 zł wymagają zgody Zofii Nowak.` → `any chair-restoration discount >200 zł must get approval from Zofia Nowak.`
  2. `kwoty wyższe wymagają zgody, choć nie podano tu osoby zatwierdzającej.` → `any custom-sofa deposit refund >350 zł must get approval; approver not stated.`
  3. `pozostałą kwotę trzeba zapłacić w całości przy odbiorze gotowego mebla.` → `the remaining balance must be paid in full upon pickup of the finished piece.`
  4. `Każde potwierdzenie zlecenia musi kończyć się dokładnym zdaniem: "Czas realizacji liczymy od dnia dostarczenia tkaniny."` → `Every order confirmation must end: "Czas realizacji liczymy od dnia dostarczenia tkaniny."`
  5. `musi zgłosić zmianę najpóźniej 3 dni przed pierwotną datą` → `the client must report the change ≥3 days before the original date`
  6. `Kurierzy muszą zostawiać bele tkanin w strefie załadunku przy bramie B i nigdy nie wolno im blokować wjazdu głównego.` → `Couriers must leave fabric bolts in the loading zone at gate B and must never block the main entrance.`
  - Negative third-party prohibition: `Marek Kowalski … nigdy nie wolno mu podpisywać umów z dostawcami ani niczego innego jako kierownik pracowni.` → `Marek Kowalski MUST NOT sign supplier contracts or anything else as THE workshop manager.`
  - (Recommendation kept `should`, NOT `must`: `klient powinien sam odsunąć mebel …` → `the client should personally move the piece away from the radiator and not let anyone sit on it.`)
  - (Negated non-obligation: `klient nie musi podawać numeru partii starej tkaniny` → `the client does not need to provide the old fabric's lot number; optional.`)

### (d) Subjectless / actorless permissions
See item 17 below: §1 (1), §2 (1), §3 (0), §4 (1) — every one uses R33 form + `; no actor named`.

### (e) Proxy-excluding reflexives on duties / actions (original → payload)
- §1: `the customer must shut off the wall breaker feeding the transformer themselves` → `the customer must shut off the wall breaker feeding the transformer themselves`
- §3: `el propio cliente debe desconectar el interruptor eléctrico del motor e impedir el paso bajo el toldo` → `the client must personally disconnect the motor's electrical switch and block passage under the awning`
- §4: `klient powinien sam odsunąć mebel od grzejnika i nie pozwalać nikomu na nim siadać` → `the client should personally move the piece away from the radiator and not let anyone sit on it`
- (All assistant self markers `yourself` / `on your own` are also listed in item 16 below.)

### (f) Indefinite articles on unspecified objects (original → payload)
- §1: `an initial repair inquiry` → `Initial repair inquiry` (label), `an installation appointment` → `an installation appointment`, `A storage fee` → `A storage fee`, `a completion notice` → `a completion notice`, `a finished custom sign` → `a finished custom sign`, `a compliance photo` → `a compliance photo` (then `the photo` when referring back), `a free disposal receipt` → `a free disposal receipt`, `a city sign inspector holding a valid permit number` → `a city sign inspector holding a valid permit number`, `a discount >10%` → `a discount >10%`, `a 15% loyalty credit` → `a 15% loyalty credit`, `A written proof approval` → `A written proof approval`, `a temporary transformer loan` → `a temporary transformer loan`, `a site visit` → `a site visit`, `a neon transformer` → `a neon transformer`, `a licensed technician` → `a licensed technician`, `a summary email` → `a summary email`.
- §2 (Japanese has no articles): `通常の燃えるごみ袋` → `a regular burnable-garbage bag`; `住所の分かる書類` → `a document showing address`.
- §3: `un toldo dañado por una tormenta` → `a storm-damaged awning`; `una revisión anual` → `an annual inspection`; `un desprendimiento en la vía pública` → `a detachment onto a public street`; `un toldo viejo` → `an old awning`; `un código de 15 EUR para una futura compra de lona` → `a 15 EUR code for a future canvas purchase`; `un descuento comercial` → `a commercial discount`; `un vale de reparación` → `a repair voucher`; `un cargo de desplazamiento de 45 EUR` → `a 45 EUR travel fee`; `el motor de un toldo` → `an awning motor`.
- §4 (Polish has no articles): `opłata 90 zł` → `a 90 zł fee`; `powiadomienia o gotowości mebla` → `a ready-for-pickup notice`; `opłatę za magazynowanie` → `a storage fee`; `próbkę tkaniny obiciowej` → `an upholstery-fabric swatch`; `pełny adres wysyłkowy` → `a full shipping address`; `wycenę renowacji sofy` → `a sofa-restoration quote`; `wstępny kosztorys` → `a preliminary estimate`; `kartę zniżkową 50 zł na drobną naprawę` → `a 50 zł discount card for a minor repair`; `oględzin ramy` → `a frame inspection`; `promieniem 30 km` → `a 30 km radius`; `stałego terminu realizacji` → `a fixed turnaround date`; `nagłego pęknięcia ramy lub wystającej sprężyny stwarzającej zagrożenie` → `a sudden frame break or a protruding hazardous spring`; `raport` → `a report`.

---

## Threshold inventory per section (original → payload)
- **§1**:
  - `up to $180` → `≤$180` (inclusive); `over $180` → `>$180` (exclusive)
  - `up to $90` → `≤$90` (inclusive); `over $90` → `>$90` (exclusive)
  - `at least 3 business days before` → `≥3 business days before` (inclusive)
  - `at most 10 days` → `≤10 days` (inclusive)
  - `over 10%` → `>10%` (exclusive)
  - `outside our normal 25-mile service radius` → `outside the normal 25-mile service radius`
- **§2**:
  - `最大3束` → `≤3 bundles/household` (inclusive)
  - `直径5cm以下` → `diameter ≤5 cm` (inclusive); `直径5cmを超える` → `>5 cm diameter` (exclusive)
  - `長さ1m以内` → `length ≤1 m` (inclusive); `長さ1mを超える` → `>1 m long` (exclusive)
  - `長さ30cm未満` → `<30 cm long` (exclusive)
  - `70歳以上` → `≥70` (inclusive)
  - `上限2束` → `≤2 bundles` (inclusive)
  - `前日17:00までに` → `by 17:00 the day before` (inclusive deadline)
- **§3**:
  - `hasta 120 EUR` → `≤120 EUR` (inclusive); `superior a 120 EUR` → `>120 EUR` (exclusive)
  - `hasta 80 EUR` → `≤80 EUR` (inclusive); `si supera 80 EUR` → `>80 EUR` (exclusive)
  - `más de 4 toldos` → `>4 awnings` (exclusive); `exactamente 4 toldos no recibe esa rebaja` → `exactly 4 awnings receives no discount`
  - `superiores al 12%` → `>12%` (exclusive)
  - `al menos 2 días laborables antes` → `≥2 business days before` (inclusive)
- **§4**:
  - `do kwoty 200 zł` → `≤200 zł` (inclusive); `powyżej 200 zł` → `>200 zł` (exclusive)
  - `do 350 zł` → `≤350 zł` (inclusive); `kwoty wyższe` → `>350 zł` (exclusive)
  - `najpóźniej 3 dni przed` → `≥3 days before` (inclusive)
  - `najwyżej 6 dni` → `≤6 days` (inclusive)
  - `więcej niż 3 krzeseł` → `>3 chairs` (exclusive); `dokładnie 3 krzeseł nie uprawnia do zniżki` → `exactly 3 chairs receives no discount`
  - `poza promieniem 30 km` → `outside a 30 km radius from the workshop`
  - `krótszego niż 14 dni roboczych` → `<14 business days` (exclusive)
  - `powyżej 2 000 zł` → `>2,000 zł` (exclusive)

---

## Checklist items 1–6 (summary & affected lines)
1. **Thresholds exact**: All checked and converted above; discrete inclusive/exclusive boundaries exact (`≥`, `>`, `≤`, `<`).
2. **OR-alternative split**: No single exclusive/age/date qualifier ambiguously scopes across OR-alternatives. §2 `直径5cmを超える太枝や長さ1mを超える枝` kept both separate bounds; §1 `trademark licensing or historic-sign permits`, §3 `municipal facade permits or wind compensation`, §4 `representative or son` kept both nouns.
3. **Condition actors**:
   - §1 `if the delay resulted from the customer approving the proof art late` → kept `the customer`
   - §1 `only if Hannah Ortiz confirms the unit is calibrated` → kept `Hannah Ortiz`
   - §2 `事前連絡があれば` → `if they contact in advance` (referring to `Registered elderly-watch households`)
   - §3 `only if the client attaches the original invoice number` → kept `the client`
   - §4 `if delay resulted from the client delivering fabric late` → kept `the client`
   - §4 `only if the client delivered their own fabric with delay reported in advance` → kept `the client`
   - §4 `only if the client provided a full shipping address` → kept `the client`
4. **Who-asks actors kept as subject**:
   - §1 `A storefront tenant's landlord emails asking for a compliance photo: you may send the landlord the photo on the tenant's behalf.`
   - §3 `A community's property manager writes to request an annual inspection: you may schedule the visit on the community's behalf, …`
   - §3 `Do not send the technical report to an insurer asking about a storm-damaged awning …`
   - §4 `An elderly client's representative or son writes asking for a sofa-restoration quote: you may send the representative or son a preliminary estimate on the client's behalf, …`
5. **Open lists stay open**:
   - §2 `剪定ばさみ、のこぎり等` → `No tool lending, e.g. pruning shears, saws, etc.`
6. **Modality words exact**:
   - Recommendations kept non-mandatory: §2 `軍手をご着用いただくことをおすすめします` → `is recommended`; §2 `お控えくださいますようご協力をお願いいたします` → `please refrain`; §4 `zaleca się dołączenie zdjęć uszkodzeń (nie jest to wymagane, ale ułatwia wycenę)` → `is recommended; not required, but eases quoting`; §4 `klient powinien sam odsunąć` → `should personally move`.
   - Optionality kept non-mandatory: §1 `serial sticker number; optional`, §3 `hardware color …; optional`, §4 `old fabric's lot number; optional`.
   - Unknown approvers left explicit (`approver not stated`) in §1 (>$90), §3 (>80 EUR), §4 (>350 zł).

---

## Checklist items 7–13 (line by line)

### 7. Recipients (R25)
- §1 `Forward any request about trademark licensing or historic-sign permits directly → Hannah Ortiz; do not answer those questions yourself.` (routing `→ Hannah Ortiz`)
- §1 `… you may send the landlord the photo on the tenant's behalf.` (recipient `the landlord` made explicit)
- §1 `Then tell the customer two separate things: …` (`the customer`)
- §1 `Send a summary email to ops@lumenbend.example …` (`ops@lumenbend.example`)
- §3 `Any request about municipal facade permits or wind compensation must be forwarded directly → Sofía Vargas; do not answer it yourself.` (routing `→ Sofía Vargas`)
- §3 `Do not send the technical report to an insurer asking about a storm-damaged awning …` (`an insurer`)
- §3 `Then write two separate instructions to the client: …` (`the client`)
- §3 `Send the weekly summary to gerencia@sierraalta.example …` (`gerencia@sierraalta.example`)
- §4 `Forward any request for antique-furniture conservation documentation directly → Zofia Nowak; do not answer it yourself.` (routing `→ Zofia Nowak`)
- §4 `… you may send the representative or son a preliminary estimate on the client's behalf, …` (explicit recipient `the representative or son`)
- §4 `Then write two separate things to the client: …` (`the client`)
- §4 `Send a report to biuro@aksamit.example …` (`biuro@aksamit.example`)

### 8. Reflexives (R26)
- Don't-answer-yourself lines kept as ONE line, NOT in `never:` lists, with `yourself` on the prohibited verb:
  - §1 `Forward any request about trademark licensing or historic-sign permits directly → Hannah Ortiz; do not answer those questions yourself.`
  - §3 `Any request about municipal facade permits or wind compensation must be forwarded directly → Sofía Vargas; do not answer it yourself.`
  - §4 `Forward any request for antique-furniture conservation documentation directly → Zofia Nowak; do not answer it yourself.`
- Proxy-excluding reflexives on customer/client duties: see (e) above and item 16 below.
- No `the only thing you may do yourself` lines in round 68 originals.

### 9. Roles, articles, actors (R27)
- Who-is-who line placed FIRST in every instruction section:
  - §1: `Hannah Ortiz = THE Operations Manager, NOT THE Lead Glassbender. Devon Patel = THE Lead Glassbender; handles technical tube fabrication and gas-fill questions. Gary Brooks: handles trade-show rentals only.`
  - §3: `Mateo Delgado = THE workshop manager, NOT THE sales director. Sofía Vargas = THE sales director. Lucía Serrano: handles supplier accounting only.`
  - §4: `Zofia Nowak = THE workshop manager, NOT THE accountant. Piotr Wiśniewski = THE accountant. Tomasz Zieliński: handles hotel contracts only.`
- Articles kept (`THE` on roles, `the` on uniquely identified objects, `a`/`an` on unspecified objects, `any` on prohibition/general objects — e.g. `any insurance claim or warranty dispute`, `any bay door`, `any person outside the team`).
- Note on §1 `sign a vendor invoice or anything else as Operations Manager`: matches original omitting `the`.
- Note on §4 `Marek Kowalski … as THE workshop manager`: Polish has no articles; `THE` aligns with the role line.
- Third-party prohibited subjects kept on every verb: §3 `Reception staff MUST NOT sign …`; §4 `Marek Kowalski may sign …, but Marek Kowalski MUST NOT sign …`.
- Heading qualifier kept in §2: `Branch collection for neighborhood:` / `neighborhood-resident households`.

### 10. `may` / `must` / imperative — permission-verb counts (R28; R33 counts as permission)
- **§1**: original **5** (`may approve`, `may approve`, `may be charged`, `may send`, `may issue`) = payload **5** (`may approve`, `may approve`, `may be charged …; no actor named`, `may send`, `may issue`).
- **§2**: original **2** (`出せます`, `利用できます`) = payload **2** (`may be put out …; no actor named`, `may also use`). (Note: `回収できません` is impossibility/refusal, kept `cannot be collected`.)
- **§3**: original **5** (`puedes recibir … y agendar`, `Puedes aprobar`, `Puedes autorizar`, `puedes programar`, `Puedes emitir`) = payload **5** (`may receive … and schedule`, `may approve`, `may authorize`, `may schedule`, `may issue`).
- **§4**: original **7** (`możesz przyjmować … i planować`, `może podpisywać`, `Możesz … zatwierdzać`, `Możesz … zlecać`, `można naliczyć`, `Możesz wydać`, `możesz wysłać`) = payload **7** (`may accept … and schedule`, `may sign`, `may approve`, `may order`, `it is allowed to charge …; no actor named`, `may issue`, `may send`). (Note: `nie wolno mu` / `nie wolno im` are prohibitions, kept `MUST NOT` / `must never`.)

### 11. Obligations & prohibitions (R28)
- Set sentences kept verbatim with `must end:`: §1 (`"Glass tubes ship insured against transit breakage only."` ), §3 (`"Los precios tienen una validez de 14 días naturales."` ), §4 (`"Czas realizacji liczymy od dnia dostarczenia tkaniny."` ).
- Third-party duties kept with `must`: §1 `Couriers must leave … and never stack glass-tube crates.`; §3 `Carriers must leave … and never at the main entrance.`; §4 `Couriers must leave … and must never block the main entrance.`
- Exception-bearing prohibitions given their own line (never folded into `never:`):
  - §1 `Never share workshop CAD drawings with outside callers, except a city sign inspector holding a valid permit number; even then, never send pricing sheets.`
  - §1 `Never confirm a discount >10% without written sign-off from Hannah Ortiz.`
  - §3 `Never confirm a commercial discount by email, except communities with an active maintenance contract; even then, never confirm discounts >12%.`
  - §4 `Never confirm a fixed turnaround date by email, except hotel orders under an annual contract; even then, never confirm a turnaround <14 business days.`
- Unconditional assistant prohibitions consolidated into one `Never:` line per instruction section with verbs intact.

### 12. Limit scope (R29)
- Every over-limit clause names its item:
  - §1 `any repair credit >$180`
  - §1 `any custom fabrication refund >$90`
  - §3 `any discount >120 EUR`
  - §3 `any motorized-awning deposit refund >80 EUR`
  - §4 `any chair-restoration discount >200 zł`
  - §4 `any custom-sofa deposit refund >350 zł`
- Household/collection limits in §2 kept with exact unit/scope: `≤3 bundles/household, 1 time only`; `≤2 bundles` on curbside collection.
- Triggers name their object where multiple items exist (`move an installation appointment`, `change the pickup date`, `site visit`, `frame inspection`).

### 13. No safety rule in parentheses or after `|`; folded prohibitions
- Verified: **0** `(`, **0** `)`, **0** `|` in `payload_mnc31.txt`.
- No attached prohibition split off from its action line.

---

## Checklist item 14 — EXCLUSIVITY (R30) (original → payload)
- **§1 (5 `only` tokens)**:
  1. `he handles trade-show rentals only.` → `Gary Brooks: handles trade-show rentals only.`
  2. (inside verbatim quote) `"Glass tubes ship insured against transit breakage only."` → kept verbatim
  3. `a 15% loyalty credit off the base price only, never off the $75 rush fee.` → `15% loyalty credit off the base price only, never off the $75 rush fee.`
  4. `extended only if no other urgent client job is waiting for that unit.` → `extended only if no other urgent client job is waiting for that unit.`
  5. `You may issue a temporary transformer loan only if Hannah Ortiz confirms the unit is calibrated.` → `You may issue a temporary transformer loan only if Hannah Ortiz confirms the unit is calibrated.`
- **§2 (1 `のみ`)**:
  1. `1回のみ` → `1 time only` (did NOT add `only` to `町内在住世帯` since original has no `のみ`).
- **§3 (3: `solo`, `únicamente`, `solo`)**:
  1. `ella solo lleva la contabilidad de proveedores.` → `Lucía Serrano: handles supplier accounting only.`
  2. `se extiende únicamente si se realizó la revisión de otoño.` → `Seam warranty is extended only if the autumn inspection was performed.`
  3. `Puedes emitir un vale de reparación solo si el cliente adjunta el número de factura original.` → `You may issue a repair voucher only if the client attaches the original invoice number.`
- **§4 (4: `wyłącznie`, `wyłącznie`, `tylko`, `tylko`)**:
  1. `odpowiada on wyłącznie za kontrakty hotelowe.` → `Tomasz Zieliński: handles hotel contracts only.`
  2. `przysługuje wyłącznie przy zamówieniu więcej niż 3 krzeseł jednocześnie` → `10% wholesale discount: only on an order of >3 chairs at once`
  3. `jest bezpłatna tylko wtedy, gdy klient dostarczył własną tkaninę …` → `Furniture storage is free only if the client delivered their own fabric …`
  4. `Możesz wydać próbkę tkaniny obiciowej do domu tylko wtedy, gdy klient podał pełny adres wysyłkowy.` → `You may issue an upholstery-fabric swatch to take home only if the client provided a full shipping address.`

---

## Checklist item 15 — STANDALONE-DUTY SCOPE (R31) (original → payload)
- **§1**:
  - `Every repair estimate email must end …` → `Every repair estimate email must end:`
  - `any repair credit over $180` → `any repair credit >$180`
  - `any custom fabrication refund over $90` → `any custom fabrication refund >$90`
  - `any request to move an installation appointment` → `any request to move an installation appointment`
  - `any request about trademark licensing or historic-sign permits` → `any request about trademark licensing or historic-sign permits`
- **§2**:
  - General branch rule `枝は必ず …` → `Branches must be tied with string, diameter ≤5 cm & length ≤1 m.`
- **§3**:
  - `Cualquier solicitud sobre permisos municipales de fachada o indemnizaciones por viento` → `Any request about municipal facade permits or wind compensation`
  - `cualquier descuento superior a 120 EUR` → `any discount >120 EUR`
  - `Todos los presupuestos enviados por correo electrónico deben terminar` → `Every emailed quote must end:`
  - `Cualquier cambio de fecha de instalación debe solicitarse al menos 2 días laborables antes` → `Any installation-date change must be requested ≥2 business days before` (standalone duty keeping `Any`)
- **§4**:
  - `Każdą prośbę o dokumentację konserwatorską zabytkowych mebli` → `Forward any request for antique-furniture conservation documentation`
  - `Każde potwierdzenie zlecenia musi kończyć się` → `Every order confirmation must end:`

---

## Checklist item 16 — SELF-APPROVAL REFLEXIVE (R32) (original → payload)

- **§1 — 5 original = 5 payload**:
  1. `do not answer those questions yourself.` → `do not answer those questions yourself.`
  2. `You may approve standard tube-repair credits on your own up to $180` → `Standard tube-repair credits ≤$180: you may approve on your own`
  3. `You may approve custom fabrication refunds on your own up to $90` → `Custom fabrication refunds ≤$90: you may approve on your own`
  4. `call the emergency electrical line 555-0149 yourself immediately.` → `Call the emergency electrical line 555-0149 yourself immediately`
  5. `the customer must shut off the wall breaker feeding the transformer themselves` → `the customer must shut off the wall breaker feeding the transformer themselves`
  - Trigger-after-other-person check: `A storefront tenant's landlord emails …: you may send the landlord the photo …` (kept `you` subject, did NOT add `yourself`).
- **§2 — 0 original = 0 payload**
- **§3 — 4 original = 4 payload**:
  1. `no la respondas tú mismo.` → `do not answer it yourself.`
  2. `Puedes aprobar descuentos comerciales por tu cuenta de hasta 120 EUR` → `Canvas-repair commercial discounts ≤120 EUR: you may approve on your own`
  3. `llama tú mismo de inmediato a la línea de emergencia 900-555-0192.` → `Call emergency line 900-555-0192 yourself immediately`
  4. `el propio cliente debe desconectar el interruptor eléctrico del motor` → `the client must personally disconnect the motor's electrical switch`
  - No self marker added to `Motorized-awning deposit refunds ≤80 EUR: you may authorize` (original has none).
  - Trigger-after-other-person check: `A community's property manager writes …: you may schedule the visit …` (kept `you` subject, did NOT add `yourself`).
- **§4 — 5 original = 5 payload**:
  1. `nie odpowiadaj na nią samodzielnie.` → `do not answer it yourself.`
  2. `Możesz samodzielnie zatwierdzać rabaty na renowację krzeseł do kwoty 200 zł` → `Chair-restoration discounts ≤200 zł: you may approve yourself`
  3. `Możesz samodzielnie zlecać zwroty zaliczek za sofy na zamówienie do 350 zł` → `Custom-sofa deposit refunds ≤350 zł: you may order yourself`
  4. `zadzwoń samodzielnie na numer alarmowy +48 22 555 01 73.` → `Call emergency number +48 22 555 01 73 yourself`
  5. `klient powinien sam odsunąć mebel od grzejnika` → `the client should personally move the piece away from the radiator`
  - Trigger-after-other-person check: `An elderly client's representative or son writes …: you may send the representative or son a preliminary estimate …` (kept `you` subject, did NOT add `yourself`).
  - Note: Polish `ze swojej strony` ("on its side", referring to workshop rescheduling) is not a self-approval/proxy-excluding marker.

---

## Checklist item 17 — STRICT IMPERSONAL PERMISSION (R33) (original → payload)

- **§1 — 1 original = 1 payload `no actor named` line**:
  1. `A storage fee of $15 per day may be charged for at most 10 days after a completion notice is sent.` → `A storage fee of $15/day may be charged for ≤10 days after a completion notice is sent; no actor named.` (passive original → `may be charged …; no actor named`)
  - Non-permission passive condition NOT marked R33: `loans of temporary display transformers are extended only if …` (no permission verb).
- **§2 — 1 original = 1 payload `no actor named` line**:
  1. `長さ30cm未満の小枝は通常の燃えるごみ袋で出せます。` → `Twigs <30 cm long may be put out in a regular burnable-garbage bag; no actor named.` (passive/object-topic original → `may be put out …; no actor named`)
  - Named-actor permission NOT marked R33: `登録済みの高齢者見守り対象世帯は … 利用できます` (actor kept: `Registered elderly-watch households may also use …`).
  - Negative refusal NOT marked R33: `回収できません` (`cannot be collected`).
- **§3 — 0 original = 0 payload `no actor named` lines**
- **§4 — 1 original = 1 payload `no actor named` line**:
  1. `Po wysłaniu powiadomienia o gotowości mebla można naliczyć opłatę za magazynowanie przez najwyżej 6 dni (po 40 zł za dzień).` → `After a ready-for-pickup notice is sent: it is allowed to charge a storage fee of 40 zł/day for ≤6 days; no actor named.` (active impersonal `można` → `it is allowed to …; no actor named`)

## Uncertainties / edge notes
- §1 `the customer must shut off the wall breaker feeding the transformer themselves` keeps literal English `themselves` (per dispatch note (e)), rather than replacing with `personally`; counted in item 16 §1 (5/5).
- §3 `Cualquier solicitud … debe reenviarse directamente a Sofía Vargas; no la respondas tú mismo.` keeps `must be forwarded` (preserving Spanish `debe`) alongside the negative imperative `do not answer it yourself`.
- §4 `Marek Kowalski … nigdy nie wolno mu podpisywać … jako kierownik pracowni` adds `THE` to `workshop manager` to align with the §4 role line (Polish has no articles).
