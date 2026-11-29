# NOTE — MNC28x-R47 encode (rules unchanged from R46)
o200k_base: originals.txt 3300 | a_terse.txt 2104 | payload_mnc28x.txt 2086 (−18). Target ≤ 2104 + 33 (1% of 3300) = 2137 → met.
Per section terse→payload (before final reverts): §1 568→573, §2 275→279, §3 621→612, §4 640→636; final reverts (−14) took it to 2086.

## Threshold inventory (original wording → reading → payload)
§1: "up to and including 45 dollars" incl → ≤$45 | "over 45 dollars" excl → >$45 | "under 30 dollars" excl → <$30 | "30 dollars or more" incl → ≥$30 | "fewer than 2 flushes" excl → <2 | "within 6 weeks" → within 6 weeks | "at least 8 weeks" incl → ≥8 | "at least 48 hours" incl → ≥48h | "more than 72 hours" excl → >72h | "12 or more guests" incl → ≥12 | "under 8" excl → <8 | "aged 18 or older" incl → ≥18 | "within 4 hours", "within 2 days" (deadlines, kept).
§2: 2メートル以下 incl → ≤2 m | 2メートルを超える excl → >2 m | 15センチ未満 excl → <15 cm | 12月15日以降 incl → "Dec 15 or later" | 75歳以上 incl → ≥75 | 12月20日まで / 12月22日まで (deadlines "by") | 1世帯3袋まで incl → ≤3 bags/household | 午前8時30分までに → by 8:30 AM.
§3: "bis einschließlich 40 Euro" incl → ≤€40 | "höherer Nachlass" excl → >€40 | "unter 25 Euro" excl → <€25 | "25 Euro oder mehr" incl → ≥€25 | "über 12 Raummeter" excl → >12 | "ab 3 Raummetern" incl → ≥3 | "ab 5 Raummetern" incl → ≥5 | "über 20 Prozent" excl → >20% | "mindestens 3 Wintern" incl → ≥3 | "bis zu 1 Raummeter" incl → ≤1 | "vor 8:00 Uhr" excl → before 8:00 | "höchstens 2 Raummeter" incl → ≤2 | "innerhalb von 4 Stunden"; "bis spätestens 18:00".
§4: "до 1500 рублей включительно" incl → ≤1,500 | "больше 1500" excl → >1,500 | "меньше 1000" excl → <1,000 | "от 1000 и выше" incl → ≥1,000 | "12 лет и младше" incl → ≤12 | "младше 6 лет" excl → <6 | "на два дня и более" incl → ≥2 days | "за 24 часа или более" incl → ≥24h | "менее чем за 24 часа" excl → <24h | "более чем на 14 дней" excl → >14 | "10 человек и больше" incl → ≥10 | "в течение 3 часов"; "до 12:00 следующего дня".
No inclusive/exclusive flips found in terse; terse "Over/under/N+" forms were rewritten to the symbol forms above (all token-neutral or saving except where noted).

## STEP A — qualifier checklist + referents
1. §1 cider "for guests aged 18 or older" qualifies only cider (terse listed it in a 3-item list): → "Each tour includes tasting plate + printed growing guide; guests ≥18 also get glass of mushroom cider." (+1)
2. §1 "only grow-kit replacements" limit vs credit notes — already split; kept.
3. §1 "Thursday delivery" only for standing-order restaurants — exception kept in same line. 
4. §2 "bought Dec 15 or later" qualifies only wooden stands, not plant pots (terse "Plant pots, and wooden stands bought…" ambiguous): → "Plant pots may go out with tree; wooden stands may too, only if bought Dec 15 or later." (+4)
5. §2 "only people ≥75" qualifies household; injury/illness alternative kept as separate "or" clause.
6. §3 tarp only for orders ≥5 — split clause kept ("orders ≥5 m³ also get tarp").
7. §3 "€40 limit doesn't apply" to property management — kept as own line.
8. §4 free helmet only for kids <6; kids' set price only for ≤12 — separate clauses kept.
Referents: §1 "forward the request" → "forward request to Theo" (+1, same clause as "Supplier asks"); §1 "confirm its usual Thursday delivery" kept with "restaurant with standing order"; §3 "jede solche Anfrage" → "forward every such discount request to Jürgen"; §3 "solche Anfragen" (orders >12) → "forward such orders to Sabine"; §3 supplier "die Anfrage" → "forward request to Sabine"; §4 instructor "перешлите запрос" → "forward request to Olga"; §1 tours inbox "it" stays in same sentence; "This limit"/"Limit applies…" lines sit directly after their limit.

## STEP B — safety edits (cost each)
- §1 credit note ≥$30 approver unnamed while siblings name Dana → "approval (unnamed)" (+4 incl. symbol change).
- §1 "never confirm a delivery while the head grower has announced a harvest hold": prohibition lost object + one-line exception → "Never promise fresh-mushroom delivery date, except restaurant with standing order: may confirm its usual Thursday delivery; even then never confirm delivery while head grower has announced harvest hold." (+7)
- §1 "must be taken back by the restaurant itself" → "restaurant must take back itself" (+1).
- §1 invoice to customer is permission "may send directly" (+1).
- §1 "a growing room" (original article; terse "one") (0).
- §2 CJK names restored to original script: 石田 美咲 (+1), 石田 (questions), 大森 健一 (0), 緑ヶ丘公園 (+1), 緑ヶ丘三丁目町内会 (−1).
- §3 "muss der Kunde selbst zurückstellen" → "customer must return them themselves" (+2).
- §3 scope article "vor einer Einfahrt des Grundstücks" → "in front of a driveway of the property" (+3).
- §3 emergency "dass sie selbst … fernhalten muss" → "…away from vehicle themselves" (+1).
- §3 quoted sentences restored to original „…" quotes (0).
- §3 "Nimm keine Bestellungen über 12 Raummeter an" verb kept "Don't accept orders >12 stacked m³" (−1 incl. symbol).
- §4 compensation ≥1,000 approver unnamed while sibling discount names Olga → "approval (unnamed)" (+4).
- §4 emergency "он сам должен оставаться" → "customer must stay with injured person themselves" (+1).
- §4 "Не принимайте бронь…" prohibition verb+object restored → "Never accept bookings >14 days ahead for groups ≥10." (−2).
- §4 prepaid-model rule put as one-line "never X, except Y; even after prepayment never …" (0/±0).
- Dropped as non-safety (R46 add. 3): "Only owner may change"/"may declare"/"may write off" (reverted, −1 each ×4); "Groups ≥12 guests" (reverted, −1).
Step B net ≈ +31 tokens.

## STEP C — token cuts (kept only if saving)
Threshold symbols: Over $45→>$45 −1; under $30→<$30 −1; Fewer than 2→<2 −3; under 8→<8 −1; Over 2 m→>2 m −1; trunk <15 cm −2; up to and including €40→≤€40 −3 (">€40 →" vs "More →" +2, kept for explicitness of exclusive threshold); over 20%→>20% −1; up to 1→≤1 −2; up to and including 1,500→≤1,500 −4; Over 1,500→>1,500 −1; Kids 12 and under→≤12 −2; under 6→<6 −1; Under 24h→<24h −1; max 3 bags per household→≤3 bags/household 0.
Times: §2 "10:00–16:00"→"10–16" −4; "10:00–12:00"→"10–12" −4 (ranges, unambiguous). Inbox check times "8:00/14:00", "9:00/17:00", "7:30/13:00" kept (bare numbers could read as counts).
Dates: M/D tested and REJECTED (12/27, 1/5 +2 vs "Dec 27, Jan 5"; 12/20, 12/15, 12/22, 1/18 each +1) → month-name form kept, no years/weekdays added.
Net Step C ≈ −49 tokens. Final: 2104 → 2086.
