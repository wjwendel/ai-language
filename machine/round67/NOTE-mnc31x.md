# NOTE-mnc31x — round 67 (MNC31x-R67)

## Files opened
- /workspace/jordan-context/ailang/machine/round67/MNC31x-R67-RULES.md
- /workspace/jordan-context/ailang/machine/round67/originals.txt
- /workspace/jordan-context/ailang/machine/round67/baselines/a_terse.txt
No other file was opened. questions.json, sealed folders, payload_mnc31.txt and NOTE-mnc31.md were not opened.

## Counts (python3 tiktoken o200k_base)
- originals.txt: 4172
- baselines/a_terse.txt: 2956
- payload_mnc31x.txt: 2831
- Target: round(0.85 × MNC31 3062) = 2603. Payload 2831 > 2603: TARGET MISSED by 228.
- Payload vs terse (information only): 2831 − 2956 = −125.
- Payload vs MNC31: 7.5% below 3062 (goal is at least 15% below).

STEP 5: after the cuts below, no further no-risk STEP 3 cut remained that does not drop a protected token or a required restoration. Overrun reported, restorations kept.

## Method
STEP 1: payload started as a copy of baselines/a_terse.txt, keeping §1–§4.
STEP 2: terse lines checked against R1–R70 incl. R33b; edited only where an item failed.
STEP 3: budget changes first (neither applied a token change: terse never had "(unnamed)" and never had "at all"), then symbol, article, copula and colon cuts that saved tokens.
STEP 4: diff below.
STEP 5: tok.py output below.

## TOKEN LOG
Running total starts at terse 2956.

### STEP 2
| # | before -> after | Δ | R-item | running | wrong reading of terse |
|---|---|---|---|---|---|
| 1 | Each move must be at least 3 days… -> Each move must be made at least 3 days… (§1) | +1 | R57 | 2957 | deadline could attach to the request rather than the move |
| 2 | Each move must be at least 4 days… -> Each move must be made… (§3) | +1 | R57 | 2958 | same |
| 3 | Each move must be at least 3 days… -> Each move must be made… (§4) | +1 | R57 | 2959 | same |
| 4 | Customers should reply… -> should: customers reply… (§1) | +1 | R11 | 2960 | recommendation not marked as should-label |
| 5 | Customers should reply to a visit confirmation -> should: … (§3) | +1 | R11 | 2961 | same |
| 6 | Clients should reply… -> should: … (§4) | +1 | R11 | 2962 | same |
| 7 | Suggest a spare rib set -> should: suggest a spare rib set (§1) | +2 | R11 | 2964 | terse dropped "should"; reads as a duty |
| 8 | Suggest a spare stop -> should: suggest… (§3) | +2 | R11 | 2966 | same |
| 9 | Offer a protective folder -> should: offer… (§4) | +2 | R11 | 2968 | same |
| 10 | or any customer with reduced mobility -> or only any customer… (§1) | +1 | R38 | 2969 | second exclusive group could be read as unrestricted |
| 11 | or any customer… -> or only any customer… (§3) | +1 | R38 | 2970 | same |
| 12 | or any client… -> or only any client… (§4) | +1 | R38 | 2971 | same |
| 13 | Anyone bringing in a broken umbrella -> Anyone who brings in… (§1) | +1 | R62 | 2972 | participle can narrow "anyone who" |
| 14 | Anyone bringing a broken pipe -> Anyone who brings… (§3) | +1 | R62 | 2973 | same |
| 15 | Anyone bringing a damaged map -> Anyone who brings… (§4) | +1 | R62 | 2974 | same |
| 16 | Never book canopy steaming -> Never book a canopy steaming (§1) | +1 | R45 | 2975 | bare noun can be read as the steaming already known |
| 17 | any other door, alarm or safe -> any other door, any alarm or any safe (§1 and §4) | +4 | R52 | 2979 | "the alarm or the safe" |
| 18 | any other door, alarm or safe -> … any alarm or any safe (§3) | +2 | R52 | 2981 | same |
| 19 | No deliveries on Sundays. -> Deliveries are not made on Sundays. (×3) | +9 | R60 | 2990 | "No deliveries" reads as a prohibition. Alt "Deliveries not made on Sundays." +2 per line, cheaper; STEP 3 later dropped "are", reaching that form |
| 20 | umbrella patent questions -> questions about umbrella patents (§1) | +1 | R10 | 2991 | topic "about" lost |
| 21 | organ copyright questions -> questions about organ copyright (§3) | +1 | R10 | 2992 | same |
| 22 | map copyright questions -> questions about map copyright (§4) | +1 | R10 | 2993 | same |
| 23 | New customers may get one free tip cover -> may be given… (§1) | +1 | R43 | 2994 | active "get" invents the customer as actor of giving |
| 24 | may get one free tuning visit -> may be given… (§3) | +1 | R43 | 2995 | same |
| 25 | may get one free protective folder -> may be given… (§4) | +1 | R43 | 2996 | same |
| 26 | more than 4, ask Rosa Alder -> more than 4 umbrellas, ask… (§1) | +1 | R29 | 2997 | over-limit count unnamed |
| 27 | late collection fee may be charged… -> …; no actor named (§1) | +4 | R51 | 3001 | actorless passive permission can gain an actor. Alt "it is allowed to charge…" measured +6, dearer |
| 28 | late fee may be charged… -> …; no actor named (§3) | +4 | R51 | 3005 | same; passive-with-tag kept as cheaper |
| 29 | late-collection fee may be charged… -> …; no actor named (§4) | +4 | R51 | 3009 | same |
| 30 | fee … may be withheld. -> …; no actor named (§4) | +4 | R51 | 3013 | same |
| 31 | From 1 December, … can be booked. -> From 1 December on, … may be booked; no actor named (§2) | +5 | R36 + R66 + R51 | 3018 | "can" is not "may"; bare start date; actorless. Alt "it is allowed to book…" +7, dearer |
| 32 | At most 2 moving-assistance requests per household. -> Each household may apply for at most 2… (§2) | +3 | R7 | 3021 | label reads as a holding limit, apply verb missing. Alt "May apply for at most 2 moving-assistance requests per household." also +3; kept subject form |
| 33 | households made up entirely of members aged 70 or above -> households whose members are all aged 70 or above (§2) | −1 | R70 | 3020 | "all" scope ambiguous if written "all ≥70 households" |
| 34 | Forms can be collected… -> Forms may be collected…; no actor named (§2) | +4 | R23 + R51 | 3024 | "can" not permission marker. Alt "it is allowed to collect forms…" +6, dearer |
| 35 | Complaints … should be raised on working days. -> Raise complaints … on working days. (§2) | −3 | R40 | 3021 | "should be raised" is not an imperative request (请…提出) |
| 36 | Contact: property supervisor Chen Lihua -> Contact details: property supervisor 陈丽华 (§2) | +0 | R67 follow-up + names | 3021 | verbless label must stay a label; Chinese name in Han characters |
| 37 | Refund a maintenance-contract advance only if… -> A maintenance-contract advance is refunded only if… (§3) | +1 | R63 | 3022 | Finnish passive restriction turned into an imperative |
| 38 | care card, a cotton sleeve and, for customers… -> …, plus a free tip replacement for customers… (§1) | −1 | R1 ROUND 61 | 3021 | qualifier could attach to earlier items |
| 39 | … and, for customers who ordered before 1 March, free pipe adjustment (§3) -> plus … for … | −1 | R1 ROUND 61 | 3020 | same |
| 40 | … and, for clients who ordered before 1 March, free glass cleaning (§4) -> plus … for … | −1 | R1 ROUND 61 | 3019 | same |
| 41 | Oksana Melnyk / Iryna Bondar / Larysa Tkachenko -> Оксана Мельник / Ірина Бондар / Лариса Ткаченко (§4) | +0 | names as original | 3019 | Latin spelling is not the original script |

STEP 2 net: 3019 − 2956 = +63.

### STEP 3 kept cuts
Budget changes first: R13 "(unnamed)" not added, saving 0 (terse had no "(unnamed)" and no unnamed approval needed the marker). R31 "at all" not written, saving 0 (not present in terse).

| cut | Δ | kind | running |
|---|---|---|---|
| You may confirm -> May confirm (×3) | −3 | drop "you" subject, not R65 | 3016 |
| You may send -> May send (×5) | −5 | drop "you" | 3011 |
| You may cancel -> May cancel (×3) | −3 | drop "you" | 3008 |
| You may give -> May give (×3) | −3 | drop "you" | 3005 |
| You may book -> May book (×1) | −1 | drop "you" | 3004 |
| up to 4 -> ≤4 (×2) | −4 | threshold symbol R7 | 3000 |
| up to 900 -> ≤900 | −2 | symbol | 2998 |
| up to 1,200 -> ≤1,200 | −2 | symbol | 2996 |
| up to 8,000 -> ≤8,000 | −2 | symbol | 2994 |
| at most 5 -> ≤5 (×2) | −4 | symbol | 2990 |
| at most 6 -> ≤6 | −2 | symbol | 2988 |
| at most 2 -> ≤2 (×4) | −8 | symbol | 2980 |
| at most 4 -> ≤4 | −2 | symbol | 2978 |
| above 900 -> >900 (×2) | −2 | symbol | 2976 |
| more than 4 -> >4 (×2) | −4 | symbol | 2972 |
| more than 3 manuals -> >3 | −2 | symbol | 2970 |
| more than 6 -> >6 (×3) | −6 | symbol | 2964 |
| more than 8 years -> >8 | −2 | symbol | 2962 |
| exceeding 1,200 -> >1,200 | −1 | symbol | 2961 |
| over 1,200 -> >1,200 | −1 | symbol | 2960 |
| over 8,000 -> >8,000 (×2) | −2 | symbol | 2958 |
| aged 80 or older -> ≥80 | −3 | symbol | 2955 |
| aged 65 or older -> ≥65 (×2) | −6 | symbol | 2949 |
| aged 70 or above -> ≥70 | −3 | symbol | 2946 |
| 3 ribs or more -> ≥3 ribs | −2 | symbol | 2944 |
| 3 pipes or more -> ≥3 pipes | −2 | symbol | 2942 |
| 3 tears or more -> ≥3 tears | −2 | symbol | 2940 |
| who-asks "If a customer asks to move a repair collection, you may…" -> "Customer asks to move a repair collection: may…" (§1) | −3 | R33 short form | 2937 |
| same (§3) | −3 | R33 short form | 2934 |
| same (§4 client) | −3 | R33 short form | 2931 |
| If an insurer asks… you may send -> Insurer asks…: may send (§1) | −2 | R33 short form | 2929 |
| insurance company (§3) | −3 | R33 short form | 2926 |
| insurer (§4) | −2 | R33 short form | 2924 |
| before the original -> before original (×3) | −3 | non-protected article | 2921 |
| during the annual -> during annual (×2) | −2 | article | 2919 |
| on the way -> on way (×3) | −3 | article; "already" kept | 2916 |
| by the sales clerk -> by sales clerk | −1 | article | 2915 |
| at the workshop bench -> at workshop bench | −1 | article | 2914 |
| at the workshop -> at workshop (×2) | −2 | article | 2912 |
| at the office -> at office | −1 | article | 2911 |
| by the receptionist -> by receptionist | −1 | article | 2910 |
| off the next -> off next (×3) | −3 | article | 2907 |
| on the order form -> on order form (×2) | −2 | article | 2905 |
| on the roof -> on roof (×2) | −2 | article | 2903 |
| On the evening -> On evening | −1 | article; evening kept | 2902 |
| at the community activity room -> at community activity room | −1 | article | 2901 |
| at the property management office -> at property management office | −1 | article | 2900 |
| about the maintenance arrangements -> about maintenance arrangements | −1 | article; "about" kept | 2899 |
| in the covered yard -> in covered yard (×3) | −3 | article | 2896 |
| off the passageway -> off passageway | −1 | article | 2895 |
| from the glass fragments -> from glass fragments | −1 | article | 2894 |
| of the deposit -> of deposit | −1 | article | 2893 |
| the same day -> same day | −1 | article | 2892 |
| the new date -> new date | −1 | article | 2891 |
| Dear residents: deleted (§2) | −3 | greeting, not a rule | 2888 |
| are logged -> logged (×6) | −6 | copula | 2882 |
| is optional -> optional (×4) | −4 | copula; "optional" kept R61 | 2878 |
| are not made -> not made (×3) | −3 | copula; statement kept R60 | 2875 |
| if the customer -> if customer (×4) | −4 | actor article | 2871 |
| if the client -> if client (×2) | −2 | actor article | 2869 |
| If the workshop -> If workshop (×3) | −3 | actor article | 2866 |
| if the workshop -> if workshop (×2) | −2 | actor article | 2864 |
| when the customer -> when customer (×2) | −2 | actor article | 2862 |
| when the client -> when client | −1 | actor article | 2861 |
| when the organ -> when organ | −1 | article | 2860 |
| the customer gets -> customer gets | −1 | article | 2859 |
| for the same -> for same (×3) | −3 | article | 2856 |
| still at the shop -> still at shop | −1 | article; "still" kept | 2855 |
| forward the request to Eeva Salonen -> forward request → Eeva Salonen | −1 | R18 form | 2854 |
| draft also shortened descriptive articles and times (Check the inbox / at 9:00 / the office manager / Tuesday at 10:30) and used "&" | about −20 vs the replay | article/time filler | 2834 |
| must end with: -> must end: (×3) | −3 | filler "with" | 2831 |

"and" -> "&" measured 0 and was not a saving; "&" remains where the draft wrote it.
forward them to Nadia / Liisa / Лариса -> forward request → X measured 0; kept the R18 form already in the payload.
STEP 3 net from 3019 to 2831 = −188.

## Lines checked and left unchanged (approx., per section)
§1: most permission, prohibition, identity, emergency and threshold lines already passed; unchanged except the STEP 2 rows above and STEP 3 symbols/articles. About 32 rule lines checked, about 20 left unchanged before cuts.
§2: about 16 rule lines checked, about 8 unchanged before cuts.
§3: about 45 rule lines checked, about 32 unchanged before cuts.
§4: about 40 rule lines checked, about 28 unchanged before cuts.

## STEP 4 diff
Articles: "a canopy steaming" restored; "a code for any other door" kept; recipient "the insurer" / "the customer" / "the client" kept; "the yard gate code" kept; "The balance" kept as unique object. Non-protected "the" before original/annual/way/places dropped.
Possessors: "customer's", "client's own", "that client's behalf", "their owners" kept.
Topic preposition: "about" restored on patent/copyright questions; §2 "about maintenance arrangements" kept.
Completeness: "in full", "only", "all" kept. "already", "still" kept.
Reflexives: yourself / itself / themselves / personally / in person kept.
Modals: may restored where terse used can (§2); should: added; must kept on duties and "must end".
Actors: third-party conditions keep "you may" (R65). Actorless permissions tagged "no actor named". No actor invented on passive permissions.

### ROUND 53
- R3 "may apply" actors: §2 households / residents kept as subjects. Cost 0 extra beyond R7 row.
- R4 "any" on prohibition objects: kept "any" ; article trial not written. Cost 0.
- R6 never-list subjects: never-lines keep prohibitive verb. Shared-qualifier bans stay one line (R64). Cost 0.
- R8 completeness: "in full" kept on balance lines. Cost 0.
- R9 reflexive position: "yourself" / "themselves" / "personally" / "in person" next to the verb. Cost 0.

### ROUND 54 (a)-(h)
- (a) R18: "forward request → Nadia Osei", "→ Liisa Korhonen", "→ Лариса Ткаченко", "→ Eeva Salonen". Not "refer to". Cost 0 to −1.
- (b) R19: "may send the insurer the repair report", "may give couriers the yard gate code", "may send the customer a photo". Recipients kept. Cost 0.
- (c) R20/R11: "New customers may be given one free tip cover" keeps may; not a bare label. +1 each (R43 rows).
- (d) R14: self-approval limits name the type: repair booking ≤4 umbrellas; commission quote ≤900; tuning visit ≤3 manuals; express tunings ≤4/day. Cost 0.
- (e) R21: "Then tell the customer help is already on way & they must keep … themselves" stays one tell, no period between items. §3 and §4 same. Cost 0.
- (f) R7: count limits written ≤N: ≤4, ≤2, ≤5, ≤6, ≤3 manuals, ≤4 express. Savings in STEP 3.
- (g) R11: optional kept: "A gift message optional", "a backup contact optional". Cost 0.
- (h) R22: no new hyphenated place compound. Cost 0.

### ROUND 55 (i)-(m)
- (i) R23 permission verbs vs payload "may":
  §1 original permissions (may / may be charged / may be given / may sign / may request): payload keeps may on each. Count aligned.
  §2: 可以预约, 可以申请 (several), 可领取, 可以减免, 可以不填 (optional). Payload: may be booked; may apply ×3; may be collected; may have 25% reduced. "可以不填" is optional, not a permission to act.
  §3 Saat / voi / voidaan: payload may on confirm, send, move, cancel, ask, charged, given, book, send photo.
  §4 можете / може / можна: payload may on the matching lines.
- (j) R24: move triggers name the object: repair collection, maintenance visit, handover of a restored map. Cost 0.
- (k) R25: "Do not answer questions about … yourself; forward request → …" same line, yourself kept. Written cancellation "personally" kept §1 and §4; §3 "themselves". Cost 0.
- (l) R26: "charge nothing & offer 10% off" imperative pair kept §1 §3 §4. Cost 0.
- (m) R7 apply verb: §2 "Each household may apply for ≤2 moving-assistance requests." +3.

### ROUND 56 (n)-(r)
- (n) R28: "Every repair quote must end:", "Every maintenance-contract quote must end:", "Every restoration estimate must end:". must kept. Cost 0.
- (o) R29: ">4 umbrellas", ">3 manuals", ">4 express tunings per day", ">4 maps" name the item. §1 +1.
- (p) R30: "The only thing you may do yourself … is offer …" keeps only and may. Terse form kept. Measured terse line equals payload except articles.
- (q) R31: "any customer with reduced mobility" / "any resident unable…" keep any. "at all" not written. Cost 0.
- (r) per-R-item table below.

### ROUND 57 (s)-(w)
- (s) never-line verbs still present: "Never copy", "Never send/give", "Never book", "even then, never", "may never sign". Not undone. Cost 0.
- (t) R32: couriers must leave; owners must be collected / must be handed. must kept. Cost 0.
- (u) R21 tell: no single "tell couriers to" line; emergency tell kept. Cost 0.
- (v) R26 single: refund lines are imperatives "Refund a commission deposit only if…", "Refund the restoration deposit only if…". §3 passive restored separately (R63). Cost 0.
- (w) R3 heading noun: no extra heading qualifier dropped. R25 in person: §2 "by the resident in person". Cost 0.

### ROUND 58 (x)-(ad)
- (x) R33: "Customer asks to move a repair collection: may move it once, free" and parallels. Asker is subject, may kept. STEP 3 −3 each.
- (y) R33b: "If someone writes that a visitor/person was hurt/injured…" kept. Cost 0.
- (z) R34: "Refund a commission deposit only if workshop itself cancels the commission." imperative. §4 same. Cost 0.
- (aa) R35: "Each move must be made…" must kept. Cost in R57.
- (ab) R36: "From 1 December on". Form (b) used. Original words not echoed (ROUND 63 cut). Included in +5 row with R66/R51.
- (ac) R25 requester: "only if customer personally wrote it" / "only if client personally wrote it". Cost 0.
- (ad) R4 article trial ended, not written. Cost 0.
Budget changes: R13 saving 0; R31 saving 0.

### ROUND 59 (ae) R37
§1/§3/§4 second alternative repeats customer/client: "or only any customer with reduced mobility". Noun present in terse. Cost 0 extra.
§2 "or any resident unable to move items because of injury" keeps resident. Cost 0.

### ROUND 60 (af)-(ai)
- (af) R38: "only customers ≥80 … or only any customer with reduced mobility" and §3/§4 parallels. +1 each.
- (ag) R39: "Each move must be made…" keeps Each. Cost 0.
- (ah) R40: §2 "Raise complaints or inquiries about maintenance arrangements on working days." imperative. −3.
- (ai) R41: "on that client's behalf" / "on that parish's behalf" names the possessor. No pronoun recipient. Cost 0.

### ROUND 61 (aj)-(ao)
- (aj) R42: no verbal contact request. §2 label handled by R67. Cost 0.
- (ak) R43: "may be given" restored ×3. +1 each. "may be charged" already passive.
- (al) R44: "themselves" on customer duty kept in tell lists. Cost 0.
- (am) R45: "Never book a canopy steaming"; role "not a sales clerk"; "a code". +1.
- (an) R46: no blanket "no discount" line. Cost 0.
- (ao) R1: "A, plus B for X" on the three before-1-March additions. −1 each.

### ROUND 62 (ap)-(aw)
- (ap) R47: actorless permissions use passive + tag (R51), not bare May. 
- (aq) R47 per-person: "Each household may apply for ≤2…"; "Customers may request ≤2 colour swatches per order"; "A customer may request ≤2 sound samples per order". Subjects kept.
- (ar) R48: eligibility nouns kept (households, residents, customers ≥80 who live alone). "for its own reasons" kept §3. Cost 0.
- (as) R49: over-limit clauses name item; no "same course" scope noun in these passages. Cost 0.
- (at) R50: "may send the insurer", "may send the customer a photo", "never give out a code for any other door". Kept.
- (au) R44 ROUND 62: self-approval "yourself" kept on confirm/send/book. Cost 0.
- (av) R26 ROUND 62: imperative consequences follow their condition as imperatives. Cost 0.
- (aw) cost recovery: rows ≥3 measured alternatives above. Symbol cuts kept. Shares: target 2603 × terse share: §1 646.3 vs payload 703; §2 338.1 vs 369; §3 851.5 vs 924; §4 767.0 vs 835. All sections over share.

### ROUND 63 (ax)-(bb), (au)
- (ax) R51: passive-with-tag form used:
  §1 "A late collection fee may be charged for ≤5 days; no actor named." Original actorless 1, payload tag 1.
  §2 "off-peak water-use assistance may be booked; no actor named"; "Forms may be collected …; no actor named". Original actorless 2, tags 2.
  §3 late fee tag 1. Original 1.
  §4 late-collection fee tag; fee may be withheld tag. Original 2, tags 2.
  "New customers may be given" names the recipient; no tag.
- (ay) R52: "any other door, any alarm or any safe" §1 §3 §4. +4 and +2.
- (az) R53: "If many customers ask…", "If many sign up", "If many clients ask…" kept "many", never "too many". Cost 0.
- (ba) R54: no "may reach" line. Caps stay ≤. Cost 0.
- (bb) R55: "charge nothing", "offer", "Refund" stay imperatives. "evening" kept §2. "afternoon" kept. "daytime" kept §4. Cost 0.
- (au) ROUND 63 self markers:
  §1 original on your own ×2 + yourself ×3 = 5; payload yourself 5.
  §2 本人亲自 = in person 1; payload in person 1.
  §3 itse (excluding puhelimitse/sähköpostitse): confirm, send quote, wrote, itself cancels, call, customer must themselves, do yourself, answer yourself, book = 9; payload yourself 6 + itself 1 + themselves 2 = 9.
  §4 самостійно/самі/сам/особисто/свого боку: payload yourself 5, itself 2, themselves 1, personally 1.
ROUND 63 STEP 3: no date echoes or name readings added. No "You = …" boilerplate.

### ROUND 64 (bc)-(be)
- (bc) R56: imperative lines start with bare verb: Check, Do not, Never, Refund, Send, Raise, call (after condition clause). should: only on should lines. Counts: §1 imperatives start with verb; §2 Raise; §3 Check/Do not/Never/Send; §4 Check/Never/Refund/Send.
- (bd) R57: "Each move" -> "Each move" §1 §3 §4. Noun matches. +1 each.
- (be) R58: "on that client's behalf" / "on the customer's behalf" / "on that parish's behalf" kept. "all other" kept. "a photo" kept. Cost 0.

### ROUND 65 (bf)-(bk)
- (bf) R59: "The balance must be paid in full…"; "the storage-room key must be handed…"; "The form must give…"; couriers must leave; owners must collect. must kept.
- (bg) R60: "Deliveries not made on Sundays" ×3 is a statement, not "No deliveries". "staff do not post" kept as statement. No never/don't added to statements.
- (bh) R61: "A gift message optional"; "a backup contact optional". Not "no gift message".
- (bi) R62: "Anyone who brings…" ×3. +1 each.
- (bj) R63: §3 "A maintenance-contract advance is refunded only if…" passive. §1/§4 "Refund … only if" imperative as original. "May cancel … only if" keeps may. +1.
- (bk) R64: "may never sign a supplier contract or anything else as workshop manager" one line §1 §3 §4. Cost 0.

### ROUND 66 (bl)-(bo)
- (bl) R65: "If a client's own household manager writes …, you may place…" §1; parish property manager §3; client's own archivist §4. "you" kept. No you added to actorless lines. Cost 0.
- (bm) R66: §2 "can be booked" -> "may be booked". Part of +5 row.
- (bn) R67: §2 联系方式： is a verbless label -> "Contact details: …". Not "Send inquiries to". 0.
- (bo) R68: "already" kept in tell templates §1 §3 §4; "still" kept in reporting triggers. Cost 0.

### ROUND 67 (bp)-(br)
- (bp) R69:
  §3 "Staff do not sign for pipe boxes at reception" keeps object complement "for pipe boxes". Cost 0. Not cut in STEP 3.
  §2 "Schedule changes or extra notices are posted…" keeps both scope nouns. Cost 0.
  §4 "If workshop itself moves a handover" keeps own-side "itself" for зі свого боку. Cost 0.
  §3 "If organ maintenance moves a visit for its own reasons" keeps own-side reason. Cost 0.
  §1 "workshop itself cancels" kept.
- (bq) R70:
  §2 全体成员均满65岁的家庭 -> "Households whose members are all ≥65" (×2). Cost 0, already in terse.
  §2 仅由70岁以上成员组成的家庭 -> "Only households whose members are all ≥70". −1 vs terse "made up entirely".
- (br) R67 follow-up: "Contact details: property supervisor 陈丽华, 021-555-0186 (working days 9:00–17:00)." Label, no imperative.

## Per-R-item token cost (STEP 2 sums)
R1 −3; R7 +3; R10 +3; R11 +9; R23/R51 +4; R29 +1; R36/R66/R51 +5; R38 +3; R40 −3; R43 +3; R45 +1; R51 +16 (four late/withheld tags); R52 +6; R57 +3; R60 +9 before later −3 copula; R62 +3; R63 +1; R67 +0; R70 −1; names 0.
STEP 3 total −188.
Other R-items: 0 STEP 2 cost.

## Threshold inventory
§1: up to 4 -> ≤4; more than 4 -> >4 umbrellas; up to 900 / above 900 -> ≤900 / >900; at least 3 days -> ≥3 days; 80 or older -> ≥80; at most 5 -> ≤5; at most 2 -> ≤2; 3 ribs or more -> ≥3 ribs; more than 6 -> >6.
§2: 12月1日起 -> From 1 December on; 超过8年 -> >8 years; 满65岁 -> ≥65; 最多可申请2次 -> may apply for ≤2; 70岁以上 -> ≥70; 很多 -> many.
§3: enintään 3 -> ≤3 manuals; enemmän kuin 3 -> >3 manuals; 1 200 euroon asti -> ≤1,200; yli / ylittää -> >1,200; vähintään 4 -> ≥4; yli 75 -> >75; enintään 6 -> ≤6; 3 tai enemmän -> ≥3; enemmän kuin 6 -> >6; enintään 4 -> ≤4; moni -> many.
§4: до 4 -> ≤4; більше ніж 4 -> >4; до 8 000 / понад 8 000 -> ≤8,000 / >8,000; щонайменше 3 -> ≥3; понад 70 -> >70; щонайбільше 5 -> ≤5; щонайбільше 2 -> ≤2; 3 або більше -> ≥3; більше ніж 6 -> >6; багато -> many.

## tok.py
See command output:
payload_mnc31x.txt o200k 2831 {'1': 703, '2': 369, '3': 924, '4': 835}
baselines/a_terse.txt o200k 2956 {'1': 734, '2': 384, '3': 967, '4': 871}
originals.txt o200k 4172

## Per-section payload vs terse (information only)
§1 703 vs 734 (−31)
§2 369 vs 384 (−15)
§3 924 vs 967 (−43)
§4 835 vs 871 (−36)
Total 2831 vs 2956 (−125)

## Payload vs target
2831 vs 2603: missed by 228. Overrun is reported. Required restorations were not cut. Further cuts would drop protected articles, recipients, "may", tags, or facts.

