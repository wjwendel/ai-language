# NOTE — MNC28 encoder, round52

## Files opened
- MNC28-RULES.md, ENCODER-CHECKLIST.md, originals.txt (read only these; nothing else in round52 or other folders; rule references to round29/round30 applied as summarized inline in MNC28-RULES.md).
- Written: payload_mnc28.txt, NOTE-mnc28.md.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3294
- payload_mnc28.txt: 2392
- saved: 902 tokens = 27.4%

## Threshold inventory
### §1 (English)
- "up to and including 60 per case" -> "≤60/case"
- "a wheel quote above 60" -> ">60"
- "only if they are under 45 per bag" -> "only if <45/bag"
- "45 or more" -> "≥45"
- "up to 10%" -> "≤10%"; "up to 5%, never more" -> "≤5%, never more"
- "at least 48 hours before" -> "≥48 h before"
- "2 per day ... 30 days after" -> "2/day starts 30 days after"
- "aged 70 or older" -> "aged ≥70"
- "more than 90 days" -> ">90 days"
- "within 1 working day" -> "≤1 working day"; "within 4 hours of reading it" -> "≤4 h of reading it"
- "within 15 minutes" -> "≤15 min"
- deposit "20", voucher "10" kept unitless (no currency added, R23)
### §2 (Chinese)
- "2015年以前安装的" (only manifolds) -> "only if installed <2015"
- "9:00至17:00" -> "9:00-17:00"
- "只能提交1份" -> "only 1"; "最多可以选择3个" -> "≤3 visit slots"; "最多...3次" -> "≤3 visits"
- "每次30元" -> "30元/visit"
- "70岁以上" -> "≥70" (以上 = inclusive per checklist item 1)
- "超过5组" -> ">5 radiator groups"; "每组另收8元" -> "+8元 per extra group"
- "室温不满18℃" -> "<18℃"
- "每平方米26元" -> "26元/m²"
- "11月30日（含）前" -> "≤11月30日 (inclusive)"; "95折" kept verbatim
- "24小时" -> "24 h"
### §3 (German)
- "bis einschließlich 400 kg" -> "≤400 kg"; "über 400 kg" -> ">400 kg"
- "unter 150 Litern" -> "<150 L"; "ab 150 Litern" -> "≥150 L"
- "unter 80 kg" -> "<80 kg"; "pauschal 25 Euro" -> "flat 25 Euro"
- "vor dem 1. September" -> "before 1 September" (no year added)
- "mehr als 5 Aufträgen" -> ">5 orders"
- "bis zu 50 Kartons" -> "≤50 cartons"
- "Gruppen bis 12 Personen" -> "groups ≤12 people"
- "mindestens 3 Tage vor" -> "≥3 days before"
- "innerhalb von 10 Tagen" -> "≤10 days"; "2 Euro pro Tag" -> "2 Euro/day"
- "innerhalb von 24 Stunden" -> "≤24 h"; "bis 12:00 Uhr am nächsten Werktag" -> "by 12:00 next working day"
- "innerhalb von 30 Minuten" -> "≤30 min"
### §4 (Hindi)
- "₹3000 या उससे कम" -> "≤₹3000"; "₹3000 से ऊपर" -> ">₹3000"
- "₹1500 से अधिक" -> ">₹1500"
- "50% अग्रिम" -> "50% ... in advance"; "20% जाँच शुल्क" -> "20%-of-estimate inspection fee"
- "अधिकतम 3 दिन" -> "≤3 days"
- "60 वर्ष या उससे अधिक" -> "aged ≥60"; "10% छूट" -> "10% off"
- "30 दिन की वारंटी" -> "30-day warranty"
- "6 घंटे के भीतर" -> "≤6 h"; "2 कार्य-दिवसों के भीतर" -> "≤2 working days"
- "20 मिनट के भीतर" -> "≤20 min"; data backup "₹500" kept

## Checklist items -> affected lines
1. Thresholds exact: all lines in the inventory above. Inclusive/exclusive checked line by line; notable: 以上 -> ≥70 (§2), 以前 -> <2015 (§2), "ab 150" -> ≥150 (§3), "या उससे कम" -> ≤ (§4). No change needed on final check.
2. OR-alternative splits (edits applied):
   - §1 release: "released only to its owner" / "or released only to a person holding owner's signed collection slip".
   - §1 storage waiver: "waived for customers aged ≥70 who booked by phone" / "waived for anyone whose collection was delayed by a hospital stay" (age + phone scope only the first).
   - §2 inspection: radiators vs manifolds split; "manifolds: only if installed <2015" / "radiators: may apply whatever install date".
   - §2 fee waiver: "free: households made up only of elderly aged ≥70" / "free: households with someone temporarily mobility-limited by injury or illness".
   - §3 press order contents: "every press order incl washing + pressing" / "pasteurizing at no extra charge: for customers who booked before 1 September" (date scopes only pasteurizing).
   - §4 release: "returned only to their owners" / "or returned only to a person bringing owner's signed letter + own ID card".
3. Condition actors kept: §1 "only if customer cancels", "if Kestrel cancels", "except customer asked in writing"; §3 "only if customer cancels", "if Mosterei cancels", "except all involved customers chose ..."; §4 "customer cancels after inspection", "shop cancels because part unavailable", "except customer gave written permission themselves", "except राजेश signed water-damage report". No edits needed on final check.
4. Who-asks actors as line subject: §1 "customer asks discount: may give ≤10%", "travel agency asks discount for one of its clients: may give ≤5%", "customer's own travel insurer asks repair report ...: may send it to insurer"; §2 "resident with room temp <18℃ during trial: may apply 1 free re-test"; §3 "customer asks to reschedule press date: may reschedule once, free", "reseller asks juice for resale: may commit ≤50 cartons"; §4 "customer asks loaner phone: may give loaner ≤3 days", "customer's own employer asks repair bill ...: may send bill copy to that employer". No "on request" forms used.
5. Open-list markers kept: §2 "e.g. leaks, noises, loose valves 等"; §3 "e.g. stones, branches or plastic pieces"; §4 "e.g. whether shop kept a copy of photos or contacts", "e.g. tile floor". Also "incl history or price/value questions" (§1, §3) kept as inclusive.
6. Modality words: must kept (§1 never answer from bookings inbox, quote/reminder sentences, customer must move case; §2 form must include, adult must be home; §3 Till must approve, customers must take crates back, juice must be collected, confirmation/cancellation sentences, customer must put bottles in cool room; §4 message sentences, customer must switch off phone); should kept (§1 backup slot, §3 recommend washing fruit); only kept (§1 Desmond signs, zip <45, limits only wheels+zips, release; §2 1 form, forms only to 服务中心, complaints only on weekends, notice only on east gate; §3 Till signs, 400 kg only press, only binding price list, deposit refund; §4 राजेश signs, limits only screen+battery, release, back counter only (ही), discount only Tuesday); may/may not kept (§1 concierge "may not collect it, except with that slip"; "On Saturdays you may not approve" -> "Sat: never approve"); §2 "请拨打" -> "please call" (not turned into must). R24: listed nouns kept ("complaints and inquiries", "injury or illness", "photos or contacts", "locker code or alarm code", "history or price/value", "overheating, smoking or swelling").

## Items that required edits vs a plain compression
- Items 1, 2, 4, 5, 6 shaped lines during encoding (listed above); final pass against ORIGINAL found no further differences.
