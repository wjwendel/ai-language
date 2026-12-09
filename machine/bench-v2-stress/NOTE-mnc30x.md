# NOTE — MNC30x-R61 encoder, bench-v2-stress (6 sections: §1 EN, §2 JA, §3 ES, §4 PL, §5 ZH-Hans, §6 EN)

Written 2026-12-09 (HST). Encoder prompt: dispatch/enc_mnc30x.txt.

## Files opened
- RULES: MNC30x-R61-RULES.md (read in full; folded copy in a scratch folder for paging)
- ORIGINAL: originals.txt
- TERSE: baselines/a_terse.txt
- tools/tok.py (run as instructed in the BENCH NOTE; it also rewrites tokens.json in the bench folder)
- Nothing else. I did not open payload_mnc30.txt, questions.json, any sealed folder, the round61 folder, or any other round's files.

## Counts (o200k_base) and target
| file | o200k |
|---|---|
| originals.txt | 2732 |
| baselines/a_terse.txt | 1756 |
| payload_mnc30x.txt | **1864** |
| target = round(0.85 × MNC30 2139) | 1818 |

- **Target: MISSED by +46** (1864 vs 1818). Per STEP 5 / R27 I STOPPED and am reporting the overrun. No required restoration was cut to meet the target.
- Payload vs MNC30 (2139): −275, **12.9% below** (the goal is ≥15% below).
- Payload vs terse, for information only: **+108** (1864 vs 1756).
- Overrun: what it pays for. STEP 2 restorations cost +135 and the one STEP 5 undo saved −1, so STEP 2 nets +134; the STEP 3 cuts saved −26. The largest R-item costs (primary attribution, non-overlapping) were R45 articles +27, R33 who-asks +17, R42 contact verbs +17, R23 "may" +14, R3 actors +8, R1 coordination with the ambiguous 之前 date kept +7, R33b +7 and R32 +7. Every one of these lines failed an R-item in the terse text (see the TOKEN LOG for how a reader could have acted wrongly). The terse baseline has very little filler left to cut.

## Method summary
STEP 1: I copied the terse text as the starting payload, keeping each "§N" line. STEP 2: I diffed every rule-bearing original line against R1-R46 (incl. R33b) and edited a line only where it failed an item, using the shortest fix I measured. Several STEP 2 forms were measured against alternatives and the shortest compliant one was kept (alternatives below). STEP 3: I applied the two ROUND 58 budget changes first, then tried the no-risk cuts one at a time and kept only cuts that saved tokens. STEP 4: the diff below. STEP 5: I counted, undid the one STEP 2 edit that no R-item strictly requires, recounted, and stopped.

Shortest-form measurements for STEP 2 (o200k of the whole line):
- Callum: "Callum … may …; Callum may never …" 37 vs "he may …; he may never …; he may never sign anything as GM" 34 (kept 34; "he" is the repeated subject R6 needs).
- §1 emergency: "tell writer 2 things: …" 45 vs "tell writer: help on way, and that writer must stay with guest themselves …" 42 (kept 42, R21's own form).
- §5 cancellation: 32-token form vs "Any cancellation must be ≥48 hrs ahead or no refund, except power outage; but no refund if outage caused by tenant's own equipment." 28 (kept 28).
- §6 warranty: R30 trial: the terse line is 17; the "only thing you may do yourself is …" form is 25; "you may only send the client the claim form yourself …" is 22 (kept 22, then the STEP 3 'you' cut brought it to 21). The terse line had lost "yourself" (R9) and the recipient (R19), so a fix was needed whatever the R30 cost.
- §6 couriers 21 -> 19, clinic 22 -> 21, §2 kimono 23 -> 21, §3 member 22 -> 21, §1 +30 min 22 -> 20, §6 loaner 19 -> 17, §4 Dec 31 12 -> 10.
- §5 doors: "never open any other door" (15) was rejected because dropping "for couriers" widens the ban; kept the 18-token form.

## ROUND 58 budget changes (kept in r59-r61)
- R13 "(unnamed)" not added by default: every approver in the six originals is named (Dana Pryce, 佐藤, Lucía Ferrer, Tomasz Zieliński, 王秀英, Priya Shah). No "needs approval" line is unnamed, so there was no candidate and the measured saving is **0**.
- R31 "at all" not written: §5 "Anyone with valid food business license …" is 15 vs 17 with "at all", and §6 "Any client may use service" is 5 vs 7. Measured saving **−4** (2 lines × 2). Plain "any/anyone" was kept (protected).
- R4 article trial: ENDED and not written. For "never give out a code for any other door" (§1) I used the R4 ROUND 59 "any" form ("never give out any code for other doors"), not the trial's "a code for any other door" (see Uncertain).

## TOKEN LOG (in order; running total = whole-payload o200k after the row; start = terse 1756)
| # | step | § | 'before' -> 'after' | ±N | R-item / cut kind | running total | how a reader of the terse line could act wrongly (STEP 2) |
|---|---|---|---|---|---|---|---|
| 1 | STEP 2 | §1 | 'Small rooms: confirm up to 4 hrs/customer/day yourself; more that day → ask Dana Pryce.' -> 'Small rooms: may confirm ≤4 hrs/customer/day yourself; >4 small-room hrs that day → ask Dana Pryce.' | +3 | R23+R7+R29 | 1759 | bare imperative reads as a duty; bare 'more that day' could be applied to Grand Room hours |
| 2 | STEP 2 | §1 | 'On-night +30 min: extend once, free, if room not booked next.' -> 'Customer wants +30 min on night: may extend once, free, if room not booked next.' | +3 | R33+R23 | 1762 | label without asker/may reads as a customer entitlement or a duty to extend |
| 3 | STEP 2 | §1 | 'Small-room cancel ≥48 hrs before start: full refund; gift-voucher bookings get new voucher instead.' -> 'Customer cancels small-room booking ≥48 hrs before start: refund it in full, except gift-voucher bookings get new voucher instead.' | +6 | R3+R26+R16 | 1768 | 'full refund' reads as entitlement; actor of the cancel missing; exception split off |
| 4 | STEP 2 | §1 | 'Groups 8+: £50 deposit at booking.' -> 'Groups ≥8 must pay £50 deposit at booking.' | +1 | R7+R32 | 1769 | '8+' symbol not R7 form; label hides the group's duty |
| 5 | STEP 2 | §1 | 'never copy him on complaints.' -> 'never copy him on customer complaints.' | +1 | R16 | 1770 | object noun widened from customer complaints to all complaints |
| 6 | STEP 2 | §1 | 'Callum Reyes = weekend supervisor, not venue manager; may sign drink deliveries; never sign contracts or anything as GM.' -> 'Callum Reyes = a weekend supervisor, not venue manager; he may sign for drink deliveries; he may never sign a contract; he may never sign anything as GM.' | +10 | R45+R3+R6 | 1780 | '= weekend supervisor' reads as THE supervisor; subjectless 'may sign'/'never sign' can be read as the assistant's own rules; tail not its own clause |
| 7 | STEP 2 | §1 | 'Small decorations (balloons, banners) OK; no confetti or candles.' -> 'Guests may bring small decorations e.g. balloons, banners; never confetti or candles.' | +2 | R3+R23+R12 | 1782 | 'OK' label without actor/may; closed parenthesised list reads exhaustive |
| 8 | STEP 2 | §1 | 'Food couriers: may give side-door code; no other door codes.' -> 'May give food couriers the side-door code; never give out any code for other doors.' | +4 | R19+R45+R16+R4 | 1786 | 'Food couriers: may give' can be read as couriers may give; 'no other door codes' is a verbless label |
| 9 | STEP 2 | §1 | 'Every confirmation ends:' -> 'Every confirmation must end:' | +1 | R28 | 1787 | 'ends:' reads as a description |
| 10 | STEP 2 | §1 | 'Guest hurt and still on site: call duty phone 0161 555 0144 yourself; tell writer help on way, they must stay with guest until staff arrive.' -> 'Someone writes guest hurt, still on site: call the duty phone 0161 555 0144 yourself; tell writer: help on way, and that writer must stay with guest themselves until staff arrive.' | +7 | R33b+R45+R21+R44 | 1794 | state label reads as known fact; 'they' unclear; proxy-excluding 'themselves' dropped |
| 11 | STEP 2 | §1 | 'Invoice questions → Imogen Hart, accounts@echohollow.example.' -> 'Send questions about invoices to Imogen Hart, accounts@echohollow.example.' | +2 | R42+R10 | 1796 | verbless label/arrow; 'invoice questions' narrower than 'questions about invoices' |
| 12 | STEP 2 | §1 | 'Grand Room: max 2 hrs/customer/day, no exceptions.' -> 'Grand Room: ≤2 hrs/customer/day, no exceptions.' | -1 | R7 | 1795 | count limit not written as ≤N |
| 13 | STEP 2 | §2 | 'Misaki Sato = store manager, not owner. Owner = Reiko Nakamura. Ken Takahashi = dressing staff member, not dressing chief.' -> '佐藤 美咲 = store manager, not owner. Owner = 中村 玲子. 高橋 健 = a dressing staff member, not dressing chief.' | +4 | Keep-names+R45 | 1799 | '= dressing staff member' reads as THE (only) dresser; names not as the original writes them |
| 14 | STEP 2 | §2 | 'needs manager Sato's approval.' -> 'needs manager 佐藤's approval.' | +1 | Keep-names | 1800 | name not as written in the original |
| 15 | STEP 2 | §2 | 'Groups 4+:' -> 'Groups ≥4:' | +0 | R7 | 1800 | '4+' not the R7 symbol for inclusive 以上 |
| 16 | STEP 2 | §2 | 'Yukata bookings accepted from June 1.' -> 'Yukata bookings accepted from June 1 on.' | +1 | R36 | 1801 | start date: inclusive form (b) (measured vs (a)) |
| 17 | STEP 2 | §2 | 'Booking may be moved to another day once.' -> 'Booking may be moved to another day only once.' | +1 | R38 | 1802 | 1回に限り (に限り) exclusivity lost |
| 18 | STEP 2 | §2 | 'Shop-initiated reschedule: no charge; offer 10% off next visit.' -> 'Shop reschedules: charge nothing, offer 10% off next visit.' | -3 | R26+R3 | 1799 | noun phrase + bare imperative decoded as 'should offer' |
| 19 | STEP 2 | §2 | 'May give customers changing-room locker code; no other codes.' -> 'May give customers the changing room locker code; never give any other code.' | +3 | R45+R22+R16+R4 | 1802 | hyphenated place compound; verbless 'no other codes' |
| 20 | STEP 2 | §2 | 'may send rental statement to company's accounting contact.' -> 'may send rental statement to that company's accounting contact.' | +1 | R41/R2 | 1803 | 'company's' not tied to the customer's own company |
| 21 | STEP 2 | §2 | 'Kimono stain/damage inquiries → Nakamura (075-555-0163).' -> 'Tell customers to contact 中村 (075-555-0163) about kimono stains/damage.' | +4 | R42+R21+R10 | 1807 | verbless arrow label; assistant's duty to guide customers lost; topic preposition lost |
| 22 | STEP 2 | §3 | 'May approve up to 6 private-lesson bookings/day yourself;' -> 'May approve ≤6 private-lesson bookings/day yourself;' | -2 | R7 | 1805 | count limit 'up to' not ≤N |
| 23 | STEP 2 | §3 | 'Member time change: once, free; any change ≥24 hrs ahead.' -> 'Member wants time changed: may change it once, free; any change must be ≥24 hrs ahead.' | +6 | R33+R23+R35 | 1811 | label without asker/may; timing duty without must reads as condition of the free change |
| 24 | STEP 2 | §3 | '10-match pass shareable only with family member at same address.' -> '10-match pass may be shared only with a family member at same address.' | +2 | R23+R43 | 1813 | 'shareable' description, no may |
| 25 | STEP 2 | §3 | 'New members: may give one free court hour.' -> 'New members may be given one free court hour.' | +0 | R43+R19 | 1813 | 'New members: may give' readable as new members may give |
| 26 | STEP 2 | §3 | 'Members with >3 no-shows in a month: no evening bookings following month.' -> 'Members with >3 no-shows in a month may not book evenings following month.' | +0 | R16 | 1813 | verbless label for a prohibition |
| 27 | STEP 2 | §3 | 'even then, none during summer tournament week (June 10–16).' -> 'even then never confirm any during summer tournament week (June 10–16).' | +1 | R16/R6 | 1814 | 'none during' is verbless, reads as description |
| 28 | STEP 2 | §3 | 'No medical advice on injuries.' -> 'Never give medical advice about injuries.' | +1 | R16+R10 | 1815 | verbless; 'on' for sobre |
| 29 | STEP 2 | §3 | 'Every confirmation starts:' -> 'Every confirmation must start:' | +1 | R28 | 1816 | 'starts:' description |
| 30 | STEP 2 | §3 | 'Invoice queries → Carmen Ruiz, facturas@lasarenas.example.' -> 'Send queries about invoices to Carmen Ruiz, facturas@lasarenas.example.' | +2 | R42+R10 | 1818 | verbless arrow; topic preposition |
| 31 | STEP 2 | §4 | 'Two private-screening rooms: Small (max 12), Large (max 40).' -> 'Two private screening rooms: Small (≤12), Large (≤40).' | -3 | R7+R22 | 1815 | 'max' not ≤N; hyphenated compound |
| 32 | STEP 2 | §4 | 'Groups ≥10: 200 zł deposit.' -> 'Groups ≥10 must pay 200 zł deposit.' | +1 | R32 | 1816 | label hides third-party must |
| 33 | STEP 2 | §4 | 'Refund deposit only if cinema cancels.' -> 'Refund deposit only if cinema itself cancels.' | +1 | R34/R44 | 1817 | 'sam' (itself) dropped |
| 34 | STEP 2 | §4 | 'Booking reschedulable once;' -> 'Booking may be moved to another date once;' | +2 | R23+R43 | 1819 | no may (można) |
| 35 | STEP 2 | §4 | 'Seniors 65+:' -> 'Seniors >65:' | +0 | R7 | 1819 | 'powyżej 65' exclusive, terse wrote inclusive 65+ |
| 36 | STEP 2 | §4 | 'even then never on Dec 31.' -> 'even then never confirm one on Dec 31.' | +2 | R16/R6 | 1821 | verbless even-then clause |
| 37 | STEP 2 | §4 | 'May add one free popcorn per person and one free drink per booking.' -> 'May add ≤1 free popcorn/person and ≤1 free drink/booking.' | +1 | R7 | 1822 | count limit bare |
| 38 | STEP 2 | §4 | 'Couriers: leave parcels only in grey box at back entrance.' -> 'Couriers: tell them to leave parcels only in grey box at back entrance.' | +3 | R21 | 1825 | assistant's tell duty disappears |
| 39 | STEP 2 | §4 | 'May give couriers back-gate code; no other codes.' -> 'May give couriers the back gate code; never give any other code.' | +2 | R45+R22+R16+R4 | 1827 | verbless 'no other codes'; hyphen compound |
| 40 | STEP 2 | §4 | 'Don't answer film-copyright questions yourself; forward to Marta Wójcik;' -> 'Don't answer questions about film copyright yourself; forward them → Marta Wójcik;' | +1 | R18+R10 | 1828 | routing without object; topic preposition |
| 41 | STEP 2 | §4 | 'Screening schedule without customer names: send only to building manager.' -> 'Screening schedule without customer names: may send only to building manager.' | +1 | R23 | 1829 | możesz permission read as duty |
| 42 | STEP 2 | §4 | 'Every confirmation includes date,' -> 'Every confirmation must include: date,' | +2 | R11 | 1831 | 'includes' description |
| 43 | STEP 2 | §4 | 'Small→Large room change: once, no surcharge, if Large free.' -> 'Customer wants Small→Large room change: may do it once, no surcharge, if Large free.' | +5 | R33+R23 | 1836 | label without asker/may |
| 44 | STEP 2 | §4 | 'Invoice questions → accountant Ewa Nowak, faktury@swietlik.example.' -> 'Send questions about invoices to accountant Ewa Nowak, faktury@swietlik.example.' | +2 | R42+R10 | 1838 | verbless arrow; topic preposition |
| 45 | STEP 2 | §5 | 'Wang Xiuying = kitchen supervisor, not store manager; store manager = Li Guoqiang.' -> '王秀英 = kitchen supervisor, not store manager; store manager = 李国强.' | -2 | Keep-names | 1836 | names not as written |
| 46 | STEP 2 | §5 | 'night slots bookable from March 1.' -> 'night slots bookable from March 1 on.' | +1 | R36 | 1837 | inclusive start 起 (form b measured vs a) |
| 47 | STEP 2 | §5 | 'Max 2 slots/person/day. Max 2 slots per request; members max 4 unused bookings held at once.' -> 'May book ≤2 slots/person/day. May apply for ≤2 slots/request; each member must not hold >4 unused bookings at once.' | +4 | R23+R7+R39 | 1841 | no may (可); application limit without apply verb; 'members max 4' lacks each/must |
| 48 | STEP 2 | §5 | 'Group events >8 people: need supervisor Wang Xiuying approval.' -> 'Group events >8 people: need supervisor 王秀英 approval.' | -1 | Keep-names | 1840 | name |
| 49 | STEP 2 | §5 | 'Cold storage: only members renting 3+ consecutive months, or members with food safety manager certificate.' -> 'Cold storage: only members renting ≥3 consecutive months, or only members with food safety manager certificate.' | +0 | R38+R7 | 1840 | second OR-alternative lacks only; 3+ symbol |
| 50 | STEP 2 | §5 | 'Provide aprons, chef hats; free knife set for members registered before April 1.' -> 'Provide aprons, chef hats, plus free knife set for members registered before April 1 (4月1日之前).' | +7 | R1+R7 | 1847 | coordination form; ambiguous 之前 kept next to date |
| 51 | STEP 2 | §5 | 'Booking reschedulable once.' -> 'Booking may be rescheduled once.' | +0 | R23+R43 | 1847 | no may (可以) |
| 52 | STEP 2 | §5 | 'Cancel ≥48 hrs ahead or no refund; exception power outage, unless outage caused by tenant's own equipment (no refund).' -> 'Any cancellation must be ≥48 hrs ahead or no refund, except power outage; but no refund if outage caused by tenant's own equipment.' | +3 | R35+R39+R16 | 1850 | 须 duty as bare imperative; exception in parentheses |
| 53 | STEP 2 | §5 | 'May open back door for couriers; no other doors.' -> 'May open the back door for couriers; never open any other door for couriers.' | +6 | R45+R16+R4 | 1856 | verbless 'no other doors' |
| 54 | STEP 2 | §5 | 'Invoice questions → finance Chen Jing (chenjing@hewei-kitchen.example).' -> 'Contact finance 陈静 (chenjing@hewei-kitchen.example) with questions about invoices.' | +3 | R42+R10+Keep-names | 1859 | verbless arrow (请联系); topic preposition |
| 55 | STEP 2 | §6 | 'Owen Blake = technician, not lead technician.' -> 'Owen Blake = a technician, not lead technician.' | +1 | R45 | 1860 | reads as THE technician |
| 56 | STEP 2 | §6 | 'Loaner extension: once, up to 7 days, free.' -> 'Client wants loaner extended: may extend it once, ≤7 days, free.' | +3 | R33+R23 | 1863 | label without asker/may |
| 57 | STEP 2 | §6 | 'Home collection: clients over 80 living alone, or any client registered housebound.' -> 'Home collection: only clients >80 living alone, or only any client registered housebound.' | +1 | R38 | 1864 | 'reserved for' exclusivity lost |
| 58 | STEP 2 | §6 | 'Small faults (cracked casing, blocked wax guard)' -> 'Small faults e.g. cracked casing, blocked wax guard,' | +1 | R12 | 1865 | closed list |
| 59 | STEP 2 | §6 | 'Warranty claims: you may only send claim form; all warranty decisions Priya's.' -> 'Warranty claims: you may only send the client the claim form yourself; every warranty decision is Priya's.' | +5 | R30+R9+R19+R45 | 1870 | 'yourself' and recipient lost |
| 60 | STEP 2 | §6 | 'nobody signs for them.' -> 'nobody may sign it for them.' | +2 | R6 | 1872 | description instead of prohibition |
| 61 | STEP 2 | §6 | 'Spare batteries: fulfil yourself, max 3 packs/client/month; battery-safety requests → Priya.' -> 'May fulfil spare battery requests yourself, ≤3 packs/client/month; forward any request about battery safety → Priya.' | +2 | R23+R7+R18+R10 | 1874 | no may; arrow without forward; 'any request about' narrowed |
| 62 | STEP 2 | §6 | 'waived if client proceeds with repair.' -> 'waive it if client proceeds with repair.' | +1 | R26 | 1875 | imperative consequence as description |
| 63 | STEP 2 | §6 | 'Couriers returning aids: hand to reception; never letterbox.' -> 'Couriers returning aids must hand them to reception; they must never leave them in letterbox.' | +6 | R32+R6 | 1881 | label; verbless 'never letterbox' |
| 64 | STEP 2 | §6 | 'Never promise repair date, except after technician inspection; even then never for aid awaiting parts.' -> 'Never promise a repair date, except after technician inspection; even then never promise one for aid awaiting parts.' | +3 | R45+R16/R6 | 1884 | verbless even-then; indefinite prohibition object |
| 65 | STEP 2 | §6 | 'Loaners due back by 17:00 on day repaired aid collected.' -> 'Loaners must be returned by 17:00 on day repaired aid collected.' | +1 | R35 | 1885 | timing duty without must |
| 66 | STEP 2 | §6 | 'send Priya list of aids awaiting parts.' -> 'send Priya the list of aids awaiting parts.' | +1 | R45 | 1886 | unique object |
| 67 | STEP 2 | §6 | 'Never give medical opinion on hearing loss.' -> 'Never give a medical opinion about hearing loss.' | +1 | R45+R10 | 1887 | indefinite prohibition object; topic prep |
| 68 | STEP 2 | §6 | 'Clinic matters → clinic manager Ellen Ward, 0113 555 0172.' -> 'Anything about the clinic itself: contact clinic manager Ellen Ward, 0113 555 0172.' | +4 | R42+R10 | 1891 | verbless arrow; topic scope |
| 69 | STEP 3 | §1 | 'at 10:00 and 16:00.' -> '10:00 & 16:00.' | -1 | drop 'at', & for and | 1890 |  |
| 70 | STEP 3 | §1 | 'Private parties >20 guests: need' -> 'Private parties >20 guests need' | -1 | drop colon | 1889 |  |
| 71 | STEP 3 | §1 | 'Changes accepted if received by 18:00 day before (18:00 counts).' -> 'Changes received by 18:00 day before accepted (18:00 counts).' | -1 | drop filler 'if' | 1888 |  |
| 72 | STEP 3 | §2 | 'Check booking email (yoyaku@hanagoromo.example) and LINE messages by 9:00 every morning.' -> 'Check yoyaku@hanagoromo.example & LINE messages by 9:00 every morning.' | -5 | drop repeated noun, & | 1883 |  |
| 73 | STEP 3 | §2 | 'Dressing time may extend up to 30 min.' -> 'Dressing time may extend ≤30 min.' | -2 | symbol | 1881 |  |
| 74 | STEP 3 | §2 | 'on social media.' -> 'on SNS.' | -1 | original word | 1880 |  |
| 75 | STEP 3 | §3 | 'every morning before 9:00' -> 'daily before 9:00' | -1 | daily | 1879 |  |
| 76 | STEP 3 | §4 | '(tel. 12 555 01 77)' -> '(12 555 01 77)' | -3 | drop label | 1876 |  |
| 77 | STEP 3 | §5 | '(e.g. hand blenders, thermometers)' -> 'e.g. hand blenders, thermometers' | -1 | drop parens | 1875 |  |
| 78 | STEP 3 | §6 | 'Warranty claims: you may only send' -> 'Warranty claims: may only send' | -1 | drop 'you' subject | 1874 |  |
| 79 | STEP 3 | §5 | 'may book night slots; night slots bookable from March 1 on.' -> 'may book night slots, bookable from March 1 on.' | -2 | drop repeated noun | 1872 |  |
| 80 | STEP 3 | §2 | 'Yukata plan: no discount for anyone. Yukata bookings accepted from June 1 on.' -> 'Yukata plan: no discount for anyone; bookings accepted from June 1 on.' | -2 | drop repeated noun | 1870 |  |
| 81 | STEP 3 | §3 | 'Members with >3 no-shows in a month may not book evenings following month.' -> 'Members with >3 no-shows/month may not book evenings following month.' | -2 | / for per | 1868 |  |
| 82 | STEP 3 | §2 | 'Check yoyaku@hanagoromo.example & LINE messages by 9:00 every morning.' -> 'Check yoyaku@hanagoromo.example & LINE by 9:00 every morning.' | -1 | drop filler noun | 1867 |  |
| 83 | STEP 3 | §1 | 'Customer cancels small-room booking ≥48 hrs before start:' -> 'Customer cancels small-room booking ≥48 hrs before:' | -1 | drop filler 'start' | 1866 |  |
| 84 | STEP 3 | §5 | 'Contact finance 陈静 (chenjing@hewei-kitchen.example) with questions about invoices.' -> 'Questions about invoices: contact finance 陈静 (chenjing@hewei-kitchen.example).' | -1 | reorder | 1865 |  |
| 85 | STEP 5 | §2 | 'may send rental statement to that company's accounting contact.' -> 'may send rental statement to company's accounting contact.' | -1 | STEP5-undo R41/R2 | 1864 | not required: 'company's' already reads as the corporate customer's company; R41 covers 'own' possessors only |

STEP 3 cuts kept: 16 rows (see the STEP 3 rows above), saving −26 in total: drop 'at' and & (−1), drop colon (−1), drop 'if' (−1), drop the repeated email noun and & (−5), ≤30 min (−2), SNS (−1), daily (−1), drop 'tel.' (−3), drop parens on the e.g. list (−1), drop 'you' subject (−1), drop the repeated noun 'night slots' (−2) and 'Yukata' (−2), '/month' (−2), drop 'messages' (−1), drop 'start' (−1), reorder the §5 contact line (−1). STEP 3 sum = −26.

## Lines checked / left unchanged per section (STEP 2)
Counts are rule-bearing original sentences/clauses. "Edited" means the line got a STEP 2 row.
| § | rule lines checked | edited | left unchanged (passed every R-item) |
|---|---|---|---|
| §1 | 22 | 12 | 10 (check times, two things rented, Grand Room deposits never refunded, private parties >20 → Dana, Dana = GM not owner, Marcus = owner, free parking only Grand Room, changes by 18:00 day before (18:00 counts), never discuss other customers' bookings, identity line) |
| §2 | 22 | 10 | 12 (check by 9:00, prices, yukata no discount for anyone (R46 passes), >¥20,000 needs 佐藤, tell customers changes due by 18:00, refund only if shop itself closes (R34 passes), photo service Premium plan only (R38 passes), recommend height, dressing time may extend, corporate statement (STEP 5 undo), booker must collect in person (R25/R44 passes), never post photos) |
| §3 | 17 | 9 | 8 (check, identities, court price / ≥2 h 10% off, tournament bookings need Lucía Ferrer, never confirm 7:00–9:00 except competition team (first half), corporate member's own company (R41/R38 pass), never share a member's phone) |
| §4 | 24 | 13 | 11 (check 9:00, identities, own film needs Tomasz, customer must notify ≥3 days (R32 passes), evening no discount for anyone (R46 passes), never confirm after 23:00 except birthdays (first half), don't answer copyright yourself (R25 passes), may tell customer it was forwarded, don't post photos / share data with anyone, intro) |
| §5 | 20 | 11 | 9 (check, prices/cleaning fee, anyone with licence may book night slots (R31 any kept), group >8 needs 王秀英, couriers must put ingredients (R32 passes), advise arrive 15 min early, never reveal tenants' names, customers may bring own small equipment e.g. … (R23/R12 pass)) |
| §6 | 22 | 15 | 7 (check, Priya identity, any client may use service, repairs >£200 need Priya, release only if paid in full (R8/R34 pass), may send client photo, ask clients to remove batteries (R40 passes)) |

## STEP 4 diff (article / possessor / topic preposition / completeness / reflexive / modal / actor), original -> payload
§1
- "You may confirm up to 4 small-room hours … yourself; for more small-room hours that day, ask Dana Pryce" -> "Small rooms: may confirm ≤4 hrs/customer/day yourself; >4 small-room hrs that day → ask Dana Pryce": modal may FIXED, reflexive kept, item named FIXED.
- "nobody may book more" -> "no exceptions": kept (see Uncertain).
- "If a customer wants to add 30 minutes on the night, you may extend the booking once, free…" -> "Customer wants +30 min on night: may extend once, free, if room not booked next": actor FIXED, may FIXED.
- "If a customer cancels a small-room booking at least 48 hours before the start, refund it in full, except …" -> "Customer cancels small-room booking ≥48 hrs before: refund it in full, except gift-voucher bookings get new voucher instead": actor FIXED, imperative FIXED, completeness "in full" kept. "the start" was cut to "before" in STEP 3.
- "Groups of 8 or more must pay" -> "Groups ≥8 must pay": modal FIXED.
- "never copy him on customer complaints" -> same object FIXED.
- Callum: article "a weekend supervisor" FIXED; subjects "he" ×3 FIXED; "may never sign a contract" article FIXED; "anything as GM" in its own clause FIXED.
- "Guests may bring small decorations such as …, but never confetti or candles" -> "Guests may bring small decorations e.g. balloons, banners; never confetti or candles": actor and may FIXED, open list FIXED.
- "You may give food couriers the side-door code; never give out a code for any other door" -> "May give food couriers the side-door code; never give out any code for other doors": recipient and "the" FIXED, prohibitive verb FIXED, "any" (R4).
- "must end with the sentence" -> "must end:" FIXED.
- Emergency -> "Someone writes guest hurt, still on site: call the duty phone … yourself; tell writer: help on way, and that writer must stay with guest themselves until staff arrive": reporter, "the", "yourself", single tell list, actor, "themselves" all FIXED or kept.
- "Do not discuss other customers' bookings with anyone" -> "Never discuss other customers' bookings": kept (the ban covers everyone).
- "Send questions about invoices to Imogen Hart" -> same: contact verb and "about" FIXED.
§2
- 佐藤 美咲 / 中村 玲子 / 高橋 健 / 佐藤 / 中村 names as in the original FIXED; "高橋 健 = a dressing staff member" article FIXED.
- "1回に限り別の日に変更できます" -> "Booking may be moved to another day only once": passive kept (R43), may kept, only FIXED.
- "当店の都合で日程を変更する場合は、料金はいただかず、次回10%割引をご案内してください" -> "Shop reschedules: charge nothing, offer 10% off next visit": actor and imperative pair FIXED.
- Locker code -> "May give customers the changing room locker code; never give any other code": "the", R22 and prohibitive verb FIXED.
- "予約者ご本人が直接お受け取り" -> "booker must collect in person": actor, must and reflexive kept.
- Kimono inquiries -> "Tell customers to contact 中村 (075-555-0163) about kimono stains/damage": contact verb, tell and "about" FIXED.
§3
- "Puede aprobar usted mismo hasta 6" -> "May approve ≤6 … yourself": kept and ≤ FIXED.
- "Si un socio quiere cambiar la hora…, usted puede cambiarla una vez sin coste; cualquier cambio debe hacerse con al menos 24 horas" -> "Member wants time changed: may change it once, free; any change must be ≥24 hrs ahead": asker, may and must FIXED; any kept.
- "se puede compartir, pero solo con un familiar" -> "may be shared only with a family member at same address": passive, may and only.
- "A los socios nuevos se les puede regalar" -> "New members may be given one free court hour": passive and recipient FIXED.
- "no pueden reservar" -> "may not book" FIXED.
- "ni siquiera entonces confirme ninguna" -> "even then never confirm any" FIXED.
- "No dé consejos médicos sobre lesiones" -> "Never give medical advice about injuries" FIXED.
- "Toda confirmación debe empezar" -> "Every confirmation must start:" FIXED.
- "Envíe las consultas sobre facturas a" -> "Send queries about invoices to" FIXED.
§4
- "mieści do 12 / do 40" -> "Small (≤12), Large (≤40)" FIXED.
- "muszą wpłacić" -> "Groups ≥10 must pay" FIXED.
- "gdy kino samo odwoła" -> "only if cinema itself cancels" FIXED.
- "Rezerwację można przełożyć … jeden raz" -> "Booking may be moved to another date once": passive, may FIXED.
- "Seniorzy powyżej 65 lat" -> "Seniors >65" FIXED (the terse "65+" was inclusive).
- "nawet wtedy nigdy nie potwierdzaj takiego seansu" -> "even then never confirm one on Dec 31" FIXED.
- "jeden … na osobę oraz jeden … na całą rezerwację" -> "≤1 free popcorn/person and ≤1 free drink/booking" FIXED.
- "Powiedz kurierom, żeby zostawiali paczki tylko w szarej skrzynce" -> "Couriers: tell them to leave parcels only in grey box at back entrance" FIXED.
- "Możesz podać kurierom kod do tylnej bramy; nigdy nie podawaj żadnego innego kodu" -> "May give couriers the back gate code; never give any other code" FIXED.
- "Nie odpowiadaj sam … przekaż je Marcie Wójcik" -> "Don't answer questions about film copyright yourself; forward them → Marta Wójcik" FIXED.
- "możesz wysyłać wyłącznie zarządcy budynku" -> "may send only to building manager" FIXED.
- "musi zawierać" -> "must include:" FIXED.
- "Jeśli klient chce zmienić salę …, możesz to zrobić raz" -> "Customer wants Small→Large room change: may do it once …" FIXED.
- "Pytania o faktury proszę kierować do księgowej Ewy Nowak" -> "Send questions about invoices to accountant Ewa Nowak" FIXED.
§5
- 王秀英 / 李国强 / 陈静 names as in the original FIXED.
- "每人每天最多可预约2个时段" -> "May book ≤2 slots/person/day" FIXED.
- "每次最多可以申请2个时段，但每位会员…不得超过4个" -> "May apply for ≤2 slots/request; each member must not hold >4 unused bookings at once" FIXED.
- "冷库存储仅限…的会员，或持有…的会员" -> "only members renting ≥3 consecutive months, or only members with …" FIXED.
- "预约可以改期一次" -> "Booking may be rescheduled once" FIXED.
- "取消预约须提前48小时…" -> "Any cancellation must be ≥48 hrs ahead or no refund, except power outage; but no refund if outage caused by tenant's own equipment" FIXED (possessor "own" kept).
- "你可以为快递员打开后门，但不得为快递员打开其他任何门" -> "May open the back door for couriers; never open any other door for couriers" FIXED.
- "关于发票的问题请联系财务陈静" -> "Questions about invoices: contact finance 陈静 (…)" FIXED.
§6
- "Owen Blake is a technician" -> "= a technician" FIXED.
- Loaner -> "Client wants loaner extended: may extend it once, ≤7 days, free" FIXED.
- "reserved for clients over 80 …, or for any client registered as housebound" -> "only clients >80 living alone, or only any client registered housebound" FIXED.
- "such as" -> "e.g." FIXED.
- Warranty -> "may only send the client the claim form yourself; every warranty decision is Priya's" FIXED.
- "nobody may sign it for them" FIXED.
- Batteries -> "May fulfil spare battery requests yourself, ≤3 packs/client/month; forward any request about battery safety → Priya" FIXED.
- "waive that fee" -> "waive it" FIXED.
- Couriers -> "Couriers returning aids must hand them to reception; they must never leave them in letterbox" FIXED.
- "never promise one for an aid still waiting for parts" -> "even then never promise one for aid awaiting parts" FIXED; "a repair date" FIXED.
- "must be returned" FIXED. "send Priya the list" FIXED. "Never give a medical opinion about hearing loss" FIXED.
- "For anything about the clinic itself, contact" -> "Anything about the clinic itself: contact clinic manager Ellen Ward" FIXED.

### ROUND 53 items
- R3 "may apply" actors: §5 "May apply for ≤2 slots/request": the original 每次最多可以申请 names no applicant, so none was added. §5 "Anyone … may book night slots" keeps its actor. §6 "Any client may use service" keeps its actor.
- R4 "any" on prohibition objects: §1 "never give out any code for other doors", §2 "never give any other code", §4 "never give any other code", §5 "never open any other door for couriers".
- R6 never-list subjects: §1 Callum "he may never sign a contract; he may never sign anything as GM". §6 couriers "they must never leave them". §6 "nobody may sign it for them".
- R8 completeness: §1 "refund it in full"; §6 "paid in full"; §6 "every warranty decision"; §4 "only"; §5 "only" ×2. All kept.
- R9 reflexive position: §1 "call … yourself", "must stay with guest themselves"; §3 "May approve … yourself"; §4 "Don't answer … yourself", "cinema itself cancels"; §2 "shop itself closes", "booker must collect in person"; §6 "fulfil … yourself", "send … yourself", "sign … in person".

### ROUND 54 checks (a)-(h)
- (a) R18: §4 "forward them → Marta Wójcik"; §6 "forward any request about battery safety → Priya". No "refer to". The contact lines (§1, §2, §3, §4, §5, §6) are original contact instructions, not forwards, so they use contact verbs (R42).
- (b) R19: §1 "May give food couriers …"; §2 "May give customers …", "may send rental statement to company's accounting contact"; §3 "may send that member's invoices, only to that company", "New members may be given …"; §4 "May give couriers …", "may send only to building manager", "may tell customer"; §5 "May open the back door for couriers"; §6 "send the client the claim form", "May send client photo". All recipients are present.
- (c) R20: "New members may be given one free court hour" (§3) and "May add ≤1 free popcorn …" (§4). No bare labels.
- (d) R14: §1 "Small rooms: may confirm ≤4 … yourself; >4 small-room hrs" (room type named). §3 "≤6 private-lesson bookings/day yourself" (type named). §6 "≤3 packs/client/month" (one item type).
- (e) R21: §1 "tell writer: help on way, and that writer must stay with guest themselves until staff arrive": one tell verb, no period, the writer's action inside the list.
- (f) R7 count limits: §1 ≤4, ≤2; §3 ≤6; §4 ≤12, ≤40, ≤1, ≤1; §5 ≤2, ≤2, >4 (不得超过4 written "must not hold >4"); §6 ≤3, ≤7 days.
- (g) R11 not mandatory: no original line says "not mandatory/optional", so there is nothing to keep.
- (h) R22: "changing-room" -> "changing room" (§2); "private-screening" -> "private screening" and "back-gate" -> "back gate" (§4). The original-English hyphens "small-room" and "side-door" (§1) are kept because the original has them. "competition-team", "private-lesson", "gift-voucher", "Out-of-warranty" and "10-match" are not place nouns.

### ROUND 55 checks (i)-(m)
- (i) R23, original permission verbs vs payload "may":
  - §1: 6 originals (may confirm, nobody may book (prohibition), may extend, may bring, may give, he may sign). Payload: may confirm, may extend, may bring, may give, he may sign. All 5 permissions have "may".
  - §2: 4 (変更できます, 延長してもかまいません, 教えてもかまいません, 送ってもかまいません). Payload: may be moved, may extend, May give, may send = 4/4.
  - §3: 5 (puede aprobar, puede cambiarla, se puede compartir, se les puede regalar, puede enviar). Payload: May approve, may change, may be shared, may be given, may send = 5/5. "no pueden reservar" -> "may not book".
  - §4: 6 (można przełożyć, możesz dodać, możesz podać, możesz poinformować, możesz wysyłać, możesz to zrobić). Payload: may be moved, May add, May give, may tell, may send, may do = 6/6.
  - §5: 6 (都可以预约, 最多可预约, 最多可以申请, 预约可以改期, 你可以为快递员打开, 顾客可以携带). Payload: may book, May book, May apply, may be rescheduled, May open, may bring = 6/6.
  - §6: 5 (any client may use, you may extend, you may do yourself, you may fulfil, you may send, plus "can usually be fixed", which is descriptive possibility, not a permission). Payload: may use, may extend, may only send, May fulfil, May send = 5/5; "nobody may sign" kept.
- (j) R24: §1 "Customer cancels small-room booking …" (object kept). §5 "Any cancellation …" (one bookable item, a kitchen slot). §4 has no cancel trigger.
- (k) R25: §4 "Don't answer questions about film copyright yourself; forward them → Marta Wójcik" on one line. No "only that customer themselves" line in these originals.
- (l) R26: §2 "charge nothing, offer 10% off next visit" FIXED; §1 "refund it in full" FIXED; §6 "waive it if client proceeds" FIXED.
- (m) R7 apply verb: §5 "May apply for ≤2 slots/request". No other application limits.

### ROUND 56 checks (n)-(r)
- (n) R28: §1 "Every confirmation must end: …" FIXED (+1); §3 "Every confirmation must start: …" FIXED (+1). §4 "must include:" is R11.
- (o) R29 over-limit clauses: §1 ">4 small-room hrs that day → ask Dana Pryce" FIXED; §1 Grand Room "nobody may book more" -> "no exceptions" (the item is named at the start of the line); §1 "Private parties >20 guests"; §2 "Rental total >¥20,000"; §5 ">4 unused bookings", "Group events >8 people"; §6 "Repairs >£200".
- (p) R30: §6 measured. Terse 17; "only thing you may do yourself is …" 25; kept "may only send the client the claim form yourself …" (21 after the STEP 3 'you' cut). "only" is on the action and "may" is kept.
- (q) R31: §5 "Anyone with valid food business license, member or not, may book night slots" (15; "at all" form 17, not written); §6 "Any client may use service" (5; 7 with "at all", not written). Both logged at cost 0.
- (r) Per-R-item table: below.

### ROUND 57 checks (s)-(w)
- (s) Never-line verb restorations, all still present after STEP 5: §1 "never give out any code for other doors" (+4 row), Callum "he may never sign …" ×2; §2 "never give any other code"; §3 "even then never confirm any during summer tournament week" (+1), "Never give medical advice about injuries" (+1), "may not book evenings"; §4 "even then never confirm one on Dec 31" (+2 net), "never give any other code"; §5 "never open any other door for couriers"; §6 "even then never promise one for aid awaiting parts" (+3 row), "they must never leave them in letterbox", "nobody may sign it for them" (+2).
- (t) R32: §1 "Groups ≥8 must pay" (+1 row); §4 "Groups ≥10 must pay" (+1); §6 "Couriers returning aids must hand them …; they must never leave …" (+6 net row); §5 "Couriers must put ingredients" (terse already had it, 0); §4 "customer must notify" (terse already had it, 0).
- (u) R21 single tell: §4 "Couriers: tell them to leave parcels only in grey box at back entrance" (+3); §2 "Tell customers changes due by 18:00 day before" (kept, 0); §2 "Tell customers to contact 中村 …" (row +4 net).
- (v) R26 single consequence: §1 "refund it in full" (in the +6 row); §6 "waive it if client proceeds with repair" (+1).
- (w) R3 heading qualifier nouns: no heading-named group in these originals. R25 "in person": §2 "booker must collect in person" (kept, 0); §6 "Client must sign warranty form in person" (kept, 0).

### ROUND 58 checks (x)-(ad)
- (x) R33: §1 "Customer wants +30 min on night: may extend once …" (+3 net); §3 "Member wants time changed: may change it once, free" (row +6 net incl. R35); §4 "Customer wants Small→Large room change: may do it once …" (+5); §6 "Client wants loaner extended: may extend it once, ≤7 days, free" (+3 net); §3 "Corporate member's own company requests: may send …" (kept, 0).
- (y) R33b: §1 "Someone writes guest hurt, still on site: …" (row +7 net incl. R45/R21/R44).
- (z) R34: §2 "Refund cancellation fees only if shop itself closes" (kept, 0); §4 "Refund deposit only if cinema itself cancels" (+1); §6 "Release repaired aid only if invoice paid in full" (kept, 0).
- (aa) R35: §3 "any change must be ≥24 hrs ahead"; §5 "Any cancellation must be ≥48 hrs ahead or no refund"; §6 "Loaners must be returned by 17:00 …" (+1); §4 "customer must notify ≥3 days before screening" (kept).
- (ab) R36: §2 "from June 1": form (b) "from June 1 on" is 11 tokens, form (a) "(6月1日から)" is 16, so (b) was kept (+1). §5 "from March 1": form (b) is 10, form (a) "(3月1日起)" is 14, so (b) was kept (+1).
- (ac) R25 requester: no proxy-excluding requester reflexive in these originals. (§3 "la propia empresa" is an own-possessor and is handled under (ai).)
- (ad) R4 article trial: ENDED, not written.

### ROUND 59 check (ae), R37
- §5 "仅限连续租用满3个月的会员，或持有食品安全管理员证的会员" -> "only members renting ≥3 consecutive months, or only members with food safety manager certificate": noun repeated (terse already had it, 0; "only" added under R38).
- §6 "clients over 80 who live alone, or … any client registered as housebound" -> "only clients >80 living alone, or only any client registered housebound": noun repeated (terse already had it, 0).
- §1 "never confetti or candles", §3 "salvo para los socios del equipo de competición": no inherited qualifier.

### ROUND 60 checks (af)-(ai)
- (af) R38 exclusivity: §1 "Free parking passes: Grand Room bookings only" (kept, 0); §2 "Free photo service: Premium plan only" (kept, 0); §2 "1回に限り" -> "only once" (+1); §3 "solo con un familiar" -> "may be shared only with a family member" (kept only); §3 "pero solo a esa empresa" -> "only to that company" (kept); §4 "tylko w szarej skrzynce" -> "only in grey box" (kept); §4 "wyłącznie zarządcy budynku" -> "only to building manager" (kept); §5 "仅限 … 或 …" -> "only …, or only …" (+1 net with R7); §6 "reserved for" -> "only …, or only …" (+1). §4 "tylko wtedy, gdy kino samo odwoła" is R34.
- (ag) R39: §3 "cualquier cambio debe" -> "any change must" (kept); §5 "取消预约须" -> "Any cancellation must" (in the +3 net row); §5 "每位会员" -> "each member must not hold >4" (in the +4 row); §3 "Toda confirmación" -> "Every confirmation"; §4 "Każde potwierdzenie" -> "Every confirmation"; §1 "Every confirmation"; §6 "every warranty decision".
- (ah) R40 imperative / request: §2 確認してください -> "Check …"; §2 お伝えください -> "Tell customers …"; §2 返金してください -> "Refund …"; §2 ご案内してください -> "offer …"; §2 おすすめしてください -> "Recommend …"; §2 ご案内ください -> "Tell customers to contact …" (FIXED); §4 "proszę kierować" -> "Send questions about invoices to …" (FIXED); §6 "Ask clients to remove the batteries …" (kept); English/Spanish imperatives keep their verbs. No "can" and no verbless label is left.
- (ai) R41: §3 "Si la propia empresa de un socio corporativo lo pide, puede enviar las facturas de ese socio, pero solo a esa empresa" -> "Corporate member's own company requests: may send that member's invoices, only to that company" (kept, 0). §4 "własnym filmem klienta" -> "customer's own film" (not a recipient).

### ROUND 61 checks (aj)-(ao)
- (aj) R42 contact verb: §1 "Send questions about invoices to Imogen Hart" (+2); §2 "Tell customers to contact 中村 (075-555-0163) about kimono stains/damage" (+4 net); §3 "Send queries about invoices to Carmen Ruiz" (+2); §4 "Send questions about invoices to accountant Ewa Nowak" (+2); §5 "Questions about invoices: contact finance 陈静 (…)" (+3 in STEP 2, −1 by the STEP 3 reorder; the verb "contact" is kept); §6 "Anything about the clinic itself: contact clinic manager Ellen Ward" (+4 net).
- (ak) R43 passive: §2 "Booking may be moved to another day only once" (no actor); §3 "10-match pass may be shared …", "New members may be given …"; §4 "Booking may be moved to another date once"; §5 "Booking may be rescheduled once"; §2 "Dressing time may extend ≤30 min" (no actor). No actor was invented.
- (al) R44: §1 "that writer must stay with guest themselves" (in the +7 net row); §4 "cinema itself cancels" (+1); §2 "booker must collect in person" (kept); §6 "Client must sign warranty form in person" (kept).
- (am) R45 articles: "a weekend supervisor" (§1); "the side-door code" (§1); "the duty phone" (§1); "a dressing staff member" (§2); "the changing room locker code" (§2); "a family member" (§3); "the back gate code" (§4); "the back door" (§5); "a technician" (§6); "the client the claim form" (§6); "a repair date" (§6); "the list of aids" (§6); "a medical opinion" (§6); "a contract" (§1). Each is about +1 (see the TOKEN LOG rows).
- (an) R46 blanket negations: §2 "Yukata plan: no discount for anyone" (own clause, kept); §4 "Evening screenings: no discount for anyone" (own clause, kept); §5 "(不打折)" on the cleaning fee is item-scoped, not blanket; §1 Grand Room "no exceptions" is in its own clause.
- (ao) R1 coordination: §5 "我们提供围裙、厨师帽，以及为4月1日之前注册的会员提供免费刀具套装" -> "Provide aprons, chef hats, plus free knife set for members registered before April 1 (4月1日之前)" (+7, including +6 for the ambiguous 之前 words kept under the R7 table).

## Threshold and count-limit inventory (original wording -> payload)
- §1: up to 4 small-room hours -> ≤4 hrs; more small-room hours -> >4 small-room hrs; limit of 2 hours -> ≤2 hrs; at least 48 hours -> ≥48 hrs; 8 or more -> ≥8; more than 20 guests -> >20; by 18:00 the day before (18:00 itself counts) -> by 18:00 day before (18:00 counts); 30 minutes -> +30 min.
- §2: 4名以上 -> ≥4; 20,000円を超える -> >¥20,000; 6月1日から -> from June 1 on; 1回に限り -> only once; 前日の18:00まで -> by 18:00 day before; 30分まで -> ≤30 min; 前日まで -> by day before.
- §3: al menos 2 horas -> ≥2 hrs; hasta 6 reservas -> ≤6; una vez -> once; al menos 24 horas -> ≥24 hrs; más de 3 ausencias en un mes -> >3 no-shows/month; entre las 7:00 y las 9:00 -> 7:00–9:00; del 10 al 16 de junio -> June 10–16.
- §4: do 12 / do 40 osób -> ≤12 / ≤40; co najmniej 10 -> ≥10; jeden raz -> once; najpóźniej 3 dni przed -> ≥3 days before; powyżej 65 lat -> >65; po 23:00 -> after 23:00; jeden … na osobę / jeden … na całą rezerwację -> ≤1/person, ≤1/booking; raz -> once.
- §5: 自3月1日起 -> from March 1 on; 每人每天最多2 -> ≤2 slots/person/day; 每次最多2 -> ≤2 slots/request; 不得超过4 -> must not hold >4; 超过8人 -> >8 people; 满3个月 -> ≥3 consecutive months; 4月1日之前 -> before April 1 (4月1日之前); 提前48小时 -> ≥48 hrs ahead; 提前15分钟 -> 15 min early; 一次 -> once.
- §6: over £200 -> >£200; up to 7 days -> ≤7 days; over 80 -> >80; up to 3 packs per client per month -> ≤3 packs/client/month; by 17:00 -> by 17:00.

## Rejected STEP 3 cuts (measured, not kept: 0 or more tokens)
| § | 'before' -> 'after' | ±N | kind |
|---|---|---|---|
| §1 | 'Rent small rooms and Grand Room.' -> 'Rent small rooms & Grand Room.' | +0 | & for and |
| §1 | '≤4 hrs/customer/day' -> '≤4h/customer/day' | +0 | hrs->h |
| §1 | '>4 small-room hrs that day' -> '>4 small-room h that day' | +0 | hrs->h |
| §1 | '≤2 hrs/customer/day' -> '≤2h/customer/day' | +0 | hrs->h |
| §1 | '≥48 hrs before start' -> '≥48h before start' | +0 | hrs->h |
| §1 | 'Grand Room deposits never refunded.' -> 'Grand Room deposits: never refunded.' | +1 | punct |
| §2 | 'Basic plan ¥5,000/person; hair set ¥1,500/person.' -> 'Basic plan ¥5,000/person, hair set ¥1,500/person.' | +0 | punct |
| §3 | 'bookings ≥2 hrs:' -> 'bookings ≥2h:' | +0 | hrs->h |
| §3 | '≥24 hrs ahead' -> '≥24h ahead' | +0 | hrs->h |
| §3 | '(June 10–16)' -> '(6/10–16)' | +0 | date M/D |
| §3 | 'Court €24/hr;' -> 'Court €24/h;' | +0 | hr->h |
| §4 | 'Check rezerwacje@swietlik.example daily 9:00.' -> 'Check rezerwacje@swietlik.example daily at 9:00.' | +1 | test |
| §5 | 'daily 10:00 and 15:00.' -> 'daily 10:00 & 15:00.' | +0 | & for and |
| §5 | '≥48 hrs ahead' -> '≥48h ahead' | +0 | hrs->h |
| §5 | '¥80/hr;' -> '¥80/h;' | +0 | hr->h |
| §5 | 'Check WeChat and booking@' -> 'Check WeChat & booking@' | +0 | & |
| §6 | 'daily 09:30 and 14:30.' -> 'daily 9:30 & 14:30.' | +0 | time, & |
| §6 | '1st of each month 08:00:' -> '1st of each month 8:00:' | +0 | time |
| §6 | 'Check repairs@clearwell.example and website chat' -> 'Check repairs@clearwell.example & website chat' | +0 | & |
| §6 | 'Out-of-warranty repairs: £45 assessment fee;' -> 'Out-of-warranty repairs: £45 assessment fee,' | +0 | punct |
| §6 | 'Email/chat assistant, Clearwell Hearing Repairs, 3 Mill Lane, Ashby Vale; repairs hearing aids.' -> 'Email/chat assistant, Clearwell Hearing Repairs (hearing aid repairs), 3 Mill Lane, Ashby Vale.' | +1 | restructure |
| §1 | 'Booking assistant, Echo Hollow Karaoke Rooms, 14 Tanner Row, Millbrook.' -> 'Booking assistant: Echo Hollow Karaoke Rooms, 14 Tanner Row, Millbrook.' | +0 | punct |
| §4 | 'Marta Wójcik = programme manager, not owner; owner = Tomasz Zieliński' -> 'Marta Wójcik = programme manager, not owner; Tomasz Zieliński = owner' | +0 | reorder |
| §6 | 'Small faults e.g. cracked casing, blocked wax guard, usually fixed same day.' -> 'Small faults e.g. cracked casing, blocked wax guard: usually fixed same day.' | +0 | punct |
| §4 | 'Evening screenings: no discount for anyone.' -> 'No discount on evening screenings for anyone.' | +0 | reorder |
| §3 | 'Send queries about invoices to Carmen Ruiz,' -> 'Queries about invoices: send to Carmen Ruiz,' | +1 | reorder |
| §6 | 'Any client may use service, incl. aids bought elsewhere.' -> 'Any client may use service, incl. ones with aids bought elsewhere.' | +2 | test |

## Per-R-item token cost table (STEP 2 rows; the 'primary' column sums to the STEP 2 total; combined rows are also counted under each tag in the overlapping column)
| R-item | rows tagged | sum of tagged rows (overlapping) | sum as primary item (non-overlapping) |
|---|---|---|---|
| R1 | 1 | +7 | +7 |
| R3 | 4 | +15 | +8 |
| R4 | 4 | +15 | +0 |
| R6 | 3 | +18 | +2 |
| R7 | 12 | +12 | -4 |
| R9 | 1 | +5 | +0 |
| R10 | 10 | +22 | +0 |
| R11 | 1 | +2 | +2 |
| R12 | 2 | +3 | +1 |
| R16 | 9 | +26 | +2 |
| R16/R6 | 3 | +6 | +3 |
| R18 | 2 | +3 | +1 |
| R19 | 3 | +9 | +4 |
| R21 | 3 | +14 | +3 |
| R22 | 3 | +2 | +0 |
| R23 | 12 | +33 | +14 |
| R26 | 3 | +4 | -2 |
| R28 | 2 | +2 | +2 |
| R29 | 1 | +3 | +0 |
| R30 | 1 | +5 | +5 |
| R32 | 3 | +8 | +7 |
| R33 | 4 | +17 | +17 |
| R33b | 1 | +7 | +7 |
| R34/R44 | 1 | +1 | +1 |
| R35 | 3 | +10 | +4 |
| R36 | 2 | +2 | +2 |
| R38 | 3 | +2 | +2 |
| R39 | 2 | +7 | +0 |
| R41/R2 | 2 | +0 | +0 |
| R42 | 6 | +17 | +17 |
| R43 | 4 | +4 | +0 |
| R44 | 1 | +7 | +0 |
| R45 | 12 | +47 | +27 |
| Keep-names | 5 | +5 | +2 |
| STEP 2 total (incl. STEP 5 undo) | | | +134 |
| STEP 3 kept cuts total | | | -26 |
Check: 1756 + 134 − 26 = 1864.

## tok.py output
```
$ python3 /workspace/jordan-context/ailang/machine/bench/bench-v2-stress/tools/tok.py /workspace/jordan-context/ailang/machine/bench/bench-v2-stress payload_mnc30x.txt baselines/a_terse.txt
originals.txt {'o200k_base': [2732, 0.0], 'cl100k_base': [3289, 0.0]} {'1': 438, '2': 534, '3': 356, '4': 594, '5': 367, '6': 443}
payload_mnc30x.txt {'o200k_base': [1864, 31.8], 'cl100k_base': [1918, 41.7]} {'1': 354, '2': 264, '3': 252, '4': 333, '5': 304, '6': 357}
baselines/a_terse.txt {'o200k_base': [1756, 35.7], 'cl100k_base': [1779, 45.9]} {'1': 319, '2': 264, '3': 244, '4': 316, '5': 287, '6': 326}
```

## Per-section payload vs terse (information only)
| § | original | terse | payload | payload − terse |
|---|---|---|---|---|
| §1 | 438 | 319 | 354 | +35 |
| §2 | 534 | 264 | 264 | 0 |
| §3 | 356 | 244 | 252 | +8 |
| §4 | 594 | 316 | 333 | +17 |
| §5 | 367 | 287 | 304 | +17 |
| §6 | 443 | 326 | 357 | +31 |
| total | 2732 | 1756 | 1864 | +108 |

## Payload vs target
- **1864 vs 1818 (0.85 × MNC30 2139): NOT MET, +46.** The payload is 12.9% below MNC30 (the goal is ≥15%).
- STEP 5: I undid one STEP 2 edit that no R-item strictly requires (§2 "that company's" -> "company's", −1). I then tried more STEP 3 cuts (rejected list above) and stopped. No "may", trigger object, reflexive, imperative half, R33 asker, R33b reporter, R34 verb, R35 must, R37 noun, R38 only, R39 any/every/each, R40 verb, R41 recipient, R42 contact verb, R43 passive, R44 reflexive, R45 article, R46 clause or R1 form was cut.

## Uncertain / judgment calls
1. Names: following "Keep: names as in the original", I wrote the Japanese and Chinese person names in their original script (§2 +2 overall, §5 −3). I left business and place names as terse wrote them (Hanagoromo, Hewei Shared Kitchen, Kyoto, Shanghai) and the §4 room names as Small/Large, not Mała/Duża.
2. R13 "the" on identity lines ("Dana = GM, not owner") was not added; R27's evidence says article-only identity edits caused no distortion. Only R45 role-descriptor "a/an" was added. "GM" was kept as the terse abbreviation, which is defined by "(general manager)" in the same section.
3. §1 "never give out a code for any other door": R45 (keep the original's indefinite article) conflicts with R4 ROUND 59 (do not write the "a code for any other door" trial form). I wrote the R4 "any" form, "never give out any code for other doors".
4. §5 "before April 1 (4月1日之前)" costs +6, because the R7 language table lists 之前 as ambiguous (keep the original words). This is the biggest single optional-looking cost, and dropping it would not close the gap anyway.
5. R45 was applied to the articles the r60 failure types name. Some other original "the" articles in English action lines (e.g. "remove the batteries", "the invoice", "the letterbox", "tell the writer") were left as terse wrote them, because the object is unambiguous there. A stricter reading of R45 would add about +6 and widen the overrun.
6. §1 "nobody may book more" (Grand Room) stays terse "no exceptions". §2 "Tell customers changes due by 18:00 day before" stays terse (it keeps tell + role).
