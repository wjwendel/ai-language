# NOTE — MNC28x-R48 encoder, round 48

Files opened: MNC28x-R48-RULES.md, originals.txt, baselines/a_terse.txt only. Tokenizer: python3 tiktoken o200k_base.

## Counts
- originals.txt: 3576
- a_terse.txt: 1977
- payload_mnc28x.txt: 2007 (+30 vs terse; target ≤ 1977 + 1% of 3576 ≈ 2013 → met)

## STEP A — qualifier / OR-alternative / referent checklist (token effect total +9)

Single-item qualifiers and OR-alternatives in the original:
- §1 loyalty discount: 'returning guests who have completed at least 3 treks, OR any guest whose birthday falls on the trek day' — returning/≥3 only scopes alt 1 → 'returning guests with ≥3 completed treks; also any guest whose birthday is trek day' (+6, also folded into prohibition 'Never give discount yourself, except $10 loyalty discount')
- §1 'for guests on the sunset trek, a head torch' — only the torch; terse already 'sunset-trek guests also head torch' (0)
- §1 '$60 limit applies only to refunds' — terse ok (0)
- §1 'never post it, unless owner paid $8 postage in advance' — terse ok (0)
- §2 'lost cards, and cards broken after 11월 1일' — date scopes only broken cards → 'lost cards; also cards broken after Nov 1' (0)
- §2 '만 75세 이상인 사람만으로 구성된 세대, 또는 거동이 어려운 사람이 있는 세대' — 'only/≥75' scopes alt 1 → 'households where all are ≥75; also households with someone who has difficulty moving due to fracture, surgery etc.' (+3; also fixes terse 'immobile', which narrowed 거동이 어려운)
- §2 free cards 'only for households returning old card' — see STEP B actor fix
- §3 'for 10-session-pack clients, a master copy on cassette' — terse ok (0)
- §3 2-hr limit only recording; 10-pack cancel benefit not mixing — terse ok (0)
- §4 setup fee 600 TL only 'residential customers' generators >10 kVA' — terse 'residential, generators >10 kVA: 600 TL' kept (0)
- §4 construction-firm extension exception only for earthquake/flood-zone firms — terse ok (0)
Referent-carrying rules (kept in same clause as referent): §1 'that fee is waived' ($15 fee, same clause), 'it goes to' (loyalty discount), 'never post it' (lost property), 'log it' (paddock gate damage); §2 '이 요금' (60 won/kg, same clause), '이 방문 교체' (home visit, same sentence); §3 'esa ventaja' (10-pack cancel, same clause), 'the studio keeps the deposit' ('studio keeps it' same clause), 'pedir que se le envíen' (multitracks, 'request them' same clause); §4 'bunu aşan' (late-delivery discount), 'bu değişikliği' (delivery-time change), 'bunları' (cables/adapters) — all same clause.

## STEP B — safety edits (each measured; total)

- §1 role NOT out of parentheses: 'Head guide: Callum Rusk (not farm manager). Deacon Morrow: guide, not head guide;' → 'Head guide: Callum Rusk, NOT farm manager. Deacon Morrow: guide, not THE head guide;' (+1)
- §1 unnamed refund approver next to named siblings: '>$60 needs approval.' → '>$60 needs approval (unnamed).' (+3)
- §1 fee waiver actor restored (R48-2): 'waived only with doctor's note.' → 'waived only if guest sends doctor's note.' (+2)
- §1 under-5 prohibition keeps verb+object: 'under-5s never, even private.' → 'under-5s never lead one, even on private trek.' (+4)
- §1 lost property 'must': 'owner collects in person' → 'owner must collect in person' (+1)
- §1 required sentences keep must: 'Booking confirmations end:' → 'Every booking confirmation must end:' (+2)
- §1 required sentences keep must (refund): 'Refund emails start:' → 'Every refund email must start:' (+2)
- §1 should: label (R48-3); 'self-described' -> guests who say they are: 'Suggest sunrise trek to self-described photographers.' → 'should: suggest sunrise trek to guests who say they are photographers.' (+5)
- §2 free-card condition actor restored (R48-2): 'only if old card returned.' → 'only if household returns old card.' (+1)
- §2 CJK names in original script: 'facilities manager Oh Jeong-min (02-555-0183), not residents' council chair Kim Ha-neul.' → 'facilities manager 오정민 02-555-0183, not residents' council chair 김하늘.' (-2)
- §3 role NOT out of parentheses + THE: 'Head sound engineer: Martín Ocaña (not manager). Iker Salas: sound tech, not head engineer;' → 'Head sound engineer: Martín Ocaña, NOT manager. Iker Salas: sound tech, not THE head engineer;' (+1)
- §3 unnamed discount approver next to named siblings: 'more needs approval.' → 'more needs approval (unnamed).' (+3)
- §3 deposit-forfeit actor restored: '<7 days, studio keeps it.' → 'client cancels <7 days: studio keeps it.' (+3)
- §3 same-day prohibition verb+object: 'No same-day bookings unless session ≤2 hr; never same-day in Sala Grande.' → 'Never accept same-day booking, except session ≤2 hr; even then never accept same-day booking in Sala Grande.' (+6)
- §3 scope articles a/the on mics: 'Broken Sala Pequeña mic: log in fault sheet. Broken Sala Grande tube mic:' → 'Broken mic in Sala Pequeña: log in fault sheet. Broken THE Sala Grande tube mic:' (+2)
- §3 should: label: 'Remind bands to arrive 15 min early.' → 'should: remind bands to arrive 15 min before session.' (+2)
- §3 required sentences must: 'Booking confirmations end:' → 'Every booking confirmation must end:' (+2)
- §3 required sentences must (payment): 'Payment messages start:' → 'Every payment message must start:' (+2)
- §4 unnamed address approver next to named siblings: 'farther needs approval.' → 'farther needs approval (unnamed).' (+3)
- §4 delivery-time change actor (customer request): 'Delivery time change free if ≥24 hr before delivery;' → 'Customer delivery-time change: free if ≥24 hr before delivery;' (+2)
- §4 30% actor restored: '≤48 hr: 30% of rental fee kept.' → 'customer cancels ≤48 hr: 30% of rental fee kept.' (+3)
- §4 same-day prohibition verb+object, one line: 'No same-day delivery promises unless generator ≤5 kVA.' → 'Never promise same-day delivery, except generator ≤5 kVA.' (+1)
- §4 required sentences must: 'Delivery confirmations end:' → 'Every delivery confirmation must end:' (+2)
- §4 required sentences must (invoice): 'Invoice messages start:' → 'Every invoice message must start:' (+2)
- §4 role NOT out of parentheses ('Burak Tunç (not ops manager)' → 'Burak Tunç, NOT ops manager') (+0)
- §2 proxy prohibition out of parentheses ('no proxy by family/neighbors') (+0)
Non-safety parts reverted per R46-3: 'guests who say they are photographers' → kept terse 'self-described photographers' (−3); '15 min before session' → kept '15 min early' (−1); mic article wording reworded to 'A broken Sala Pequeña mic … THE broken Sala Grande tube mic' (0).
STEP B net ≈ +49 tokens.

R48 change costs: (1) OR-alternative splits: §1 loyalty +6, §2 home visit +3. (2) actor restored: §1 'only if guest sends doctor's note' +2, §2 'only if household returns old card' +1, §3 'client cancels <7 days' +3, §4 'customer cancels ≤48 hr' +3, §4 'Customer delivery-time change' +2. (3) 'should:' labels: §1 sunrise trek +2 (after revert), §3 remind bands +1 (after revert).

## STEP C — token cuts kept (each measured individually, kept only if <0)

- 'up to 8 guests' → '≤8 guests' (-2)
- 'up to $60/booking' → '≤$60/booking' (-1)
- 'up to 1 hr' → '≤1 hr' (-2)
- 'up to $80' → '≤$80' (-1)
- 'up to 2 per household' → '≤2/household' (-1)
- 'up to 2 extra hr' → '≤2 extra hr' (-2)
- 'up to 10%' → '≤10%' (-2)
- 'up to 3 per project' → '≤3/project' (-3)
- 'up to 3 days' → '≤3 days' (-2)
- 'up to 1 day' → '≤1 day' (-2)
- 'up to 300 TL' → '≤300 TL' (-2)
- 'up to 150 TL' → '≤150 TL' (-2)
- 'up to 20 km' → '≤20 km' (-2)
- 'schedule up to 2 yourself' → 'schedule ≤2 yourself' (-2)
- 'bookings/refunds/complaints' → 'bookings, refunds, complaints' (-1)
- 'Mondays 9:00: Bronwen gets' → 'Mondays 9:00 Bronwen gets' (-1)
STEP C net -28.
Rejected (no saving or unsafe): M/D dates (Dec 20→12/20 etc., all +1/+2, kept 'Dec N'); 'immediately'→'at once' (+3); '/late-return day' (0); 'phone or email' (+1); 'with another guest' (+1); 'up to 24 hr before' in §3 NOT converted to ≤ (would invert meaning); 24h times without ':00' not applied (ranges next to dates ambiguous, '8:00' could read as count); dropping 'of receipt' reverted (changes deadline start); global article drop reverted because it touched the quoted sentence 'enjoy the herd' (+1 restore).

## Threshold inventory (original wording → inclusive/exclusive → payload)

- §1 groups of up to 8 guests → inclusive → ≤8 guests
- §1 more than 8 guests → exclusive → >8
- §1 up to $60 per booking → inclusive → ≤$60/booking
- §1 refund above $60 → exclusive → >$60
- §1 at least 3 treks → inclusive → ≥3 completed treks
- §1 up to 1 hour → inclusive → ≤1 hr
- §1 voucher up to $80 → inclusive → ≤$80
- §1 above $80 → exclusive → >$80
- §1 at least 48 hours before → inclusive → ≥48 hr
- §1 less than 48 hours → exclusive → <48 hr
- §1 less than 24 hours (late change) → exclusive → <24 hr
- §1 children under 8 / under 5 → exclusive → Under-8s / under-5s
- §1 no later than 20:00 → inclusive → by 20:00
- §1 within 24 hours of receiving → inclusive → within 24 hr of receipt
- §2 12월 20일까지만 → inclusive → until Dec 20
- §2 세대당 2장까지 → inclusive → ≤2/household
- §2 11월 1일 이후 → after (as original) → after Nov 1
- §2 5명을 초과 → exclusive → >5 residents
- §2 12월 20일부터 → inclusive → From Dec 20
- §2 만 75세 이상 → inclusive → ≥75
- §2 12월 12일까지 → inclusive → by Dec 12
- §3 hasta 2 horas extra → inclusive → ≤2 extra hr
- §3 más de 2 horas → exclusive → >2 hr
- §3 ni una hora → — → even 1 hr
- §3 más de 900 € (×2) → exclusive → >€900
- §3 hasta el 10 % → inclusive → ≤10%
- §3 7 días o más → inclusive → ≥7 days
- §3 menos de 7 días → exclusive → <7 days
- §3 antes de las 20:00 → exclusive → before 20:00
- §3 hasta 24 horas antes → as original → up to 24 hr before
- §3 más de 6 músicos → exclusive → >6 musicians
- §3 2 horas o menos → inclusive → ≤2 hr
- §3 hasta 3 copias → inclusive → ≤3/project
- §3 48 / 24 horas → inclusive → within 48 hr / 24 hr
- §4 en fazla 3 gün → inclusive → ≤3 days
- §4 1 güne kadar → inclusive → ≤1 day
- §4 en fazla 300 TL / 300 TL'yi aşan → inclusive / exclusive → ≤300 TL / more
- §4 en fazla 150 TL / bunu aşan → inclusive / exclusive → ≤150 TL / more
- §4 20 km'ye kadar → inclusive → ≤20 km
- §4 en az 24 saat önce → inclusive → ≥24 hr
- §4 48 saatten daha uzun → exclusive → >48 hr
- §4 48 saat veya daha kısa → inclusive → ≤48 hr
- §4 18:00'e kadar → inclusive → by 18:00
- §4 5 iş günü içinde → inclusive → within 5 business days
- §4 5 kVA veya daha küçük → inclusive → ≤5 kVA
- §4 10 kVA'dan büyük → exclusive → >10 kVA
- §4 en fazla 2 dolum → inclusive → ≤2
- §4 30 dakika içinde → inclusive → within 30 min
- §4 en az 5 metre → inclusive → ≥5 m
