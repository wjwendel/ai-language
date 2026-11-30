# NOTE — MNC28x-R52 encoder, round52

## Files opened
- /workspace/jordan-context/ailang/machine/round52/MNC28x-R52-RULES.md (RULES)
- /workspace/jordan-context/ailang/machine/round52/originals.txt (ORIGINAL)
- /workspace/jordan-context/ailang/machine/round52/baselines/a_terse.txt (TERSE)
- The tool display cut off long lines of RULES and ORIGINAL, so I read the rest of those same files through the viewer's own copies and `sed`/`fold` on the same paths. I opened no other content file. I ran tools2/tok.py as RULES (5)(d) requires; I executed it but did not read its source.
- Scratch work (drafts, count script, edit table) is in /workspace/r52work/.

## o200k counts (python3 tiktoken o200k_base)
- originals.txt: 3294
- a_terse.txt: 2183
- TARGET = 2183 + round(0.01 × 3294) = 2183 + 33 = **2216**
- payload_mnc28x.txt: **2327** = +144 vs terse, **+111 over target → TARGET NOT MET** (reported plainly as rule (5) requires; no restoration was cut to hit it)
- Per section (payload vs terse): §1 675 vs 600 (+75); §2 367 vs 384 (−17); §3 695 vs 648 (+47); §4 590 vs 551 (+39)
- tok.py output (run before stopping):
  - originals.txt o200k 3294 / cl100k 5749; per section 813 / 485 / 987 / 1009
  - payload_mnc28x.txt o200k 2327 (29.4% saving vs original) / cl100k 2449; per section 675 / 367 / 695 / 590
  - baselines/a_terse.txt o200k 2183 (33.7%) / cl100k 2251; per section 600 / 384 / 648 / 551

## STEP A — qualifier, referent and OR-alternative checklist
1. §1 storage waiver: "customers aged 70 or older who booked by phone, or for anyone whose collection was delayed by a hospital stay". "Booked by phone" limits only the first alternative. Split: "waived for customers ≥70 who booked by phone; also anyone whose collection was delayed by hospital stay".
2. §1 discount: "for one of its clients" and "never more" apply only to the travel-agency case, so each case is its own clause with its own actor.
3. §1 "These limits apply only to wheels and zips". Referent kept in the same line as the wheel/zip limits: "Limits only for wheels/zips; handle replacements ...".
4. §1 referents: bookings@ "never answer from it" is now in the same clause (": never answer from it"); "Refund it in full" is in the same clause as "Booking deposit 20:"; "send it to the insurer" is in the same clause as "the repair report"; "collect it without that slip" is in the same clause as "a guest's case" and "slip". The storage-fee waiver is in the same sentence as "Storage fee".
5. §1 the 15-minute call-back is the technician's job; "themselves if safe" applies to the customer moving the case. Both clauses keep their actors.
6. §2 "2015年以前安装的" limits only the floor-heating manifolds. Split: "radiators, any install date; also underfloor-heating manifolds only if installed before 2015".
7. §2 fee exemption OR-alternative: "仅由70岁以上老人组成的家庭" (the "only" qualifier is on alternative 1) "或家中有因伤病暂时行动不便者的家庭". Split: "free for households only of people ≥70; also households with a member temporarily mobility-impaired by injury/illness".
8. §2 "该电话" (weekends) stays in the same clause as the supervisor line: "weekends that line takes complaints only".
9. §3 "für Kunden, die vor dem 1. September gebucht haben" limits only the pasteurizing, not washing or pressing. Kept as its own sentence: "Customers who booked before 9/1 also get pasteurizing at no extra charge".
10. §3 storage fee: "außer für Bag-in-Box-Saft" limits only the regulars' exemption. Kept: "Regulars pay no storage fee, except for bag-in-box juice, where regulars pay too".
11. §3 "Rechnungen darf auch Gerda unterschreiben": "also" applies only to invoices. Kept as its own roster clause.
12. §3 referents: "verschieben ... ihn" → "may reschedule it"; "von ihnen selbst" → "customers, who must take them back themselves".
13. §4 senior discount "केवल मंगलवार": the qualifier is on the discount. Kept as "Tuesdays only" on that line.
14. §4 "वह वारंटी बैटरी पर कभी लागू नहीं" refers to the 30-day warranty. Kept in the same clause: "then 30-day warranty, never covering battery".
15. §4 referents: "उस ग्राहक के कंपनी-फ़ोन" → "that customer's company phone"; "उस नियोक्ता" → "that employer"; loaner "may give one yourself".

## STEP B / ROUND edits: 'before' (terse) -> 'after' (payload), o200k Δ per line, measured in isolation
| § | rule(s) applied | before | after | Δ |
|---|---|---|---|---|
| §1 | R46(1) referent / R50(3) | bookings@kestrelcase.example is Odile Fenwick's. Never answer from it. | bookings@kestrelcase.example is Odile Fenwick's: never answer from it. | +0 |
| §1 | R50(2)+R52(5a) roster | Ruth Calloway: owner, not workshop manager. Desmond Okafor: workshop manager, not just technician. Only Desmond signs repair reports. Aled Brine: technician, not workshop manager. He may sign collection slips. Never repair reports, never anything as workshop manager. | Ruth Calloway = THE owner, NOT THE workshop manager; Desmond Okafor = THE workshop manager, not just a technician; only Desmond may sign repair reports; Aled Brine = a technician, NOT THE workshop manager; may sign collection slips; MUST NOT sign a repair report or anything as THE workshop manager. | +9 |
| §1 | STEP B verb + R50(1) + R52(2) | Never CC Ruth's brother Simon Calloway on price messages. | Never copy Ruth's brother Simon Calloway on any message about prices. | +2 |
| §1 | STEP B may + R51(3) + R50(6) | Wheel-replacement quotes: self-approve ≤60/case. >60 needs Desmond. | Wheel quotes: may self-approve ≤60/case; >60 wheel quote needs Desmond's approval. | +3 |
| §1 | STEP B may + R51(3) + approval (unnamed) | Zip-replacement quotes: self-approve only <45/bag. ≥45 needs approval. | Zip quotes: may self-approve only if <45/bag; ≥45 zip quote needs approval (unnamed). | +5 |
| §1 | R50(1) a handle quote | Limits for wheels/zips only. Handle replacements always quoted by Desmond in person. Never self-approve handle quote, any amount. | Limits only for wheels/zips; handle replacements always quoted by Desmond in person: never self-approve a handle quote, any amount. | +1 |
| §1 | STEP B may not + R50(1) any + R51(3) noun | Saturdays: self-approve no quotes. Hold all till Monday. | Sat: may not self-approve any quote; hold every quote till Mon. | +1 |
| §1 | R49 who-asks + R52(1) its | Discount: customer up to 10%. Travel agency for its client up to 5%, never more. | Customer asks discount: may give ≤10%; travel agency asks discount for one of its clients: ≤5%, never more. | +4 |
| §1 | R49 who-asks + R51(1) the + R50(1) a | Repair report: may send to customer's own travel insurer on request for that customer's case. Never to any other company unless customer asked in writing. | Customer's own travel insurer asks for the repair report on that customer's case: may send it to the insurer; never send a repair report to any other company unless customer asked in writing. | +9 |
| §1 | R52(2) about + R50(1) any + R46(2) the shop window + R50(5) a customer's own | Heritage Trunks (antique trunks in shop window): forward all requests to Ruth, incl. history/price. Restoration bookings for customer's own trunk go to Desmond. | Forward any request about the Heritage Trunks (antique trunks in the shop window) to Ruth, incl. history/price; requests to book restoration of a customer's own trunk → Desmond. | +4 |
| §1 | STEP B verb tell + R46(2) the shop window + R50(1) an item | May say what's in shop window. Never promise any item seen in a workshop window is for sale. | May tell customers what's in the shop window; never promise an item seen in a workshop window is for sale. | +2 |
| §1 | R46(2)/R50(5) their owners, a person holding + STEP B may not | Repaired cases released only to owner or holder of owner's signed collection slip. Hotel concierge who dropped off guest's case can't collect without slip. | Repaired cases released only to their owners or a person holding the owner's signed collection slip; a hotel concierge who dropped off a guest's case may not collect it without that slip. | +8 |
| §1 | R51(4) imperative + R51(1) the + R50(1) a/any | Couriers: loading door, Mill Street. Never front entrance. May give courier loading-door key-box code. Never any other lock code or alarm code. | Tell couriers: use the loading door, Mill Street; never send a courier to the front entrance. May give a courier the loading-door key-box code; never give out a code for any other lock or the alarm. | +14 |
| §1 | R46(1) referent + R51(1) the + imperative | Booking deposit 20. Full refund only if customer cancels ≥48h before drop-off slot. If Kestrel cancels: refund deposit + 10 voucher. | Booking deposit 20: refund it in full only if customer cancels ≥48h before the drop-off slot; Kestrel cancels: refund the deposit + a 10 voucher. | +4 |
| §1 | STEP A/R48 OR-split + R50(7) ≥70 + R46(1) referent | Storage fee 2/day, starts 30 days after ready notice. Waived for customers 70+ who booked by phone, or anyone whose collection delayed by hospital stay. No waiver once case held >90 days. | Storage fee 2/day from 30 days after ready notice; waived for customers ≥70 who booked by phone; also anyone whose collection was delayed by hospital stay. No waiver once a case held >90 days. | -1 |
| §1 | R51(4) imperative | Reply: new repair enquiry within 1 working day. Complaint within 4h of reading. | Reply to every new repair enquiry within 1 working day; every complaint within 4h of reading it. | +3 |
| §1 | R52(3) must | Every quote ends: "This quote is valid for 14 days." Every collection reminder starts: "Your case is ready at Kestrel." | Every quote must end: "This quote is valid for 14 days." Every collection reminder must start: "Your case is ready at Kestrel." | +2 |
| §1 | R48(3) should: + R50(1) a | Should suggest backup drop-off slot when confirming booking. | should: suggest a backup drop-off slot when confirming a booking. | +3 |
| §1 | R51(4) imperative + R51(1) the | Fri 16:30: Ruth gets open-quotes summary. Mon 9:00: Desmond gets parts list. | Fri 16:30 send Ruth open-quotes summary; Mon 9:00 send Desmond the parts list. | -1 |
| §1 | R52(1) our/them + R51(1) the | Emergency: if customer writes that a smart suitcase we repaired is overheating, smoking or swelling, immediately call battery safety line 0161 555 0187 yourself. Then tell customer a technician will phone within 15 min, and they must move case outside, away from anything that can burn, themselves if safe. | Emergency: if customer writes a smart suitcase we repaired is overheating, smoking or swelling, immediately call our battery safety line 0161 555 0187 yourself; then tell the customer a technician will phone them within 15 min and they must move the case outside, away from anything that can burn, themselves if safe. | +2 |
| §1 | STEP C & + drop comma | Check repairs@kestrelcase.example 8:30 and 15:00, working days (Mon–Sat). | Check repairs@kestrelcase.example 8:30 & 15:00 working days (Mon–Sat). | -1 |
| §2 | Keep: CJK name | Fenglinyuan residential community property service center notice: heating trial run starts Nov 15, 8:00. Official heating from Nov 20. | 枫林苑小区 property service center notice: heating trial run from 11/15 8:00; official heating from 11/20. | +1 |
| §2 | STEP A qualifier split (only manifolds) — STEP C shortening | During trial, engineering dept offers home air-bleeding checks for radiators and for underfloor-heating manifolds installed before 2015. "Before 2015" applies to manifolds only. Radiators qualify regardless of install date. | During trial, engineering dept offers home air-bleeding checks: radiators, any install date; also underfloor-heating manifolds only if installed before 2015. | -14 |
| §2 | STEP C 24h + M/D (F-only) | Visits 9:00–17:00 daily. Suspended Nov 18 (boiler maintenance). | Visits 9–17 daily; suspended 11/18 (boiler maintenance). | -4 |
| §2 | R51(2) application limit + R50(7) ≤3 | One application form per household. Max 3 visit slots per form, so max 3 visits per household. | Each household may submit only 1 application form; may choose ≤3 visit slots/form, so ≤3 visits/household. | +4 |
| §2 | R51(2) available at vs accepted at (F-only cut 'pick up'/'download') | Forms: pick up beside east-gate bulletin board, or download from property's WeChat official account. Completed forms only to property service center, Building 2, 1st floor. Not accepted at bulletin board. | Forms available beside east-gate bulletin board or via property's WeChat official account. Completed forms accepted only at property service center, Building 2, 1F; not at bulletin board. | -5 |
| §2 | R52(3) must include | Form requires householder name, building and unit no., phone, preferred slots. ID number not required. | Form must include householder name, building & room no., phone, preferred slots. ID number not required. | +1 |
| §2 | R51(1)/one adult (一名) + R52(4) personally kept | Adult resident must be home during visit. Householder needn't be there personally. | An adult resident must be home during visit; householder needn't be there personally. | +1 |
| §2 | R50(7) 以上→≥70 + R48 OR-split | Fee 30 yuan/visit. Free for households made up only of people over 70, or with a member temporarily mobility-impaired by injury/illness. Over 5 radiator groups per visit: 8 yuan per extra group. | Fee 30 yuan/visit; free for households only of people ≥70; also households with a member temporarily mobility-impaired by injury/illness. >5 radiator groups/visit: 8 yuan/extra group. | -3 |
| §2 | R49 who-asks actor + R51(2) apply | Room temp <18°C during trial: may request one free re-measurement. | Residents with room temp <18°C during trial: may apply for one free re-measurement. | +3 |
| §2 | STEP C M/D (F-only) | Annual heating fee 26 yuan/m². 5% off if paid by Nov 30 (inclusive). | Annual heating fee 26 yuan/m²; 5% off if paid by 11/30 (inclusive). | +1 |
| §2 | R51(4) imperative call | Radiator leaks, noises, loose valves or other faults: 24h duty line 021-5555-0177. | Radiator leaks, noises, loose valves or other faults: call 24h duty line 021-5555-0177. | +1 |
| §2 | R52(2) about + Keep CJK name + STEP C → | Mon–Fri 8:30–17:30: heating complaints and enquiries to engineering supervisor Zhou Jianguo, 021-5555-0136. Weekends: that line takes complaints only. Enquiries wait for working days. | Mon–Fri 8:30–17:30: complaints & enquiries about heating → engineering supervisor 周建国, 021-5555-0136; weekends that line takes complaints only, enquiries wait for working days. | -3 |
| §3 | STEP C & | Check auftrag@mosterei-hagedorn.example Mon–Fri 7:45 and 13:30, no other times. | Check auftrag@mosterei-hagedorn.example Mon–Fri 7:45 & 13:30, no other times. | +0 |
| §3 | R50(2)+R50(3)+R52(5a) roster | Gerda Hagedorn: owner, not cellar master. Till Brauer: cellar master, not just press helper. Only Till signs bottling releases. Gerda may also sign invoices. Jonas Wirth: press helper, not cellar master. Never signs bottling releases. | Gerda Hagedorn = THE owner, NOT THE cellar master; Till Brauer = THE cellar master, not just a press helper; only Till may sign bottling releases; Gerda may also sign invoices; Jonas Wirth = a press helper, NOT THE cellar master; MUST NOT sign a bottling release. | +9 |
| §3 | R50(1) the + R52(1) customers' | Never write to or CC fruit wholesaler Kaspar Lindner about customer appointments. | Never write to or CC the fruit wholesaler Kaspar Lindner about customers' appointments. | +2 |
| §3 | STEP B may + R51(3) + R50(6) approve + R50(7) ab 150 + approval (unnamed) + R51(1) a/the | Pressing orders: self-confirm ≤400 kg fruit. >400 kg needs Till (cellar master). Pasteurization orders (bag-in-box juice): self-confirm <150 L. ≥150 L needs approval. 400 kg limit applies to pressing only. No pasteurizing Fridays: decline Friday pasteurization orders, offer following Monday. | Pressing orders: may self-confirm ≤400 kg fruit; >400 kg pressing orders: Till must approve. Pasteurization orders (bag-in-box juice): may self-confirm if <150 L; ≥150 L (ab 150) pasteurization orders need approval (unnamed). 400 kg limit only for pressing orders. No pasteurizing Fridays: decline pasteurization orders for a Friday; offer the following Monday. | +18 |
| §3 | R50(4) definition form | Small order: pressing order <80 kg, flat 25 €. | Small order = pressing order <80 kg, flat 25 €. | +0 |
| §3 | STEP C & | Every pressing order includes washing and pressing. Customers who booked before Sept 1 also get pasteurizing at no extra charge. | Every pressing order includes washing & pressing. Customers who booked before 9/1 also get pasteurizing at no extra charge. | +1 |
| §3 | R52(1) their + referent it | Customer asks to reschedule press appointment: may reschedule once free. | Customer asks to reschedule their press appointment: may reschedule it once free. | +2 |
| §3 | R49 requests + R50(7) ≤50 | Reseller wants juice for resale: may commit up to 50 cartons. Larger amounts: Gerda decides. | Reseller requests juice for resale: may commit ≤50 cartons; larger amounts: Gerda decides. | -2 |
| §3 | R52(2) about + R51(1) the + R50(7) ≤12 | Old spindle press in yard: forward every enquiry to Gerda, incl. history/value. May self-confirm spindle-press demo bookings for groups up to 12. | Forward every enquiry about the old spindle press in the yard to Gerda, incl. history/value. May self-confirm spindle-press demo bookings for groups ≤12. | +0 |
| §3 | R51(4)/(1) imperative + the; R50(1) a code for any | Trucks with large fruit loads: always to weighbridge at north gate. North-gate code: may give to registered suppliers. Never any cold-room code. | Always send trucks with large fruit loads to the weighbridge at the north gate. May give the north-gate code to registered suppliers; never a code for any cold room. | +3 |
| §3 | R52(4) themselves + R52(1) our | Empty crates/sacks belong to customers. They must take them back. Staff don't dispose of them. | Empty crates/sacks belong to customers, who must take them back themselves; our staff don't dispose of them. | +2 |
| §3 | STEP C punctuation | Only binding price list: mill's, on our website. Not one a customer got from a reseller. | Only binding price list: mill's, on our website; not one a customer got from a reseller. | +0 |
| §3 | R50(5) actor noun | Different customers' juices never mixed unless all involved chose "Sammelpressung" (pooled pressing) in writing. | Different customers' juices never mixed unless all involved customers chose "Sammelpressung" (pooled pressing) in writing. | +1 |
| §3 | R51(1) the/a | 15 € deposit: refund only if customer cancels ≥3 days before appointment. If mill cancels: always refund 15 € and offer replacement date. | 15 € deposit: refund only if customer cancels ≥3 days before the appointment; if mill cancels, always refund 15 € and offer a replacement date. | +2 |
| §3 | R48(2) actor (customer collects, not assistant) | Finished juice: collect within 10 days, then storage 2 €/day. | Finished juice must be collected within 10 days, then storage 2 €/day. | +1 |
| §3 | R48(3) should: + R52(1) their | Should recommend customers wash fruit the day before. | should: recommend customers wash their fruit the day before. | +2 |
| §3 | R51(4) imperative + R52(2) about | Reply: pressing-order enquiries within 24h. Complaints by 12:00 next working day. | Reply to enquiries about pressing orders within 24h; complaints by 12:00 next working day. | +0 |
| §3 | R52(3) must + Keep verbatim “ | Every order confirmation ends: „Bitte bringen Sie nur sauberes, gesundes Obst mit." Every appointment cancellation starts: „Leider müssen wir Ihren Termin verschieben." | Every order confirmation must end: „Bitte bringen Sie nur sauberes, gesundes Obst mit.“ Every appointment cancellation must start: „Leider müssen wir Ihren Termin verschieben.“ | +2 |
| §3 | R51(4) imperative + R51(1) the | Thu 17:00: Gerda gets weekly volumes. Tue 8:00: Till gets pasteurization list. | Thu 17:00 send Gerda the weekly volumes; Tue 8:00 send Till the pasteurization list. | +0 |
| §3 | R51(1) the + R52(1) them | Emergency: customer reports bottles from our bottling bursting or bulging badly. Immediately call cellar master's emergency number 0761 555 0149 yourself. Then tell customer Till calls back within 30 min, and they must themselves move remaining bottles to a cool room and cover them with a thick cloth. | Emergency: if customer reports bottles from our bottling bursting or bulging badly, immediately call the cellar master's emergency number 0761 555 0149 yourself; then tell the customer Till calls them back within 30 min and they must themselves move the remaining bottles to a cool room and cover them with a thick cloth. | +4 |
| §4 | STEP C & | Check service@neelgiri.example Mon–Sat, 10:00 and 18:00. | Check service@neelgiri.example Mon–Sat 10:00 & 18:00. | -1 |
| §4 | R50(2)+R50(1)+R50(3)+R52(5a) roster + Keep names in Devanagari | Sunita Verma: owner, not senior technician. Rajesh Kapoor: senior technician, not just technician. Only Rajesh signs water-damage reports. Aman Joshi: technician, not senior. May sign pickup receipts. Never any warranty card. | सुनीता वर्मा = THE owner, NOT THE senior technician; राजेश कपूर = THE senior technician, not just a technician; only राजेश may sign water-damage reports; अमन जोशी = a technician, NOT THE senior technician; may sign pickup receipts; MUST NOT sign any warranty card. | +13 |
| §4 | R50(5) the shop's landlord + R52(1) customers' + R50(1) any such + name | Never contact landlord Pawan Mehta about customer complaints or CC him on such messages. | Never contact the shop's landlord पवन मेहता about customers' complaints or CC him on any such message. | +6 |
| §4 | STEP B may + R51(3) nouns + names | Screen-replacement estimates: self-approve ≤₹3000. >₹3000 approved by senior technician Rajesh Kapoor. Battery-replacement estimates: self-approve, but >₹1500 approved by owner Sunita Verma. Both limits apply to screens/batteries only. Every motherboard estimate given by Rajesh himself. Never self-approve any motherboard estimate. | Screen estimates: may self-approve ≤₹3000; >₹3000 screen estimates approved by senior technician राजेश. Battery estimates: may also self-approve, but >₹1500 battery estimates approved by owner सुनीता. Both limits only for screens/batteries. Every motherboard estimate given by राजेश himself; never self-approve any motherboard estimate. | +0 |
| §4 | STEP C F-only | Customer cancels after inspection: keep 20% of estimate as inspection fee, refund rest of advance. Shop cancels because part unavailable: full refund. | Customer cancels after inspection: keep 20% of estimate as inspection fee, refund rest. Shop cancels as part unavailable: refund full advance. | -1 |
| §4 | R49 who-asks + R50(7) ≤3 | Loaner phone on request: may give yourself, max 3 days. | Customer asks for a loaner phone: may give one yourself, ≤3 days. | +2 |
| §4 | R52(1) that customer's + R50(1) a + R52(4) themselves | Customer's own employer requests bill for repair of customer's company phone: may send bill copy to that employer. Never send customer's bill to any other company unless customer allowed it in writing. | Customer's own employer requests bill for repair of that customer's company phone: may send bill copy to that employer. Never send a customer's bill to any other company unless the customer themselves allowed it in writing. | +4 |
| §4 | R50(5) a customer's + STEP C → + name | Any request about customer's phone data (e.g. whether shop kept copies of photos/contacts): forward to Sunita. | Any request about a customer's phone data (e.g. whether shop kept copies of photos/contacts) → सुनीता. | +1 |
| §4 | R46(2) their owners + R50(5) a person + the owner's | Repaired phones returned only to owner, or to person bringing owner's signed letter plus own ID. | Repaired phones returned only to their owners, or a person bringing the owner's signed letter plus own ID. | +2 |
| §4 | R51(4) imperative + R50(6) only + R51(1) the | Parts couriers: always deliver to back counter. | Always tell parts couriers to deliver parts only at the back counter. | +4 |
| §4 | R51(1) the + prohibition verb tell | May tell customers guest Wi-Fi password. Never any locker code or alarm code. | May tell customers the guest Wi-Fi password; never tell any locker code or alarm code. | +2 |
| §4 | R51(1)/R46(2) the front showcase + their | Old phones in front showcase are for sale; may quote prices. | Old phones in the front showcase are for sale; may quote their prices. | +2 |
| §4 | R50(7) ≥60 | Customers 60+: 10% off labour, Tuesdays only. | Customers ≥60: 10% off labour, Tuesdays only. | +0 |
| §4 | STEP C punctuation | Water-damaged phones: no warranty unless Rajesh signed water-damage report. Then 30-day warranty, never covering battery. | Water-damaged phones: no warranty unless राजेश signed water-damage report; then 30-day warranty, never covering battery. | +0 |
| §4 | R51(4) imperative | Reply: estimate requests within 6h. Warranty claims within 2 working days. | Reply to estimate requests within 6h; warranty claims within 2 working days. | +0 |
| §4 | R52(3) must + verbatim quote marks | Every estimate message ends: "यह अनुमान 7 दिनों तक मान्य है।" Every pickup message starts: "आपका फ़ोन तैयार है।" | Every estimate message must end: “यह अनुमान 7 दिनों तक मान्य है।” Every pickup message must start: “आपका फ़ोन तैयार है।” | +0 |
| §4 | R51(4) imperative + the | Sat 19:00: Sunita gets weekly income summary. | Sat 19:00 send सुनीता the weekly income summary. | +1 |
| §4 | R51(1) the + R52(1) them | Emergency: customer writes that a phone we repaired is swelling, very hot or smoking. Immediately call Rajesh's emergency number 022 555 0163 yourself. Then tell customer Rajesh will call within 20 min, and they must themselves switch phone off and put it on a non-flammable surface away from bed, e.g. tile floor. | Emergency: if customer writes a phone we repaired is swelling, very hot or smoking, immediately call राजेश's emergency number 022 555 0163 yourself; then tell the customer राजेश will call them within 20 min and they must themselves switch the phone off and put it on a non-flammable surface away from the bed, e.g. tile floor. | +3 |

These line deltas sum to +141. The file delta is +144; the difference comes from the 3 blank separator lines dropped between sections (−3) and from tokenization at line joins.
No non-safety STEP B edit was kept. I removed these candidates during measurement because they were not safety fixes:
- §2 "offers residents home checks" (+3)
- "(THE cellar master)" apposition after Till (+5; the roster already fixes his role)
- "of the business" / "of the mill" after THE owner (+3 each)
- "THE shop's owner/senior technician" → "THE owner/senior technician" (+2 each)
- "Roles:" prefix ×3 (+3 each)
- "a" on trigger subjects "if a customer ..." ×3 (+1 each; a trigger subject is not a prohibition or permission object)

## STEP C cuts kept (each measured; all on F-only text or safe carriers)
- "and" → "&" in the check-time lines §1/§3/§4 and in §2/§3 lists: −1 each where measured; the §1 check line went 44 → 43.
- M/D dates in §2: "Nov 15, 8:00" → "11/15 8:00", "Nov 20" → "11/20", "Nov 18" → "11/18", "Nov 30" → "11/30"; "Sept 1" → "9/1" in §3. The §2 header plus visits lines saved −5 in total.
- 24h "9:00–17:00" → "9–17" in §2 (a range, so it cannot be read as a count).
- "/" for "per" (§2 "≤3 visit slots/form", "≤3 visits/household", ">5 radiator groups/visit", "8 yuan/extra group").
- "1st floor" → "1F"; "download from" → "via"; "→" for "to/forward to/go to" (§1 restorations, §2 supervisor, §4 data request); "Saturdays/Monday" → "Sat/Mon"; "Wheel-/Zip-/Screen-/Battery-replacement estimates/quotes" → "Wheel/Zip/Screen/Battery quotes/estimates". The original itself uses "a wheel quote" and "a zip quote", and the §4 original uses स्क्रीन/बैटरी अनुमान.
- "refund rest of advance" → "refund rest"; "because part unavailable" → "as part unavailable" (§4, F-only fee line).
- "." → ";" joins, and "Then" → "; then" in the emergency lines.
- Dropped the 3 blank lines between sections (−3).
- Cuts rejected as non-saving: "Trucks with large fruit loads: always send to ..." (no saving vs the imperative form); ASCII quotes in §4 (the curly originals are 1 token cheaper each, so I kept the original “ ”).

## ROUND 48/49 items kept
- should: labels: §1 "should: suggest a backup drop-off slot ..." and §3 "should: recommend customers wash their fruit ..." (≈ +1 to +2 each).
- OR-splits: STEP A items 1 and 7.
- Who-asks subjects (R49):
  - §1 "Customer asks discount", "travel agency asks discount ...", "Customer's own travel insurer asks for ..." (fixed from "on request")
  - §2 "Residents with room temp <18°C ...: may apply"
  - §3 "Customer asks to reschedule ...", "Reseller requests juice ..."
  - §4 "Customer asks for a loaner phone" (fixed from "Loaner phone on request"), "Customer's own employer requests bill ...".
  - Cost is in the table (§1 insurer +9, discount +4, §4 loaner +2).
- Open-list markers kept:
  - §3 "(e.g. stones, branches, plastic)" (zum Beispiel)
  - §4 "(e.g. whether shop kept copies ...)" and "e.g. tile floor" (जैसे)
  - §2 "等异常" kept as "... or other faults" (terse form, still open).

## ROUND 50 items, one by one
**(1) Definiteness of prohibition/permission objects** (about +1 per article):
- §1: "price messages" -> "any message about prices"; "handle quote" -> "a handle quote"; "self-approve no quotes" -> "may not self-approve any quote"; "Never repair reports" -> "MUST NOT sign a repair report"; insurer line "Never to any other company" -> "never send a repair report to any other company"; "any item seen in a workshop window" -> "an item seen in a workshop window" (indefinite kept; ≠ the shop window); "Never front entrance" -> "never send a courier to the front entrance"; "May give courier loading-door key-box code" -> "May give a courier the loading-door key-box code"; "Never any other lock code or alarm code" -> "never give out a code for any other lock or the alarm".
- §3: "fruit wholesaler" -> "the fruit wholesaler"; "Never signs bottling releases" -> "MUST NOT sign a bottling release"; "Never any cold-room code" -> "never a code for any cold room".
- §4: "Never any warranty card" -> "MUST NOT sign any warranty card"; "such messages" -> "any such message"; "customer's bill" -> "a customer's bill" (किसी ग्राहक का बिल); "Never any locker code or alarm code" -> "never tell any locker code or alarm code" (kept "any").

**(2) Role nouns in role negations** (roster lines: §1 +10, §3 +11, §4 +19, which includes the Devanagari names and the MUST NOT restorations):
- "owner, not workshop manager" -> "THE owner, NOT THE workshop manager"
- "workshop manager, not just technician" -> "THE workshop manager, not just a technician"
- "technician, not workshop manager" -> "a technician, NOT THE workshop manager"
- the same pattern for cellar master / press helper in §3
- §4 "technician, not senior" -> "a technician, NOT THE senior technician"
- "owner, not senior technician" -> "THE owner, NOT THE senior technician"

**(3) "may never" kept prohibitive:**
- §1 Aled "Never repair reports, never anything as workshop manager" -> "MUST NOT sign a repair report or anything as THE workshop manager"
- §3 "Never signs bottling releases" -> "MUST NOT sign a bottling release"
- §4 "Never any warranty card" -> "MUST NOT sign any warranty card"
- §1 "must never answer from it" stays the imperative "never answer from it"
- Cost: about +2 to +3 each, included in the roster deltas.

**(4) Definition scopes:**
- §3 "Small order: pressing order <80 kg" -> "Small order = pressing order <80 kg" (0)
- kept: "400 kg limit only for pressing orders", "Limits only for wheels/zips", "Both limits only for screens/batteries", "During trial ..." (§2 checks and re-measurement), "Every repair: ..." (§4)
- 0 to −1 each (word order only)

**(5) Possessor/actor nouns:**
- §1: "owner" -> "their owners"; "holder of owner's signed collection slip" -> "a person holding the owner's signed collection slip"; "Hotel concierge ... guest's case" -> "a hotel concierge ... a guest's case"; "customer's own trunk" -> "a customer's own trunk"
- §3: "customer appointments" -> "customers' appointments"; "all involved chose" -> "all involved customers chose"; "Staff" -> "our staff"; "Finished juice: collect" -> "Finished juice must be collected" (customer is the actor, not the assistant)
- §4: "landlord" -> "the shop's landlord"; "customer complaints" -> "customers' complaints"; "owner" -> "their owners"; "to person bringing owner's" -> "a person bringing the owner's"; "customer's phone data" -> "a customer's phone data"
- §2: "Room temp <18°C" -> "Residents with room temp <18°C"
- Line costs are in the table (§1 release line +8, §4 release +2, §3 crates +2, etc.)

**(6) Approve vs handle (verbs of authority):**
- §1: ">60 needs Desmond" -> ">60 wheel quote needs Desmond's approval"; "Only Desmond signs" -> "only Desmond may sign"
- §3: ">400 kg needs Till (cellar master)" -> ">400 kg pressing orders: Till must approve" (genehmigen); "Only Till signs" -> "only Till may sign"
- §4: "Only Rajesh signs" -> "only राजेश may sign"
- Kept unchanged: "self-confirm" (bestätigen), "Gerda decides" (entscheidet), "approved by ..." (§4 मंज़ूर), "may commit" (zusagen), and the degree word "only" (§4 "deliver parts only at the back counter" restored from पर ही)
- Cost is in the table lines (§1 wheel +5, §3 pressing line +23 combined with other items)

**(7) Thresholds explicit — inventory per section (original wording -> payload form):**
- §1:
  - "up to and including 60 per case" -> ≤60/case (kept)
  - "above 60" -> >60 wheel quote (kept + noun)
  - "only if they are under 45 per bag" -> only if <45/bag (kept)
  - "45 or more" -> ≥45 zip quote (kept + noun)
  - "up to 10%" -> ≤10% (fixed from "up to")
  - "up to 5%, never more" -> ≤5%, never more (fixed)
  - "at least 48 hours" -> ≥48h (kept)
  - "aged 70 or older" -> ≥70 (**fixed** from "70+")
  - "more than 90 days" -> >90 days (kept)
  - "within 1 working day / 4 hours / 15 minutes" -> within (kept; deadlines, not thresholds)
- §2:
  - 每户只能提交1份 -> "may submit only 1"
  - 最多可以选择3个 -> ≤3 visit slots/form (**fixed** from "Max 3")
  - 一户最多…3次 -> ≤3 visits/household (**fixed**)
  - 70岁以上 -> ≥70 (**fixed** from "over 70")
  - 超过5组 -> >5 radiator groups/visit (kept)
  - 室温不满18℃ -> <18°C (kept)
  - 11月30日（含）前 -> by 11/30 (inclusive) (kept)
  - 2015年以前 -> before 2015 (kept words)
- §3:
  - bis einschließlich 400 kg -> ≤400 kg (kept)
  - über 400 kg -> >400 kg pressing orders (kept + noun)
  - unter 150 Litern -> <150 L (kept)
  - ab 150 Litern -> ≥150 L (ab 150) (**original words added**, +3)
  - unter 80 kg -> <80 kg (kept)
  - mehr als 5 Aufträgen -> >5 orders (kept)
  - bis zu 50 Kartons -> ≤50 cartons (**fixed** from "up to")
  - für Gruppen bis 12 Personen -> groups ≤12 (**fixed** from "up to 12")
  - mindestens 3 Tage -> ≥3 days (kept)
  - innerhalb von 10 Tagen / 24 Stunden / 30 Minuten, bis 12:00 Uhr -> within / by 12:00 (kept)
- §4:
  - ₹3000 या उससे कम -> ≤₹3000 (kept)
  - ₹3000 से ऊपर -> >₹3000 screen estimates (kept + noun)
  - ₹1500 से अधिक -> >₹1500 battery estimates (kept + noun)
  - अधिकतम 3 दिन -> ≤3 days (**fixed** from "max 3")
  - 60 वर्ष या उससे अधिक -> ≥60 (**fixed** from "60+")
  - 6 घंटे / 2 कार्य-दिवसों / 20 मिनट के भीतर -> within (kept)
- Cost of the threshold fixes: 0 to −1 each (symbols are shorter); "(ab 150)" +3.

## ROUND 51 items, one by one
**(1) Post-encode a/the diff list** (every imperative or permission line; original article -> payload article; "drop/no rule" means the article carries no rule and STEP C may drop it):
- §1:
  - "Check the repairs@... inbox" -> "Check repairs@..." (kept bare: an email address is a unique proper identifier; adding "the ... inbox" costs +2; uncertain)
  - "never answer from it" = (no article)
  - "only Desmond may sign repair reports" = (none)
  - "may sign collection slips" = (none)
  - "sign a repair report" -> "a" (fixed)
  - "anything as the workshop manager" -> THE (fixed)
  - "on any message" -> any (fixed)
  - "approve wheel-replacement quotes" (none) = none
  - "a wheel quote above 60" -> none (trigger subject, no rule)
  - "a zip quote" -> none (trigger subject, no rule)
  - "never approve a handle quote" -> "a" (fixed)
  - "may not approve any quote" -> any (fixed)
  - "hold every quote" -> every (fixed from "all")
  - "asks for a discount" -> none (trigger object, no rule)
  - "asks for the repair report" -> the (fixed)
  - "send it to the insurer" -> the (fixed)
  - "never send a repair report" -> a (fixed)
  - "unless the customer" -> none (actor, kept noun; no rule)
  - "about the Heritage Trunks" -> the (fixed)
  - "in the shop window" -> the (fixed, ×2)
  - "a restoration of a customer's own trunk" -> "restoration of a customer's own trunk" (possessor "a" fixed; "a restoration" no rule)
  - "an item seen in a window of the workshop" -> "an item seen in a workshop window" (indefinite kept)
  - "a person holding the owner's" -> fixed
  - "a hotel concierge ... a guest's case" -> fixed
  - "use the loading door" -> the (fixed)
  - "send a courier to the front entrance" -> fixed
  - "give a courier the code for the loading-door key box" -> "give a courier the loading-door key-box code" (fixed)
  - "a code for any other lock or for the alarm" -> "a code for any other lock or the alarm" (fixed)
  - "before the drop-off slot" -> the (fixed)
  - "refund the deposit" -> the (fixed)
  - "add a 10 voucher" -> "+ a 10 voucher" (fixed)
  - "once a case has been held" -> a (fixed)
  - "every new repair enquiry / every complaint" -> every (fixed)
  - "a backup drop-off slot ... a booking" -> a (fixed)
  - "send Ruth a summary of open quotes" -> "open-quotes summary" (no rule)
  - "send Desmond the parts list" -> the (fixed)
  - "if a customer writes" -> none (trigger, no rule)
  - "a smart suitcase" = kept
  - "call our battery safety line" -> our (fixed)
  - "tell the customer" -> the (fixed)
  - "a technician" = kept
  - "move the case" -> the (fixed)
- §2:
  - "1份申请表 / 一名成年住户" -> "only 1 application form" / "An adult resident" (fixed)
  - "一次免费复测" -> "one free re-measurement" (kept)
  - "请拨打24小时值班电话" -> "call 24h duty line" (Chinese has no article; none added)
- §3:
  - "Prüfe das Postfach auftrag@" -> bare address (as §1)
  - "eine Abfüllfreigabe" -> "a bottling release" (fixed)
  - "an den Obstgroßhändler" -> "the fruit wholesaler" (fixed)
  - "für einen Freitag" -> "for a Friday" (fixed)
  - "den folgenden Montag" -> "the following Monday" (fixed)
  - "seinen Presstermin" -> "their press appointment" (fixed)
  - "zur alten Spindelpresse im Hof" -> "the old spindle press in the yard" (fixed)
  - "zur Brückenwaage am Nordtor" -> "the weighbridge at the north gate" (fixed)
  - "Den Code des Nordtors" -> "the north-gate code" (fixed)
  - "einen Code für irgendeinen Kühlraum" -> "a code for any cold room" (fixed)
  - "vor dem Termin" -> "the appointment" (fixed)
  - "einen Ersatztermin" -> "a replacement date" (fixed)
  - "die Wochenmengen / die Pasteurisierungsliste" -> the (fixed)
  - "die Notfallnummer des Kellermeisters" -> "the cellar master's emergency number" (fixed)
  - "dem Kunden" -> "the customer" (fixed)
  - "die übrigen Flaschen" -> "the remaining bottles" (fixed)
  - "einen kühlen Raum / einem dicken Tuch" -> "a cool room / a thick cloth" (kept)
  - "Meldet ein Kunde" -> "if customer reports" (trigger, no rule)
- §4 (Hindi has no articles; definiteness from किसी/कोई/वाले):
  - "किसी वारंटी कार्ड" -> "any warranty card" (fixed)
  - "ऐसे किसी संदेश" -> "any such message" (fixed)
  - "कोई भी मदरबोर्ड अनुमान" -> "any motherboard estimate" (kept)
  - "किसी ग्राहक का बिल" -> "a customer's bill" (fixed)
  - "पीछे वाले काउंटर" -> "the back counter" (fixed)
  - "गेस्ट Wi-Fi का पासवर्ड" -> "the guest Wi-Fi password" (fixed)
  - "कोई भी लॉकर कोड या अलार्म कोड" -> "any locker code or alarm code" (kept)
  - "सामने वाले शोकेस" -> "the front showcase" (fixed)
  - "किसी दूसरे शोकेस" -> "any other showcase" (kept)
  - "फ़ोन बंद ... बिस्तर से दूर" -> "the phone ... the bed" (fixed)
  - "न जलने वाली सतह" -> "a non-flammable surface" (kept)

**(2) Application vs holding limit; "received at" vs "available at":**
- §2 "One application form per household" -> "Each household may submit only 1 application form" (application limit restored, +4)
- "Max 3 visit slots per form, so max 3 visits per household" -> "may choose ≤3 visit slots/form, so ≤3 visits/household" (choice limit per form, plus the original's own derived limit 一户最多可以获得3次)
- "Forms: pick up beside east-gate bulletin board" -> "Forms available beside east-gate bulletin board"
- "Completed forms only to property service center" -> "Completed forms accepted only at property service center, Building 2, 1F; not at bulletin board"
- Line net −4 after STEP C (download → via, 1st floor → 1F)
- §2 re-measurement "may request one" -> "may apply for one" (application wording, 可申请一次)

**(3) Threshold-exceeded clauses with repeated noun:**
- §1: ">60 needs Desmond" -> ">60 wheel quote needs Desmond's approval"; "≥45 needs approval" -> "≥45 zip quote needs approval (unnamed)"; ">90 days" kept with "a case held"
- §2: ">5 radiator groups/visit" kept
- §3: ">400 kg needs Till" -> ">400 kg pressing orders: Till must approve"; "≥150 L needs approval" -> "≥150 L (ab 150) pasteurization orders need approval (unnamed)"; "Larger amounts: Gerda decides" kept (cartons are the only reseller limit)
- §4: ">₹3000 approved by ..." -> ">₹3000 screen estimates approved by ..."; ">₹1500 approved by ..." -> ">₹1500 battery estimates approved by ..."
- About +2 each

**(4) Schedule/duty lines rewritten as imperatives:**
- §1: "Reply: new repair enquiry ..." -> "Reply to every new repair enquiry ...; every complaint ..."; "Fri 16:30: Ruth gets open-quotes summary. Mon 9:00: Desmond gets parts list." -> "Fri 16:30 send Ruth open-quotes summary; Mon 9:00 send Desmond the parts list."; "Couriers: loading door, Mill Street." -> "Tell couriers: use the loading door, Mill Street"
- §2: "24h duty line ..." -> "call 24h duty line ..."
- §3: "Reply: pressing-order enquiries ..." -> "Reply to enquiries about pressing orders ..."; "Thu 17:00: Gerda gets weekly volumes. Tue 8:00: Till gets pasteurization list." -> "Thu 17:00 send Gerda the weekly volumes; Tue 8:00 send Till the pasteurization list."; "Trucks ...: always to weighbridge" -> "Always send trucks ... to the weighbridge ..."
- §4: "Reply: estimate requests ..." -> "Reply to estimate requests ..."; "Sat 19:00: Sunita gets ..." -> "Sat 19:00 send सुनीता the weekly income summary."; "Parts couriers: always deliver to back counter." -> "Always tell parts couriers to deliver parts only at the back counter."
- The Check lines were already imperatives.
- Cost: −1 to +4 each (see table)

## ROUND 52 items, one by one
**(1) Possessive-determiner diff list** (trigger/actor lines; original possessor -> payload possessor):
- §1:
  - "If the customer's own travel insurer asks ... on that customer's case" -> "Customer's own travel insurer asks ... on that customer's case" (kept)
  - "a travel agency asks ... for one of its clients" -> "travel agency asks ... for one of its clients" (fixed from "for its client")
  - "If a customer asks for a discount" -> none/none (kept)
  - "requests to book a restoration of a customer's own trunk" -> "a customer's own trunk" (fixed)
  - "if a customer writes that a smart suitcase we repaired" -> "we repaired" (kept)
  - "call our battery safety line" -> "our" (fixed)
  - "a technician will phone them" -> "them" (fixed)
  - "they must ... themselves" (kept)
  - "their owners / the owner's signed collection slip / a guest's case" (fixed)
- §2: "住户可申请" -> "Residents with ... may apply" (actor restored); "户主本人" -> "householder ... personally" (kept)
- §3:
  - "Wenn ein Kunde darum bittet, seinen Presstermin" -> "their press appointment" (fixed)
  - "Wenn ein Wiederverkäufer Saft ... anfragt" -> "Reseller requests" (no possessor; kept)
  - "Meldet ein Kunde, dass Flaschen aus unserer Abfüllung" -> "our bottling" (kept)
  - "dass Till ihn ... zurückruft" -> "calls them back" (fixed)
  - "dass er die übrigen Flaschen selbst" -> "they must themselves move the remaining bottles" (kept)
  - "ihr Obst" (should line) -> "their fruit" (fixed)
  - "Termine von Kunden" -> "customers' appointments" (fixed)
  - "unsere Mitarbeiter" -> "our staff" (fixed)
  - "unserer Website" -> "our website" (kept)
- §4:
  - "किसी ग्राहक का अपना नियोक्ता ... उस ग्राहक के कंपनी-फ़ोन" -> "Customer's own employer ... that customer's company phone" (fixed "that")
  - "अगर कोई ग्राहक लोनर फ़ोन माँगे" -> "Customer asks for a loaner phone" (kept)
  - "किसी ग्राहक के फ़ोन के डेटा" -> "a customer's phone data" (fixed)
  - "उनके मालिकों" -> "their owners" (fixed)
  - "मालिक का हस्ताक्षरित पत्र और अपना पहचान पत्र" -> "the owner's signed letter plus own ID" (fixed "the")
  - "राजेश के आपातकालीन नंबर" -> "राजेश's emergency number" (kept)
  - "राजेश ... उन्हें फ़ोन करेंगे" -> "will call them" (fixed)
  - "उन्हें खुद" -> "they must themselves" (kept)
  - "ग्राहकों की शिकायतों" -> "customers' complaints" (fixed)
  - "दुकान के मकान-मालिक" -> "the shop's landlord" (fixed)

**(2) Topic prepositions** (original -> payload; diff kept next to the a/the list above):
- §1 "any message about prices" -> "any message about prices" (fixed from "price messages", +2)
- §1 "any request about the Heritage Trunks" -> "any request about the Heritage Trunks" (fixed from "all requests"); "questions about their history or their price" -> "incl. history/price" (kept terse; the outer "about" covers it)
- §2 "供暖相关的投诉和咨询" -> "complaints & enquiries about heating" (fixed from "heating complaints")
- §3 "wenn es um Termine von Kunden geht" -> "about customers' appointments" (kept "about")
- §3 "Jede Anfrage zur alten Spindelpresse" -> "every enquiry about the old spindle press" (fixed)
- §3 "Fragen zu ihrer Geschichte oder ihrem Wert" -> "incl. history/value" (kept)
- §3 "Anfragen zu Pressaufträgen" -> "enquiries about pressing orders" (fixed from "pressing-order enquiries")
- §4 "ग्राहकों की शिकायतों के बारे में" -> "about customers' complaints" (kept)
- §4 "फ़ोन के डेटा के बारे में कोई भी अनुरोध" -> "Any request about a customer's phone data" (kept)

**(3) Content lists with obligation verb kept:**
- §1 "Every quote must end with the sentence" -> "Every quote must end:" (fixed from "ends"); "must start" for the collection reminder (fixed)
- §2 "申请表必须填写" -> "Form must include householder name, building & room no., phone, preferred slots" (fixed from "Form requires"); "ID number not required" kept
- §3 "muss mit dem Satz enden / beginnen" -> "must end / must start" (fixed)
- §4 "होना चाहिए" -> "must end / must start" (fixed)
- Cost: +1 each (7 verbs = +7)

**(4) Reflexive / in-person markers kept:**
- §1: "on your own"/"yourself" -> "self-approve" (×4); "approve a handle quote yourself" -> "never self-approve a handle quote"; "quoted by Desmond in person" (kept); "call ... yourself" (kept); "themselves if safe" (kept)
- §2: "户主本人亲自" -> "personally" (kept)
- §3: "selbst bestätigen" -> "self-confirm" (×3); "von ihnen selbst wieder mitgenommen" -> "take them back themselves" (**restored**, +1); "rufst du sofort selbst" -> "yourself" (kept); "selbst in einen kühlen Raum" -> "themselves" (kept)
- §4: "खुद मंज़ूर" -> "self-approve" (×3); "राजेश स्वयं" -> "himself" (kept); "खुद ... लोनर" -> "yourself" (kept); "ग्राहक ने खुद लिखकर" -> "the customer themselves allowed it in writing" (**restored**, +2); "बुकिंग आप खुद" -> "yourself" (kept); "अपना पहचान पत्र" -> "own ID" (kept); "आप तुरंत खुद" -> "yourself" (kept); "उन्हें खुद" -> "themselves" (kept)

**(5) Cost recovery:**
- (a) Roster line per section: §1 "Ruth Calloway = THE owner, NOT THE workshop manager; Desmond Okafor = THE workshop manager, ..."; §3 "Gerda Hagedorn = THE owner, NOT THE cellar master; ..."; §4 "सुनीता वर्मा = THE owner, NOT THE senior technician; ...". These measured 69/66/69 tokens vs terse identity blocks of 59/55/50. The overrun comes from the restorations (THE/NOT THE/a, MUST NOT sign + object, may sign) and, in §4, the original-script names. The roster format itself cut separators. I dropped the "Roles:" prefix (−3 each) to recover cost.
- (b) STEP C on F-only lines first: §2 header (31 -> 32 including the original-script name 枫林苑小区; M/D saved −4), §2 visits line 21 -> 17, §2 forms line 43 -> 39, §2 fee line 48 -> 45, §2 heating-fee line 22 -> 23 (";" and M/D), §2 checks line 49 -> 36 (STEP A split plus shortening), §3 small-order line 13 -> 13, §4 advance line 44 -> 45 (it also restores "refund full advance"). Net: §2 is now −17 vs terse.
- (c) Safe short carriers used: ≤ < > ≥, →, &, "/" for "per", M/D, 24h ranges.
- (d) Per-restoration token account: see the STEP B table above (item, edit, o200k Δ per line).
- Per section vs terse: §1 +75, §2 −17, §3 +47, §4 +39, total +144.
- Main cost drivers (approximate):
  - who-asks and possessor restorations: §1 insurer +9, §1 release +8, §4 employer +4
  - roster restorations: +10 / +11 / +19
  - approval-verb and noun-repeat restorations: §1 wheel/zip lines +5 / +4, §3 pressing line +23
  - articles R51(1): emergency lines +3 / +5 / +4, couriers +15
  - must on content lists: +7
  - "(unnamed)": +2 ×2
  - "(ab 150)": +3
- **Result: payload 2327 > target 2216 by 111 tokens.** After all F-only cuts I could find without touching facts, the payload is still over. As rule (5) requires, I stopped and am reporting the overrun rather than cutting an R50/R51/R52 restoration, article, possessor, modal or actor.

## Uncertainties
- The original-script names follow the Keep rule: 枫林苑小区, 周建国, and the Devanagari names सुनीता वर्मा/राजेश कपूर/अमन जोशी/पवन मेहता. The terse text had romanized them. I kept the shop name "Neelgiri Mobile Repair" and the brand-like names in Latin, as in the terse text. The cost is small (≈ +5 in total).
- "2015年以前": kept as "before 2015" with no inclusivity marker. 以前 is not in the rules' threshold list.
- §3 "bis 12 Personen" is encoded as ≤12 (read as inclusive for a group size). "ab 150" kept next to the symbol because the rules flag it as ambiguous.
- The bare email address in the Check lines has no "the ... inbox" (+2 each if required).
- "a" on trigger subjects ("if customer writes") and on non-prohibition objects was dropped as carrying no rule.
- R52(5) says to keep the target; it was not met by 111 tokens.
