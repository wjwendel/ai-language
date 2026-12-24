# NOTE-mnc31x — Round 74 (MNC31x-R74)

## Files opened
- dispatch/enc_mnc31x.txt
- MNC31x-R74-RULES.md
- originals.txt
- baselines/a_terse.txt
- tools2/tok.py (run, as STEP 5 requires)
Not opened: round74_sealed/, payload_mnc31.txt, NOTE-mnc31.md, questions.json, any other round.

Language mismatch: the dispatch calls §3 Dutch and §4 Swedish, but originals.txt §3 is French and §4 is Czech. Encoded from originals.txt.

## Counts (o200k_base)
- originals.txt: 3806 (§1 810, §2 730, §3 940, §4 1326)
- baselines/a_terse.txt: 2378 (§1 646, §2 442, §3 588, §4 702)
- payload_mnc31x.txt: 2710 (§1 751, §2 477, §3 671, §4 811), after the STEP 3 / R79 size-recovery pass below (was 2765: §1 767, §2 485, §3 688, §4 825).
- Target: MNC31 2974 × 0.85 = 2528. Payload 2710 is 182 over target: NOT met.
- Payload vs terse (information only): 2710 vs 2378 = +332 (+14.0%).
- Per-section payload vs terse: §1 751 vs 646 (+105); §2 477 vs 442 (+35); §3 671 vs 588 (+83); §4 811 vs 702 (+109).
- Per-section budget shares (target × terse section share): §1 687, §2 470, §3 625, §4 746. Payload is over its share in every section: §1 +64, §2 +7, §3 +46, §4 +65.

## tok.py output
```
originals.txt {'o200k_base': [3806, 0.0], 'cl100k_base': [4668, 0.0]} {'1': 810, '2': 730, '3': 940, '4': 1326}
payload_mnc31x.txt {'o200k_base': [2710, 28.8], 'cl100k_base': [2806, 39.9]} {'1': 751, '2': 477, '3': 671, '4': 811}
baselines/a_terse.txt {'o200k_base': [2378, 37.5], 'cl100k_base': [2426, 48.0]} {'1': 646, '2': 442, '3': 588, '4': 702}
```

## Method
STEP 1: copied a_terse.txt. STEP 2: restored every R1–R80 failure in terse. STEP 3: only no-risk cuts (dropped "the sentence" before quoted closings, 3 lines, −2 each roughly; "must include:" → "must include" −1; symbols ≤ ≥ > /day; "&"). STEP 3 did not remove any restoration. Running total: terse 2378 → payload 2765.

## TOKEN LOG (line-level; terse line → payload line, o200k delta, R-items, running total)
Line deltas sum to +387 (2378 → 2765). Costs below are per source line, because several R-items land on the same line.

| Line | Δ | Running | R-items and why a terse reader could act wrongly |
|---|---|---|---|
| §1 L2 | +6 | 2384 | R76 "You are the email assistant", "the condition report"; R78 "Standard inquiries are answered" (terse "Answer standard inquiries" reads as a duty) |
| §1 L4 | +14 | 2398 | R13/R45 "the workshop manager, not the bench lead"; R6 subject repeated on each never-verb; R45 "a quote", "an invoice dispute"; R73 "Every Wednesday"; R76 "the weekly condition report" |
| §1 L6 | +21 | 2419 | R7 ≤/> symbols; R29/R49 item nouns on over-limit clauses; R79 "have their own limit", "not just anyone's"; R58 "a repair quote"; R44 "on your own"; R45 "a museum curator", "a collector" |
| §1 L8 | +16 | 2435 | R72 "A customer"/"A supplier"; R65 "you may" after third-party condition; R80 "the copy of the condition report"; R80 "a progress photo" |
| §1 L10 | +21 | 2456 | R51/R66 "may be rescheduled once; no actor named"; R45/R50 articles; R52 "any alarm or any safe"; R32/R59 "must leave"; R59 passive "must be collected by their owners" |
| §1 L12 | +24 | 2480 | R45 articles; R34/R56 "Grant a late-collection waiver"; R25 "personally asks"; R63/R51 "may be collected … only if …; no actor named"; R35/R39/R57 "Any demonstration change must be made ≥3 days before" |
| §1 L14 | +5 | 2485 | R1 "plus a display stand for collectors registered before Jun 1"; R11 "should:"; R58 articles |
| §1 L16 | +8 | 2493 | R38 "only …; or only any client"; R10/R60 "Any request about an invoice is forwarded" kept as statement |
| §1 L18 | +6 | 2499 | R75 emergency "must call"; R79 "a technician is on the way" |
| §2 L21 | +6 | 2505 | title kept in Japanese as the original writes it |
| §2 L23 | +2 | 2507 | R76 issuer みどり台文化センター管理事務所 kept in original script; R71 "Please understand & cooperate" |
| §2 L25 | +9 | 2516 | R51 "it is allowed to apply from 1/11 on; no actor named"; R36 "from 2/1 (Mon) on"; R7 ≤ |
| §2 L27 | +1 | 2517 | R11 "must include"; R79 "a contact phone number"; R7 apply verb |
| §2 L29 | +8 | 2525 | R70 "Households whose members are all ≥70"; R62 "anyone"; R48 "Groups using 畳の部屋 for the first time" |
| §2 L31 | +0 | 2525 | R62 "Anyone may apply"; R55 afternoon/evening kept; R71 "Please" |
| §2 L33 | −1 | 2524 | R53 "If many apply"; R54 "total may reach" |
| §2 L35 | +1 | 2525 | R42 "Contact the desk below"; R69 "Schedule changes & additional notices" |
| §2 L37 | +5 | 2530 | R67/R80 verbless "Inquiry window:"; name 中村 恵子（なかむら けいこ） as original |
| §2 L38 | +1 | 2531 | R80 verbless "Phone:" |
| §2 L40 | +10 | 2541 | R51 "may be used as usual; no actor named"; room names kept in Japanese (domain noun, no synonym drift) |
| §3 L43 | +7 | 2548 | R76 role + "the calibration report"; R78 "are handled" |
| §3 L45 | +16 | 2564 | R13/R45 articles; R6 repeated subject; R73 "Every Tuesday" |
| §3 L47 | +8 | 2572 | R79 "have their own limit"; R72 "An insurer"; R80 "the copy"; R77 "to them"; R65 "you may"; R68 "still open" |
| §3 L49 | +18 | 2590 | R72/R65 who-asks + "you may"; R51 tags on "Lab slots may be extended" and "demo-instrument loan may be extended" |
| §3 L51 | +12 | 2602 | R45/R50/R52 articles and repeated "any"; R32 "must leave"; R59 passive owners |
| §3 L53 | +16 | 2618 | R45 articles; R39/R57 "Any visit change must be made ≥4 days before the visit" |
| §3 L55 | +5 | 2623 | R1 "plus a wooden stand for collectors…"; R12 "among others"; R38 only |
| §3 L57 | +14 | 2637 | R25 yourself; R10 "about"; R26 imperative pair "charge nothing & offer 10% off"; R11 "should:" |
| §3 L59 | +4 | 2641 | R33b "someone writes"; R68 still; R79 a technician is on the way |
| §4 L62 | +7 | 2648 | R76; R78 "are handled" |
| §4 L64 | +20 | 2668 | R13/R45; R6; R73 "Every Thursday" |
| §4 L66 | +9 | 2677 | R79 their own limit; R65 "you may postpone"; R30 "The only thing you may do yourself on a complaint" |
| §4 L68 | +22 | 2690 | R65 "you may"; R80 "the copy of the condition report"; R77 "to them"; R51 "may be moved once; no actor named" |
| §4 L70 | +11 | 2701 | R52 repeated "any"; R32/R59 must |
| §4 L72 | +20 | 2721 | R45 articles; R51 tag; R57 "Any demonstration change must be made" |
| §4 L74 | +8 | 2729 | R1 plus; R38 only; R53 "If many apply" |
| §4 L76 | +8 | 2737 | R48 "for its own reasons"; R60 statement "no cancellation fee is charged" |
| §4 L78 | +12 | 2749 | R10 "about an invoice"; R80 "a progress photo"; R11 "should:"; R65 "you may" |
| §4 L80 | +6 | 2755 | R75 "must call"; R79 a technician |

STEP 3 cuts after the restorations: "must end with the sentence" → "must end with" on §1/§3/§4 (about −2 each), "must include:" → "must include" (−1). Final 2765.

ROUND 58 budget changes: R13 "(unnamed)" not added (0; terse already says "approver not stated here", kept by R74). R31 "at all" not written (0). R4 article trial not written.

## Lines checked and left unchanged
Terse lines identical to payload: §1 none of the rule paragraphs except blanks; unchanged content lines: §2 L33 only delta −1. Blank lines and §N markers unchanged.

## STEP 4 checks (summary, original → payload)
- (a) R18 routing: "forward them → Miriam/Camille/Jana", "forward every other complaint → Jana", "Forward any question about an invoice → Jana". Passive "is forwarded to" statements kept as statements (R60).
- (b) R19 recipients kept: "to that insurer", "to that employer", "to them", "a courier".
- (c) R20 no bare "may give" labels.
- (d) R14 order type named: assessment bookings, ribbon-replacement drop-offs, calibration appointments, inspection bookings.
- (e) R21 tell-lists under one "tell": "Then tell the customer a technician is on the way, and that they must … themselves & wait …" in §1, §3, §4.
- (f) R7 count limits as ≤N: ≤4, ≤2, ≤6, ≤5, ≤3, ≤1 room, ≤2 per group per month, ≤3 hours.
- (g) R11 no explicit "not mandatory" in originals; "should:" on the four recommendation lines only.
- (h) R22 no new hyphenated place compounds.
- (i) R23 permission marker: every permission keeps "may" or "allowed". Payload "may": §1 10, §2 7 + 1 "allowed", §3 9, §4 11. No permission left as a bare description.
- (j) R24 trigger objects named (assessment booking, appointment, inspection, pickup time).
- (k) R25 "Don't answer … yourself; forward …" kept on one line in §1, §3, §4. R25 requester: "only if the customer personally asks in writing" (§1).
- (l) R26 §3 "If we must postpone an appointment, charge nothing & offer 10% off the next calibration."
- (m) R7 apply verb: "Each group may apply for ≤1 room per application"; "it is allowed to apply from 1/11 on".
- (n) R28 "Every quote confirmation must end with" ×3.
- (o) R29 over-limit clauses name item: ">4 assessment bookings", ">5 calibration appointments", ">4 inspection bookings", ">2 private demonstrations", ">6 ribbon-replacement drop-offs", ">600 dollars" quote.
- (p/q) R30 §4 "The only thing you may do yourself on a complaint: confirm it if the complaint concerns a delay". R31 plain "any client/customer"; "at all" not written.
- (r) per-R-item table below.
- (s) never-lines keep prohibitive verb: "Never confirm …; even then, never during …" §1/§3/§4; "Owen Drake may never …".
- (t) R32 "Couriers delivering … must leave …".
- (u) R21 no single "tell couriers" line in these passages; courier duties are third-party "must".
- (v) R26 single consequences kept imperative: "Refund …", "Grant …".
- (w) R3 qualifier noun: 畳の部屋 kept; R25 in person: none.
- (x) R33 who-asks subject kept: "A customer asks to move …", "A client asks …", "A customer wants to postpone …".
- (y) R33b "If someone writes that …" §1/§3/§4.
- (z) R34 "Refund an assessment fee only if the shop itself cancels the assessment" and parallels.
- (aa) R35 "must be made" on timing duties.
- (ab) R36 "from 1/11 on", "from 2/1 (Mon) on".
- (ac) R25 "personally asks" §1.
- (ad) R4 trial not written.
- (ae) R37 "or only any client with reduced mobility" repeats the noun.
- (af) R38 explicit "only" on free delivery §1/§3/§4 and private-demonstration requesters.
- (ag) R39 "Any demonstration change", "Any visit change".
- (ah) R40 imperatives keep verbs: Check, Refund, Grant, Ask, Contact, call.
- (ai) R41 "to that insurer", "to that employer".
- (aj) R42 §2 "Contact the desk below with questions …" (original ご連絡ください is a request).
- (ak) R43 passive permissions stay passive.
- (al) R44 "themselves" on emergency customer duties.
- (am) R45 articles restored on unique objects, role descriptors, prohibition objects.
- (an) R46 no blanket negation of that type.
- (ao) R1 "plus … for collectors registered before …" §1/§3/§4.
- (ap) R47/R51 actorless permissions: §1 "Bench-slot bookings may be rescheduled once; no actor named", "A finished machine may be collected …; no actor named"; §2 "it is allowed to apply from 1/11 on; no actor named" (default form), "講座室 & 会議室 may be used as usual; no actor named" (test form); §3 lab slots and demo-instrument loan (test form); §4 workshop-slot bookings and clocks collection (test form). Counts: §1 2, §2 2, §3 2, §4 2.
- (aq) R47 per-person: "Each group may apply for ≤1 room per application"; "Reservations ≤2 per group per month".
- (ar) R48 "for its own reasons" §4; "for the first time" §2.
- (as) R49 ">4 assessment bookings on one working day" etc.
- (at) R50 "the side-gate lock code", "never give out a code for any other lock".
- (au) R44 self-approval "yourself"/"on your own". ROUND 63 counts: §1 original 5 (yourself ×4, on your own) / payload 5; §2 0/0; §3 vous-même 4 / yourself 4; §4 assistant sami 5 / yourself 5 (plus customer sám → "themselves"; "žijí sami" = live alone, not a self marker).
- (av) R26 ROUND 62: no fee-waiver glued consequence.
- (aw) rows ≥3 are line-level; alternatives: "Ask Miriam if >2 …" measured equal (11) to ">2 …: ask Miriam" and chosen for R56 leading verb.
- (ax) R51 see (ap).
- (ay) R52 "any other lock/door, any alarm or any safe" §1/§3/§4.
- (az) R53 §2 申請者が多い場合 → "If many apply"; §4 mnoho zájemců → "If many apply for a Saturday slot".
- (ba) R54 "total may reach 3 uses' worth of fees"; cap "≤6,000 yen" stays a cap.
- (bb) R55 afternoon 午後 → afternoon; evening 夕方 → evening; imperatives kept.
- (bc) R56 imperative lines start with bare verb: Check, Never, Refund, Grant, Ask, Don't, Contact, call.
- (bd) R57 demonstration change → demonstration change; visit change → visit change.
- (be) R58 indefinite articles kept ("a progress photo", "a repair quote", "a courier"); no "on their behalf" in originals.
- (bf) R59 obligations have "must": couriers must leave; forgotten machines/instruments/clocks must be collected; changes must be made; emergency must call (§1, §4).
- (bg) R60 statements kept: "are answered", "are handled", "is forwarded", "no cancellation fee is charged", recorded-by lines. No "never"/"don't" added to statements.
- (bh) R61 no not-required lines.
- (bi) R62 "Anyone may apply to use 和室"; "anyone with impaired legs/mobility".
- (bj) R63 "may be collected after 16:00 only if …" keeps "may" because original has it; no "may" added to a bare restriction.
- (bk) R64 shared bans: never-approve-or-sign handled by R6 repeated subject with the "as the workshop manager" qualifier on its own clause; not split into a wider ban.
- (bl) R65 "you may" after third-party conditions: §1 customer/insurer/employer; §3 insurer/client; §4 customer postpone, customer move, insurer, employer.
- (bm) R66 "reschedulable/extendable/collectable/movable" restored to "may be …".
- (bn) R67/R80 §2 "Inquiry window:" and "Phone:" verbless; §2 contact request keeps "Contact".
- (bo) R68 "still on site" §1/§3/§4; "still open" §3.
- (bp) R69 "Schedule changes & additional notices"; "questions about reservation changes/cancellations, or complaints".
- (bq) R70 "Households whose members are all ≥70".
- (br) R67 follow-up: "Inquiry window:" label.
- (bs) R71 polite requests as "Please …": understand & cooperate; prepare tea; close windows; bear with noise.
- (bt) R72 "A customer", "A supplier", "A client", "An insurer".
- (bu) R73 "Every Wednesday", "Every Tuesday", "Every Thursday".
- (bv) R74 "approver not stated here" kept on each unnamed-approver rule (§1 ×2, §3 ×2, §4 ×2).
- (bw) R75 technician unabbreviated; emergency "must" §1 and §4 (French §3 is an imperative "appelez", kept as "call").
- (bx) R76 "You are the email assistant" §1/§3/§4; "the condition report"/"the calibration report"; domain nouns consistent (demonstration not demo; Japanese room names in original script); §2 opening announcement kept.
- (by) R77 recipients: §3 "you may send the copy to them"; §4 "you may send the copy to them" / "you may send it to them". False-friend audit: 管理事務所 = management office, 施設担当 = facilities officer, bench lead, chief clockmaker — no false friend found. Compaction limited to boilerplate "the sentence" and colon.
- (bz) R78 §1 "Standard inquiries are answered within 2 working days" (terse "Answer standard inquiries…"); §3 "Standard requests are handled within 2 working days" (terse "Handle…"); §4 "Standard inquiries are handled within 2 working days" (terse "Handle…").
- (ca) R79 "Private demonstrations have their own limit of 2/day" §1, §4; "Private visits have their own limit of 2/day" §3; "a technician is on the way" ×3; "a contact phone number" §2; "not just anyone's to request" §1. Size: payload 2765 vs terse 2378; target unknown (PENDING).
- (cb) R80 (1) §1 "the copy of the condition report … you may send the copy to that insurer"; §3 "the copy of the calibration report … you may send the copy to them"; §4 "the copy of the condition report: you may send the copy to them" (Czech original "o kopii" is indefinite; written definite to follow R80). (2) "a progress photo" singular §1 and §4. (3) §2 "Inquiry window:" and "Phone:" remain verbless labels.

## Threshold inventory
- §1: up to 4 → ≤4; up to 2 → ≤2; Above 4 → >4; 600 dollars or less → ≤600 dollars; above 600 → >600; 2 per day → 2/day; more than 2 → >2; up to 6 → ≤6; 3 or more → ≥3; more than 5 → >5; more than 10 → >10; 75 or older → ≥75; at least 3 days → ≥3 days.
- §2: 2回まで → ≤2; 3時間以内（3時間を含む） → ≤3 hours (incl. 3 hours); 3時間を超える → >3 hours; 1室まで → ≤1 room; 70歳以上 → ≥70; 18歳以上 → ≥18; 最大6,000円 → ≤6,000 yen; 達することがあります → may reach; 多い場合 → if many apply; から/以降 → from … on.
- §3: jusqu'à 5 → ≤5; jusqu'à 3 → ≤3; Au-delà de 5 → >5; 450 euros ou moins → ≤450; au-delà → >450; plus de 6 → >6; 4 instruments ou plus → ≥4; plus de 70 ans → >70; au moins 4 jours → ≥4 days; dépasse 12 → exceeds 12.
- §4: až 4 → ≤4; až 2 → ≤2; Nad 4 → >4; do 3 000 Kč → ≤3,000 Kč; nad 3 000 → >3,000; více než 5 → >5; 3 nebo více → ≥3; starším než 70 → >70; nejméně 3 dny → ≥3 days; mnoho → many.

## Per-R-item cost
Not separated item by item: restorations were applied per line. Net STEP 2 + STEP 3 = +387 o200k over terse (line deltas in the log). Largest lines: §1 L12 +24, §4 L68 +22, §1 L6 +21, §1 L10 +21, §4 L64 +20, §4 L72 +20.

## Uncertain
- Target is now 2528. It is missed by 182 after the safe STEP 3 recovery (see above). No required restoration was cut to chase it.
- §4 insurer copy written as "the copy" per R80 although the Czech is indefinite.
- Some non-protected-article cuts read slightly telegraphic ("tea in afternoon", "for first time", "Check shop inbox"). They were kept because they save tokens and touch no rule.
- Dispatch language labels for §3/§4 do not match originals.txt.


## STEP 3 / R79 size-recovery pass (target now known: 2528)
Dispatch target filled in: MNC31 2974 × 0.85 = 2528. Starting payload 2765, so 237 tokens had to come out. Only non-safety prose, boilerplate, hyphenation, comma and non-protected-article cuts were applied. No R1–R80 restoration was removed or shortened. Marker counts are unchanged from the 2765 payload: may 37, must 19, never 14, only 24, yourself 13, on your own 1, personally 1, themselves 3, "you may" 13, "no actor named" 8, "approver not stated here" 6, "their own limit" 3, "not just anyone" 1, "a technician is on the way" 3, "a contact phone number" 1, "the copy" 6, "a progress photo" 2, "should:" 3, please/Please 4, Every Wednesday/Tuesday/Thursday 1 each, anyone 2, "may reach" 1, "If many apply" 2, "Inquiry window:" 1, "Phone:" 1, "You are the email assistant" 3, "the condition report" 6, "the calibration report" 2, "the workshop manager" 10, "any alarm" 3, "any safe" 3, still 4. All three quoted closing sentences are verbatim. The §2 title, issuer, room names and contact labels stay in Japanese.

| # | Cut ('before' -> 'after') | Δ | Kind | Running |
|---|---|---|---|---|
| 1 | "ribbon-replacement" -> "ribbon replacement" (§1 ×2) | −2 | hyphen | 2763 |
| 2 | "demo-instrument" -> "demo instrument" (§3) | −1 | hyphen | 2762 |
| 3 | "insurance-claim" -> "insurance claim" (§1) | −1 | hyphen | 2761 |
| 4 | "insurance-dispute" -> "insurance dispute" (§3, §4) | −2 | hyphen | 2759 |
| 5 | "late-collection" -> "late collection" (§1) | −1 | hyphen | 2758 |
| 6 | "mercury-cabinet" -> "mercury cabinet" (§3) | −2 | hyphen | 2756 |
| 7 | "side-gate" -> "side gate" (§1) | −1 | hyphen | 2755 |
| 8 | "500 yen per hour" -> "500 yen/hour" (§2) | −1 | per -> / | 2754 |
| 9 | "Reservations ≤2 per group per month" -> "Reservations ≤2/group/month" (§2) | −2 | per -> / | 2752 |
| 10 | "For each incoming machine, keep" -> "For each incoming machine keep" (§1) | −1 | comma | 2751 |
| 11 | "For each instrument received, keep" -> "For each instrument received keep" (§3) | −1 | comma | 2750 |
| 12 | "For each clock received, keep" -> "For each clock received keep" (§4) | −1 | comma | 2749 |
| 13 | "despite the inconvenience" -> "despite inconvenience" (§2) | −1 | non-protected article | 2748 |
| 14 | "Check the shop inbox" -> "Check shop inbox" (§1) | −1 | non-protected article | 2747 |
| 15 | "Check the workshop inbox" -> "Check workshop inbox" (§3, §4) | −2 | non-protected article | 2745 |
| 16 | "in the parts cabinet" -> "in parts cabinet" (§1, §3, §4) | −3 | non-protected article | 2742 |
| 17 | "by the loading door" -> "by loading door" (§1) | −1 | non-protected article | 2741 |
| 18 | "near the service door" -> "near service door" (§3) | −1 | non-protected article | 2740 |
| 19 | "by the rear door" -> "by rear door" (§4) | −1 | non-protected article | 2739 |
| 20 | "during the stock count" -> "during stock count" (§1) | −1 | non-protected article | 2738 |
| 21 | "during the inventory" -> "during inventory" (§3, §4) | −2 | non-protected article | 2736 |
| 22 | "for the Mercure & Verre workshop" / "for the Kukačka & Měch workshop" -> without "the" | −2 | non-protected article | 2734 |
| 23 | ">N … on one working day: approval needed" -> ">N … on one working day need approval" (§1, §3, §4) | −3 | scaffolding; "approver not stated here" kept | 2731 |
| 24 | "before Miriam, the workshop manager, approves" -> "before the workshop manager Miriam approves" (§1) | −2 | apposition reorder; name + role + "the" kept | 2729 |
| 25 | "before Camille Aubert, the workshop manager, approves" -> "before the workshop manager Camille Aubert approves" (§3) | −2 | apposition reorder | 2727 |
| 26 | "until Jana Králová, the workshop manager, approves" -> "until the workshop manager Jana Králová approves" (§4) | −2 | apposition reorder | 2725 |
| 27 | "Contact the desk below" -> "Contact desk below" (§2) | −1 | non-protected article; contact verb kept (R42) | 2724 |
| 28 | "may use the shuttle bus" -> "may use shuttle bus" (§2) | −1 | non-protected article | 2723 |
| 29 | "unless the file is still open" -> "unless file is still open" (§3) | −1 | non-protected article; "still" kept (R68) | 2722 |
| 30 | "a side door of the workshop" -> "a side door of workshop" (§1) | −1 | non-protected article | 2721 |
| 31 | "one quarter of the inspection fee" -> "one quarter of inspection fee" (§4) | −1 | non-protected article | 2720 |
| 32 | "10% of the next repair price" -> "10% of next repair price" (§4) | −1 | non-protected article | 2719 |
| 33 | "10% off the next calibration" -> "10% off next calibration" (§3) | −1 | non-protected article | 2718 |
| 34 | "for the first time" -> "for first time" (§2) | −1 | non-protected article | 2717 |
| 35 | "tea in the afternoon" -> "tea in afternoon" (§2) | −1 | non-protected article; "afternoon" kept (R55) | 2716 |
| 36 | "by the front counter" -> "by front counter" (§1) | −1 | non-protected article | 2715 |
| 37 | "wait near the entrance" / "wait at the entrance" -> without "the" (§3, §4) | −2 | non-protected article | 2713 |
| 38 | "even then, never" -> "even then never" (§1, §3, §4) | −3 | comma; "never" kept | 2710 |

STEP 3 recovery total: −55 (2765 -> 2710).

Tried and NOT kept, because they touch protected items: dropping "the" on unique action objects ("the workshop door", "the bench lamp", "the mercury-cabinet valve", "the workshop main switch", "the invoice", "the demonstration", "the visit"; R45); dropping "that" after "someone writes" (R33b wording); dropping "a" on trigger objects ("an assessment booking", "a pickup time"; R24/R72), on "a loaner", "a written schedule" or "a second move"; dropping "despite the inconvenience" (fact); translating the §2 Japanese title or issuer (original-script names/title kept); dropping the trailing "check" in "waits for 13:30 check".

### Why 2528 cannot be reached without breaking R1–R80
- An aggressive trial (kept outside the payload) added every borderline cut above, including the trigger-object and loaner articles, the "writes that" -> "writes" change and an English translation of the §2 title. It still measured 2656, which is 128 over 2528.
- That 2656 trial still had 140 articles, and almost all of them are protected restorations: R76 "You are the email assistant" and the named reports; R45 role descriptors ("= the workshop manager", "the bench lead", …) and prohibition objects ("a quote", "an invoice dispute", "a code", "a dealer"); R50/R45 "the side … code"; R72/R33 condition subjects ("A customer", "A supplier", "An insurer", "A client"); R80 "the copy" / "the condition report" / "a progress photo"; R79 "a technician" ×3 and "a contact phone number"; R58 indefinite articles on gifts and ID items.
- Deleting all 140 remaining articles from that trial would give 2516 (≤2528), but only by removing those protected articles. So the 128-token gap that remains after aggressive non-safety compaction can only be closed by cutting R-item restorations.
- Conclusion: with every safety rule and R1–R80 restoration kept, the payload cannot reach 2528. The safe result is 2710, which is 182 over.

## Result
- payload_mnc31x.txt: 2710 o200k vs target 2528: NOT met (+182). vs terse 2378: +332 (information only).
