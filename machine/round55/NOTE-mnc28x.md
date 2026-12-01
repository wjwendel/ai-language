# NOTE — MNC28x-R55 encoder, round55

## Files opened
- /workspace/jordan-context/ailang/machine/round55/MNC28x-R55-RULES.md
- /workspace/jordan-context/ailang/machine/round55/originals.txt
- /workspace/jordan-context/ailang/machine/round55/baselines/a_terse.txt
(Also run, not read: tools2/tok.py for STEP 5. No other file opened.)

## Counts (python3 tiktoken o200k_base)
- originals.txt: 3500
- a_terse.txt: 2140
- payload_mnc28x.txt: **2174** (+34 vs terse)
- TARGET = 2140 + round(0.01 × 3500) = 2140 + 35 = **2175** → **met** (1 token under). Goal "below terse" **not met** (+34).
- Budget breakdown: STEP 2 restorations +113; STEP 3 cuts −46; STEP 5 undo of R5 "the" not required −3; STEP 5 further cuts −30. Net +34.

## Method summary
- STEP 1: copied a_terse.txt as the starting payload (2140), §N lines kept.
- STEP 2: every rule-bearing line of each original section diffed against the matching terse line against R1–R27; 51 edits (+113), each measured one by one (see TOKEN LOG).
- STEP 3: no-risk cuts tried first (M/D dates — all rejected, they cost +1..+3 tokens against "1 Mar"/"12 Dec" forms; original-script names; ":00" drops; labels; "/" for per; parentheses). Rejected cuts (0 or + tokens) not kept. ":00" drops on "Mon 9:00", "Fri 15:00" and "month 10:00/12:00/14:00" were NOT kept although they saved tokens, because "Fri 15:" / "month 10:" can be read as a date or month (decode risk).
- STEP 4: diff list below; no further mismatch found after STEP 2 (two 0-token R26 fixes were folded into STEP 2 rows 32 and 43 after the STEP 4 (l) check).
- STEP 5: first count 2187 after STEP 3 (+12 over target). Re-checked STEP 2 edits: undid only the R5 "the" on the three courier code lines (a code uniquely named by place + number cannot be misidentified; no wrong action possible) −3. All other STEP 2 edits re-checked as required by an R-item (kept). Further STEP 3-type cuts −30 → 2174 (target met).

## TOKEN LOG (in order; running total = whole payload o200k)
| # | step | before -> after | tokens | R-item / cut kind | how a reader of the terse line could act wrongly (STEP 2) | running total |
|---|---|---|---|---|---|---|
| 1 | S2 | 'only Ralph approves refunds' -> 'only Ralph may approve refunds' | +1 | R23 | 'approves' reads as a description/duty, not the exclusive permission 'may approve' | 2141 |
| 2 | S2 | 'Bev may approve extra walk-behind bookings, repair quotes; never refunds, never anything as owner.' -> 'Bev may approve repair quotes, extra walk-behind bookings; Bev must never sign off refunds; Bev must never approve anything as owner.' | +7 | R6 (+R1 order) | verbless 'never refunds, never anything as owner' is descriptive with one subject; 'extra' could spread to quotes | 2148 |
| 3 | S2 | 'Bookings: walk-behind ≤6/day yourself;' -> 'Bookings: may accept walk-behind ≤6/day yourself;' | +2 | R23 | bare '≤6/day yourself' can read as a quota/duty, not a permission | 2150 |
| 4 | S2 | '1 Mar–31 May: ≤9/day yourself (walk-behind only).' -> '1 Mar–31 May: may accept ≤9/day yourself (walk-behind only).' | +2 | R23 | same: permission without 'may' | 2152 |
| 5 | S2 | 'Ride-on ≤2/day; >2/day need approval.' -> 'Ride-on: may accept ≤2/day; >2/day need approval (unnamed).' | +6 | R23 + R13 | permission without 'may'; sibling rule names Bev, so a reader could route ride-on approval to Bev | 2158 |
| 6 | S2 | 'Quotes: repair <£250 yourself;' -> 'Quotes: may send repair <£250 yourself;' | +2 | R23 | bare 'repair <£250 yourself' reads as a duty/label | 2160 |
| 7 | S2 | 'Workshop cancels: no charge, offer' -> 'Workshop cancels: charge nothing, offer' | +0 | R26 | noun phrase + bare imperative was decoded as 'should offer' | 2160 |
| 8 | S2 | 'Past-invoice copy request: may send yourself;' -> 'Customer asks for past-invoice copy: may send it to customer yourself;' | +5 | R3 + R19 | no asker and no recipient: could send to whoever requests, or to a third party | 2165 |
| 9 | S2 | 'may give collection date, nothing on prices.' -> 'may tell gardener collection date, nothing about prices.' | +1 | R19 + R10 | recipient dropped (could tell someone else); 'on' narrower than 'about' | 2166 |
| 10 | S2 | 'on invoice emails.' -> 'on any email about invoices.' | +2 | R4 + R10 | 'invoice emails' narrower than any email about invoices | 2168 |
| 11 | S2 | 'must be collected by owners.' -> 'must be collected by their owners.' | +1 | R3 | 'owners' generic vs the machines' own owners (rule example) | 2169 |
| 12 | S2 | 'Neighbour/courier may collect only with owner's personal written authorisation from owner's own email;' -> 'Never let neighbour/courier collect a machine unless owner personally authorised it in writing from owner's own email;' | +2 | R16 + R9 | prohibition turned into a permission; 'personal' on the noun, not the authorising verb | 2171 |
| 13 | S2 | 'Couriers: may give yard-gate code 4471,' -> 'May give couriers the yard gate code 4471,' | -1 | R19 + R22 + R5 | label 'Couriers:' not a recipient; hyphenated place compound introduced | 2170 |
| 14 | S2 | 'Warranty-claim questions: don't answer; forward to Sunita.' -> 'Don't answer any question about a warranty claim yourself; forward question → Sunita.' | +3 | R25 + R18 + R10 + R4 | flat ban without 'yourself'; 'forward to' can read as redirecting the customer | 2173 |
| 15 | S2 | 'then tell customer mechanic on way, they must close fuel tap themselves.' -> 'then tell customer: mechanic on way, and customer must close fuel tap themselves.' | +2 | R21/R3 | 'they' after 'mechanic' could make the mechanic the one closing the tap | 2175 |
| 16 | S2 | 'Teacher Zhou Jianguo,' -> 'Teacher 周建国,' | -1 | Keep (names in Hanzi) | name not as in the original script | 2174 |
| 17 | S2 | 'contact station head Lin Xiaoyan before 19 Dec,' -> 'contact station head 林晓燕 12月19日前,' | +0 | Keep (Hanzi) + R7 table | name not in Hanzi; 'before 19 Dec' fixes inclusivity the original (N日前) leaves open | 2174 |
| 18 | S2 | 'shave for those registered before 5 Dec.' -> 'shave for those registered 12月5日前.' | +1 | R7 table | 'before 5 Dec' fixes inclusivity of 12月5日前 which the original leaves open | 2175 |
| 19 | S2 | 'full materials fee paid before 8 Dec;' -> 'full materials fee paid 12月8日前;' | +1 | R7 table | same for 12月8日前 | 2176 |
| 20 | S2 | 'at activity-centre door; max 2 per household;' -> 'at activity centre door; ≤2/household;' | -1 | R22 + R7 | hyphenated place compound; count limit without ≤ | 2175 |
| 21 | S2 | 'only for people aged 70+ living alone, or any resident temporarily unable to go downstairs due to injury/illness;' -> 'only people aged ≥70 living alone, or any resident temporarily unable to go downstairs due to injury/illness, may apply;' | +1 | R3 (R53 who-may-apply) + R7 | 'only for' = service eligibility, original limits who may apply; '70+' not a fixed symbol | 2176 |
| 22 | S2 | 'One application form per household, max 2 people per form.' -> 'Each household may submit ≤1 application form; each form may list ≤2 people.' | +4 | R7 (count ≤N + apply verb) + R23 | bare counts; 可填写 permission without 'may' | 2180 |
| 23 | S2 | 'Forms from literature racks, ground-floor lobby of each building;' -> 'May pick up forms at literature racks, ground floor lobby of each building;' | +3 | R23 + R22 | 可…领取 permission lost; hyphenated place compound introduced | 2183 |
| 24 | S2 | 'ID number optional.' -> 'ID number: may add voluntarily.' | +3 | R23 (R11 voluntary kept) | 可自愿填写 permission marker missing | 2186 |
| 25 | S2 | 'Recommended: arrive' -> 'should: arrive' | +0 | R11 | not the 'should:' label | 2186 |
| 26 | S2 | 'never approve quotes, never sign anything as technical manager.' -> 'Davide must never approve a quote; Davide must never sign anything as technical manager.' | +7 | R6 | one subject, verbs share 'never' — decoder can move the actor | 2193 |
| 27 | S2 | 'On-site visits: ≤4/day yourself;' -> 'On-site visits: may schedule ≤4/day yourself;' | +2 | R23 | Puoi permission without 'may' | 2195 |
| 28 | S2 | 'Replacement loan machine: ≤3 days yourself;' -> 'Replacement loan machine: may grant ≤3 days yourself;' | +2 | R23 | Puoi permission without 'may' | 2197 |
| 29 | S2 | 'never lend to other venues or bring back to workshop (only our technicians collect).' -> 'bar must never lend them to other venues; bar must never bring them back to workshop, as only our technicians may collect them.' | +10 | R6 + R23 | one subject two verbs; possono permission described as 'collect' | 2207 |
| 30 | S2 | 'Discount ≤10% on parts yourself;' -> 'May give discount ≤10% on parts yourself;' | +2 | R23 | Puoi permission written as a label | 2209 |
| 31 | S2 | 'those cancellable free until shipped.' -> 'those may be cancelled free until shipped.' | +1 | R23 | si possono permission as adjective | 2210 |
| 32 | S2 | 'Company cancels: no charge.' -> 'Company cancels visit: charge nothing.' | +1 | R24 + R26 | section has visits and parts orders, trigger without object could extend to parts orders; noun-phrase consequence | 2211 |
| 33 | S2 | 'Service-report copy request from client: may send.' -> 'Client asks for service-report copy: may send it to client yourself.' | +4 | R3 + R19 + R9 | 'request from client' not actor-first; recipient and 'tu' dropped | 2215 |
| 34 | S2 | 'may send last 12 months;' -> 'may send accountant last 12 months;' | +1 | R19 | inviargli recipient dropped | 2216 |
| 35 | S2 | 'Machine rental contract questions (price, duration, termination): don't answer; forward to Ornella;' -> 'Don't answer any question about machine rental contracts (e.g. price, duration, termination) yourself; forward question → Ornella;' | +7 | R25 + R18 + R10 + R12 + R4 | flat ban; closed list (come = open); routing as 'forward to' | 2223 |
| 36 | S2 | 'on any contract email.' -> 'on any email about contracts.' | +1 | R10 | 'su' topic → about | 2224 |
| 37 | S2 | 'Couriers: may give warehouse gate code 5582;' -> 'May give couriers the warehouse gate code 5582;' | +0 | R19 + R5 | label not recipient | 2224 |
| 38 | S2 | 'Should remind bars' -> 'should: remind bars' | +1 | R11 | sentence 'Should' not the label | 2225 |
| 39 | S2 | 'then tell client technician on way, they must switch off' -> 'then tell client: technician on way, and client must switch off' | +2 | R21/R3 | 'they' after technician blurs who switches off | 2227 |
| 40 | S2 | 'Only Tadeusz waives deposits.' -> 'Only Tadeusz may waive deposits.' | +0 | R23 | może written as description | 2227 |
| 41 | S2 | 'never signs contracts as owner.' -> 'Halina must never sign contracts as owner.' | +3 | R6 | descriptive 'never signs' | 2230 |
| 42 | S2 | 'wheelchair/walker ≤14 days yourself;' -> 'wheelchair/walker: may extend ≤14 days yourself;' | +3 | R23 | Możesz permission without 'may' | 2233 |
| 43 | S2 | 'shorter yourself.' -> 'shorter: may accept yourself.' | +3 | R23 | możesz permission without 'may' | 2236 |
| 44 | S2 | 'Client cancels on delivery day: charge 40 zł. Rental cancels: no charge.' -> 'Client cancels delivery on delivery day: charge 40 zł. Rental shop cancels delivery: charge nothing.' | +3 | R24 + R3 + R26 | trigger without object (rentals vs deliveries); 'Rental cancels' blurs the actor; noun-phrase consequence | 2239 |
| 45 | S2 | 'Contract copy request: may send;' -> 'Client asks for contract copy: may send it to client;' | +5 | R3 + R19 | no asker, no recipient | 2244 |
| 46 | S2 | 'Health-fund reimbursement queries go to Halina;' -> 'Forward every query about health-fund reimbursement → Halina;' | +2 | R18 + R10 + R8 | 'go to' is a description (redirect the client?) | 2246 |
| 47 | S2 | 'Bed-availability queries: may give free-unit count shown in system.' -> 'Client asks about bed availability: may give client free-unit count shown in system.' | +2 | R3 + R19 | no asker, no recipient (mu) | 2248 |
| 48 | S2 | 'by client/family before pickup;' -> 'by client themselves or their family before pickup;' | +2 | R9 + R3 | 'sam klient' reflexive and possessor 'jego rodzina' lost | 2250 |
| 49 | S2 | 'Couriers: may give car-park barrier code 3916; never any other code' -> 'May give couriers the car park barrier code 3916; never give any other code' | +0 | R19 + R22 + R16 | label not recipient; hyphenated place compound; prohibition lost its verb | 2250 |
| 50 | S2 | 'Should offer client' -> 'should: offer client' | +1 | R11 | sentence 'Should' not the label | 2251 |
| 51 | S2 | 'then tell client technician on way, they must unplug' -> 'then tell client: technician on way, and client must unplug' | +2 | R21/R3 | 'they' after technician blurs who unplugs | 2253 |
| 52 | S3 | 'Sunshine Garden (阳光苑)' -> '阳光苑' | -5 | original-script name |  | 2248 |
| 53 | S3 | 'Mingde Hairdressing School' -> '明德美发学校' | -1 | original-script name |  | 2247 |
| 54 | S3 | 'clients over 75' -> 'clients >75' | -1 | threshold symbol |  | 2246 |
| 55 | S3 | 'customer booked before' -> 'booked before' | -1 | filler |  | 2245 |
| 56 | S3 | 'Two gates: yard gate (Mill Street), front gate (Hollin Lane).' -> 'Gates: yard (Mill Street), front (Hollin Lane).' | -2 | repeated noun |  | 2243 |
| 57 | S3 | 'Prices: wheelchair' -> 'Wheelchair' | -1 | repeated noun |  | 2242 |
| 58 | S3 | 'Roles: Bev' -> 'Bev' | -1 | label |  | 2241 |
| 59 | S3 | 'Roles: Chiara' -> 'Chiara' | -2 | label |  | 2239 |
| 60 | S3 | 'Roles: Halina' -> 'Halina' | -2 | label |  | 2237 |
| 61 | S3 | 'Bookings: may accept' -> 'May accept' | -2 | label |  | 2235 |
| 62 | S3 | 'Quotes: may send repair' -> 'May send repair quote' | -1 | label |  | 2234 |
| 63 | S3 | 'Extensions: wheelchair/walker: may extend' -> 'May extend wheelchair/walker' | -3 | label |  | 2231 |
| 64 | S3 | '9:00–16:00' -> '9–16' | -4 | drop :00 |  | 2227 |
| 65 | S3 | 'daily 9:00–17:00' -> 'daily 9–17' | -4 | drop :00 |  | 2223 |
| 66 | S3 | 'Mon–Fri 9:00–18:00; Sat until 13:00 only.' -> 'Mon–Fri 9–18; Sat until 13 only.' | -6 | drop :00 |  | 2217 |
| 67 | S3 | 'Orders after 15:00:' -> 'Orders after 15:' | -2 | drop :00 |  | 2215 |
| 68 | S3 | 'Mon–Sat 8:00, 12:00, 16:00.' -> 'Mon–Sat 8, 12, 16.' | -6 | drop :00 |  | 2209 |
| 69 | S3 | 'from 8:00 that day' -> 'from 8 that day' | -2 | drop :00 |  | 2207 |
| 70 | S5U | 'May give couriers the yard gate code' -> 'May give couriers yard gate code' | -1 | STEP5 undo R5 'the' (not required) | code uniquely identified by name+number; no wrong action possible | 2206 |
| 71 | S5U | 'May give couriers the warehouse gate code' -> 'May give couriers warehouse gate code' | -1 | STEP5 undo R5 'the' (not required) | same | 2205 |
| 72 | S5U | 'May give couriers the car park barrier code' -> 'May give couriers car park barrier code' | -1 | STEP5 undo R5 'the' (not required) | same | 2204 |
| 73 | S5C | 'Customer asks for past-invoice copy' -> 'Customer asks past-invoice copy' | -1 | drop 'for' (R3 form 'guest asks voucher') |  | 2203 |
| 74 | S5C | 'Client asks for service-report copy' -> 'Client asks service-report copy' | -1 | drop 'for' |  | 2202 |
| 75 | S5C | 'Client asks for contract copy' -> 'Client asks contract copy' | -1 | drop 'for' |  | 2201 |
| 76 | S5C | 'about a warranty claim' -> 'about warranty claims' | -1 | article (non-protected) |  | 2200 |
| 77 | S5C | 'community winter free-haircut day notice.' -> 'community winter free-haircut day.' | -1 | filler noun |  | 2199 |
| 78 | S5C | 'children under 6' -> 'children <6' | -1 | threshold symbol (<N table) |  | 2198 |
| 79 | S5C | 'bar must never bring them back to workshop, as only our technicians may collect them.' -> 'bar must never bring them back to workshop; only our technicians may collect them.' | -1 | connector |  | 2197 |
| 80 | S5C | 'Hollin Lane Mower Works (lawn-mower repair workshop)' -> 'Hollin Lane Mower Works, lawn-mower repair workshop' | -1 | punct |  | 2196 |
| 81 | S5C | 'then tell customer: mechanic on way, and customer must' -> 'then tell customer: mechanic on way; customer must' | -1 | connector (R21 ';' form) |  | 2195 |
| 82 | S5C | 'then tell client: technician on way, and client must switch off' -> 'then tell client: technician on way; client must switch off' | -1 | connector (R21 ';' form) |  | 2194 |
| 83 | S5C | 'then tell client: technician on way, and client must unplug' -> 'then tell client: technician on way; client must unplug' | -1 | connector (R21 ';' form) |  | 2193 |
| 84 | S5C | '30 home slots, first-come by form receipt order, until full.' -> '30 home slots by form receipt order, until full.' | -4 | redundant filler |  | 2189 |
| 85 | S5C | 'On-site visits: may schedule ≤4/day yourself;' -> 'May schedule ≤4 on-site visits/day yourself;' | -1 | label |  | 2188 |
| 86 | S5C | 'Bed deposit 600 zł; bed returned damaged' -> 'Bed deposit 600 zł; returned damaged' | -1 | repeated noun |  | 2187 |
| 87 | S5C | 'hosts it 12 Dec' -> 'hosts 12 Dec' | -1 | filler pronoun |  | 2186 |
| 88 | S5C | 'need approval (unnamed)' -> 'need unnamed approval' | -2 | punct (R13 'unnamed' kept) |  | 2184 |
| 89 | S5C | 'Dyeing: ¥80' -> 'Dye: ¥80' | -1 | shorter noun |  | 2183 |
| 90 | S5C | 'estate activity centre (beside Bldg 2)' -> 'estate activity centre beside Bldg 2' | -2 | parentheses |  | 2181 |
| 91 | S5C | 'Bldg 3, 1F' -> 'Bldg 3 1F' | -1 | punct |  | 2180 |
| 92 | S5C | 'Client reports steam/boiling-water leak from boiler' -> 'Client reports boiler steam/boiling-water leak' | -1 | reorder (actor/object kept) |  | 2179 |
| 93 | S5C | 'Electric beds installed at client's home only by our driver.' -> 'Only our driver installs electric beds at client's home.' | -1 | passive→active (actor+'only' kept) |  | 2178 |
| 94 | S5C | 'due to injury/illness' -> 'from injury/illness' | -1 | shorter preposition |  | 2177 |
| 95 | S5C | 'Replacement loan machine: may grant ≤3 days yourself' -> 'May lend replacement machine ≤3 days yourself' | -2 | label→verb ('concedere in prestito' = lend; may+yourself kept) |  | 2175 |
| 96 | S5C | 'free-unit count shown in system' -> 'free-unit count in system' | -1 | filler |  | 2174 |

### STEP 2 edits per R-item (rows naming the item; a row can name several)
R1 1 · R3 11 (incl. R21/R3 ×3, R53 who-may-apply ×1) · R4 3 · R5 2 (both undone in STEP 5, plus the §4 courier "the") · R6 4 · R7 6 (incl. 3 Chinese "N日前" date rows, 1 count+apply-verb row) · R8 1 · R9 3 · R10 6 · R11 4 · R12 1 · R13 1 · R16 2 · R18 3 · R19 9 · R21 3 · R22 4 · **R23 16 · R24 2 · R25 2 · R26 3 · R27 0 (budget rule: no restoration dropped)** · Keep-rule (Chinese names in Hanzi) 2. 51 rows, +113.

### Lines checked and left unchanged in STEP 2 (terse lines per section; rule clauses inside changed lines that passed are listed in STEP 4)
| section | terse lines checked | lines left fully unchanged |
|---|---|---|
| §1 | 14 | 5 (header/check times; spark-plug line; collection-free line; quoted 'ready' sentence; Fri/month reports) |
| §2 | 6 | 0 (every line needed a Hanzi name, N日前 date, ≤N, R22, R23 or should: fix) |
| §3 | 11 | 3 (header/check times; Gold/Saturday/descaling-offer line; Mon/month reports) |
| §4 | 11 | 4 (header/check times; prices/deposit line; quoted sentences; Fri/month reports) |
Checked and deliberately NOT edited (no wrong action possible): R13 article-only identity lines ("= workshop manager, not owner" etc.; r54 evidence in R27); bare-noun prohibition objects "Never quote engine-rebuild price", "Never promise visit within 24h" (bare noun = any price/visit, no narrowing); single (non-pair) imperative consequences "£15 late fee", "€30 call-out fee", "10% off total rental amount" (+1 each to add "charge/give"; a reader still charges/gives — R26 targets pairs); §1 "Workshop cancels" left without object (original "If the workshop itself cancels" names none; adding "service booking" would add a fact); Italian "fino al 10%" / Polish "do 5%" on percentages kept as "≤10%"/"≤5%" (table marks fino a/do ambiguous only for dates/ages; on a count/percentage it is an up-to limit).

## STEP 3 cuts kept (with savings)
STEP 3 proper (rows 52–69): original-script name 阳光苑 −5, 明德美发学校 −1; ">75" −1; "booked before" −1; "Gates: yard…, front…" −2; labels Prices/Roles×3/Bookings/Quotes/Extensions −12; ":00" drops 9–16, 9–17, Mon–Fri 9–18/Sat until 13, after 15, Mon–Sat 8, 12, 16, from 8 −24. Total −46.
STEP 5 cuts (rows 73–96): drop "for" after "asks" ×3 −3; "warranty claims" −1; "notice" −1; "<6" −1; "; only our technicians" −1; header comma −1; R21 ";" form ×3 −3; "first-come" (redundant with "by form receipt order") −4; "≤4 on-site visits/day" −1; "returned damaged" −1; "hosts 12 Dec" −1; "unnamed approval" −2; "Dye:" −1; "beside Bldg 2" −2; "Bldg 3 1F" −1; boiler reorder −1; "Only our driver installs" −1; "from injury/illness" −1; "May lend replacement machine" −2; "in system" −1. Total −30.
Rejected (0/+): M/D dates (+1..+3 each), "/session", "Collections pause", "Serviced machines return", ☎, comma for parentheses on e.g. lists and ex-staff names, "it was forwarded", "Free collection", "weekly", "for residents".

## STEP 4 diff list (rule lines: original -> payload; fixed (row) or kept)
### §1
- only Ralph may approve refunds -> "only Ralph may approve refunds" — modal fixed (row 1).
- Bev may approve extra walk-behind bookings and repair quotes -> "Bev may approve repair quotes, extra walk-behind bookings" — modal kept, qualifier "extra" scoped to bookings (row 2).
- she may never sign off a refund or approve anything as the owner -> "Bev must never sign off refunds; Bev must never approve anything as owner" — actor repeated per verb, modal prohibitive (row 2); article "the owner" -> "owner" kept (R13 article-only, no wrong action).
- You may accept walk-behind … on your own up to 6 per day; any further … needs Bev -> "May accept walk-behind ≤6/day yourself; more that day need Bev" — modal fixed (row 3), reflexive "yourself" kept, actor = you.
- From 1 March to 31 May you may accept up to 9 … yourself; applies only to walk-behind -> "1 Mar–31 May: may accept ≤9/day yourself (walk-behind only)" — modal fixed (row 4); "only" kept.
- You may accept up to 2 ride-on …; more than 2 … need approval -> "Ride-on: may accept ≤2/day; >2/day need unnamed approval" — modal fixed, approver not added (rows 5, 88).
- You may send a repair quote yourself if under £250; £250 or more need Bev -> "May send repair quote <£250 yourself; ≥£250 need Bev" — fixed (row 6).
- Restoration quotes for vintage machines need Ralph only when over £250 -> kept.
- Never quote a price for an engine rebuild, unless the head mechanic has already written that price in the job notes -> "Never quote engine-rebuild price unless head mechanic already wrote it in job notes" — kept (bare noun = any price; "the job notes" article non-rule-bearing).
- for customers who booked before 1 April, a free spark plug -> "plus free spark plug if booked before 1 Apr" — R1 own clause kept.
- Free collection … 8 miles or less … ride-on, or any customer who holds a Blue Badge -> "(≤8 miles … AND booked ride-on service) OR Blue Badge holder" — kept.
- If the customer cancels a service booking with less than 24 hours' notice, charge a £15 late fee; Blue Badge exempt unless … waived in the previous 12 months -> kept (object "service booking" present, R24 pass).
- If the workshop itself cancels, charge nothing and offer 10% off -> "Workshop cancels: charge nothing, offer 10% off next service" — R26 fixed (row 7).
- A blade-sharpening slot may be cancelled by anyone … ; on Saturdays only you may also accept same-day sharpening bookings -> kept ("anyone may cancel", "may also accept").
- If a customer asks for a copy of a past invoice, you may send it to them yourself; must be answered within 1 working day -> "Customer asks past-invoice copy: may send it to customer yourself; answer within 1 working day" — actor, recipient fixed (row 8); reflexive kept.
- If the customer's own gardener writes …, you may tell that gardener the collection date, but nothing about prices -> "Customer's own gardener writing for them: may tell gardener collection date, nothing about prices" — possessor kept, recipient + topic preposition fixed (row 9).
- Never copy Petra Lusk … into any email about invoices -> "… on any email about invoices" — "any" + "about" fixed (row 10).
- must be collected by their owners -> fixed (row 11).
- Never let a neighbour or a courier collect a machine unless the owner has authorised it in writing personally, from their own email address -> "Never let neighbour/courier collect a machine unless owner personally authorised it in writing from owner's own email" — prohibition verb + reflexive on verb fixed (row 12).
- You may give couriers the code for the yard gate (4471) and tell them … ; never give out a code for any other lock, such as … -> "May give couriers yard gate code 4471, tell them leave parts inside it; never give any other lock code (e.g. front gate, key safe)" — recipient fixed, hyphen removed (row 13); "any" + "e.g." kept; "the" undone (row 70).
- Do not answer any question about a warranty claim yourself; forward the question to Sunita -> "Don't answer any question about warranty claims yourself; forward question → Sunita" — fixed (row 14).
- Once Sunita has approved a claim, you may book the warranty repair yourself -> kept.
- call the duty line … yourself, then tell the customer that a mechanic is on the way and that they must close the fuel tap themselves -> "call duty line 0161 555 0147 yourself, then tell customer: mechanic on way; customer must close fuel tap themselves" — actor fixed, one tell verb (rows 15, 81).
- Friday 16:30 / last working day 12:00 reports -> kept as commands.
### §2
- 现场剪发不限年龄，均可报名 -> "any age may sign up" kept.
- 免费项目为剪发和12月5日前报名者的修面 -> "Free: haircut; shave for those registered 12月5日前" — R1 kept, date wording fixed (row 18).
- 染发…80元，持本小区居民证者优惠25% -> kept.
- 须在12月8日前全额缴纳…方可保留名额，未付清者名额自动取消 -> "Dye slot kept only if full materials fee paid 12月8日前; unpaid slots auto-cancelled" — "full" (全额) kept, date fixed (row 19).
- 每户限领2张，必须由理发者本人亲自领取，不得代领 -> "≤2/household; must be collected in person by person getting cut, no proxies" — ≤N fixed (row 20); 本人亲自 -> "in person" kept.
- 唯一例外是不满6岁的儿童，可由家长代领，且须由家长全程陪同 -> "Only exception: children <6; parent may collect, must accompany child throughout" — kept.
- 上门理发仅限70岁以上（含70岁）的独居老人，或因伤病暂时无法下楼的任何居民申请 -> "only people aged ≥70 living alone, or any resident … from injury/illness, may apply" — actor/apply fixed (row 21).
- 每户只能提交一份申请表，每份表最多可填写2人 -> "Each household may submit ≤1 application form; each form may list ≤2 people" — fixed (row 22).
- 申请表可在…资料架上领取，但填好的申请表只在社区服务站…受理 -> "May pick up forms at literature racks, ground floor lobby …; completed forms accepted only at community service station" — fixed (row 23); "only" kept; available ≠ accepted kept.
- 必须填写…；身份证号码可自愿填写 -> "Form must include …; ID number: may add voluntarily" — fixed (row 24).
- 建议提前15分钟到场排队 -> "should: arrive 15 min early to queue" — fixed (row 25).
- 请在12月19日前联系…林晓燕 -> "contact station head 林晓燕 12月19日前" — fixed (row 17).
### §3
- Davide … può firmare i rapporti d'intervento, ma non può mai approvare un preventivo né firmare alcunché come responsabile tecnico -> "may sign service reports; Davide must never approve a quote; Davide must never sign anything as technical manager" — fixed (row 26).
- Puoi fissare da solo fino a 4 interventi … dal quinto serve Chiara -> "May schedule ≤4 on-site visits/day yourself; 5th onward needs Chiara" — fixed (rows 27, 85).
- Puoi concedere da solo una macchina sostitutiva … al massimo 3 giorni; più lunghi solo Ornella -> "May lend replacement machine ≤3 days yourself; longer only Ornella" — fixed (rows 28, 95).
- il bar può spostarle all'interno del proprio locale, ma non può mai prestarle … né riportarle …, perché solo i nostri tecnici possono ritirarle -> "bar may move them within own premises; bar must never lend them to other venues; bar must never bring them back to workshop; only our technicians may collect them" — fixed (rows 29, 79).
- spetta solo se tutte le fatture … saldate per intero -> "only if all previous-year invoices fully paid" — kept.
- preventivi oltre 600 euro richiedono Chiara / Ornella -> kept.
- Puoi concedere da solo uno sconto fino al 10% sui ricambi, ma mai sulla manodopera -> "May give discount ≤10% on parts yourself; never on labour" — fixed (row 30).
- Non promettere mai … entro 24 ore, a meno che … Gold; … mai di domenica -> kept. Il sabato … solo Gold -> kept. A un nuovo cliente può essere offerta … -> "New client may be offered" kept.
- Se è il cliente ad annullare un intervento con meno di 12 ore …, addebita 30 euro; … ordini di ricambi, che si possono annullare gratis fino alla spedizione -> "Client cancels visit <12h notice: €30 call-out fee. … those may be cancelled free until shipped" — R23 fixed (row 31), object kept.
- Se l'intervento viene annullato dalla ditta, non addebitare nulla -> "Company cancels visit: charge nothing" — R24/R26 fixed.
- puoi inviargliela tu -> "Client asks service-report copy: may send it to client yourself" — fixed.
- Se il commercialista del bar stesso chiede…, puoi inviargli … 12 mesi -> "Bar's own accountant requests invoices: may send accountant last 12 months" — fixed.
- Non rispondere da solo a nessuna domanda riguardante i contratti di noleggio…, come prezzi…; inoltra la domanda a Ornella. Puoi comunque scrivere… -> "Don't answer any question about machine rental contracts (e.g. price, duration, termination) yourself; forward question → Ornella; may tell client question forwarded" — fixed.
- Puoi invece fissare da solo la consegna … -> kept. Non mettere mai in copia Sergio Lanzoni … in nessuna e-mail sui contratti -> "on any email about contracts" fixed.
- Puoi dare ai corrieri il codice … e devi dire loro …; non comunicare mai nessun altro codice, ad esempio … -> "May give couriers warehouse gate code 5582; must tell them …. Never give any other code (e.g. alarm, office)" — recipient fixed.
- Dovresti ricordare … -> "should: remind bars …" fixed.
- chiama tu stesso …, poi di' al cliente che un tecnico sta arrivando e che deve spegnere lui stesso … e tenere tutti lontani -> "call on-call technician 051 555 0183 yourself, then tell client: technician on way; client must switch off machine's main switch themselves and keep everyone away from counter" — fixed.
### §4
- Tylko Tadeusz może umarzać kaucje -> "Only Tadeusz may waive deposits" fixed. Halina może rozłożyć … -> kept "may". nigdy nie może podpisywać umów jako właścicielka -> "Halina must never sign contracts as owner" fixed. tylko ona zatwierdza … -> kept.
- Możesz samodzielnie przedłużyć … najwyżej o 14 dni; dłuższe … Halina -> "May extend wheelchair/walker ≤14 days yourself; longer need Halina" fixed. … łóżka … o więcej niż 7 dni zatwierdza Tadeusz; krótsze możesz przyjąć sam -> "Electric bed: >7 days need Tadeusz; shorter: may accept yourself" fixed.
- co najmniej 4 tygodnie: udziel 10% rabatu od całej kwoty -> "rental ≥4 weeks: 10% off total rental amount" kept ("całej" -> "total").
- jeśli łóżko wróci uszkodzone, potrąć 25% kaucji, a resztę zwróć -> "returned damaged: deduct 25% of deposit, refund rest" kept (imperative pair).
- Jeśli to klient odwoła dostawę w dniu dostawy, pobierz 40 zł; jeśli dostawę odwoła wypożyczalnia, nie pobieraj nic -> "Client cancels delivery on delivery day: charge 40 zł. Rental shop cancels delivery: charge nothing" fixed.
- możesz mu ją wysłać; … w ciągu 24 godzin -> "Client asks contract copy: may send it to client; fulfil within 24h" fixed.
- Możesz wysłać raport … opiekunce środowiskowej klienta -> kept. … lekarz prowadzący klienta … możesz samodzielnie zaplanować -> kept.
- Każde zapytanie dotyczące refundacji … przekaż Halinie; samodzielnie możesz jedynie przyjmować … -> "Forward every query about health-fund reimbursement → Halina; yourself may only accept …" fixed.
- Nigdy nie wysyłaj Romanowi Kalinie … żadnych danych -> "any client data" kept.
- wyłącznie nasz kierowca -> "Only our driver installs" kept (row 93).
- Jeśli klient pyta o dostępność łóżek, możesz podać mu liczbę … -> "Client asks about bed availability: may give client free-unit count in system" fixed.
- Nowemu klientowi można zaoferować … -> "New client may be offered …" kept.
- musi zdjąć … sam klient lub jego rodzina -> "by client themselves or their family" fixed.
- Możesz podać kurierom kod do szlabanu …; nigdy nie podawaj żadnego innego kodu, takiego jak … -> "May give couriers car park barrier code 3916; never give any other code (e.g. alarm, office)" fixed.
- opiekun prawny … tak, jakby pochodziła od samego klienta -> "treat as request from client" kept (inclusive reflexive, not proxy-excluding).
- możesz samodzielnie przyznać rabat do 5% …, ale nigdy na kaucję -> "may grant ≤5% off accessories yourself, never on deposit" kept.
- Nigdy nie obiecuj dostawy w niedzielę, chyba że Ewa wcześniej potwierdzi … -> kept. Powinieneś zaproponować … -> "should: offer client backup delivery date" fixed.
- sam zadzwoń …, a następnie powiedz klientowi, że technik jest w drodze i że musi sam wyjąć wtyczkę -> "call on-duty technician … yourself, then tell client: technician on way; client must unplug bed themselves" fixed.

### ROUND 53 items
- R3 "may apply" actors: §2 home haircut "only people aged ≥70 living alone, or any resident …, may apply" (fixed); §2 "Each household may submit ≤1 application form" (fixed). No other apply lines.
- R4 "any" on prohibition objects: §1 "never give any other lock code" kept; §1 "on any email about invoices" fixed; §1 "any question about warranty claims" fixed; §3 "Never give any other code" kept; §3 "any question about machine rental contracts" fixed; §3 "any email about contracts" kept; §4 "any client data" kept; §4 "never give any other code" kept (verb restored).
- R6 never-lists: §1 Bev ×2 subjects (fixed); §3 Davide ×2 (fixed); §3 bar ×2 (fixed); §4 Halina (fixed).
- R8 completeness: §1 "only Ralph", "walk-behind only", "Saturdays only"; §2 "full materials fee", "only at community service station", "throughout"; §3 "all … invoices fully paid", "only Ornella", "only our technicians", "Gold clients only"; §4 "Only Tadeusz", "only she", "total rental amount", "may only accept", "Only our driver", "Sat until 13 only", "every query" — all kept.
- R9 reflexive position: §1 "owner personally authorised" (fixed), "customer must close fuel tap themselves", "call … yourself"; §2 "collected in person by person getting cut"; §3 "client must switch off … themselves", "call … yourself", "within own premises"; §4 "client themselves or their family" (fixed), "client must unplug bed themselves" — on the verb.

### ROUND 54 checks (a)–(h)
- (a) R18: §1 "forward question → Sunita"; §3 "forward question → Ornella"; §4 "Forward every query about health-fund reimbursement → Halina". No "refer to".
- (b) R19: §1 "may send it to customer", "may tell gardener", "May give couriers"; §3 "may send it to client", "may send accountant", "may tell client", "May give couriers"; §4 "may send it to client", "May send bed inspection report to client's community carer", "may give client free-unit count", "May give couriers". All recipients present.
- (c) R20/R11: §3 "New client may be offered free descaling"; §4 "New client may be offered free wheelchair cushion"; no bare "X: item" permission label left (§2 "Free: haircut" is an original statement, not a permission).
- (d) R14: §1 "May accept walk-behind ≤6/day", "1 Mar–31 May: may accept ≤9/day yourself (walk-behind only)", "Ride-on: may accept ≤2/day", "May send repair quote <£250"; §3 "≤4 on-site visits/day", "May lend replacement machine ≤3 days", "discount ≤10% on parts"; §4 "May extend wheelchair/walker ≤14 days", "Electric bed: … shorter: may accept", "≤5% off accessories". Types named.
- (e) R21: §1, §3, §4 emergency lines each "then tell customer/client: X on way; customer/client must … themselves" under one "tell", no period.
- (f) R7 counts: §1 ≤6/day, ≤9/day, ≤2/day; §2 ≤2/household (tickets), ≤1 application form, ≤2 people/form; §3 ≤4 visits/day. 30 home slots = capacity total (共30个), not a per-unit limit — kept as stated.
- (g) R11 not mandatory: none in originals except §2 身份证号码可自愿填写 -> "may add voluntarily" (kept). The "should:" lines (§2 arrive early, §3 remind bars, §4 backup date) have no explicit "not mandatory" in the originals.
- (h) R22: no hyphenated place-noun compound introduced; terse "yard-gate code", "activity-centre door", "ground-floor lobby", "car-park barrier" fixed. Remaining hyphens: "lawn-mower" (original), "free-haircut day", "past-invoice", "service-report", "engine-rebuild", "previous-year", "group-head", "already-contracted", "rehab-equipment", "delivery-date", "health-fund", "free-unit", "anti-bedsore", "electric-bed motor", "Damaged-equipment", "walk-behind"/"ride-on" (original), "boiling-water", "refund-request" — none are place names.

### ROUND 55 checks (i)–(m)
- (i) R23 permission verbs (original permission verbs, prohibitions excluded) vs "may" on matching payload lines: §1 12 "may" -> 12 (terse 7); §2 可/只能 6 (均可, 可由家长代领, 最多可填写, 只能提交, 可…领取, 可自愿填写) -> 6 (+1 "may apply" for 仅限…申请; terse 2); §3 può/possono/puoi 13 -> 13 (terse 8); §4 może/możesz/można 12 -> 12 (terse 9). No mismatch.
- (j) R24: §1 "Customer cancels service booking" (two cancellable items: service booking, sharpening slot) kept; "Workshop cancels" has no object in the original (not added; uncertain); §3 "Client cancels visit", "Company cancels visit" (fixed; parts orders also cancellable); §4 "Client cancels delivery", "Rental shop cancels delivery" (fixed).
- (k) R25: §1 "Don't answer any question about warranty claims yourself; forward question → Sunita" one line; §3 "Don't answer any question about machine rental contracts (…) yourself; forward question → Ornella" one line. Proxy-excluding "only that customer themselves": none in originals (§1 owner consent uses "personally"; §2 本人亲自 -> "in person").
- (l) R26: §1 "charge nothing, offer 10% off next service" (fixed); §3 "charge nothing" (fixed); §4 "charge nothing" (fixed), "deduct 25% of deposit, refund rest" kept. Single noun-phrase consequences "£15 late fee", "€30 call-out fee", "10% off total rental amount" left (not pairs; +1 each; uncertain).
- (m) R7 apply verb: §2 "Each household may submit ≤1 application form; each form may list ≤2 people" (fixed); §2 "may apply" on home haircut eligibility. No other application limits.

## Threshold and count-limit inventory (original -> payload)
§1: up to 6 per day -> ≤6/day; any further that day -> "more that day"; 1 March–31 May up to 9 -> "1 Mar–31 May: ≤9/day"; up to 2 ride-on -> ≤2/day; more than 2 -> >2/day; under £250 -> <£250; £250 or more -> ≥£250; over £250 -> >£250; before 1 April -> before 1 Apr; 8 miles or less -> ≤8 miles; 15 December–10 January -> 15 Dec–10 Jan; less than 24 hours -> <24h; previous 12 months -> kept; within 1 working day -> kept; more than 30 days -> >30 days.
§2: 12月12日9:00至16:00 -> 12 Dec, 9–16; 12月5日前 -> 12月5日前 (kept verbatim); 80元 -> ¥80; 25% -> 25%; 12月8日前 -> 12月8日前; 8:00起 -> from 8; 每户限领2张 -> ≤2/household; 不满6岁 -> <6; 70岁以上（含70岁） -> ≥70; 12月13日至12月14日 -> 13–14 Dec; 每户只能提交一份 -> may submit ≤1; 最多可填写2人 -> may list ≤2; 上门名额共30个 -> 30 home slots; 12月1日至12月6日每天9:00至17:00 -> 1–6 Dec, daily 9–17; 提前15分钟 -> 15 min early; 12月19日前 -> 12月19日前.
§3: 7:30/13:30 -> kept; fino a 4 al giorno -> ≤4/day; dal quinto in poi -> 5th onward; al massimo 3 giorni -> ≤3 days; oltre 600 euro ×2 -> >€600; fino al 10% -> ≤10%; entro 24 ore -> within 24h; più di 5 anni -> >5 yrs; meno di 12 ore -> <12h; 30 euro -> €30; ultimi 12 mesi -> last 12 months; 30 minuti (quoted) verbatim; prima di dicembre -> before December.
§4: 8:00, 12:00, 16:00 -> 8, 12, 16; najwyżej o 14 dni -> ≤14 days; o więcej niż 7 dni -> >7 days; 80/150 zł za tydzień -> /week; co najmniej 4 tygodnie -> ≥4 weeks; 10% -> 10%; 600 zł, 25% -> kept; powyżej 75 lat -> >75; 35 zł; w ciągu 4 godzin -> within 4h; 50 zł -> +50 zł; 40 zł; w ciągu 24 godzin -> within 24h; 9:00–18:00 / soboty do 13:00 -> 9–18 / Sat until 13 only; po 15:00 -> after 15; od ponad roku -> >1 yr; do 5% -> ≤5%; w ciągu 3 dni / 14 dni -> within 3 days / 14 days; 15:00, 14:00 reports -> kept with ":00".

## tok.py output
```
originals.txt {'o200k_base': [3500, 0.0], 'cl100k_base': [3982, 0.0]} {'1': 810, '2': 416, '3': 958, '4': 1316}
payload_mnc28x.txt {'o200k_base': [2174, 37.9], 'cl100k_base': [2241, 43.7]} {'1': 599, '2': 338, '3': 577, '4': 660}
baselines/a_terse.txt {'o200k_base': [2140, 38.9], 'cl100k_base': [2195, 44.9]} {'1': 578, '2': 355, '3': 546, '4': 661}
```

## Per-section payload vs terse (tok.py section split, o200k)
| section | terse | payload | diff |
|---|---|---|---|
| §1 | 578 | 599 | +21 |
| §2 | 355 | 338 | −17 |
| §3 | 546 | 577 | +31 |
| §4 | 661 | 660 | −1 |
| whole file | 2140 | 2174 | +34 |
(Section numbers are counted per section by tok.py and do not sum exactly to the whole-file count.)

## Target
2174 ≤ 2175: met by 1 token. No R-required restoration was cut; no "may", trigger object, reflexive, imperative half or apply verb was dropped to meet it. Not below terse (+34): the R23/R19/R3/R6 restorations alone cost more than the safe STEP 3 cuts recover.

## Uncertain
- §2 "N日前" dates written with the original words alone ("12月5日前") instead of an English date + original words; cheaper, keeps the original's open inclusivity, but an English-only reader must read the Chinese.
- "need unnamed approval" (row 88) is R13's "approval (unnamed)" in a different word order.
- Single (non-pair) imperative consequences left as noun phrases; "Workshop cancels" left without object because the original gives none.
- Kept ":00" on "Mon 9:00", "Fri 15:00", "month 10:00/12:00/14:00" (decode risk), though dropping them would have saved 10 tokens.
