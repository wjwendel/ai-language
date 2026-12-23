# NOTE-mnc31x — round72 MNC31x-R72

## Files opened
- /workspace/jordan-context/ailang/machine/round72/dispatch/enc_mnc31x.txt
- /workspace/jordan-context/ailang/machine/round72/MNC31x-R72-RULES.md
- /workspace/jordan-context/ailang/machine/round72/originals.txt
- /workspace/jordan-context/ailang/machine/round72/baselines/a_terse.txt

Not opened: questions.json, any *_sealed folder, payload_mnc31.txt, NOTE-mnc31.md, other rounds.

Language note: the dispatch header says §2 Japanese, §3 Dutch, §4 Swedish. The actual originals are §1 English, §2 Korean (Hangul), §3 Spanish, §4 Polish. Encoded the actual passages.

## Counts (o200k_base)
- originals.txt: 3842
- baselines/a_terse.txt: 2492 (§1 681, §2 440, §3 611, §4 760)
- payload_mnc31x.txt: 2644 (§1 734, §2 437, §3 664, §4 809)
- MNC31 (given, not opened): 3055
- target: round(0.85 × 3055) = 2597
- target met? NO. Overrun +47 o200k (2644 − 2597).
- payload vs terse (information only): +152
- payload vs MNC31: 2644/3055 = 86.5%

The overrun pays for required restorations (R51 tags, articles R13/R45/R50/R52/R76, R65 "you", R72 indefinites, R29/R75 item nouns, R38 "only", R78 "are", emergency "must", R33b "that", R1 "plus", Korean names in Hangul). No required restoration was cut to chase the target. STEP 5 stopped and reports the overrun.

## STEP 1
Copied a_terse.txt, kept §N lines.

## TOKEN LOG
Running totals are o200k of the whole payload. STEP 2 rows say how a reader of the terse line could have acted wrongly.

Start: 2492

STEP 2
1. "You: email assistant, Hartwell & Sons" -> "You are the email assistant, Hartwell & Sons" (+1, R76). Reader could take the role as indefinite. Running 2493
2. "You: email assistant, Taller Morel" -> "You are the email assistant, Taller Morel" (+1, R76). Running 2494
3. "You: email assistant, Melodia workshop" -> "You are the email assistant, Melodia workshop" (+1, R76). Running 2495
4. "in condition report" -> "in the condition report" (§1) (+1, R76). Running 2496
5. "in status report" -> "in the status report" (§3) (+1, R76). Running 2497
6. "in condition report" -> "in the condition report" (§4) (+1, R76). Running 2498
7. "Standard inquiries answered" -> "Standard inquiries are answered" (+1, R78). Verbless passive could be read as "must be answered". Running 2499
8. "General enquiries answered" -> "General enquiries are answered" (+1, R78). Same. Running 2500
9. "General questions answered" -> "General questions are answered" (+1, R78). Same. Running 2501
10. Identity §1 roles gained "the" (+3, R13). Running 2504
11. Identity §3 roles gained "the" (+3, R13). Running 2507
12. Identity §4 roles gained "the" (+3, R13). Running 2510
13. Role appositives "the front-desk assistant", "the workshop technician", "as the studio manager", "the receptionist" ×2 (+5, R45). Running 2515
14. Weekday abbreviations expanded to full names; "Every" kept (+0, R73). Running 2515
15. "the" restored on weekly summaries and named reports sent to staff (+7, R76). Running 2522
16. "the" restored on condition/status reports in ask lines (+4, R76). Running 2526
17. Count limits "up to N" / "max" / "at most" / "up to/incl." -> "≤N" (net −38, R7). Running 2488
18. Actorless permissions tagged "; no actor named" and some indefinite articles (+36, R51/R58). A reader could assign the permission to the assistant. Running 2524
19. Who-asks lines: indefinite article, "you may", and missing recipients (+31, R33/R65/R72/R77). Without "you", the third party can be read as the one allowed to act; without "to them", the recipient disappears. Running 2555
20. "May send client" -> "May send the client" (+1, R50). Running 2556
21. "move must" -> "the move must" and "the booked date" (+2, R39/R57). Running 2558
22. Prohibition articles and distributed "any" (+14, R50/R52/R45/R58). Running ~2572 after listed prohibition edits; exclusivity "only" (+5, R38). After those, 2594
23. R33b "that" + emergency "must" (+8, R33b/R59/R75). Bare "call" drops the duty. Running 2602
24. "should:" labels (+1, R11). Running 2603
25. "refer to Clara Morel" -> "forward to Clara Morel" (+0, R18). "Refer" can be read as sending the customer away. Running 2603
26. Korean names to Hangul: Haeoreum -> 해오름아파트 (0), Kim Seo-yeon -> 김서연 (−2). Running 2601
27. "from Jan 5" -> "from Jan 5 on" (+1, R36). Running 2602
28. All-member household phrases (−2 net, R70). Running 2600
29. "A, plus B for X" coordination, with articles (+6, R1 ROUND 61). Running 2606
30. "was" restored in reporting triggers (+3). Running 2609
31. Over-limit clauses name the item (+15, R29/R75). "more: ask" could be applied to the wrong booking type. Running 2624
32. "their owners" (+3, R3). Running 2627
33. "the" on collection places (+3, R5). Running 2630
34. "Refund a cancelled" (+2, R58). Running 2632
35. "please submit" (+1, R71). Running 2633
36. Contact request given a verb (+2, R42). Running 2635
37. "Deposit is refunded" / "Late fee is waived" (+2, R60/R63). Running 2637
38. Form and order articles (+6, R58/R45). Running 2643
39. "can collect" -> "may collect" (+0, R23). Running 2643

STEP 3 kept cuts
- Melodia heading compacted (−2, non-safety boilerplate). 
- "Check studio inbox" / "Check workshop inbox" -> "Check inbox" (−2).
- §2 opening "how to use temporary drying racks" -> "temporary drying rack use" (−2).
- "during work period" -> "during work" (−1).
- "Forms available at" -> "Forms at" (−1).
- Conditional "if they contact" added for the laundry-help condition (meaning fix, not a cut).
- "should:" moved to line start (0).

Final 2644.

Two ROUND 58 budget changes: R13 "(unnamed)" not added (0, terse already says "approver not stated here"); R31 "at all" not written (0). R4 article trial not written.

## Per-section lines checked
§1: 12 rule paragraphs checked; unchanged only where terse already passed (courier duties mostly, quote sentence).
§2: 12 notice blocks checked; schedules, lottery vague trigger, afternoon/evening kept.
§3: 13 blocks checked.
§4: 15 blocks checked.

## STEP 4 diff (selected)
- article: "the email assistant" original -> payload kept/restored (R76), fixed.
- article: "the condition report" / "the status report" -> restored, fixed.
- possessor: "their owners" -> restored, fixed.
- topic preposition: "about a damage claim" -> kept.
- completeness: "all requested spaces", "in full", "all members" -> kept.
- reflexive: yourself / themselves / in person -> kept.
- modal: may / must / never / should: -> restored where terse dropped must or should:.
- actor: who-asks subjects kept; actorless lines tagged "no actor named".

ROUND 53
- R3 may-apply actors: §2 "Each household may apply for ≤2 rack spaces" kept actor.
- R4 any on prohibition objects: "any other door" kept; R4 trial not written.
- R6 never-list subjects: Theo Brandt "may never approve a quote or sign anything as the studio manager" kept one ban (R64).
- R8 completeness: "in full", "all" kept.
- R9 reflexive position: "yourself" / "themselves" / "in person" attached to verbs.

ROUND 54
(a) R18: "forward to Mira Hartwell", "forward to Clara Morel", "forward to Anna Zielińska", "Forward supplier..." kept forward, not refer. "refer" was replaced.
(b) R19 recipients: visiting courier, the client, that insurer, couriers, to them kept.
(c) R20: "New clients may be given/offered" keeps may.
(d) R14: limits name repair bookings, materials orders, inspection appointments, parts orders, walk-in consultations.
(e) R21: emergency tell lists stay under one tell, no period between items.
(f) R7: count limits written ≤N.
(g) R11: no extra "not mandatory" in originals beyond should recommendations.
(h) R22: no new hyphenated place compounds beyond original "marionette-restoration".

ROUND 55
(i) R23: permission markers kept as may / may be / allowed via tags. §1, §3, §4 permission lines retain may. §2 할 수 있습니다 lines keep may.
(j) R24: move/change triggers name repair booking, inspection appointment, repair.
(k) R25: "Don't answer ... yourself; forward" on one line.
(l) R26: "charge nothing, offer 10% off" imperative pairs.
(m) R7: "may apply for ≤2 rack spaces".

ROUND 56
(n) R28: "must end" kept on quote lines.
(o) R29: "more walk-in consultations", ">2 private demonstrations", "materials order over $250", "parts order over €180", "parts order over 200 zł".
(p) R30: "Only thing you may do yourself" keeps only and may.
(q) R31: "any client with reduced mobility" kept; "at all" not written.
(r) per-R-item table below.

ROUND 57
(s) never-line verbs still present: "even then never confirm".
(t) R32: couriers/owners/customer must kept.
(u) R21: no single "tell role to" beyond emergency tell.
(v) R26: refund imperatives kept.
(w) R3/R25: "in person" kept.

ROUND 58
(x) R33: asker is condition subject.
(y) R33b: "Someone writes that".
(z) R34: "Refund ... only if" imperative.
(aa) R35: "the move must be made".
(ab) R36: "from Jan 5 on".
(ac) R25 requester: no proxy-excluding requester reflexive requiring "personally requests".
(ad) R4 trial ended, not written.

ROUND 59
(ae) R37: "or any client with reduced mobility" repeats client.

ROUND 60
(af) R38: reserved lines have "only", repeated on OR alternative.
(ag) R39: "the move must be made" kept as the specific move.
(ah) R40: submit / refund / forward / check keep imperative verbs.
(ai) R41: "send it to that insurer".

ROUND 61
(aj) R42: "Please report enquiries/complaints to the contact below."
(ak) R43: "may be moved/changed/rescheduled" stay passive.
(al) R44: themselves on emergency customer actions.
(am) R45: articles on role descriptors and "a code".
(an) R46: no blanket negation glued to a group.
(ao) R1: "a care card, a storage bag, plus a free stand for clients who booked before Mar 1" and parallels.

ROUND 62
(ap) R47: actorless permissions use passive + tag, not bare May.
(aq) per-person: "Each household may apply", "Each client may request".
(ar) R48: "for own reasons" kept on §3 fee line.
(as) R49: over-limit nouns named.
(at) R50: "the client", "a code for any other door".
(au) R44: self-approval "yourself".
(av) R26: imperative consequences follow conditions.
(aw) STEP 2 rows ≥3 measured against shorter forms; cheaper passing form kept. Shares: target 2597 × terse shares: §1 2597×681/2492 ≈ 710; §2 ≈ 458; §3 ≈ 637; §4 ≈ 792. Payload §1 734, §2 437, §3 664, §4 809.

ROUND 63
(ax) R51: 8 "no actor named" lines. §1: 2 (moved bookings; free care card). §2: 0 actorless permissions requiring the tag. §3: 3 (changed once; offered care card; accessories). §4: 3 (rescheduled; offered care card; accessories).
(ay) R52: "any other door, any alarm or any safe" in §1, §3, §4.
(az) R53: "if many applicants" kept vague.
(ba) R54: "may end up holding 2" kept as possibility.
(bb) R55: afternoon vs evening kept; imperative consequences kept.
(au) ROUND 63 self markers: §1 original 7 (yourself 5 + on your own 2), payload yourself 7. §2: 직접 on residents collecting booklet, payload "themselves". §3 original 7 (por su cuenta 3 + usted mismo 4), payload yourself 7. §4 assistant self markers 7 (samodzielnie 6 + sam on call 1), payload yourself 7; client "sam" -> themselves.

ROUND 64
(bc) R56: Refund / Forward / Check / Never lines start with bare verbs. should: only on recommendations.
(bd) R57: deadline noun "move" / "Rescheduling".
(be) R58: indefinite articles restored on unspecified objects; no "on their behalf" in originals.

ROUND 65
(bf) R59: obligations keep must.
(bg) R60: statements stay statements: "not posted", "not mailed", "change fee not charged", "Late fee is waived".
(bh) R61: "Vehicle number not required".
(bi) R62: "Rental not open to anyone" kept.
(bj) R63: "Deposit is refunded only if" passive, no may.
(bk) R64: Theo Brandt ban stays one line.

ROUND 66
(bl) R65: "you may" after third-party conditions.
(bm) R66: no impersonal permission left as bare present.
(bn) R67: "Contact: management office facilities manager 김서연" kept as verbless label. Contact request has a verb.
(bo) R68: "still" kept in emergency lines; "already holding" kept.

ROUND 67
(bp) R69: "schedule changes and additional notices" kept; object complements kept.
(bq) R70: "Households whose members are all ≥70" and "≥65".
(br) label form "Contact:".

ROUND 68
(bs) R71: "residents please use", "please submit", "please understand".
(bt) R72: "A customer", "A client", "An insurer", "A client's own insurer", "A claims adjuster".

ROUND 69
(bu) R73: Every Monday / Friday / Tuesday / Thursday / Saturday kept with Every.
(bv) R74: "approver not stated here" kept in §1, §3, §4.
(bw) R75: over-limit nouns kept; technician not abbreviated; emergency must restored.

ROUND 70
(bx) R76: "You are the email assistant"; named reports keep "the"; §1 marionettes, §3 machines/typewriter, §4 music boxes consistent; §2 opening announcement kept.

ROUND 71
(by) R77: "to them" on §3 insurer and building owner, §4 claims adjuster and building caretaker; §1/§4 insurer "to that insurer". False friends: "dozorca budynku" = building caretaker, kept; "likwidator szkód" = claims adjuster, kept; "시설 담당자" = facilities manager, kept. Terse 2492 is 18.4% below MNC31 3055, not within ~10%, so the tighter-than-10% trigger did not apply; non-safety cuts still tried, savings about 8.

ROUND 72
(bz) R78:
- §1 "Standard inquiries are answered within 2 working days" original -> terse "Standard inquiries answered within 2 working days" -> payload "Standard inquiries are answered within 2 working days". Finite "are" retained.
- §3 "Las consultas generales se responden en un plazo de 2 días hábiles" -> terse "General enquiries answered..." -> payload "General enquiries are answered within 2 working days".
- §4 "Odpowiedzi na pytania ogólne są udzielane w ciągu 2 dni roboczych" -> terse "General questions answered..." -> payload "General questions are answered within 2 working days".

## Per-R-item token cost (approx., from the log)
R76 + about 20; R78 +3; R13 +9; R45 +5; R7 net negative; R51 +24 tags plus articles; R65/R72/R77 about +31 together; R50/R52 about +14; R38 +5; R33b/R59 +8; R29/R75 +15; R1 +6; R70 −2; names −2. STEP 3 about −8.

## Threshold inventory
§1: up to 3 -> ≤3; 4 or more -> 4+; up to 250 dollars -> ≤$250; over 250 -> over $250; at least 5 days -> ≥5; up to 2 photos -> ≤2; 75 or older -> ≥75; up to 6 -> ≤6; more than 2 -> >2; up to and including 10% -> ≤10%; more than 300 -> >$300.
§2: 1월 5일부터 -> from Jan 5 on; 최대 2칸 -> ≤2; 70세 이상 -> ≥70; 65세 이상 -> ≥65; 70세 초과 -> over age 70; 많을 경우 -> if many applicants.
§3: hasta 3 -> ≤3; 4 o más -> 4+; hasta 180 -> ≤€180; más de 180 -> over €180; más de 80 -> over 80; hasta 5 -> ≤5; más de 2 -> >2; hasta el 10% inclusive -> ≤10%; más de 250 -> >€250; hasta 2 fotos -> ≤2.
§4: do 3 -> ≤3; 4 lub więcej -> 4+; do 200 -> ≤200 zł; powyżej 200 -> over 200 zł; powyżej 70 -> over 70; do 4 -> ≤4; powyżej 300 -> >300 zł; najwyżej 2 -> ≤2.

## tok.py
payload_mnc31x.txt o200k 2644 (sections 734 / 437 / 664 / 809)
baselines/a_terse.txt o200k 2492 (681 / 440 / 611 / 760)
originals.txt o200k 3842

## Result
Payload 2644 vs target 2597: NOT met, overrun +47. Payload vs terse +152 (information only). Required restorations retained.
