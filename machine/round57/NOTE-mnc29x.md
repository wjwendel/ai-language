# NOTE — MNC29x-R57 encoder, round 57

## Files opened
- /workspace/jordan-context/ailang/machine/round57/MNC29x-R57-RULES.md (RULES; read in pieces through a /tmp copy because the viewer truncates long lines)
- /workspace/jordan-context/ailang/machine/round57/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round57/baselines/a_terse.txt (TERSE)
- Disclosure: I also printed the source of tools2/tok.py (the counting tool the RULES tell me to run) once, to see what it counts, and I ran it once on a scratch copy in /workspace/r57x-work (that run wrote a tokens.json there). No other file was opened: not questions.json, no *_sealed folder, no other round's files, not MNC29-RULES.md.
- Work folder (scripts, edit list, log): /workspace/r57x-work (steps.py = STEP 2 edits, cuts.py = STEP 3 cuts, run.py applies them one at a time, measures each with o200k_base, and keeps a STEP 3 cut only if it saves tokens).

## o200k counts (python3 tiktoken o200k_base)
| file | o200k |
|---|---|
| originals.txt | 3364 |
| baselines/a_terse.txt | 2056 |
| payload_mnc29x.txt | **2087** (+31 vs terse) |
| TARGET = 2056 + round(0.01 × 3364) = 2056 + 34 | 2090 |
| target met? | **YES** (3 tokens under), but NOT below terse (+31) |

Steps: STEP 1 copied terse (2056). STEP 2 made 88 R-list edits, net +98 → 2154. STEP 3 kept 33 cuts, net −67 → 2087. STEP 4 found no further mismatches (checks below). STEP 5: 2087 ≤ 2090, so the STEP 5 undo pass did not run, and no restoration was undone.

Logging convention: each row is measured one at a time against the running payload. A row that fixes several R-items at once is logged under its main item; the other items are named in its note column. The per-R-item table below sums by main item.


## TOKEN LOG (in order; STEP 2 rows then kept STEP 3 cuts)
| # | step | item/kind | § | before -> after | Δ | running | how a reader of the terse line could act wrongly (STEP 2) / cut note (STEP 3) |
|---|---|---|---|---|---|---|---|
| 1 | 2 | R23 | §1 | 'Group jump bookings: confirm yourself' -> 'Group jump bookings: may confirm yourself' | +1 | 2057 | bare imperative reads as a duty to confirm every ≤20 group |
| 2 | 2 | R29 | §1 | '>20 → ask Dana' -> '>20 jumpers → ask Dana' | +2 | 2059 | '>20' with no item could be applied to party children or bookings |
| 3 | 2 | R23 | §1 | 'Birthday parties: confirm ≤12' -> 'Birthday parties: may confirm ≤12' | +1 | 2060 | bare imperative reads as a duty |
| 4 | 2 | R29 | §1 | 'larger need approval' -> 'larger parties need approval' | +1 | 2061 | 'larger' with no item noun after two item types |
| 5 | 2 | R13 | §1 | 'larger parties need approval.' -> 'larger parties need approval (unnamed).' | +3 | 2064 | sibling rule names Dana for >20 jumpers; reader could route larger parties to Dana |
| 6 | 2 | R23 | §1 | 'School-holiday weeks: confirm group jumps' -> 'School-holiday weeks: may confirm group jumps' | +1 | 2065 | bare imperative reads as a duty |
| 7 | 2 | R7 | §1 | 'group jumps ≤30 yourself' -> 'group jumps ≤30 jumpers yourself' | +2 | 2067 | 'group jumps ≤30' readable as ≤30 bookings, not ≤30 jumpers |
| 8 | 2 | R6 | §1 | 'never approves refunds or signs anything as coordinator.' -> 'Priya may never approve refunds; Priya may never sign anything as party coordinator.' | +8 | 2075 | descriptive 'never approves' with one subject/two verbs; reader could treat as description or move the actor |
| 9 | 2 | R23 | §1 | 'Only Leo changes party dates' -> 'Only Leo may change party dates' | +1 | 2076 | description 'Leo changes' read as Leo's duty, not a permission |
| 10 | 2 | R31 | §1 | 'or anyone paying by Skyloft gift card' -> 'or anyone at all paying by Skyloft gift card' | +2 | 2078 | R31 trial (measured +2 ≤2): decoders dropped 'any' on eligibility clauses (r55 2.19) |
| 11 | 2 | R1 | §1 | 'Party packages: grip socks, drink, + free photo print if booked before 1 May.' -> 'Party packages: grip socks, drink; also free photo print if booked before 1 May.' | +0 | 2078 | 'A + B if booked before 1 May' lets the date limit the whole package |
| 12 | 2 | R3 | §1 | 'Gift voucher on request: up to £40.' -> 'Customer asks gift voucher: may issue one ≤£40.' | +2 | 2080 | 'on request' drops who asks; no 'may' (R23); 'up to' not ≤ (R7) — reader could issue unasked or treat as duty |
| 13 | 2 | R3 | §1 | 'Signed waiver copy: only to jumper's own parent, on request;' -> 'Jumper's own parent asks: may send them that jumper's signed waiver copy;' | +3 | 2083 | 'on request' with no asker and no 'may' (R23) / recipient as label (R19): reads as a duty to send |
| 14 | 2 | R16 | §1 | 'never anyone else.' -> 'never send a waiver to anyone else.' | +4 | 2087 | verb dropped; 'never anyone else' is a description, not the prohibition on sending any waiver |
| 15 | 2 | R23 | §1 | 'Jump ticket move: once' -> 'Jump ticket move: may move it once' | +3 | 2090 | label reads as a rule/entitlement, not the assistant's permission |
| 16 | 2 | R7 | §1 | 'may move it once' -> 'may move it ≤1×' | +2 | 2092 | bare count 'once' (count limit must be ≤N) |
| 17 | 2 | R24 | §1 | 'customer cancels → never refund' -> 'customer cancels jump ticket → never refund' | +2 | 2094 | section has two cancellable items; trigger without object could apply to parties |
| 18 | 2 | R16 | §1 | 'Main Court: never booked before 10:00, except school groups; even then never Tuesday' -> 'Never book Main Court before 10:00, except school groups; even then never Tuesday' | -1 | 2093 | passive 'never booked' reads as description; prohibitive verb restored |
| 19 | 2 | R19 | §1 | 'Couriers may get loading-bay gate code 4471;' -> 'May give couriers the loading-bay gate code 4471;' | +1 | 2094 | 'Couriers may get' reads as couriers' entitlement, not assistant's permission with recipient |
| 20 | 2 | R32 | §1 | 'Foam-block couriers: leave in loading bay;' -> 'Foam-block couriers must leave them in loading bay;' | +1 | 2095 | label read as 'should leave' (r56) |
| 21 | 2 | R6 | §1 | 'no hand-in at reception.' -> 'they may not hand them in at reception.' | +3 | 2098 | 'no hand-in' is a description; prohibition with its actor restored |
| 22 | 2 | R32 | §1 | 'family removes at party end;' -> 'that family must remove them at party end;' | +3 | 2101 | description 'family removes' (no 'must', possessor 'that family' lost, R3) |
| 23 | 2 | R10 | §1 | 'don't answer any foam-pit question' -> 'don't answer any question about the foam pit' | +1 | 2102 | 'foam-pit question' narrower than 'any question about'; hyphenated place compound (R22) |
| 24 | 2 | R25 | §1 | 'about the foam pit (e.g.' -> 'about the foam pit yourself (e.g.' | +1 | 2103 | without 'yourself' reads as a flat ban, not 'don't answer yourself, forward' |
| 25 | 2 | R18 | §1 | 'forward to Grace Okafor' -> 'forward question → Grace Okafor' | +1 | 2104 | 'forward to' without object can be read as referring the customer |
| 26 | 2 | R11 | §1 | 'Requested party date full → suggest backup date.' -> 'should: requested party date full → suggest backup date.' | +2 | 2106 | bare imperative reads as mandatory; original is 'should' |
| 27 | 2 | R8 | §1 | 'Reply: party enquiries within 24 h' -> 'Reply: every party enquiry within 24 h' | +1 | 2107 | completeness qualifier 'every' dropped |
| 28 | 2 | R28 | §1 | 'Every booking confirmation ends:' -> 'Every booking confirmation must end:' | +1 | 2108 | 'ends:' reads as description (r55 F) |
| 29 | 2 | R21 | §1 | 'then tell customer first-aider on way; keep jumper still, off trampolines until help arrives.' -> 'then tell customer: first-aider on way and they must keep jumper still, off trampolines until help arrives.' | +3 | 2111 | '; keep jumper still' reads as assistant's own imperative, customer's action leaves the tell list |
| 30 | 2 | R7 | §1 | 'Toddler Hour: under-5s only.' -> 'Toddler Hour: only children <5.' | -1 | 2110 | threshold as symbol (no reading change; measured −1) |
| 31 | 2 | R22 | §2 | '1F civil-affairs office' -> '1F civil affairs office' | -1 | 2109 | hyphenated place compound created (scorer/reader side) |
| 32 | 2 | R31 | §2 | 'Anyone who lost item while using center may claim' -> 'Anyone at all who lost item while using center may claim' | +2 | 2111 | R31 trial (measured +2 ≤2): decoders dropped 'any' (누구나) on eligibility clause |
| 33 | 2 | R7 | §2 | 'Max 3 items/person/day;' -> 'May claim ≤3 items/person/day;' | +1 | 2112 | 'Max 3' not ≤ symbol; claim limit without its permission/apply verb (R23) |
| 34 | 2 | R29 | §2 | 'more → return next day' -> 'more items → return next day' | +1 | 2113 | over-limit clause without item noun |
| 35 | 2 | R16 | §2 | 'no family/proxies.' -> 'family/proxies may not claim.' | +2 | 2115 | 'no family/proxies' label; prohibitive verb restored |
| 36 | 2 | R7 | §2 | 'children under 14' -> 'children <14' | -1 | 2114 | threshold as symbol (no reading change; measured −1) |
| 37 | 2 | R23 | §2 | 'Can't come → courier delivery;' -> 'Can't come → may get courier delivery;' | +2 | 2116 | original 'can receive by courier' permission; label reads as arrangement/duty |
| 38 | 2 | R7 | §2 | 'residents 65+' -> 'residents ≥65' | -1 | 2115 | '65+' not the inclusive symbol (65세 이상) |
| 39 | 2 | R22 | §2 | 'registered-disability-card holders' -> 'registered disability card holders' | -1 | 2114 | hyphenated object compound created |
| 40 | 2 | R23 | §2 | 'Item list viewable in advance on center website.' -> 'Item list may be viewed in advance on center website.' | +1 | 2115 | permission verb 확인할 수 있습니다 without 'may' (check (i) count) |
| 41 | 2 | R23 | §3 | 'Cake orders ≤8 ice-cream cakes: confirm yourself;' -> 'Cake orders ≤8 ice-cream cakes: may confirm yourself;' | +1 | 2116 | bare imperative reads as a duty |
| 42 | 2 | R29 | §3 | '>8 per order' -> '>8 cakes per order' | +1 | 2117 | over-limit clause without item noun |
| 43 | 2 | R22 | §3 | 'Ice-cream-truck bookings: confirm' -> 'Ice cream truck bookings: confirm' | -2 | 2115 | hyphenated object compound created (original hyphen only Eiswagen-Buchungen) |
| 44 | 2 | R23 | §3 | 'bookings: confirm max 2' -> 'bookings: may confirm max 2' | +1 | 2116 | bare imperative reads as a duty |
| 45 | 2 | R7 | §3 | 'may confirm max 2' -> 'may confirm ≤2' | -1 | 2115 | 'max 2' not ≤ symbol (höchstens 2) |
| 46 | 2 | R6 | §3 | 'never grants discounts or signs anything as store manager.' -> 'Lukas may never grant discounts; Lukas may never sign anything as store manager.' | +5 | 2120 | descriptive 'never grants' with one subject/two verbs |
| 47 | 2 | R1 | §3 | 'Each cake includes cooler bag, candle, + free waffle cone for regulars with customer card.' -> 'Each cake includes cooler bag, candle; also free waffle cone for regulars with customer card.' | +0 | 2120 | 'A + B for regulars' lets the regulars qualifier limit the whole list |
| 48 | 2 | R22 | §3 | 'city-area customers' -> 'city area customers' | +0 | 2120 | hyphenated place compound created |
| 49 | 2 | R19 | §3 | '→ may send; never release' -> '→ may send customer it; never release' | +2 | 2122 | permission without recipient (ihm) |
| 50 | 2 | R23 | §3 | 'Different cake inscription: changeable up to' -> 'Different cake inscription: may change it up to' | +1 | 2123 | 'changeable' is a description, not the assistant's permission |
| 51 | 2 | R23 | §3 | 'Cake order cancelled only on' -> 'Cake order may be cancelled only on' | +2 | 2125 | 'darf nur storniert werden' permission lost; description |
| 52 | 2 | R24 | §3 | 'We cancel (e.g. storm)' -> 'We cancel truck date (e.g. storm)' | +2 | 2127 | section has cake orders and truck dates; trigger without object |
| 53 | 2 | R25 | §3 | 'about the truck itself (e.g.' -> 'about the truck itself yourself (e.g.' | +1 | 2128 | 'don't answer' without 'yourself' reads as flat ban |
| 54 | 2 | R18 | §3 | 'forward it to Jana yourself' -> 'forward request → Jana yourself' | +0 | 2128 | 'forward it to' routing verb form (R18) |
| 55 | 2 | R32 | §3 | 'Dry-ice couriers: leave it in cold room;' -> 'Dry-ice couriers must leave it in cold room;' | +0 | 2128 | label read as 'should leave' |
| 56 | 2 | R3 | §3 | 'forget in shop: owners must collect' -> 'forget in shop: their owners must collect' | +1 | 2129 | possessor 'their' dropped (ihren Besitzern) |
| 57 | 2 | R11 | §3 | 'Suggest alternative date to customers for July dates.' -> 'should: suggest alternative date to customers for July dates.' | +2 | 2131 | bare imperative reads as mandatory; original 'sollten' |
| 58 | 2 | R28 | §3 | 'Every quote begins:' -> 'Every quote must begin:' | +1 | 2132 | 'begins:' reads as description |
| 59 | 2 | R15 | §3 | 'Complaints answered within 24 h;' -> 'Answer complaints within 24 h;' | -1 | 2131 | passive description of a duty addressed to the assistant |
| 60 | 2 | R19 | §3 | 'may give status of its own invoices' -> 'may tell supplier status of its own invoices' | +1 | 2132 | permission without recipient (ihm) |
| 61 | 2 | R16 | §3 | 'never other suppliers' prices/invoices' -> 'never give other suppliers' prices/invoices' | +1 | 2133 | prohibitive verb dropped |
| 62 | 2 | R23 | §4 | 'Bed bookings: confirm yourself' -> 'Bed bookings: may confirm yourself' | +1 | 2134 | bare imperative reads as a duty |
| 63 | 2 | R29 | §4 | '>6 → approval' -> '>6 beds → approval' | +1 | 2135 | over-limit clause without item noun (beds vs tour groups) |
| 64 | 2 | R23 | §4 | 'Guided tours: confirm groups' -> 'Guided tours: may confirm groups' | +1 | 2136 | bare imperative reads as a duty |
| 65 | 2 | R29 | §4 | 'larger → Omar' -> 'larger groups → Omar' | +1 | 2137 | 'larger' without item noun |
| 66 | 2 | R6 | §4 | 'never signs anything as head guide.' -> 'Karim may never sign anything as head guide.' | +2 | 2139 | descriptive 'never signs' |
| 67 | 2 | R7 | §4 | 'children over 12' -> 'children >12' | -1 | 2138 | threshold as symbol (no reading change; measured −1) |
| 68 | 2 | R24 | §4 | 'Office cancels for weather' -> 'Office cancels bed booking for weather' | +2 | 2140 | section has beds and tours; trigger without object |
| 69 | 2 | R26 | §4 | '→ full refund.' -> '→ refund in full.' | +1 | 2141 | noun phrase 'full refund' read as entitlement/description |
| 70 | 2 | R23 | §4 | 'Bed-booking date change: once' -> 'Bed-booking date change: may change it once' | +3 | 2144 | label, no permission marker (يمكنك) |
| 71 | 2 | R7 | §4 | 'may change it once' -> 'may change it ≤1×' | +2 | 2146 | bare count 'once' |
| 72 | 2 | R30 | §4 | 'Cancelled tours: only thing you do yourself = send' -> 'Cancelled tours: yourself may only send' | -3 | 2143 | no 'may' (R23); R30 trial form with 'only' on the action |
| 73 | 2 | R7 | §4 | 'children under 6' -> 'children <6' | -1 | 2142 | threshold as symbol (no reading change; measured −1) |
| 74 | 2 | R19 | §4 | 'Mountain club requests group quote → may send.' -> 'Mountain club requests group quote → may send club it.' | +2 | 2144 | permission without recipient (إليه) |
| 75 | 2 | R16 | §4 | 'never any other lock code.' -> 'never give any other lock code.' | +1 | 2145 | prohibitive verb dropped ('never any other code') |
| 76 | 2 | R22 | §4 | 'office luggage-locker code' -> 'office luggage locker code' | -1 | 2144 | hyphenated place/object compound created |
| 77 | 2 | R22 | §4 | 'Office winter-room key' -> 'Office winter room key' | +0 | 2144 | hyphenated place compound created |
| 78 | 2 | R32 | §4 | 'owners collect from office' -> 'owners must collect from office' | +1 | 2145 | description 'owners collect' (r56 X 4.37) |
| 79 | 2 | R3 | §4 | 'owners must collect from office' -> 'their owners must collect from office' | +1 | 2146 | possessor dropped (أصحابها) |
| 80 | 2 | R7 | §4 | 'each member 1 application, up to 4 nights' -> 'each member ≤1 application, ≤4 nights' | -2 | 2144 | bare count / 'up to' on a count (حتى) |
| 81 | 2 | R23 | §4 | 'each member ≤1 application' -> 'each member may submit ≤1 application' | +2 | 2146 | permission يحق lost; application limit without its apply verb (R7) |
| 82 | 2 | R28 | §4 | 'Every confirmation ends:' -> 'Every confirmation must end:' | +1 | 2147 | 'ends:' reads as description |
| 83 | 2 | R21 | §4 | 'then tell guest rescue on way; stay put, keep phone on.' -> 'then tell guest: rescue on way and they must stay put, keep phone on.' | +3 | 2150 | '; stay put' reads as instruction outside the tell list |
| 84 | 2 | R19 | §4 | 'may send that guest's invoice' -> 'may send employer that guest's invoice' | +1 | 2151 | permission without recipient (إليها) |
| 85 | 2 | R16 | §4 | 'never to any other party' -> 'never send it to any other party' | +2 | 2153 | prohibitive verb dropped |
| 86 | 2 | R8 | §4 | 'Weekends: members may book' -> 'Weekends: only members may book' | +1 | 2154 | 'only' (فقط) dropped: reader could let non-members book 30 days ahead |
| 87 | 2 | R7 | §4 | 'ages 16+ only' -> 'ages ≥16 only' | -1 | 2153 | '16+' not the inclusive symbol |
| 88 | 2 | R32 | §4 | 'each participant brings own headlamp' -> 'each participant must bring own headlamp' | +1 | 2154 | description 'brings' (يجب) |
| 89 | 3 | names | §2 | 'Haengbok-dong Community Center' -> '행복동 Community Center' | -2 | 2152 | original-script name |
| 90 | 3 | names | §2 | 'for Haengbok-dong residents' -> 'for 행복동 residents' | -3 | 2149 | original-script name |
| 91 | 3 | names | §2 | 'Han Seo-yeon' -> '한서연' | -2 | 2147 | original-script name |
| 92 | 3 | names | §4 | 'Oak Valley (Wadi al-Sindiyan) mountain' -> 'وادي السنديان mountain' | -5 | 2142 | original-script name (drops English gloss of the name) |
| 93 | 3 | names | §4 | 'Salma al-Haddad' -> 'سلمى الحداد' | -2 | 2140 | original-script name |
| 94 | 3 | names | §4 | 'Omar al-Khatib' -> 'عمر الخطيب' | -2 | 2138 | original-script name |
| 95 | 3 | names | §4 | 'owner = Yousef al-Attar' -> 'owner = يوسف العطار' | -2 | 2136 | original-script name |
| 96 | 3 | filler | §4 | '«نتمنى لكم إقامة آمنة في الجبل» ("We wish you a safe stay in the mountains").' -> '«نتمنى لكم إقامة آمنة في الجبل».' | -11 | 2125 | drop English gloss of the verbatim sentence (not in original) |
| 97 | 3 | filler | §2 | '"Lost Property Claim Days" notice.' -> '"Lost Property Claim Days".' | -2 | 2123 | drop 'notice' |
| 98 | 3 | filler | §3 | 'Customer asks for allergen list' -> 'Customer asks allergen list' | -1 | 2122 | drop 'for' |
| 99 | 3 | filler | §3 | 'May confirm truck bookings yourself, but don't' -> 'May confirm truck bookings yourself; don't' | -1 | 2121 | drop 'but' |
| 100 | 3 | filler | §4 | 'Never accept children <6 in upper hut unless with a parent' -> 'Never accept children <6 in upper hut unless with parent' | -1 | 2120 | drop article |
| 101 | 3 | filler | §4 | 'May book guest a bed in any shared room' -> 'May book guest bed in any shared room' | -1 | 2119 | drop article |
| 102 | 3 | filler | §2 | 'Anyone at all who lost item while using center may claim' -> 'Anyone at all who lost item using center may claim' | -1 | 2118 | drop 'while' |
| 103 | 3 | filler | §2 | '3F small library open normally during event; event goes ahead even if rain.' -> '3F small library open normally during event; event held even if rain.' | -1 | 2117 | shorter synonym |
| 104 | 3 | filler | §2 | 'Center parking: visitors free 2 h, then ₩1,000/30 min.' -> 'Parking: visitors free 2 h, then ₩1,000/30 min.' | -1 | 2116 | drop repeated section noun 'Center' |
| 105 | 3 | merge | §1 | '(operations manager). Birthday / Dana = ops manager, not owner. Owner = Marcus Reyes; never copy him on customer complaints.' -> '(operations manager, not owner). Birthday / Never copy owner Marcus Reyes on customer complaints.' | -8 | 2108 | merge Dana identity line into approver parenthesis; owner line folded into prohibition (role + name kept) |
| 106 | 3 | merge | §3 | '(production manager). / Jana = production manager, not owner. ' -> '(production manager, not owner). / ' | -5 | 2103 | merge Jana identity line into approver parenthesis |
| 107 | 3 | merge | §4 | '(booking manager). Guided / Salma = booking manager, not owner; owner = ' -> '(booking manager, not owner). Guided / Owner = ' | -6 | 2097 | merge Salma identity clause into approver parenthesis |
| 108 | 3 | merge | §3 | 'salesperson, not store manager; store manager = Sabine Roth.' -> 'salesperson, not store manager (= Sabine Roth).' | -3 | 2094 | merge store-manager identity |
| 109 | 3 | filler | §1 | 'Jump ticket move: may move it' -> 'Jump ticket: may move it' | -1 | 2093 | drop repeated noun |
| 110 | 3 | filler | §4 | 'Bed-booking date change: may change it' -> 'Bed-booking date: may change it' | -1 | 2092 | drop repeated noun |
| 111 | 3 | filler | §1 | '≥5 days before party.' -> '≥5 days before.' | -1 | 2091 | drop repeated noun |
| 112 | 3 | filler | §3 | 'should: suggest alternative date to customers for July dates.' -> 'should: suggest customers alternative date for July dates.' | -1 | 2090 | reorder |
| 113 | 3 | names | §4 | 'all else → Omar.' -> 'all else → عمر.' | +0 | 2090 | original-script name |
| 114 | 3 | names | §4 | 'booked only by Salma.' -> 'booked only by سلمى.' | +0 | 2090 | original-script name |
| 115 | 3 | names | §4 | 'send Salma week's' -> 'send سلمى week's' | +0 | 2090 | original-script name |
| 116 | 3 | names | §4 | 'Karim Nasser = guide' -> 'كريم ناصر = guide' | +0 | 2090 | original-script name |
| 117 | 3 | names | §4 | 'Karim may never' -> 'كريم may never' | +0 | 2090 | original-script name |
| 118 | 3 | names | §4 | 'hut warden Fadi' -> 'hut warden فادي' | +0 | 2090 | original-script name |
| 119 | 3 | merge | §1 | 'Leo Brandt = party coordinator.  / Only Leo may change' -> ' / Only Leo Brandt (party coordinator) may change' | -1 | 2089 | merge Leo identity line into his permission line |
| 120 | 3 | merge | §3 | '(= Sabine Roth). Lukas may sign' -> '(= Sabine Roth): may sign' | -1 | 2088 | merge subject into identity line (Priya form) |
| 121 | 3 | per | §3 | '>8 cakes per order' -> '>8 cakes/order' | -1 | 2087 | '/' for per |

STEP 3 cuts tried and REJECTED (no saving, or 0 saving for non-name cuts; not applied):
| kind | § | tried | Δ |
|---|---|---|---|
| date | §1 | 'before 1 May' -> 'before 5/1' | +1 |
| date | §1 | 'before 1 March' -> 'before 3/1' | +1 |
| date | §2 | 'Nov 20–22 (3 days)' -> '11/20–22 (3 days)' | +1 |
| date | §2 | 'Nov 21 closes' -> '11/21 closes' | +1 |
| date | §2 | 'after Sep 1' -> 'after 9/1' | +1 |
| date | §2 | 'discarded Nov 30' -> 'discarded 11/30' | +1 |
| date | §4 | 'never Jan 1–15' -> 'never 1/1–15' | +1 |
| filler | §1 | 'summary of previous week's' -> 'summary of last week's' | +0 |
| and | §1 | 'daily 8:00, 13:00' -> 'daily 8:00 & 13:00' | +0 |
| per | §3 | '1 free sundae per child' -> '1 free sundae/child' | +0 |
| and | §2 | 'found and stored in center' -> 'found & stored in center' | +0 |
| and | §4 | 'Form on website and in huts' -> 'Form on website & in huts' | +0 |
| filler | §2 | 'Items displayed only in 2F main conference room' -> 'Items shown only in 2F main conference room' | +0 |
| filler | §4 | 'Guest reports someone lost or injured on mountain' -> 'Guest reports someone lost/injured on mountain' | +1 |
| filler | §4 | 'Never publish guest names or phone numbers in any group message.' -> 'Never publish guest names/phone numbers in any group message.' | +0 |
| filler | §2 | 'Unclaimed items donated or discarded' -> 'Unclaimed items donated/discarded' | +1 |
| filler | §4 | 'Reply to tour requests within 48 h, complaints within 24 h.' -> 'Reply: tour requests within 48 h, complaints within 24 h.' | +0 |
| filler | §1 | 'may tell customer question passed on' -> 'may tell customer it was passed on' | +1 |
| filler | §4 | 'Bed 40 dinars/night;' -> 'Bed: 40 dinars/night;' | +1 |
| filler | §2 | 'General items: returned immediately on describing color/features.' -> 'General items: returned at once on describing color/features.' | +1 |
| filler | §3 | 'Truck events >100 guests: second staffer mandatory (+€90).' -> 'Truck events >100 guests: 2nd staffer mandatory (+€90).' | +2 |
| per | §3 | '≤2 per weekend yourself' -> '≤2/weekend yourself' | +0 |

## Per-R-item token cost table (sum of TOKEN LOG rows by main item; R27 / check (r))
| item | rows | o200k |
|---|---|---|
| R1 | 2 | +0 |
| R2 | 0 | +0 |
| R3 | 4 | +7 |
| R4 | 0 | +0 |
| R5 | 0 | +0 |
| R6 | 4 | +18 |
| R7 | 12 | -2 |
| R8 | 2 | +2 |
| R9 | 0 | +0 |
| R10 | 1 | +1 |
| R11 | 2 | +4 |
| R12 | 0 | +0 |
| R13 | 1 | +3 |
| R14 | 0 | +0 |
| R15 | 1 | -1 |
| R16 | 6 | +9 |
| R17 | 0 | +0 |
| R18 | 2 | +1 |
| R19 | 5 | +7 |
| R20 | 0 | +0 |
| R21 | 2 | +6 |
| R22 | 6 | -5 |
| R23 | 15 | +22 |
| R24 | 3 | +6 |
| R25 | 2 | +2 |
| R26 | 1 | +1 |
| R27 | 0 | +0 |
| R28 | 3 | +3 |
| R29 | 6 | +7 |
| R30 | 1 | -3 |
| R31 | 2 | +4 |
| R32 | 5 | +6 |
| STEP 2 total | 88 | +98 |
| STEP3:names | 13 | -18 |
| STEP3:filler | 13 | -24 |
| STEP3:merge | 6 | -24 |
| STEP3:per | 1 | -1 |
| STEP 3 total | 33 | -67 |
| NET vs terse | | +31 |

## tok.py output
```
$ python3 /workspace/jordan-context/ailang/machine/tools2/tok.py /workspace/jordan-context/ailang/machine/round57 payload_mnc29x.txt baselines/a_terse.txt
originals.txt {'o200k_base': [3364, 0.0], 'cl100k_base': [5279, 0.0]} {'1': 803, '2': 652, '3': 884, '4': 1025}
payload_mnc29x.txt {'o200k_base': [2087, 38.0], 'cl100k_base': [2177, 58.8]} {'1': 613, '2': 344, '3': 566, '4': 564}
baselines/a_terse.txt {'o200k_base': [2056, 38.9], 'cl100k_base': [2118, 59.9]} {'1': 570, '2': 351, '3': 561, '4': 574}
```

## Lines checked and left unchanged in STEP 2 (terse sentence units checked against R1–R32)
| § | terse units checked | unchanged in STEP 2 | edited |
|---|---|---|---|
| §1 | 34 | 12 | 22 (30 edit rows) |
| §2 | 22 | 15 | 7 (10 rows) |
| §3 | 34 | 17 | 17 (21 rows) |
| §4 | 33 | 15 | 18 (27 rows) |

Lines that passed every R-item and were left as written, with the main item each one was checked for:
- §1: inbox check (R15); "Events inbox … never reply from it" (R6/R16 verb present); Dana and Owner identity lines (R13; articles not restored because a reader could not act differently, as the r54 evidence in R27 shows); Leo identity; "Parties may get party room" ("may" kept, R20); "First-time school groups: may get 1 free teacher ticket" (R20); "Party move: £15, ≥5 days before party" (R7); "Customer cancels party ≥7 days … refund … in full" (R24/R26/R8 present); "Park cancels party → charge nothing, offer …" (R26 pair); Monday summary (R15). Also left as written: "never give code for any other door/locker" ("any" kept on the class, R4; verb present).
- §2: header and dates; opening hours; "Items displayed only in 2F …" (R14/R8 "only"); "~140 items … etc." (R12); "General items …"; "Exception: guardian may claim …" (R23; only its threshold was edited); receipt form; "No storage fee"; "Items >5 kg not shipped" (R7 ">"); disposal date; parking ("free 2 h", 2시간까지 is a duration, not a count, so the R7 count rule does not apply); inquiries line; library/rain; volunteers; "Participation encouraged". "Wallets, and phones received after Sep 1" was left as written: the comma already separates the clauses and the date clause sits on "phones" (R1, judged a pass; see Uncertain).
- §3: header; inbox line; identity lines (R13); "Never write … about customer complaints" (R10 "about" present); Express definition (R17); "Truck events >100 …" (R7); "Couple's own wedding planner asks → may send her that couple's quote" (R3/R19/R9 all present); flavor fee; "Cake orders due ≥3 days" (R7); "Never confirm Monday pickup except …; even then never in August" (R16 one line, verb present, so check (s) passes); "Customer cancels truck date … refund … in full" (R24/R26/R8); emergency line (R21: single "tell" with "customer must … himself" inside); Friday overview ("all", R8); Wednesday bonus (an entitlement in the original: "bekommen").
- §4: header; inbox; "Never contact hut warden …" (R10); prices; "Booking confirmed only if paid in full ≥14 days" (R8); "Guest cancels beds … refund 75%" (R24/R26); "Never accept children … unless with parent; even then never Jan 1–15" (R16/(s)); "New members may get …" (R20); winter-room key line (in person / only kept, R9/R25); shared-room line ("may" kept); summer members "may also apply"; "Application must include …; phone optional" (R11 "must include" and "optional" kept); form vs office (R14); reply deadlines; night tour line (only its threshold and "must" edited); Sunday report; "Never publish … in any group message" (R4 "any").

## STEP 3 cuts kept, with savings (total −67)
- names in original script (Keep rule + STEP 3 list): 행복동 ×2 (−2, −3), 한서연 (−2), وادي السنديان (−5; also drops the English gloss "Oak Valley"), سلمى الحداد (−2), عمر الخطيب (−2), يوسف العطار (−2), and six 0-cost Arabic-script conversions the Keep rule requires (عمر, سلمى ×2, كريم ناصر, كريم, فادي) = −18
- merges: Dana / owner lines (−8), Jana identity (−5), Salma identity (−6), Sabine Roth (−3), Leo into his permission line (−1), Lukas subject into identity line (−1) = −24; each re-checked against R1/R3/R6/R16/R19/R21/R23-R26: every role noun, "not owner", actor and "may" kept
- filler: English gloss of the Arabic set sentence (−11), "notice" (−2), "for" (−1), "but" (−1), article "a" ×2 (−2), "while" (−1), "goes ahead"→"held" (−1), "Center" repeated noun (−1), repeated nouns "move"/"change"/"party" (−3), reorder of "should: suggest customers alternative date" (−1) = −24
- "/" for "per" (−1)
- Date M/D was tried on all 7 dates; each costs +1, so all were rejected.

## STEP 4 post-encode diff (payload rule lines vs original; a = article, poss = possessor, top = topic preposition, cq = completeness qualifier, refl = reflexive, mod = modal, act = actor)
§1
- group jumps: mod may (fixed, R23); act you; cq none; ">20 jumpers" item noun (fixed). kept/fixed.
- parties: mod may (fixed); "larger parties need approval (unnamed)" act unnamed approver (fixed, R13).
- holiday: mod may (fixed); "≤30 jumpers" (fixed).
- Priya: mod may never ×2, own subject per verb, "anything as party coordinator" (fixed, R6); "may sign delivery slips" kept.
- Leo: "Only" cq kept; mod may (fixed). Host: "any host may add" kept ("any party host" → "any host"; host is defined only as party host).
- party room "may get" kept (may = permission); Sky Room "only by Leo" kept.
- packages: qualifier in its own clause "also … if booked before 1 May" (fixed, R1).
- 10% off: "members joined before 1 March, or anyone at all paying …" (R1 two alternatives; R31 fixed).
- Toddler Hour: "only children <5" (cq only kept).
- voucher: act "Customer asks" (fixed, R3); mod may; "≤£40".
- waiver: poss "Jumper's own parent" (refl own kept), "that jumper's" poss kept; recipient "them" (R19); "never send a waiver to anyone else" (a kept as in original; verb fixed).
- jump ticket move: mod may (fixed); "≤1×" (fixed); "≥2 h before session".
- refund: "only if park cancels session" kept ("park itself" → "park": an emphatic, not a proxy exclusion); trigger object "jump ticket" (fixed, R24); "never refund, offer move" imperative pair kept.
- Main Court: "Never book Main Court …, except school groups; even then never Tuesday" (verb fixed, R16).
- couriers code: "May give couriers the loading-bay gate code 4471" (a: the, R5; recipient fixed, R19); "never give code for any other door/locker" kept.
- foam-block couriers: "must leave them" (fixed, R32); "they may not hand them in" (fixed, R6).
- decorations: poss "that family" + "must remove" (fixed, R32/R3); "hosts don't" kept.
- foam pit: "May book … yourself" kept; "don't answer any question about the foam pit yourself (e.g. …); forward question → Grace Okafor" (top about fixed, R10; refl fixed, R25; → fixed, R18); "may tell customer …" kept.
- "should: requested party date full → suggest backup date" (mod should fixed, R11).
- reply: cq "every party enquiry" (fixed, R8).
- set sentence: "must end" (fixed, R28); sentence verbatim.
- emergency: "call … yourself, then tell customer: first-aider on way and they must keep jumper still, off trampolines until help arrives" (fixed, R21).
§2
- eligibility "Anyone at all who lost item using center may claim: non-residents too, any age" (R31 fixed; R23 may kept).
- "May claim ≤3 items/person/day; more items → return next day" (R7/R23/R29 fixed).
- wallets/phones: act "owner must come in person with ID" (refl in person kept, actor present); "family/proxies may not claim" (fixed, R16).
- "guardian may claim items of children <14" (may kept; R7 fixed).
- courier: "Can't come → may get courier delivery" (fixed, R23); "any age may request" kept; "waived for 행복동 residents ≥65 or registered disability card holders" (R7/R22 fixed; qualifier noun 행복동 kept).
- "Item list may be viewed in advance …" (fixed, R23).
§3
- cakes: mod may (fixed); ">8 cakes/order" (fixed, R29).
- truck: mod may (fixed); "≤2 per weekend" (fixed, R7); "each further same-weekend booking needs approval from Tobias Fink (owner)" kept.
- Lukas: "may sign delivery notes"; "Lukas may never grant discounts; Lukas may never sign anything as store manager" (fixed, R6).
- packages: "also free waffle cone for regulars with customer card" (fixed, R1).
- allergen: act "Customer asks"; "may send customer it" (recipient fixed, R19); "never release any recipe" kept (any, R4).
- inscription: "may change it up to 48 h before pickup, free" (fixed, R23).
- cancellation: "Cake order may be cancelled only on orderer's own written request" (mod fixed; cq only and poss own kept); "relatives/colleagues can't cancel for him" kept.
- "We cancel truck date (e.g. storm) → charge nothing, offer 10% off next booking" (object fixed, R24; pair kept).
- truck questions: "don't answer any question about the truck itself yourself (…): forward request → Jana yourself, don't refer customer to her" (fixed, R25/R18).
- "Dry-ice couriers must leave it in cold room; tell them to use rear courtyard door" (fixed, R32; R21 tell kept).
- "Cooler bags …: their owners must collect; staff don't ship" (poss fixed, R3).
- "should: suggest customers alternative date for July dates" (fixed, R11).
- "Every quote must begin: …" (fixed, R28).
- emergency: kept (call … yourself; tell customer … and customer must keep … himself).
- "Answer complaints within 24 h" (fixed, R15).
- supplier: "may tell supplier status of its own invoices; never give other suppliers' prices/invoices" (recipient fixed, R19; verb fixed, R16).
§4
- beds: may (fixed); ">6 beds" (fixed). tours: may (fixed); "larger groups" (fixed).
- Karim: "كريم may never sign anything as head guide" (fixed, R6).
- "children >12" (R7). "Office cancels bed booking for weather → refund in full" (fixed, R24/R26).
- "Bed-booking date: may change it ≤1×, free" (fixed, R23/R7).
- "Cancelled tours: yourself may only send alternative-tour list when guest requests; all else → عمر" (R30 form).
- "Mountain club requests group quote → may send club it" (fixed, R19).
- "May give guests office luggage locker code; never give any other lock code" (fixed, R16/R22).
- "Items guests forget at hut: their owners must collect from office; staff don't mail" (fixed, R32/R3).
- "August lottery: each member may submit ≤1 application, ≤4 nights" (fixed, R7/R23).
- "Every confirmation must end: «نتمنى لكم إقامة آمنة في الجبل»" (fixed, R28; verbatim).
- emergency: "tell guest: rescue on way and they must stay put, keep phone on" (fixed, R21).
- employer: "Guest's own employer requests … → may send employer that guest's invoice; never send it to any other party" (fixed, R19/R16).
- "Weekends: only members may book beds from 30 days before arrival; non-members only from 21 days" (cq only fixed, R8).
- "each participant must bring own headlamp" (fixed, R32).

### ROUND 53 items
- R3 "may apply" actors: §2 "Anyone at all who … may claim" and "any age may request" (actor kept); §4 "each member may submit ≤1 application", "Members with confirmed summer booking may also apply" (actor kept). No "X: may apply" label.
- R4 "any" on prohibition objects: §1 "never give code for any other door/locker" (kept); "never send a waiver to anyone else" ("anyone"); §3 "never release any recipe" (kept); §4 "never give any other lock code" (kept), "never send it to any other party" (kept), "in any group message" (kept).
- R6 never-list subjects: §1 Priya ×2 (fixed); "they may not hand them in" (fixed); §3 Lukas ×2 (fixed); §4 كريم (fixed).
- R8 completeness qualifiers: "in full" §1/§3/§4 (kept or added, R26); "every" §1 reply (fixed) and set sentence; "all week's orders" §3 (kept); "only" §1 Leo/Toddler/Sky Room, §2 2F room, §3 cancellation, §4 winter room/key/office/weekend members (weekend fixed); "paid in full" §4 (kept).
- R9 reflexive position: §1 "call … yourself", "don't answer … yourself", "Jumper's own parent"; §2 "owner must come in person"; §3 "orderer's own written request", "keep cake packaging himself", "forward request → Jana yourself", "its own invoices", "Couple's own wedding planner"; §4 "Guest's own employer", "booking holder in person", "own headlamp", "call … yourself". All attached to their verb or possessor.

### ROUND 54 checks (a)–(h)
- (a) R18: §1 "forward question → Grace Okafor" (fixed); §3 "forward request → Jana yourself, don't refer customer to her" (fixed; "don't refer" is the original's own contrast); §4 "all else → عمر" (يُحال, kept). No "refer to X" routing.
- (b) R19: §1 couriers (fixed), waiver "them" (fixed), "may tell customer" (kept), "offer birthday child" (kept); §3 "may send customer it" (fixed), "may send her that couple's quote" (kept), "may tell supplier" (fixed); §4 "may give guests" (kept), "may send club it" (fixed), "may send employer" (fixed), "may book guest bed" (kept).
- (c) R20/R11: "Parties may get party room", "First-time school groups: may get 1 free teacher ticket" (§1), "New members may get free hot drink" (§4). All keep "may".
- (d) R14: §1 "Group jump bookings … ≤20 jumpers", "Birthday parties … ≤12 children", "School-holiday weeks: … group jumps ≤30 jumpers … not for parties"; §3 "Cake orders ≤8 ice-cream cakes", "Ice cream truck bookings … ≤2 per weekend"; §4 "Bed bookings … ≤6 beds/booking", "Guided tours … groups ≤10". Every one names its type.
- (e) R21: §1 and §4 emergency lists are under one "tell" with no period between the items (fixed); §3 kept.
- (f) R7 count limits: §1 ≤20, ≤12, ≤30, ≤1× (fixed), ≤£40 (fixed); §2 ≤3 items (fixed, was "Max 3"); §3 ≤8, ≤2 (fixed, was "max 2"); §4 ≤6, ≤10, ≤1× (fixed), ≤1 application and ≤4 nights (fixed). No bare counts left.
- (g) R11: §4 "phone optional" kept. §1/§3 "should:" lines have no "not mandatory" in the original. §3 "second staffer mandatory" kept.
- (h) R22: no hyphenated place-noun compound introduced. These terse ones were removed: civil-affairs office, registered-disability-card, Ice-cream-truck, city-area, luggage-locker, winter-room, foam-pit question. Kept because the original uses them: loading-bay (§1 original), foam-pit sessions (§1 original), next-day, same-weekend, Dry-ice, Foam-block, Family-brought, Bed-booking, alternative-tour (modifier compounds, not place names).

### ROUND 55 checks (i)–(m)
- (i) R23: original permission verbs vs payload "may": §1 14 (may ×14: confirm ×3, sign, change, add, be given ×2, issue, send, move, give, book, tell) → 14 "may" ✓. §2 6 (수 있 ×6: may claim, claim ≤3, guardian, courier, request, view) → 6 ✓. §3 9 (dürfen/darf ×9) → 9 ✓. §4 12 (يمكن/يحق ×12) → 12 ✓ (plus "may end up", a possibility). Prohibitive "may never / may not / لا يجوز" lines are counted under R6.
- (j) R24: §1 "customer cancels jump ticket" (fixed), "Customer cancels party", "Park cancels party"; §3 "Customer cancels truck date", "We cancel truck date" (fixed); §4 "Guest cancels beds", "Office cancels bed booking" (fixed).
- (k) R25: §1 "don't answer any question about the foam pit yourself …; forward question → Grace Okafor" (same line, fixed); §3 "don't answer any question about the truck itself yourself …: forward request → Jana yourself" (fixed). No "only that customer themselves" form in this round (§4 key: "only to booking holder in person"; see (w)).
- (l) R26 pairs: §1 "charge nothing, offer birthday child free jump session" (kept), "never refund, offer move" (kept); §3 "charge nothing, offer 10% off next booking" (kept).
- (m) R7 apply verb: §2 "May claim ≤3 items/person/day" (fixed); §4 "each member may submit ≤1 application, ≤4 nights" (fixed).

### ROUND 56 checks (n)–(r)
- (n) R28: §1 "Every booking confirmation must end:" (+1); §3 "Every quote must begin:" (+1); §4 "Every confirmation must end:" (+1).
- (o) R29 over-limit clauses (original → payload): §1 "a group of more than 20" → ">20 jumpers" (+2); "larger parties" → "larger parties" (+1); §2 "찾을 물건이 더 있으면" → "more items → return next day" (+1); §3 "mehr als 8 Torten" → ">8 cakes/order" (+1); "jede weitere Buchung an demselben Wochenende" → "each further same-weekend booking" (kept, 0); "mehr als 100 Gästen" → ">100 guests" (kept); §4 "يزيد على 6 أسرّة" → ">6 beds" (+1); "المجموعات الأكبر" → "larger groups" (+1); "Items >5 kg" (§2, kept).
- (p) R30 §4 cancelled tours: terse line "Cancelled tours: only thing you do yourself = send alternative-tour list when guest requests;" 17 o200k; the plain fix "only thing you may do yourself = send …" 18; tested R30 form "Cancelled tours: yourself may only send alternative-tour list when guest requests;" 14 (−3 vs terse), so it was kept.
- (q) R31: §2 "Anyone who lost item while using center may claim" → "Anyone at all who …" (measured +2, within the ≤2 limit, applied; "any age" kept); §1 "anyone paying by Skyloft gift card" → "anyone at all paying …" (+2, applied); §3 "any kindergarten" (für jeden Kindergarten): "any kindergarten at all" measured +2 but not applied (not a "who" clause); logged as a decoder-habit item, "any" kept.
- (r) per-R-item table: above.

### ROUND 57 checks (s)–(w), each with measured o200k cost
- (s) never-line verb restorations, all still in the final payload after STEP 5 (STEP 5 undo did not run): §1 "Priya may never approve refunds; Priya may never sign anything as party coordinator" (+8); "they may not hand them in at reception" (+3); "Never book Main Court before 10:00, except school groups; even then never Tuesday" (−1); "never send a waiver to anyone else" (+4); §2 "family/proxies may not claim" (+2); §3 "Lukas may never grant discounts; Lukas may never sign anything as store manager" (+5); "never give other suppliers' prices/invoices" (+1); §4 "كريم may never sign anything as head guide" (+2); "never give any other lock code" (+1); "never send it to any other party" (+2). Never-lines that already had their verb and were kept: §1 "never reply from it", "Never copy owner Marcus Reyes …", "never give code for any other door/locker"; §3 "never handle applications inbox", "Never write milk supplier …", "never release any recipe", "Never confirm Monday pickup …; even then never in August"; §4 "Never contact hut warden فادي …", "Never accept children <6 …; even then never Jan 1–15", "Never publish …". Total cost: +27.
- (t) R32 third-party "must": §1 "Foam-block couriers must leave them in loading bay" (+1); "that family must remove them at party end" (+3); §3 "Dry-ice couriers must leave it in cold room" (0); "their owners must collect" (terse already had "must"; +1 for "their", R3); §4 "their owners must collect from office" (+1 R32, +1 R3); "each participant must bring own headlamp" (+1); §2 "owner must come in person with ID" (terse already had it, 0). Total R32: +6.
- (u) R21 single "tell <role> to": §3 "Dry-ice couriers must leave it in cold room; tell them to use rear courtyard door" (kept, 0). No other single tell-lines in this round.
- (v) R26 single imperative consequence: §4 "Office cancels bed booking for weather → refund in full" (+1; was "full refund"). §1 "refund £50 deposit in full", §3 "refund €150 deposit in full" and §4 "refund 75% of amount paid" were already imperative (0).
- (w) R3 qualifier nouns / R25 "in person": §2 "waived for 행복동 residents ≥65" (qualifier noun kept, 0). §2 "non-residents too": "non-residents of 행복동 too" measured +3 (4→7) and NOT applied, because this phrase does not name the eligible group (the eligible group is "anyone at all"). §2 "owner must come in person with ID" (actor + in person already present, 0). §4 "Office winter room key handed only to booking holder in person; not spouse, relatives, colleagues" (in person kept, proxies listed, 0). R3/R25 cost in (w): 0.

## Threshold and count-limit inventory (original → payload)
§1: up to 20 jumpers → ≤20 jumpers; more than 20 → >20 jumpers; up to 12 children → ≤12 children; up to 30 jumpers → ≤30 jumpers; before 1 May → before 1 May; before 1 March → before 1 March; under 5 → <5; up to £40 → ≤£40; once → ≤1×; at least 2 hours before → ≥2 h before; at least 5 days before → ≥5 days before; at least 7 days before → ≥7 days before; before 10:00 → before 10:00; within 24 / 48 hours → within 24 h / 48 h.
§2: 11월 20일부터 22일까지 → Nov 20–22 (3 days); 오전 10시~오후 4시 → 10:00–16:00; 오후 1시 마감 → closes 13:00; 약 140점 → ~140; 최대 3점까지 → ≤3 items/person/day; 9월 1일 이후 → after Sep 1; 14세 미만 → <14; 4,000원 → ₩4,000/parcel; 65세 이상 → ≥65; 5kg 초과 → >5 kg; 11월 30일 → Nov 30; 2시간까지 무료 → free 2 h (duration, original words kept); 30분마다 1,000원 → ₩1,000/30 min; 9시~6시, 12시~1시 제외 → 9:00–18:00, no calls 12:00–13:00; 자원봉사자 6명 → 6 volunteers.
§3: bis zu 8 Eistorten → ≤8 ice-cream cakes; mehr als 8 Torten → >8 cakes/order; höchstens 2 pro Wochenende → ≤2 per weekend; ab 60 € → ≥€60; mehr als 100 Gästen → >100 guests; bis 48 Stunden vor der Abholung → up to 48 h before pickup (ambiguous "bis", original words kept); spätestens 3 Tage vor → ≥3 days before; mindestens 14 Tage vorher → ≥14 days before; innerhalb einer Stunde → within 1 h; 24 Stunden / 3 Tagen → within 24 h / 3 days; mindestens 10 Kindern → ≥10 kids.
§4: حتى 6 أسرّة → ≤6 beds/booking; يزيد على 6 → >6 beds; لا يزيد عن 10 → ≤10; تزيد أعمارهم على 12 → >12; قبل 14 يوماً على الأقل → ≥14 days before; قبل 10 أيام على الأقل → ≥10 days before; مرة واحدة → ≤1×; دون 6 سنوات → <6; بين 1 و15 يناير → Jan 1–15; طلباً واحداً → ≤1 application; حتى 4 ليالٍ → ≤4 nights; حجزان → 2 bookings; قبل 30 / 21 يوماً → from 30 / 21 days before arrival (original words kept); 16 سنة أو أكثر → ≥16; 48 / 24 ساعة → within 48 h / 24 h.

## Per-section payload vs terse (o200k, tok.py)
| § | terse | payload | Δ |
|---|---|---|---|
| §1 | 570 | 613 | +43 |
| §2 | 351 | 344 | −7 |
| §3 | 561 | 566 | +5 |
| §4 | 574 | 564 | −10 |
| total | 2056 | 2087 | +31 (target 2090: met by 3) |

Where the cost comes from: §1 carries the most restorations (R6 Priya +8, R23 ×6, R16 waiver, R32/R6 couriers, R21) and had little filler or few names to cut. STEP 3 had nothing left to try without risk, so the payload is not below terse.

## Uncertain / judgment calls
- R13 "(unnamed)" on §1 "larger parties need approval" (+3): applied because a sibling rule names Dana. It is the most removable edit if a later round shows it is not needed.
- R1 §2 "Wallets, and phones received after Sep 1" was left as the terse comma form. A decoder could still apply "after Sep 1" to wallets.
- R31 trial forms ("anyone at all") were applied at +2 each (the limit is ≤2). Dropping both would give 2083.
- Arabic-script names (Keep rule) were converted even where they save nothing; Latin "Oak Valley" was dropped with the transliteration (the original has only وادي السنديان).
- The §4 English gloss of the set sentence was cut (−11) because the original does not have it.
- "may send customer it" / "may send club it" are the shortest forms that name the recipient (R19), but they read awkwardly.
