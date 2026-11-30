# NOTE — MNC28x-R54 encoder, round54 (2026-11-30 CT)

## Files opened
- RULES: /workspace/jordan-context/ailang/machine/round54/MNC28x-R54-RULES.md
- ORIGINAL: /workspace/jordan-context/ailang/machine/round54/originals.txt
- TERSE: /workspace/jordan-context/ailang/machine/round54/baselines/a_terse.txt
- Also touched (disclosure): an `ls` of the round54 folder (names only, no other file opened) and a `cat` of tools2/tok.py to check what it prints before running it as STEP 5 requires. No questions.json, *_sealed, other-round or other-folder rule files opened.
- Working script (scratch, not part of the payload): /workspace/r54x_work/encode.py (+ log.json)

## o200k counts (python3 tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3680 |
| baselines/a_terse.txt | 2204 |
| payload_mnc28x.txt | **2233** (+29 vs terse) |
| TARGET = 2204 + round(0.01 × 3680) = 2204 + 37 | 2241 |
| Target met? | **YES** (2233 ≤ 2241, 8 under). Goal "below terse" NOT met (+29). |

## Method summary
STEP 1 copied terse. STEP 2: 70 R-list edits made one by one (+89 tokens, 2204 → 2293). STEP 3: 26 cuts kept in total (−40), rejected cuts listed below. STEP 5 first count 2266 (over target by 25) → per STEP 5, undid 12 STEP 2 edits that no R-item actually needed (careful reader of the terse line could not act wrongly: articles-only R13 identity lines, emphatic R9 "itself", R6 on a non-never-list, R5-only "the" on gate/code/door), then more no-risk STEP 3 cuts, then re-shortened 5 STEP 2 edits to their shortest correct form (shortest-edit rule). STEP 4 diff then found one more R10 mismatch (fixed, 0 tokens). Final 2233.
Note: the table below is the final replay of the script in order (STEP 2 rows already in their final shortest form; STEP 3 rows; STEP 5 undo rows; STEP 4 fix), so running totals are the replayed ones.

## TOKEN LOG (in order; S2 = STEP 2 R-list edit, S3 = STEP 3 kept cut, S5 = STEP 5 undo of an unneeded STEP 2 edit, S4 = STEP 4 fix)
| # | step | 'before' -> 'after' | ±N | R-item / cut kind | how a reader of the terse line could act wrongly (S2/S4) or undo reason | running total |
|---|---|---|---|---|---|---|
| 1 | S2 | 'over $60 needs approval before you confirm' -> 'over $60 needs approval (unnamed) before you confirm' | +4 | R13 | could assume Wilma (sibling approver) approves reel servicing | 2208 |
| 2 | S2 | 'Wilma is workshop manager, not owner. Owner is Desmond Pryce.' -> 'Wilma is the workshop manager, not the owner; the owner is Desmond Pryce.' | +3 | R13 | role articles dropped from identity line | 2211 |
| 3 | S2 | 'Otis Fenn is a repair technician, not manager.' -> 'Otis Fenn is a repair technician, not the workshop manager.' | +2 | R13 | 'not manager' could leave Otis as some other manager; role noun inexact | 2213 |
| 4 | S2 | 'He may never approve quotes, issue refunds or sign as workshop manager.' -> 'Otis may never approve quotes; Otis may never issue refunds; Otis may never sign anything as the workshop manager.' | +11 | R6 | one subject+three verbs; 'sign as manager' drops 'anything'; decoder can move actor/narrow tail | 2224 |
| 5 | S2 | 'on refund messages' -> 'on any message about refunds' | +2 | R10/R4 | 'refund messages' narrower than any message about refunds; could cc Lyle on a message that merely mentions refunds | 2226 |
| 6 | S2 | 'Refund on unused tackle within' -> 'Customer asks refund on unused tackle within' | +2 | R3 | trigger lost its actor (customer asks); could refund proactively | 2228 |
| 7 | S2 | 'Junior (under 16) pays half price; senior (65+) pays $12.' -> 'Pond tickets: junior (<16) pays half price; senior (≥65) pays $12.' | +2 | R17/R7 | junior/senior definition scope (pond tickets) lost -> could apply to coaching; 65+ not an inclusivity symbol | 2230 |
| 8 | S2 | 'for 8+ anglers' -> 'for ≥8 anglers' | -1 | R7 | '8+' not a fixed inclusivity symbol | 2229 |
| 9 | S2 | 'Rain check requested: may issue.' -> 'Customer asks rain check: may issue.' | +1 | R3 | passive trigger, no asker | 2230 |
| 10 | S2 | '$15 late fee, waivable once per customer.' -> '$15 late fee; may waive ≤1×/customer.' | +2 | R7/R20/R2 | bare count 'once'; 'waivable' adjective could read as entitlement | 2232 |
| 11 | S2 | 'May give car-park gate code.' -> 'May give anglers the car-park gate code.' | +2 | R19/R5 | recipient (anglers) dropped; could give code to anyone | 2234 |
| 12 | S2 | 'lower car-park bays' -> 'lower car park bays' | -1 | R22 | introduced hyphenated place compound (original 'lower car park') | 2233 |
| 13 | S2 | 'club members 70+ or' -> 'club members ≥70 or' | -1 | R7 | '70+' not a fixed inclusivity symbol | 2232 |
| 14 | S2 | 'Fish-stocking requests: forward yourself to Gareth Moss, pond warden.' -> 'Forward any request about the pond's fish stocking yourself → Gareth Moss, pond warden.' | +3 | R18/R10/R4 | 'requests' narrower than 'any request about'; 'forward to' routing form | 2235 |
| 15 | S2 | 'Angler fallen in pond or badly hurt on site:' -> 'Someone writes angler fell in pond or badly hurt on site:' | +2 | R3 | trigger lost who reports | 2237 |
| 16 | S2 | 'Then tell customer: warden on way; keep injured person warm; wait at north jetty gate.' -> 'Then tell customer: warden on way, and they must keep injured person warm and wait at the north jetty gate.' | +4 | R3/R21/R5 | customer actions read as assistant's or as separate items; 'must' lost | 2241 |
| 17 | S2 | 'Every repair reply ends:' -> 'Every repair reply must end:' | +1 | R11 | required rule lost 'must' | 2242 |
| 18 | S2 | 'Rod repair: you approve up to $120' -> 'Rod repair: you approve ≤$120' | -1 | R7 | threshold not as symbol | 2241 |
| 19 | S2 | 'Reel servicing: you approve up to $60' -> 'Reel servicing: you approve ≤$60' | -1 | R7 | threshold not as symbol | 2240 |
| 20 | S2 | 'you refund up to $40' -> 'you refund ≤$40' | -1 | R7 | threshold not as symbol | 2239 |
| 21 | S2 | 'insect-screen and windproof-vinyl repair' -> 'insect screen and windproof vinyl repair' | -2 | R22 | introduced hyphenated object compounds | 2237 |
| 22 | S2 | 'Any age may apply.' -> 'Any-age households may apply.' | +1 | R3 | may-apply line had no actor | 2238 |
| 23 | S2 | 'Screen replacement: max 3 windows/household;' -> 'Screen replacement: may apply for ≤3 windows/household;' | +2 | R7/R14 | count limit 'max 3' bare; application limit could read as holding limit | 2240 |
| 24 | S2 | '1st-floor units' -> '1F units' | -1 | R22 | introduced hyphenated place compound | 2239 |
| 25 | S2 | 'residents 70+,' -> 'residents ≥70,' | +0 | R7 | '70+' not inclusivity symbol | 2239 |
| 26 | S2 | 'One application per household.' -> '≤1 application/household.' | +2 | R7 | bare count limit | 2241 |
| 27 | S2 | 'Over 60 households: public lottery' -> '>60 households apply: public lottery' | +0 | R7/R3 | 'over 60 households' had no applying actor/symbol | 2241 |
| 28 | S2 | 'in full by Dec 23 get scheduled' -> 'in full by Dec 23까지 get scheduled' | +1 | R7 | N일까지 date: inclusivity kept with original word | 2242 |
| 29 | S2 | 'First 30 applicant households may get 1 screen-cleaning brush each.' -> 'First 30 applicant households may be given 1 screen cleaning brush each.' | +0 | R20/R11/R22 | 'may get' reads as entitlement; hyphen object compound | 2242 |
| 30 | S2 | 'Han Do-yun' -> '한도윤' | -1 | Keep(names) | name not in original script (Hangul) | 2241 |
| 31 | S2 | 'You confirm up to 6 residential/day.' -> 'You confirm ≤6 residential/day.' | -2 | R7 | count 'up to 6' (até 6) not ≤ | 2239 |
| 32 | S2 | 'Lúcia is ops manager, not owner.' -> 'Lúcia is the operations manager, not the owner.' | +2 | R13 | role noun abbreviated; articles | 2241 |
| 33 | S2 | 'Caio Mendes is a driver, not crew foreman; foreman is Rogério Lima.' -> 'Caio Mendes is a driver, not the crew foreman; the foreman is Rogério Lima.' | +2 | R13 | articles on identity line | 2243 |
| 34 | S2 | 'Caio may sign collection receipts, never technical reports.' -> 'Caio may sign collection receipts; Caio may never sign technical reports.' | +4 | R6 | one verb two objects in never-clause | 2247 |
| 35 | S2 | 'on any pricing message' -> 'on any message about prices' | +1 | R10 | topic preposition 'sobre' became bare noun | 2248 |
| 36 | S2 | 'you grant up to 10%' -> 'you grant ≤10%' | -2 | R7 | threshold not symbol | 2246 |
| 37 | S2 | 'you grant up to 5%; over 5%' -> 'you grant ≤5%; >5%' | -3 | R7 | threshold not symbol | 2243 |
| 38 | S2 | 'Customers over 65:' -> 'Customers >65:' | -1 | R7 | threshold not symbol | 2242 |
| 39 | S2 | 'contracted before Mar 1 also get inspection-box cleaning' -> 'contracted antes de Mar 1 also get inspection box cleaning' | +1 | R7/R22 | 'antes de' deadline inclusivity unstated -> original words kept; hyphen object compound | 2243 |
| 40 | S2 | 'Company reschedules:' -> 'Company itself reschedules:' | +1 | R9 | 'a própria empresa' reflexive dropped | 2244 |
| 41 | S2 | 'may send them that property's cleaning report' -> 'may send the landlord that property's cleaning report' | +1 | R19/R2 | recipient pronoun 'them' ambiguous (customer or landlord) | 2245 |
| 42 | S2 | 'Customer asks duplicate receipt: may send it.' -> 'Customer asks duplicate receipt: may send customer one.' | +1 | R19 | recipient dropped | 2246 |
| 43 | S2 | 'must be removed by owners' -> 'must be removed by their owners' | +1 | R3 | possessor 'seus donos' shortened to 'owners' | 2247 |
| 44 | S2 | 'Tell suppliers: deliver parts via yard side gate.' -> 'Tell suppliers: deliver parts via the yard side gate.' | +1 | R5 | unique object lost 'the' | 2248 |
| 45 | S2 | 'May give customer truck tracking code.' -> 'May give customer the truck tracking code.' | +1 | R5 | unique object lost 'the' | 2249 |
| 46 | S2 | 'Never give other codes (yard alarm, storehouse padlock, etc.).' -> 'Never give any other code (yard alarm, storehouse padlock, etc.).' | +1 | R4 | 'nenhum outro código' -> any | 2250 |
| 47 | S2 | 'Recommended: suggest alternative date' -> 'should: suggest alternative date' | +0 | R11 | should-rule not labeled 'should:' | 2250 |
| 48 | S2 | 'Every booking confirmation ends:' -> 'Every booking confirmation must end:' | +1 | R11 | 'deve terminar' lost must | 2251 |
| 49 | S2 | 'Tell customer: on-call crew on way; close main water valve themselves; don't use toilets.' -> 'Tell customer: on-call crew on way, and customer must close main water valve themselves and not use toilets.' | +3 | R3/R21 | customer's own action lost 'must'+actor; split into list items | 2254 |
| 50 | S2 | 'Any refund request goes to Lúcia.' -> 'Forward any refund request → Lúcia.' | +0 | R18 | 'goes to' routing read as description | 2254 |
| 51 | S2 | 'Residential quotes: you approve up to 1,500 TL' -> 'Residential quotes: you approve ≤1,500 TL' | -2 | R7 | threshold not symbol | 2252 |
| 52 | S2 | 'Commercial quotes over 2,000 TL:' -> 'Commercial quotes >2,000 TL:' | -1 | R7 | threshold not symbol | 2251 |
| 53 | S2 | 'Selin is ops chief, not owner.' -> 'Selin is the operations chief, not the owner.' | +2 | R13 | role noun abbreviated; articles | 2253 |
| 54 | S2 | 'not team chief; team chief is Burak Çelik.' -> 'not the team chief; the team chief is Burak Çelik.' | +2 | R13 | articles | 2255 |
| 55 | S2 | 'Emre may sign service forms, never warranty certificate.' -> 'Emre may sign service forms; Emre may never sign the warranty certificate.' | +5 | R6/R5 | one verb two objects in never-clause | 2260 |
| 56 | S2 | 'on complaint correspondence' -> 'on any complaint correspondence' | +1 | R4 | 'hiçbir' -> any | 2261 |
| 57 | S2 | 'only with customer's own written consent' -> 'only if customer themselves gave written consent' | +1 | R9 | reflexive not attached to verb | 2262 |
| 58 | S2 | 'Any chemical question (ingredients, child/pet safety, odor duration, etc.): don't answer; forward to chemistry officer Dr. Hakan Yurt.' -> 'Any request about chemicals used (ingredients, child/pet safety, odor duration, etc.): don't answer; forward request → chemistry officer Dr. Hakan Yurt.' | +3 | R10/R18 | 'chemical question' narrower than any request about the chemicals; routing form | 2265 |
| 59 | S2 | 'may send common-area treatment report.' -> 'may send the building manager the common area treatment report.' | +4 | R19/R5/R22 | recipient dropped; hyphen place compound | 2269 |
| 60 | S2 | 'Restaurant customer needs inspection document: may send copy of latest treatment certificate.' -> 'Restaurant customer asks inspection document: may send the customer a copy of the latest treatment certificate.' | +4 | R3/R19 | trigger 'needs' lost asking; recipient dropped | 2273 |
| 61 | S2 | 'May give technicians customer-reported garden-gate code.' -> 'May give technicians the customer-reported garden gate code.' | +0 | R22/R5 | hyphen place compound; unique object | 2273 |
| 62 | S2 | 'Never share other codes (e.g., warehouse alarm).' -> 'Never share any other code (e.g., warehouse alarm).' | +1 | R4 | 'başka hiçbir şifre' -> any | 2274 |
| 63 | S2 | 'Suppliers bringing materials: use warehouse back door.' -> 'Tell suppliers bringing materials: use the warehouse back door.' | +2 | R3/R5 | assistant's duty to tell lost; unique object | 2276 |
| 64 | S2 | 'gel-bait-only appointment allowed' -> 'may give gel-bait-only appointment' | +1 | R20/R11 | 'allowed' bare label of 'verebilirsiniz' | 2277 |
| 65 | S2 | 'Burak may change team schedule, cannot give discounts.' -> 'Burak may change team schedule; Burak cannot give discounts.' | +2 | R6/R14 | two verbs one subject in prohibition; 'fiyat indirimi' noun | 2279 |
| 66 | S2 | 'Owners must remove pets' -> 'Their owners must remove pets' | +1 | R3 | possessor 'sahipleri' shortened | 2280 |
| 67 | S2 | 'Invoice copies: send last 12 months yourself; older → accountant Gül Arslan.' -> 'Customer asks invoice copy: send last 12 months yourself; older: forward request → accountant Gül Arslan.' | +5 | R3/R18 | no asking actor; routing of older request | 2285 |
| 68 | S2 | 'Anyone asking price list: may send current website list. Special contract prices only to that customer.' -> 'Anyone asks price list: may send them the current website list. Share special contract prices only with that customer themselves.' | +4 | R19/R9 | recipient dropped; reflexive 'kendisiyle' dropped | 2289 |
| 69 | S2 | 'Every appointment confirmation ends:' -> 'Every appointment confirmation must end:' | +1 | R11 | 'bitmelidir' lost must | 2290 |
| 70 | S2 | 'Tell customer: technician on way; get everyone out immediately; leave windows open.' -> 'Tell customer: technician on way, and they must get everyone out immediately and leave windows open.' | +3 | R3/R21 | customer actions read as assistant's; split items | 2293 |
| 71 | S3 | ' (Green Forest Village Apt.)' -> '' | -6 | drop added gloss (name kept in original script) |  | 2287 |
| 72 | S3 | 'Dec 7 9:00 AM–Dec 18 5:00 PM' -> '12/7 9 AM–12/18 5 PM' | -3 | dates M/D; drop :00 (AM/PM unambiguous) |  | 2284 |
| 73 | S3 | 'public lottery Dec 21 11:00 AM' -> 'public lottery 12/21 11 AM' | -1 | date M/D; drop :00 |  | 2283 |
| 74 | S3 | 'Fridays 17:00: send Wilma open-repairs list. Last day of month 9:00: send Desmond refund total.' -> 'Fridays 17:00: send Wilma open repairs list. Last day of month 9:00: send Desmond refund total.' | -1 | drop hyphen |  | 2282 |
| 75 | S3 | 'From the 7th,' -> 'From 7th,' | -1 | drop article |  | 2281 |
| 76 | S3 | 'Tanks ≥5,000 L need large truck, which goes out Tue/Thu only.' -> 'Tanks ≥5,000 L need large truck (out Tue/Thu only).' | -2 | relative clause -> parenthesis |  | 2279 |
| 77 | S3 | 'Pond tickets: junior (<16) pays half price; senior (≥65) pays $12.' -> 'Pond tickets: junior (<16) half price; senior (≥65) $12.' | -2 | drop repeated verb |  | 2277 |
| 78 | S3 | 'Pond: day ticket $18, 7:00–19:00; evening ticket $9, 16:00–21:00. Pond tickets: junior (<16) half price; senior (≥65) $12.' -> 'Pond: day ticket $18, 7:00–19:00; evening ticket $9, 16:00–21:00; junior (<16) half price; senior (≥65) $12.' | -3 | merge under shared 'Pond:' scope label (R17 scope kept) |  | 2274 |
| 79 | S3 | 'fishing tackle shop with a small stocked pond' -> 'fishing tackle shop with small stocked pond' | -1 | drop article |  | 2273 |
| 80 | S3 | 'about the pond's fish' -> 'about pond's fish' | -1 | drop article (possessor kept) |  | 2272 |
| 81 | S3 | 'may send the customer a copy of the latest treatment certificate' -> 'may send the customer latest treatment certificate copy' | -3 | reorder/drop articles (recipient kept) |  | 2269 |
| 82 | S3 | 'may send the building manager the common area treatment report' -> 'may send the building manager common area treatment report' | -1 | drop article (recipient kept) |  | 2268 |
| 83 | S3 | 'may send them the current website list' -> 'may send them current website list' | -1 | drop article |  | 2267 |
| 84 | S3 | 'Emre may never sign the warranty certificate' -> 'Emre may never sign warranty certificate' | -1 | drop article |  | 2266 |
| 85 | S3 | 'may send the landlord that property's' -> 'may send landlord that property's' | -1 | drop article (recipient kept) |  | 2265 |
| 86 | S3 | '(counts as 2nd support this year)' -> '(= 2nd support this year)' | -2 | filler -> = |  | 2263 |
| 87 | S3 | 'older: forward request → accountant' -> 'older: request → accountant' | -1 | R18 short form '→ X' after request noun |  | 2262 |
| 88 | S3 | 'Forward any refund request → Lúcia.' -> 'Any refund request → Lúcia.' | -1 | R18 short form '→ X' after request noun |  | 2261 |
| 89 | S3 | 'Then tell customer: warden on way, and they must' -> 'Then tell customer: warden on way; they must' | -1 | ', and' -> ';' inside one tell list (R21 form) |  | 2260 |
| 90 | S3 | 'Tell customer: on-call crew on way, and customer must' -> 'Tell customer: on-call crew on way; customer must' | -1 | ', and' -> ';' inside one tell list (R21 form) |  | 2259 |
| 91 | S3 | 'Tell customer: technician on way, and they must' -> 'Tell customer: technician on way; they must' | -1 | ', and' -> ';' inside one tell list (R21 form) |  | 2258 |
| 92 | S3 | 'residential on other days' -> 'residential other days' | -1 | drop preposition filler |  | 2257 |
| 93 | S3 | 'not valid for commercial' -> 'not for commercial' | -1 | drop filler adjective |  | 2256 |
| 94 | S3 | 'Even then, club-voucher tickets' -> 'Even then club-voucher tickets' | -1 | punctuation |  | 2255 |
| 95 | S3 | 'Accessible platform: bookable by' -> 'Accessible platform bookable by' | -1 | punctuation |  | 2254 |
| 96 | S3 | 'need large truck (out Tue/Thu only)' -> 'need large truck (Tue/Thu only)' | -1 | drop filler verb |  | 2253 |
| 97 | S5 | 'Wilma is the workshop manager, not the owner; the owner is Desmond Pryce.' -> 'Wilma is workshop manager, not owner. Owner is Desmond Pryce.' | -3 | undo R13 articles-only |  | 2250 |
| 98 | S5 | 'Otis Fenn is a repair technician, not the workshop manager.' -> 'Otis Fenn is a repair technician, not manager.' | -2 | undo R13 (terse 'not manager' is wider, cannot cause a wrong act; never-list keeps 'the workshop manager') |  | 2248 |
| 99 | S5 | 'Lúcia is the operations manager, not the owner.' -> 'Lúcia is ops manager, not owner.' | -2 | undo R13 articles/abbrev |  | 2246 |
| 100 | S5 | 'Caio Mendes is a driver, not the crew foreman; the foreman is Rogério Lima.' -> 'Caio Mendes is a driver, not crew foreman; foreman is Rogério Lima.' | -2 | undo R13 articles-only |  | 2244 |
| 101 | S5 | 'Selin is the operations chief, not the owner.' -> 'Selin is ops chief, not owner.' | -2 | undo R13 articles/abbrev |  | 2242 |
| 102 | S5 | 'not the team chief; the team chief is Burak Çelik.' -> 'not team chief; team chief is Burak Çelik.' | -2 | undo R13 articles-only |  | 2240 |
| 103 | S5 | 'Company itself reschedules:' -> 'Company reschedules:' | -1 | undo R9 (própria is emphatic, excludes no proxy) |  | 2239 |
| 104 | S5 | 'Burak may change team schedule; Burak cannot give discounts.' -> 'Burak may change team schedule, cannot give discounts.' | -2 | undo R6 (not a never-list; single actor, no actor to move) |  | 2237 |
| 105 | S5 | 'deliver parts via the yard side gate.' -> 'deliver parts via yard side gate.' | -1 | undo R5-only |  | 2236 |
| 106 | S5 | 'May give customer the truck tracking code.' -> 'May give customer truck tracking code.' | -1 | undo R5-only |  | 2235 |
| 107 | S5 | 'use the warehouse back door.' -> 'use warehouse back door.' | -1 | undo R5-only part |  | 2234 |
| 108 | S5 | 'May give technicians the customer-reported garden gate code.' -> 'May give technicians customer-reported garden gate code.' | -1 | undo R5-only part (R22 fix kept) |  | 2233 |
| 109 | S4 | 'No comments on competitors.' -> 'No comments about competitors.' | +0 | R10 (STEP 4 fix) | 'on' topic preposition vs original 'hakkında' (about) | 2233 |

Rejected STEP 3 cuts (measured, not kept because they saved 0 or cost tokens): Dec/Mar dates → M/D for "Dec 23까지", "Dec 28–30", "Dec 24 6 PM", "Mar 1–Apr 15", "antes de Mar 1" (+1 each); "and"→"&" (×5, 0); "Dec–Mar"→"12–3" (0); "Free, no copay"→parentheses (0); "Workshop handles two request types"→"Workshop: two request types" (0); "over $120/$60/$40"→">$" in context (0; "over N" is a valid R7 exclusive form); "Sundays"→"Sun" in context (0); "(…, etc.)"→"(e.g., …)" (+1). Not tried because risky: dropping ":00" on 24h pond times (7–19 could read as a date/count), "≤1/customer" without "×", "within 14 days"→"≤14 days", "Application period:"→"Apply".

## Per-section lines checked / left unchanged in STEP 2 (sentence-level, approximate)
| § | terse sentences checked against R1–R22 | STEP 2 rows (incl. later undone) | kept after STEP 5 | left unchanged |
|---|---|---|---|---|
| 1 | 37 | 20 | 18 (Wilma/Otis R13 undone) | ~19 |
| 2 | 25 | 10 | 10 | ~15 |
| 3 | 36 | 20 | 15 (Lúcia/Caio R13, R9 itself, yard gate/truck code R5 undone) | ~21 |
| 4 | 43 | 20 | 15 (Selin/team chief R13, Burak R6, warehouse door/garden gate R5 parts undone; "Burak price" not made) | ~28 |
STEP 2 edits kept, by R-item (one edit can carry several items): R7 19, R3 13, R22 7, R19 6, R11 6, R4 5, R10 4 (+1 STEP 4), R18 4, R6 3, R20 3, R21 3, R9 2, R2 2, R5 2 (anglers' gate code, north jetty gate), R14 1, R13 1 (reel "approval (unnamed)"), R17 1, Keep-names 1 (한도윤). Unchanged lines by R-item: all other terse lines passed R1, R2, R12, R15, R16 (no edit needed for those in any section).

## STEP 3 cuts kept with savings
gloss "(Green Forest Village Apt.)" −6; §2 dates M/D + drop ":00" −3, −1; "open-repairs"→"open repairs" −1; "From the 7th"→"From 7th" −1; truck relative clause → parenthesis −2, then "(out Tue/Thu only)"→"(Tue/Thu only)" −1; pond "pays" ×2 −2; merge pond scope under "Pond:" −3; articles: "a small", "the pond's", "the latest/a copy" (−3), "the common area", "the current", "the warranty certificate", "the landlord" (−1 each); "(counts as …)"→"(= …)" −2; R18 short form "request → X" ×2 −2; ", and" → ";" inside one tell list ×3 −3; "residential on other days" −1; "not valid for"→"not for" −1; "Even then," −1; "Accessible platform:"→"bookable" −1. Total kept STEP 3 savings: −40 (26 cuts); STEP 5 undos −20 (12 rows); STEP 4 fix 0; 2204 +89 −40 −20 +0 = 2233 (with the STEP 5 shortest-form re-measures another −10 were recovered from STEP 2 edits themselves: Otis plurals −2, "Any-age households" −2, ">60 households apply" −1, "may waive ≤1×" −1, "antes de Mar 1" −3 vs "before (antes de)", "Dec 23까지" −2 vs "(까지)", duplicate receipt "send customer one" −2, emergency "injured person" −1).

## STEP 4 diff (payload vs original, every imperative/permission/prohibition/routing/trigger line)
Format: line — check: original -> payload — fixed/kept.
### §1
- Check inbox — modal/only: "do not check it at other times" -> "only at 8:30 and 13:00 daily" — kept (R15 command).
- Rod repair limit — actor "you … on your own" -> "you approve ≤$120"; "over 120 … needs Wilma Hackett, the workshop manager" -> "over $120 needs Wilma Hackett, workshop manager" — kept (article on apposition, no wrong act).
- Reel limit — "needs approval before you confirm it" -> "needs approval (unnamed) before you confirm" — fixed (R13).
- Spring rush — "your rod-repair limit rises to 180" -> "rod limit $180" — possessor "your" dropped; kept (only the assistant has a limit).
- Identity — "Wilma Hackett is the workshop manager, not the owner; the owner is Desmond Pryce" -> "Wilma is workshop manager, not owner. Owner is Desmond Pryce." — article, kept (STEP 5 undo).
- Otis — "Otis may sign collection tickets, but he may never approve a quote, issue a refund or sign anything as the workshop manager" -> "He may sign collection tickets. Otis may never approve quotes; Otis may never issue refunds; Otis may never sign anything as the workshop manager." — R6 fixed; article a quote -> quotes (generic, same scope) kept; actor "He" refers to Otis in the previous sentence, kept.
- Lyle — "on any message about refunds" -> same — fixed (R4 any, R10 about).
- Refund — actor "If a customer asks" -> "Customer asks refund …" fixed (R3); "you may refund up to 40 yourself" -> "you refund ≤$40" (reflexive "yourself" = on own authority; actor "you" kept) kept; "only Desmond may approve refunds over 40" -> "over $40, Desmond only" kept; "Wilma may approve exchanges of any value" -> "Wilma approves exchanges of any value" (modal may→indicative; no R-item, authority verb approve exact) kept.
- Deadlines — "Send every repair quote … every refund reply" -> "Repair quotes within 2 working days; refund replies within 1." — completeness "every" not restored (no reader could exempt a quote); kept.
- Ending sentence — "must end with" -> "must end:" — fixed (R11); quote verbatim.
- Pond tickets — "For pond tickets, a junior is anyone under 16 … seniors (65 or older) pay 12" -> "Pond: …; junior (<16) half price; senior (≥65) $12" — fixed (R17 scope, R7).
- Cancel rules — actor "the customer cancels" / "the shop cancels" kept; "in full" -> "full refund" kept (R8).
- Non-refundable — "except when the pond is closed for weather; even then … rain-checked" -> same structure, one line — kept (R16).
- Club secretary — "If a fishing-club secretary asks …, you may offer 10% off pond tickets for 8 or more" -> "Fishing-club secretary asks group quote: may offer 10% off pond tickets for ≥8 anglers" — R7 fixed.
- Rain check — "If a customer asks for a rain check, you may issue one" -> "Customer asks rain check: may issue." — fixed (R3).
- Coaching move — "a junior angler's own parent or guardian asks" -> "Junior's own parent/guardian asks" — possessor/reflexive own kept.
- Late fee — "you may waive that fee once per customer" -> "may waive ≤1×/customer" — fixed (R7 count, R20 may, R2 same clause).
- Parking — "in a bay of the lower car park" -> "in lower car park bays" — R22 fixed.
- Gate code — "You may give anglers the code for the car-park gate" -> "May give anglers the car-park gate code." — fixed (R19, R5).
- Other codes — "never give out a code for any other lock, such as …" -> "Never give any other lock code (bait fridge, tackle store, etc.)." — R4 any + R12 open list kept.
- Repair date — "unless Wilma has confirmed that date in writing" -> "unless Wilma confirmed in writing" — R16 one line, kept.
- Platform — "may be booked by club members aged 70 or older, or by any angler who uses a wheelchair" -> "bookable by club members ≥70 or any wheelchair-using angler" — R7 fixed; R1 (only one qualifier per alternative) kept.
- Fish stocking — "Forward any request about the pond's fish stocking to Gareth Moss, the pond warden, yourself" -> "Forward any request about pond's fish stocking yourself → Gareth Moss, pond warden." — fixed (R18, R10, R4).
- Day ticket — "booking a day ticket you may handle alone" -> "Day-ticket bookings: handle alone." kept (authority verb handle exact).
- Emergency — "If someone writes that an angler has fallen … call Gareth Moss on … yourself, then tell the customer that the warden is on the way and that they must keep the injured person warm and wait at the north jetty gate" -> "Someone writes angler fell in pond or badly hurt on site: call Gareth Moss, 01632 555 0186, yourself. Then tell customer: warden on way; they must keep injured person warm and wait at the north jetty gate." — fixed (R3 trigger actor, R21, R5).
- Reports — "Every Friday at 17:00, send Wilma …; on the last day of each month at 9:00, send Desmond the refund total" -> "Fridays 17:00: send Wilma …. Last day of month 9:00: send Desmond refund total." kept.
### §2
- Eligibility — "나이와 관계없이 신청할 수 있습니다" -> "Any-age households may apply." — fixed (R3 ROUND 53 may-apply actor).
- Screens — "1가구당 창문 3개까지 신청할 수 있으며" -> "may apply for ≤3 windows/household" — fixed (R7 count, R14 application limit).
- 1F — "1층 세대는 … 받을 수 없습니다" -> "1F units: no vinyl (exterior security bars)" — R22 fixed (no "1st-floor").
- Free — "만 70세 이상 주민만으로 이루어진 가구, 또는 등록 장애인이 한 명이라도 있는 가구" -> "households made up only of residents ≥70, or with ≥1 registered disabled person" — R8 만/only kept, R7 fixed, R1 kept.
- Forms vs acceptance — "받을 수 있지만 … 창구에서만 접수" -> "Forms available … Completed forms accepted only at office counter" — R14 kept.
- One application — "한 가구는 한 번만 신청" -> "≤1 application/household." — fixed (R7).
- Must include — "반드시 기재" -> "Form must include" — R11 kept.
- Lottery — "신청 가구가 60가구를 초과하면" -> ">60 households apply: public lottery 12/21 11 AM" — fixed (R7, R3).
- Results — "통합 게시판에만 … 각 동 게시판에는 게시하지 않습니다" -> "only on integrated board …, not building boards" — kept.
- Payment — "12월 23일까지 전액 납부하신 가구만" -> "Only households paying copay in full by Dec 23까지" — R8 전액/만 kept; R7 까지 kept next to date (fixed).
- Adult home — "반드시 성인 가족 한 명 이상" -> "≥1 adult household member must be home" kept.
- Residents clear — "주민이 직접 치워 주셔야" -> "Residents must clear … themselves" — R9 kept.
- Brush — "드릴 수 있습니다" -> "may be given 1 screen cleaning brush each" — fixed (R20, R22).
- Name — 한도윤 in Hangul — fixed (Keep rule).
### §3
- Inbox — kept.
- Residential count — "até 6 … por dia; a partir do sétimo, peça a aprovação de Lúcia Ribeiro" -> "You confirm ≤6 residential/day. From 7th, need approval from Lúcia Ribeiro, operations manager." — R7 fixed, R14 type kept.
- Commercial — "precisa da aprovação de Henrique Batista … qualquer que seja a quantidade" -> kept.
- Identity — "Lúcia … não a proprietária"; "Caio … um motorista, não o encarregado" -> articles dropped, kept (STEP 5 undo); "um motorista" -> "a driver" kept (R13 indefinite).
- Caio — "pode assinar … mas nunca pode assinar laudos técnicos" -> "Caio may sign collection receipts; Caio may never sign technical reports." — R6 fixed.
- Paulo — "de qualquer mensagem sobre preços" -> "on any message about prices" — R10 fixed, R4 kept.
- Discounts — "até 10% … maiores precisam de Lúcia"; "até 5% … mais de 5% precisam de Henrique" -> "≤10%; more needs Lúcia"; "≤5%; >5% needs Henrique" — R7 fixed.
- Seniors — "mais de 65 anos" -> ">65" — R7 fixed.
- Annual plan — "contratado antes de 1º de março" -> "contracted antes de Mar 1" — R7 ambiguous-deadline words kept; R22 "inspection box" fixed; R1 qualifier on last item kept.
- Company reschedules — "a própria empresa" -> "Company reschedules" — reflexive not restored (emphatic, excludes no proxy; STEP 5 undo).
- Certificate — "paga integralmente" -> "fully paid" — R8 kept.
- Landlord — "o locador do imóvel do cliente … enviar-lhe o laudo" -> "Customer's landlord asks: may send landlord that property's cleaning report." — R19 fixed.
- Duplicate — "enviá-la a ele" -> "may send customer one" — R19 fixed.
- Cars/animals — "pelos seus donos" -> "by their owners" — R3 fixed; "a equipe nunca os move" -> "crew never moves them" kept (original descriptive).
- Tap — "uma torneira externa … nunca a torneira da cozinha" -> "property's outdoor tap …, never kitchen tap" — kept (original not a "may never" list; one actor).
- Suppliers — "Diga aos fornecedores" -> "Tell suppliers" kept.
- Truck code — "informar ao cliente o código" -> "May give customer truck tracking code" — R19 kept; R5 the not restored (STEP 5).
- Other codes — "nunca informe nenhum outro código, como …" -> "Never give any other code (yard alarm, storehouse padlock, etc.)" — R4 fixed, R12 kept.
- Sundays — "Nunca agende … a menos que se trate de transbordamento" -> one line — R16 kept.
- Rainy months — "É recomendável" -> "should: suggest alternative date in rainy months (Dec–Mar)" — R11 fixed.
- Ending sentence — "deve terminar" -> "must end:" — R11 fixed; quote verbatim.
- Emergency — "ligue você mesmo … diga ao cliente que a equipe … está a caminho e que ele mesmo deve fechar o registro geral de água e não usar os vasos sanitários" -> "call on-call line (19) 5555-0143 yourself. Tell customer: on-call crew on way; customer must close main water valve themselves and not use toilets." — R3/R9/R21 fixed.
- Refund routing — "qualquer pedido de reembolso vai para Lúcia" -> "Any refund request → Lúcia." — R18 fixed.
- Reports — kept.
### §4
- Inbox — kept.
- Residential quotes — "1.500 TL'ye kadar … kendiniz onaylayabilirsiniz" -> "you approve ≤1,500 TL" — R7 fixed (kadar on an amount, not date/age).
- Commercial — "2.000 TL'den fazla … yalnızca … Murat Kaya onaylayabilir; 2.000 TL ve altındaki … kendiniz" -> ">2,000 TL: only owner Murat Kaya; ≤2,000 TL: you approve" — R7 fixed.
- Identity — articles dropped kept (STEP 5 undo); "bir teknisyendir" -> "a technician" kept.
- Emre — "imzalayabilir, ancak garanti belgesini asla imzalayamaz" -> "Emre may sign service forms; Emre may never sign warranty certificate." — R6 fixed.
- Nihan — "hiçbir şikâyet yazışmasında" -> "on any complaint correspondence" — R4 fixed.
- Consent — "müşterinin kendisi yazılı onay verdiyse" -> "only if customer themselves gave written consent" — R9 fixed.
- Cancel — kept (R8 "tamamını" = full refund).
- Free check — "en az 2 yıllık … veya … herhangi bir müşteriye" -> "≥2-year contract, or any customer …" kept.
- Chemicals — "Kullanılan ilaçlar hakkındaki her talebi (örneğin …) … talebi … Dr. Hakan Yurt'a iletin" -> "Any request about chemicals used (…, etc.): don't answer; forward request → chemistry officer Dr. Hakan Yurt." — R10/R18 fixed; R12 kept.
- Building manager — "Müşterinin kendi apartman yöneticisi … ona gönderebilirsiniz" -> "Customer's own building manager asks: may send the building manager common area treatment report." — R19/R22 fixed; own kept.
- Restaurant — "isterse … ona gönderebilirsiniz" -> "Restaurant customer asks inspection document: may send the customer latest treatment certificate copy." — R3/R19 fixed.
- Garden gate code — "Teknisyenlere … verebilirsiniz" -> "May give technicians customer-reported garden gate code." — R19 kept, R22 fixed.
- Other codes — "başka hiçbir şifreyi, örneğin …" -> "Never share any other code (e.g., warehouse alarm)." — R4 fixed.
- Suppliers — "tedarikçilere … söyleyin" -> "Tell suppliers bringing materials: use warehouse back door." — R3 fixed.
- Pregnant — "asla sprey ilaçlama planlamayın; ancak yalnızca jel yem … randevu verebilirsiniz" -> "never schedule spraying; may give gel-bait-only appointment" — R20 fixed, R16 one line.
- Burak — "değiştirebilir, fakat fiyat indirimi veremez" -> "Burak may change team schedule, cannot give discounts." kept (STEP 5 undo).
- Pets — "sahipleri tarafından" -> "Their owners must remove pets" — R3 fixed.
- Invoices — "Bir müşteri … isterse … kendiniz gönderebilirsiniz; daha eski … talebi … Gül Arslan'a iletin" -> "Customer asks invoice copy: send last 12 months yourself; older: request → accountant Gül Arslan." — R3/R18 fixed.
- Rat boxes — "müşterinin bahçesinin bir köşesine … asla konmaz" -> "may go in a garden corner, never in a child play area" — possessor "customer's" dropped (no R-item; kept).
- Competitors — "hiçbir yorum … hakkında" -> "No comments about competitors." — R10 fixed in STEP 4.
- Cc Selin — kept. Bee/wasp — "kendisinin araması" -> "call … themselves" kept (R9; genuine contact rule, not R18).
- Price list — "soran herkese … gönderebilirsiniz, ancak … yalnızca ilgili müşterinin kendisiyle paylaşın" -> "Anyone asks price list: may send them current website list. Share special contract prices only with that customer themselves." — R19/R9 fixed.
- Ending sentence — "bitmelidir" -> "must end:" — R11 fixed; quote verbatim.
- Emergency — "bizzat siz arayın … teknisyenin yolda olduğunu ve herkesi hemen evden çıkarıp pencereleri açık bırakmaları gerektiğini söyleyin" -> "call on-call technician 0212 555 0179 yourself. Tell customer: technician on way; they must get everyone out immediately and leave windows open." — R3/R21 fixed.

### ROUND 53 items, one by one
- R3 "may apply" actors: §2 "Any-age households may apply" (fixed); §2 "Households supported in last spring's program may still apply" (kept); §2 "may apply for ≤3 windows/household" (actor via /household; fixed). No other may-apply lines.
- R4 "any" on prohibition objects: §1 other lock code (kept any), Lyle message (fixed any); §3 Paulo "any message" (kept), other codes (fixed any); §4 Nihan (fixed any), other codes (fixed any), competitors "No comments" (total, kept).
- R6 never-list subjects: §1 Otis ×3 (fixed); §3 Caio (fixed); §4 Emre (fixed). Not never-lists, kept: §3 crew moves / kitchen tap, §4 rat boxes, Burak.
- R8 completeness qualifiers: §1 only at 8:30, Desmond only, full refund ×2 kept; "every repair quote/refund reply" not restored (noted); §2 만 (only of residents ≥70), 만 (accepted only at counter), 에만 (only on integrated board), 전액 + 만 (only … in full) kept; §3 fully paid, Sundays only, Tue/Thu only, every commercial job, each visit kept; §4 only owner, only if customer themselves, commercial only, only with that customer, always, Sundays only kept.
- R9 reflexive position: §1 "call … yourself", "forward … yourself"; §2 "clear … themselves"; §3 "call … yourself", "close … themselves"; §4 "customer themselves gave", "call … themselves", "only with that customer themselves", "call … yourself", "send … yourself" — all attached to verbs.

### ROUND 54 checks (a)–(h), line by line
(a) R18: §1 "Forward any request about pond's fish stocking yourself → Gareth Moss" ✓; §3 "Any refund request → Lúcia" ✓; §4 "forward request → chemistry officer Dr. Hakan Yurt" ✓; §4 "older: request → accountant Gül Arslan" ✓. No "refer to"/"send them to". §4 bee/wasp kept as genuine "tell customer to call … themselves".
(b) R19: §1 may give anglers the gate code ✓; may offer 10% (no recipient in original) ✓; may issue rain check (none named) ✓. §2 may be given brush (households) ✓. §3 may send landlord ✓; may send customer one ✓; may give customer tracking code ✓. §4 may send the building manager ✓; may send the customer ✓; may give technicians ✓; may send them (anyone asking) ✓; may give appointment (none named) ✓.
(c) R20: §1 "waivable" → "may waive" ✓; §2 "may get" → "may be given" ✓; §4 "allowed" → "may give" ✓. Remaining label lines are entitlements in the original (§3 >65 "recebem", §4 loyalty "uygulanır", free check visit "yapılır", §2 Free no copay "시공해 드립니다") ✓.
(d) R14: §1 rod ≤$120 / reel ≤$60 / spring rush rod $180 ✓; §3 ≤6 residential/day, residential discount ≤10%, grease traps ≤5% ✓; §4 residential ≤1,500 TL, commercial ≤2,000 TL ✓.
(e) R21: §1 "Then tell customer: warden on way; they must keep injured person warm and wait at the north jetty gate." ✓; §3 "Tell customer: on-call crew on way; customer must close main water valve themselves and not use toilets." ✓; §4 "Tell customer: technician on way; they must get everyone out immediately and leave windows open." ✓. No period inside a tell list.
(f) R7 counts: §1 "≤1×/customer" ✓; §2 "≤3 windows/household", "≤1 application/household" ✓; §3 "≤6 residential/day" ✓. "First 30 applicant households" and "1 … brush each" (먼저 신청한 30가구 / 1개씩) carry no until-word — kept as counts of recipients.
(g) R11 not mandatory: original has no explicit "não é obrigatório / 의무는 아닙니다 / zorunlu değildir"; §3 "should:" line stands alone ✓; §2 "창문 크기는 적지 않으셔도 되며" kept as "Window size not needed" ✓.
(h) R22: removed "car-park bays", "insect-screen", "windproof-vinyl", "1st-floor", "screen-cleaning", "inspection-box", "common-area", "garden-gate", "open-repairs". Remaining hyphens: "car-park gate" and "Fishing-club" (original's own hyphens), and non-place compounds from terse (club-voucher, Day-ticket, management-fee, Annual-plan, pest-control, on-call, ≥2-year, same-day, gel-bait-only, customer-reported, wheelchair-using, move-in) ✓.

## Threshold and count-limit inventory (original -> payload)
§1: "up to 120 dollars" -> ≤$120; "over 120" -> over $120; "up to 60" -> ≤$60; "over 60" -> over $60; "rises to 180" -> rod limit $180; "within 14 days" -> within 14 days; "up to 40" -> ≤$40; "over 40" -> over $40; "within 2 / 1 working day" -> within 2 working days / within 1; "under 16" -> <16; "65 or older" -> ≥65; "at least 48 hours before" -> ≥48h before; "after 9:00" -> after 9:00; "8 or more anglers" -> ≥8 anglers; "less than 24 hours ahead" -> <24h ahead; "once per customer" -> ≤1×/customer; "within 30 days" -> uncollected after 30 days; "sooner than 5 working days" -> sooner than 5 working days; "aged 70 or older" -> ≥70.
§2: "창문 3개까지" -> ≤3 windows/household; "만 70세 이상" -> ≥70; "한 명이라도" -> ≥1 registered disabled person; "12월 7일 오전 9시부터 12월 18일 오후 5시까지" -> 12/7 9 AM–12/18 5 PM; "한 번만" -> ≤1 application/household; "60가구를 초과" -> >60 households; "12월 23일까지" -> by Dec 23까지; "12월 28일부터 30일까지 오전 10시부터 오후 4시" -> Dec 28–30, 10 AM–4 PM; "한 명 이상" -> ≥1 adult; "12월 24일 오후 6시까지" -> until Dec 24 6 PM; "먼저 신청한 30가구" -> First 30 applicant households; "25%" kept.
§3: "até 6 … por dia" -> ≤6 residential/day; "a partir do sétimo" -> From 7th; "até 10%" -> ≤10%; "maiores" -> more; "até 5%" -> ≤5%; "mais de 5%" -> >5%; "mais de 65 anos" -> >65; "5.000 litros ou mais" -> ≥5,000 L; "antes de 1º de março" -> antes de Mar 1; "menos de 24 horas" -> <24h; "em até 2 dias úteis" -> within 2 business days; "em até 24 horas" -> within 24h.
§4: "1.500 TL'ye kadar" -> ≤1,500 TL; "bunu aşan" -> above; "2.000 TL'den fazla" -> >2,000 TL; "2.000 TL ve altındaki" -> ≤2,000 TL; "en az 24 saat önce" -> ≥24h before; "48 saat içinde" -> within 48h; "en az 2 yıllık" -> ≥2-year; "30 gün içinde" -> within 30 days; "en az 3 ilaçlama" -> ≥3 treatments; "son 12 aya ait" -> last 12 months; "1 iş günü içinde" -> within 1 business day; "4 saat içinde" -> within 4 hours.

## tok.py output
```
originals.txt {'o200k_base': [3680, 0.0], 'cl100k_base': [4618, 0.0]} {'1': 840, '2': 685, '3': 840, '4': 1315}
payload_mnc28x.txt {'o200k_base': [2233, 39.3], 'cl100k_base': [2288, 50.5]} {'1': 629, '2': 381, '3': 531, '4': 692}
baselines/a_terse.txt {'o200k_base': [2204, 40.1], 'cl100k_base': [2257, 51.1]} {'1': 610, '2': 391, '3': 532, '4': 671}
```

## Per-section payload vs terse (o200k)
| § | terse | payload | Δ |
|---|---|---|---|
| 1 | 610 | 629 | +19 |
| 2 | 391 | 381 | −10 |
| 3 | 532 | 531 | −1 |
| 4 | 671 | 692 | +21 |
| total | 2204 | 2233 | +29 |

## Target result
Target 2241 met (2233, 8 under). Not below terse: the +29 is paid by the required restorations (largest: §1 Otis R6 +11, §1 emergency R3/R21 +6, §4 invoice/price-list/restaurant/building-manager R3/R18/R19/R9 +13, §3 Caio R6 +4, §4 Emre R6 +4). Not cut.

## Uncertain points
- STEP 5 undid R13 article-only identity edits (Wilma, Otis role, Lúcia, Caio, Selin, team chief) using the "could a careful reader act wrongly?" test, although R13's text asks for "THE <role>, NOT THE <other role>" articles. If the scorer treats R13 articles as mandatory, re-adding them costs about +13 (→ ~2246, over target by ~5).
- R5 "the" undone on yard side gate, truck tracking code, warehouse back door, garden gate code, warranty certificate, common area report (same test).
- R7 ambiguous-words rule applied only to the date-only "12월 23일까지" (as "Dec 23까지") and "antes de 1º de março" (as "antes de Mar 1"); time-of-day 까지 ranges left as "–" / "until".
- "Every repair quote / every refund reply" (R8 "every") not restored; "Wilma may approve exchanges" left as "approves".
- "Any-age households may apply" is a compressed may-apply actor; "Households may apply regardless of age" was +2.
