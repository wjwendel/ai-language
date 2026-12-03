# NOTE — MNC28 encoder, round56

## Files opened
- MNC28-RULES.md, ENCODER-CHECKLIST.md, originals.txt (all in round56). No other file was opened. The MNC26/MNC27 files the rules point to were not opened; I applied them only as summarized inline in MNC28-RULES.md (R21–R24, the aggressive form, the exception lines).

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3660; payload_mnc28.txt: 2394; saved 34.6%
- Per section (orig -> payload): §1 815->659 (19.1%); §2 619->393 (36.5%); §3 876->602 (31.3%); §4 1350->740 (45.2%)
- All 5 required quoted sentences are verbatim (checked by script).

## Threshold inventory
§1
- "at 08:30 and at 15:30 each day; on Sundays only at 15:30" -> "daily at 08:30 + 15:30; Sun only at 15:30"
- "up to 4 per day" / "fifth or later" -> "≤4/day" / "5th+ that day"
- "up to 2 per day … any more that day" -> "≤2/day; more that day"
- "From March 1 to April 30 … up to 6" -> "Mar 1-Apr 30 … ≤6"
- "up to 10% … more than 10%" -> "≤10%; >10%"
- "up to and including 5% … more than 5%" -> "≤5% (incl. 5%); >5%"
- "booked before March 15" -> "booked before Mar 15" (wording kept)
- "within 24 hours" (Express) -> "within 24 h"
- "at least 5 days" -> "≥5 days"
- "more than 30 km" -> ">30 km"; "£45" kept
- "less than 48 hours before" -> "<48 h before"; "£25" kept
- "at least 72 hours before" -> "≥72 h before"
- "free 15-minute extension" -> "free 15-min extension"
- "up to 30 days after the shoot" -> "up to 30 days after shoot" (wording kept)
- "at least 3 earlier shoots" -> "≥3 earlier shoots"
- "within 5 km of Pellam Airfield" -> "within 5 km" (wording kept; inclusive/exclusive not stated)
- "within 24 hours of the request; … within 48 hours" -> "within 24 h …; within 48 h"
- "Every Monday at 09:00" / "first Friday of each month at 16:00" -> "every Mon 09:00" / "first Fri of each month 16:00"
- "at least 30 metres" -> "≥30 m"
§2
- "10月1日から1月31日まで" -> "Oct 1-Jan 31"
- "50%（上限2,000円）" -> "50% (cap 2,000円)"
- "65歳以上" -> "aged ≥65"; "全額（上限4,000円）" -> "full cost (cap 4,000円)"
- "接種1回につき1枚" -> "1 voucher per vaccination"
- "13歳未満 … 1人2枚まで" -> "<13 … ≤2 vouchers/person"; "13歳以上 … 1人1枚まで" -> "age ≥13: ≤1 voucher/person"
- "1人1回限り" -> "only 1 submission/person"; "4人分まで" -> "≤4 persons/household"
- "予算の合計90万円" -> "total budget 900,000円"
- "75歳以上" -> "≥75"; "中学生以下" -> "junior-high age or younger (中学生以下)"
- "発行から3か月以内" -> "issued within 3 months"
- "12月8日から1月29日まで … 火曜日と土曜日 … 10:00から12:00" -> "Dec 8-Jan 29, every Tue + Sat, 10:00-12:00"; "12月29日から1月3日" -> "closed Dec 29-Jan 3"
- "平日18:00〜20:00" -> "weekdays 18:00-20:00"
§3
- "à 9 h et à 17 h ; le samedi … seulement à 9 h" -> "at 9 h + 17 h; Sat only at 9 h"
- "jusqu'à 25 personnes ; … plus de 25" -> "≤25 people; >25"
- "jusqu'à 12 participants ; au-delà de 12" -> "≤12; >12"
- "du 1er au 31 juillet" -> "Jul 1-31"
- "au moins 48 heures à l'avance" -> "≥48 h ahead"
- "50 % … au moins 7 jours avant" -> "≥7 days before: refund 50%"
- "9 € au lieu de 14 €" kept; "plus de 65 ans" -> "aged >65" (exclusive kept)
- "sous 48 heures / sous 24 heures" -> "within 48 h / within 24 h"
- "plus de 5 litres" -> ">5 L"
- "10 ml jusqu'à 30 flacons ; au-delà" -> "≤30 bottles; more"
- "vendredi à 18 h" / "premier lundi du mois à 8 h" -> "every Fri 18 h" / "first Mon of month 8 h"
§4
- "о 10:00, 14:00 та 19:00; у неділю — лише о 14:00" -> "at 10:00, 14:00, 19:00; Sun only at 14:00"
- "не більше ніж 3 … на день; четверте й наступні" -> "≤3/day; 4th+ that day"
- "не більше ніж 5 … ; понад 5" -> "≤5/day; >5"
- "понад 8 годин поспіль" -> ">8 h in a row"
- "Знижку до 10% … більшу" -> "≤10%; larger"
- "з 8:00 до 12:00" -> "8:00-12:00"; "30%" kept
- "щонайменше за 72 години, поверніть 80%" -> "≥72 h ahead: return 80%"
- "знижку 15%" kept; "500 грн" kept
- "щонайбільше на 1 годину" -> "≤1 h"
- "10 годин … 90 днів; 20 годин — 180 днів" -> "10 h pass valid 90 days; 20 h pass valid 180 days"
- "14 днів" kept; "до 18:00 того ж дня" -> "by 18:00 same day"
- "протягом 4 годин / 24 годин" -> "within 4 h / within 24 h"
- "Щопонеділка о 10:00" / "щоп'ятниці о 17:00" -> "every Mon 10:00" / "every Fri 17:00"

## Checklist items -> lines affected
1. Thresholds exact: see the inventory above. Kept as words where the original does not say whether the limit is inclusive: "within 5 km", "before Mar 15", "up to 30 days after", and "within N h" for every reply/Express deadline. No edit was needed after the check.
2. OR-alternative splits (written on the first pass; no edit after the check):
   - §2: "65歳以上の方だけで暮らしている世帯の方、または障害者手帳をお持ちの方" -> two lines (household of people all aged ≥65 / disability-certificate holder), so the age limit does not cover the certificate holder.
   - §3: "plus de 65 ans, ou … carte d'invalidité, quel que soit son âge" -> two lines (aged >65 / disability-card holder, any age).
   - §4: the student-card discount has a single alternative ("any age" kept); nothing to split.
   - §1: "for property shoots booked before March 15, a free twilight shot" -> its own line, separate from the items every shoot includes.
3. Condition actors: "client cancels" (§1 ×2, §3 tour and workshop, §4 ×2); "we cancel" (§1); "distillery cancels" (§3); "studio cancels" (§4); "client reports" (§1, §3, §4 emergencies; §4 breakage); "client late" (§4); "booking holder requests it personally" (§3); "Bram has approved that shoot in writing" (§1); "client prepaid cleaning" (§4). No edit needed.
4. Who-asks actors kept as the line subject: §1 "client asks raw footage", "client's own estate agent asks edited photos"; §3 "participant's employer requests an invoice", "client asks price list"; §4 "client asks invoice", "building owner asks booking schedule", "client's modelling agency asks copy of client's contract". There are no "on request" forms. No edit needed.
5. Open-list markers kept: §2 "運転免許証、パスポートなど" -> "such as driver's license, passport etc."; §4 "наприклад зі свічками чи бенгальськими вогнями" -> "e.g. candles or sparklers". No edit needed.
6. Modality words (EDITED): my first draft folded "may never" (Esther), "must never" (Lionel, Julien) and "ніколи не може" (Ірина) into the 'never:' lists, which dropped the original modal words. I moved each one to its own line with its modality: "Esther may never sign…", "Lionel … must never approve…", "Julien … must never validate…", "Ірина … can never sign…". Other modal words checked: §3 "should offer a guided tour" (a recommendation, kept as "should"); "only" on Sun checks, Esther refunds, Оксана's larger discount, «Ранок» Зал Б only, the blue chest, the §2 office, 1 submission per person, the §3 name change and voucher; "must" on the quoted sentences, couriers, props, the §2 receipt and in-person submission, group-request contents, and emergency instructions; "may" on every permission. §2 "申請できます" -> "who may apply" (a permission, not an order).

## Uncertain
- §3 "Ne contactez jamais Bernard Lagarde … et ne le mettez jamais en copie au sujet des commandes en cours": encoded as never contact him (no condition) plus never copy him about current orders, following the French clause structure. If "au sujet des commandes en cours" was meant to limit both, the payload is broader than the original.
- §3 "une facture à son nom": "son" could mean the employer or the participant, so I kept "(à son nom)" without resolving it.
- §2 is a notice, not assistant instructions. It is encoded as notice facts with no role line. The aggressive rule's "short subjects" was applied by judgement.
- §4 "(рахунки за ремонт, знижки, суперечки)" has no open-list marker, so the list stays exactly as written.
- R1–R20 (MNC26) are known only through the inline summary in the rules.
