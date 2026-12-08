# NOTE — MNC29x-R59 encoder, round 59

## Files opened
- /workspace/jordan-context/ailang/machine/round59/dispatch/enc_mnc29x.txt (the encoder prompt)
- RULES: round59/MNC29x-R59-RULES.md
- ORIGINAL: round59/originals.txt
- TERSE: round59/baselines/a_terse.txt
- Tool run (not opened as input): tools2/tok.py, as the prompt says. This rewrites round59/tokens.json as a side effect.
- Not opened: payload_mnc29.txt, NOTE-mnc29.md, questions.json, any *_sealed folder, other rounds' files.

## Counts (python3 tiktoken o200k_base)
- originals.txt: 3499
- baselines/a_terse.txt: 2031
- payload_mnc29x.txt: **2205**
- Target, round(0.85 × MNC29 2697) = **2292**: **MET**, 87 under the target.
- Payload vs MNC29 (2697): −492, which is **−18.2 %** (the promotion criterion is at least 15 % below).
- Payload vs terse (information only): **+174** (+8.6 %).

## Method summary
STEP 1: I copied the terse text. STEP 2: I made 77 R-list restorations (+165) and 14 name-script changes required by the "Keep: names as in the original" rule (+18; Japanese names in kanji, Russian-section names in Cyrillic). STEP 3: I applied the two kept budget removals first (no text was written for them; savings are measured below). I then tried 9 no-risk cuts: 5 were kept (−9) and 4 saved nothing and were dropped. I also withdrew one cut ("every"→"each") before keeping it, because "every" is a protected R8 qualifier. STEP 4: post-encode diff, below. STEP 5: tok.py gave 2205 ≤ 2292, so no STEP 5 undo was needed.

## TOKEN LOG (in order; running total starts at terse 2031)

| # | before | after | Δ | R-item / kind | total | how a reader of the terse line could act wrongly / note |
|---|---|---|---|---|---|---|
| 1 | 'Tours: confirm yourself up to 8 people inclusive' | 'Tours: may confirm yourself up to 8 people inclusive' | +1 | R23 | 2032 | bare imperative reads as a duty to confirm every tour ≤8 |
| 2 | 'may confirm yourself up to 8 people inclusive' | 'may confirm yourself for group ≤8' | -2 | R7 | 2030 | count limit without ≤ symbol; 'up to … inclusive' on a count must be ≤N |
| 3 | 'Telescopes: approve up to 3/booking yourself; more needs approval.' | 'Telescopes: may approve ≤3/booking yourself; more needs approval.' | -1 | R23 | 2029 | bare imperative 'approve' reads as a duty |
| 4 | 'may approve ≤3/booking yourself; more needs approval.' | 'may approve ≤3/booking yourself; >3 telescopes/booking needs approval.' | +5 | R29 | 2034 | 'more' without item; section also has tour group sizes |
| 5 | 'Dec 1–Feb 28: limit 5/booking, except first-time renters (stays 3).' | 'Dec 1–Feb 28: telescope limit ≤5/booking, except first-time renters (stays ≤3).' | +1 | R14 | 2035 | limit without its type; reader could apply 5 to tour group sizes; ≤ (R7) folded in |
| 6 | 'only Morag cancels tours for weather' | 'only Morag may cancel tours for weather' | +0 | R23 | 2035 | description, not permission |
| 7 | 'never waives damage fees or approves anything as head guide.' | 'Ewan may never waive damage fees; Ewan may never approve anything as the head guide.' | +7 | R6 | 2042 | descriptive never-list with one subject for two verbs |
| 8 | 'Tour move: once free, ≥3 days before original date; second move £12.' | 'Customer asks tour move: may move it ≤1×, free, ≥3 days before original date; second move £12.' | +8 | R33 | 2050 | asker dropped; bare label read as passive/customer's own right; '≤1×' (R7) folded in |
| 9 | 'may move it ≤1×, free, ≥3 days before original date;' | 'may move it ≤1×, free; move must be ≥3 days before original date;' | +3 | R35 | 2053 | timing duty without 'must' could read as optional |
| 10 | 'Rental extension: max 2 extra days, £15/day.' | 'Customer asks rental extension: may extend it ≤2 extra days, £15/day.' | +4 | R33 | 2057 | asker and 'may' dropped; 'max'→≤ (R7) folded in |
| 11 | 'Receipt: send to customer's own employer for that customer's tour; never to any other company.' | 'Customer's own employer asks receipt for that customer's tour: may send them the receipt; never send a receipt to any other company.' | +8 | R33 | 2065 | asker dropped; 'send' bare imperative read as a duty; recipient (R19) and never-verb (R16) folded in |
| 12 | 'Customer cancels >48h before start: full refund; otherwise half.' | 'Customer cancels tour >48h before start: full refund; otherwise half.' | +1 | R24 | 2066 | section has tours and telescope rentals; trigger without object |
| 13 | 'Customer cancels tour >48h before start: full refund; otherwise half.' | 'Customer cancels tour >48h before start: refund it in full; otherwise refund half.' | +3 | R26 | 2069 | noun-phrase consequence read as entitlement |
| 14 | 'Northlight cancels: full refund, any timing.' | 'Northlight itself cancels tour: refund it in full, any timing.' | +4 | R26 | 2073 | noun phrase 'full refund' read as entitlement; 'itself' (R9) and object (R24) folded in |
| 15 | 'No tours on full-moon nights unless registered astronomy club; even then never when warden has closed field.' | 'Never book a tour on a full-moon night unless group is registered astronomy club; even then never book one when warden has closed field.' | +7 | R16 | 2080 | descriptive 'No tours' and verbless 'even then never' |
| 16 | 'Booked guests: may give main field gate code on tour day;' | 'May give booked guests main field gate code on their tour day;' | +0 | R19 | 2080 | recipient as a label could read as the guests' entitlement |
| 17 | 'never codes for other gates/buildings' | 'never give any code for other gates/buildings' | +2 | R4 | 2082 | verbless; 'any' on prohibition object (R16 verb folded in) |
| 18 | 'Couriers with replacement eyepieces: leave in locked box at farm gate; no hand-in at farmhouse.' | 'Couriers with replacement eyepieces must leave them in locked box at farm gate; must not hand them in at farmhouse.' | +3 | R32 | 2085 | label read as 'should' / assistant's own task |
| 19 | 'Guest telescopes left at field: owners collect; staff don't post.' | 'Guest telescopes left at field: their owners must collect; staff don't post.' | +2 | R32 | 2087 | description 'owners collect'; possessor 'their' (R3) folded in |
| 20 | 'Winter tour confirmation: suggest backup night for cloud.' | 'should: suggest backup night for cloud when confirming winter tour.' | +2 | R11 | 2089 | bare imperative reads as a duty; original 'should' |
| 21 | 'Every tour confirmation ends: "Clear skies are never guaranteed."' | 'Every tour confirmation must end: "Clear skies are never guaranteed."' | +1 | R28 | 2090 | 'ends:' read as a description |
| 22 | 'Group member hurt, still at field: call site warden 01768 555 0143 yourself; tell customer help on way; customer must keep injured person still, warm until warden arrives.' | 'Customer writes group member hurt, still at field: call site warden 01768 555 0143 yourself; tell customer help on way; customer must keep injured person still, warm until warden arrives.' | +2 | R33b | 2092 | bare state label; reporter dropped |
| 23 | 'tell customer help on way; customer must keep injured person still, warm until warden arrives.' | 'tell customer help on way and they must themselves keep injured person still, warm until warden arrives.' | +1 | R21 | 2093 | customer's own action split out of the tell list; 'themselves' (R9) folded in |
| 24 | 'Fridays 16:00: Fiona gets weekly tour-bookings summary. First Monday monthly 09:00: Callum gets rental income figures.' | 'Fridays 16:00: send Fiona weekly tour-bookings summary. First Monday monthly 09:00: send Callum rental income figures.' | +0 | R15 | 2093 | 'gets' reads as a description, assistant's duty disappears |
| 25 | 'Eligible: 18+, living' | 'Eligible: ≥18, living' | +0 | R7 | 2093 | 'N+' not the symbol form |
| 26 | 'Observe-only applications: anyone, any age.' | 'Anyone, any age, may apply observe-only.' | +1 | R23 | 2094 | できます permission without 'may'; actor (R3) restored |
| 27 | 'households of only people 70+ or' | 'households of only people ≥70 or' | -1 | R7 | 2093 | 'N+' not the symbol form |
| 28 | 'Max 2 sessions/person.' | 'Each person may apply for ≤2 sessions.' | +3 | R7 | 2096 | count limit 'Max' and no apply verb; read as attendance cap |
| 29 | 'Fee paid at application, at window, by applicant in person; no proxy payment by family.' | 'Applicant must pay fee in person at window at application; no proxy payment by family.' | -2 | R25 | 2094 | passive 'paid … in person'; actor + 'in person' required |
| 30 | 'folding fan lent free to applicants by Dec 20.' | 'folding fan lent free to those who applied by Dec 20.' | +2 | R1 | 2096 | 'applicants by Dec 20' could read as lending deadline |
| 31 | 'cancellations from Jan 7 not refunded.' | 'cancellations from Jan 7 on not refunded.' | +1 | R36 | 2097 | form (b) 'from <date> on' measured vs (a); see note |
| 32 | 'Repair quotes: accept yourself up to €120 inclusive; >€120 → approval of Bastien Roux (workshop head).' | 'Repair quotes: may accept yourself ≤€120; repair quote >€120 → approval of Bastien Roux (workshop head).' | +1 | R23 | 2098 | bare imperative reads as a duty; ≤ (R7) and item noun on over-limit clause (R14/R29, full-restoration quotes differ) folded in |
| 33 | 'Full-restoration quotes >€120: validated by Hélène Marchetti (manager).' | 'Full-restoration quotes >€120: Hélène Marchetti (manager) must validate.' | +1 | R32 | 2099 | passive description of a third-party duty |
| 34 | 'may sign pickup slips; never validates quotes or signs anything as workshop head.' | 'may sign pickup slips; Inès must never validate quotes; Inès must never sign anything as the workshop head.' | +8 | R6 | 2107 | descriptive never-list, one subject two verbs |
| 35 | 'Every quote starts:' | 'Every quote must start:' | +1 | R28 | 2108 | 'starts:' read as description |
| 36 | 'Course place move: once free; second €15.' | 'Customer wants course place moved: may move it ≤1×, free; second move €15.' | +9 | R33 | 2117 | asker and 'may' dropped; ≤1× (R7) and item in 'second move' (R29) folded in |
| 37 | 'Course place cancellation: ≥5 days before for full refund.' | 'Course place cancellation must be ≥5 days before for full refund.' | +1 | R35 | 2118 | timing duty without 'must' |
| 38 | 'Atelier postpones course:' | 'Atelier itself postpones course:' | +1 | R9 | 2119 | lui-même dropped |
| 39 | '>10 rolls dropped at once: 15% off development.' | 'Customers dropping >10 rolls at once: 15% off development.' | +1 | R3 | 2120 | passive condition, actor dropped |
| 40 | 'New customer: may get free roll with first development order.' | 'New customer may be given free roll with first development order.' | +0 | R11 | 2120 | 'may get' read as entitlement; original 'peut se voir offrir' |
| 41 | 'Camera collector-value questions: never answer yourself; forward to Hélène;' | 'Questions about camera collector value: never answer yourself; forward request → Hélène;' | +2 | R10 | 2122 | bare-noun topic; 'forward to' → '→' (R18) folded in |
| 42 | 'Self-service darkroom queries (hours, prices, rules): you forward to Bastien;' | 'Any request about self-service darkroom (hours, prices, rules): forward request → Bastien;' | +2 | R10 | 2124 | 'queries' bare noun narrower than 'toute demande concernant'; R18 '→' folded in |
| 43 | 'Subscribers: may give darkroom door code; never any other door code (e.g. storeroom).' | 'May give subscribers the darkroom door code; never give any other door code (e.g. storeroom).' | +1 | R19 | 2125 | recipient as a label reads as entitlement; never-verb (R16) folded in |
| 44 | 'Repaired camera pickup: only customer in person with drop-off slip; no spouse, relative, colleague, even with slip.' | 'Repaired camera: only the customer personally may collect it, in person, with drop-off slip; no spouse, relative, colleague, even with slip.' | +6 | R25 | 2131 | proxy-excluding 'lui-même' without 'personally'; 'may' (R23) restored |
| 45 | 'customers over 75 living alone' | 'customers >75 living alone' | -1 | R7 | 2130 | threshold as words |
| 46 | 'Complaints: you only acknowledge same day;' | 'Complaints: you may only acknowledge same day;' | +1 | R30 | 2131 | no 'may' on the exclusive self-permission (R23); tested form 'only thing you may do yourself: acknowledge' measured +5 (>2) so terse wording kept with 'only' + 'may' |
| 47 | 'Minor trainee's own parent asks: may send course equipment list.' | 'Minor trainee's own parent asks: may send them course equipment list.' | +1 | R19 | 2132 | recipient dropped |
| 48 | 'Film left at atelier: owners collect; not posted.' | 'Film left at atelier: their owners must collect; not posted.' | +2 | R32 | 2134 | description 'owners collect' |
| 49 | 'Saturdays: no new repair drop-offs after 12:00.' | 'Saturdays: accept no new repair drop-offs after 12:00.' | +1 | R16 | 2135 | descriptive; original imperative 'n'acceptez aucun' |
| 50 | 'Strong chemical smell in darkroom, someone still inside:' | 'Someone writes strong chemical smell in darkroom, someone still inside:' | +2 | R33b | 2137 | reporter dropped; bare state label |
| 51 | 'tell customer caretaker coming; customer must get everyone out, keep door closed.' | 'tell customer caretaker coming and they must themselves get everyone out, keep door closed.' | +1 | R21 | 2138 | customer action split out of the tell list; lui-même (R9) folded in |
| 52 | 'Saturdays 18:00: Bastien gets completed-repairs list. First Monday monthly 10:00: Hélène gets course revenue.' | 'Saturdays 18:00: send Bastien completed-repairs list. First Monday monthly 10:00: send Hélène course revenue.' | +0 | R15 | 2138 | 'gets' description; duty disappears |
| 53 | 'Rides: confirm yourself up to 6/day inclusive; more that day → ask Anna Belova (senior musher).' | 'Rides: may confirm yourself ≤6/day; >6 rides that day → ask Anna Belova (senior musher).' | +0 | R23 | 2138 | bare imperative; ≤ (R7) and item noun on 'more' (R29) folded in |
| 54 | 'Kennel tours: max 2 groups/day; 3rd+ only owner Igor Savin may allow.' | 'Kennel tours: ≤2 groups/day; 3rd+ tour groups only owner Igor Savin may allow.' | +1 | R29 | 2139 | '3rd+' without item; 'max'→≤ (R7) folded in |
| 55 | 'up to 8 rides/day yourself; not for tours.' | 'may confirm ≤8 rides/day yourself; not for tours.' | +0 | R23 | 2139 | no permission verb |
| 56 | 'never cancels rides or signs anything as senior musher.' | 'Dmitry must never cancel rides; Dmitry must never sign anything as the senior musher.' | +7 | R6 | 2146 | descriptive never-list, one subject two verbs |
| 57 | 'Customer cancels ≥72h ahead: keep 10%; later: keep 30%.' | 'Customer cancels ride ≥72h ahead: keep 10%; later: keep 30%.' | +1 | R24 | 2147 | rides and tours both bookable |
| 58 | 'Full refund only if kennel cancels (e.g. poor snow).' | 'Refund in full only if kennel itself cancels ride (e.g. poor snow).' | +3 | R34 | 2150 | noun-phrase restriction read as description; сам (R9) folded in |
| 59 | 'Rebooking: once free; second ₽500.' | 'Customer wants booking moved: may move it ≤1×, free; second move ₽500.' | +9 | R33 | 2159 | asker and 'may' dropped |
| 60 | 'Travel agency, group 8+: may offer up to 10% off.' | 'Travel agency asks group rate, group ≥8: may offer agency ≤10% off.' | +2 | R33 | 2161 | asker and recipient (R19) dropped; ≥ (R7) |
| 61 | 'under 7 free.' | 'under 7 (до 7 лет) free.' | +6 | R7 | 2167 | 'до 7 лет' ambiguous; keep original words |
| 62 | 'Ride extension: max 30 min, ₽1,000.' | 'Customer asks ride extension: may extend it ≤30 min, ₽1,000.' | +4 | R33 | 2171 | asker and 'may' dropped |
| 63 | 'may send; never to other organizations.' | 'may send them to employer; never send documents to any other organization.' | +6 | R19 | 2177 | recipient and object dropped; 'any' (R4) and never-verb (R16) folded in |
| 64 | 'Only customers over 14 may' | 'Only customers >14 may' | -1 | R7 | 2176 | threshold as words |
| 65 | 'Warm gear rentable (e.g. felt boots, mittens, hats).' | 'Customers may rent warm gear (e.g. felt boots, mittens, hats).' | +2 | R23 | 2178 | adjective, no 'may', no actor |
| 66 | 'Puppy questions (sale, pedigree, prices) → Igor;' | 'Any questions about puppies (sale, pedigree, prices): forward request → Igor;' | +2 | R10 | 2180 | bare-noun topic; 'Любые' and R18 folded in |
| 67 | 'May give parking gate code; never other door codes (e.g. feed kitchen, warm hut).' | 'May give customers parking gate code; never give any other door code (e.g. feed kitchen, warm hut).' | +3 | R19 | 2183 | recipient dropped; never-verb (R16) and 'any' (R4) |
| 68 | 'No customer dogs unless owner sends vaccination certificate in advance.' | 'Never allow customer dogs unless dog's owner sends vaccination certificate in advance.' | +2 | R16 | 2185 | descriptive 'No customer dogs' |
| 69 | 'Customers' own sleds: owners collect; staff don't transport.' | 'Customers' own sleds: their owners must collect; staff don't transport.' | +2 | R32 | 2187 | description 'owners collect' |
| 70 | 'Feed couriers: bags under shelter at north gate, not main lodge.' | 'Feed couriers must leave bags under shelter at north gate, not main lodge.' | +1 | R32 | 2188 | label read as 'should' |
| 71 | 'Café menu questions → administrator' | 'Questions about café menu: forward → administrator' | +2 | R10 | 2190 | bare-noun topic; R18 '→' kept |
| 72 | 'Every ride confirmation ends:' | 'Every ride confirmation must end:' | +1 | R28 | 2191 | 'ends:' read as description |
| 73 | 'Someone fell from sled, injured, still on trail:' | 'Someone writes person fell from sled, injured, still on trail:' | +2 | R33b | 2193 | reporter dropped (reads as known event) |
| 74 | 'tell customer help on way; customer must stay with injured person, not move them.' | 'tell customer help on way and they must themselves stay with injured person, not move them.' | +1 | R21 | 2194 | customer action outside tell list; сам (R9) |
| 75 | 'Sundays 20:00: Anna gets weekly rides report. Last day of month 10:00: Igor gets revenue report.' | 'Sundays 20:00: send Anna weekly rides report. Last day of month 10:00: send Igor revenue report.' | +0 | R15 | 2194 | description; duty disappears |
| 76 | 'even then never confirm below −30 °C.' | 'even then never confirm ride below −30 °C.' | +1 | R16 | 2195 | verb without object noun on a never-chain |
| 77 | 'Questions about café menu: forward → administrator' | 'Questions about café menu: forward request → administrator' | +1 | R18 | 2196 | 'forward →' without request noun; R18 form |
| 78 | 'Instructor: Kazuko Morishita,' | 'Instructor: 森下 和子,' | +0 | KEEP-names | 2196 |  |
| 79 | 'Inquiries: Keiko Nakamura,' | 'Inquiries: 中村 恵子,' | +1 | KEEP-names | 2197 |  |
| 80 | '"Severnaya Upryazhka" sled-dog kennel near Klyuchi village' | '«Северная упряжка» sled-dog kennel near Ключи village' | +0 | KEEP-names | 2197 |  |
| 81 | 'ask Anna Belova (senior musher)' | 'ask Анна Белова (senior musher)' | +1 | KEEP-names | 2198 |  |
| 82 | 'only owner Igor Savin may allow' | 'only owner Игорь Савин may allow' | +2 | KEEP-names | 2200 |  |
| 83 | 'Anna = senior musher, not owner.' | 'Анна = senior musher, not owner.' | +1 | KEEP-names | 2201 |  |
| 84 | 'Dmitry Orlov = musher' | 'Дмитрий Орлов = musher' | +0 | KEEP-names | 2201 |  |
| 85 | 'Dmitry must never cancel rides; Dmitry must never sign' | 'Дмитрий must never cancel rides; Дмитрий must never sign' | +0 | KEEP-names | 2201 |  |
| 86 | 'vet Olga Kuznetsova' | 'vet Ольга Кузнецова' | +4 | KEEP-names | 2205 |  |
| 87 | 'complaints → Anna.' | 'complaints → Анна.' | +1 | KEEP-names | 2206 |  |
| 88 | 'forward request → Igor;' | 'forward request → Игорь;' | +2 | KEEP-names | 2208 |  |
| 89 | 'administrator Marina Lebedeva, not Anna.' | 'administrator Марина Лебедева, not Анна.' | +3 | KEEP-names | 2211 |  |
| 90 | 'send Anna weekly rides report' | 'send Анна weekly rides report' | +1 | KEEP-names | 2212 |  |
| 91 | 'send Igor revenue report' | 'send Игорь revenue report' | +2 | KEEP-names | 2214 |  |
| 92 | 'Bookings inbox (bookings@northlightskies.example): check daily 08:30, 17:00.' | 'Check bookings@northlightskies.example daily 08:30, 17:00.' | -5 | S3 repeated noun/filler | 2209 |  |
| 93 | 'Late tour = starts after 22:00;' | 'Late tour = starts >22:00;' | -1 | S3 symbol | 2208 |  |
| 94 | 'Evening ride = starts after 17:00;' | 'Evening ride = starts >17:00;' | -1 | S3 symbol | 2207 |  |
| 95 | 'Fiona may approve moving tour to another night for cloud.' | 'Fiona may approve moving tour to other night for cloud.' | +0 | S3 article (NOT KEPT — saves 0) | 2207 |  |
| 96 | 'Fee: ¥1,500/session (sweets included);' | 'Fee: ¥1,500/session incl. sweets;' | -1 | S3 filler | 2206 |  |
| 97 | 'Every tour includes red torch, hot drink;' | 'Every tour includes red torch & hot drink;' | +0 | S3 & (NOT KEPT — saves 0) | 2206 |  |
| 98 | 'Bring white socks, handkerchief.' | 'Bring white socks & handkerchief.' | +0 | S3 & (NOT KEPT — saves 0) | 2206 |  |
| 99 | 'Inquiries: 中村 恵子, program section chief' | 'Inquiries: 中村 恵子 (program section chief)' | +0 | S3 punctuation (NOT KEPT — saves 0) | 2206 |  |
| 100 | 'Answer every new request within 12h.' | 'Answer every new request ≤12h.' | -1 | S3 symbol | 2205 |  |

## Per-R-item token cost table (sum of TOKEN LOG rows; R-items folded into another row's edit are counted under that row's R-item)

| R-item | rows | o200k |
|---|---|---|
| R1 | 1 | +2 |
| R2 | 0 | +0 |
| R3 | 1 | +1 |
| R4 | 1 | +2 |
| R5 | 0 | +0 |
| R6 | 3 | +22 |
| R7 | 7 | +4 |
| R8 | 0 | +0 |
| R9 | 1 | +1 |
| R10 | 4 | +8 |
| R11 | 2 | +2 |
| R12 | 0 | +0 |
| R13 | 0 | +0 |
| R14 | 1 | +1 |
| R15 | 3 | +0 |
| R16 | 4 | +11 |
| R17 | 0 | +0 |
| R18 | 1 | +1 |
| R19 | 5 | +11 |
| R20 | 0 | +0 |
| R21 | 3 | +3 |
| R22 | 0 | +0 |
| R23 | 8 | +4 |
| R24 | 2 | +2 |
| R25 | 2 | +4 |
| R26 | 2 | +7 |
| R27 | 0 | +0 |
| R28 | 3 | +3 |
| R29 | 2 | +6 |
| R30 | 1 | +1 |
| R31 | 0 | +0 |
| R32 | 6 | +11 |
| R33 | 7 | +44 |
| R33b | 3 | +6 |
| R34 | 1 | +3 |
| R35 | 2 | +4 |
| R36 | 1 | +1 |
| R37 | 0 | +0 |
| KEEP-names | 14 | +18 |
| STEP 3 total | 5 | -9 |

STEP 2 R-items total: +165. Keep-names: +18. STEP 3: -9. Net: 2031 +165 +18 -9 = 2205.
R2, R5, R8, R12, R17, R20, R22 and R37 needed no edit (terse already passed). R13: 0 edits, see the budget section. R27 is the budget rule, not an edit.

## STEP 3 cuts kept (savings)
- #92: dropped the "Bookings inbox ( … ):" label; the address and "check daily" stay (repeated noun / filler): −5
- #93, #94: "starts after 22:00 / 17:00" → "starts >22:00 / >17:00" (symbol, exclusive as in the original "after" / "позже"): −1 each
- #96: "(sweets included)" → "incl. sweets" (filler): −1
- #100: "within 12h" → "≤12h" (symbol). I left "every" in place because it is a protected R8 qualifier: −1
- Tried and not kept because they saved 0: #95 article "another"→"other"; #97, #98 "&"; #99 parentheses on the 中村 恵子 role.
- I did not cut dates to M/D: "Dec 1–Feb 28" is 7 tokens and "12/1–2/28" is 8, and "Jan 11, 18, 25" is 9 tokens against 14 for the M/D form. I did not drop ":00".
- STEP 3 total: **−9**.

## ROUND 58 budget changes, kept in round 59 (applied first in STEP 3; no text written)
- R13 "(unnamed)": not added. The candidate was §1 ">3 telescopes/booking needs approval", because §1 has a sibling approver, Fiona, for tour groups >8. The terse line does not hand the telescope case to Fiona: they are separate sentences and Fiona is not named next to it. Measured saving: **3** o200k (payload with "(unnamed)" would be 2208).
- R31 "at all": not written on §2 "Anyone, any age, may apply observe-only" or §4 "Anyone ≤100 kg may ride as passenger, any age". Plain "any/anyone" is kept, logged at 0 cost. Measured saving: **4** o200k (both lines; "Anyone at all …" ×2 would give 2209).
- R4 article trial: ENDED. I did not write the "a code for any other door" form. The terse form plus "any" is used on §1, §3 and §4 code lines (#17, #43, #67), and nothing was logged for the trial (check (ad)).

## Lines checked and left unchanged (per section; rule-bearing original sentences whose terse line passed every R-item)
- §1 (left unchanged: 9): supplier inbox only Mondays; tour >8 → ask Fiona before confirming; no winter increase for tour groups; Fiona/Callum identity lines (R13: no article edit; articles on these identity lines would not change any action); never copy Callum, complaints → Fiona only; Ewan identity; Fiona may approve move for cloud; Ewan may sign slips; late-tour definition and tour price; tour inclusions + star map before 11/15 (R1 scope already correct); Harrow members 10% off rentals not tours; never contact Martin Doyle about parking complaints (R10 "about" present).
- §2 (left unchanged: 12): sessions and times; observe/eligibility residence clause; fee and half-fee groups (R37: second alternative has its own noun "disability certificate holders", not inherited); apply window "only"; forms vs applications (R14); form must include + "age optional" (R11); capacity/lottery/no guarantee; <5 applicants cancelled; full payment completes application (R8 "Full"); lottery board "only", not town boards; >10 min late; Jan 25 room; items to bring; inquiries.
- §3 (left unchanged: 10): mailbox schedule "not between"; Bastien/Hélène identity; Inès identity + may sign; never cc Paul Garnier; never promise return date unless Bastien confirmed in writing (R16 fine); darkroom slot refunded only if cancelled ≥24h ahead (passive in the original too, so it is not an assistant-action restriction under R34); atelier postpones: charge nothing, offer 10% (R26 pair already); free delivery (R37 already "any reduced-mobility customer"); may book darkroom slots for subscribers (R19 recipient present); answer quote requests within 48h.
- §4 (left unchanged: 11): mailbox schedule; Anna identity; never write vet about complaints (R10 "about"); prices; evening ride; club card 5% tours not rides; booking confirmed only after 50%; anyone ≤100 kg may ride, any age (R31, 0 cost); only customers >14 may drive themselves (only/themselves kept); may book puppy tours yourself; no rides Mondays except camp groups (descriptive in the original too); late customers → blue hut (directs people, not a forwarded request, so R18 does not apply).

## STEP 4 — post-encode diff (imperative / permission / prohibition / routing / trigger lines; original -> payload)
Fields: article / possessor / topic prep / completeness / reflexive / modal / actor. Anything not mentioned matches.
§1
- confirm tour ≤8 "You may … on your own": modal may (fixed #1), reflexive yourself (kept), count ≤8 (fixed #2).
- telescopes "you may approve up to 3 … yourself": may (fixed #3), yourself (kept), over-limit item (fixed #4).
- winter limit: type noun "telescope" (fixed #5).
- "only Morag may cancel": only (kept), may (fixed #6).
- "Ewan may never waive a damage fee or approve anything as the head guide": prohibitive verbs with their own subject, plus "the" (fixed #7).
- tour move: asker customer, may, ≤1× (fixed #8); "must" on the timing (fixed #9).
- rental extension: asker, may, ≤2 (fixed #10).
- receipt: possessor "customer's own employer" (kept); asker (fixed); recipient "them" + "the receipt" (fixed #11); "never send … any other company" (verb restored, "any" kept).
- cancellations: object "tour" (fixed #12); imperatives "refund it in full / refund half" (fixed #13); "Northlight itself" (reflexive fixed #14).
- full moon: "Never book a tour …; even then never book one …" (fixed #15).
- gate code: recipient "booked guests" + possessor "their tour day" (fixed #16); "never give any code" (fixed #17).
- couriers: "must leave … must not hand" (fixed #18). Guest telescopes: "their owners must collect" (fixed #19).
- winter confirmation: "should:" (fixed #20). Set sentence "must end" (fixed #21).
- emergency: reporter "Customer writes" (fixed #22); "yourself" kept; tell-list with "they must themselves" (fixed #23).
- schedules: "send Fiona / send Callum" (fixed #24).
§2
- ≥18 (fixed #25); "Anyone, any age, may apply" (fixed #26, any kept); ≥70 + "only" (fixed #27 / kept); "Each person may apply for ≤2 sessions" (fixed #28); "Applicant must pay fee in person" (fixed #29); fan "to those who applied by Dec 20" (fixed #30); "from Jan 7 on" (fixed #31); "only on center 1F lobby board" (kept); "Full payment" (kept); "must include" / "optional" (kept).
§3
- repair quotes: may (fixed #32), yourself (kept), ≤€120, over-limit noun "repair quote" (fixed). Full-restoration: "Hélène Marchetti (manager) must validate" (fixed #33).
- Inès: "may sign" (kept); "Inès must never validate quotes; Inès must never sign anything as the workshop head" (fixed #34).
- "Every quote must start" (fixed #35).
- course place move: asker + may + ≤1× + "second move" (fixed #36). Cancellation "must be ≥5 days" (fixed #37); "full refund" kept as the condition's goal (original "pour être remboursée intégralement").
- "Atelier itself postpones" (fixed #38); imperative pair kept.
- ">10 rolls": actor "Customers dropping" (fixed #39).
- new customer: "may be given" (fixed #40).
- collector value: topic "about" (fixed #41); "never answer yourself; forward request → Hélène" on one line (kept/fixed); "may tell customer" (kept).
- darkroom: "Any request about …; forward request → Bastien" (fixed #42).
- door code: recipient "subscribers", article "the darkroom door code", "never give any other door code" (fixed #43).
- pickup: "only the customer personally may collect it, in person" (fixed #44).
- >75 (fixed #45); "or any reduced-mobility customer" (kept).
- complaints: "you may only acknowledge" (fixed #46).
- parent: possessor "Minor trainee's own parent" (kept), recipient "them" (fixed #47).
- film: "their owners must collect" (fixed #48). Saturdays: "accept no new repair drop-offs" (fixed #49).
- emergency: "Someone writes …" (fixed #50); "yourself" kept; tell-list "they must themselves" (fixed #51). Schedules "send" (fixed #52).
§4
- rides: may, yourself, ≤6, ">6 rides that day" (fixed #53). Tours: ≤2, "3rd+ tour groups", "only owner … may allow" (fixed #54). Holidays: "may confirm ≤8 rides/day yourself" (fixed #55).
- Дмитрий: "must never cancel rides; Дмитрий must never sign anything as the senior musher" (fixed #56).
- cancellations: object "ride" (fixed #57); "Refund in full only if kennel itself cancels ride" (fixed #58).
- rebooking: asker + may + ≤1× (fixed #59). Agency: asker, ≥8, recipient "agency", ≤10% (fixed #60).
- "under 7 (до 7 лет)" (fixed #61). Extension: asker + may + ≤30 min (fixed #62).
- employer documents: possessor "Customer's employer … that customer's ride" (kept); recipient (fixed #63); "never send documents to any other organization".
- >14 (fixed #64); "Customers may rent" (fixed #65).
- puppies: "Any questions about puppies …: forward request → Игорь" (fixed #66).
- parking code: recipient "customers", "never give any other door code" (fixed #67).
- dogs: "Never allow customer dogs unless dog's owner sends …" (fixed #68).
- sleds: "their owners must collect" (fixed #69). Feed couriers: "must leave" (fixed #70).
- café: "Questions about café menu: forward request → administrator Марина Лебедева" (fixed #71, #77).
- "must end" (fixed #72). Emergency: "Someone writes …" (fixed #73); tell-list (fixed #74). Schedules "send" (fixed #75).
- Monday chain: "even then never confirm ride below −30 °C" (fixed #76).

### ROUND 53 items, line by line
- R3 "may apply" actors: §2 "Anyone, any age, may apply observe-only" (#26, +1); §2 "Each person may apply for ≤2 sessions" (#28, +3). No other may-apply lines.
- R4 "any" on prohibition objects: §1 "never give any code for other gates/buildings" (#17, +2); §1 "never send a receipt to any other company" (kept from terse, inside #11); §3 "never give any other door code" (#43); §4 "never send documents to any other organization" (#63); §4 "never give any other door code" (#67).
- R6 never-list subjects: Ewan (#7, +7), Inès (#34, +8), Дмитрий (#56, +7). Each verb has its own subject, and every "anything as the …" tail is in its own clause.
- R8 completeness qualifiers: §1 "refund it in full" ×2, "complaints → Fiona only", "Mondays 10:00 only"; §2 "only people ≥70", "window only", "Full payment", "only on center 1F lobby board", "all city libraries", "Jan 25 session only"; §3 "full refund", "Full-restoration", "refunded only if", "only the customer personally", "you may only acknowledge", "everything else"; §4 "Refund in full only if", "only after 50%", "Only customers >14", "every new request", "Every ride confirmation". All kept.
- R9 reflexive position: "Northlight itself cancels" (#14); "Atelier itself postpones" (#38); "kennel itself cancels" (#58); "they must themselves keep / get / stay" (#23, #51, #74); "drive team themselves" (kept); "yourself" on all self-permissions (kept).

### ROUND 54 checks (a)-(h)
- (a) R18: §3 "forward request → Hélène" (#41), "forward request → Bastien" (#42); §4 "forward request → Игорь" (#66), "forward request → administrator Марина Лебедева" (#71 + #77, +1). §1 "complaints → Fiona only" and §4 "complaints → Анна" are routing arrows with no "refer to". There is no "refer to" anywhere.
- (b) R19: §1 "may send them the receipt", "May give booked guests …"; §3 "May give subscribers …", "may send them course equipment list", "may book … for subscribers"; §4 "may offer agency …", "may send them to employer", "May give customers parking gate code". All have recipients.
- (c) R20/R11: §3 "New customer may be given free roll …" (#40, 0). There are no bare-label permissions.
- (d) R14: §1 "telescope limit ≤5/booking" (#5) and ">3 telescopes/booking" (#4); §3 "repair quote >€120"; §4 "≤8 rides/day … not for tours", "≤6/day" on the Rides line, "≤2 groups/day" on the Kennel tours line.
- (e) R21: §1, §3, §4 emergencies each have one "tell customer … and they must themselves …" with no period inside the list (#23, #51, #74, +1 each).
- (f) R7 count limits: §1 ≤8, ≤3, ≤5, ≤1×, ≤2 extra days; §2 ≤2 sessions; §3 ≤1×; §4 ≤6, ≤2 groups, ≤8, ≤1×, ≤30 min. There are no bare counts. "Capacity 20/session" is a capacity, not a limit on actors, so it is kept.
- (g) R11: §2 "age optional" (任意) kept. §1 "should:" (original "should") is not paired with an explicit "not mandatory" in the original.
- (h) R22: I introduced no hyphenated place-noun compound. Existing hyphens come from terse descriptions or the original's own names (Saint-Aubin-les-Prés, telescope-return slips, tour-bookings, completed-repairs, equipment-issue, sled-dog, night-sky, full-moon). None is a new place compound.

### ROUND 55 checks (i)-(m)
- (i) R23 permission verbs, original vs payload "may", per section. §1: original may ×8 (confirm, approve, Morag cancel, Fiona approve, Ewan sign, move, extend, send receipt, give code; "may never" counted under R6), and the payload has "may" on all 9. §2: できます ×1 (observe-only), and the payload has 1. The 1人2回まで line is written as "may apply for ≤2" under R7. §3: pouvez/peut ×7 (accept, Inès sign, move, new customer "peut se voir offrir", tell customer, book darkroom, give code, only thing you can do, parent send; "ne peut être retiré que par" → "may collect"), and the payload has "may" on all of them. §4: можете/может/могут ×10 (confirm ≤6, owner may allow, ≤8, Dmitry sign, move booking, offer, extend, send documents, anyone ride, only >14 drive, rent gear, book puppy tours, give code), and the payload has "may" on all of them. Mismatches: none after #1, #3, #6, #26, #32, #46, #53, #55, #65.
- (j) R24: §1 "Customer cancels tour" (#12, +1); §4 "Customer cancels ride" (#57, +1); "kennel itself cancels ride" (#58); §3 "Course place cancellation" / "Darkroom slot" have their objects already.
- (k) R25: §3 "never answer yourself; forward request → Hélène" on one line; "only the customer personally may collect it, in person" (#44, +6).
- (l) R26 pairs: §3 "charge nothing, offer 10% off next development" (kept from terse); §1 "refund it in full; otherwise refund half" (#13).
- (m) R7 apply verb: §2 "Each person may apply for ≤2 sessions" (#28, +3).

### ROUND 56 checks (n)-(r)
- (n) R28: §1 "must end" (#21), §3 "must start" (#35), §4 "must end" (#72): +1 each.
- (o) R29 over-limit clauses: §1 "more needs approval" → ">3 telescopes/booking needs approval" (#4, +5); §1 "group >8" (item named); §1 "second move £12"; §3 "repair quote >€120" (#32); §3 "Full-restoration quotes >€120"; §3 "second move €15"; §4 "more that day" → ">6 rides that day" (#53); §4 "3rd+" → "3rd+ tour groups" (#54, +1); §4 "second move ₽500"; §2 "more than capacity → lottery" ("oversubscribed sessions").
- (p) R30 trial, §3 complaints: terse "Complaints: you only acknowledge same day;" = 9 o200k. Tested form "Complaints: only thing you may do yourself: acknowledge same day;" = 14 (+5 > 2), so not kept. Used: "Complaints: you may only acknowledge same day;" = 10 (+1, keeps "only" + "may").
- (q) R31: §2 "Anyone, any age, may apply observe-only" (0 cost; "any" kept); §4 "Anyone ≤100 kg … any age" (0); §3 "Any request about self-service darkroom"; §4 "Any questions about puppies". The "at all" forms were not written (budget).
- (r) Per-R-item table above.

### ROUND 57 checks (s)-(w)
- (s) Never-line verb restorations still present after STEP 5 (no STEP 5 undo was run): §1 "Never book a tour …; even then never book one …" (#15, +7); §1 "never give any code" (#17); §1 "never send a receipt"; §3 "never give any other door code" (#43); §3 "accept no new repair drop-offs" (#49, +1); §4 "Never allow customer dogs …" (#68, +2); §4 "even then never confirm ride below −30 °C" (#76, +1); §4 "never give any other door code" (#67); §4 "never send documents to any other organization" (#63). All present.
- (t) R32: §1 couriers "must leave … must not hand" (#18, +3); §1 "their owners must collect" (#19, +2); §3 "Hélène Marchetti (manager) must validate" (#33, +1); §3 film "their owners must collect" (#48, +2); §4 sleds "their owners must collect" (#69, +2); §4 "Feed couriers must leave bags" (#70, +1).
- (u) R21 single "tell <role> to" lines: none in the originals (the only "tell/сообщите/dites" are inside emergency lists, see (e)).
- (v) R26 single consequences: §1 "Northlight itself cancels tour: refund it in full" (#14, +4); §4 "Refund in full only if …" (#58).
- (w) R3 qualifier nouns: §2 eligibility "living or working in Midori City" (みどり市, kept); §3 "any reduced-mobility customer" (kept). R25 in-person: §2 "Applicant must pay fee in person" (#29, −2); §3 "only the customer personally may collect it, in person" (#44, +6).

### ROUND 58 checks (x)-(ad)
- (x) R33: §1 tour move (#8, +8), rental extension (#10, +4), employer receipt (#11, +8); §3 course place move (#36, +9); §3 parent asks (asker already in terse, 0); §4 rebooking (#59, +9), travel agency (#60, +2), ride extension (#62, +4); §4 employer requests (asker already in terse, recipient #63).
- (y) R33b: §1 "Customer writes group member hurt …" (#22, +2); §3 "Someone writes strong chemical smell …" (#50, +2); §4 "Someone writes person fell from sled …" (#73, +2).
- (z) R34: §4 "Refund in full only if kennel itself cancels ride (e.g. poor snow)" (#58, +3). §3 darkroom "refunded only if cancelled ≥24h ahead" is passive in the original and not an assistant imperative, so I left it unchanged.
- (aa) R35: §1 "move must be ≥3 days before original date" (#9, +3); §3 "Course place cancellation must be ≥5 days before" (#37, +1).
- (ab) R36: §2 "1月7日以降のキャンセル". Measured on the full line: (a) "cancellations after Jan 7 (1月7日以降) not refunded." = 18 and (a') "from Jan 7 (1月7日以降)" = 18; (b) "cancellations from Jan 7 on not refunded." = 11; terse "from Jan 7" = 10. I kept (b), the cheaper of the two R36 forms (#31, +1).
- (ac) R25 requester lines: none in the originals (the receipt/document requesters are employers with no proxy-excluding reflexive).
- (ad) R4 article trial: ended, not written, no measurements logged.

### ROUND 59 check (ae) — R37 OR-alternatives
- §3 "aux clients de plus de 75 ans qui vivent seuls, ou à tout client à mobilité réduite" → "customers >75 living alone, or any reduced-mobility customer". The noun was already repeated in terse: 0 cost, kept.
- §2 "70歳以上の方のみで暮らす世帯の方、または障害者手帳をお持ちの方" → "households of only people ≥70 or disability certificate holders". The second alternative carries its own noun (holders), so nothing is inherited: 0.
- §4 "Любой человек … независимо от возраста" has no OR. §1 has no OR eligibility line.
- R37 total cost: 0.

## Threshold and count-limit inventory (original -> payload)
- §1: "up to and including 8" -> "≤8"; "more than 8" -> ">8"; "up to 3 telescopes" -> "≤3/booking"; "more telescopes" -> ">3 telescopes/booking"; "rises to 5 per booking" -> "≤5/booking"; "stays at 3" -> "stays ≤3"; "once" -> "≤1×"; "at least 3 days before" -> "≥3 days before"; "up to 2 extra days" -> "≤2 extra days"; "after 22:00" -> ">22:00"; "more than 48 hours" -> ">48h"; "before November 15" -> "before Nov 15".
- §2: "18歳以上" -> "≥18"; "70歳以上" -> "≥70"; "12月26日17:00まで" -> "Dec 26 17:00" (inside "Apply Dec 14–Dec 26 17:00"); "1人2回まで" -> "may apply for ≤2 sessions"; "定員は20名" -> "Capacity 20/session"; "5名未満" -> "<5"; "12月20日までに" -> "by Dec 20"; "1月6日までに" -> "by Jan 6"; "1月7日以降" -> "from Jan 7 on"; "10分を超える" -> ">10 min".
- §3: "jusqu'à 120 € inclus" -> "≤€120"; "plus de 120 €" -> ">€120"; "au-delà de 120 €" -> ">€120"; "une fois" -> "≤1×"; "au moins 5 jours" -> "≥5 days"; "au moins 24 heures" -> "≥24h"; "plus de 10 pellicules" -> ">10 rolls"; "plus de 75 ans" -> ">75"; "après 12h00" -> "after 12:00"; "dans un délai de 48 heures" -> "within 48h".
- §4: "до 6 катаний в день включительно" -> "≤6/day"; "больше катаний" -> ">6 rides that day"; "не более 2 групп" -> "≤2 groups/day"; "третью и следующие" -> "3rd+ tour groups"; "до 8 катаний" -> "≤8 rides/day"; "не менее чем за 72 часа" -> "≥72h"; "позже 17:00" -> ">17:00"; "один раз" -> "≤1×"; "от 8 человек" -> "≥8"; "до 10 %" -> "≤10%"; "до 7 лет" -> "under 7 (до 7 лет)"; "не более чем на 30 минут" -> "≤30 min"; "не более 100 кг" -> "≤100 kg"; "старше 14 лет" -> ">14"; "сильнее −30 °C" -> "below −30 °C"; "в течение 12 часов" -> "≤12h".

## tok.py output
```
originals.txt {'o200k_base': [3499, 0.0], 'cl100k_base': [4614, 0.0]} {'1': 812, '2': 688, '3': 928, '4': 1071}
payload_mnc29x.txt {'o200k_base': [2205, 37.0], 'cl100k_base': [2287, 50.4]} {'1': 611, '2': 348, '3': 571, '4': 675}
baselines/a_terse.txt {'o200k_base': [2031, 42.0], 'cl100k_base': [2088, 54.7]} {'1': 555, '2': 344, '3': 530, '4': 602}
```

## Per-section payload vs terse (information only)
| § | original | terse | payload | payload − terse |
|---|---|---|---|---|
| 1 | 812 | 555 | 611 | +56 |
| 2 | 688 | 344 | 348 | +4 |
| 3 | 928 | 530 | 571 | +41 |
| 4 | 1071 | 602 | 675 | +73 |
| total | 3499 | 2031 | 2205 | +174 |

## Payload vs target
2205 ≤ 2292 (0.85 × MNC29 2697): **met, 87 under**. That is −18.2 % vs MNC29 and +174 (+8.6 %) vs terse, for information only. I did not cut any restoration to reach the target.

## Uncertain points
- Russian-section names: the original writes some names only in oblique case (Ольге Кузнецовой, Марине Лебедевой, Анне, Игорю). I used the nominative Cyrillic forms (Ольга Кузнецова, Марина Лебедева, Анна, Игорь), which costs +18 over terse Latin. I logged this under the Keep-names rule, not an R-item.
- R7 "до 7 лет" kept beside "under 7" (+6). The table lists it as ambiguous (age).
- R36: form (b) "from Jan 7 on" is cheaper but adds 1 token over terse's "from Jan 7", which was arguably already inclusive.
- §3 darkroom "refunded only if cancelled ≥24h ahead" was left unchanged: it is passive in the original, so it is not an R34 imperative.
