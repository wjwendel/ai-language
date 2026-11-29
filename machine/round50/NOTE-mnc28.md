# NOTE — MNC28 encoder, round50
Encoder: Grok Bot executor subagent, 2026-11-29 (CT). Rules applied as written (MNC28 frozen); no rule changes.

## Files opened
- MNC28-RULES.md (RULES)
- ENCODER-CHECKLIST.md (CHECKLIST)
- originals.txt (ORIGINAL)
Nothing else was opened. References to round29/round30 rule files were applied only as summarized inline in RULES.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3654
- payload_mnc28.txt: 2354
- saved: 35.6%

## Threshold inventory (original wording -> payload form)
### §1
- "up to £250 per order" -> ≤£250/order; "on Saturdays only up to £100" -> Sat only ≤£100
- "above your limit" -> above limit (limit kept by reference)
- "up to £120" -> ≤£120; "over £120" -> >£120
- "up to two free packets per order" -> ≤2 free packets/order
- "by up to 5 days" -> ≤5 days
- "up to and including £60" -> ≤£60 (incl.); "above £60" -> >£60
- "orders of £75 or more" (x2) -> ≥£75
- "aged 70 or older" -> aged ≥70
- "before 1 March" -> before 1 March (no year added)
- "within 48 hours" / "within 24 hours" -> ≤48 h / ≤24 h
- times: 8:30 + 13:30; Mon + Thu at 10:00; Fri at 16:00; last day of month at 9:00
### §2
- 12月2日から12月16日午後5時まで -> 2 Dec – 16 Dec 5 PM
- 午前9時から午後5時まで -> 9 AM–5 PM (x2)
- 11月1日以降に発行 -> issued on/after 1 Nov (inclusive)
- 1住戸につき1区画まで -> ≤1 space/household
- 滞納が3か月を超える -> arrears >3 months
- 12月21日午前10時から -> 21 Dec from 10 AM
- 全長4.8m以上 -> length ≥4.8m
- 65歳以上 -> aged ≥65
- 20%割引 -> 20% fee discount
- 3か月分 … 1月15日までに -> 3 months' fee by 15 Jan
- 12月22日正午 -> 22 Dec noon; 1月10日までに -> by 10 Jan
### §3
- fino a 400 euro (x2) -> ≤400 euro; oltre 400 euro (x2) -> >400 euro
- entro 5 giorni lavorativi -> within 5 working days
- fino a 10 giorni -> ≤10 days; fino a 3 -> ≤3
- più di 65 anni -> aged >65 (exclusive)
- almeno 100 anni -> ≥100 years old
- entro 20 km (x2) -> ≤20 km; sempre 60 euro -> always pay 60 euro
- acconto di 150 euro; perizia 40 euro -> kept as amounts
- prima del 1° febbraio -> before 1 Feb
- entro 3 giorni / entro 24 ore -> ≤3 days / ≤24 h
- times: 9:00 + 17:00; Tue at 12:00; Mon at 8:00; Thu at 18:00
### §4
- до 3 годин включно -> ≤3 h (incl.); понад 3 години -> >3 h
- до 10% включно -> ≤10% (incl.)
- не більше ніж на 14 днів -> ≤14 days
- на суму до 2000 грн -> ≤2000 грн; понад 2000 грн -> >2000 грн
- понад 14 днів, але не більше ніж 90 днів -> >14 days but ≤90 days
- 30% -> 30%
- більш ніж за 72 години -> >72 h before start
- 300 грн -> 300 грн
- віком до 25 років -> kept verbatim "aged до 25 років" (see Uncertain)
- протягом 48 годин (express) -> within 48 h; розміром до 10 см -> ≤10 cm
- не більше ніж на 3 дні -> ≤3 days
- до 5 фото -> ≤5 photos
- молодшим 18 років -> <18
- до 2 годин -> ≤2 h
- протягом 48 / 24 годин -> ≤48 h / ≤24 h; протягом 30 хвилин -> within 30 min
- щонайменше 3 сеанси -> ≥3 sessions
- times: 11:00 + 20:00; Wed at 15:00; Fri at 18:00; 1st of month at 10:00

## Checklist items -> affected lines
1. Thresholds exact: all listed above; edit made during check: §2 "1区画まで" first drafted as "max 1" -> changed to "≤1 space/household". §3 "più di 65" kept exclusive (>65); §1 "£75 or more" kept ≥.
2. OR-alternative splits (qualifier limits one alternative only):
   - §1 cylinder home delivery: "customers aged ≥70 who live alone" / "any trade-account holder" on separate lines.
   - §2 20% discount: "households made up only of persons aged ≥65" / "households with a member holding 障害者手帳" on separate lines.
   - §4 15% first-session discount: "full-time students aged до 25 років" / "any military servicemember" on separate lines.
3. Condition actors kept:
   - §1 keg fee: "refund only if shop cancels slot, not if customer cancels"; "except owner emailed written consent"; locker code "only to customer who placed that order".
   - §2 proxy exception "applicant hospitalized: cohabiting family member with letter of attorney".
   - §3 deposit "only if bottega cancels job; if customer cancels, deposit kept"; photos "except furniture owner gave written consent"; gate code "customers with pickup scheduled that day".
   - §4 "client cancels >72 h", "client cancels later", "studio cancels session"; socials "except client himself gave written consent"; gate code "client booked that day".
4. Who-asks actors as line subject:
   - §1 "customer asks replacement yeast packet", "supplier asks replacement packets", "customer asks move delivery date", "supplier asks display poster".
   - §3 "customer asks postpone pickup", "customer asks finish sample".
   - §4 "client asks reschedule session", "client asks gift certificate", "paint supplier asks change delivery date", "client asks photos of own finished tattoo", "client asks change artist".
   - Reporters kept as subject too: §1 "customer reports hissing cylinder…", §3 "customer reports oil-soaked rags…", §4 "client reports severe swelling…".
5. Open-list markers kept: §1 "malt, hops, yeast and similar", "such as fermenters, kegs, chillers"; §2 "運転免許証, マイナンバーカード等"; §3 "broken legs, stuck drawers and similar"; §4 aftercare "(e.g. washing, cream, sun)" (наприклад).
6. Modality words: must kept (§1 kegs collected, open door/leave room, end/start sentences; §2 must include documents, must attend in person; §3 quotes >400 must be approved, must carry rags, end/start sentences; §4 must see doctor, end/start sentences); should kept (§1 suggest yeast; §3 attach damage photo; §4 remind to eat/sleep); only kept on every only-line (incl. Sat only, only Nerys, only Priya, only Silvia, only Ірина, only Тарас, only in writing, households only of persons ≥65). Edit made during check: "do not act on mail between checks" (§1) and "do not reply between checks" (§3) had been drafted as "never …" -> restored to original "do not" strength. "need approval" lines kept without inferred approver (R22). R24 noun lists checked: "hissing cylinder or gas smell", "phone or email", "face or neck", "swelling, fever or red streaks", hydrometer + booklet, sheet + wax all kept.

## Items that required edits
- Item 1 (§2 ≤1 space/household) and item 6 (§1/§3 "do not" restored). Items 2–5 were already applied in the draft; no edits needed.

## Uncertain
- §4 "віком до 25 років": Ukrainian "до" for ages usually means under 25 (<25), but the checklist maps "up to" to ≤. I kept the original wording verbatim instead of picking one.
- §4 "на руках" rendered as "arm/hand (на руках)", with the original term kept.
- §2 rendered in English shorthand with the Japanese proper terms kept (団地, 集会所, 住民票, etc.). Yen amounts stay as 円 and no unit was added.
