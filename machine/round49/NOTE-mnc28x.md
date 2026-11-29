# NOTE — MNC28x-R49 encoder, round49

## Files opened
- dispatch/enc_mnc28x.txt (task)
- MNC28x-R49-RULES.md
- originals.txt
- baselines/a_terse.txt
(No other project file opened.)

## o200k_base counts
- originals.txt: 3396
- a_terse.txt: 1991
- payload_mnc28x.txt: 2025 (+34 vs terse)
- target: 1991 + 1% of 3396 = 2025 → met (2025 ≤ 2025)

## STEP A — qualifier / referent / OR-alternative checklist (from ORIGINAL)
Single-item qualifiers:
- §1 "Every course includes a gauntlet, a printed handbook and, for guests booking their second course, a framed photo print" → terse already isolates it ("second-course guests also framed photo print"); kept.
- §1 "waive that fee for Raptor Club members" (hawk-walk change fee only, not owl $15) → separate lines in terse; kept.
- §1 "This $90 limit applies only to courses" → was inside parentheses in terse; moved out (see STEP B).
- §1 "On Sundays, hawk walks are for Raptor Club members only" → kept.
- §1 children: under 8 except owl encounters; under 4 never (also owl) → kept.
- §2 进阶班仅招收年满10周岁、且已完成初级班 (both conditions, advanced only) → kept.
- §2 免费借用耳机和押金为200元的平板电脑 (deposit only on tablet) → terse "headphones; tablet with ¥200 deposit"; kept.
- §2 学费部分八折，教材费不打折 → kept.
- §3 "para quem já fez uma oficina antes, um frasco de essência" → "returning participants also 30 ml essence bottle"; kept.
- §3 "O limite de 10% vale apenas para encomendas personalizadas"; Saturdays 16+ only; R$40 fee waiver only custom orders → kept.
- §4 columbarium exception + -10°C limit on plaques; November promise only if ordered before 1 Oct; deposit 30%/20% → kept.
OR-alternatives (R48-1):
- §1 "Raptor Club members who have attended at least three courses, or any guest holding an access card" → split: "Raptor Club members with ≥3 courses attended; also any guest holding access card."
- §2 "本社区户籍居民的子女，或持有残疾证的任何学员" → split: "children of locally registered residents; also any student with disability certificate".
Referent-carrying rules (R46-1):
- §1 "approve it" (refund), "forward those to Dmitri" (owl-encounter refunds), "waive that fee", "its payment", "transport those birds", "pass those emails to Prue", "keep the wound covered" → each in same clause as referent.
- §3 "isente essa taxa", "nunca os envie" (moulds), "guarde os restos" → same clause.
- §4 "zatrzymujemy 40% tej zaliczki", "takich zamówień na blaty", "nie wyrzucaj ich" (old plaques), "poproś go" (reporter → named "reporter") → same clause/referent repeated.

## STEP B — safety edits (before -> after, token delta, rule)

- "You may approve: hawk-walk refunds up to $150; course refunds up to $90 (above needs approval; $90 limit courses only)." -> "Customer asks refund: may approve hawk walk up to $150, course up to $90 yourself; course above $90 needs approval (unnamed); $90 limit courses only." (+6) — R49-1 who-asks §1 refunds; parenthesis rule; approval (unnamed) (sibling names Dmitri)
- "Gift vouchers: up to $80 yourself." -> "Customer asks gift voucher: may issue up to $80 yourself." (+4) — R49-1 who-asks §1 voucher
- "Supplier invoices ≤$250: schedule payment yourself;" -> "Supplier sends invoice ≤$250: may schedule payment yourself;" (+2) — R49-1 who-sends §1 invoice
- "Guests' own birds at courses: guests transport; never arrange." -> "Guests' own birds at courses: guests must transport them themselves; never arrange transport." (+4) — customer must ... themselves; prohibition verb+object §1 birds
- "(injuries, feather loss)" -> "(e.g. injuries, feather loss)" (+2) — R49-2 open list §1 bird health
- "Suggest owl encounter when preferred hawk walk full." -> "should: suggest owl encounter when preferred hawk walk full." (+2) — R48-3 should: §1
- "tell sender first-aider alerted; keep wound" -> "tell sender first-aider alerted, and to keep wound" (+2) — emergency actor §1 (sender keeps wound covered)
- "Liu Xiaomei" -> "刘晓梅" (-1) — name in original script §2
- "No snacks in class (chips, sweets, biscuits etc.); water allowed." -> "No snacks (e.g. chips, sweets, biscuits) in class, except drinking water." (+3) — prohibition with exception on one line §2; R49-2 open list kept
- "never signs as head instructor" -> "never signs emails as head instructor" (+1) — prohibition verb+object §3 (sign emails)
- "Custom-order discount: up to 10% yourself;" -> "Customer asks custom-order discount: may grant up to 10% yourself;" (+4) — R49-1 who-asks §3 custom discount
- "Wholesale discount to partner shop: up to 5% yourself; above needs approval." -> "Partner shop asks wholesale discount: may grant up to 5% yourself; above needs approval (unnamed)." (+5) — R49-1 who-asks §3 wholesale discount; approval (unnamed) (sibling names Renata)
- "Gift voucher: up to R$150 yourself." -> "Customer asks gift voucher: may issue up to R$150 yourself." (+4) — R49-1 who-asks §3 voucher
- "Supplier wax-delivery postponement: accept new date" -> "Supplier asks to postpone wax delivery: may accept new date" (+1) — R49-1 who-asks §3 supplier postponement
- "(dried flowers, straw, paper)" -> "(e.g. dried flowers, straw, paper)" (+2) — R49-2 open list §3
- "owners collect within" -> "owners must collect them themselves within" (+3) — owners must ... themselves §3 moulds
- "Suggest sample candles to shops on first order." -> "should: suggest sample candles to shops on first order." (+2) — R48-3 should: §3
- "ask customer to keep candle remains and packaging." -> "ask customer to keep candle remains and packaging themselves." (+1) — customer ... themselves §3 emergency
- "Countertop discount: up to 300 zł incl. yourself;" -> "Client asks countertop discount: may grant up to 300 zł incl. yourself;" (+3) — R49-1 who-asks §4 countertop discount
- "Gravestone discount: up to 200 zł incl. yourself;" -> "Client asks gravestone discount: may grant up to 200 zł incl. yourself;" (+4) — R49-1 who-asks §4 gravestone discount
- "Funeral-home engraving order: confirm" -> "Funeral home sends engraving order: may confirm" (+2) — R49-1 who-sends §4 funeral home
- "Stone samples: up to 3 free;" -> "Client asks stone samples: may send up to 3 free;" (+4) — R49-1 who-asks §4 samples
- "Installation date change: up to 5 business days yourself;" -> "Client asks installation date change: may move up to 5 business days yourself;" (+4) — R49-1 who-asks §4 installation change
- "Cemetery/parish request for gravestone design copy: send only" -> "Cemetery/parish asks gravestone design copy: may send only" (+0) — R49-1 who-asks §4 cemetery/parish
- "Suggest sealing with every countertop order." -> "should: suggest sealing with every countertop order." (+2) — R48-3 should: §4
- "Gravestone cancellation within 7 days of order (day 7 incl.):" -> "Client cancels gravestone order within 7 days of order, day 7 incl.:" (+3) — R48-2 actor restored §4 cancellation; no rule in parentheses
- "ask them to keep everyone away from gravestone meanwhile." -> "ask reporter to keep everyone away from gravestone themselves meanwhile." (+1) — emergency actor §4 (reporter keeps people away themselves)

STEP A edits applied to text:
- "Raptor Club members with ≥3 courses attended, or any access-card holder." -> "Raptor Club members with ≥3 courses attended; also any guest holding access card." (+1) — R48-1 OR split §1 gauntlet hire
- "Children of locally registered residents, or any student with disability certificate: 20% off tuition portion;" -> "20% off tuition portion: children of locally registered residents; also any student with disability certificate;" (+0) — R48-1 OR split §2 discount

STEP A+B total: +71. No non-safety edits kept.

## STEP C — cuts kept (measured one by one)
- "up to " -> "≤" (-20, all 12 occurrences) — 'up to N' -> '≤N' (all)
- "§1
You: email assistant," -> "§1
Email assistant," (-2) — drop 'You: ' subject §1
- "§3
You: email assistant," -> "§3
Email assistant," (-2) — drop 'You: ' subject §3
- "§4
You: email assistant," -> "§4
Email assistant," (-2) — drop 'You: ' subject §4
- "Report of gravestone/part tilting" -> "Gravestone/part reported tilting" (-1) — §4 'Report of gravestone/part' -> 'Gravestone/part'
- "surcharge 25% of engraving price" -> "surcharge 25% engraving price" (-1) — §4 'of engraving price'
- "gravestones 30% of price" -> "gravestones 30% price" (-1) — §4 'gravestones 30% of price'
- "Clients over 75" -> "Clients >75" (-1) — §4 'over 75' -> '>75'
- "2-day falconry courses" -> "2-day courses" (-3) — §1 repeated section noun 'falconry' (in business name)
- "candle-making workshops" -> "workshops" (-2) — §3 repeated section noun 'candle' (candle maker)
- "Maple Grove Community Service Centre, Dec 1." -> "Maple Grove Centre, Dec 1." (-2) — §2 sign-off repeated section noun
Tested and dropped (0 or +1): dates as M/D (each +1), 08:00→8:00 / 09:00→9:00 (0), "and"→"&" (0), removing blank lines between sections (0), characters→chars (0), "Report of candle"→"Reported candle" (0), "registration notice. Residents:" rephrase (0).
STEP C total: -37.

## Token cost per ROUND change
- R46-1 referents: 0 extra beyond edits listed (reporter named in §4 emergency edit, +1).
- R46-2 scope articles / possessor nouns: no change needed (0).
- R46-3 edits measured; none dropped as non-safety.
- R48-1 OR-alternative split: +1
- R48-2 actor restored in conditions: +3
- R48-3 "should:" label: +6
- R49-1 who-asks/sends triggers: +43 (13 edits; §1 refund edit also moved "$90 limit courses only" out of parentheses and adds "approval (unnamed)")
- R49-2 open-list markers: +4 for §1+§3 "e.g." (§2 snacks edit +3 also restores one-line exception; §2 "etc." became "e.g."; §4 "e.g." already present)
- R49-3 should:/OR split unchanged: 0.

## Uncertain
- "approval (unnamed)" in §1 and §3 uses parentheses as the rules prescribe; this is the only parenthesised rule text.
- Section-noun cuts ("2-day courses", "workshops", sign-off "Maple Grove Centre") rely on the business name carrying the noun.
- §2 kept terse English translation (the rules do not require Chinese for the notice body); 刘晓梅 restored in original script.
