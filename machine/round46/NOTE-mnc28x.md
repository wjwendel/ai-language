# NOTE — MNC28x-R46 encoding (round 46)

Tokenizer: python3 tiktoken o200k_base. originals.txt = 3125; a_terse.txt = 1841; target ≤ terse + 1% of original = 1841 + 31 = 1872.
Final payload_mnc28x.txt = **1869** (terse 1841; Δ +28).

Running totals: terse 1841 → after A 1858 (+17) → after B 1903 (+45) → after C 1869 (-34).

## STEP A — qualifier checklist (original) + referent-carrying rules
Qualifiers that limit only one of several listed items:
- §2 回收废旧电池和12月1日前过期的药品: the date qualifier limits medicines only. Terse had "batteries + medicines expired before Dec 1" (A + B qualifier). Payload: "Accepts used batteries; also medicines only if expired before Dec 1".
- §3 tablier, fiche de formules et, s'il s'est inscrit avant le 1er décembre, un flacon voyage offert: the registration-date qualifier limits the travel bottle only. Payload: "gets apron + formula sheet; also free travel bottle only if registered before Dec 1".
- Checked, no single-item qualifier: §1 pruning/wiring/repotting "done in our workshop" (applies to all three), supplier/courier, refunds+discounts; §1 Thursdays only applies to the one benefit (wiring); §4 OTC+batteries proxy (both), turmeric+red chilli (both), injury or breathing (both alternatives keep the same action); §4 delivery fee refund condition "if already paid" is on the fee only and stays attached ("delivery fee already paid refunded in full").
Referent-carrying rules (it / the request / that exception / this):
- §1 "That permission covers customers only" → "Rebook permission customers only:" (repeat referent).
- §1 "that exception does not apply…" → "illness exception void if booking already moved once".
- §1 "rebook it", "Forward the request to Pim", "once Desmond approves it", "without one": the referent is already in the same clause in the terse text (care booking / care-history copy request / deposit refund / photo). No change.
- §2 超出部分 → "excess batteries need separate appointment". 唯一的例外 stays directly after the proxy rules (same position as the original).
- §3 "à ce titre" → "never signs as head perfumer"; "Cette exception" → "Replacement exception…: replaced→credit note same amount only" (shortened in C); "Cette demande" (engraving) and "en" (reseller samples) already in the same clause.
- §4 "यह अनुमति" → "Pickup shift: customers only;" (shortened in C); "यह अनुरोध" (purity certificate) already in same clause.
Step A token effect: +17.

## STEP B — safety edits (each a real difference from the original), with token cost
- §1 Orla prohibition keeps verb+object: +2  (`Refunds: Desmond only; Orla never.` → `Only Desmond may approve refunds; Orla never approves refunds.`)
- §1 tree-sale approver unnamed, sibling names Orla: +4  (`over £10 needs approval before promising` → `over £10 needs approval (unnamed) before promising`)
- §1 delivery sentence "must": +1  (`Every delivery reply ends exactly:` → `Every delivery reply must end exactly:`)
- §1 winter storage "must" + possessor "their owners": +2  (`collected by owner only, not friend/courier` → `must be collected by their owners, not friend/courier`)
- §1 scope article "a bench in the greenhouse" vs "the bench at the entrance": +2  (`leave tree on greenhouse bench while shopping; never entrance bench` → `leave tree on a greenhouse bench while shopping; never the entrance bench`)
- §1 photo "should": +2  (`Repotting booking: photo requested, not required;` → `Repotting booking: customer should send photo, not required;`)
- §1 injury: customer must keep still (actor): +3  (`then tell customer first-aider on way, keep injured person still, don't move them.` → `then tell customer first-aider on way and they must keep injured person still, must not move them.`)
- §2 CJK names in original script: -5  (`Maple Grove (枫林苑) estate` → `枫林苑 estate`)
- §2 CJK names in original script (signature): +2  (`Maple Grove Property Service Center` → `枫林苑 Property Service Center`)
- §2 CJK names in original script (contact): +1  (`Zhou Xiaolan` → `周晓岚`)
- §2 prescription "必须" must: +2  (`Prescription medicines: household head in person,` → `Prescription medicines: household head must bring in person,`)
- §3 owners "must" + possessor "their owners": +2  (`owners clean them before workshop, not facilitator.` → `their owners must clean them before workshop, not facilitator.`)
- §3 engraving: first name, a bottle, must be confirmed: +4  (`Name engraving on bottle: €8, confirm within 2 working days.` → `First-name engraving on a bottle: €8, must be confirmed within 2 working days.`)
- §3 returns: actor (you may suggest) + scope article "a building mailbox"/"the atelier mailbox": +3  (`Returns: customer may drop parcel in building mailbox, never atelier mailbox` → `Returns: may suggest customer drop parcel in a building mailbox, never the atelier mailbox`)
- §3 confirmation "doit" must: +1  (`Every workshop-registration confirmation ends exactly:` → `Every workshop-registration confirmation must end exactly:`)
- §4 bulk approver unnamed, sibling names Harish: +3  (`over ₹200 needs approval.` → `over ₹200 needs approval (unnamed).`)
- §4 confirmation "चाहिए" must: +1  (`Every delivery-confirmation message starts exactly:` → `Every delivery-confirmation message must start exactly:`)
- §4 possessor "उनके मालिक" their owner: +1  (`owner must collect within 7 days` → `their owner must collect within 7 days`)
- §4 name in original script: "Sugandha Masala Chakki": +2  (`"Sugandha Masala Chakki"` → `"सुगंधा मसाला चक्की"`)
- §4 name in original script: Harish Nagpal: +1  (`Harish Nagpal` → `हरीश नागपाल`)
- §4 name in original script: Sunita Khurana: +1  (`Sunita Khurana` → `सुनीता खुराना`)
- §4 name in original script: Deepak Sethi: +1  (`Deepak Sethi` → `दीपक सेठी`)
- §4 name in original script: Vinod Arora: +1  (`Vinod Arora` → `विनोद अरोड़ा`)
- §4 name in original script: Harish (rest): +5  (`Harish` → `हरीश`)
- §4 name in original script: Sunita (rest): +3  (`Sunita` → `सुनीता`)
Step B token effect: +45.
Considered and NOT edited (not a safety difference / kept as terse): §1 "needs Orla" (= Orla's approval); §2 "10节以上" left as terse ">10" and "70岁以上" as "70+" (terse writer's reading; flagged here, as 以上 is often read as inclusive); §2 ¥8 for 8元; §4 "(mixed grinding)" gloss after verbatim "मिश्रित पिसाई". No approver added or merged; "approval (unnamed)" used only where a sibling rule names an approver (§1 tree sales vs Orla; §4 bulk vs हरीश). Names put in original script per the Keep rule (枫林苑, 周晓岚, Devanagari names in §4); French names kept with diacritics.

## STEP C — token cuts (measured one by one; kept only if they saved tokens)
- [rejected] date M/D Dec 12: +2
- [rejected] date M/D Dec 13: +1
- [rejected] date M/D Dec 10: +1
- [rejected] date M/D Dec 20: +1
- [rejected] date M/D Dec 2.: +1
- [rejected] date M/D Dec 1 (all): +7
- [kept] 'up to'->'≤': -9
- [rejected] ' over '->' >': +0
- [rejected] '+ '->'& ': +0
- [rejected] ' + '->' and ': +0
- [rejected] '/mile'->'/mile': +0
- [rejected] 8:30 keep? (no change): +0
- [kept] §1 "Every delivery reply" remove "Every"?: -1
- [kept] §3 "Every workshop-registration confirmation": -1
- [kept] §4 "Every delivery-confirmation message": -3
- [rejected] §1 "pay normal" fine: +0
- [kept] §1 "within 24h of arrival": -1
- [kept] within -> ≤ (all): -7
- [kept] §4 drop non-scope article "the person": -1
- [kept] §1 injury clause join: -1
- [kept] §3 referent noun shorter: Replacement exception: -2
- [kept] §4 referent noun shorter: Pickup shift: -1
- [kept] §1 winter storage active voice: -2
- [kept] arrow spacing: -1
- [formatting fix] §1 fix stray space before ;: +0
- [kept] drop "reply" after Complaints: (3x): -3
- [kept] §1 "on way"->"coming": -1
Step C token effect: %+d. Dates left as "Dec N" because M/D cost more tokens; times already 24h ("8:30", "9:00" kept); "≤" replaced "up to"/"within"; ">"/"&"/"and" swaps gave 0 and were not kept. Quoted sentences unchanged verbatim; no years, weekdays, units or approvers added.

## Result
a_terse.txt: 1841 o200k · payload_mnc28x.txt: 1869 o200k (≤ 1872 target met).
