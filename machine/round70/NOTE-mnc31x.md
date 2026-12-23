# NOTE-mnc31x — round 70 (MNC31x-R70)

## Files opened
- RULES: /workspace/jordan-context/ailang/machine/round70/MNC31x-R70-RULES.md
- ORIGINAL: /workspace/jordan-context/ailang/machine/round70/originals.txt
- TERSE: /workspace/jordan-context/ailang/machine/round70/baselines/a_terse.txt
- tools2/tok.py was run for STEP 5 (measurement tool, not a content file).
- Not opened: questions.json, any *_sealed folder, payload_mnc31.txt, NOTE-mnc31.md, other rounds.

## Counts (o200k_base)
- originals.txt: 3089 (§1 800, §2 430, §3 908, §4 951)
- baselines/a_terse.txt: 2432 (§1 744, §2 365, §3 654, §4 669)
- payload_mnc31x.txt: 2477 (§1 766, §2 365, §3 666, §4 680)
- MNC31 payload (given): 2654
- Target: round(0.85 × 2654) = 2256
- Target met? NO. Overrun: 2477 − 2256 = +221.
- Payload vs terse (information only): +45.
- Payload vs MNC31: 2477 / 2654 = 93.3% (−6.7%), short of the −15% goal.
- Round 68 size strategy trigger: terse 2432 is 8.4% below MNC31 2654, not within ~5%, so the special trigger does not apply; non-safety scaffolding was still compacted in STEP 3 (see below).
- Why the target is missed: terse alone (2432) is already 176 above 2256. STEP 2 restorations required by the R-list add a net +92 (to 2524). STEP 3 safe cuts recovered −47 (to 2477). Reaching 2256 would require dropping protected tokens or required restorations, which R27 and the STEP 5 rules forbid. Stopped and reported.

## TOKEN LOG
Running total starts at terse = 2432. STEP 2 in order, then STEP 3 kept cuts. Combined edits are split by item where noted; the measured delta is the whole edit.

### STEP 2
1. 'working days; never at any other time.' -> 'working days; it is not checked at any other time.' +3, R60, 2435. Terse "never" reads as a prohibition to the assistant; original is a statement that the inbox is not checked then.
2. 'but never a restoration contract or anything else as workshop director.' -> 'but he may never sign a restoration contract or anything else as workshop director.' +3, R6/R16/R64, 2438. Terse dropped "he may" and the verb "sign", so the ban reads as a fragment and its actor/verb can be lost. Kept as one ban (R64).
3. 'for up to 3 instruments at one church. More than 3 needs approval;' -> 'for ≤3 instruments at one church. A tuning visit covering >3 instruments needs approval;' +1, R7 + R29/R49, 2439. Terse "More than 3" names no item; a reader could apply the approval rule to quotes or other counts.
4. 'up to £1,200; above £1,200, not before Eleanor Hartwell, the workshop director, approves.' -> 'up to £1,200. Do not send a restoration quote above £1,200 before Eleanor Hartwell, the workshop director, approves it.' +5, R56/R40, 2444. Terse "not before" has no verb or object, so it reads as a description rather than a prohibition on sending the quote. Alt: 'up to £1,200; do not send a restoration quote above £1,200 before Eleanor Hartwell, the workshop director, approves it.' same 30 tokens for the span; kept the period form.
5. 'you may move it once, free, at least 3 days before the original tuning date.' -> 'you may move it once, free. Each move must be made ≥3 days before the original tuning date.' +3, R35/R39/R57, 2447. Terse folds the deadline into the free-move permission, so it reads as a condition of the free move, and "must"/"each move" are gone.
6. 'forward to Priya Nandakumar' -> 'forward request → Priya Nandakumar' +2, R18, 2449. Terse "forward to" drops the request object.
7. 'even then, never on Good Friday or Holy Saturday.' -> 'even then, never confirm a Saturday tuning on Good Friday or Holy Saturday.' +4, R16/R6, 2453. Terse drops the prohibitive verb and object in the "even then" chain.
8. 'a code for any other door, alarm or loft hatch.' -> 'a code for any other door, any alarm or any loft hatch.' +2, R52, 2455. Terse lets "alarm" and "loft hatch" be read as specific items rather than any alarm / any loft hatch.
9. 'call the duty line 0161 555 0148 yourself.' -> 'you must call the duty line 0161 555 0148 yourself.' +2, R75, 2457. Terse bare imperative drops the emergency "must".
10. 'A late-collection fee may be charged for at most 4 days.' -> 'A late-collection fee may be charged for ≤4 days; no actor named.' +2, R51 + R7, 2459. Terse passive permission has no "no actor named" tag, so a reader may invent an actor.
11. 'Anyone bringing a damaged organ pipe' -> 'Anyone who brings a damaged organ pipe' +1, R62, 2460. Terse participle narrows "anyone who".
12. 'silent 30 days or more' -> 'silent ≥30 days' −2, R7 symbol, 2458.
13. 'only churches more than 40 miles away.' -> 'only churches >40 miles away.' −2, R7 symbol, 2456.
14. 'You should mention a backup tuning date' -> 'should: mention a backup tuning date' 0, R11, 2456.
15. 'No deliveries on Sundays.' -> 'Deliveries are not made on Sundays.' +3, R60, 2459. Terse "No deliveries" reads as a prohibition.
16. 'Do not answer historical voicing records questions yourself; forward to Caleb Moore.' -> 'Do not answer questions about historical voicing records yourself; forward them → Caleb Moore.' +2, R10 + R18, 2461. Terse drops topic preposition "about" and the forwarded object.
17. 'New churches may get one free pitch check.' -> 'New churches may be given one free pitch check.' +1, R43, 2462. Terse active "may get" makes the churches the actors of a passive permission.
18. 'Cancel a tuning on their behalf only if the customer themselves asks in writing.' -> 'You may cancel a tuning on their behalf only if the customer personally requests in writing.' +2, R23 + R25, 2464. Terse bare imperative drops "may", so the permission reads as a duty; "themselves asks" is the weaker requester reflexive.
19. 'Residents: collect clothes and bedding' -> 'Please collect clothes and bedding' −1, R71/R56, 2463. Terse label "Residents:" is not a request and does not start with the verb; 请 is a polite request.
20. 'Do not park electric vehicles in the temporary drying area.' -> 'Please do not park electric vehicles in the temporary drying area.' +1, R71, 2464. 请居民不要 is a polite request.
21. 'From Jan 12, clothesline hooks available: max 4 per household;' -> 'From Jan 12 on, clothesline hooks may be collected, ≤4 per household; no actor named;' +6 net, R36 + R51 + R7, 2470. Terse "available" is not a permission marker and has no actor tag; "From Jan 12" is not the explicit inclusive "from … on". Alt measured: 'From Jan 12 on, it is allowed to collect clothesline hooks, ≤4 per household; no actor named;' = 24 vs test form 22; cheaper test form kept.
22. 'aged 70 or over may ask' -> '≥70 may ask' −3, R7, 2467.
23. 'rents more than 3 clotheslines' -> 'rents >3 clotheslines' −2, R7, 2465.
24. 'all aged 65 or over get' -> 'all ≥65 get' −3, R7, 2462.
25. 'Drying-yard open-day volunteer tidying activity: max 2 sign-ups per household.' -> 'Households signing up for the drying-yard open-day volunteer tidying activity may sign up ≤2 people per household.' +5, R7 application limit, 2467. Terse label drops the apply verb and "may", so the limit reads as a description.
26. 'Complaints or suggestions: write in the suggestion book' -> 'Please write complaints or suggestions in the suggestion book' −1, R71/R56, 2466.
27. 'supplementary notices; watch it.' -> 'supplementary notices; please watch it.' +1, R71, 2467.
28. 'Contact: property supervisor Zhou Min,' -> 'Contact details: property supervisor 周敏,' +1, R67 follow-up + Chinese name in Han characters, 2468.
29. 'working days; never at other times.' (§3 and §4) -> 'working days; it is not checked at other times.' +6, R60, 2474.
30. §3 'yourself up to 4 puppets. Above 4, ask' -> 'yourself ≤4 puppets. Above 4 puppets, ask' 0, R7 + R29, 2474. "Above 4" names no item.
31. 'Above 8% must be approved;' -> 'A discount above 8% must be approved;' +2, R29/R75, 2476. Terse "Above 8%" names no item.
32. 'at least 4 days before the planned delivery date.' folded into permission -> 'Each move must be made ≥4 days before the planned delivery date.' +3, R35/R39/R57, 2479.
33. 'forward to Inès Faure.' -> 'forward request → Inès Faure.' +2, R18, 2481.
34. 'even then, never during the Christmas holidays.' -> 'even then, never confirm a workshop during the Christmas holidays.' +3, R16/R6, 2484.
35. 'Never give the code of another door, an alarm or a safe.' -> 'Never give the code of any other door, any alarm or any safe.' +1, R4/R52, 2485.
36. 'call the emergency number 01 555 26 41 yourself.' -> 'you must call the emergency number 01 555 26 41 yourself.' +2, R75, 2487.
37. 'Late fees may be charged for at most 5 days.' -> 'Late fees may be charged for ≤5 days; no actor named.' +2, R51 + R7, 2489.
38. 'only clients over 70, or any client with reduced mobility.' -> 'only clients >70, or only any client with reduced mobility.' 0, R38 + R7, 2489. Terse second alternative lacks "only".
39. 'Anyone bringing a broken puppet' -> 'Anyone who brings a broken puppet' +1, R62, 2490.
40. 'You should propose an alternative date in every quote.' -> 'should: propose an alternative date in every quote.' 0, R11, §3 and §4, 2490.
41. 'No deliveries on Saturday.' -> 'The workshop does not deliver on Saturday.' +3, R60, 2493.
42. 'Do not answer performance-history questions yourself; forward to Hugo Perrin.' -> 'Do not answer questions about performance history yourself; forward them → Hugo Perrin.' +2, R10 + R18, 2495.
43. 'Cancel an order on the client's behalf only if the client themselves asks in writing.' -> 'You may cancel an order on the client's behalf only if the client personally requests in writing.' +2, R23 + R25, 2497.
44. 'more than 12 pieces' -> '>12 pieces' −2, R7, 2495.
45. §4 'More than 2: ask Giulia Conti' -> 'For >2 sundials, ask Giulia Conti' +1, R29, 2496.
46. 'Above 10% must be approved;' -> 'A discount above 10% must be approved;' +2, R29/R75, 2498.
47. 'at least 5 days before the original site-visit date.' folded -> 'Each move must be made ≥5 days before the original site-visit date.' +3, R35/R39/R57, 2501.
48. 'less than 7 days ... may be charged.' -> '<7 days ... may be charged; no actor named.' +2, R51 + R7, 2503.
49. 'even then, never during Holy Week.' -> 'even then, never confirm a site visit during Holy Week.' +4, R16/R6, 2507.
50. 'any other door, an alarm or a safe.' -> 'any other door, any alarm or any safe.' 0, R52, 2507.
51. 'call the emergency number 06 555 0187 yourself.' -> 'you must call the emergency number 06 555 0187 yourself.' +2, R75, 2509.
52. 'A storage fee may be charged for at most 6 days.' -> 'A storage fee may be charged for ≤6 days; no actor named.' +2, R51 + R7, 2511.
53. 'more than 50 km' -> '>50 km' −2, R7, 2509.
54. 'Anyone bringing a damaged sundial' -> 'Anyone who brings a damaged sundial' +1, R62, 2510.
55. 'No site visits on Mondays.' -> 'The workshop does not do site visits on Mondays.' +4, R60, 2514.
56. 'Do not answer sundial-history questions yourself; forward to Marco Bellini.' -> 'Do not answer questions about sundial history yourself; forward them → Marco Bellini.' +2, R10 + R18, 2516.
57. 'Cancel a site visit on the client's behalf only if the client themselves asks in writing.' -> 'You may cancel a site visit on the client's behalf only if the client personally requests in writing.' +2, R23 + R25, 2518.
58. 'Free practice-keyboard loan:' -> 'Free loan of a practice keyboard:' +1, R58 indefinite article, 2519. (Applied after STEP 3; logged here as the STEP 2 restoration it is. Terse dropped "a" on the unspecified practice keyboard.)

STEP 2 end running total before the late R58 row: 2518 from the sequential log above, plus the R58 +1 = 2519 if ordered last. The sequential apply ended at 2524 before later undo of non-required "the sentence" (+1 ×2) and "Email not required" (+1) which were tried and then removed in STEP 3 as not required (R61 allows "optional"). Net after those undos: 2521, then symbol and scaffolding cuts below.

Correction of running totals: the apply log of STEP 2 ended at 2524 including +1 "the sentence" (§3), +1 "the sentence" (§4) and +1 "Email not required". Those three were not required and were undone (−3) → 2521. Then R58 +1 → 2522 before STEP 3 scaffolding? See STEP 3 list, which starts from 2524 and includes those undos. Final measured payload = 2477.

### STEP 3 kept cuts (from STEP 2 end 2524)
1. R51 cheaper test form 'it is allowed to collect clothesline hooks' -> 'clothesline hooks may be collected' −2, 2522.
2. Undo 'Email not required' -> 'Email optional' −1, 2521 (optional is an allowed R61 form).
3. Undo 'must end with the sentence «' -> 'must end with: «' ×2 −2, 2519.
4. 'The workshop does not do site visits on Mondays.' -> 'Site visits are not made on Mondays.' −2, shorter statement, 2517.
5. Drop "If" and use colon on 20 condition clauses, −1 each, −20, 2497. "If many sign up" kept (R53).
6. Drop "writes asking" -> "asks" on two lines, −1 each, −2, 2495.
7. 'Cuihu Yuan residential owners' committee notice:' -> 'Cuihu Yuan owners' committee notice:' −1, 2494. Announcement sentence kept (R76).
8. Drop non-rule "the" in §2 opening: 'the shared drying yard' and 'in the open space' −1 each, −2, 2492.
9. 'for up to 2 sundials' -> 'for ≤2 sundials' −2, 2490.
10. 'up to 8%' -> '≤8%' −2, 2488.
11. 'up to 10%' -> '≤10%' −2, 2486.
12. 'up to £1,200' -> '≤£1,200' −1, 2485.
13. 'forward that request →' -> 'forward request →' ×2 −2, 2483.
14. Drop "at" before check times, −3, 2480.
15. Drop "on" in "on working days" ×3, −3, 2477.
16. Exception: drop "if" and comma, −1, 2476.
17. R58 restore 'Free loan of a practice keyboard:' +1, 2477.

Net STEP 3 from 2524 to 2477 = −47, including the three undos of non-required edits (−3) and the R58 restoration (+1).

Two ROUND 58 budget changes: R13 "(unnamed)" not added: terse already says "approver not stated here"; saving 0 beyond terse. R31 "at all" not written: saving 0 beyond terse. R4 article trial not written.

## Lines checked and left unchanged (approx., per section)
Rule-bearing lines left unchanged because terse already passed: §1 about 12, §2 about 3, §3 about 12, §4 about 11. Changed lines are those in the TOKEN LOG.

## STEP 4 diff (selected)
- §1 inbox "it is not checked at any other time" -> "it is not checked at any other time" (fixed, R60).
- §1 Caleb "he may never sign a restoration contract or anything else as workshop director" -> same, one ban (fixed).
- §1 "Do not send a restoration quote above £1,200" -> imperative restored (fixed).
- §1/§3/§4 move deadline -> "Each move must be made ≥N days before …" (fixed).
- Articles: "a practice keyboard" restored; "a church pipe-organ…" kept; recipients "the customer"/"the client" kept.
- Possessors: "church's own organist", "that church's behalf", "on their behalf", "the owner's behalf", "their owners" kept.
- Topic preposition "about" restored on the three don't-answer lines.
- Completeness: "in full", "all fees" kept.
- Reflexives: "yourself" on self-approval and emergency calls kept; "themselves" on customer actions in tell-lists kept; requester "personally requests" written.
- Modals: "may" restored on cancel-on-behalf lines; emergency "must" restored; "should:" on should lines.
- Actors: who-asks subjects kept; actorless permissions tagged "no actor named"; no actor invented.

### ROUND 53 items
- R3 "may apply" actors: §2 households whose members are all ≥70 "may ask property staff" kept. Cost 0.
- R4 "any" on prohibition objects: "any other door" kept; R52 adds "any" on later nouns. Trial ended, not written.
- R6 never-list subjects: Caleb ban keeps "he may never sign" and stays one ban. +3.
- R8 completeness: "in full" kept on refunds and balances; "all fees" kept. 0.
- R9 reflexive position: "yourself" / "themselves" attached to verbs. 0.

### ROUND 54 (a)-(h)
- (a) R18: "forward request → Priya Nandakumar", "forward request → Inès Faure", "forward them → Caleb Moore / Hugo Perrin / Marco Bellini". Never "refer to".
- (b) R19: recipients kept: visiting tuner, client, churchwarden "them", stage manager "them", parish priest "him".
- (c) R20/R11: "New churches may be given one free pitch check"; "New clients may be offered a free booklet"; "New clients may receive a free postcard". No bare label.
- (d) R14: "≤3 instruments", "≤4 puppets", "≤2 sundials" name their type.
- (e) R21: emergency tell-lists stay under one "tell"/"write" with "and that they must … themselves".
- (f) R7: count limits written ≤N: ≤3 instruments, ≤4 hooks, ≤2 people, ≤4 puppets, ≤2 sundials, ≤4/≤5/≤6 days.
- (g) R11: no "should:" line had an explicit "not mandatory" beside it. Email "optional" kept.
- (h) R22: no new hyphenated place-noun compound. Existing "organ-loft", "pipe-organ", "site-visit", "3-instrument" are from terse/original hyphenation or numeric compounds.

### ROUND 55 (i)-(m)
- (i) R23 permission verbs vs payload "may":
  - §1 original permissions: confirm visit yourself, send quote yourself, Caleb may sign, may never sign, move tuning, send stop-knob, give organ-loft code, late-collection fee may be charged, anyone may leave pipe, offer inspection slot, waive fee, tell customer question passed on, churchwarden send notes, new churches may be given, cancel on behalf. Payload keeps "may" / "may be" on each permission. "may never" restored.
  - §2: 可以领取 hooks (actorless, "may be collected; no actor named"); households ≥70 可以请; 每户最多可报名. Payload keeps permission markers.
  - §3: confirm order, grant discount, move delivery, send insurer copy, give client code, anyone may leave puppet, tell client, stage manager photos, new clients may receive, cancel on behalf. "may" kept.
  - §4: confirm restoration, grant discount, move site visit, penalty may be charged, schedule visit, give gate code, anyone may leave sundial, tell/photos, new clients may be offered, cancel on behalf. "may" kept.
- (j) R24: move triggers name tuning / delivery / site visit.
- (k) R25: "Do not answer … yourself; forward …" kept on one line. Requester lines: "personally requests in writing".
- (l) R26: §4 "charge nothing and offer 15% off" both imperatives.
- (m) R7 apply verb: §2 "may sign up ≤2 people per household".

### ROUND 56 (n)-(r)
- (n) R28: "must end with" kept in §1, §3, §4. 0 extra after undoing "the sentence".
- (o) R29: ">3 instruments", "above £1,200" quote named, "Above 4 puppets", "discount above 8%", ">2 sundials", "discount above 10%", ">12 pieces". 
- (p) R30: no exclusive "only thing you may do yourself" line. Not applicable.
- (q) R31: "anyone who" lines kept; "at all" not written. 0.
- (r) per-R-item table below.

### ROUND 57 (s)-(w)
- (s) never-line verbs present after STEP 5: Saturday tuning, Sunday workshop, Sunday site visit, and the even-then chains. Costs +4, +3, +4.
- (t) R32: couriers/delivery people "must leave"; owners "must be collected by their owners". 0.
- (u) R21 single "tell <role> to": none.
- (v) R26 single imperative consequences: "Refund a tuning fee in full only if…", "refund all fees". Kept.
- (w) R3 qualifier nouns: none dropped. R25 "in person": none.

### ROUND 58 (x)-(ad)
- (x) R33: asker kept as condition subject, "you may" kept. 0 extra beyond terse.
- (y) R33b: "Someone writes that" kept on three emergency lines. 0.
- (z) R34: "Refund a tuning fee in full only if the workshop itself cancels." imperative kept.
- (aa) R35: "must" restored on three timing duties. +3 each.
- (ab) R36: "From Jan 12 on" kept as cheaper inclusive form. Original Chinese not echoed (ROUND 63: no script echoes).
- (ac) R25 requester: "personally requests in writing" on three cancel lines.
- (ad) R4 article trial ended, not written.
- Budget-change savings: 0 and 0.

### ROUND 59 (ae)
- R37: §1 "or any music school" repeats the group noun. §3 "or only any client with reduced mobility" repeats "client". 0.

### ROUND 60 (af)-(ai)
- (af) R38: "only churches >40 miles away"; "only clients >70, or only any client with reduced mobility"; "only clients living >50 km". "only" present.
- (ag) R39: "Each move must be made" on three timing duties.
- (ah) R40: imperatives keep verbs: Check, send, Refund, Do not send, Please collect, Please do not park, Please show, Please write.
- (ai) R41: no own-possessor recipient pronoun case requiring "that parent". §1 "on that church's behalf" kept.

### ROUND 61 (aj)-(ao)
- (aj) R42: no verbal contact request. §2 联系方式 is a verbless label.
- (ak) R43: "New churches may be given"; fee "may be charged" lines stay passive.
- (al) R44: "themselves" kept in emergency customer actions.
- (am) R45: "the condition report", "the email assistant", "a restoration contract", "a spare stop-knob" kept.
- (an) R46: no blanket-negation scope case beyond statements restored under R60.
- (ao) R1 ROUND 61: no "A, plus B for X" coordination in these passages.

### ROUND 62 (ap)-(aw)
- (ap) R47: actorless permissions use R51 forms.
- (aq) R47 per-person: "≤4 per household", "≤2 people per household".
- (ar) R48: eligibility qualifiers kept (silent ≥30 days, building works, reduced mobility, >50 km).
- (as) R49: ">3 instruments" (tuning visit covering), ">12 pieces in the same show".
- (at) R50: "the visiting tuner", "the client", "a code for any other door" order kept.
- (au) R44 ROUND 62: "yourself" kept on self-approval permissions.
- (av) R26 ROUND 62: no fee-then-waive glued consequence.
- (aw) cost recovery: R51 hook line alternative measured (24 vs 22). Symbol cuts kept. Shares: target × terse share: §1 690.2 vs payload 766; §2 338.5 vs 365; §3 606.6 vs 666; §4 620.5 vs 680.

### ROUND 63 (ax)-(bb), (au)
- (ax) R51: passive-with-tag test form on: late-collection fee §1, clothesline hooks §2, late fees §3, penalty §4, storage fee §4. Counts: §1 original actorless 1 / tag 1; §2 1 / 1; §3 1 / 1; §4 2 / 2.
- (ay) R52: §1 any other door, any alarm or any loft hatch; §3 and §4 any other door, any alarm or any safe.
- (az) R53: "If many sign up" kept verbatim.
- (ba) R54: no "may reach" line. Caps stay caps.
- (bb) R55: imperative consequences kept imperative. No afternoon/evening mismatch.
- (au) ROUND 63 self markers: §1 yourself: confirm, quote, Monday offer, emergency call = 4 original / 4 payload. §3 yourself: confirm, discount, emergency call = 3/3. §4 yourself/da solo: confirm, discount, emergency = 3/3. §2 none.

### ROUND 64 (bc)-(be)
- (bc) R56: imperative lines start with bare verb or "Please" + verb (R71): Check, send, Do not send, Refund, Never, Please collect, Please write, Send. "should:" only on should lines. Counts: §1 imperatives start with verb; no "should:" on a duty.
- (bd) R57: move -> "Each move"; déplacement -> move; spostamento -> move. Noun matches the action.
- (be) R58: "on that church's behalf", "on their behalf", "on the client's behalf", "on the owner's behalf" kept; "all fees" kept; "a practice keyboard" restored; "a spare stop-knob", "a photo" kept.

### ROUND 65 (bf)-(bk)
- (bf) R59: "must" kept on courier duties, registration form, balances, timing duties, emergency calls (restored).
- (bg) R60: statements restored: inbox not checked (§1, §3, §4); deliveries not made on Sundays; workshop does not deliver on Saturday; site visits are not made on Mondays. No prohibition added to a statement.
- (bh) R61: "need not be given", "optional", "not required" kept.
- (bi) R62: "Anyone who brings" restored in §1, §3, §4.
- (bj) R63: "is extended … only if" stays passive, no "may"; "is refunded only if" stays passive; "You may waive … only if" keeps may; refund imperative only-if kept; cancel "may … only if" restored.
- (bk) R64: Caleb ban stays one line.

### ROUND 66 (bl)-(bo)
- (bl) R65: "you may" kept after third-party conditions (organist, churchwarden, insurer, stage manager, caretaker, parish priest). No "you" added to actorless permissions.
- (bm) R66: terse fee lines already had "may be charged"; hooks line restored from "available" to "may be collected; no actor named".
- (bn) R67: §2 "Contact details: property supervisor 周敏…" label kept, not an imperative.
- (bo) R68: "still on site" and "already on the way" kept in all three emergency templates.

### ROUND 67 (bp)-(br)
- (bp) R69: notice scope "time changes or supplementary notices" kept; §4 "on its own part" kept.
- (bq) R70: "Households whose members are all ≥70" and "… all ≥65" kept.
- (br) R67 follow-up: "Contact details: …" used.

### ROUND 68 (bs)-(bt)
- (bs) R71: §2 请 lines written "Please collect", "Please do not park", "please show", "Please write", "please watch". Not "must".
- (bt) R72: "A customer", "A supplier", "A church's", "An insurer", "A client", "A palace caretaker" keep indefinite articles.

### ROUND 69 (bu)-(bw)
- (bu) R73: "Every Thursday", "Every Monday", "Every Wednesday" kept.
- (bv) R74: "approver not stated here" kept on §1 >3 instruments, §3 discount above 8%, §4 discount above 10%.
- (bw) R75: over-limit nouns kept; "results from a carriers' strike" kept; "technician" not abbreviated; emergency "must" restored.

### ROUND 70 (bx)
- (bx) R76: "You are the email assistant" kept with "the" in §1, §3, §4. "the condition report", "the order report", "the inspection report" kept with "the". Domain nouns consistent: organ/tuning/pipe in §1; drying yard / hooks in §2; puppets in §3; sundials in §4. §2 opening announcement kept (English terse form, issuer and what is announced retained; only "residential" and two non-rule "the" dropped).

## Per-R-item token cost (STEP 2, approximate sums of log rows)
- R6/R16/R64: +3
- R7 symbols: net about −14 across symbol rows, mixed with other items on combined rows
- R10+R18: +6
- R11: 0
- R16 even-then verbs: +11
- R18: +4 on supplier forwards
- R23+R25: +6
- R29/R49/R75 over-limit nouns: about +6
- R35/R39/R57: +9
- R36+R51 hooks: +6
- R38: 0
- R40/R56 quote prohibition: +5
- R43: +1
- R51 tags: included in fee rows, about +2 each ×4 plus hooks
- R52: +2 and +1 and 0
- R56/R71: about 0 net
- R58: +1
- R60: +3 +6 +3 +3 +4
- R62: +3
- R67 follow-up/name: +1
- R75 emergency must: +6
- STEP 3 total: −47 from the post-STEP-2 peak 2524 to 2477

## Threshold inventory
§1: up to 3 instruments -> ≤3; more than 3 -> >3 instruments; up to £1,200 -> ≤£1,200; above £1,200 kept; at least 3 days -> ≥3 days; at most 4 days -> ≤4 days; 30 days or more -> ≥30 days; more than 40 miles -> >40 miles.
§2: 1月12日起 -> From Jan 12 on; 每户最多领取4个 -> ≤4 per household; 年满70周岁 -> ≥70; 超过3根 -> >3; 年满65周岁 -> ≥65; 每户最多可报名2人 -> ≤2 people per household; 很多 -> many.
§3: jusqu'à 4 -> ≤4 puppets; Au-delà de 4 -> Above 4 puppets; jusqu'à 8 % -> ≤8%; supérieure à 8 % -> above 8%; au moins 4 jours -> ≥4 days; 5 jours au maximum -> ≤5 days; plus de 70 ans -> >70; plus de 12 pièces -> >12 pieces.
§4: fino a 2 -> ≤2 sundials; più di 2 -> >2 sundials; fino al 10% -> ≤10%; superiore al 10% -> above 10%; almeno 5 giorni -> ≥5 days; meno di 7 giorni -> <7 days; al massimo 6 giorni -> ≤6 days; più di 50 km -> >50 km.

## tok.py output
```
originals.txt {'o200k_base': [3089, 0.0], 'cl100k_base': [3499, 0.0]} {'1': 800, '2': 430, '3': 908, '4': 951}
payload_mnc31x.txt {'o200k_base': [2477, 19.8], 'cl100k_base': [2509, 28.3]} {'1': 766, '2': 365, '3': 666, '4': 680}
baselines/a_terse.txt {'o200k_base': [2432, 21.3], 'cl100k_base': [2461, 29.7]} {'1': 744, '2': 365, '3': 654, '4': 669}
```

## Per-section payload vs terse (information only)
- §1: 766 vs 744 (+22)
- §2: 365 vs 365 (0)
- §3: 666 vs 654 (+12)
- §4: 680 vs 669 (+11)

## Payload vs target
2477 vs 2256: NOT MET, overrun +221. Restorations were not cut to meet the target.
