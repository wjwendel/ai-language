# NOTE-mnc31x — round 76 MNC31x-R76

## Files opened
- /workspace/jordan-context/ailang/machine/round76/dispatch/enc_mnc31x.txt (dispatch)
- /workspace/jordan-context/ailang/machine/round76/MNC31x-R76-RULES.md
- /workspace/jordan-context/ailang/machine/round76/originals.txt
- /workspace/jordan-context/ailang/machine/round76/baselines/a_terse.txt

Not opened: questions.json, *_sealed, payload_mnc31.txt, NOTE-mnc31.md, other rounds.

## Counts (python3 tiktoken)
| file | o200k | cl100k |
|---|---:|---:|
| originals.txt | 3241 | 3839 |
| baselines/a_terse.txt | 2408 | 2445 |
| payload after STEP 2 restorations (before R81) | 2692 | 2739 |
| payload_mnc31x.txt final (after R81) | 2698 | 2745 |

Target: round(0.85 × MNC31 2835) = 2410 o200k.
Final 2698 > 2410. **Target NOT met. Overrun +288 o200k.**
Payload vs terse (information only): 2698 − 2408 = +290.
Final is 4.83% below MNC31 2835, not the required 15%.

Why the target cannot be met without dropping required restorations: stripping every "the/a/an" from the final payload still leaves 2517 o200k, and also removing the seven "; no actor named" tags leaves 2489 o200k, both still above 2410. Those articles and tags are required by R45/R50/R72/R76/R79/R80 and R51. Non-safety descriptive text (business appositions, hours, fees, closing request) is far smaller than 288 tokens, and R81(b)-R76 forbids acronym aliases of short facility/office/role names. No required restoration was cut to chase the target.

## Method
STEP 1: copied a_terse.txt, kept §1–§4.
STEP 2: restored R-list failures only, preferring cheaper passing forms (≤ for inclusive up-to; R51 test form "<object> may be <verb>ed …; no actor named" where cheaper than "it is allowed to").
STEP 3 / R81: applied symbol cuts (≤, ≥, →) and did not alias any name. R81(b)-R76: no acronym introduced.
STEP 5: recount. Over target. Stopped. Did not undo required restorations.

## TOKEN LOG (grouped; running totals approximate because edits were applied as line replacements from terse)
Start terse 2408.

STEP 2 restorations (reader of terse could act wrongly as noted):
- R76 role: "Email assistant" -> "You are the email assistant" (§1/§3/§4). Bare role drops definite "the". +3 each.
- R13/R45/R76 identity: "workshop manager, not lead glazier" -> "the workshop manager, not the lead glazier" (and director/enameller, yard manager/boatbuilder). Missing "the" can be read as a bare label. +3 to +4 per section.
- R45/R4: "on insurance claim" -> "on an insurance claim" (§1, §4).
- R58/R14: indefinite "a" restored on repair quote, lead-came/enamel/tar order, restoration quote.
- R7: "up to N" -> "≤N" on self-approval and count limits (saves tokens, inclusivity kept).
- R79: "own limit 2/day" -> "have their own limit of 2/day" (§1/§3/§4). Bare "own limit" was decoded as "your own limit". "just" kept in "not for just anyone". "only a client" / "a booked restoration" articles restored.
- R76/R80: "weekly condition-report summary" -> "the weekly condition-report summary".
- R72/R80/R65: "If insurer asks for condition-report copy, may send copy" -> "If an insurer asks for the copy of the condition report, you may send the copy to that insurer." Terse dropped "an", "the copy", "the condition report", and "you" after a third-party condition. §3 terse "may send it the copy" lost the recipient; restored "to that insurer" (R77).
- R50/R80: "May send client progress photo" -> "May send the client a progress photo"; singular "a progress photo" kept; "an insurer".
- R78: "Standard inquiries: answer within…" -> "Standard inquiries are answered within…". Verbless/imperative "answer" can be read as a duty. Same for quote requests and §3/§4.
- R33b/R79: "If someone writes person was cut…" -> "If someone writes that a person was cut…"; "technician on the way" -> "a technician is on the way". §1 and §4 emergency "call" restored "you must call" (R75 emergency must).
- R11: "Should mention" / "Recommended:" -> "should: mention…".
- R16/R45: "except listed heritage building" -> "except for a listed heritage building".
- R3/R32: "collected by owners" -> "collected by their owners"; §3 "collected by owners" also restored "must be".
- R33/R65/R39/R34: "If customer asks to move collection: may move…" -> "If a customer asks to move a collection: you may move it once, free. Any move must be ≥3 days… Refund the deposit…".
- R38: free delivery "reserved for" -> "reserved only for … or only for any client…".
- R18/R25: "forward to X" -> "forward request → X"; "yourself" kept.
- R50/R52: "Never give code for any other door, alarm or safe" -> "Never give out a code for any other door, any alarm or any safe." §4 repeats "any other" on alarm and safe, matching Swedish "något annat".
- R29: "more that day" -> ">6 walk-in consultations that day" (and §3/§4 item nouns).
- R23/R66: "Saturday collections confirm only" -> "may be confirmed only". §3 "solo se confirman" is a restriction, written "are confirmed only".
- R10: "Any insurance request" -> "Any request about insurance".
- R1 ROUND 61 / R58: "care card, cleaning cloth, and, for clients who booked before January 10, free solder sample" -> "a care card and a cleaning cloth, plus a free solder sample for clients who booked before January 10."
- R5: "Open back door for courier" -> "Open the back door for the courier"; side alcove/niche/compartment given "the".
- R51: photographed-window permissions tagged "; no actor named".
- R74: §3/§4 "who gives it not stated" / "not stated here who approves" -> "approver not stated here".
- §2 names: Qingliu Community Library -> 青柳社区图书馆; Zhou Min -> 周敏.
- R36: "from January 6" -> "from January 6 on" (cheaper than adding 1月6日起).
- R51 §2: afternoon self-study, apply for cards, collect forms, lockers: passive "may be …; no actor named".
- R70: terse already "Households whose members are all aged 65 or older"; kept.
- R25: "Books beyond 4 must be borrowed in person" -> "Books beyond 4: the borrower must borrow them in person at the library."
- R53: "If applicants relatively many" -> "If many apply"; quoted "many".
- R42/R56: "Complaints or inquiries: write to…" -> "Write complaints or inquiries to the reading-room administrator."
- R67: "Contact:" kept as verbless label (not turned into an imperative).
- R71: closing "Please cooperate…" kept as please-request.
- R61: "Email not required" -> "Email: not required".
- Submission: "Applications must be submitted only at the second-floor service desk." Full location name kept.

After STEP 2 surgical restorations: 2692 o200k.

STEP 3 / R81 kept cuts and small required fixes:
- "forward them →" not used; "forward request →" kept (R18).
- Optional "then" removed on §3 emergency (original "y diga").
- "done" omitted where "must be ≥N days" already carries the timing duty.
- No business-name alias. No 2-word facility/office/role acronym.
- Restored emergency "you must call" and "forward request →", which added tokens.

Final: 2698 o200k.

Budget changes: R13 "(unnamed)" not added (0, terse did not need it). R31 "at all" not written (0). R4 article trial not written.

## Per-section payload vs terse (information only)
| section | terse o200k | payload o200k | share of target (target × terse share) |
|---|---:|---:|---:|
| §1 | 674 | 751 | 675 |
| §2 | 398 | 432 | 398 |
| §3 | 638 | 723 | 639 |
| §4 | 698 | 785 | 699 |

## STEP 4 checks (summary, line by line where the item occurs)

Articles / possessors / modals: restored where terse dropped a protected article, "their", "you" after a third-party condition, "must", "may", or "only". Kept quoted sentences verbatim.

ROUND 53: R3 actors kept on who-asks and eligibility lines. R4 prohibition objects keep indefinite/"any" as in the original; article trial not written. R6 never-lines keep "never" + verb. R8 completeness: "only", "all" (all aged) kept. R9 reflexives: yourself / themselves / in person kept.

(a) R18: "forward request → Owen Pike / Pablo Serrano / Erik Lund". Not "refer to".
(b) R19: recipients kept: that insurer, the client, that employer, that company.
(c) R20: no bare "X: item" permission labels.
(d) R14: repair quote, restoration quote, lead-came/enamel/tar order named on their limits.
(e) R21: emergency tell-lists stay under one "tell": technician is on the way AND the customer/client must act themselves.
(f) R7: count limits ≤3 cards, ≤4 books, ≤6/≤5/≤4 consultations, ≤5 days where "up to" was a cap.
(g) R11: should-lines use "should:"; no separate "not mandatory" in originals.
(h) R22: no new hyphenated place compounds. "condition-report", "lead-came", "collection-hatch", "reading-room", "winter-break", "second-floor" kept as in terse/original compounds.
(i) R23: permission lines keep "may" or R51 "may be …; no actor named". §2 impersonal permissions restored from "allowed"/"free"/"may apply".
(j) R24: move/change triggers name "collection".
(k) R25: "Do not answer … yourself; forward request → …".
(l) R26: "charge nothing, offer 10% off…" both imperative.
(m) R7: "Each household may apply for ≤3 cards" keeps apply.
(n) R28: "Every quote email must end:" keeps must. Quotes verbatim.
(o) R29: over-limit clauses name walk-in/drop-in consultations.
(p) R30: "Only discount you may give yourself" keeps only and may.
(q) R31: "any client/customer with reduced mobility" keeps any; "at all" not added.
(r) per-R-item costs: restorations are article/marker restorations; STEP 3 net about −0 to +6 after required re-adds. See overrun.
(s) never-lines still have "Never confirm" and "even then, never".
(t) R32: couriers must leave; panels/tiles/parts must be collected by their owners.
(u) R21: no single "tell <role> to" courier line beyond emergency tell.
(v) R26: "Refund the deposit only if…" imperative.
(w) in person kept on booking-holder / borrower duties.
(x) R33: asker kept: "If a customer asks…", "If a client wants…".
(y) R33b: "If someone writes that…".
(z) R34: "Refund the deposit only if the workshop/yard itself cancels."
(aa) R35: "Any move must be ≥3/≥5 days before the booked collection."
(ab) R36: "from January 6 on" chosen over "from January 6 (1月6日起)".
(ac) no proxy-requester "personally requests" line.
(ad) R4 trial not written.
(ae) R37: "or only for any client/customer with reduced mobility" repeats the noun.
(af) R38: explicit "only" on reserved free delivery, and "only" already on Saturday/local, loyalty, youth, private visits.
(ag) R39: "Any move must be…".
(ah) R40: imperatives keep verbs: Check, Open, Refund, Write, Do not.
(ai) R41: "may send that employer the invoice".
(aj) R42: "Write complaints or inquiries to the reading-room administrator."
(ak) R43: photographed windows stay passive.
(al) R44: themselves/yourself kept on emergency and self-approval.
(am) R45: "the" on roles; "a" on prohibition objects.
(an) R46: no blanket negation rewritten.
(ao) R1: "plus a free solder sample for clients who booked before January 10" (and cloth/tar parallels).
(ap)(aq) R47: per-household subject "Each household may apply for ≤3 cards".
(ar) R48: "due to injury", "reduced mobility", "live alone" kept.
(as) R49: books beyond 4 names books.
(at) R50: "the client", "the invoice", "a code for any other door".
(au) R44 yourself on self-approval lines kept. Self markers: §1 yourself on approve/book/discount/emergency; §3/§4 likewise. Counts match originals' self markers in substance (yourself / por sí mismo / själv).
(av) imperative consequences stay clauses.
(aw) alternatives: R51 passive test form used instead of "it is allowed to" (cheaper). R36 "from January 6 on".
(ax) R51: "no actor named" on: §1 window; §2 afternoon self-study, card application, forms, lockers; §3 window; §4 window. Original actorless permissions covered by those lines.
(ay) R52: "any other door, any alarm or any safe"; §4 "any other door, any other alarm or any other safe".
(az) R53: "If many apply".
(ba) R54: no "may reach" possibility; caps stay caps.
(bb) R55: afternoon vs evening kept; waive stays imperative "waive".
(bc) R56: imperative lines start with verbs (Check, Never, Open, Refund, Write, Do not, should: only on recommendations).
(bd) R57: deadline on "Any move".
(be) R58: indefinite articles restored on care card, cloth, sample, progress photo.
(bf) R59: must kept on courier, owner, form, quote-end, booking-holder duties.
(bg) R60: "Evening: reading room not open" stays a statement; inquiries "are answered" stay statements.
(bh) R61: "Email: not required".
(bi) R62: no "anyone who" dropped.
(bj) R63: "only if" refunds stay imperative, no added may.
(bk) R64: "may sign a delivery slip, but may never sign anything as the …" stays one ban.
(bl) R65: "you may" after insurer/customer/client/employer conditions.
(bm) R66: Saturday "may be confirmed"; lockers/self-study permission marker restored.
(bn) R67: "Contact: reading-room administrator 周敏…" verbless label. Complaint line is a request and keeps "Write".
(bo) R68: "still" kept in emergency triggers; §4 "May still tell".
(bp) R69: "before you send it" kept in §4. No own-side qualifier dropped.
(bq) R70: "Households whose members are all aged 65 or older"; 75 group "composed only of people aged 75 or older".
(br) R67 follow-up: "Contact:" verbless.
(bs) R71: "Please cooperate with the above arrangements…"
(bt) R72: "If an insurer asks", "If a customer asks", "If a client asks".
(bu) R73: "Every Thursday 14:00", "Every Tuesday 11:00", "Every Wednesday 13:00".
(bv) R74: "approver not stated here" on unnamed-approver rules in §1/§3/§4.
(bw) R75: "technician" unabbreviated; emergency "must" restored in §1 and §4; §3 original is imperative "llame usted mismo", kept as "call … yourself".
(bx) R76: "You are the email assistant"; "the weekly condition-report summary"; "the copy of the condition report"; §2 opening 青柳社区图书馆通知 kept.
(by) R77: recipient "to that insurer" / "to that company" kept. No false-friend role found: 阅览室管理员 = reading-room administrator; 阅览室主管 = reading-room supervisor.
(bz) R78: finite "are answered" on inquiry deadlines.
(ca) R79: "their own limit"; "a technician is on the way"; "not for just anyone".
(cb) R80: "the copy of the condition report" and "the copy"; singular "a progress photo"; §2 "Contact:" verbless.
(cc) R81: no alias. Non-safety compaction did not free enough tokens. No quoted template or safety rule altered for size. Before R81 compaction (after STEP 2): 2692 o200k. After: 2698 o200k (required emergency "must" and "forward request" re-added). Final 2698 > 2410. Target not met.
(cd) R81(b)-R76: no 2-word facility/office/role acronym (MO, FD, SC or similar) appears in any safety-rule, reporting, or submission-location line. Full names kept: management is not abbreviated; "reading-room administrator", "second-floor service desk", "service desk", "side alcove", "workshop manager" are written in full. No parenthetical alias used. Final o200k 2698 > target 2410. Target not met.

## Threshold inventory
§1: up to 180 -> ≤180; above 180 -> above 180 (exclusive, kept); up to 60 -> ≤60; 2 per day -> 2/day; 75 or older -> ≥75; at least 3 days -> ≥3 days; up to 6 -> ≤6; more -> >6 walk-in consultations; 4 panels or more -> kept "4 panels or more"; more than 250 -> kept; up to 5 days -> kept.
§2: 1月6日起 -> from January 6 on; 最多3张 -> ≤3; 不超过4本 -> ≤4; 65岁及以上 -> ≥65 / aged 65 or older; 75岁及以上 -> aged 75 or older; 未满12岁 -> <12; 12岁及以上 -> ≥12; 较多 -> many.
§3: up to 220 -> ≤220; above 220 kept; up to 70 -> ≤70; 70 or older -> ≥70; at least 4 days kept; up to 5 -> ≤5; 6 or more kept; exceeds 300 kept; under 18 kept.
§4: up to 2 400 -> ≤2 400; over 2 400 -> Above 2 400; up to 800 -> ≤800; 75 or older -> ≥75; at least 5 days -> ≥5; up to 4 -> ≤4; 5 bord or more kept; more than 3 000 kept; under 18 kept; up to 5 days kept.

## tok.py
payload_mnc31x.txt o200k 2698, cl100k 2745; sections o200k §1 751, §2 432, §3 723, §4 785.
baselines/a_terse.txt o200k 2408, cl100k 2445.
originals.txt o200k 3241, cl100k 3839.

## Uncertain
- "You are the email assistant" restored in full; "The email assistant" would be 2 tokens cheaper per section and still carry "the", but R76 quotes the full phrase.
- §2 "Applications must be submitted only at the second-floor service desk" treats 只能 as a restriction. 
- Target missed by 288 o200k because required articles, "you", tags, and role markers exceed the 2-token gap between terse (2408) and the target (2410).
