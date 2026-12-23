# NOTE-mnc31x.md — Round 68 (`MNC31x-R68`)

## 1. Files opened
- `/workspace/jordan-context/ailang/machine/round68/dispatch/enc_mnc31x.txt`
- `/workspace/jordan-context/ailang/machine/round68/MNC31x-R68-RULES.md`
- `/workspace/jordan-context/ailang/machine/round68/originals.txt`
- `/workspace/jordan-context/ailang/machine/round68/baselines/a_terse.txt`
- No other files opened (no questions.json, sealed folders, main-form payload_mnc31.txt/NOTE-mnc31.md, or other rounds).

## 2. Token counts & target
- **originals.txt**: **3458 o200k** (4038 cl100k)
- **baselines/a_terse.txt**: **1923 o200k** (1960 cl100k)
- **payload_mnc31x.txt**: **2050 o200k** (2095 cl100k)
- **MNC31 target** (given in prompt): `round(0.85 × 2417) = 2054 o200k`
- **Result vs target**: **MET** — `2050 - 2054 = -4 o200k` (**-15.2% vs MNC31**, 40.7% reduction vs original o200k / 48.1% cl100k)
- **Payload vs terse (information only; '≤ terse' retired)**: `+127 o200k` (2050 vs 1923)

### `tok.py` output (verbatim)
```
originals.txt {'o200k_base': [3458, 0.0], 'cl100k_base': [4038, 0.0]} {'1': 775, '2': 529, '3': 821, '4': 1333}
payload_mnc31x.txt {'o200k_base': [2050, 40.7], 'cl100k_base': [2095, 48.1]} {'1': 600, '2': 302, '3': 531, '4': 617}
baselines/a_terse.txt {'o200k_base': [1923, 44.4], 'cl100k_base': [1960, 51.5]} {'1': 563, '2': 298, '3': 479, '4': 583}
```

### Per-section token breakdown & budget shares
| Section | Orig o200k | Terse o200k | Payload o200k | Payload cl100k | Target share | Payload vs share | Payload vs terse (info) |
|---|---:|---:|---:|---:|---:|---:|---:|
| §1 | 775 | 563 | 600 | 608 | 601 | -1 | +37 |
| §2 | 529 | 298 | 302 | 312 | 318 | -16 | +4 |
| §3 | 821 | 479 | 531 | 542 | 512 | +19 | +52 |
| §4 | 1333 | 583 | 617 | 633 | 623 | -6 | +34 |
| **Total** | **3458** | **1923** | **2050** | **2095** | **2054** | **-4** | **+127** |

### Budget changes & trial status (Rounds 58–68)
- **R13 '(unnamed)' default removal (kept)**: NOT added by default; used '(unnamed)' ONLY on the 3 sibling-approver lines whose originals explicitly state the approver is unstated (§1 >$90, §3 >80 EUR, §4 >350 zł) right next to a named approver. Saving vs terse's '; approver unstated' on each line: **-2 o200k × 3 = -6 o200k**.
- **R31 'at all' / '(any age)' trial removal (kept)**: NOT written anywhere; plain 'Anyone who' / 'any <person> who' kept (**0 extra cost**).
- **R4 article trial (ended)**: NOT written.

## 3. TOKEN LOG (STEP 2 restorations + kept STEP 3 cuts)
Measured sequentially in exact replay order from baselines/a_terse.txt (1923 o200k) to payload_mnc31x.txt (2050 o200k) using tiktoken o200k_base.
| # | Step | Item | Before → After | Δ o200k | Running | Risk avoided / note (alt measured) |
|---:|---|---|---|---:|---:|---|
| 1 | STEP2 | R60 | No glass annealing or fragile tube shipping Sat. → Sat: glass not annealed, fragile tubes not shipped. | +2 | 1925 | terse 'No ...' risked ban reading rather than factual statement |
| 2 | STEP2 | R13 | Roles: Hannah Ortiz = Operations Manager (not Lead Glassbender). Devon Pate… → Hannah Ortiz = the Operations Manager, not the Lead Glassbender. Devon Pate… | +2 | 1927 | terse dropped 'the' on role lines and parenthesized 'not' [alt: keep 'Roles:' label (+1)] |
| 3 | STEP2 | R52 | never contact/copy on insurance claims or warranty disputes. → never contact or copy him on any insurance claim or any warranty dispute. | +3 | 1930 | terse dropped repeated 'any' and merged 'contact/copy' [alt: omit repeated 'any' -2 (fails R52)] |
| 4 | STEP2 | R39 | Forward trademark-licensing or historic-sign-permit requests directly to Ha… → Forward any request about trademark licensing or historic-sign permits dire… | +1 | 1931 | terse dropped 'any' (R39), 'about' (R10), and 'those questions' referent |
| 5 | STEP2 | R23 | Credits/refunds: self-approve standard tube-repair credits ≤$180 (>$180 nee… → You may approve standard tube-repair credits ≤$180 yourself; any repair cre… | +4 | 1935 | terse 'self-approve' dropped 'may' (R23), 'yourself' (R44), and item nouns on >$180/>$90 (R29) [alt: 'on your own' +1 each vs 'yourself'] |
| 6 | STEP2 | R28 | End every repair estimate email with exact sentence: "Glass tubes ship insu… → Every repair estimate email must end with the exact sentence: "Glass tubes … | +2 | 1937 | terse dropped 'must' on mandatory closing sentence |
| 7 | STEP2 | R61 | Sign serial sticker # optional in initial repair inquiry. → Serial sticker #: not required in initial repair inquiry. | +0 | 1937 | terse lacked explicit 'not required' phrasing (R61) |
| 8 | STEP2 | R57 | Scheduling/fees/storage: request install reschedule ≥3 business days before… → Clients must request any install move ≥3 business days before scheduled dat… | +0 | 1937 | terse dropped 'Clients must', 'any' (R39), and 'the $65 reschedule fee' (R45) [alt: 'submit any request to move an installation appointment' +4] |
| 9 | STEP2 | R16 | $75 rush fee non-refundable except when Lumenbend misses promised ship date… → $75 rush fee non-refundable except Lumenbend misses promised ship date; eve… | +1 | 1938 | terse collapsed nested 'even then, exception does not apply' into 'unless' |
| 10 | STEP2 | R51 | Storage $15/day, max 10 days after completion notice sent. → $15/day storage fee may be charged ≤10 days after a completion notice is se… | +8 | 1946 | terse dropped 'may be charged' (R66) and actorless tag (R51) [alt: 'it is allowed to charge a $15/day storage fee for ≤10 days...; no actor named' +3] |
| 11 | STEP2 | R59 | Pay full remaining balance before finished custom sign leaves loading bay. → The remaining balance must be paid in full before a finished custom sign le… | +6 | 1952 | terse turned passive obligation into imperative and dropped 'in full' (R8)/articles (R45/R58) |
| 12 | STEP2 | R65 | Third parties/rules: may send compliance photo on storefront tenant's behal… → If a storefront tenant's landlord emails asking for a compliance photo: you… | +5 | 1957 | terse dropped 'you' (R65), indefinite 'a' (R72), and 'the photo' (R45) [alt: omit 'the' before photo -1 (fails R45)] |
| 13 | STEP2 | R32 | Couriers leave glass-tube crates upright on side pallet dock; never stack. → Couriers must leave glass-tube crates upright on side pallet dock & never s… | +2 | 1959 | terse dropped 'must' on third-party duty and object 'them' |
| 14 | STEP2 | R62 | Anyone (customer or not) dropping broken mercury-containing neon tubes at l… → Anyone who drops off broken mercury-containing neon tubes at loading bay (c… | +3 | 1962 | terse shortened 'Anyone who drops off' to participle and dropped 'a' (R45) |
| 15 | STEP2 | R4 | Never share bay-door workshop alarm code. → Never give out the workshop alarm code for any bay door. | +4 | 1966 | terse collapsed 'for any bay door' into 'bay-door', losing 'any' scope (R4/R50) |
| 16 | STEP2 | R45 | Never share workshop CAD drawings with outside callers except city sign ins… → Never share workshop CAD drawings with outside callers except a city sign i… | +2 | 1968 | terse dropped indefinite 'a' on inspector role descriptor |
| 17 | STEP2 | R45 | Never confirm >10% discount without written sign-off from Hannah Ortiz. Nev… → Never confirm a >10% discount without written sign-off from Hannah Ortiz. N… | +2 | 1970 | terse dropped 'a' on indefinite prohibition objects (R45/R64 keeps single ban) |
| 18 | STEP2 | R6 | Rebates/timing: standard re-gassing $240 base; returning commercial clients… → Standard re-gassing $240 base; returning commercial clients get 15% loyalty… | -4 | 1966 | terse dropped 'off' after 'never' and 'the' on $75 rush fee |
| 19 | STEP2 | R63 | Loan temporary display transformer only if no other urgent client job await… → Temporary display transformer loans are extended only if no other urgent cl… | +11 | 1977 | terse merged passive restriction (R63(1)) and conditional permission (R63(2)) into one imperative [alt: 'confirms unit calibrated' -2] |
| 20 | STEP2 | R72 | Site visit outside normal 25-mile radius: note ZIP, ask Devon Patel before … → If an email asks for a site visit outside normal 25-mile radius, note ZIP &… | +6 | 1983 | terse dropped condition clause and indefinite articles 'an email' / 'a site visit' [alt: omit 'an'/'a' -2 (fails R72)] |
| 21 | STEP2 | R72 | Emergency (email reports sparking wires, broken live tubes, or neon-transfo… → If an email reports sparking wires, broken live tubes, or smoke from a neon… | +0 | 1983 | terse dropped 'an email'/'a neon transformer' (R72), 'customer must' (R59), 'feeding transformer' (R69); kept 'already' (R68) and 'themselves' (R44) |
| 22 | STEP2 | R56 | Report: Fri 4:00 p.m., email summary to ops@lumenbend.example: open transfo… → Email ops@lumenbend.example Fri 16:00: open transformer loans, pending over… | -7 | 1976 | terse started with label 'Report:' instead of bare imperative verb |
| 23 | STEP2 | R71 | Avoid park bike parking that day. → Residents: please avoid park bike parking that day. | +3 | 1979 | terse turned polite Japanese notice request into bare mandatory command |
| 24 | STEP2 | R11 | Collection (neighborhood residents): Sun 2027-01-24, 10:00–13:00 (intake cl… → Collection (neighborhood households): Sun 2027-01-24, 10:00–13:00 (intake c… | +1 | 1980 | terse lacked 'should:' label (R11) and '≤' symbol (R7) |
| 25 | STEP2 | R59 | Tie with string: dia ≤5 cm, len ≤1 m; >5 cm dia or >1 m len rejected. → Branches must be tied with string: dia ≤5 cm, len ≤1 m; >5 cm dia/>1 m len … | +3 | 1983 | terse dropped 'Branches must be tied' mandatory duty |
| 26 | STEP2 | R51 | Twigs <30 cm allowed in regular burnable-trash bags. → Twigs <30 cm may be put out in regular burnable-trash bags; no actor named. | +7 | 1990 | terse dropped 'may be' (R66) and actorless tag (R51) [alt: 'it is allowed to put out twigs <30 cm...; no actor named' +3] |
| 27 | STEP2 | R48 | Fee: ¥1,000/bundle (tax incl.). → Fee normally ¥1,000/bundle (tax incl.). | +0 | 1990 | terse dropped 'normally' (通常は) qualifier |
| 28 | STEP2 | R70 | Households with all members ≥70: 25% off/bundle. → Households whose members are all ≥70: 25% off/bundle. | +1 | 1991 | R70 prescribes explicit all-members-of-household scope phrasing [alt: 'all ≥70 households' forbidden by R70] |
| 29 | STEP2 | R66 | Registered elderly-watch households: free home-front pickup (max 2 bundles)… → Registered elderly-watch households may also use free home-front pickup (≤2… | +1 | 1992 | terse dropped 'may also use' (R23/R66) and '≤' (R7) |
| 30 | STEP2 | R60 | Notes: no tool loans (pruning shears, saws, etc.). → Tools (pruning shears, saws, etc.) not lent. | -1 | 1991 | terse 'no tool loans' risked ban reading rather than factual statement |
| 31 | STEP2 | R71 | Show proof of address at intake. → Please show proof of address at intake. | +1 | 1992 | terse turned polite Japanese ご提示ください notice request into bare imperative |
| 32 | STEP2 | R69 | Changes/updates posted by 17:00 prior day on bulletin board & official park… → Schedule changes or additional notices posted by 17:00 prior day on bulleti… | +2 | 1994 | terse trimmed R69 protected notice scope words 'schedule changes or additional notices' |
| 33 | STEP2 | R67 | Contact: Park Management Office, Kenichi Takahashi (高橋 健一), 03-5550-0148 (w… → Contact details: Park Management Office, 高橋 健一, 03-5550-0148 (weekdays 9:00… | -5 | 1989 | R67 follow-up prefers 'Contact details:' verbless label; removed added romanization per L28 |
| 34 | STEP2 | R60 | No Sun installations/home deliveries, though may receive emails & book next… → Sun: installations & home deliveries not done, though you may receive email… | +6 | 1995 | terse 'No Sun...' risked ban reading (R60) and dropped 'you'/'that day' (R23) |
| 35 | STEP2 | R13 | Roles/rules: Mateo Delgado = workshop manager (not commercial director). So… → Mateo Delgado = the workshop manager, not the commercial director. Sofía Va… | +0 | 1995 | terse dropped 'the' on role lines and parenthesized 'not' |
| 36 | STEP2 | R6 | never contact/copy on warranty claims. Reception never signs electric-motor… → never contact or copy her on warranty claims. Reception may never sign elec… | +2 | 1997 | terse merged 'contact/copy' and wrote descriptive 'never signs' instead of prohibitive 'may never sign' (R6/R64) |
| 37 | STEP2 | R39 | Forward municipal facade-permit or wind-compensation requests directly to S… → Forward any request about municipal facade permits or wind compensation dir… | +1 | 1998 | terse dropped 'any' (R39), 'about' (R10), and 'it' referent |
| 38 | STEP2 | R23 | Limits/quotes: self-approve canvas-repair commercial discounts ≤120 EUR (>1… → You may approve canvas-repair commercial discounts ≤120 EUR yourself; any d… | +4 | 2002 | terse dropped 'may' (R23), 'yourself' (R44), and item nouns on >120/>80 (R29); kept R44 count=4 matching ES [alt: adding 'yourself' on ≤80 would exceed ES original self-marker count 4] |
| 39 | STEP2 | R28 | End every emailed quote with exact sentence: "Los precios tienen una valide… → Every emailed quote must end with the exact sentence: "Los precios tienen u… | +2 | 2004 | terse dropped 'must' on mandatory closing sentence |
| 40 | STEP2 | R61 | Hardware color optional in initial quote request. → Hardware color: not required in initial quote request. | +2 | 2006 | terse lacked explicit 'not required' phrasing (R61) |
| 41 | STEP2 | R72 | Third parties/conditions: never send storm-damaged awning technical report … → If an insurer asks about the technical report for a storm-damaged awning, d… | +4 | 2010 | terse dropped condition clause and indefinite articles 'an insurer' / 'a storm-damaged awning' (R72) and 'the report' (R45) |
| 42 | STEP2 | R65 | May schedule annual inspection for community property manager if building i… → If a community's property manager writes asking for an annual inspection: y… | +16 | 2026 | terse dropped 'you' (R65), 'a'/'an' (R72), and 'on the community's behalf' (R58) |
| 43 | STEP2 | R72 | Neighbor reports detachment onto public street: classify urgent. → When a neighbor reports a detachment onto public street, classify email urg… | +4 | 2030 | terse dropped indefinite articles 'a neighbor' / 'a detachment' in condition clause (R72) |
| 44 | STEP2 | R32 | Couriers leave canvas rolls at rear dock, never main entrance. → Couriers must leave canvas rolls at rear dock, never main entrance. | +1 | 2031 | terse dropped 'must' on third-party duty |
| 45 | STEP2 | R62 | Anyone (customer or not) recycling old awning gets 15 EUR code for future c… → Anyone who turns in an old awning for recycling (customer or not) gets a 15… | +7 | 2038 | terse dropped 'who turns in' (R62) and 'an'/'a' articles (R45/R58) |
| 46 | STEP2 | R45 | Never give canvas-warehouse code to third parties. Never confirm commercial… → Never give the canvas-warehouse code to third parties. Never confirm a comm… | +4 | 2042 | terse dropped articles and repeated verb 'confirm' after 'even then, never' (R6/R16) |
| 47 | STEP2 | R63 | Seam warranty extends only if autumn inspection done. Issue repair voucher … → The seam warranty is extended only if autumn inspection was done. You may i… | +7 | 2049 | terse turned conditional permission into imperative (R63(2)) and dropped passive 'is extended' (R63(1))/articles (R45) [alt: imperative 'Issue...' forbidden by R63(2)] |
| 48 | STEP2 | R59 | Payment/changes: pay remaining balance in full on install completion. Reque… → Customer must pay the remaining balance in full on install completion. Any … | +5 | 2054 | terse turned duties into imperatives, dropped 'Customer must', 'Any ... must be requested' (R35/R39/R57), and 'applies' (R60) |
| 49 | STEP2 | R72 | Emergency (bent metal arms over sidewalk, loose high anchors, or awning-mot… → If an email reports bent metal arms over sidewalk, loose high anchors, or s… | +1 | 2055 | terse dropped 'an email reports' (R33b/R72), 'an awning motor' (R72), 'customer themselves must' (R59/R44); kept 'already' (R68) |
| 50 | STEP2 | R56 | Report: Thu 16:30, email weekly summary to gerencia@sierraalta.example: pen… → Email gerencia@sierraalta.example Thu 16:30: pending inspections, awnings i… | -6 | 2049 | terse started with label 'Report:' instead of bare imperative verb |
| 51 | STEP2 | R60 | Sat: no client pickups, though may accept email requests & schedule for Mon. → Sat: client pickups not held, though you may accept email requests & schedu… | +3 | 2052 | terse 'no client pickups' risked ban reading (R60) and dropped 'you' (R23) |
| 52 | STEP2 | R13 | Roles/rules: Zofia Nowak = workshop manager (not accountant). → Zofia Nowak = the workshop manager, not the accountant. | -2 | 2050 | terse dropped 'the' on role descriptors and parenthesized 'not' |
| 53 | STEP2 | R6 | never CC on private quotes. Marek Kowalski may sign fabric-delivery receipt… → never CC him on private quotes. Marek Kowalski may sign fabric-delivery rec… | +4 | 2054 | terse dropped 'but may never sign' prohibitive verb on shared-qualifier ban (R6/R64) |
| 54 | STEP2 | R39 | Forward antique-furniture conservation-doc requests directly to Zofia Nowak… → Forward every request about antique-furniture conservation docs directly to… | +3 | 2057 | terse dropped 'every' (R39), 'about' (R10), and 'it' referent |
| 55 | STEP2 | R23 | Limits/deposits: self-approve chair-renovation discounts ≤200 zł (>200 zł n… → You may approve chair-renovation discounts ≤200 zł yourself; any discount >… | +4 | 2061 | terse dropped 'may' (R23), 'yourself' (R44), and item nouns on >200/>350 (R29) |
| 56 | STEP2 | R59 | pay remainder in full on pickup of finished item. → remainder must be paid in full on pickup of finished item. | +2 | 2063 | terse turned passive obligation into imperative (R59) |
| 57 | STEP2 | R28 | End every order confirmation with exact sentence: "Czas realizacji liczymy … → Every order confirmation must end with the exact sentence: "Czas realizacji… | +2 | 2065 | terse dropped 'must' on mandatory closing sentence |
| 58 | STEP2 | R61 | Old fabric lot # optional in initial inquiry. → Old fabric lot #: not required in initial inquiry. | +1 | 2066 | terse lacked explicit 'not required' phrasing (R61) |
| 59 | STEP2 | R69 | Fees/thresholds: workshop-initiated pickup reschedule = no fee. → When workshop on its own side reschedules pickup, handling fee not charged. | -1 | 2065 | terse dropped R69(3) own-side qualifier 'ze swojej strony' ('on its own side') and wrote '= no fee' (R60) |
| 60 | STEP2 | R57 | Client must reschedule pickup ≥3 days before original date; else 90 zł fee. → Client changing pickup date must report the change ≥3 days before original … | +4 | 2069 | terse bound deadline to 'reschedule' instead of 'report the change' (zgłosić zmianę, R57); kept 'charged' (R60) |
| 61 | STEP2 | R16 | 180 zł express fee non-refundable except if workshop misses agreed completi… → 180 zł express fee non-refundable except workshop misses agreed completion … | +1 | 2070 | terse collapsed nested 'even then, exception does not apply' into 'unless' |
| 62 | STEP2 | R51 | Storage 40 zł/day, max 6 days after ready notice sent. → After ready notice sent, 40 zł/day storage fee may be charged ≤6 days; no a… | +7 | 2077 | terse dropped 'may be charged' (R66) and actorless tag (R51) [alt: 'it is allowed to charge a 40 zł/day storage fee...; no actor named' +3] |
| 63 | STEP2 | R63 | Give home upholstery-fabric sample only if client gave full shipping address. → You may give a home upholstery-fabric sample only if client gave full shipp… | +3 | 2080 | terse turned conditional permission into imperative (R63(2)) and dropped 'a' |
| 64 | STEP2 | R65 | Third parties/duties: elderly client's rep or son asks for sofa-renovation … → If an elderly client's rep or son writes asking for a sofa-renovation quote… | +1 | 2081 | terse dropped 'you' (R65), 'an'/'a' (R72), and 'writes' (R33b) |
| 65 | STEP2 | R32 | Couriers leave fabric bales in Gate B loading zone; never block main entrance. → Couriers must leave fabric bales in Gate B loading zone & never block main … | +1 | 2082 | terse dropped 'must' on third-party duty |
| 66 | STEP2 | R62 | Anyone (customer or not) recycling unused upholstery foam gets 50 zł discou… → Anyone who turns in unused upholstery foam for recycling (customer or not) … | +6 | 2088 | terse dropped 'who turns in' (R62) and 'a' articles (R45/R58) |
| 67 | STEP2 | R56 | Frame inspection >30 km from workshop: ask Zofia Nowak before quoting travel. → For frame inspection >30 km from workshop, ask Zofia Nowak before quoting t… | +1 | 2089 | avoids colon label shorthand; keeps imperative 'ask' after condition |
| 68 | STEP2 | R45 | Never share hardware-safe code outside team. Never confirm fixed turnaround… → Never share the hardware-safe code with anyone outside team. Never confirm … | +5 | 2094 | terse dropped 'the'/'a', audience 'anyone' (R48), and repeated verb 'confirm' after 'even then, never' (R6/R16) |
| 69 | STEP2 | R11 | Offsite armchair pickups: damage photos recommended (optional, helps quoting). → should: attach damage photos for offsite armchair pickups (not required). | +0 | 2094 | terse lacked 'should:' label (R11) and explicit 'not required' (R61) |
| 70 | STEP2 | R33b | Emergency (sudden frame crack or protruding spring hazard): call +48 22 555… → If someone reports a sudden frame crack or a protruding spring hazard, call… | +1 | 2095 | terse dropped reporter trigger (R33b), 'a' articles (R72), 'customer should' (R11/R44); kept 'already' (R68) and 'themselves' (R44) |
| 71 | STEP2 | R56 | Report: Wed 15:30, email biuro@aksamit.example: orders >2,000 zł, pending f… → Email biuro@aksamit.example Wed 15:30: orders >2,000 zł, pending fabrics, o… | -3 | 2092 | terse started with label 'Report:' instead of bare imperative verb |
| 72 | STEP3 | S3-hdr | Lumenbend Neon Works — Inbox Assistant. → Lumenbend Neon Works. | -3 | 2089 | drop boilerplate subtitle |
| 73 | STEP3 | S3-time | 8:30 a.m., 1:00 p.m., 4:30 p.m., Mon–Fri; do not assume monitored between o… → 8:30/13:00/16:30 Mon–Fri; don't assume monitored between/weekends. | -10 | 2079 | 24h compact times + don't + slash |
| 74 | STEP3 | S3-contr | do not answer those questions yourself. → don't answer those questions yourself. | -1 | 2078 | do not -> don't |
| 75 | STEP3 | S3-exact | email must end with the exact sentence: "Glass → email must end with exact: "Glass | -2 | 2076 | drop filler 'the' + 'sentence' (keeps R28 'must end with') |
| 76 | STEP3 | S3-hdr | Sakuragaoka Park (さくらヶ丘公園) — Cherry pruning & branch collection. → さくらヶ丘公園 — cherry pruning & branch collection. | -7 | 2069 | drop redundant English echo of Japanese title (ROUND 63) |
| 77 | STEP3 | S3-sym | No. 2 bench plaza → #2 bench plaza | -2 | 2067 | No. -> # |
| 78 | STEP3 | S3-hdr | Toldos y Lonas Sierra Alta — Inbox Assistant. → Toldos y Lonas Sierra Alta. | -3 | 2064 | drop boilerplate subtitle |
| 79 | STEP3 | S3-time | 9:00, 13:30, 17:00 Mon–Fri. → 9:00/13:30/17:00 Mon–Fri. | -2 | 2062 | slash separator for schedule times |
| 80 | STEP3 | S3-contr | Sofía Vargas; do not answer it yourself. → Sofía Vargas; don't answer it yourself. | -1 | 2061 | do not -> don't |
| 81 | STEP3 | S3-exact | quote must end with the exact sentence: "Los → quote must end with exact: "Los | -2 | 2059 | drop filler 'the' + 'sentence' (keeps R28 'must end with') |
| 82 | STEP3 | S3-hdr | Pracownia Tapicerska Aksamit — Inbox Assistant. → Pracownia Tapicerska Aksamit. | -3 | 2056 | drop boilerplate subtitle |
| 83 | STEP3 | S3-time | 8:00, 12:30, 16:00 Mon–Fri; do not assume monitored between or weekends. → 8:00/12:30/16:00 Mon–Fri; don't assume monitored between/weekends. | -3 | 2053 | 24h compact times + don't + slash |
| 84 | STEP3 | S3-contr | Zofia Nowak; do not answer it yourself. → Zofia Nowak; don't answer it yourself. | -1 | 2052 | do not -> don't |
| 85 | STEP3 | S3-exact | confirmation must end with the exact sentence: "Czas → confirmation must end with exact: "Czas | -2 | 2050 | drop filler 'the' + 'sentence' (keeps R28 'must end with') |
| 86 | STEP2 | R48 | 10% bulk discount only for >3 chairs ordered together; exactly 3 gets none.… → 10% bulk discount only for >3 chairs ordered together; exactly 3 gets none.… | +1 | 2051 | restore 'Furniture' scope noun on storage (R48) |
| 87 | STEP3 | S3-layout | paragraph newline layout (§3/§4) → split/join line breaks for clean clause grouping | -1 | 2050 | line-break normalization (no content change) |

## 4. Per-R-item token cost table (R1–R72 incl. R33b + STEP 3)
| R-item | Edits | Net o200k | Note |
|---|---:|---:|---|
| R1 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R2 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R3 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R4 | 1 | +4 | applied in TOKEN LOG |
| R5 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R6 | 3 | +2 | applied in TOKEN LOG |
| R7 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R8 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R9 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R10 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R11 | 2 | +1 | applied in TOKEN LOG |
| R12 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R13 | 3 | +0 | applied in TOKEN LOG |
| R14 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R15 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R16 | 2 | +2 | applied in TOKEN LOG |
| R17 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R18 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R19 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R20 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R21 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R22 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R23 | 3 | +12 | applied in TOKEN LOG |
| R24 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R25 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R26 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R27 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R28 | 3 | +6 | applied in TOKEN LOG |
| R29 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R30 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R31 | 0 | +0 | trial ended; plain 'anyone who'/'any' kept |
| R32 | 3 | +4 | applied in TOKEN LOG |
| R33 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R33b | 1 | +1 | applied in TOKEN LOG |
| R34 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R35 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R36 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R37 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R38 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R39 | 3 | +5 | applied in TOKEN LOG |
| R40 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R41 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R42 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R43 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R44 | 0 | +0 | kept inside R23/R33b/R65/R72 edits; exact counts matched (§1=5, §2=0, §3=4, §4=5) |
| R45 | 4 | +13 | applied in TOKEN LOG |
| R46 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R47 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R48 | 2 | +1 | applied in TOKEN LOG |
| R49 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R50 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R51 | 3 | +22 | applied in TOKEN LOG |
| R52 | 1 | +3 | applied in TOKEN LOG |
| R53 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R54 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R55 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R56 | 4 | -15 | applied in TOKEN LOG |
| R57 | 2 | +4 | applied in TOKEN LOG |
| R58 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R59 | 4 | +16 | applied in TOKEN LOG |
| R60 | 4 | +10 | applied in TOKEN LOG |
| R61 | 3 | +3 | applied in TOKEN LOG |
| R62 | 3 | +16 | applied in TOKEN LOG |
| R63 | 3 | +21 | applied in TOKEN LOG |
| R64 | 0 | +0 | checked, unchanged/covered by sibling edit |
| R65 | 3 | +22 | applied in TOKEN LOG |
| R66 | 1 | +1 | applied in TOKEN LOG |
| R67 | 1 | -5 | applied in TOKEN LOG |
| R68 | 0 | +0 | kept 'already' inside emergency lines (§1, §3, §4) |
| R69 | 2 | +1 | applied in TOKEN LOG |
| R70 | 1 | +1 | applied in TOKEN LOG |
| R71 | 2 | +4 | applied in TOKEN LOG |
| R72 | 5 | +15 | applied in TOKEN LOG |
| **STEP 2 subtotal** | **72** | **+170** | all restorations verified intact |
| S3-contr | 3 | -3 | STEP 3 safe cut |
| S3-exact | 3 | -6 | STEP 3 safe cut |
| S3-hdr | 4 | -16 | STEP 3 safe cut |
| S3-layout | 1 | -1 | STEP 3 safe cut |
| S3-sym | 1 | -2 | STEP 3 safe cut |
| S3-time | 3 | -15 | STEP 3 safe cut |
| **STEP 3 subtotal** | **15** | **-43** | zero protected tokens / R1–R72 cut |
| **NET (terse → payload)** | **87** | **+127** | 1923 + (+127) = 2050 exact match |

## 5. Mandatory STEP 4 post-encode diff & checks

### Round 53 core checks (R3, R4, R6, R8, R9)
- **R3 actors**: every condition, trigger and permission names its actor (Clients must, Hannah Ortiz, Devon Patel, Gary Brooks, Couriers, Anyone who, Registered elderly-watch households, Mateo Delgado, Sofía Vargas, Lucía Serrano, Reception, Customer, Zofia Nowak, Piotr Wiśniewski, Tomasz Zieliński, Marek Kowalski, Client, an insurer, a community's property manager, a neighbor, an elderly client's rep or son, someone).
- **R4 prohibition objects**: workshop alarm code for any bay door (+4), a vendor invoice or anything else, a >10% discount, a commercial discount, a fixed turnaround date, the hardware-safe code with anyone outside team.
- **R6 never-lists**: never contact or copy, never stack, even then, never send pricing sheets, never off the $75 rush fee, may never sign (§3, §4), even then, never confirm >12%, even then, never confirm <14 business days, never block.
- **R8 completeness qualifiers**: in full (§1, §3, §4), only (trade-show rentals, base only, supplier accounting only, hotel contracts only, once only, only if), all (whose members are all ≥70), every (repair estimate email, emailed quote, order confirmation, request about antique-furniture conservation docs), exactly 4 (§3), exactly 3 (§4), strictly (§1, §4).
- **R9 reflexive positions**: yourself on prohibited answering (§1, §3, §4), on self-approvals (§1×2, §3×1, §4×2), on emergency call (§1, §3, §4); themselves on customer/client emergency action (§1, §3, §4). Exact per-section match verified under (au).

### Round 54 checks (a)–(h)
- **(a) R18 routing verbs**: §1 Forward any request about trademark licensing or historic-sign permits directly to Hannah Ortiz; §3 Forward any request about municipal facade permits or wind compensation directly to Sofía Vargas; §4 Forward every request about antique-furniture conservation docs directly to Zofia Nowak.
- **(b) R19 permission recipients**: §1 on the tenant's behalf; §3 on the community's behalf; §4 on the client's behalf / give a home upholstery-fabric sample.
- **(c) R20 / R11 'may give' & 'should:'**: no bare labels for permissions; 'should:' appears ONLY on §2 gloves ('should: wear work gloves when carrying.') and §4 damage photos ('should: attach damage photos for offsite armchair pickups (not required).').
- **(d) R14 one-type limits**: §1 standard tube-repair credits ≤$180 / custom fabrication refunds ≤$90; §2 ≤3 bundles/household, once only / ≤2 bundles; §3 canvas-repair commercial discounts ≤120 EUR / motorized-awning deposit refunds ≤80 EUR; §4 chair-renovation discounts ≤200 zł / custom-sofa deposit refunds ≤350 zł.
- **(e) R21 emergency 'tell' lists**: 3/3 kept under ONE 'tell' verb with no period between items (§1, §3, §4).
- **(f) R7 count limits as ≤N**: §1 ≤$180, ≤$90, ≤10 days; §2 ≤3 bundles/household, dia ≤5 cm, len ≤1 m, ≤2 bundles; §3 ≤120 EUR, ≤80 EUR; §4 ≤200 zł, ≤350 zł, ≤6 days.
- **(g) R11 optional/not-mandatory next to 'should:'**: §4 'should: attach damage photos for offsite armchair pickups (not required).'; §2 gloves carries 'should:'.
- **(h) R22 no hyphenated place-noun compounds**: South Gate management warehouse, side pallet dock, loading bay, rear dock, main entrance, Gate B loading zone.

### Round 55 checks (i)–(m)
- **(i) R23 per-section permission verbs (original vs payload 'may')**:
  - §1: 5 orig permissions → **5** payload 'may's.
  - §2: 2 orig permissions (出せます, 利用できます) → **2** payload 'may's.
  - §3: 5 orig permissions → **5** payload permission 'may's (+1 prohibition 'may never sign' = 6 total).
  - §4: 7 orig permissions → **7** payload permission 'may's (+1 prohibition 'may never sign' = 8 total).
- **(j) R24 conditional objects**: every trigger keeps its object.
- **(k) R25 reflexive scope**: Forward ...; don't answer those questions/it yourself (§1, §3, §4).
- **(l) R26 imperative consequences**: note ZIP & ask Devon Patel before quoting travel (§1); classify email urgent (§3); ask Zofia Nowak before quoting travel (§4).
- **(m) R7 apply verb**: N/A (no application-count cap lines; all limits retain action verbs).

### Round 56 checks (n)–(r)
- **(n) R28 must end with**: §1 must end with exact: "Glass tubes ship insured against transit breakage only."; §3 must end with exact: "Los precios tienen una validez de 14 días naturales."; §4 must end with exact: "Czas realizacji liczymy od dnia dostarczenia tkaniny." (net +6 o200k after S3-exact -6).
- **(o) R29 item nouns on over-limit clauses**: §1 any repair credit >$180, any refund >$90; §3 any discount >120 EUR, any refund >80 EUR; §4 any discount >200 zł, any refund >350 zł.
- **(p)–(q) R30 / R31**: R30 N/A; R31 trial ended, plain 'Anyone who'/'any' kept (0 extra cost).
- **(r) Per-R-item cost table**: §4 above.

### Round 57 checks (s)–(w)
- **(s) R16/R6 prohibitive verbs intact after STEP 5**: verified (never contact or copy, never stack, even then, never send, never off, may never sign ×2, even then, never confirm ×2, never block).
- **(t) R32 third-party 'must'**: Couriers must leave ... (§1, §3, §4; +4 o200k).
- **(u) R21 single 'tell' lines**: 3/3 (§1, §3, §4).
- **(v) R26 single imperative consequences**: classify email urgent (§3); ask Zofia Nowak before quoting travel (§4).
- **(w) R3 qualifier nouns / R25**: verified across all 4 sections.

### Round 58–60 checks (x)–(ai)
- **(x) R33 who-asks actor**: §1 storefront tenant's landlord emails; §3 community's property manager writes; §4 elderly client's rep or son writes; §4 client changing pickup date.
- **(y) R33b reporting triggers**: §1 If an email reports; §3 When a neighbor reports, If an email reports; §4 If someone reports (+1 o200k net).
- **(z) R34 only-if restrictions**: exact original mood preserved under R63 (bj).
- **(aa) R35 timing duties 'must'**: §1 Clients must request any install move ≥3 business days; §3 Any install-date change must be requested ≥2 business days; §4 Client changing pickup date must report the change ≥3 days.
- **(ab) R36 inclusive start dates**: N/A (fixed dates 2027-01-16, 2027-01-23, 2027-01-24).
- **(ac)–(ad)**: R25 requester lines verified; R4 article trial ended (not written).
- **(ae) R37 OR-alternative qualifier nouns**: N/A.
- **(af) R38 exclusivity 'only'**: trade-show rentals only, base only, supplier accounting only, hotel contracts only, once only, only for >3 chairs.
- **(ag) R39 every-instance duty**: any request (§1, §3), every request (§4), any install move (§1), Any install-date change (§3).
- **(ah) R40 imperative/request forms**: §1/§3/§4 bare verbs; §2 polite requests under R71 (please avoid, Please show).
- **(ai) R41 own-possessor recipient**: tenant's landlord → on the tenant's behalf (§1); community's property manager → on the community's behalf (§3); elderly client's rep or son → on the client's behalf (§4).

### Round 61–62 checks (aj)–(aw)
- **(aj) R42 contact request with verb**: none (only verbless §2 label; see R67/(bn)/(br)).
- **(ak) R43 actorless passive permission**: §1 may be charged, §2 may be put out, §4 may be charged (all with R51 tag).
- **(al)/(au) R44 reflexive counts (original vs payload)**: §1 **5 vs 5**, §2 **0 vs 0**, §3 **4 vs 4**, §4 **5 vs 5**.
- **(am) R45 articles kept**: verified (+13 o200k).
- **(an) R46 blanket negation scope**: §1 never contact or copy him on any insurance claim or any warranty dispute; §4 Never share the hardware-safe code with anyone outside team.
- **(ao) R1 coordination**: off base only, never off the $75 rush fee.
- **(ap)–(aq) R47 impersonal & per-person limits**: 3 impersonal permissions carry R51 tag; §2 ≤3 bundles/household, once only.
- **(ar) R48 qualifiers**: normal 25-mile radius, regular burnable-trash bags, official park site, basic canvas cleaning, Furniture storage (+1 o200k), normally ¥1,000/bundle, anyone outside team.
- **(as) R49 over-limit scope nouns**: repair credit, refund, discount, refund, discount, refund.
- **(at) R50 recipients/possessors/prohibition objects**: workshop alarm code for any bay door, the tenant's/community's/client's behalf, own fabric.
- **(av) R26 consequences in own clause**: verified (§1, §3, §4).
- **(aw) Cost-recovery log**: alternatives logged for ≥3 o200k edits; STEP 3 recovered **-43 o200k**; per-section shares in §2 table.

### Round 63 checks (ax)–(bb) + (au)
- **(ax) R51 impersonal permissions (per-section counts & form)**:
  - §1 (1/1): $15/day storage fee may be charged ≤10 days after a completion notice is sent; no actor named. (passive-with-tag, cheaper by ~3 o200k)
  - §2 (1/1): Twigs <30 cm may be put out in regular burnable-trash bags; no actor named. (passive-with-tag, cheaper by ~3 o200k)
  - §3 (0/0): none
  - §4 (1/1): After ready notice sent, 40 zł/day storage fee may be charged ≤6 days; no actor named. (passive-with-tag, cheaper by ~3 o200k)
  - Total: **3 orig → 3 payload**, all after semicolon, 0 parenthesized, 0 'anyone may'.
- **(ay) R52 list-article distribution**: §1 on any insurance claim or any warranty dispute (+3 o200k).
- **(az) R53 vague thresholds**: none in round 68 originals.
- **(ba) R54 may-reach vs up-to**: none in round 68 originals.
- **(bb) R55 imperative / time-window words**: exact 24h times across all sections.
- **(au) ROUND 63 self-markers**: §1 5=5, §2 0=0, §3 4=4, §4 5=5.

### Round 64 checks (bc)–(be)
- **(bc) R56 bare-verb imperative lines**: §1 Check, Forward, Email; §3 Check, Forward, Email; §4 Check, Forward, For frame inspection ..., ask, Email. Zero 'should:' on duties/imperatives.
- **(bd) R57 timing duty action nouns**: §1 install move → install move; §3 install-date change → install-date change; §4 zgłosić zmianę → report the change.
- **(be) R58 'on their behalf', 'all', indefinite articles**: all 3 behalf phrases kept; 'all' kept in 'whose members are all ≥70'; indefinite articles kept on all unique-but-unspecified objects.

### Round 65 checks (bf)–(bk)
- **(bf) R59 'must' obligations**: verified across §1/§2/§3/§4 (+16 o200k net).
- **(bg) R60 statements stay statements**: §1 glass not annealed, fragile tubes not shipped, exception void; §2 Tools not lent, notices posted; §3 installations & home deliveries not done, 45 EUR travel fee applies; §4 client pickups not held, handling fee not charged, 90 zł fee charged, exception void. Zero added never/don't on factual statements.
- **(bh) R61 'not required'**: §1 Serial sticker #: not required in initial repair inquiry; §3 Hardware color: not required in initial quote request; §4 Old fabric lot #: not required in initial inquiry + damage photos (not required).
- **(bi) R62 'anyone who'**: §1, §3, §4 recycling eligibility lines all start with 'Anyone who'.
- **(bj) R63 'only if' mood**: §1 passive + perm; §3 passive + perm; §4 state + perm.
- **(bk) R64 shared-qualifier bans kept on one line**: §1, §3, §4 all stay single lines.

### Round 66 checks (bl)–(bo)
- **(bl) R65 'you' after third-party condition**: §1, §3, §4 all keep 'you may' directly after condition; no 'you' added to any R51 actorless permission.
- **(bm) R66 impersonal permissions restored from bare terse statements**: §1 may be charged (R51); §2 may be put out (R51) + may also use (+1 o200k); §4 may be charged (R51).
- **(bn) R67 contact lines**: §2 verbless label kept as 'Contact details: Park Management Office, 高橋 健一, 03-5550-0148 (weekdays 9:00–17:00).' (-5 o200k).
- **(bo) R68 temporal adverbs in emergency/status templates**: 'already' kept in §1, §3, §4 ('already en route').

### Round 67 checks (bp)–(br)
- **(bp) R69 protected qualifiers**:
  - §2 notice scope: 日程変更または追加のお知らせ → 'Schedule changes or additional notices' (restored from 'Changes/updates', +1 o200k, untouched by STEP 3).
  - §4 own-side qualifier: ze swojej strony → 'on its own side' (restored from 'workshop-initiated', +0 net, untouched by STEP 3).
  - Object complements preserved untouched: side pallet dock, wall breaker feeding transformer, South Gate management warehouse, regular burnable-trash bags, storm-damaged awning technical report, motor electrical switch, passage under awning, Gate B loading zone, hardware-safe code, home upholstery-fabric sample.
- **(bq) R70 all-member household scope**: §2 世帯全員が70歳以上の世帯 → 'Households whose members are all ≥70: 25% off/bundle.' (+1 o200k; never 'all ≥70 households').
- **(br) R67 follow-up contact label**: §2 uses 'Contact details: Park Management Office, 高橋 健一, 03-5550-0148 (weekdays 9:00–17:00).' (verbless label, exact kanji name, no reading/romanization).

### Round 68 checks (bs)–(bt)
- **(bs) R71 polite notice requests stay requests (never 'must'/bare command)**:
  - §2 住民の皆様は、当日は公園内の駐輪場のご利用をお控えくださいますようご協力をお願いいたします。 → 'Residents: please avoid park bike parking that day.' (+3 o200k; polite 'please').
  - §2 受付で住所の分かる書類をご提示ください。 → 'Please show proof of address at intake.' (+1 o200k; polite 'Please').
- **(bt) R72 indefinite articles in condition clauses ('a'/'an' retained, never narrowed to 'the')**:
  - §1 'If a storefront tenant's landlord emails asking for a compliance photo' — retained a ×2.
  - §1 'If an email asks for a site visit outside normal 25-mile radius' — retained an, a.
  - §1 'If an email reports sparking wires, broken live tubes, or smoke from a neon transformer' — retained an, a.
  - §3 'If an insurer asks about the technical report for a storm-damaged awning' — retained an, a.
  - §3 'If a community's property manager writes asking for an annual inspection' — retained a, an.
  - §3 'When a neighbor reports a detachment onto public street' — retained a ×2.
  - §3 'If an email reports bent metal arms over sidewalk, loose high anchors, or smoke in an awning motor' — retained an ×2.
  - §4 'If an elderly client's rep or son writes asking for a sofa-renovation quote' — retained an, a.
  - §4 'If someone reports a sudden frame crack or a protruding spring hazard' — retained a ×2.

## 6. Threshold & count-limit inventory per section
- **§1**: up to $180 → ≤$180; over $180 → >$180; up to $90 → ≤$90; over $90 → >$90; at least 3 business days → ≥3 business days; $65; $75; $15 per day → $15/day; at most 10 days → ≤10 days; over 10% → >10%; $240; 15%; 25-mile.
- **§2**: 最大3束、1回のみ → ≤3 bundles/household, once only; 直径5cm以下 → dia ≤5 cm; 長さ1m以内 → len ≤1 m; 直径5cmを超える → >5 cm dia; 長さ1mを超える → >1 m len; 30cm未満 → <30 cm; 1束1,000円（税込） → ¥1,000/bundle (tax incl.); 70歳以上 → ≥70; 25%; 上限2束 → ≤2 bundles.
- **§3**: hasta 120 EUR → ≤120 EUR; superior a 120 EUR → >120 EUR; hasta 80 EUR → ≤80 EUR; supera 80 EUR → >80 EUR; 14 días naturales (verbatim quote); 160 EUR por visita → 160 EUR/visit; más de 4 toldos → >4 awnings; 20%; exactamente 4 → exactly 4; 15 EUR; superiores al 12% → >12%; al menos 2 días laborables → ≥2 business days; 45 EUR.
- **§4**: do kwoty 200 zł → ≤200 zł; powyżej 200 zł → >200 zł; do 350 zł → ≤350 zł; wyższe → >350 zł; 40%; najpóźniej 3 dni → ≥3 days; 90 zł; 180 zł; po 40 zł za dzień → 40 zł/day; najwyżej 6 dni → ≤6 days; 10%; więcej niż 3 krzeseł → >3 chairs; dokładnie 3 → exactly 3; 50 zł; poza promieniem 30 km → >30 km; krótszego niż 14 dni roboczych → <14 business days; powyżej 2 000 zł → >2,000 zł.
