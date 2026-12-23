# NOTE-mnc31x — AIL Round 69, MNC31x-R69 encoder

## Files opened
- /workspace/jordan-context/ailang/machine/round69/dispatch/enc_mnc31x.txt
- /workspace/jordan-context/ailang/machine/round69/MNC31x-R69-RULES.md
- /workspace/jordan-context/ailang/machine/round69/originals.txt
- /workspace/jordan-context/ailang/machine/round69/baselines/a_terse.txt

Not opened: questions.json, any *_sealed folder, payload_mnc31.txt, NOTE-mnc31.md, other rounds' files.

## Counts (o200k_base)
- originals.txt: 3252 (§1 796, §2 675, §3 831, §4 950)
- baselines/a_terse.txt: 2216 (§1 657, §2 401, §3 546, §4 612)
- payload_mnc31x.txt: 2325 (§1 705, §2 396, §3 579, §4 645)
- Target: round(0.85 × 2744) = 2332. Met: yes (2325 ≤ 2332, margin 7).
- Payload vs terse (information only): +109.
- Payload vs MNC31 2744: 15.27% below.

## Method
STEP 1: payload started as a copy of a_terse.txt, with §N lines kept.
STEP 2: terse lines were edited only where an R-item failed, using the shortest passing fix. For restorations of ≥3 o200k, a cheaper alternative was measured where one existed (see cost-recovery log).
STEP 3: the two ROUND 58 budget changes were checked first (neither "(unnamed)" nor "at all" was present, savings 0). Then non-safety §2 boilerplate was removed: the greeting/announcement paragraph (−14) and the thank-you sentence (−10). The signature line was kept. No protected token or STEP 2 restoration was cut.
STEP 4 and STEP 5 follow below.

## TOKEN LOG
Running total starts at terse 2216. Deltas are measured in context on the whole file.

| # | before -> after | Δ | R-item / kind | running | wrong reading of the terse line |
|---|---|---|---|---|---|
| 1 | '; not otherwise.' -> '; not checked otherwise.' (§1) | +1 | R60 | 2217 | dropped verb reads as an instruction not to check |
| 2 | 'Ruth Keene = accounts clerk.' -> 'Ruth Keene = the accounts clerk.' | +1 | R45 | 2218 | role descriptor lost its article |
| 3 | 'up to 6 residential' -> '≤6 residential' | −2 | R7 | 2216 | count limit written in words |
| 4 | 'Bookings may be moved once.' -> 'Bookings may be moved once; no actor named.' | +4 | R51 | 2220 | reader invents who may move |
| 5 | 'If customer asks to move' -> 'If a customer asks to move' | +1 | R72 | 2221 | dropped "a" narrows the condition |
| 6 | 'Each move at least 3 days before original appointment.' -> 'Each move must be made ≥3 days before original appointment.' | +1 | R35/R57 | 2222 | bare deadline reads as a condition of the permission |
| 7 | 'Customer cancels panel restoration >72 h before start: refund full,' -> 'If a customer cancels panel restoration >72 h before start, refund in full,' | +3 | R56/R72/R8 | 2225 | noun-first line reads as a description; "in full" dropped |
| 8 | 'Studio must reschedule restoration: charge nothing,' -> 'If studio must reschedule restoration, charge nothing,' | +1 | R56 | 2226 | consequence starts from a noun label |
| 9 | 'Late collection fee chargeable at most 5 days.' -> 'Late collection fee may be charged for ≤5 days; no actor named.' | +4 | R66/R51 | 2230 | "chargeable" reads as a statement of practice |
| 10 | 'Restoration slot held only if' -> 'Restoration slot is held only if' | +1 | R63 | 2231 | bare participle reads as an instruction |
| 11 | 'Any kiln-firing request goes' -> 'Any request about kiln firing goes' | +0 | R10 | 2231 | narrower than any request about kiln firing |
| 12 | 'Customer asks for care leaflet: may send one.' -> 'If a customer asks for a care leaflet, you may send one.' | +4 | R65/R72/R58 | 2235 | bare "may" can be given to the customer |
| 13 | insurer line: add 'If' and 'you may send it.' | +1 | R65 | 2236 | permission given to the insurer |
| 14 | building-manager line: add 'If' and 'you may book survey' | +1 | R65 | 2237 | permission given to the manager |
| 15 | 'Cancel site visit on customer's behalf only if' -> 'You may cancel site visit on customer's behalf only if' | +2 | R23/R63 | 2239 | bare Cancel reads as a duty; original is may ... only if |
| 16 | 'forward to Ruth Keene' -> 'forward request → Ruth Keene' | +1 | R18 | 2240 | can be read as sending the customer to Ruth |
| 17 | 'never give code for any other door, alarm or safe.' -> 'never give out a code for any other door, any alarm or any safe.' (§1) | +4 | R50/R52 | 2244 | alarm/safe read as specific items |
| 18 | 'May give customer spare hanging hook.' -> 'May give the customer a spare hanging hook.' | +2 | R50/R58 | 2246 | recipient and hook specificity change |
| 19 | new-clients list -> 'a care leaflet, a cotton cloth, plus a free photo ... for clients who booked before December 1.' | +4 | R1/R58 | 2250 | date limit attaches to the leaflet and cloth |
| 20 | free-collection line -> 'only clients aged ≥75 living alone; or only any client with reduced mobility.' | +0 | R38/R7 | 2250 | "only" may not carry to the OR alternative |
| 21 | 'Anyone bringing broken panel' -> 'Anyone who brings broken panel' | +1 | R62 | 2251 | narrowed to a customer |
| 22 | 'May send building owner' -> 'May send the building owner' (§1) | +1 | R50 | 2252 | any building owner |
| 23 | Samir line -> 'the finishing technician ... may never sign a supplier contract or anything else as studio manager.' | +4 | R45/R6/R64 | 2256 | dropped verb makes the ban a description |
| 24 | 'Saturdays: don't book new site visits.' -> 'On Saturdays, don't book new site visits.' | +1 | R56 | 2257 | label reads as a description |
| 25 | 'No deliveries Sundays.' -> 'Deliveries are not made on Sundays.' | +4 | R60 | 2261 | No-X reads as an instruction |
| 26 | 'Should suggest backup collection date. Every Friday' -> 'should: suggest backup collection date.' + newline + 'Every Friday' | +1 | R11 | 2262 | "Should" sentence is not the label; split keeps should: off the Friday duty |
| 27 | 'writes a visitor was cut by glass' -> 'writes that a visitor was cut by glass' | +1 | R33b | 2263 | reporting trigger blurred |
| 28 | 'press clean cloth on cut' -> 'press a clean cloth on cut' (§1) | +1 | R58 | 2264 | specific cloth |
| 29 | 'use as usual.' -> 'residents may use them as usual.' | +3 | R23 | 2267 | reads as an instruction, not a permission |
| 30 | 'By Jan 11 (Mon) 18:00, remove ...' -> 'Please remove ... by Jan 11 (Mon) 18:00.' | +0 | R71 | 2267 | polite request read as mandatory |
| 31 | households line -> 'Only households whose members are all ≥70, or households with a member with limited mobility,' | +0 | R70 | 2267 | all-member scope / OR attachment |
| 32 | 'Max 2 racks per household' -> '≤2 racks per household' | −1 | R7 | 2266 | count symbol |
| 33 | 'Return by Jan 20.' -> 'Residents must return borrowed racks by Jan 20.' | +4 | R59 | 2270 | bare Return drops must. Alt 'Borrowed racks must be returned by Jan 20.' was +5, so the cheaper actor form was kept |
| 34 | 'Rack applications from Jan 5.' -> 'Rack applications may be made from Jan 5 on; no actor named.' | +8 | R51/R36 | 2278 | noun label drops the permission. Alt 'It is allowed to apply for racks from Jan 5 on; no actor named.' was +10, so the cheaper passive-with-tag test form was kept |
| 35 | 'submit completed forms only to management office.' -> 'please submit completed forms only to management office.' | +1 | R71 | 2279 | bare submit reads as a hard command |
| 36 | 'One form per household.' -> 'Each household may submit ≤1 form.' | +3 | R7 | 2282 | bare count drops the permission and ≤ |
| 37 | 'walk slowly.' -> 'please walk slowly.' | +1 | R71 | 2283 | bare imperative reads as a strict duty |
| 38 | 'further notices' -> 'additional notices' | +0 | R69 | 2283 | scope word 추가 |
| 39 | 'Inquiries or complaints to contact below.' -> 'Please send inquiries or complaints to contact below.' | +1 | R42/R71 | 2284 | verbless phrase reads as a label |
| 40 | 'Contact: ... Park Seo-yeon' -> 'Contact details: ... 박서연' | −1 | R67 | 2283 | label stays a label; name restored to Hangul |
| 41 | 'Helena Duarte is workshop manager' -> 'Helena Duarte is the workshop manager' | +1 | R45 | 2284 | role article |
| 42 | 'Marta Lopes = accountant.' -> 'Marta Lopes = the accountant.' | +1 | R45 | 2285 | role article |
| 43 | 'approver not indicated here' -> 'approver not stated here' | +0 | R74 | 2285 | required explicit phrase |
| 44 | §3 customer asks to change date: add 'a' and 'you may' | +2 | R65/R72 | 2287 | bare may given to the customer |
| 45 | 'Each change at least 2 days before original date.' -> 'Each change must be made ≥2 days before original date.' | +1 | R35/R57 | 2288 | must missing |
| 46 | 'If an insurer asks for panel condition report, may send it.' -> '... a panel condition report, you may send it.' | +2 | R65/R58 | 2290 | bare may given to the insurer |
| 47 | síndico line: 'may schedule' -> 'you may schedule' | +1 | R65 | 2291 | bare may after the manager |
| 48 | 'Panel reserved only if' -> 'Panel is reserved only if' | +1 | R63 | 2292 | participle |
| 49 | 'Inspection may be rescheduled once.' -> '... once; no actor named.' | +4 | R51 | 2296 | tag missing |
| 50 | 'Customer cancels restoration >72 h ahead: return deposit in full,' -> 'If a customer cancels restoration >72 h ahead, return deposit in full,' | +2 | R56/R72 | 2298 | noun-first consequence |
| 51 | 'Clients over 70' -> 'Clients >70' | −1 | R7 | 2297 | exclusive threshold symbol |
| 52 | 'Anyone bringing broken tile' -> 'Anyone who brings broken tile' | +1 | R62 | 2298 | who dropped |
| 53 | §3 code list -> 'never give a code for any other door, any alarm or any safe.' | +3 | R50/R52 | 2301 | determiner not repeated |
| 54 | 'collected by owners' -> 'collected by their owners' (§3) | +1 | R3 | 2302 | possessor dropped |
| 55 | 'forward to Marta Lopes' -> 'forward request → Marta Lopes' | +1 | R18 | 2303 | routing |
| 56 | 'Saturdays: don't schedule new inspections.' -> 'On Saturdays, don't schedule new inspections.' | +1 | R56 | 2304 | label |
| 57 | 'No deliveries Sundays.' -> 'Workshop does not make deliveries on Sundays.' | +4 | R60 | 2308 | statement as No-X |
| 58 | 'free cleaning kit' -> 'a free cleaning kit' | +1 | R58 | 2309 | indefinite article |
| 59 | 'May send building owner' -> 'May send the building owner' (§3) | +1 | R50 | 2310 | missing the |
| 60 | André Costa line -> 'the finishing technician ... may never sign a supplier contract ...' | +4 | R45/R6 | 2314 | ban verb dropped |
| 61 | 'Advisable to suggest alternative pickup date. Every Wednesday' -> 'should: suggest alternative pickup date.' + newline + 'Every Wednesday' | −1 | R11 | 2313 | Advisable is not the should: label |
| 62 | §3 'writes a visitor' -> 'writes that a visitor' | +1 | R33b | 2314 | that dropped |
| 63 | §3 'press clean cloth' -> 'press a clean cloth' | +1 | R58 | 2315 | missing a |
| 64 | §3 '; not otherwise.' -> '; not checked otherwise.' | +1 | R60 | 2316 | dropped verb |
| 65 | 'Hanna Böhm = accountant.' -> 'Hanna Böhm = the accountant.' | +1 | R45 | 2317 | role article |
| 66 | §4 customer wants to move: add 'a' and 'you may' | +2 | R65/R72 | 2319 | bare may |
| 67 | 'Each move at least 4 days ...' -> 'Each move must be made ≥4 days ...' | +1 | R35/R57 | 2320 | must missing |
| 68 | 'Customer cancels repair >48 h before start: refund deposit in full,' -> 'If a customer cancels repair >48 h before start, refund deposit in full,' | +2 | R56/R72 | 2322 | noun-first |
| 69 | 'may be charged for at most 5 days.' -> 'may be charged for ≤5 days; no actor named.' | +2 | R51/R7 | 2324 | tag missing |
| 70 | property-manager line: 'may arrange' -> 'you may arrange' | +1 | R65 | 2325 | bare may |
| 71 | §4 insurer line: 'may send it' -> 'you may send it' | +1 | R65 | 2326 | bare may |
| 72 | 'Appointments may be moved once.' -> '... once; no actor named.' | +4 | R51 | 2330 | tag missing |
| 73 | §4 code list -> 'never give out a code for any other door, any alarm or any safe.' | +4 | R50/R52 | 2334 | list determiner |
| 74 | §4 'collected by owners' -> 'collected by their owners' | +1 | R3 | 2335 | possessor |
| 75 | 'forward to Hanna Böhm' -> 'forward request → Hanna Böhm' | +1 | R18 | 2336 | routing |
| 76 | 'Saturdays: don't book new inspections.' -> 'On Saturdays, don't book new inspections.' | +1 | R56 | 2337 | label |
| 77 | 'No deliveries Sunday.' -> 'Deliveries are not made on Sunday.' | +4 | R60 | 2341 | No-X |
| 78 | 'Finished musical clocks collectible ...' -> 'Finished musical clocks may be collected ...; no actor named.' | +6 | R66/R51 | 2347 | collectible drops may |
| 79 | 'up to 3 replacement combs' -> '≤3 replacement combs' | −2 | R7 | 2345 | count symbol |
| 80 | §4 free collection -> 'only customers >80 living alone; or only any customer with limited mobility.' | +0 | R38 | 2345 | only on the OR alternative |
| 81 | 'Anyone bringing damaged musical clock' -> 'Anyone who brings damaged musical clock' | +1 | R62 | 2346 | who dropped |
| 82 | 'Should suggest backup collection date. Every Thursday' -> 'should: suggest backup collection date.' + newline + 'Every Thursday' | +1 | R11 | 2347 | Should sentence |
| 83 | §4 'writes a visitor was injured' -> 'writes that a visitor was injured' | +1 | R33b | 2348 | that dropped |
| 84 | §4 '; not otherwise.' -> '; not checked otherwise.' | +1 | R60 | 2349 | dropped verb |
| 85 | removed §2 greeting/announcement paragraph | −14 | STEP 3 boilerplate | 2335 | non-safety prose |
| 86 | removed §2 thank-you sentence | −10 | STEP 3 boilerplate | 2325 | non-safety prose |
| 87 | moved 'should:' to the start of its own line in §1, §3, §4 (newline before should:) | 0 | R11 line-start label | 2325 | label must start the line |

STEP 2 net: 2216 -> 2349 (+133). STEP 3: −24. Final 2325.

## Lines checked and left unchanged (per section, approximate)
Rule-bearing lines already passing were left as terse wrote them: §1 about 18 unchanged clauses (approval limits, refunds-only Miriam, quote sentence, emergency call, Monday exception chain); §2 about 16 (dates, afternoon exception, fees, lottery, form contents, fan afternoon/evening); §3 about 16 (staff receipt statement, late-delivery resulted-from, refund only if, Monday chain); §4 about 18 (workshop accepts list, late-collection fee statement, cancellation fees, price and photo prohibitions).

## STEP 3 cuts kept
- §2 greeting and announcement paragraph: −14
- §2 thank-you sentence: −10
- STEP 3 total: −24
- ROUND 58 budget changes: R13 "(unnamed)" not added, savings 0 (not present in terse). R31 "at all" not written, savings 0.
- R4 article trial: not written.

## Per-section budget shares (target 2332 × terse share)
- §1 share 691.4, payload 705 (+13.6)
- §2 share 422.0, payload 396 (−26.0)
- §3 share 574.6, payload 579 (+4.4)
- §4 share 644.0, payload 645 (+1.0)

## STEP 4 diff (selected)
- Articles: "the accounts clerk", "the workshop manager", "the accountant", "the finishing technician", "the customer", "the building owner", "a spare hanging hook", "a care leaflet", "a cotton cloth", "a free photo", "a free cleaning kit", "a clean cloth", "a supplier contract", "a code" — restored where terse dropped them. Fixed.
- Possessors: "their owners" restored in §3 and §4. "customer's own" / "client's own" kept. Fixed/kept.
- Topic preposition: "Any request about kiln firing" restored. Fixed.
- Completeness: "refund in full" restored in §1. "in full" kept elsewhere. Fixed.
- Reflexives: yourself / itself / themselves / in person / on your own→yourself kept from terse. Kept.
- Modals: may restored on permissions and impersonal permissions; must restored on timing duties and the rack return; should: label on recommendations. Fixed.
- Actors: "you" restored after third-party conditions; "no actor named" added on actorless permissions; residents named on the private-machine permission. Fixed.

### ROUND 53 items
- R3 "may apply" actors: §2 rack applications are impersonal; written "Rack applications may be made from Jan 5 on; no actor named." No invented actor.
- R4 "any" on prohibition objects: code lines keep "any" and now repeat it (R52). Trial form not written.
- R6 never-list subjects: shared-qualifier bans kept as one ban with the verb restored ("may never sign a supplier contract or anything else as ..."), following later R64 rather than splitting.
- R8 completeness: "in full" / "paid in full" kept or restored.
- R9 reflexive position: "yourself", "themselves", "in person" stay on the verb.

### ROUND 54 (a)-(h)
- (a) R18: "forward request → Ruth Keene"; "forward request → Marta Lopes"; "forward request → Hanna Böhm". Never "refer to".
- (b) R19: recipients kept: couriers, the customer, the building owner, that client.
- (c) R20/R11: "New clients may receive a free cleaning kit" keeps "may". No bare label built from a permission.
- (d) R14: self-approval limits name the quote type (panel-restoration / leading-repair; panel-restoration / tile-cleaning; repair / restoration).
- (e) R21: emergency "tell/write the customer" lists stay under one verb, with the customer's own action inside the list.
- (f) R7: count limits written ≤6, ≤2, ≤1, ≤3, ≤5.
- (g) R11: no explicit "not mandatory" beside should:. "preferred colour not required", "Email not required", "serial number not required" are not-required lines, kept as "not required".
- (h) R22: no new hyphenated place-noun compounds. Existing hyphens (rear-cage, panel-restoration) match compound modifiers already in terse/original usage.

### ROUND 55 (i)-(m)
- (i) R23 permission verbs vs payload "may":
  - §1 original permissions: approve quotes ×2, approve refunds, approve colour samples, approve ≤6, bookings may be moved, customer asks move, leaflet, insurer, building manager, cancel on behalf, may say passed on, give code, spare hook, anyone may leave, send schedule, may sign notes. Payload keeps may / "may be" on each.
  - §2: private machines may be used; households may borrow; applications may be made; forms available (가능) kept as "available"; each household may submit ≤1.
  - §3: approve ×2, refunds, change date, insurer, síndico, inspection may be rescheduled, anyone may leave, give code, may tell forwarded, new clients may receive, send schedule, may sign.
  - §4: approve ×2, refunds, move appointment, storage fee may be charged, property manager, insurer, appointments may be moved, give code, may tell forwarded, clocks may be collected, each customer may order, anyone may leave, may sign.
  - No permission was turned into a bare imperative or a label.
- (j) R24: cancel/move triggers name the object (panel restoration, restoration appointment, restoration, repair).
- (k) R25: "Don't answer insurance questions yourself; forward request → ..." kept on one line in §1, §3, §4. "owner must collect in person" kept.
- (l) R26: "charge nothing, offer 10% off" (§1) and "charge nothing, offer 20% off" (§4) stay imperative pairs.
- (m) R7: "Each household may submit ≤1 form" keeps the submit/apply verb. "Rack applications may be made" keeps the permission verb.

### ROUND 56 (n)-(r)
- (n) R28: "Every quote must end:" kept with "must" in §1, §3, §4. Quoted sentences verbatim.
- (o) R29: over-limit approval clauses: "above, need approval" refers to the quote type named in the same sentence (panel-restoration / leading-repair, etc.). Item is named in the permission half. No bare "more".
- (p) R30: no "the only thing you may do yourself" line. Not applicable. 0.
- (q) R31: "any client with reduced mobility" / "any customer with limited mobility" keep "any". "at all" not written. 0.
- (r) per-R-item table below.

### ROUND 57 (s)-(w)
- (s) never-lines still prohibitive after STEP 5: "Never copy/cc ...", "Never confirm ...; even then never during ...", "never give out a code ...", "Never state spare-part purchase price". Present. No STEP 5 undo was needed.
- (t) R32: "Couriers ... must leave", "Deliverers ... must leave", "owner must collect in person", forgotten items "must be collected by their owners". Kept.
- (u) R21 single "tell <role> to": none in these passages. Emergency tell-lists kept under one verb.
- (v) R26 single consequences: "refund in full", "refund half", "return deposit in full", "return half" stay imperative.
- (w) R3/R25: heading group not separately required beyond residents. "owner must collect in person" kept.

### ROUND 58 (x)-(ad)
- (x) R33: who-asks lines keep the asker and "you may": move appointment, care leaflet, change date, move repair appointment.
- (y) R33b: "If someone writes that ..." restored in §1, §3, §4.
- (z) R34: "Refund deposit only if studio itself cancels", "Waive rush fee only if ...", "Refund rush fee only if ..." stay imperative.
- (aa) R35: "must be made" restored on each move/change.
- (ab) R36: "1월 5일부터" -> "from Jan 5 on". Form (b). Original-words echo not added (ROUND 63 no echoes). 
- (ac) R25 requester "personally requests": no such line.
- (ad) R4 article trial ended, not written.
- Budget-change savings: 0 and 0.

### ROUND 59 (ae)
- R37: "or any client with reduced mobility", "or households with a member with limited mobility", "or only any customer with limited mobility" repeat the noun. Cost included in R38/R70 rows (0).

### ROUND 60 (af)-(ai)
- (af) R38: exclusive free-collection lines carry "only" on both alternatives. §2 "Only households ..." kept. "only 2 washing machines" kept. "only to management office" kept.
- (ag) R39: "Each move" / "Each change" kept.
- (ah) R40: imperatives keep verbs: Check, Answer, send, refund, Please remove, please submit.
- (ai) R41: "on that client's behalf" kept where the original names that client.

### ROUND 61 (aj)-(ao)
- (aj) R42: "Please send inquiries or complaints to contact below." has a contact verb. The separate "Contact details:" line is a verbless label (R67).
- (ak) R43: "Bookings may be moved once", "Appointments may be moved once", "Inspection may be rescheduled once" stay passive.
- (al) R44: emergency "yourself" and "themselves" kept.
- (am) R45: role articles restored as listed above.
- (an) R46: no blanket "no discount" line in these passages.
- (ao) R1 ROUND 61: "a care leaflet, a cotton cloth, plus a free photo ... for clients who booked before December 1."

### ROUND 62 (ap)-(aw)
- (ap) R47/R51: actorless permissions use the passive-with-tag form.
- (aq) R47 per-person: "Each household may submit ≤1 form"; "Each customer may order ≤3 replacement combs".
- (ar) R48: "clients who booked before December 1"; "without names"; audience kept.
- (as) R49: over-limit approval clauses keep the quote type in the same sentence. No separate ">N places in same course" line.
- (at) R50: "the customer", "the building owner", "a code for any other door".
- (au) R44 self-approval: "yourself" kept on approval lines. §1 also "on your own" rendered "yourself" by terse.
- (av) R26 ROUND 62: imperative consequences follow their conditions.
- (aw) cost recovery: rack-application default form +10 vs test form +8, test form kept. Return passive +5 vs "Residents must return ..." +4, cheaper kept. Symbol cuts: ≤6 −2, ≤2 −1, ≤3 −2. Shares above.

### ROUND 63 (ax)-(bb), (au)
- (ax) R51 lines, all passive-with-tag test form:
  - §1 "Bookings may be moved once; no actor named."
  - §1 "Late collection fee may be charged for ≤5 days; no actor named."
  - §2 "Rack applications may be made from Jan 5 on; no actor named."
  - §3 "Inspection may be rescheduled once; no actor named."
  - §4 "Storage fee 6 EUR/day may be charged for ≤5 days; no actor named."
  - §4 "Appointments may be moved once; no actor named."
  - §4 "Finished musical clocks may be collected ...; no actor named."
  - Counts: original actorless permissions §1 2, §2 1, §3 1, §4 3. Payload "no actor named" lines: §1 2, §2 1, §3 1, §4 3.
- (ay) R52: three code lists repeat "any" on door, alarm and safe.
- (az) R53: "If many applications, decided by lottery." stays vague.
- (ba) R54: no may-reach line. Caps stay caps.
- (bb) R55: "refund"/"return"/"waive" stay imperative. §2 afternoon vs evening kept distinct (Jan 14 afternoon; fan afternoon / evening).
- (au) ROUND 63 self markers: terse "yourself" on self-approval kept; emergency "yourself" kept. Counts match the originals' self markers as rendered.

### ROUND 64 (bc)-(be)
- (bc) R56: imperative consequences rewritten to start with "If ..., <verb>" or the bare verb. Saturday labels removed. should: lines are recommendations only and sit on their own lines, not on the weekly send duty.
- (bd) R57: move -> move; change -> change; move -> move. Nouns match.
- (be) R58: "on that client's behalf" / "on customer's behalf" kept. Indefinite articles restored as listed.

### ROUND 65 (bf)-(bk)
- (bf) R59: "Residents must return borrowed racks by Jan 20."; "must include"; "must be collected"; "must leave"; "Balance must be paid in full at collection"; "must be made".
- (bg) R60: "not checked otherwise" ×3; "Deliveries are not made on Sundays/Sunday"; "Workshop does not make deliveries on Sundays"; "Management office does not send items"; "Staff do not sign receipt ...". No "never"/"don't" added to those statements.
- (bh) R61: "preferred colour not required"; "Email not required"; "serial number not required".
- (bi) R62: "Anyone who brings ..." in §1, §3, §4.
- (bj) R63: passive only-if lines restored with "is held" / "is reserved" and no "may". "You may cancel ... only if" keeps may.
- (bk) R64: Samir / André bans stay one line: "may never sign a supplier contract or anything else as ...".

### ROUND 66 (bl)-(bo)
- (bl) R65: "you may" restored after customer / insurer / building manager / síndico / property manager conditions. No "you" added to actorless permissions.
- (bm) R66: "Late collection fee may be charged"; "Finished musical clocks may be collected".
- (bn) R67: "Contact details: ... 박서연 ..." kept as a verbless label. The inquiry request with 알려 주세요 keeps "Please send".
- (bo) R68: "already" kept in all three emergency replies; "still" kept in §3 and §4; "already disassembled" kept in conditions.

### ROUND 67 (bp)-(br)
- (bp) R69: "additional notices" kept; "at reception" kept; "workshop itself" kept for ihrerseits. STEP 3 did not cut them. Cost 0.
- (bq) R70: "Only households whose members are all ≥70" . Cost 0 vs terse "all members are aged 70+".
- (br) R67 follow-up: "Contact details: management office facilities officer 박서연, 02-555-0176 (weekdays 09:00–18:00)."

### ROUND 68 (bs)-(bt)
- (bs) R71: "Please remove ... by Jan 11 (Mon) 18:00"; "please submit completed forms only to management office"; "please walk slowly"; "Please send inquiries or complaints to contact below." Request framing, not must.
- (bt) R72: "If a customer asks/cancels/wants" restored. "If an insurer asks" kept "an".

### ROUND 69 (bu)-(bw)
- (bu) R73: "Every Friday 16:00, send Miriam Adler weekly restoration log."; "Every Wednesday 15:00, send Helena Duarte weekly restoration report."; "Every Thursday 16:30, send Luise Krüger weekly repair overview." "Every <Weekday>" retained.
- (bv) R74: §1 "approver not stated here"; §3 "approver not stated here" (was "indicated"); §4 "approver not stated here".
- (bw) R75: over-limit "above, need approval" keeps the quote type in the same sentence. §3 "unless delay resulted from incorrect data sent by customer" kept. "technician" unabbreviated in all three emergency lines. Emergency "must call" kept, never "should".

## Per-R-item token cost (sum of TOKEN LOG rows; combined rows counted under the first listed item)
- R1 +4
- R3 +2
- R6/R45/R64 +8 (two ban lines)
- R7 −2 −1 −1 −2 +3 = −3
- R10 0
- R11 +1 −1 +1 = +1, plus newline splits 0
- R18 +3
- R23 +2 +3 = +5 (one combined with R63)
- R33b +3
- R35/R57 +1 +1 +1 = +3
- R36 included in rack row
- R38 0 +0
- R45 +1 +1 +1 +1 = +4
- R50/R52 +4 +2 +1 +3 +1 +4 = +15
- R51 +4 +4 +8 +4 +2 +4 = +26 (some combined with R66)
- R56 +3 +1 +1 +2 +1 +1 +2 +1 = +12 (some combined)
- R58 +1 +1 +1 = +3 (others combined)
- R59 +4
- R60 +1 +4 +4 +4 +1 +1 = +15
- R62 +1 +1 +1 = +3
- R63 +1 +1 = +2
- R65 +1 +1 +2 +2 +1 +1 +2 +1 +1 = +12
- R66 combined with R51
- R67 −1
- R69 0
- R70 0
- R71 0 +1 +1 +1 = +3
- R72 included in combined rows
- R74 0
- STEP 3 −24

## Threshold inventory
- §1: up to 480 USD -> up to 480 USD; up to 6 -> ≤6; more than 72 hours -> >72 h; at least 3 days -> ≥3 days; at most 5 days -> ≤5 days; 75 or older -> ≥75; once -> once.
- §2: 만 70세 이상 -> ≥70; 최대 2대 -> ≤2; 5일을 넘으면 -> >5 days; 1장만 -> ≤1; 1월 5일부터 -> from Jan 5 on; 신청서가 많은 경우 -> if many applications.
- §3: até 600 / 300 EUR -> up to 600 / 300 EUR; pelo menos 2 dias -> ≥2 days; mais de 72 horas -> >72 h; mais de 70 anos -> >70.
- §4: bis 450 EUR -> up to 450 EUR; mindestens 4 Tage -> ≥4 days; mehr als 48 Stunden -> >48 h; höchstens 5 Tage -> ≤5 days; bis zu 3 -> ≤3; über 80 -> >80.

## tok.py
```
originals.txt {'o200k_base': [3252, 0.0], 'cl100k_base': [4071, 0.0]} {'1': 796, '2': 675, '3': 831, '4': 950}
payload_mnc31x.txt {'o200k_base': [2325, ...]} {'1': 705, '2': 396, '3': 579, '4': 645}
baselines/a_terse.txt {'o200k_base': [2216, 31.9], 'cl100k_base': [2279, 44.0]} {'1': 657, '2': 401, '3': 546, '4': 612}
```

## Per-section payload vs terse (information only)
- §1 705 vs 657 (+48)
- §2 396 vs 401 (−5)
- §3 579 vs 546 (+33)
- §4 645 vs 612 (+33)

## Payload vs target
2325 ≤ 2332. Met.

## Uncertain
- R6 says a never-list tail gets its own clause; R64 says the shared-qualifier ban stays one line. Followed R64.
- R56 vs R71: polite §2 requests keep "Please"/"please" rather than a bare verb, following the later R71.
- "May give couriers ..." still starts with bare "May"; the original names "You". Left because it is not an actorless permission and "may" is present.
- Greeting and thank-you removal is non-safety boilerplate. The management-office signature was kept.
