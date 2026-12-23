# NOTE-mnc31x — round 71 (MNC31x-R71)

## Files opened
- dispatch/enc_mnc31x.txt
- MNC31x-R71-RULES.md
- originals.txt
- baselines/terse.txt — the dispatch names baselines/a_terse.txt, but that file does not exist; baselines/terse.txt is the terse baseline (the parent task also names baselines/terse.txt). tok.py was run with baselines/terse.txt.
- tools2/tok.py was executed (not read) for STEP 5.
- NOT opened: payload_mnc31.txt, NOTE-mnc31.md, questions.json, sealed folders, other rounds.

## Counts (o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3455 |
| baselines/terse.txt | 2245 (§1 611, §2 359, §3 619, §4 656) |
| payload_mnc31x.txt | 2432 (§1 677, §2 368, §3 675, §4 712) |

Target: round(0.85 × MNC31 2886) = 2453. **Met: 2432 ≤ 2453 (margin 21; 15.7% below MNC31 2886).**
Payload vs terse (information only): +187.

Terse 2245 / MNC31 2886 = 77.8%, i.e. terse is NOT within ~10% of MNC31, so the R77 conditional tighter-compaction trigger did not fire. Non-safety compaction was still applied (≤ for "up to/incl." and "at most", removal of the Latin transliterations of Japanese names), see STEP 3.

## Method
STEP 1: payload = baselines/terse.txt. STEP 2: R-list diff R1-R77. STEP 3: cuts only of non-protected tokens / symbol compaction. STEP 4: diff below. STEP 5: tok.py.

## TOKEN LOG
Running total starts at terse = 2245. Costs are line-level o200k deltas (before -> after on the whole line), in payload order. "Wrong action" = how a reader of the terse line could have acted wrongly.

### STEP 2 restorations
| # | § | before -> after | Δ | R-item | running | wrong action from terse |
|---|---|---|---|---|---|---|
| 1 | §1 | "You: email assistant" -> "You are the email assistant"; "Every Tue" -> "Every Tuesday"; "send condition report" -> "send the condition report" | +2 | R76, R73, R76 | 2247 | role read as a label; "Tue" read as one Tuesday |
| 2 | §1 | "Helena Marsh = head builder, not tuning supervisor" -> "= the head builder, not the tuning supervisor"; "Tobias Reed = deputy builder, not head builder" -> "= the deputy builder, not the head builder"; "never a supplier contract or anything else as head builder" -> "he may never sign a supplier contract or anything else as the head builder" | +8 | R13/R45, R6, R64 | 2255 | never-list without verb/subject read as description |
| 3 | §1 | "may book yourself" -> "may book it yourself"; "may move once" -> "may move it once"; "Each move ≥2 days before" -> "Each move must be made ≥2 days before"; "Enquiries answered" -> "Enquiries must be answered"; "Cancel tuning visit on customer's behalf only if customer themselves…" -> "A tuning visit may be cancelled on the customer's behalf only if the customer themselves…" | +12 | R24, R35/R57, R59, R43/R63 | 2267 | bare deadline read as condition; obligation read as description; passive "may be cancelled" read as imperative duty |
| 4 | §1 | over-limit clauses "over $400"/"over $900" -> "tuning-visit quote over $400"/"restoration quote over $900" (with ≤ compaction, net -2, see STEP 3 row S1) | incl. | R29/R49/R75 | — | over-limit applied to the wrong quote type |
| 5 | §1 | "…spare jack: may post one spare jack" -> "…: you may post one spare jack" | +1 | R65 | 2268 | agent read as the one who may post |
| 6 | §1 | "Couriers …: leave in loading bay. Owners … collect themselves" -> "Couriers … must leave them in loading bay. Owners … must collect them themselves" | +3 | R32/R59 | 2271 | label read as "should" / description |
| 7 | §1 | "Balance paid in full on collection. No deliveries on Sundays." -> "The balance must be paid in full on collection. Deliveries are not made on Sundays." | +6 | R59, R60 | 2277 | obligation read as description; "No deliveries" read as a prohibition to staff |
| 8 | §1 | "Anyone bringing…" -> "Anyone who brings…"; "leave music stand" -> "leave a music stand"; "loan extended only if" -> "loan is extended only if"; "for own reasons" -> "for its own reasons" | +4 | R62, R58, R63, R69 | 2281 | "anyone" lost; loan read as "may be extended" |
| 9 | §1 | "aged 75+ living alone, or any customer…" -> "aged ≥75 living alone; or only any customer…" | 0 | R7, R38 | 2281 | OR-alternative read without exclusivity |
| 10 | §1 | "New customers may get one free tuning fork. Late fee charged for at most 5 days." -> "New customers may be given one free tuning fork; no actor named. Late fee may be charged for ≤5 days; no actor named." | +9 | R43/R51, R66/R51 | 2290 | passive permission given an actor; fee statement read as practice |
| 11 | §1 | "Someone writes person hurt and still in workshop" -> "Someone writes that a person has been hurt and is still in workshop" | +5 | R33b | 2295 | trigger read as a known state |
| 12 | §1 | "Don't answer history-of-particular-instrument questions yourself; forward to Helena Marsh. May tell customer…" -> "Do not answer questions about the history of a particular instrument yourself; forward them to Helena Marsh. May still tell customer…" | +4 | R25, R18, R68 | 2299 | "forward" without object; "still" lost |
| 13 | §1 | "May give customer courtyard gate code. Never give code for any other door, alarm or safe." -> "May give the customer the courtyard gate code. Never give out a code for any other door, any alarm or any safe." | +6 | R50, R45, R52 | 2305 | "a client"; "the alarm", "the safe" |
| 14 | §1 | "Insurer asks for copy of condition report: may send it." -> "If an insurer asks for copy of the condition report: you may send it to them." | +5 | R72, R76, R65, R77 | 2310 | recipient lost; permission given to the insurer |
| 15 | §1 | "Should mention backup tuning date" -> "should: mention a backup tuning date" | +2 | R11, R58 | 2312 | recommendation read as duty |
| 16 | §1 | "Household may apply for at most 2 loan clavichords." -> "A household may apply for ≤2 loan clavichords." | -2 | R58, R7 | 2310 | — |
| 17 | §1 | "includes bench, cover and, for customers who ordered before June 1, free tuning." -> "includes a bench, a cover, plus a free tuning for customers who ordered before June 1." | +2 | R1 R61, R58 | 2312 | qualifier attached to all items |
| 18 | §1 | "must collect themselves, in person" -> "must collect it themselves, in person" | +1 | R44 | 2313 | — |
| 19 | §2 | "Notice from Sakuraoka Neighborhood Association (桜丘町内会): … Sakuraoka Hall" -> "Notice from 桜丘町内会: … 桜丘会館"; closing "Sakuraoka Neighborhood Association" -> "桜丘町内会"; "Contact: Association General Affairs, Yamada Hanako" -> "Contact details: 町内会総務, 山田 花子" | +2 net (-3 +4 +1) | names as original, R67 follow-up | 2315 | romanized names not as original |
| 20 | §2 | "From Dec 1 hall-use…" -> "From Dec 1 on…"; "Households where all members are 70+" -> "Households whose members are all ≥70"; "65+" -> "≥65"; "over 3" -> ">3" | -1 | R36, R70, R7 | 2314 | all-members scope read as "all households" |
| 21 | §2 | "max 3 per household" -> "≤3 per household"; "Many applications: decided by lottery." -> "If many apply: decided by lottery." | 0 | R7, R53 | 2314 | count limit without limit symbol |
| 22 | §2 | "Email optional." -> "Email: not required." | +2 | R61 | 2316 | — (optional already allowed; made explicit) |
| 23 | §2 | "New PIN collected in person by each household's representative themselves" -> "New PIN: each household's representative must collect it themselves, in person" | +4 | R25/R44/R59 | 2317 | passive: a proxy collecting in person looks allowed |
| 24 | §2 | "Complaints/enquiries about hall use: contact below." -> "Please contact the details below for complaints/enquiries about hall use." | +2 | R40/R42, R71 | 2319 | verbless label read as description |
| 25 | §2 | "During work, park bicycles…" -> "Please park bicycles … during work." | 0 | R71 | 2319 | — |
| 26 | §3 | "You: email assistant" -> "You are the email assistant"; "Every Thu" -> "Every Thursday"; "send inspection report" -> "send the inspection report" | +2 | R76, R73 | 2321 | as §1 |
| 27 | §3 | role lines "the" restored; "never a supplier contract…" -> "she may never sign a supplier contract or anything else as the head restorer" | +9 | R13/R45, R6, R64 | 2330 | never-list read as description |
| 28 | §3 | "may move once" -> "may move it once"; "Each move ≥3 days" -> "Each move must be made ≥3 days" | +4 | R24, R35/R57 | 2334 | deadline as condition |
| 29 | §3 | over-limit item nouns "restoration quote over €600", "transport quote over €250" (net with ≤ compaction -4) | incl. | R29/R49/R75 | — | wrong quote type |
| 30 | §3 | "…inspection: may schedule inspection" -> "…: you may schedule inspection" | +1 | R65 | 2335 | curator read as scheduler |
| 31 | §3 | "Insurer asks for copy of inspection report: may send it." -> "If an insurer asks for copy of the inspection report: you may send it to them." | +5 (incl. refund line unchanged) | R72, R76, R65, R77 | 2340 | recipient lost |
| 32 | §3 | couriers/owners "must" restored | +3 | R32/R59 | 2343 | label read as description |
| 33 | §3 | "Balance paid…" / "No deliveries on Monday." -> "The balance must be paid…" / "Deliveries are not made on Monday." | +6 | R59, R60 | 2349 | as §1 |
| 34 | §3 | "Anyone bringing" -> "Anyone who brings"; "take brochure" -> "take a brochure"; "loan extended" -> "loan is extended" | +3 | R62, R58, R63 | 2352 | — |
| 35 | §3 | "…living alone, or any customer with limited mobility" -> "…; or only any customer with limited mobility" | +1 | R38 | 2353 | exclusivity lost on OR-alternative |
| 36 | §3 | "New customers may be offered one free polishing cloth. Rush surcharge charged for at most 4 days." -> "…; no actor named. Rush surcharge may be charged for ≤4 days; no actor named." | +8 | R51, R66 | 2361 | actor added; statement of practice |
| 37 | §3 | "Someone writes person injured and still in studio" -> "Someone writes that a person has been injured and is still in studio" | +5 | R33b | 2366 | — |
| 38 | §3 | "Don't answer…; forward to Sanne de Vries. Every request … forward to Joost Bakker." -> "Do not answer…; forward them to Sanne de Vries. Every request … must be forwarded to Joost Bakker." | +4 | R25, R18, R59 | 2370 | forwarding duty read as description |
| 39 | §3 | code lines as §1 row 13 | +6 | R50, R52 | 2376 | — |
| 40 | §3 | "Should mention backup date" -> "should: mention a backup date" | +2 | R11, R58 | 2378 | — |
| 41 | §3 | "Household may request inspection for at most 3 objects." -> "A household may request inspection for ≤3 objects." | -2 | R58, R7 | 2376 | — |
| 42 | §3 | "plus a free photo" coordination, articles | +2 | R1 R61, R58 | 2378 | — |
| 43 | §3 | "Many registrations for open day:" -> "If many register for open day:" | +1 | R53 | 2379 | vague trigger read as comparison |
| 44 | §4 | "You: email assistant" -> "You are the email assistant"; "Every Wed" -> "Every Wednesday"; "send condition report" -> "send the condition report" | +2 | R76, R73 | 2381 | — |
| 45 | §4 | role lines "the"; "she may never sign a supplier contract or anything else as the head restorer" | +9 | R13/R45, R6, R64 | 2390 | — |
| 46 | §4 | "may move once" -> "may move it once"; "Each move ≥4 days" -> "Each move must be made ≥4 days"; "Enquiries answered" -> "Enquiries must be answered" | +6 | R24, R35/R57, R59 | 2396 | — |
| 47 | §4 | over-limit item nouns (net with ≤ compaction -5) | incl. | R29/R49/R75 | — | — |
| 48 | §4 | "Customer's own property manager writes…" -> "Customer's own property caretaker writes…"; "Property manager only asks" -> "Property caretaker only asks"; "…: you may book inspection" | +1 | R77 false-friend, R65 | 2397 | fastighetsskötare = property/building caretaker, not a manager; third party read as booker |
| 49 | §4 | "Insurance handler asks for copy of condition report: may send it." -> "If an insurance handler asks for copy of the condition report: you may send it to them." | +6 | R72, R76, R65, R77 | 2403 | recipient lost |
| 50 | §4 | couriers/owners "must" restored | +3 | R32/R59 | 2406 | — |
| 51 | §4 | balance / deliveries statement | +6 | R59, R60 | 2412 | — |
| 52 | §4 | "Person submitting lantern…" -> "Anyone who submits lantern…"; "take brochure" -> "take a brochure"; "loan extended" -> "loan is extended" | +3 | R62, R58, R63 | 2415 | "a customer who" narrowing |
| 53 | §4 | "80+ …, or any customer" -> "≥80 …; or only any customer" | 0 | R7, R38 | 2415 | — |
| 54 | §4 | "New customers may get free polishing cloth. Late fee charged for at most 6 days." -> "New customers may get a free polishing cloth. Late fee may be charged for ≤6 days; no actor named." | +5 | R58, R66/R51 | 2420 | — |
| 55 | §4 | "Someone writes person hurt…" -> "Someone writes that a person has been hurt…" | +5 | R33b | 2425 | — |
| 56 | §4 | "Don't answer…; forward to Ingrid Åkesson… Every enquiry … forward to Erik Lund." -> "Do not answer…; forward them…; … must be forwarded to Erik Lund." | +4 | R25, R18, R59 | 2429 | — |
| 57 | §4 | "Student's own parent writes…: may send student's schedule to that parent." -> "…: you may send…" | +1 | R65, R41 (already "that parent") | 2430 | parent read as sender |
| 58 | §4 | code lines as §1 row 13 | +6 | R50, R52 | 2436 | — |
| 59 | §4 | "Should mention backup date" -> "should: mention a backup date" | +2 | R11, R58 | 2438 | — |
| 60 | §4 | "Household may apply for inspection of at most 2 lanterns." -> "A household may apply for inspection of ≤2 lanterns." | -2 | R58, R7 | 2436 | — |
| 61 | §4 | "plus a free polishing", articles | +2 | R1 R61, R58 | 2438 | — |
| 62 | §4 | "Many sign up for open workshop:" -> "If many sign up for open workshop:" | +1 | R53 | 2439 | — |
| 63 | §4 | "must collect themselves" -> "must collect it themselves" | +1 | R44 | 2440 | — |

Note: the running totals above are cumulative line deltas from terse; the ≤ symbol compactions (STEP 3) are netted inside rows 4, 29, 47, so the intermediate totals include those savings.

### STEP 3 cuts (kept)
| cut | Δ | kind |
|---|---|---|
| S1 §1 "up to/incl. $400" / "$900" -> "≤$400" / "≤$900" (inclusive, R7 symbol) | -8 (partly offset by added item nouns) | symbol table |
| S2 §3 "up to/incl. €600" / "€250" -> "≤€600" / "≤€250" | -8 | symbol table |
| S3 §4 "up to/incl. 5,000 kr" / "2,000 kr" -> "≤5,000 kr" / "≤2,000 kr" | ~-5 net each pair incl. item nouns | symbol table |
| S4 §1-§4 "at most N" -> "≤N" on count limits | ≈-2 per line | symbol table, R7 |
| S5 §2 Latin transliterations "Sakuraoka Neighborhood Association" / "Sakuraoka Hall" -> original script | -3 | ROUND 63 names as original |
| S6 accidental duplicate "bicycles" from an edit was removed | -2 | correction |

No protected token, R69-R77 item or restoration was cut. Two ROUND 58 budget changes: "(unnamed)" not added (0; R74 "approver not stated here" kept instead), "at all" not written (0). R4 article trial not written.

Final: 2432.

## Lines checked and left unchanged (per section)
§1: 22 content lines, 3 unchanged (refund line kept imperative; never-Monday line; quote-end line; complaints line). §2: 12 content lines, 5 unchanged. §3: 22 content lines, 4 unchanged. §4: 24 content lines, 4 unchanged.

## STEP 4 diff (original -> payload)
- Articles: "the condition report"/"the inspection report" kept with "the" (R76); role descriptors "the head builder" etc. kept definite as original; "a music stand", "a brochure", "a backup date", "a free polishing cloth", "a bench, a cover", "A household" restored.
- Possessors: "customer's own agent", "customer's own curator", "customer's own property caretaker", "student's own parent" kept; "that parent" kept (R41).
- Topic prepositions: "questions about the history…", "about object's provenance", "about hall use" kept "about".
- Completeness: "in full" kept on balance and previous-invoice lines; "themselves" kept.
- Reflexives: "yourself" on approvals/booking kept; "themselves"/"in person" kept; "still" restored (§1).
- Modals: "must" restored on moves, enquiries (§1/§4), couriers, owners, balance, forwarding (§3/§4); "may" restored on late fee / rush surcharge; "may be cancelled/given" kept passive.
- Actors: who-asks subjects kept; "you" restored after third-party conditions; actorless permissions tagged "no actor named"; recipients "to them" restored.

### ROUND 53 items
- R3 "may apply" actors: §1/§3/§4 "A household may apply/request" keeps actor. Fixed article.
- R4 "any" on prohibition objects: "any other door, any alarm or any safe" ×3.
- R6 never-list subjects: "he/she may never sign…" subject + verb restored ×3.
- R8 completeness: "in full" kept ×7.
- R9 reflexive position: "collect them themselves", "switch off … themselves" kept.

### ROUND 54 (a)-(h)
- (a) R18: "forward them to Helena Marsh", "forward them to Sanne de Vries", "forward them to Ingrid Åkesson", "must be forwarded to Joost Bakker / Erik Lund" — forward kept, never "refer".
- (b) R19: recipients kept: Helena Marsh, Sanne de Vries, Ingrid Åkesson, "the customer", "to them" ×3, "that parent".
- (c) R20: "New customers may be given one free tuning fork; no actor named", "New customers may be offered one free polishing cloth; no actor named" keep permission.
- (d) R14: self-approval limits name quote type: tuning-visit/restoration, restoration/transport, restoration/gilding.
- (e) R21: "Then tell/write customer technician already on way, and they must switch off … themselves and wait outside." one verb, no period between items. ×3.
- (f) R7: "≤2 loan clavichords", "≤3 per household", "≤3 objects", "≤2 lanterns".
- (g) R11: no explicit "not mandatory" beside should lines in originals; "Email: not required" (§2).
- (h) R22: no hyphenated place compounds introduced.

### ROUND 55 (i)-(m)
- (i) R23 permission counts (original permission verbs vs payload "may"/"allowed"): §1 11 vs 11; §2 1 (参加できます) vs 1 ("may join"); §3 11 vs 11; §4 12 vs 12. Payload "may" total 36 incl. "may never"/"may be".
- (j) R24: move triggers keep "it"/"appointment"/"booked appointment".
- (k) R25: "Do not answer … yourself; forward them to …" ×3.
- (l) R26: "charge nothing, offer 10% off next visit" imperative pair (§1).
- (m) R7: "may apply for ≤2", "may request inspection for ≤3", "may apply for inspection of ≤2".

### ROUND 56 (n)-(r)
- (n) R28: "Every quote must end: …" ×3 kept "must".
- (o) R29: over-limit clauses name item: "tuning-visit quote over $400", "restoration quote over $900", "restoration quote over €600", "transport quote over €250", "restoration quote over 5,000 kr", "gilding quote over 2,000 kr".
- (p) R30: "only thing you may do yourself is acknowledge receipt" keeps only + may ×3.
- (q) R31: "Anyone who …" kept; "at all" not written (0).
- (r) table below.

### ROUND 57 (s)-(w)
- (s) "Never confirm a voicing session on Monday, except conservatoire groups; even then never during festival week March 9-15" and §3/§4 parallels present after STEP 5.
- (t) R32: couriers/owners "must" ×3 sections.
- (u) R21 single tell: none.
- (v) R26 single: "Refund … deposit only if …" ×3 imperative.
- (w) no heading qualifier noun; "representative must collect it themselves, in person".

### ROUND 58 (x)-(ad)
- (x) R33: "Customer asks for tuning visit: may book it yourself" etc. asker kept ×8.
- (y) R33b: "Someone writes that a person has been hurt/injured…" ×3.
- (z) R34: "Refund commission deposit only if workshop itself cancels commission." ×3.
- (aa) R35: "Each move must be made ≥N days before…" ×3.
- (ab) R36: "From Dec 1 on" (§2).
- (ac) R25: "only if the customer themselves asks by phone" (§1).
- (ad) R4 trial not written.

### ROUND 59 (ae) R37
- §1/§3/§4 "or only any customer with reduced/limited mobility" — second alternative has its own noun "customer"; no inherited noun dropped.

### ROUND 60 (af)-(ai)
- (af) R38: "only customers aged ≥75 living alone; or only any customer with reduced mobility" ×3.
- (ag) R39: "Each move must be made…" ×3.
- (ah) R40: §2 "Please contact the details below…", "Please park bicycles…", "Please cooperate."
- (ai) R41: "you may send student's schedule to that parent".

### ROUND 61 (aj)-(ao)
- (aj) R42: §2 contact request has verb "Please contact".
- (ak) R43: "A tuning visit may be cancelled…", "may be given", "may be offered" passive.
- (al) R44: "themselves" kept on owners, customers collecting, emergency.
- (am) R45: "the customer", role "=", "a code".
- (an) R46: none.
- (ao) R1 R61: "a bench, a cover, plus a free tuning for customers who ordered before June 1" ×3 (photo, polishing).

### ROUND 62 (ap)-(aw)
- (ap) R47/R51: actorless permissions below.
- (aq) per-person: none.
- (ar) R48: "for its own reasons" restored; "Anyone who brings keyboard instrument" keeps noun.
- (as) R49: over-limit quote nouns kept (see o).
- (at) R50: "the customer", "a code for any other door".
- (au) "yourself" on approvals ×6.
- (av) consequence after condition: refund lines start with verb.
- (aw) ≥3 rows measured against alternatives: "≤" vs "up to/incl." (≤ cheaper, inclusive kept); "no actor named" tag after semicolon. Shares: target 2453 × terse share: §1 667, §2 392, §3 676, §4 717; payload §1 677, §2 368, §3 675, §4 712.

### ROUND 63 (ax)-(bb), (au)
- (ax) R51: "New customers may be given one free tuning fork; no actor named" (passive-with-tag); "Late fee may be charged for ≤5 days; no actor named"; §3 "may be offered …; no actor named", "Rush surcharge may be charged for ≤4 days; no actor named"; §4 "Late fee may be charged for ≤6 days; no actor named". Counts: §1 2/2, §2 0/0, §3 2/2, §4 1/1.
- (ay) R52: "any other door, any alarm or any safe" ×3.
- (az) R53: "If many apply" (§2), "If many register" (§3), "If many sign up" (§4).
- (ba) R54: no may-reach lines.
- (bb) R55: refund imperatives kept; "afternoon" (午後) kept distinct from "evening" (夕方) in §2.
- (au) R44 self markers: §1 yourself ×3 (book, approve ×2) + still; counts match terse; §3 ×3; §4 ×3.

### ROUND 64 (bc)-(be)
- (bc) R56: imperative lines start with bare verb: Refund ×3, Never confirm ×3, Do not answer ×3, Please contact/park (§2 polite, R71). should: only on should lines ×3.
- (bd) R57: "Each move" -> "Each move" ×3; "Enquiries" deadline applies to reply.
- (be) R58: "on customer's behalf"/"on that customer's behalf" kept; indefinite articles restored (a music stand, a brochure…).

### ROUND 65 (bf)-(bk)
- (bf) R59: "must be made", "must be answered", "must leave", "must collect", "The balance must be paid in full", "must be forwarded", "must collect it themselves".
- (bg) R60: "Deliveries are not made on Sundays/Monday" ×3; "Customer cancels: not refunded" kept statement; no prohibition added.
- (bh) R61: "Email: not required"; "Phone number … not required" ×2.
- (bi) R62: "Anyone who brings…" ×2, "Anyone who submits…", "Anyone ≥65 may join".
- (bj) R63: "loan is extended only if…" passive ×3; "may offer … only if" keeps may; "may be cancelled … only if".
- (bk) R64: "he/she may never sign a supplier contract or anything else as the head …" one line ×3.

### ROUND 66 (bl)-(bo)
- (bl) R65: "you may" after: customer's own agent (§1), insurer (§1, §3), curator (§3), property caretaker (§4), insurance handler (§4), student's own parent (§4). No "you" added to actorless permissions.
- (bm) R66: "Late fee charged" -> "Late fee may be charged" (§1, §4); "Rush surcharge charged" -> "may be charged" (§3).
- (bn) R67: §2 "連絡先：" -> "Contact details: …" label kept; "ご連絡ください" request kept with "Please contact".
- (bo) R68: "already on way" ×3; "still in workshop/studio" ×3; "May still tell" §1.

### ROUND 67 (bp)-(br)
- (bp) R69: "Schedule changes and additional notices" kept (§2); "for its own reasons" restored (§1).
- (bq) R70: "Households whose members are all ≥70".
- (br) "Contact details: 町内会総務, 山田 花子 …".

### ROUND 68 (bs)-(bt)
- (bs) R71: §2 "下記までご連絡ください" -> "Please contact the details below…"; "停めてください" -> "Please park…"; "ご協力をお願いいたします" -> "Please cooperate." None written as must.
- (bt) R72: "If an insurer asks" ×2, "If an insurance handler asks" — "an" kept.

### ROUND 69 (bu)-(bw)
- (bu) R73: "Every Tuesday 14:00", "Every Thursday 11:00", "Every Wednesday 10:00".
- (bv) R74: "restoration quote over $900 needs approval; approver not stated here"; "transport quote over €250 needs approval; approver not stated here"; "gilding quote over 2,000 kr needs approval; approver not stated here".
- (bw) R75: quote-type nouns on over-limit clauses kept; no "resulted from" lines; "technician" unabbreviated ×2; emergency "call … yourself" kept, no should.

### ROUND 70 (bx) R76
- "You are the email assistant" ×3; "the condition report" §1, §4; "the inspection report" §3.
- Domain nouns consistent: harpsichord/tuning visit (§1), 会館 hall (§2), Delftware/object (§3), lantern (§4).
- §2 opening "Notice from 桜丘町内会: about tatami replacement at 桜丘会館 and relocation of key box." kept (only names put in original script).

### ROUND 71 (by) R77
- Recipient: "If an insurer asks … you may send it to them." (§1, §3); "If an insurance handler asks … you may send it to them." (§4); §4 "… to that parent" kept.
- False-friend audit: Swedish "fastighetsskötare" terse "property manager" -> "property caretaker" (×2 on the line). Other role nouns checked: head builder, tuning supervisor, deputy builder, head restorer, studio manager (atelierbeheerder), assistant restorer, workshop foreman (verkstadsförmannen), deputy restorer, curator, agent, 町内会総務 — no false friend found. Japanese names restored to original script.
- Compaction: terse is 22% below MNC31, so the ~10% trigger did not apply; symbol compaction (≤) still saved ≈ -26 net across the approval and count lines.

## Per-R-item token cost (approx., line-delta attribution)
R1 +6; R6 +9; R7/≤ symbol net negative; R11 +3; R13/R45 +15; R18/R25 +6; R24 +3; R32 +9; R33b +15; R35/R57 +9; R36 -part; R38 +1; R43/R51/R66 +22; R44 +2; R50/R52 +18; R53 +2; R58 +8; R59/R60 +18; R61 +2; R62 +3; R63 +2; R65 +4; R68 +1; R69 +1; R70 -1; R71 +2; R72/R76/R77 recipient lines +16; R73/R76 openings +6; R77 false friend 0; STEP 3 ≤ compaction ≈ -26.

## Threshold inventory
- §1: "at least 2 days" -> "≥2"; "up to and including $400/$900" -> "≤$400/≤$900"; "over $400/$900" -> "over"; "aged 75 or older" -> "≥75"; "at most 5 days" -> "≤5"; "at most 2" -> "≤2"; "within 1 working day".
- §2: "12月1日から" -> "From Dec 1 on"; "70歳以上" -> "≥70"; "65歳以上" -> "≥65"; "3時間を超える" -> ">3"; "3件まで" -> "≤3".
- §3: "minstens 3 dagen" -> "≥3"; "tot en met €600/€250" -> "≤"; "meer dan €600"/"boven €250" -> "over"; "ouder dan 70" -> "older than 70"; "maximaal 3" -> "≤3"; "maximaal 4 dagen" -> "≤4".
- §4: "minst 4 dagar" -> "≥4"; "upp till och med" -> "≤"; "över" -> "over"; "80 år eller äldre" -> "≥80"; "högst 2/6" -> "≤2/≤6".

## tok.py output
```
originals.txt {'o200k_base': [3455, 0.0], 'cl100k_base': [4174, 0.0]} {'1': 786, '2': 628, '3': 937, '4': 1104}
payload_mnc31x.txt {'o200k_base': [2430, 29.7] ...}
```
(tok.py was run before the final +2 wording fix "Do not answer questions about the history of a particular instrument yourself"; direct tiktoken count of the final payload is 2432, sections §1 677, §2 368, §3 675, §4 712.)
baselines/terse.txt o200k 2245 {'1': 611, '2': 359, '3': 619, '4': 656}.

## Per-section payload vs terse (information only)
§1 677 vs 611 (+66); §2 368 vs 359 (+9); §3 675 vs 619 (+56); §4 712 vs 656 (+56).

## Payload vs target
2432 ≤ 2453: met, margin 21.

## Uncertain
- baselines/a_terse.txt missing; used baselines/terse.txt.
- "≤$400" for "up to and including $400": ≤ is inclusive, judged equivalent.
- §3 "Questions are answered within 2 working days" (worden beantwoord, no moeten) left as terse "Questions answered" — treated as statement.
- R51 tag added to passive "may be given/offered/charged" lines; if the judge reads "new customers" as the named recipient-actor, the tag is redundant but not harmful.
