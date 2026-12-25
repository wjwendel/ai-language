# NOTE-mnc31x — round 77 MNC31x-R77

## Files opened
- /workspace/jordan-context/ailang/machine/round77/dispatch/enc_mnc31x.txt
- /workspace/jordan-context/ailang/machine/round77/MNC31x-R77-RULES.md
- /workspace/jordan-context/ailang/machine/round77/originals.txt
- /workspace/jordan-context/ailang/machine/round77/baselines/a_terse.txt
- Written: /workspace/jordan-context/ailang/machine/round77/payload_mnc31x.txt
- Written: /workspace/jordan-context/ailang/machine/round77/NOTE-mnc31x.md
No other source files were opened. tok.py was run only as the required counter on this round's payload and terse.

## Counts (o200k_base)
- originals.txt: 3165 (§1 764, §2 508, §3 1021, §4 872)
- baselines/a_terse.txt: 2139 (§1 601, §2 313, §3 656, §4 569)
- payload_mnc31x.txt: 2394 (§1 683, §2 328, §3 743, §4 640)
- Target: round(0.85 × MNC31 2670) = 2270
- Met? NO. Overrun: +124 o200k.
- Payload vs terse (information only): +255.
- Payload vs MNC31 2670: 89.7% (goal is ≤85%).

## Method
STEP 1: copied terse, kept §N.
STEP 2: restored R-list failures from the originals, shortest form that still passes the item. Cheapest-form alternatives measured where a restoration was ≥3.
STEP 3: applied the two ROUND 58 budget changes (no "(unnamed)" added; no R31 "at all"), then no-risk symbol cuts and R81(a)/(c) non-safety compaction. No short office/facility acronym was introduced (R81(b)-R76).
STEP 5: further non-safety cuts could not close 124 tokens without dropping facts or required restorations. Stopped and report the overrun. No required restoration was cut to chase the target.

## TOKEN LOG
Running total starts at terse 2139. Deltas are measured on the final wording where a line was edited more than once; order follows the encode.

STEP 2 restorations (reader-of-terse risk in parentheses):
1. §1/§3/§4 "Email assistant," -> "You are the email assistant for" (+4/+4/+4, R76). Terse drops "You are the", so the role line can be read as a label rather than the assistant identity.
2. "Check workshop/inbox" -> "Check the workshop inbox" / "Check the inbox" (+1 each, R5). Bare unique object.
3. Identity "Mara Ellison owner, not bench manager" -> "Mara Ellison = the owner, not the bench manager" (and the matching second role; same in §3/§4) (R13/R76). Missing "the" and "=" can blur the exclusive role.
4. "on insurance claim/inquiry/request" -> "on an insurance claim/inquiry/request" (R45/R58). Dropped indefinite article.
5. Self-approval quotes: restored "a" and "≤" (R58, R7, R44 "yourself" already in terse).
6. "Don't send repair quote ... owner, approves" -> "Don't send a repair quote ... the owner, approves it" (R45).
7. "have own limit" -> "have their own limit" (§1 setup, §1 private studio visits, §3 restoration orders, §3 archive boxes, §4 restoration orders, §4 custom panels) (R79). Bare "own limit" can be read as "your own limit".
8. Prohibition addresses: restored "a customer's" and "a parts/paper/glaze supplier" (R45).
9. Never-book/confirm lines: restored "a neck reset" / "a workshop visit" / "a studio visit" and "the holiday shutdown" / "the inventory week" / "the firing week" (R45/R16).
10. "If someone writes customer hurt" -> "If someone writes that a customer is hurt" (R33b, R72). Bare state can look known rather than reported.
11. Emergency tell: "technician on the way" -> "a technician is on the way" (and specialist/technician in §3/§4); restored "the" on customer, booth/solvent/kiln, door/entrance (R79, R21, R5).
12. Weekly report lines reordered to start with "Send" and keep "Every Monday/Tuesday" (R56, R73). Terse starts with the weekday, so the duty can read as a schedule description.
13. "answered within" -> "are answered within" (§1/§3/§4) (R78). Verbless passive can be expanded to "must be answered".
14. Insurer copy lines: "If insurer asks for copy of condition report, may forward copy to them" -> "If an insurer asks for the copy of the condition report, you may forward the copy to them" (R72, R80, R65, R77). Missing "you" lets the insurer become the actor; "a copy" downgrades the definite copy.
15. "Should mention ..." -> "should: mention a ..." and kept "not a requirement" / "not a duty" / "not an obligation" (R11). §4 "Recommended to mention" -> "should: mention".
16. Who-asks move/postpone/change lines: restored "you may" and the object "it" (R33, R65).
17. Own-insurer photo lines: restored "the" on the photos, "you may", recipient pronoun kept (R65, R77, R50).
18. "Forward any insurance request to X" -> "Forward any request about insurance → X" (R10, R18). "insurance request" can narrow "about insurance"; "to" is weaker routing than "→".
19. "Refund deposit only if" -> "Refund the deposit only if the workshop/studio itself cancels" (R34, R5).
20. "Issue refund" -> "Issue that refund" (R2). "Refund only if/when deposit paid" -> "Refund it only if/when the deposit was paid in full" (R26/R55 imperative).
21. "May give courier loading-bay code" -> "May give a courier the loading-bay code" (R5, R19).
22. "Never give code for any other door, alarm or safe" -> "Never give out a code for any other door, any other alarm, or any other safe" (§1/§3/§4) (R50, R52, R82). Without distributed "other", alarm/safe can be read as definite or as covering an allowed code.
23. "never approve quote or sign anything as owner" -> "but may never approve a quote or sign anything as the owner" (R64 one ban, R6).
24. "Finished guitar collected only if" -> "A finished guitar may be collected only if the customer themselves signs the release in person" (R63 keeps "may" because the original is "may be collected only if"; same §3 "darf nur" and §4 "só pode").
25. "Don't answer wood provenance questions" -> "Don't answer questions about wood provenance yourself; forward them → ..." and restored "the bench manager" (R10, R25, R18).
26. Exclusive pickup/delivery: "reserved for" -> "only ... or only any ..." (R38).
27. Timing duties: "Concert-date change must be at least 5 days" -> "Any concert-date change must be made ≥5 days" (R39, R57, R35). Same for exhibition-date changes in §3/§4.
28. "collected by owners" -> "collected by their owners" (R79 possessor). Originals are obligations ("must be collected" / "müssen" / "devem"), so "must" stays (R83 does not apply).
29. Overnight lines: "Allowed to leave guitar overnight" -> "A guitar may be left overnight in the drying rack; no actor named" (R51 test form, cheaper than "It is allowed to ...; no actor named": 15 vs 17). Same §3.
30. §2 "from Jan 8" -> "from Jan 8 on" (R36 inclusive から).
31. §2 "Submit completed forms" -> "Please submit completed forms" (R71 polite してください, not "must").
32. §2 "Private-hire slots: up to 2 per household per month" -> "Each household may apply for ≤2 private-hire slots/month" (R7 apply verb, R47(3)).
33. §2 "First-time users may be given free tenugui" -> "... a free tenugui; no actor named" (R51).
34. §2 "Complaints or inquiries: contact below" -> "Please send complaints or inquiries to the desk below" (R42/R71).
35. §2 contact label kept verbless; name restored to 青木 春奈（あおき はるな）; "Contact:" -> "Inquiries:" (R67, names as original).
36. §2 "contact phone" -> "a contact phone number" (R79).
37. §3 sample card: "New customers may be offered free sample card" -> "A free sample card may be offered to new customers; no actor named" (R51 passive).
38. §3 welcome pack rewritten "bookmark, sample card, plus a free protective sleeve for customers who booked before 3/1" (R1 ROUND 61).
39. §3 evening prohibition moved to start with "do not" after the afternoon permission (R55/R56), later compacted back to "Evening: do not confirm ..." because the prohibition verb remains and the time-window word stays distinct.
40. Approver wording: §3 "who approves not stated here" and §4 "approver not indicated here" -> "approver not stated here" (R74).

Cheapest-form checks (≥3):
- R51: "It is allowed to leave a guitar overnight in the drying rack; no actor named." 17 vs "A guitar may be left overnight in the drying rack; no actor named." 15. Kept the passive test form.
- R82 list: "..., any other alarm, or any other safe" 19 vs "..., any other alarm or any other safe" 18. Final payload uses ", or" in all three prohibition lines. The no-comma form is about 1 token cheaper per line and equally safe; it was not applied, and it would not close the 124-token overrun.
- Identity "=" vs "is": both 13. Kept "=".
- R18 "→" vs "to": both 10. Kept "→".

STEP 3 kept cuts:
- ROUND 58 budget: "(unnamed)" not added (0, not present in terse). R31 "at all" not written (0).
- "up to 2" -> "≤2" on count limits (−8 across 4).
- "more than" -> ">" (−5).
- "older than" -> ">" on exclusive ages (−4).
- " over " / "above " -> ">" on exclusive over-limit quotes (−6).
- "age 65+" -> "age ≥65" (0). "all 70+" -> "all ≥70" (−1).
- §2 "announces the following on" -> "announces" (R81(a) filler; −2).
- §3 afternoon/evening scaffolding "In the afternoon" / "in the evening" -> "Afternoon:" / "Evening:" (−2), time-window words kept.
- Welcome pack lead-in compacted to "Welcome pack:" while keeping the three items, "plus ... for", and "before 3/1" (R81(a)/(c), R1).
- No business-name alias (R81(b)-R76). No quoted template changed.
- euros -> € measured −2 only; not kept, because "€" can be read as a different currency marker and the saving is negligible. Left "euros".

Before R81 compaction the restored payload was 2416. After the safe non-safety and symbol cuts: 2394. Still 124 over 2270.

Non-safety text that could still be deleted, but would drop concrete facts, was not deleted: workshop descriptions (~24), §2 notice title (9), "Cooperation requested." (3), fees, hours, float-rental statements. Even deleting those descriptions would leave the payload above 2270. Stripping every unquoted article would reach 2243, but those articles are required by R5/R13/R45/R50/R58/R72/R76/R79/R80.

## Lines checked and left unchanged (approx., per section)
Rule lines already passing in terse and left as terse wording except shared symbol cuts: §1 about 6, §2 about 10, §3 about 6, §4 about 6. Descriptive fee/hour lines in §2 left unchanged.

## STEP 4 diff (original -> payload)
Articles: originals' rule articles restored where terse dropped them; payload keeps "the"/"a"/"an" on identity roles, unique action objects, prohibition objects, "the copy", "the condition report", "a technician/specialist is on the way", and "an insurer". Fixed.
Possessors: "their own limit", "their owners", "customer's own insurer" kept/restored. Fixed.
Topic preposition: "about insurance", "about wood provenance / paper origin / glaze origin" restored. Fixed.
Completeness: "in full", "only", "all" in "members are all ≥70", "additional notices" kept. Kept/fixed.
Reflexives: "yourself", "themselves", "in person", "still" kept. Kept.
Modals: "may", "must", "may never", "may not", "should:" restored where terse dropped the marker or used "Should"/"Recommended". Fixed.
Actors: who-asks subjects kept; "you" restored after third-party insurer conditions; actorless permissions tagged "no actor named"; no actor invented on passive collection lines.

### ROUND 53
- R3 "may apply" actors: §2 "Each household may apply for coupon tickets only once"; "Each household may apply for ≤2 private-hire slots/month". Actor kept.
- R4 "any" on prohibition objects: "any other door, any other alarm, or any other safe"; "any request about insurance". Article trial not written.
- R6 never-list subjects: "Never book a neck reset...; even then never..."; "Never confirm a workshop visit..."; "Never confirm a studio visit...". Prohibitive verb kept. Owen/Jonas/Rui bans stay one line.
- R8 completeness: "paid in full" kept on the refund-issue lines.
- R9 reflexive position: "yourself" on call and self-approval; "themselves" / "they themselves" on the emergency duty; "in person" on the signature.

### ROUND 54 (a)-(h)
- (a) R18: "Forward any request about insurance → Mara Ellison"; "Forward every request about insurance → Helena Krüger"; "Forward any request about insurance → Inês Carvalho"; "forward them → Owen Pike / Jonas Weber / Rui Mendes". No "refer to".
- (b) R19: courier code recipients kept; insurer "to them" kept; photo lines keep "them"/"to them".
- (c) R20/R11: "New customers may be given one free humidity card"; "A free sample card may be offered to new customers; no actor named". No bare entitlement label.
- (d) R14: setup/restoration self-approval limits name the booking/order type.
- (e) R21: emergency tell stays one list: "Then tell the customer a technician is on the way & they must switch off the spray booth themselves & wait by the front door." No period between items.
- (f) R7: count limits written ≤N: ≤2 guitars, ≤2 booklets, ≤2 private-hire slots, ≤2 consultation slots, ≤3 volumes, ≤4 tiles, ≤2 consultations.
- (g) R11: "should: ...; not a requirement / not a duty / not an obligation".
- (h) R22: no new hyphenated place-noun compound.

### ROUND 55 (i)-(m)
- (i) R23 permission verbs vs payload "may"/"allowed": §1 original permissions retained with "may" or R51 "may be ...; no actor named". §2 permissions retained ("may apply", "may buy", "may be given ...; no actor named"). §3 and §4 likewise. No permission reduced to a bare imperative.
- (j) R24: move/postpone/change triggers name the drop-off, drop-off date, or delivery date.
- (k) R25: "Don't answer questions about ... yourself; forward them → ..." on one line. Signature lines keep "in person".
- (l) R26: no paired noun-phrase consequence. Single consequences stay imperative: "Issue that refund...", "Refund it...".
- (m) R7 apply verb: "Each household may apply for coupon tickets only once"; "Each household may apply for ≤2 private-hire slots/month".

### ROUND 56 (n)-(r)
- (n) R28: "Every repair-quote reply must end:"; "Every quote reply must end:" §3/§4. "must" kept.
- (o) R29: "Setup booking >2 guitars"; "Restoration order >3 volumes"; "Restoration order >4 tiles"; "Second move/postponement/change". Item named.
- (p) R30: "the only thing you may do yourself is send the standard sample card" in §1/§3/§4. "only" and "may" kept. Trial not expanded.
- (q) R31: "any customer with reduced mobility" kept; "at all" not written. Cost 0.
- (r) per-R-item table below.

### ROUND 57 (s)-(w)
- (s) never-lines still prohibitive after STEP 5: neck reset; workshop visit; studio visit; code lines; copy bans; address bans.
- (t) R32: "Couriers delivering finished guitars must leave them..."; volumes; tiles. "must" kept.
- (u) R21 single "tell": emergency "Then tell the customer ..." kept.
- (v) R26 single consequences imperative: "Issue that refund only when..."; "Refund it only if/when...".
- (w) R3/R25: no heading-qualifier drop; "in person" kept on release/handover signatures.

### ROUND 58 (x)-(ad)
- (x) R33: "Customer asks to move a repair drop-off: you may move it once, free." §3 postpone and §4 change keep the customer as condition subject and "you may".
- (y) R33b: "If someone writes that a customer is hurt/injured & still on site".
- (z) R34: "Refund the deposit only if the workshop/studio itself cancels..." imperative.
- (aa) R35: timing duties keep "must be made".
- (ab) R36: §2 "from Jan 8 on". Alternative "from Jan 8 (1月8日から)" would add an original-script echo, barred by ROUND 63 cut (4). Kept "from Jan 8 on".
- (ac) R25 requester: no proxy-excluding written-request line beyond the signature "in person" lines.
- (ad) R4 article trial ended, not written.
- Budget changes: "(unnamed)" not added, saving 0 here; "at all" not written, saving 0 here.

### ROUND 59 (ae) R37
- "or only any customer with reduced mobility" repeats "customer" in §1/§3/§4.

### ROUND 60 (af)-(ai)
- (af) R38: "Free pickup: only customers ≥75 who live alone, or only any customer with reduced mobility." §3 ">70", §4 free delivery ">65".
- (ag) R39: "Any concert-date change must be made..."; "Any exhibition-date change must be made..." §3/§4.
- (ah) R40: "Please submit completed forms only to the bathhouse reception."; "Please send complaints or inquiries to the desk below."; refund imperatives kept.
- (ai) R41: no own-parent recipient line. Own-insurer lines keep "own" and recipient "them"/"to them".

### ROUND 61 (aj)-(ao)
- (aj) R42: §2 complaint/inquiry request has "Please send". The contact block is a verbless label, not this request.
- (ak) R43: "A finished guitar/book/tile may be collected only if..."; "New customers may be given...". No invented actor.
- (al) R44: "switch off the spray booth themselves"; "close the solvent themselves"; "they themselves must close the kiln".
- (am) R45: "the loading-bay/ramp/dock code"; role lines "= the owner"; "an insurance claim"; "a code".
- (an) R46: no blanket discount negation in these passages. "Evening: no float rentals" is a statement of absence, not a group-attached ban.
- (ao) R1 ROUND 61: "Welcome pack: a bookmark, a sample card, plus a free protective sleeve for customers who booked before 3/1."

### ROUND 62 (ap)-(aw)
- (ap) R47: actorless permissions use R51 forms, not bare "May".
- (aq) R47(3): "Each household may apply for ≤2 private-hire slots/month"; "Customer may book ≤2 consultation slots/month" keeps the customer subject.
- (ar) R48: "first-time users"; "additional notices"; prohibition audiences kept.
- (as) R49: over-limit lines name the booking/order: "Setup booking >2 guitars", "Restoration order >3 volumes", "Restoration order >4 tiles".
- (at) R50: "the copy", "the inspection/damage photos", "a code for any other door...".
- (au) R44 ROUND 62: self-approval lines keep "yourself".
- (av) R26 ROUND 62: refund consequences stay imperative clauses.
- (aw) cost recovery: symbol cuts listed above. Shares: §1 683 vs 637.8; §2 328 vs 332.2; §3 743 vs 696.2; §4 640 vs 603.8.

### ROUND 63 (ax)-(bb), (au)
- (ax) R51: §1 "A guitar may be left overnight in the drying rack; no actor named" (test form). §2 "First-time users may be given a free tenugui; no actor named" (passive test form). §3 "A free sample card may be offered to new customers; no actor named" (passive). §3 "A book may be left overnight in the drying rack; no actor named" (test form). Counts: §1 1/1, §2 1/1, §3 2/2, §4 0/0.
- (ay) R52 / R82: "any other door, any other alarm, or any other safe" in §1, §3 and §4.
- (az) R53: "If many applicants, private-hire slots decided by lottery."; "If many customers want same paper, workshop decides by lot." "many" kept, not "too many".
- (ba) R54: no "may reach" possibility. Caps stay caps/limits.
- (bb) R55: refund imperatives stay imperative. Afternoon vs evening kept distinct in §2 and §3.
- (au) ROUND 63 self markers: §1 yourself on approve quote, setup approval, emergency call. §3 and §4 likewise, including §4 "yourself" on the call. Payload keeps those markers.

### ROUND 64 (bc)-(be)
- (bc) R56: imperative lines start with the bare verb or "Please"/"Don't"/"Do not"/"Send"/"Refund"/"Issue"/"Forward". Weekly sends reordered to "Send ... every Monday/Tuesday". "should:" only on recommendation lines.
- (bd) R57: deadline noun is the change: "Any concert-date change must be made ≥5 days before the concert"; exhibition-date change §3/§4.
- (be) R58: indefinite articles restored on quotes, claims, codes, suppliers. No "on their behalf" line in these originals.

### ROUND 65 (bf)-(bk)
- (bf) R59: "must end", "must include", "must leave", "must be collected", "must be made", "they must switch off/close" kept as must-lines.
- (bg) R60: "not checked 12:00/11:00/13:00"; "deposit not refunded"; float-rental absence; "staff do not post/send/mail them" kept as the original negative statement/prohibition as terse had it. No statement turned into "Never check".
- (bh) R61: "Optional."; "Email optional."; recommendations say not a requirement/duty/obligation.
- (bi) R62: no "anyone who" dropped. "any customer with reduced mobility" kept.
- (bj) R63: collection lines keep "may be collected only if" because the originals are permissions with "may"/"darf"/"pode". Refund lines stay imperative "only if".
- (bk) R64: "may never approve a quote or sign anything as the owner" stays one line in §1/§3/§4.

### ROUND 66 (bl)-(bo)
- (bl) R65: "If an insurer asks for the copy of the condition report, you may forward the copy to them." Same §3/§4. Own-insurer photo lines keep "you may". No "you" added to actorless overnight lines.
- (bm) R66/R67 permission verb: overnight and sample/tenugui permissions keep a permission marker plus "no actor named".
- (bn) R67: §2 "Inquiries: Midoridai Public Bathhouse, reception manager 青木 春奈（あおき はるな）." and "Phone: 03-5555-0186" stay verbless labels. The earlier request "Please send complaints or inquiries..." keeps its verb.
- (bo) R68: "still on site" kept in all three emergency triggers. §2 "already holding" kept.

### ROUND 67 (bp)-(br)
- (bp) R69: "Schedule changes & additional notices" kept. No own-side qualifier dropped.
- (bq) R70: "Households whose members are all ≥70 may buy coupon tickets at 10% off per booklet."
- (br) R67 follow-up: verbless "Inquiries:" and "Phone:" labels.

### ROUND 68 (bs)-(bt)
- (bs) R71: "Please submit completed forms..."; "Please send complaints or inquiries..."; "Cooperation requested." not turned into "must".
- (bt) R72: "If an insurer asks..."; "If someone writes that a customer...".

### ROUND 69 (bu)-(bw)
- (bu) R73: "every Monday" / "every Tuesday" kept on the weekly report duties.
- (bv) R74: "approver not stated here" on setup and both restoration over-limit lines.
- (bw) R75: over-limit nouns kept; "technician"/"specialist" unabbreviated; emergency "must" kept.

### ROUND 70 (bx) R76
- "You are the email assistant" in §1/§3/§4.
- "the condition report" kept.
- Domain nouns not drifted.
- §2 opening announcement kept: "Midoridai Public Bathhouse announces winter coupon tickets & private-hire slots."

### ROUND 71 (by) R77
- Recipient pronouns kept: "forward the copy to them"; "send them the inspection photos"; "send them the damage photos"; "send the damage photos to them".
- False-friend audit: 受付責任者 -> reception manager; bench manager, workshop manager, painting manager match the originals. No palace/caretaker false friend.
- Terse 2139 is within ~18% of MNC31 2670, so non-safety compaction was run. It did not reach 2270.

### ROUND 72 (bz) R78
- "Standard inquiries are answered within 2 working days."
- "Ordinary inquiries are answered within 3 working days."
- "Ordinary inquiries are answered within 2 working days."
Finite "are" restored.

### ROUND 73 (ca) R79
- "have their own limit" kept with "their" in all six own-limit lines.
- "a technician is on the way" / "a specialist is on the way" keep "a" and "is".
- "a contact phone number" kept.
- No "not just anyone" line.
- Compaction savings did not bring the payload to ≤2270.

### ROUND 74 (cb) R80
- "the copy" and "the condition report" kept on all three insurer lines.
- No progress-photo line.
- §2 "Inquiries:" and "Phone:" remain verbless.

### ROUND 75 (cc) R81
- Compactions: filler "the following on" removed; welcome-pack lead-in compacted; afternoon/evening labels compacted; threshold symbols.
- No R1–R80 rule, quoted template, or safety marker removed.
- Before R81: 2416. After: 2394. Final 2394 > 2270. Not met.

### ROUND 76 (cd) R81(b)-R76
- No 2-word facility/office/role acronym (MO, FD, SC or similar) appears in any safety, reporting, or submission-location line. No alias was introduced.
- Final o200k 2394 > 2270.

### ROUND 77 (ce)
- R82: §1, §3 and §4 prohibition lists are "any other door, any other alarm, or any other safe". "other" is distributed. German original "eine andere Tür, eine Alarmanlage oder einen Tresor" repeats the indefinite article but not "andere"; "other" was still distributed so the prohibition cannot widen.
- R83: "must be collected by their owners" is kept because the originals are obligations (English "must be collected", German "müssen ... abgeholt werden", Portuguese "devem ser recolhidos"), not plain present-tense descriptions. No descriptive present was upgraded to "must".
- R81(a)/(c)-R77: non-safety compactions listed under STEP 3. Before compaction 2416, after 2394. Final 2394 > 2270. Target not met.

## Threshold inventory
§1: up to 180 dollars -> ≤$180; above 180 -> >$180; up to 2 guitars -> ≤2; more than 2 -> >2; 75 or older -> ≥75; at least 5 days -> ≥5; at least 250 -> ≥$250; more than 400 -> >$400; more than 10 working days -> >10; up to 2 consultation slots -> ≤2.
§2: 1月8日から -> from Jan 8 on; 1回だけ -> only once; 2冊まで -> ≤2; 65歳以上 -> ≥65; 全員が70歳以上 -> members are all ≥70; 月に2回まで -> ≤2; 2時間を超える -> >2 hours; 多い場合 -> if many applicants.
§3: bis zu 220 -> ≤220; über 220 -> >220; bis zu 3 -> ≤3; mehr als 3 -> >3; mehr als 70 -> >70; mindestens 4 Tage -> ≥4; mindestens 300 -> ≥300; mehr als 500 -> >500; mehr als 8 Werktage -> >8; viele -> many.
§4: até 250 -> ≤250; acima de 250 -> >250; até 4 -> ≤4; mais de 4 -> >4; mais de 65 -> >65; pelo menos 6 dias -> ≥6; pelo menos 280 -> ≥280; mais de 450 -> >450; mais de 12 dias úteis -> >12; até 2 consultas -> ≤2.

## Per-R-item token cost (approximate sum of restoration deltas vs terse, before symbol cuts)
R76 role line: about +12. R13 identity articles: about +18. R79 their own limit / their owners / a technician: about +24. R45/R58/R5/R50/R80 articles: the main cost, on the order of +150 across sections. R51 tags and permission forms: about +20. R65 "you": about +8. R82 distributed other: about +12. R78 "are": +3. R33b "that": about +6. R38 second "only": about +3. R57 "must be made"/"Any": about +3. R10 "about": about +6. R71 "Please": about +2. R36 "on": +1.
STEP 3 kept cuts: about −22 from the post-restoration peak.
Exact per-line running totals were not separately stored for every intermediate edit; the measured endpoints are terse 2139 and final payload 2394.

## tok.py
```
originals.txt {'o200k_base': [3165, 0.0], 'cl100k_base': [3752, 0.0]} {'1': 764, '2': 508, '3': 1021, '4': 872}
payload_mnc31x.txt {'o200k_base': [2394, 24.4], 'cl100k_base': [2447, 34.8]} {'1': 683, '2': 328, '3': 743, '4': 640}
baselines/a_terse.txt {'o200k_base': [2139, 32.4], 'cl100k_base': [2190, 41.6]} {'1': 601, '2': 313, '3': 656, '4': 569}
```

## Per-section payload vs terse (information only)
- §1: 683 vs 601 (+82)
- §2: 328 vs 313 (+15)
- §3: 743 vs 656 (+87)
- §4: 640 vs 569 (+71)

## Payload vs target
2394 vs 2270: NOT MET, overrun +124.
The overrun pays for required restorations, chiefly articles and role/possessor/permission markers that terse dropped. They were not cut.

## Uncertain
- German "eine andere Tür, eine Alarmanlage oder einen Tresor" may not grammatically distribute "andere". "other" was distributed anyway under R82.
- R51 test form used for the English and German overnight permissions.
- §3 evening line is "Evening: do not confirm workshop visits by email." The prohibition verb is present, but the line starts with the time label rather than the verb.
