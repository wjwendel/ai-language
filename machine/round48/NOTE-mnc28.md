# NOTE — MNC28 encode, round 48
- payload_mnc28.txt: **2517 o200k_base tokens** (originals.txt: 3576; −29.6%). Measured with python3 tiktoken.
- Files opened: MNC28-RULES.md, originals.txt only. Rules unchanged. The rules point to MNC26/MNC27 text in round29/30; per instructions those files were NOT opened, so R1–R20 were applied as summarized inline in MNC28-RULES.md (R21–R24, aggressive form, exception lines).
- Output is compact English; required quoted sentences are kept verbatim in their original language.

## Threshold inventory (checked against original)
§1: up to 8 guests→≤8; more than 8→>8; up to $60→≤$60; above $60→>$60; up to 1 hour→≤1 h; at least 3 treks→≥3; up to $80→≤$80; above $80→>$80; at least 48 h→≥48 h; less than 48 h→<48 h; no later than 20:00 (kept as words); less than 24 h→<24 h; children under 8→<8; under 5→<5.
§2: 5명을 초과→>5; 만 75세 이상→≥75; 2장까지→≤2; 12월 20일까지만→"only through Dec 20"; 11월 1일 이후→"after Nov 1"; +25% from Dec 20.
§3: hasta 2 horas→≤2 h; más de 2 horas→>2 h; más de 900 €→>900 € (×2); hasta el 10 %→≤10 %; mayor→>10 %; 7 días o más→≥7 days; menos de 7 días→<7 days; antes de las 20:00→"before 20:00"; hasta 24 horas antes→kept "up to 24 h before"; más de 6 músicos→>6; 2 horas o menos→≤2 h; hasta 3 copias→≤3.
§4: en fazla 3 gün→≤3 days; 1 güne kadar→≤1 day; en fazla 300 TL→≤300; aşan→>300; en fazla 150 TL→≤150; aşan→>150; 20 km'ye kadar→≤20 km; en az 24 saat→≥24 h; 48 saatten daha uzun→>48 h; 48 saat veya daha kısa→≤48 h; 5 kVA veya daha küçük→≤5 kVA; 10 kVA'dan büyük→>10 kVA; en fazla 2 dolum→≤2, daha fazlası→>2; en az 5 metre→≥5 m; 18:00'e kadar→"by 18:00".

## Checklist item 2 (OR-alternative qualifiers) — split into separate clauses
- §1 loyalty discount: "returning guests who completed ≥3 treks; also any guest whose birthday falls on the trek day" (returning/≥3 cannot scope over birthday guests).
- §2 free replacement: "lost cards" and "also cards broken after Nov 1" on separate lines (date limits only broken cards).
- §2 home visit: "households made up only of persons ≥75" and "also households with a person who has difficulty moving due to fracture, surgery etc." on separate lines, each with its own date/time.
- §3 10-session-pass cassette copy / §1 sunset head torch: qualifier attached only to the extra item ("…also a master copy / also a head torch").
## Checklist item 3 (actor kept)
- §1 "guest cancels ≥48 h / <48 h", "farm itself cancels", "guest sends a doctor's note", "guest reports … damage", "owner has paid $8 postage", "Callum Rusk may move…".
- §3 "client cancels ≥7 / <7 days", "studio cancels", "client with 10-session pass may cancel", "only that client may request; never a guest musician", "he must himself switch off".
- §4 "customer cancels >48 h / ≤48 h", "company itself cancels", "Mert may order spare parts", "only head technician may approve", "only owners may collect; technicians do not take them", "they must shut generator off themselves".
