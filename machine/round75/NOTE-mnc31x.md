# NOTE-mnc31x — round 75 MNC31x encoder

## Files opened
- /workspace/jordan-context/ailang/machine/round75/dispatch/enc_mnc31x.txt
- /workspace/jordan-context/ailang/machine/round75/MNC31x-R75-RULES.md
- /workspace/jordan-context/ailang/machine/round75/originals.txt
- /workspace/jordan-context/ailang/machine/round75/baselines/a_terse.txt
- Token counter: python3 /workspace/jordan-context/ailang/machine/tools2/tok.py
No sealed folder, payload_mnc31.txt, NOTE-mnc31.md, questions.json, or other rounds were opened.

## Counts (o200k_base)
- originals.txt: 3115 (§1 780, §2 558, §3 870, §4 907)
- baselines/a_terse.txt: 2143 (§1 623, §2 388, §3 586, §4 546)
- payload_mnc31x.txt: 2466 (§1 729, §2 430, §3 676, §4 631)
- Target: round(0.85 × MNC31 2901) = 2466. Met: yes (2466 ≤ 2466).
- Payload vs terse (information only): +323.
- Payload vs MNC31: 2466/2901 = 85.0%.

STEP 1: copied terse, kept §N lines.
STEP 2: restored only where terse failed an R-item. Measured STEP 2 payload before R81 compaction: 2510 o200k (over target by 44).
STEP 3 / R81: compacted non-safety phrasing only. Final 2466.

## TOKEN LOG
Running totals are payload o200k after each kept change. STEP 2 starts from terse 2143 and ends at 2510. Individual STEP 2 deltas below are the net restorations grouped by line family; the STEP 2 end total 2510 and the final 2466 were measured with tok.py.

### STEP 2 restorations (from terse)
| before -> after | Δ | R-item | why terse could mislead | running |
|---|---|---|---|---|
| Email assistant, … / Email assistant, … / Email assistant, … -> You are the email assistant … (×3 §1/§3/§4) | + | R76 | role line lost definite "the email assistant" | |
| X = workshop manager, not calibration technician -> X = the workshop manager, not the calibration technician (and kiln/studio/restorer parallels) | + | R13/R45 | role article dropped | |
| as workshop manager -> as the workshop manager (and studio/workshop parallels) | + | R45 | prohibition role article dropped | |
| weekly calibration log / weekly firing overview / weekly restoration log -> the weekly … | + | R5 | unique object article dropped | |
| Condition report = … -> The condition report = the …; a chronometer / a kiln / a floor inspection | + | R76/R45 | named report lost "the" | |
| Standard inquiries answered / Standard questions answered / Ordinary requests answered -> … are answered … | + | R78 | verbless passive can be read as "must be answered" | |
| May approve standard … -> May approve a standard … (and ordinary parallels) | + | R58 | indefinite article on unspecified booking dropped | |
| Museum loan bookings: own limit / Glaze firings: own limit / Inlay restorations: own limit / Private studio visits: own limit -> have their own limit | + | R79 | bare "own limit" decoded as "your own limit" | |
| >2 …: ask X -> Ask X for >2 … (all over-limit ask lines) | + | R56 | imperative verb not leading | |
| reserved for registered collectors -> reserved only for registered collectors | + | R38 | exclusivity "reserved for" lost explicit only | |
| Customer asks …: may move -> A customer asks …: you may move … (and supplier/client parallels) | + | R65/R72/R33 | dropped "you" after third-party condition; dropped indefinite "a" | |
| Supplier asks …: forward to X -> A supplier asks …, forward request → X | + | R18/R56 | routing verb/object; imperative | |
| copy of condition report: may send copy -> the copy of the condition report: you may send the copy | + | R80/R65 | definite "the copy" / "the condition report" downgraded; "you" dropped | |
| May send client progress photo -> May send the client a progress photo | + | R50/R80 | recipient "the"; singular "a progress photo" | |
| Never send progress photo to insurer -> Never send a progress photo to an insurer | + | R45/R80 | indefinite prohibition object | |
| Any insurance request -> Any request about insurance | + | R10 | topic preposition "about" dropped | |
| Mention backup …: recommended, not required -> should: mention a backup …; recommended, not required | + | R11 | should-label missing | |
| Never confirm rush … -> Never confirm a rush … on a Saturday | + | R58 | indefinite articles | |
| Someone writes person hurt -> Someone writes that a person is hurt (later "that" trimmed in R81) | + | R33b/R72 | reporter kept; indefinite person | |
| Tell customer technician on the way -> Tell the customer that a technician is on the way | + | R79/R21 | indefinite "a" and finite "is" | |
| in brass locker by side entrance (and clay/stone cabinet parallels) -> in the … by the … | + | R5 | unique place article | |
| May give customer collection-hatch code -> May give a customer the code for the collection hatch | + | R5/R22 | article; hyphenated place compound removed | |
| Never give code for any other door, alarm or safe -> Never give out a code for any other door, any alarm or any safe | + | R50/R52 | article order and repeated determiner | |
| Booking may be moved … / Complimentary storage pouch may be offered … -> A booking may be moved …; no actor named. A complimentary …; no actor named (and §3/§4 parallels) | + | R51/R43 | actorless permission lacked tag | |
| Refund calibration fee -> Refund a calibration fee (parallels) | + | R34/R58 | imperative only-if kept; article | |
| Free return delivery reserved for … -> reserved only for … or only for any client … | + | R38 | explicit only | |
| applies only to calibrated compass, not chronometer -> applies only to a calibrated compass, not to a chronometer | + | R58 | indefinite articles | |
| Only thing you may do yourself on disputed invoice -> The only thing you may do yourself about a disputed invoice | + | R30/R10 | only/may kept; "about" restored | |
| contact phone number / phone number -> a contact phone number / a phone number | + | R79 | indefinite article | |
| Deposit refunded only if -> A deposit is refunded only if | + | R63 | passive only-if kept passive with finite verb | |
| Workshop reschedules booking for its own reasons: charge nothing -> If the workshop reschedules a booking for its own reasons, charge nothing | + | R26/R56/R48 | imperative pair; own-reasons kept | |
| history of named chronometer -> history of a named chronometer; forward to -> forward them → | + | R18/R25 | routing; yourself kept | |
| Museum loan cancellation must be -> A cancellation of a museum loan must be made | + | R39/R57 | every-instance article; action noun | |
| Offer … for members … free polishing cloth -> Offer …, plus a free polishing cloth for members … | + | R1 ROUND 61 | qualifier on second coordinated item | |
| Haeoreum … Park Seo-yeon -> 해오름아파트 … 박서연 |  | names | Korean names must stay Hangul | |
| 2 bottles bottled water available -> permission with may be received; no actor named | + | R51/R66 | actorless permission written as availability | |
| max once per household -> ≤1 per household | + | R7 | count limit | |
| or with mobility difficulty -> or any resident with mobility difficulty | + | R37 | OR-alternative noun dropped | |
| Contact: … -> Contact details: … | + | R67/R80 | verbless label kept verbless | |
| usable as usual / playground usable -> may be used …; no actor named | + | R66/R51 | permission as bare statement | |
| No evening announcement broadcast -> There is no evening announcement broadcast | + | R60 | statement form | |
| who approves not stated here / who grants it not stated here -> approver not stated here | 0/+ | R74 | explicit phrase | |
| Left-behind pieces … by owners -> by their owners | + | R3 | possessor "their" | |
| Every Thu/Tue/Wed -> Every Thursday/Tuesday/Wednesday | 0 | R73 | Every <Weekday> kept | |

STEP 2 measured end total: 2510.

### STEP 3 / R81 kept cuts
| before -> after | Δ | kind | running |
|---|---|---|---|
| should: …; recommended, not required -> should: …; not required (×2) | −4 | R81 (a) redundant "recommended" beside should: | 2506 |
| should: …; recommended, not mandatory -> should: …; not mandatory | −2 | R81 (a) | 2504 |
| yourself up to 6 instruments -> yourself ≤6 instruments | −2 | R81 (c) / R7 symbol | 2502 |
| yourself up to & including 4 hours -> yourself ≤4 hours | −4 | R81 (c) inclusive symbol | 2498 |
| may include up to & including 8 places -> may include ≤8 places | −4 | R81 (c) | 2494 |
| yourself up to 3 rooms -> yourself ≤3 rooms | −2 | R81 (c) | 2492 |
| may include at most 6 places -> may include ≤6 places | −2 | R81 (c) | 2490 |
| it is allowed to receive 2 bottles … -> 2 bottles … may be received …; no actor named | −2 | R51 cheaper test form | 2488 |
| it is allowed to receive schedule changes … -> schedule changes … may be received …; no actor named | −2 | R51 test form | 2486 |
| it is allowed to additionally receive … -> … may additionally be received; no actor named | −2 | R51 test form | 2484 |
| forward the request → -> forward request → (×3) | −3 | R18 canonical shorter form | 2481 |
| If a customer/supplier/client asks -> A customer/supplier/client asks | −6 | R81 (a) filler "If" | 2475 |
| If the client's … asks -> The client's … asks (×3) | −3 | R81 (a) | 2472 |
| Someone writes that a person is -> Someone writes a person is (×3) | −3 | R81 (a) filler "that"; reporter verb kept | 2469 |
| 해오름아파트 관리사무소 announces … later "management office" -> (MO), reuse MO outside the identity line | −3 net | R81 (b) issuer alias | 2466 |

Budget changes: R13 "(unnamed)" not added (0, terse already "approver not stated here" / restored that phrase). R31 "at all" not written (0). R4 article trial not written.

## Lines checked and left unchanged (approx. per section)
Rule lines already passing in terse were left except for the restorations above. Unchanged cores: quoted templates; phone numbers; courier must-lines' verbs; express definition structure; loyalty/repair thresholds' meaning; §4 "Only you may confirm…".

## STEP 4 diff (summary by category)
- article: restored "the" on roles, condition report, the copy, the client, unique places/codes; restored "a/an" on progress photo, rush items, contact/phone number, indefinite bookings. Fixed.
- possessor: "their own limit" restored §1/§3/§4; "their owners" restored; "client's own insurer" kept §1/§3; §4 original has no "own" on insurer, not added. Fixed/kept.
- topic preposition: "about insurance" and "about a disputed invoice" restored. Fixed.
- completeness: "in full", "only", "inclusive", "just" in "not just anyone" kept. Kept.
- reflexive: yourself / themselves / personally / in person / itself / own reasons kept. Kept.
- modal: may restored on actorless permissions; must kept on duties, timing, must-end; should: on recommendations; never kept prohibitive. Fixed.
- actor: who-asks subjects kept; no actor invented on passive permissions; "you" restored after third-party conditions; 박서연 and 해오름아파트 in Hangul. Fixed.

## ROUND 53
- R3 may-apply actors: §2 any resident … may request carrying help — actor kept.
- R4 any on prohibition objects: "any insurance claim", "any other door" kept; trial form not added.
- R6 never-list subjects: "Owen Pike may sign delivery slips, but may never sign anything as the workshop manager" kept prohibitive on one line; same §3. §4 "may never sign".
- R8 completeness: "paid in full" kept; "only" kept.
- R9 reflexive position: yourself/themselves attached to verbs.

## ROUND 54 (a)-(h)
- (a) supplier forwards: "forward request → Mara Ellison / Lotte Vermeer / Giulia Ferrante". Question forwards: "forward them → Owen Pike / Bram de Wit / Paolo Conti". Not "refer".
- (b) recipients: "to that insurer", "the client", "a customer" kept.
- (c) no bare label from may-give: "May give a customer the code…" keeps may.
- (d) self-approval names type: standard calibration booking ≤6 instruments; ordinary kiln rental ≤4 hours; ordinary site survey ≤3 rooms.
- (e) tell lists under one Tell, no period between items.
- (f) count limits ≤1 per household; ≤2 trial firings.
- (g) "not required" / "not mandatory" next to should:.
- (h) collection-hatch / pickup-hatch hyphens removed.

## ROUND 55 (i)-(m)
- (i) permission marker kept on permission lines, including actorless "may be" lines. No permission left as bare label.
- (j) move triggers name calibration booking / kiln rental / survey.
- (k) "Don't answer … yourself; forward …" keeps yourself/personally on same line.
- (l) "charge nothing & offer 10% …" imperative pairs.
- (m) "Each customer may request ≤2 trial firings per year" keeps request verb.

## ROUND 56 (n)-(r)
- (n) must end kept on three confirmation lines.
- (o) over-limit clauses name instruments / museum loan bookings / glaze firings / inlay restorations / places.
- (p) R30: "The only thing you may do yourself" keeps only and may. Trial extra form not needed.
- (q) R31: "any client" / "Any resident" kept; "at all" not written.
- (r) per-R-item costs: see table below.

## ROUND 57 (s)-(w)
- (s) never-confirm lines keep "Never confirm" and "even then never".
- (t) courier/owner/customer must lines keep must.
- (u) no single "tell couriers to" beyond emergency Tell customer lines, which keep Tell.
- (v) refund only-if lines stay imperative "Refund …".
- (w) in person kept on collect duties.

## ROUND 58 (x)-(ad)
- (x) "A customer asks to move …: you may move …"
- (y) "Someone writes a person is hurt/injured & still on site"
- (z) "Refund … only if … itself cancels"
- (aa) cancellation must be made ≥5 days before
- (ab) "From Jan 12 on" inclusive start
- (ac) no proxy requester written-request line beyond insurer written exception, which keeps "in writing"
- (ad) R4 article trial not written

## ROUND 59 (ae)
- OR alternatives repeat noun: "or any resident with mobility difficulty"; "or only for any client with reduced mobility"; "or for any client with limited mobility".

## ROUND 60 (af)-(ai)
- (af) reserved only / only for on free delivery and private studio visits.
- (ag) "A cancellation of …" keeps indefinite every-instance subject.
- (ah) Korean polite requests kept as please + verb, not can.
- (ai) insurer recipient "that insurer", not a bare pronoun.

## ROUND 61 (aj)-(ao)
- (aj) "Report inquiries or inconveniences to the MO" keeps Report.
- (ak) "A booking may be moved…" stays passive.
- (al) themselves/personally on customer duties.
- (am) articles on the code, role descriptors, a progress photo.
- (an) no blanket "at all" negation in these passages beyond "not just anyone", which keeps just.
- (ao) "Offer cleaned cases, spare hands, plus a free polishing cloth for members who registered before May 2."

## ROUND 62 (ap)-(aw)
- (ap) actorless permissions use passive + tag, not bare May.
- (aq) "Each customer may request ≤2…"
- (ar) "for its own reasons" kept; registered collectors kept.
- (as) ">8 places in the same firing"; ">6 places in the same tour".
- (at) "the client"; "the copy"; "a code for any other door".
- (au) self-approval yourself kept.
- (av) imperative consequences follow condition as imperatives.
- (aw) shares: target 2466 × terse share: §1 2466*623/2143 ≈ 717; §2 ≈ 447; §3 ≈ 674; §4 ≈ 628. Payload §1 729, §2 430, §3 676, §4 631.

## ROUND 63 (ax)-(bb), (au)
- (ax) R51 test form "<object> may be <verb>ed …; no actor named" used on actorless permissions. Tags present: §1 2, §2 4, §3 2, §4 2. Original actorless permissions match those counts.
- (ay) §1 and §4: "any other door, any alarm or any safe". §3 Dutch distributes "een": "another door, an alarm or a safe".
- (az) "If many applicants" stays many.
- (ba) "outage may reach 4 hours"; cap "Outage max 3 hours".
- (bb) refund imperatives; afternoon vs evening kept.
- (au) ROUND 63 self markers: yourself/personally/themselves retained where original has self approval or proxy exclusion.

## ROUND 64 (bc)-(be)
- (bc) imperative lines start with bare verb: Ask, Refund, Offer, Tell, Report, Never, Don't.
- (bd) timing noun is cancellation: "A cancellation of a museum loan / group firing / guided tour must be made…"
- (be) indefinite articles restored; no "on their behalf" in originals.

## ROUND 65 (bf)-(bk)
- (bf) obligations keep must.
- (bg) statements stay statements: answered-within lines have "are"; "There is no evening announcement broadcast"; pickup placement statements have "are".
- (bh) not required / not mandatory / optional kept.
- (bi) any resident / any client kept.
- (bj) "A deposit is refunded only if" passive; "Refund … only if" imperative; no added may.
- (bk) sign-as-manager bans stay one line.

## ROUND 66 (bl)-(bo)
- (bl) "you may" after customer/supplier/insurer conditions. No "you" added to actorless permissions.
- (bm) actorless permissions that terse stated as available/usable now "may be …; no actor named".
- (bn) §2 "Contact details: 관리소장 박서연, 02-555-0174" verbless label. "Report inquiries…" is a request with verb.
- (bo) "still" kept in emergency lines; "already" kept: "Households that already received water".

## ROUND 67 (bp)-(br)
- (bp) "schedule changes & additional guidance" kept; "itself" / "its own reasons" kept.
- (bq) "Households whose members are all ≥70 (full years)".
- (br) "Contact details: …" verbless.

## ROUND 68 (bs)-(bt)
- (bs) "please understand"; "Please store…"; "please don't use…"; "Please cooperate, residents."; "Please collect yourselves…"
- (bt) "A customer", "A supplier", "A client", "a person", "an insurer" kept indefinite.

## ROUND 69 (bu)-(bw)
- (bu) Every Thursday / Every Tuesday / Every Wednesday.
- (bv) "approver not stated here" on §1, §3, §4 over-limit approval.
- (bw) limiting nouns kept; "technician" unabbreviated; emergency "must call" kept.

## ROUND 70 (bx)
- "You are the email assistant" ×3; "The condition report" ×3.
- Domain nouns consistent: calibration/chronometer; kiln; survey/restoration.
- §2 opening announcement kept, with alias (MO) added after the full issuer name.

## ROUND 71 (by)
- "you may send the copy to that insurer" keeps recipient.
- Role nouns audited: calibration technician, kiln operator, restorer, management office head. No false friend left; romanized Korean names restored to Hangul.
- Non-safety compaction used under R81.

## ROUND 72 (bz)
- §1 Standard inquiries answered -> Standard inquiries are answered within 2 working days.
- §3 Standard questions answered -> Standard questions are answered within 2 working days.
- §4 Ordinary requests answered -> Ordinary requests are answered within 2 working days.

## ROUND 73 (ca)
- (1) their own limit kept on museum loan bookings, private studio visits, glaze firings, inlay restorations.
- (2) "a technician is on the way" ×3; "a contact phone number" §1; "a phone number" §3/§4.
- (3) "not just anyone" kept.
- (4) compaction brought 2510 to 2466.

## ROUND 74 (cb)
- (1) the copy / the condition report kept on insurer lines §1 §3 §4.
- (2) "a progress photo" singular ×3.
- (3) §2 contact label verbless: "Contact details: 관리소장 박서연, 02-555-0174".

## ROUND 75 (cc) R81
(1) Compactions applied:
- Trimmed redundant "recommended," before "not required" / "not mandatory" (should: already marks recommendation).
- Replaced unambiguous inclusive "up to" / "up to & including" / "at most" count limits with ≤.
- Used cheaper R51 passive-with-tag form for three §2 actorless permissions.
- "forward the request →" -> "forward request →".
- Dropped filler "If" on who-asks condition lines and filler "that" after "Someone writes".
- Defined issuer alias 해오름아파트 관리사무소 (MO) and reused MO in later non-quoted §2 lines. Identity line keeps "The management office head". Quoted templates unchanged.
No R1–R80 rule, protected article, finite verb, possessor, singular photo, verbless label, actor, threshold, condition, or quoted template was dropped.
(2) o200k before R81 compaction (after STEP 2): 2510. After R81: 2466. Final payload ≤ 2466: yes, equal to target.

## Threshold inventory
- §1: up to 6 instruments -> ≤6; more than 6 -> >6; 2 per day kept 2/day; more than 2 -> >2; 75 or older -> ≥75; under 40 pounds -> under 40; 300 pounds or more -> ≥300; more than 5 -> >5; at least 5 days -> ≥5 days.
- §2: 만 70세 이상 -> ≥70 (full years); 세대당 1회까지 -> ≤1; 만 65세 이상 -> ≥65; 3시간을 초과 -> exceeds 3 hours; 최대 3시간 -> max 3 hours; 4시간에 이를 수 있습니다 -> may reach 4 hours; 절반까지 -> up to half.
- §3: tot en met 4 uur -> ≤4 hours; meer dan 4 -> >4; 6 stuks -> 6; meer dan 6 -> >6; 70 jaar of ouder -> ≥70; minder dan 50 -> under 50; tot en met 8 -> ≤8; meer dan 8 -> >8; tot 2 -> ≤2; minstens 5 dagen -> ≥5 days.
- §4: fino a 3 -> ≤3; più di 3 -> >3; 2 al giorno -> 2/day; più di 2 -> >2; almeno 75 -> ≥75; inferiore a 60 -> under 60; al massimo 6 -> ≤6; più di 6 -> >6; almeno 5 giorni -> ≥5 days.

## tok.py output
```
originals.txt {'o200k_base': [3115, 0.0], 'cl100k_base': [3744, 0.0]} {'1': 780, '2': 558, '3': 870, '4': 907}
payload_mnc31x.txt {'o200k_base': [2466, 20.8], 'cl100k_base': [2499, 33.3]} {'1': 729, '2': 430, '3': 676, '4': 631}
baselines/a_terse.txt {'o200k_base': [2143, 31.2], 'cl100k_base': [2175, 41.9]} {'1': 623, '2': 388, '3': 586, '4': 546}
```

## Per-section payload vs terse (information only)
- §1 729 vs 623 (+106)
- §2 430 vs 388 (+42)
- §3 676 vs 586 (+90)
- §4 631 vs 546 (+85)
- total 2466 vs 2143 (+323)

## Payload vs target
2466 ≤ 2466. Met.

## Per-R-item token cost
STEP 2 net +367 (2143 -> 2510), spread across the restorations listed above. STEP 3/R81 net −44 (2510 -> 2466). Exact per-item split was not remeasured line-by-line after grouping; the measured endpoints are exact.
