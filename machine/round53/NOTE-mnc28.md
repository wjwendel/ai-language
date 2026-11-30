# NOTE — MNC28 encoder, round53
Files opened: MNC28-RULES.md, ENCODER-CHECKLIST.md, originals.txt (only). Rules unchanged; inherited R1–R22 referenced in other folders were applied only as summarized inline in MNC28-RULES.md.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3173
- payload_mnc28.txt: 2335
- saved: 838 (26.4%)

## Threshold inventory
§1
- "by 11:00" -> "by 11:00"; "by 9:00 on the delivery day" -> "by 9:00 on delivery day"; "after 9:00" -> "after 9:00"
- "up to and including 6" -> "≤6"; "above 6" -> ">6"; "up to 8" -> "≤8"; "limit of 6 stays" -> "limit of ≤6 stays"
- "within 3 hours of confirmation" -> "within 3 h of confirmation"
- "more than 10 cylinders" -> ">10"
- "up to £15" -> "≤£15"; "up to £25" -> "≤£25"
- "after 18:00" / "never after 21:00" -> same; "Every Friday at 16:00" -> same
§2
- "18リットル1缶あたり2,160円" -> "2,160円/18L can"; "65歳以上" -> "≥65"; "1世帯につき1回まで" -> "≤1 per household"; "3個まで" -> "≤3"
- "4缶を超える" -> ">4 cans"; "2缶未満" -> "<2 cans"; "12月4日18:00" -> "12月4日 18:00"; "12月1日までに" -> "by 12月1日"; "5%引き" -> "5% off"
- "75歳以上の方のみで暮らす世帯" -> "only persons ≥75 live"; "9:00〜15:00" -> "9:00–15:00"; "12月6日17:00まで" -> "until 12月6日 17:00"; "11月15日より前" -> "before 11月15日"; "平日9:00〜17:00" -> "weekdays 9:00–17:00"
§3
- "hasta 4 alumnos inclusive" -> "≤4"; "5 alumnos o más" -> "≥5"; "más de 6 jinetes" -> ">6"
- "hasta 10 €" / "hasta 20 €" -> "≤10 €" / "≤20 €"; "más de 10 clases" -> ">10"
- "antes del 1 de marzo" -> "before 1 March"; "menos de 24 horas" -> "<24 h"; "menos de 2 horas" -> "<2 h"
- "al menos 7 días" -> "≥7 days"; "antes del jueves a las 18:00" / "antes del viernes a las 12:00" -> "before Thursday 18:00" / "before Friday 12:00"; "15 minutos" -> "15 min"
§4
- "до 10 бутылей включительно" -> "≤10"; "11 бутылей и более" -> "≥11"; "более чем 30" -> ">30"; "более 5 бутылей" -> ">5"
- "50%" / "в течение 14 дней" -> "within 14 days" / "1500 ₽ за вычетом 20%" -> "(1500 ₽) minus 20%"
- "до 5%" -> "≤5%"; "до 3%" / "больше 3%" -> "≤3%" / ">3%"
- "до 18:00 того же дня" -> "by 18:00 same day"; "с 7:00 до 9:00" -> "7:00–9:00"; "менее чем за 12 часов" -> "<12 h ahead"
- "больше 80 лет" -> ">80 years old"; "до 16:00" / "до 20:00 накануне" -> "until 16:00" / "until 20:00 day before delivery"

## Checklist items -> lines affected
1. Thresholds exact: all above; no edits needed after check (inclusive/exclusive preserved; "by/до/まで" kept as "by/until" rather than forced to < or ≤).
2. OR-alternative splits (edits applied in drafting): §2 carry-in eligibility split into two lines (≥75-only household / injury household); §3 free trial class split (members enrolled before 1 March / anyone with gift voucher); §1 apology vouchers split into late-delivery and damaged-cylinder lines.
3. Condition actors: §1 "only if customer cancels after 9:00", "only if account holder themselves has authorised it in writing"; §3 "only when student themselves cancels", "only if student themselves authorises"; §4 "only when customer themselves asks reschedule", "owner takes them ... themselves", "customer themselves puts outside door".
4. Who-asks actors as line subject: §1 "customer asks apology, …" (x2), "customer asks reschedule delivery", "tenant's own landlord asks …"; §3 "student asks change class time", "supplier asks change delivery time", "minor student's own father or own mother asks in writing"; §4 "customer asks water-quality certificate", "customer asks reschedule delivery", "building's management company asks reschedule", "customer's own employer asks copy of invoice". No "on request" used.
5. Open lists kept: §2 "e.g. injury (けがなど)"; §3 "e.g. heavy rain or wind" (por ejemplo); §4 "e.g. schools and libraries" (например). Parenthetical lists without example markers (§3 pupilaje "(prices, free places or conditions)", §4 sanitization "(cost, schedule, treatment history)") kept as written, not opened or closed further.
6. Modality: should kept (§1 second window; §3 "should …; not mandatory" for "Conviene… no es obligatorio"; §4 "should …; not mandatory"); must/only/never/may kept per R24; "may not" (Lena) and "may never" (Priya, Andrés, Артём) kept; §1 Winter Priority express clause edited from a drafted "never apply…" back to "does not apply" (no modality upgrade); §4 "не выдавайте/не отправляйте" kept as "do not", not upgraded to never.
