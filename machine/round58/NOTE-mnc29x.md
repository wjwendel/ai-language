# NOTE — MNC29x-R58 encode (round58), written 2026-12-03 CT

## Result (STEP 5) — TARGET MISSED, STOPPED
- o200k (python3 tiktoken o200k_base): originals.txt **3104**; baselines/a_terse.txt **1868**; payload_mnc29x.txt **1997**.
- TARGET = 1868 + round(0.01 × 3104) = 1868 + 31 = **1899**. Payload 1997 → **NOT met, overrun +98** over target; **+129 vs terse** (goal ≤ terse not met).
- STEP 2 restorations total +150 (101 rows incl. 12 Keep-names rows, net +5); STEP 3 kept cuts −21. Round-58 budget changes: R13 "(unnamed)" not added (measured saving 3), R31 "at all" not written (measured saving 5: Juniors line 17→14, resident line 15→13).
- STEP 5: re-checked every STEP 2 edit; no edit was found that no R-item (or the Keep-names rule) requires, so none was undone; further no-risk STEP 3 cuts were tried (list below; zero-saving ones rejected). Per RULES R27/STEP 5 the encode STOPS here and the overrun is reported; no restoration, "may", trigger object, reflexive, imperative half, R33 asker, R33b reporter, R34 verb or R35 "must" was cut.
- The overrun pays for (per-R-item table below): R6 never-lists +27, R33 who-asks +24, R23 "may" +22, R29 item nouns +15, R25 +6, R19 +5, R3 +5, R26 +5, R34 +5, R35 +5, R11 +5, R33b +5, R28 +5, Keep-names +5, R32 +4, R10 +4, R9 +3, R21 +3, R20 +1, R36 +1, R7 −3, R22 −2, R7+R31 0.

## Files opened
- /workspace/jordan-context/ailang/machine/round58/dispatch/enc_mnc29x.txt (dispatch)
- /workspace/jordan-context/ailang/machine/round58/MNC29x-R58-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round58/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round58/baselines/a_terse.txt (TERSE)
- /workspace/jordan-context/ailang/machine/tools2/tok.py was run (not read), as STEP 5 requires. No other file opened (directory listing only).

## STEP 1
Payload started as an exact copy of a_terse.txt (four sections, "§N" lines kept).

## TOKEN LOG (STEP 2 rows, then STEP 3 kept cuts; running payload total in o200k)
Rows whose kind names two items (e.g. "R7+R31") are single edits that fixed both; "Keep-names" = RULES "Keep: names as in the original" (Chinese names in characters, Hindi-section names in Devanagari), not an R-item.

| # | step | before | after | Δ o200k | R-item / cut kind | running total | how a terse reader could act wrongly |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 'never signs as owner.' | 'Dana must never sign a letter as owner.' | +4 | R6 | 1872 | 'never signs' descriptive, drops 'a letter'; read as a fact, not a ban |
| 2 | 2 | 'Only head RO closes lane' | 'Only head RO may close lane' | +1 | R23 | 1873 | 'closes' reads as description/duty |
| 3 | 2 | 'any RO reopens' | 'any RO may reopen' | +0 | R23 | 1873 | 'reopens' reads as a duty to reopen |
| 4 | 2 | 'never approves refunds or signs as head RO.' | 'Liam must never approve refunds; Liam must never sign anything as head RO.' | +6 | R6 | 1879 | one subject, two descriptive verbs; 'anything' tail dropped; actor can move |
| 5 | 2 | 'Lane bookings: confirm' | 'Lane bookings: may confirm' | +1 | R23 | 1880 | bare imperative read as a duty to confirm |
| 6 | 2 | 'more that day → ask Dana.' | 'more lane bookings that day → ask Dana.' | +2 | R29 | 1882 | 'more that day' names no item; section also has group lessons |
| 7 | 2 | 'Saturdays: ≤8 lane bookings' | 'Saturdays: may confirm ≤8 lane bookings' | +2 | R23 | 1884 | no verb/modal; reads as quota or duty |
| 8 | 2 | 'Group lessons: ≤3/week yourself;' | 'Group lessons: may confirm ≤3/week yourself;' | +2 | R23 | 1886 | no verb/modal |
| 9 | 2 | 'more that week need approval.' | 'more group lessons that week need approval.' | +2 | R29 | 1888 | 'more that week' names no item |
| 10 | 2 | '≤$120: send yourself;' | '≤$120: may send yourself;' | +1 | R23 | 1889 | bare imperative read as duty |
| 11 | 2 | 'Juniors 12+ or with' | 'Juniors ≥12 or any with' | +0 | R7+R31 | 1889 | '12+' is not an inclusivity symbol; 'any junior who holds' lost 'any' |
| 12 | 2 | 'Lane booking move: first free; second $15.' | 'Customer wants lane booking moved: may move it ≤1×, free; second $15.' | +8 | R33 | 1897 | asker and 'may' dropped; r57 decoders gave the permission to the customer / wrote a passive |
| 13 | 2 | 'may send that member's attendance record.' | 'may send that parent the member's attendance record.' | +2 | R19 | 1899 | recipient (that parent) dropped; record could go to anyone |
| 14 | 2 | 'First-time visitors: may get one free practice end.' | 'May give first-time visitors one free practice end.' | -1 | R20 | 1898 | 'X may get Y' reads as an entitlement |
| 15 | 2 | 'Lane booking cancelled ≥48h' | 'Customer cancels lane booking ≥48h' | +2 | R3 | 1900 | passive trigger, no actor |
| 16 | 2 | 'start: full refund;' | 'start: refund it in full;' | +2 | R26 | 1902 | 'full refund' noun phrase read as entitlement/description |
| 17 | 2 | 'Lesson fee refunded only if range cancels.' | 'Refund lesson fee only if range itself cancels.' | +1 | R34 | 1903 | noun phrase read as description; 'itself' dropped |
| 18 | 2 | 'Party booking changes ≥5 days' | 'Party booking changes must be ≥5 days' | +2 | R35 | 1905 | bare condition can read as a fee rule, not a duty |
| 19 | 2 | 'Requested day full: suggest backup date.' | 'should: suggest backup date when requested day full.' | +2 | R11 | 1907 | recommendation as bare imperative (reads required) |
| 20 | 2 | 'booked customers may get car-park gate code 4417.' | 'may give booked customers the car-park gate code 4417.' | +1 | R20 | 1908 | 'customers may get' reads as entitlement; R19 recipient + R5 'the' in same edit |
| 21 | 2 | 'Courier arrow shipments: locked cage' | 'Arrow shipment couriers must leave them in locked cage' | +4 | R32 | 1912 | label; couriers' duty gone (r56 decoded 'should leave') |
| 22 | 2 | 'Couriers: north gate only.' | 'May tell couriers to use north gate only.' | +3 | R21 | 1915 | reads as couriers' own rule; assistant's 'may tell' permission (R23) gone |
| 23 | 2 | 'Children's draw-weight questions:' | 'Questions about children's draw weights:' | +1 | R10 | 1916 | bare-noun topic narrower than 'questions about' |
| 24 | 2 | 'don't answer, forward to Rosa;' | 'don't answer yourself; forward → Rosa;' | +1 | R25 | 1917 | 'yourself' dropped -> reads as a flat ban (R18 arrow in same edit) |
| 25 | 2 | 'Person hurt by arrow, still on site:' | 'Someone writes person hurt by arrow, still on site:' | +2 | R33b | 1919 | bare state label reads as known fact / status |
| 26 | 2 | 'keep everyone off shooting line.' | 'keep everyone off shooting line themselves.' | +1 | R9 | 1920 | 'themselves' dropped; customer could delegate |
| 27 | 2 | 'Every booking confirmation ends:' | 'Every booking confirmation must end:' | +1 | R28 | 1921 | 'ends:' read as description |
| 28 | 2 | 'Every invoice begins:' | 'Every invoice must begin:' | +1 | R28 | 1922 | 'begins:' read as description |
| 29 | 2 | 'Xingfuli complex' | '幸福里 complex' | -2 | Keep-names | 1920 | name not written as the original writes it |
| 30 | 2 | 'east-gate plaza' | 'east gate plaza' | -1 | R22 | 1919 | hyphenated place compound |
| 31 | 2 | 'etc.) accepted, no subsidy.' | 'etc.) may be handed in, no subsidy.' | +3 | R23 | 1922 | 也可以交回 permission written as 'accepted' description |
| 32 | 2 | 'extra 10% off list price,' | 'may get extra 10% off list price,' | +2 | R23 | 1924 | 还可抵扣 permission lost |
| 33 | 2 | 'max ¥300/unit.' | '≤¥300/unit.' | +0 | R7 | 1924 | 'max' -> limit symbol (最多) |
| 34 | 2 | 'Application forms at property service center from Dec 1;' | 'Application forms may be collected at property service center from Dec 1;' | +3 | R23 | 1927 | 可…领取 permission lost |
| 35 | 2 | 'from Dec 1;' | 'from Dec 1 on;' | +1 | R36 | 1928 | 12月1日起 inclusive start; (b) 'from Dec 1 on' 5 vs (a) 'from Dec 1 (12月1日起)' 10 -> (b) |
| 36 | 2 | 'Form needs householder' | 'Form must include householder' | +1 | R11 | 1929 | 必须填写 'must include' turned into 'needs' |
| 37 | 2 | 'Max 3 units/household;' | 'Each household may apply for ≤3 units;' | +1 | R7 | 1930 | application limit read as holding limit; apply verb dropped |
| 38 | 2 | 'Subsidy only for households that have fully paid this year's property fee.' | 'Only households that have fully paid this year's property fee may get subsidy.' | +0 | R23 | 1930 | 才可领取 permission lost |
| 39 | 2 | 'Collection: householder in person with ID, signs;' | 'Collection: householder must come in person with ID, sign;' | +2 | R25 | 1932 | 必须本人亲自 duty with actor written as description |
| 40 | 2 | 'Drop-off open to all residents, any age;' | 'All residents, any age, may join drop-off;' | +1 | R23 | 1933 | 均可参加 permission written as description |
| 41 | 2 | 'Free home pickup by appointment: seniors 70+ living alone, or any resident unable to carry due to injury/illness.' | 'Free home pickup by appointment: seniors ≥70 living alone, or any resident unable to carry due to injury/illness.' | -1 | R7 | 1932 | '70+' not an inclusivity symbol (以上（含70岁）) |
| 42 | 2 | 'Free home pickup by appointment: seniors ≥70 living alone, or any resident unable to carry due to injury/illness.' | 'Seniors ≥70 living alone, or any resident unable to carry due to injury/illness, may book free home pickup.' | +0 | R23 | 1932 | 可以免费预约 permission as label; eligible actor not subject |
| 43 | 2 | '>60 kg: book pickup' | '>60 kg: must book pickup' | +1 | R35 | 1933 | 须提前3天 timing duty without 'must' |
| 44 | 2 | 'Fewer than 20 households registered:' | '<20 households registered:' | -3 | R7 | 1930 | threshold as symbol (不足20) |
| 45 | 2 | 'east-gate notice board' | 'east gate notice board' | -1 | R22 | 1929 | hyphenated place compound |
| 46 | 2 | 'Liu Jianhua' | '刘建华' | +0 | Keep-names | 1929 | name not written as the original writes it |
| 47 | 2 | 'never signs quote as owner.' | 'Tomás must never sign a quote as owner.' | +4 | R6 | 1933 | descriptive 'never signs' |
| 48 | 2 | 'Home fittings: confirm' | 'Home fittings: may confirm' | +1 | R23 | 1934 | bare imperative |
| 49 | 2 | 'more that day → ask Lucía.' | 'more home fittings that day → ask Lucía.' | +2 | R29 | 1936 | 'more' names no item |
| 50 | 2 | 'separate limit: ≤8/day;' | 'separate limit: may confirm ≤8/day;' | +2 | R23 | 1938 | no 'may'/verb |
| 51 | 2 | 'more need Andrés.' | 'more studio fittings need Andrés.' | +2 | R29 | 1940 | 'more' names no item |
| 52 | 2 | 'Discounts >10%: Marta only.' | 'Only Marta may approve discounts >10%.' | +0 | R23 | 1940 | label; approval verb and 'may' lost |
| 53 | 2 | 'Reschedule: once free; second €12.' | 'Client wants date changed: may change it ≤1×, free; second €12.' | +8 | R33 | 1948 | asker and 'may' dropped |
| 54 | 2 | 'may send month's visit calendar,' | 'may send club month's visit calendar,' | +1 | R19 | 1949 | recipient (al club) dropped |
| 55 | 2 | '€30 deposit refunded only if studio cancels.' | 'Refund €30 deposit only if studio itself cancels.' | +1 | R34 | 1950 | noun phrase read as description; 'el propio estudio' dropped |
| 56 | 2 | 'Studio fitting cancelled ≥48h' | 'Client cancels studio fitting ≥48h' | +2 | R3 | 1952 | passive trigger, no actor |
| 57 | 2 | 'ahead: full refund;' | 'ahead: refund it in full;' | +2 | R26 | 1954 | noun phrase consequence |
| 58 | 2 | 'Van full: propose alternate date.' | 'should: propose alternate date when van full.' | +2 | R11 | 1956 | 'Debería' recommendation as bare imperative |
| 59 | 2 | 'booked clients may get studio parking code 2290.' | 'may give booked clients the studio parking code 2290.' | +1 | R20 | 1957 | 'clients may get' reads as entitlement |
| 60 | 2 | 'owners must collect;' | 'their owners must collect;' | +1 | R3 | 1958 | possessor 'sus dueños' shortened (R3 names this case) |
| 61 | 2 | 'E-bike inquiries → Raúl;' | 'Inquiries about e-bikes → Raúl;' | +3 | R10 | 1961 | 'relativa a' topic as bare noun |
| 62 | 2 | 'e-bike fitting bookings: confirm yourself.' | 'e-bike fitting bookings: may confirm yourself.' | +1 | R23 | 1962 | permission as imperative |
| 63 | 2 | 'Injury/pain questions:' | 'Questions about injury/pain:' | +1 | R10 | 1963 | 'sobre' topic as bare noun |
| 64 | 2 | 'don't answer, forward to Tomás;' | 'don't answer yourself; forward → Tomás;' | +1 | R25 | 1964 | 'usted mismo' dropped -> flat ban |
| 65 | 2 | 'only thing you do yourself is send warranty form when client attaches invoice;' | 'may only send warranty form yourself, when client attaches invoice;' | -2 | R23 | 1962 | 'puede' permission written as 'you do'; R30 form ('may only' on the action) in same edit |
| 66 | 2 | 'Cyclist fell off trainer, still in studio:' | 'Someone writes cyclist fell off trainer, still in studio:' | +1 | R33b | 1963 | bare state label |
| 67 | 2 | 'lying down, not moving.' | 'lying down, not moving, themselves.' | +2 | R9 | 1965 | 'él mismo' dropped |
| 68 | 2 | 'Every quote begins «' | 'Every quote must begin «' | +1 | R28 | 1966 | 'begins' description |
| 69 | 2 | 'every confirmation email ends «' | 'every confirmation email must end «' | +1 | R28 | 1967 | 'ends' description |
| 70 | 2 | '≤€150: send yourself;' | '≤€150: may send yourself;' | +1 | R23 | 1968 | imperative |
| 71 | 2 | '>€150: Lucía approves;' | 'parts quotes >€150: Lucía approves;' | +2 | R29 | 1970 | over-limit item unnamed next to custom wheel quotes |
| 72 | 2 | '"Hari Chhat" rooftop' | '"हरी छत" rooftop' | +0 | Keep-names | 1970 | name not in Devanagari as the original writes it |
| 73 | 2 | 'Owner: Harish Chaudhary.' | 'Owner: हरीश चौधरी.' | +1 | Keep-names | 1971 | name not written as the original writes it (Keep rule, not an R-item) |
| 74 | 2 | 'Sunita Rao: operations head' | 'सुनीता राव: operations head' | +2 | Keep-names | 1973 | name not written as the original writes it (Keep rule, not an R-item) |
| 75 | 2 | 'never signs contract as owner.' | 'सुनीता must never sign a contract as owner.' | +5 | R6 | 1978 | descriptive 'never signs' |
| 76 | 2 | 'Vikram Mehta: head gardener. Deepak Joshi:' | 'विक्रम मेहता: head gardener. दीपक जोशी:' | +1 | Keep-names | 1979 | name not written as the original writes it (Keep rule, not an R-item) |
| 77 | 2 | 'Deepak may sign plant' | 'दीपक may sign plant' | +0 | Keep-names | 1979 | name not written as the original writes it (Keep rule, not an R-item) |
| 78 | 2 | 'never approves discounts or signs as head gardener.' | 'दीपक must never approve discounts; दीपक must never sign anything as head gardener.' | +8 | R6 | 1987 | one subject two descriptive verbs; 'किसी चीज़' (anything) dropped |
| 79 | 2 | 'Ramesh Agarwal' | 'रमेश अग्रवाल' | -1 | Keep-names | 1986 | name not written as the original writes it (Keep rule, not an R-item) |
| 80 | 2 | '≤₹5000: approve yourself;' | '≤₹5000: may approve yourself;' | +1 | R23 | 1987 | imperative |
| 81 | 2 | '>₹5000 → ask Sunita.' | 'repair estimates >₹5000 → ask सुनीता.' | +3 | R29 | 1990 | over-limit item unnamed (two estimate types); name in same edit |
| 82 | 2 | '≤₹8000: send yourself;' | '≤₹8000: may send yourself;' | +1 | R23 | 1991 | imperative |
| 83 | 2 | '>₹8000: Vikram approves.' | 'planting estimates >₹8000: विक्रम approves.' | +2 | R29 | 1993 | over-limit item unnamed; name in same edit |
| 84 | 2 | 'Monsoon (Jul–Sep): confirm' | 'Monsoon (Jul–Sep): may confirm' | +1 | R23 | 1994 | imperative |
| 85 | 2 | 'rooftops, Sunita approves' | 'rooftops, सुनीता approves' | +1 | Keep-names | 1995 | name not written as the original writes it (Keep rule, not an R-item) |
| 86 | 2 | 'Visit reschedule: once free; second ₹150.' | 'Client wants visit date changed: may change it ≤1×, free; second ₹150.' | +8 | R33 | 2003 | asker and 'may' dropped |
| 87 | 2 | 'may send monthly maintenance' | 'may send building manager monthly maintenance' | +2 | R19 | 2005 | recipient (उन्हें = building manager) dropped |
| 88 | 2 | 'New clients: may get one free compost bag.' | 'May give new clients one free compost bag.' | -1 | R20 | 2004 | entitlement reading |
| 89 | 2 | 'date changes ≥5 days ahead;' | 'date changes must be ≥5 days ahead;' | +2 | R35 | 2006 | ज़रूरी है timing duty without 'must' |
| 90 | 2 | 'visit: 25% cancellation fee' | 'visit: charge 25% cancellation fee' | +1 | R26 | 2007 | noun-phrase consequence (original imperative लें) |
| 91 | 2 | '₹500 advance refunded only if Hari Chhat cancels.' | 'Refund ₹500 advance only if हरी छत itself cancels visit.' | +3 | R34 | 2010 | noun phrase; 'स्वयं' dropped (name in Devanagari in same edit) |
| 92 | 2 | 'Annual contract cancelled only on contract-holder's own written request;' | 'Cancel annual contract only if contract holder personally requests in writing;' | +0 | R25 | 2010 | 'own written request' loses proxy-excluding reading (R34 imperative in same edit) |
| 93 | 2 | 'booked clients may get roof service-lift code 7031.' | 'may give booked clients the roof service-lift code 7031.' | +1 | R20 | 2011 | entitlement reading |
| 94 | 2 | 'Seed/compost couriers: leave' | 'Seed/compost couriers must leave' | +0 | R32 | 2011 | label; 'छोड़ने होंगे' duty gone |
| 95 | 2 | 'forward to Vikram yourself;' | 'forward to विक्रम yourself;' | +0 | Keep-names | 2011 | name not written as the original writes it (Keep rule, not an R-item) |
| 96 | 2 | 'Pesticide health questions:' | 'Health questions about pesticide:' | -1 | R10 | 2010 | 'के बारे में' topic as bare noun |
| 97 | 2 | 'don't answer, forward to Harish;' | 'don't answer yourself; forward → हरीश;' | +2 | R25 | 2012 | 'ख़ुद' dropped -> flat ban (name in same edit) |
| 98 | 2 | 'Roof water tank leaking into flat below:' | 'Someone writes roof water tank leaking into flat below:' | +2 | R33b | 2014 | bare state label |
| 99 | 2 | 'Every quotation email ends:' | 'Every quotation email must end:' | +1 | R28 | 2015 | 'ends:' description |
| 100 | 2 | 'send Sunita week's' | 'send सुनीता week's' | +1 | Keep-names | 2016 | name not written as the original writes it (Keep rule, not an R-item) |
| 101 | 2 | 'Only Harish may waive client's annual fee; Sunita may' | 'Only हरीश may waive client's annual fee; सुनीता may' | +2 | Keep-names | 2018 | name not written as the original writes it (Keep rule, not an R-item) |
| 102 | 3 | ' ("Thank you for choosing Hari Chhat.")' | '' | -10 | cut: filler (English gloss of quoted sentence; quote kept verbatim) | 2008 |  |
| 103 | 3 | 'start: refund it in full;' | 'start: refund in full;' | -1 | cut: pronoun | 2007 |  |
| 104 | 3 | 'ahead: refund it in full;' | 'ahead: refund in full;' | -1 | cut: pronoun | 2006 |  |
| 105 | 3 | 'must be ≥5 days before party;' | 'must be ≥5 days ahead;' | -1 | cut: repeated noun | 2005 |  |
| 106 | 3 | 'Only households that have fully paid' | 'Only households that fully paid' | -1 | cut: filler | 2004 |  |
| 107 | 3 | 'Arrow shipment couriers must leave them in' | 'Couriers must leave arrow shipments in' | -1 | cut: reorder | 2003 |  |
| 108 | 3 | 'Each household may apply for ≤3 units;' | 'Household may apply for ≤3 units;' | -1 | cut: determiner | 2002 |  |
| 109 | 3 | 'lane booking ≥48h before start:' | 'lane booking ≥48h ahead:' | -1 | cut: synonym (before start -> ahead) | 2001 |  |
| 110 | 3 | 'may tell customer it was passed on.' | 'may tell customer it was forwarded.' | -1 | cut: synonym | 2000 |  |
| 111 | 3 | 'सुनीता approves each of those visits.' | 'सुनीता approves each such visit.' | -1 | cut: filler | 1999 |  |
| 112 | 3 | 'Bldg 2, 1F' | 'Bldg 2 1F' | -1 | cut: punctuation | 1998 |  |
| 113 | 3 | 'Check citas@cadencia.example 9:00 and 15:00, Mon–Sat.' | 'Check citas@cadencia.example 9:00, 15:00 Mon–Sat.' | -1 | cut: punctuation | 1997 |  |

Rejected STEP 3 tries:
- '9:00 and 15:00' -> '9:00, 15:00': +0, not kept
- 'daily 9:00 and 18:00' -> 'daily 9:00, 18:00': +0, not kept
- 'Dec 19' -> '12/19': +1, not kept
- 'Dec 15 17:00' -> '12/15 17:00': +1, not kept
- '(Mar 9–15)' -> '(3/9–15)': +0, not kept
- '«हरी छत चुनने के लिए धन्यवाद।».' -> '«हरी छत चुनने के लिए धन्यवाद।»': +0, not kept
- 'Subsidized: old fridges' -> 'Subsidy: old fridges': +0, not kept
- 'staff don't accept at front desk.' -> 'staff don't accept them at front desk.': +1, not kept
- 'on customer complaints. Repair' -> 'on client complaints. Repair': +0, not kept
- 'Fridays 16:00: send Dana week's bookings + cancellations summary.' -> 'Fridays 16:00: send Dana summary of week's bookings + cancellations.': +1, not kept
- 'first come first served;' -> 'first come, first served;': +1, not kept

(§4 R6 rows +5/+8, R29 rows and R34/R25 rows that write a Hindi-section name write it in Devanagari inside the same edit; the Devanagari name cost on those rows is counted under that R-item, not under Keep-names.)

## STEP 2 — lines checked and left unchanged (rule-bearing terse sentences that passed every R-item)
- §1: 33 terse sentences checked, 12 unchanged: Email asst; Check … daily, never between (R16 not applied: "never between" after "Check" cannot be acted on differently from "do not open it between"); Owner; Rosa = head RO; Liam: RO, not head; Never cc landlord; Groups >10; Monthly lane schedule (recipient present, may present); Short session definition (R17 ok); Range closed for high wind (R26 pair already imperative); Never confirm Monday … even then never (R16 ok); Reply ≤24h; complaints ≤48h (imperative "Reply" governs both; R35 not needed).
- §2: 15 checked, 1 unchanged (Subsidized fridges / pre-2015 washing machines; R1 qualifier already on its own item).
- §3: 30 checked, 12 unchanged: Email asst; Owner; Lucía; Raúl/Andrés roles; Never cc accountant; Client's own company → that company (R3/R19 ok); New clients: may offer free water bottle (has "may"); Cyclists >70 (exclusive, correct); We cancel: charge nothing, offer 10% (R26 ok); Never confirm Sunday … even then not during (prohibitive, R16 ok); Mondays 10:00 report (R15 ok); Reply ≤24h.
- §4: 29 checked, 5 unchanged: Check … never between; >50 pots / ≥20 pots (descriptive in original); herbs (R12 "etc." kept); Never book spraying on Sunday … even then never (R16 ok); Reply ≤24h; complaints ≤48h.

## STEP 3 — ROUND 58 budget changes (applied first) and cuts
- R13 "(unnamed)" NOT added: §1 "more group lessons that week need approval" is a separate line from Dana's lane-booking line (no shared clause; terse does not name Dana next to it) → kept as terse wrote it. Measured: with "(unnamed)" 21 vs 18 → **saving 3**. No other "needs approval" line in §2-§4.
- R31 "at all" NOT written: §1 "Juniors ≥12 or any with Level 2 safety card" (14; "any junior at all with" form = 17 → saving 3); §2 "or any resident unable to carry…" (13; "any resident at all" = 15 → saving 2). **Total saving 5**, both lines logged at 0 cost for R31.
- Kept STEP 3 cuts (−21 total): English gloss after the Hindi set sentence −10; "refund it in full" → "refund in full" ×2 −2 (imperative verb kept, R26); "≥5 days before party" → "≥5 days ahead" −1; "that have fully paid" → "that fully paid" −1; reorder couriers line −1 ("must" kept, R32); "Each household" → "Household" −1 (apply verb kept); "≥48h before start" → "≥48h ahead" −1; "passed on" → "forwarded" −1; "each of those visits" → "each such visit" −1; "Bldg 2, 1F" → "Bldg 2 1F" −1; "9:00 and 15:00, Mon–Sat" → "9:00, 15:00 Mon–Sat" −1.
- Tried and rejected (0 or + tokens): dates as M/D (Dec 19 → 12/19 +1, Dec 15 → 12/15 +1, Mar 9–15 → 3/9–15 0); "and" → "," on 9:00/18:00 (0); "Subsidized" → "Subsidy" (0); "customer" → "client" (0); summary reorder (+1); "»." → "»" (0); "may tell couriers: north gate only" (not tried in final: drops R21 "to use" form). R4 article trial forms (+2 each, see (ad)).

## STEP 4 — post-encode diff (original -> payload; fixed or kept)
Articles: rule-bearing "the" kept on the three gate/parking/service-lift code permissions (R5: "the car-park gate code 4417", "the studio parking code 2290", "the roof service-lift code 7031" — fixed); other articles dropped as in terse (no rule effect). Possessors: "junior member's own parent" kept; "Client's own company" kept; "sus dueños" -> "their owners" (fixed); "contract-holder's own" -> "contract holder personally" (fixed, R25). Topic prepositions: "questions about draw weights for children" -> "Questions about children's draw weights" (fixed); "consulta relativa a bicicletas eléctricas" -> "Inquiries about e-bikes" (fixed); "preguntas sobre lesiones o dolor" -> "Questions about injury/pain" (fixed); "कीटनाशक के बारे में स्वास्थ्य संबंधी सवाल" -> "Health questions about pesticide" (fixed). Completeness qualifiers: "refund it in full" -> "refund in full" (fixed from "full refund", §1, §3); "全额付清" -> "fully paid" (kept); "only" kept everywhere (head RO, lesson refund, north gate, deposit, warranty, advance, contract, notice board, Harish waiver, couriers' green box); "all visits" kept; "always 60 min" kept. Reflexives: "range itself" (fixed), "studio itself" (fixed), "हरी छत itself" (fixed), "keep everyone off shooting line themselves" (fixed), "keep cyclist lying down, not moving, themselves" (fixed), "shut roof main valve themselves" (kept), "call … yourself" ×3 (kept), "don't answer yourself" ×3 (fixed), "forward to विक्रम yourself" (kept), "householder must come in person" (fixed), "contract holder personally requests" (fixed). Modals: may/must/never/should: per checks below. Actors: Customer/Client cancels (fixed ×2), who-asks lines (fixed ×3), never-lists each with own subject (fixed ×5), couriers must (fixed ×2).

### ROUND 53 items
- R3 "may apply" actors: §2 "Household may apply for ≤3 units" (fixed); "Seniors ≥70 living alone, or any resident … may book free home pickup" (fixed); "All residents, any age, may join drop-off" (fixed); "Only households that fully paid … may get subsidy" (fixed).
- R4 "any" on prohibition objects: "Never give any storage locker code" (kept), "Never give any van code" (kept; original "ningún código de cualquier furgoneta"), "Never give any storeroom code" (kept); "Never cc …" ×3 (named persons, kept).
- R6 never-list subjects: "Dana must never sign a letter as owner" (+4), "Liam must never approve refunds; Liam must never sign anything as head RO" (+6), "Tomás must never sign a quote as owner" (+4), "सुनीता must never sign a contract as owner" (+5), "दीपक must never approve discounts; दीपक must never sign anything as head gardener" (+8) — all fixed.
- R8 completeness qualifiers: see list above; "refund in full" ×2 fixed; "fully paid" kept.
- R9 reflexive position: "keep everyone off shooting line themselves" (+1), "keep cyclist lying down, not moving, themselves" (+2), "shut roof main valve themselves" (kept) — reflexive attached to the customer's verb inside the tell list.

### ROUND 54 checks (a)-(h)
- (a) R18: "forward → Rosa", "forward → Tomás", "forward → हरीश", "Inquiries about e-bikes → Raúl", "all else → Marta", "forward to विक्रम yourself" — no "refer to"/"send them to". "don't tell client to write him" kept (genuine different rule).
- (b) R19: parent attendance record -> "may send that parent the member's attendance record" (fixed +2); Oakridge Bowmen secretary (kept); club calendar -> "may send club month's visit calendar" (fixed +1); company invoice "to that company" (kept); building manager -> "may send building manager monthly maintenance schedule" (fixed +2); gate/parking/lift codes "may give booked customers/clients the …" (fixed).
- (c) R20: "May give first-time visitors one free practice end" (fixed −1); "New clients: may offer free water bottle" (kept, has "may"); "May give new clients one free compost bag" (fixed −1); codes ×3 "may give" (fixed +1 each). No "X: item" permission label without "may" remains.
- (d) R14: §1 Saturday limit names "lane bookings" and excludes group lessons; §1 lane bookings ≤6/day and group lessons ≤3/week each name their type; §3 home ≤4/day vs studio ≤8/day named; §4 monsoon ≤6 "residential rooftop visits", commercial excluded — all kept/pass.
- (e) R21 tell lists: §1 "tell customer first-aider coming, they must keep everyone off shooting line themselves" — one "tell", no period; §3 "tell client help coming, they must keep cyclist lying down, not moving, themselves"; §4 "tell client technician en route, they must shut roof main valve themselves" — pass.
- (f) R7 count limits as ≤N: ≤6/day, ≤8 lane bookings, ≤3/week, ≤4/day, ≤8/day, ≤6 visits/day, "may move/change it ≤1×" ×3, "may apply for ≤3 units" (fixed), "≤¥300/unit" (fixed from "max") — pass.
- (g) R11 "not mandatory": no explicit "not mandatory / optional" in any original; "should:" on §1 backup date (fixed +2) and §3 alternate date (fixed +2) — "ID number not needed" kept (不需要填写).
- (h) R22: "east-gate plaza" -> "east gate plaza" (−1), "east-gate notice board" -> "east gate notice board" (−1); remaining hyphens are the original's own or object compounds (rooftop-garden and service-lift and अनुबंध-धारक are hyphenated in the original; "contract holder" written without hyphen).

### ROUND 55 checks (i)-(m)
- (i) R23 per section, original permission verbs vs payload "may": §1 original 15 (may close, may reopen, may sign, may confirm ×2 (≤6, ≤3), may confirm (Saturday), may send (quotes), may shoot, may move, may send record, may send schedule, may be given, may give code, may tell couriers, may still tell customer) — payload "may" on each (15); §2 original 7 (也可以交回, 还可抵扣, 可…领取申请表, 最多可申请, 才可领取, 均可参加, 可以…预约) — payload 7 "may"; §3 original 11 (nunca puede firmar → never-line; puede confirmar ×2, puede aprobar, puede cambiarla, puede enviársela, puede enviar, se les puede ofrecer, puede dar, puede confirmarlas, puede decirle, puede hacer, puede enviarlos) — payload "may" on each; §4 original 10 (कर सकते हैं: sign receipts, approve ≤₹5000, send ≤₹8000, confirm ≤6, change visit, send schedule, दिया जा सकता है, दे सकते हैं code, बता सकते हैं, माफ़ कर सकते/सकती ×2) — payload "may" on each. Mismatches found and fixed: 21 R23 rows (+22).
- (j) R24: §1 "Customer cancels lane booking ≥48h ahead" (object kept); "Customer wants lane booking moved" (object kept); §3 "Client cancels studio fitting ≥48h ahead" (kept); §4 "Client cancels <24h before visit" (kept).
- (k) R25: "don't answer yourself; forward → Rosa / Tomás / हरीश" on one line each (fixed +1, +1, +2); proxy-excluding "personally": "Cancel annual contract only if contract holder personally requests in writing" (fixed 0).
- (l) R26 pairs: "charge nothing, offer free short session" (kept), "charge nothing, offer 10% off next appointment" (kept).
- (m) R7 apply verb: "Household may apply for ≤3 units" (fixed +1, then −1 cut on determiner).

### ROUND 56 checks (n)-(r)
- (n) R28: "Every booking confirmation must end:" (+1), "Every invoice must begin:" (+1), "Every quote must begin «…»" (+1), "every confirmation email must end «…»" (+1), "Every quotation email must end: «हरी छत चुनने के लिए धन्यवाद।»" (+1).
- (o) R29 over-limit clauses with item named: "for more lane bookings that day, ask Dana" -> "more lane bookings that day → ask Dana" (+2); "any further group lesson that week needs approval" -> "more group lessons that week need approval" (+2); "bow-fitting quotes over $120 need Dana" (kept, item named); "más ajustes a domicilio ese día" -> "more home fittings that day → ask Lucía" (+2); "por encima de esa cifra" -> "more studio fittings need Andrés" (+2); "presupuestos de piezas de más de 150 €" -> "parts quotes >€150: Lucía approves" (+2); "ruedas a medida de más de 150 €" -> "custom wheel quotes >€150" (kept); "₹5000 से अधिक के मरम्मत अनुमान" -> "repair estimates >₹5000 → ask सुनीता" (+3 incl. name); "₹8000 से अधिक के पौधारोपण अनुमान" -> "planting estimates >₹8000: विक्रम approves" (+2 incl. name); "a second move/change" -> "second $15 / €12 / ₹150" (item is the R33 line's own subject, single item).
- (p) R30: "lo único que puede hacer usted mismo es enviar el formulario de garantía" -> "Warranty claims: may only send warranty form yourself, when client attaches invoice" — terse line 20 o200k ("only thing you do yourself is send warranty form when client attaches invoice;"), R30 form 18 → kept (−2).
- (q) R31: "any range officer may reopen" -> "any RO may reopen" (kept); "any junior who holds a Level 2 safety card" -> "or any with Level 2 safety card" (0 cost; "at all" form not written, 17 vs 14); 因伤病无法搬运的任何居民 -> "any resident unable to carry due to injury/illness" (0; "at all" 15 vs 13); 本小区居民不限年龄 -> "All residents, any age" (kept).
- (r) per-R-item table below.

### ROUND 57 checks (s)-(w)
- (s) never-line verb restorations still present after STEP 5: Dana / Liam ×2 / Tomás / सुनीता / दीपक ×2 "must never <verb> <object>" — all present (STEP 5 undid nothing). Existing "even then never/not" chains (Monday/competition week; Sunday/local tour week; Sunday/exam week) unchanged and prohibitive.
- (t) R32: "Couriers must leave arrow shipments in locked cage behind pro shop" (+4 then −1 reorder cut); "Seed/compost couriers must leave packages only in green box …" (0); "their owners must collect" (§3, +1 for possessor; "must" was already in terse). §2 "householder must come in person" (counted under R25).
- (u) R21 single tell: "May tell couriers to use north gate only" (+3); "don't tell client to write him" (kept).
- (v) R26 single consequences: "refund in full" (§1 lane booking, §3 studio fitting), "charge 25% cancellation fee on ₹1200 visit fee" (+1).
- (w) R3 qualifier noun: §2 heading/eligible group "幸福里 complex" residents — eligibility lines say "All residents", "any resident", "Other residents" (the original says 本小区居民/住户 without a qualifier noun beyond the complex; kept); R25 in person: "Collection: householder must come in person with ID, sign" (+2).

### ROUND 58 checks (x)-(ad) with measured o200k cost
- (x) R33: §1 "Customer wants lane booking moved: may move it ≤1×, free; second $15." (+8; terse 11 → 19); §3 "Client wants date changed: may change it ≤1×, free; second €12." (+8; 10 → 18); §4 "Client wants visit date changed: may change it ≤1×, free; second ₹150." (+8; 11 → 19). Also who-asks lines already in R33 shape: "Junior member's own parent asks: may send …", "Client's own company requests …", "Cycling club requests: may send …", "Building manager requests: may send …" (0).
- (y) R33b: "Someone writes person hurt by arrow, still on site:" (+2); "Someone writes cyclist fell off trainer, still in studio:" (+1); "Someone writes roof water tank leaking into flat below:" (+2).
- (z) R34: "Refund lesson fee only if range itself cancels." (+1); "Refund €30 deposit only if studio itself cancels." (+1); "Refund ₹500 advance only if हरी छत itself cancels visit." (+3 incl. Devanagari name); "Cancel annual contract only if contract holder personally requests in writing" (0, logged under R25).
- (aa) R35: "Party booking changes must be ≥5 days ahead" (+2, −1 cut); "Other residents, appliances >60 kg: must book pickup 3 days ahead" (+1); "Pesticide-spray date changes must be ≥5 days ahead" (+2). "complaints must be answered within 48 hours" (§1) kept as imperative "Reply … complaints ≤48h" (0; imperative duty, not a bare condition).
- (ab) R36: 12月1日起 — (a) "from Dec 1 (12月1日起)" = 10 o200k, (b) "from Dec 1 on" = 5 → (b) kept (+1 vs terse "from Dec 1"). No other inclusive start date in §3/§4 originals ("antes del 1 de febrero" is a before-boundary, kept as "before Feb 1").
- (ac) R25 requester: "Cancel annual contract only if contract holder personally requests in writing; family or neighbor can't request it for them." (terse 12 → 12, 0).
- (ad) R4 article trial: "Never give any storage locker code" 7 vs "Never give a code for any storage locker" 9 (+2); "Never give any van code" 6 vs "Never give a code for any van" 8 (+2); "Never give any storeroom code" 8 vs "Never give a code for any storeroom" 10 (+2) — all >1, NOT kept (log only).
- ROUND 58 budget changes: R13 "(unnamed)" not added −3; R31 "at all" not written −5.

## Per-R-item token cost table (sum of TOKEN LOG rows; o200k)
| R-item | rows | Δ |
|---|---|---|
| R1 | 0 | 0 |
| R2 | 0 | 0 |
| R3 | 3 | +5 |
| R4 | 0 | 0 (trial not kept) |
| R5 | 0 | 0 (inside R20 rows) |
| R6 | 5 | +27 |
| R7 | 4 | −3 |
| R7+R31 | 1 | 0 |
| R8 | 0 | 0 (inside R26 rows) |
| R9 | 2 | +3 |
| R10 | 4 | +4 |
| R11 | 3 | +5 |
| R12 | 0 | 0 |
| R13 | 0 | 0 ("(unnamed)" not added, −3 vs r57 practice) |
| R14 | 0 | 0 |
| R15 | 0 | 0 |
| R16 | 0 | 0 |
| R17 | 0 | 0 |
| R18 | 0 | 0 (inside R25/R10 rows) |
| R19 | 3 | +5 |
| R20 | 5 | +1 |
| R21 | 1 | +3 |
| R22 | 2 | −2 |
| R23 | 21 | +22 |
| R24 | 0 | 0 |
| R25 | 5 | +6 |
| R26 | 3 | +5 |
| R27 | — | budget rule |
| R28 | 5 | +5 |
| R29 | 7 | +15 |
| R30 | 0 | 0 (inside R23 row, −2) |
| R31 | 0 | 0 ("at all" not written, −5) |
| R32 | 2 | +4 |
| R33 | 3 | +24 |
| R33b | 3 | +5 |
| R34 | 3 | +5 |
| R35 | 3 | +5 |
| R36 | 1 | +1 |
| Keep-names | 12 | +5 |
| **STEP 2 total** | 101 | **+150** |
| **STEP 3 kept cuts** | 11 | **−21** |
| **Net vs terse** | | **+129** |

## Threshold and count-limit inventory (original wording -> payload form)
- §1: up to 6 per day -> ≤6/day; up to 3 per week -> ≤3/week; up to 8 (Saturday) -> ≤8; up to $120 -> ≤$120; over $120 -> >$120; more than 10 people -> >10; aged 12 or older -> ≥12; once -> ≤1×; at least 48 hours before -> ≥48h ahead; at least 5 days before -> must be ≥5 days ahead; within 24 / 48 hours -> ≤24h / ≤48h; March 9 to March 15 -> Mar 9–15.
- §2: 9:00至16:00 -> 9:00–16:00; 2015年以前 -> before 2015; 最多抵扣300元 -> ≤¥300/unit; 12月1日起 -> from Dec 1 on (R36); 截止12月15日17:00 -> deadline Dec 15 17:00; 每户最多可申请3台 -> may apply for ≤3 units; 70岁以上（含70岁）-> ≥70; 超过60公斤 -> >60 kg; 提前3天 -> 3 days ahead (kept words, must); 不足20户 -> <20 households; 8:30至17:30 -> 8:30–17:30.
- §3: hasta 4 por día -> ≤4/day; hasta 8 por día -> ≤8/day; superiores al 10 % -> >10%; una vez -> ≤1×; mayores de 70 años -> >70; antes del 1 de febrero -> before Feb 1; al menos 48 horas -> ≥48h ahead; del 4 al 10 de mayo -> May 4–10; 24 horas -> ≤24h; hasta 150 € -> ≤€150; más de 150 € -> >€150 ×2.
- §4: ₹5000 तक -> ≤₹5000; ₹5000 से अधिक -> >₹5000; ₹8000 तक / से अधिक -> ≤₹8000 / >₹8000; 6 विज़िट तक -> ≤6 visits/day; 50 से अधिक -> >50; कम से कम 20 -> ≥20; एक बार -> ≤1×; कम से कम 5 दिन पहले -> must be ≥5 days ahead; 24 घंटे से कम -> <24h; 2 मार्च से 8 मार्च -> Mar 2–8; 24/48 घंटे के भीतर -> ≤24h/≤48h; जुलाई से सितंबर -> Jul–Sep.

## tok.py output (STEP 5)
```
originals.txt {'o200k_base': [3104, 0.0], 'cl100k_base': [5416, 0.0]} {'1': 767, '2': 456, '3': 847, '4': 1034}
payload_mnc29x.txt {'o200k_base': [1997, 35.7], 'cl100k_base': [2163, 60.1]} {'1': 566, '2': 340, '3': 521, '4': 570}
baselines/a_terse.txt {'o200k_base': [1868, 39.8], 'cl100k_base': [1960, 63.8]} {'1': 517, '2': 336, '3': 482, '4': 533}
```

## Per-section payload vs terse (o200k)
| § | terse | payload | Δ |
|---|---|---|---|
| 1 | 517 | 566 | +49 |
| 2 | 336 | 340 | +4 |
| 3 | 482 | 521 | +39 |
| 4 | 533 | 570 | +37 |
| total | 1868 | 1997 | +129 (target 1899: overrun +98) |

## Uncertain points
- Keep-names: I applied the RULES "Keep: names as in the original" (幸福里, 刘建华, Hindi-section names and "हरी छत" in Devanagari) as a required edit (+5 net on Keep-names rows, more inside R6/R29/R34 rows); the terse baseline used Latin transliterations. If the preparer meant this only as a STEP 3 option, those rows are removable.
- §2 is a residents' notice, not an assistant prompt; R23 was applied to every 可/可以 there (7 lines).
- "never between" (§1, §4) left unchanged (no R-item failure judged); a stricter R16 reading would add "open it" (+2 each).
