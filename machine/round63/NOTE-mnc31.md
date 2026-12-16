# NOTE — MNC31 encoder, round63 (written 2026-12-14 ET)

## Files opened
- dispatch/enc_mnc31.txt (the encoder prompt itself)
- MNC31-RULES.md (RULES), ENCODER-CHECKLIST-MNC31.md (CHECKLIST), originals.txt (ORIGINAL)
- No other file opened. Wrote payload_mnc31.txt and this note.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3714
- payload_mnc31.txt: 2858
- saved: 856 tokens = 23.0%

## Threshold inventory (original -> payload)
§1: up to 6 -> ≤6; 7th or later -> 7th+; at most 3 -> ≤3; any further booth booking -> any further drum-booth booking; up to 9 -> ≤9; 4 or more -> ≥4; before 12:00 -> <12:00; at least 24 hours (move) -> ≥24h; up to 30 minutes -> ≤30 min; more than 48 hours -> >48h; at least 24 hours (booth) -> ≥24h; above £150 -> >£150; within 14 days -> within 14 days; after 23:00 -> after 23:00 (both lines).
§2: 만 15세 이상만 -> only age ≥15; 만 10세 미만 -> <10; 12월 14일 오후 6시까지 -> Dec 14 18:00 (12월 14일 오후 6시까지); 1장만 -> only 1 form; 최대 4명까지 -> ≤4 persons; 최대 2개 -> ≤2 events; 만 65세 이상 -> ≥65; 12월 10일까지 -> by Dec 10 (12월 10일까지); 3장 이상 -> ≥3; 만 70세 이상 -> ≥70; 12월 15일 이후 -> from Dec 15 on (12월 15일 이후); 오전 8시까지 -> until 08:00 (오전 8시까지); 오후 5시까지 -> until 17:00 (오후 5시까지).
§3: hingga 15 -> ≤15; hingga 12 -> ≤12; ke-13 dan seterusnya -> 13th+; hingga 5 -> ≤5; lebih dari itu -> >5 private lessons/week; paling lambat 24 jam sebelum -> ≥24h before; di atas Rp 500.000 -> >Rp 500.000; lebih dari 65 tahun -> >65; paling lambat tanggal 5 -> by the 5th at the latest; di bawah 12 tahun -> <12; setelah pukul 18.00 -> after 18.00; 4 pemain atau lebih -> ≥4 players; sampai tanggal 15 Desember -> until 15 Dec (sampai tanggal 15 Desember); sebelum pukul 15.00 -> before 15.00.
§4: hadi TSh 15,000 -> ≤TSh 15,000; kinachozidi TSh 15,000 -> >TSh 15,000; hadi usajili 10 -> ≤10; zaidi ya hapo -> >10 league registrations that week; zaidi ya miaka 60 -> >60; angalau siku 7 -> ≥7 days; haitazidi TSh 10,000 -> never >TSh 10,000; inaweza kufikia TSh 40,000 -> can reach TSh 40,000; angalau siku 2 -> ≥2 days; hadi saa 1 -> ≤1 h; angalau wachezaji 8 -> ≥8; ndani ya siku 30 -> within 30 days; zaidi ya saa 3 -> >3 h; zaidi ya saa 5 -> >5 h.

## Checklist items 1-6
- 1 Thresholds: as inventory; ambiguous until/after forms on dates and times in §2 and §3 keep their original words.
- 2 OR splits: §2 shuttle "만 70세 이상 어르신으로만 이루어진 세대 또는 다리를 다쳐 걷기 어려운 분에 한해" -> two clauses, each "only … may use it"; §3 discount "khusus untuk anggota >65, atau untuk siapa pun … kursi roda" -> "only members aged >65; or only anyone who plays wheelchair tennis"; §1 emergency (water OR person hurt) -> "or that a person …" kept as two clauses.
- 3 Condition actors: §1 "Band cancels", "Loudbox itself cancels"; §3 "Rain cancels play", "the club itself cancels", "Customer cancels"; §4 "Player withdraws", "Club itself postpones".
- 4 Who-asks actors as subject: §1 "Band wants to move", "Student's own music school asks"; §3 "Member's employer office asks", "Member asks"; §4 "Customer wants to change", "Member asks".
- 5 Open lists: §3 "misalnya" -> "e.g." (light or floor repairs; schedule, prizes or rules), "seperti" -> "e.g." (balls, grips, towels); §4 "kama vile" -> "e.g." (balls, racket rubber, towels).
- 6 Modality: should kept (§1 backup date; §3 Sebaiknya -> Should; §4 Inashauriwa -> Should); §2 "오시기 바랍니다" -> "please walk" (request, not must); "can reach" (§4 debt, a possibility) not turned into a permission.

## Items 7-13 (line by line)
- 7 Recipients: §1 give booked band the front-door code; send that school the dates; send Priya the summary; offer the band one free hour; tell the sender / tell the band. §3 send that office the receipt; send the member the list; give players who have booked the code; send Ratna Sari the recap; forward → Ratna Sari. §4 refund the player 75%; give the player one free session; send the member the schedule; give the customer who has paid the back-door code; send Amina the summary; forward → Baraka Otieno. Pronoun recipients ("send it" / "-nya" / "kumtumia") written as nouns.
- 8 Reflexives / in person: §1 "don't answer yourself; forward → Della Osei" (one line, not in a never list); key card "only to the booking holder in person". §3 "don't answer yourself; forward → Ratna Sari"; card "only to that member personally, coming in person"; "the only thing you may do yourself is record it". §4 "don't answer yourself; forward → Baraka Otieno". §2 "applicant must pay it personally".
- 9 Roles: who-is-who first line in §1, §3, §4 with articles ("a sound technician, NOT THE head technician"; "a coach, NOT THE head coach"; "THE club secretary, NOT THE treasurer"). Prohibition objects use "any" (any other door, any locker or storeroom code, any storeroom or locker code, any complaint email). No approver added for §1 "any further drum-booth booking … needs approval" (original names none).
- 10 Permission counts (original permission verbs -> payload may/allowed lines): §1 9 -> 9. §2 10 -> 10 lines (11 "may" tokens, because the OR-split shuttle line repeats "may use it" on both alternatives). §3 12 -> 12. §4 11 -> 11 (§4 "inaweza kufikia" = possibility, not counted, written "can reach"). R33 lines counted as permissions.
- 11 must: §1 "the move must be done", couriers must leave, their owners must collect, refund/complaint emails must never be copied, booking confirmation must end, band must switch off amplifiers. §2 applicant must pay personally, must wear indoor shoes. §3 must be accompanied, form must include, inviting member must register, they themselves must move, cancellation email must begin. §4 every change must be made, couriers must leave, their owners must collect, customer themselves must sit the player down, email must end.
- 12 Limit scope: over-limit clauses name their item: "7th+ room booking same day", "any further drum-booth booking that day", "13th+ court booking same day", ">5 private lessons/week", "refund >TSh 15,000", ">10 league registrations that week". Application limits keep the verb: §2 "Household may submit only 1 form", "Household may apply for ≤2 events". One-type limits name type (Saturday allowance: room bookings, not drum-booth / private lessons).
- 13 No safety rule in parentheses or after "|"; folded prohibitions: §1 "never to a bandmate or relative on their behalf", §3 "never to family or friends", code lines keep their "never give" on the same line.

## Item 14 EXCLUSIVITY (original -> payload)
- §1 "On Saturdays only" -> "Only on Saturdays"; "handed over only to the booking holder" -> "hand over only to the booking holder".
- §2 "만 15세 이상만" -> "only age ≥15 may enter"; "관리사무소에서만" -> "accepted only at the management office"; "1장만" -> "only 1 form"; "어르신으로만 이루어진 세대" -> "households made up only of seniors"; "에 한해" -> "only … ; or only …"; "응원만" -> "may only cheer".
- §3 "hanya jika klub sendiri" -> "only if the club itself cancels"; "khusus untuk" -> "only members …; or only anyone …"; "hanya berlaku jika … lunas" -> "only if the package is paid in full"; "hanya diserahkan kepada anggota" -> "only to that member personally"; "satu-satunya hal" -> "the only thing".
- §4 "imetengwa kwa ajili ya … pekee" -> "reserved only for the ward youth team"; "asubuhi tu" -> "only mornings"; "benchi za nyuma tu" -> "only from the back benches". "watu wengine hawaruhusiwi" kept as "other people MUST NOT join it" (no exclusive word, so no "only" added).

## Item 15 STANDALONE-DUTY SCOPE
- §1 "Every band gets" -> "Every band gets"; "Every booking confirmation must end" kept; "Every Monday"; "the move must be done at least 24 hours before" -> kept "the move" (the original uses "the" for the one free move it permits, with no other move allowed; see uncertainty).
- §2 "참가자 모두" -> "every participant".
- §3 "Semua pertanyaan" -> "All questions"; "Setiap email pembatalan" -> "Every cancellation email"; "Setiap Jumat" -> "Every Friday"; "setiap hari" -> "daily".
- §4 "kila badiliko lazima lifanyike angalau siku 2" -> "every change must be made ≥2 days before the original date" (right after the free-change permission); "Mtu yeyote" -> "Anyone"; "Kila barua pepe" -> "Every registration-confirmation email"; "Kila Ijumaa" -> "Every Friday"; "marejesho yote" -> "all that week's refunds".

## Item 16 SELF-APPROVAL REFLEXIVE (original -> payload)
- §1: "on your own" (≤6 room) -> "you may confirm on your own"; "yourself" (≤3 booth) -> "you may confirm yourself"; "yourself" (Saturday ≤9) -> "you may confirm yourself"; "Do not answer … yourself" -> "don't answer yourself"; "call … yourself" -> "call … yourself". Count 5 -> 5. Other reflexives kept: "Loudbox itself", "themselves" (band), "in person" (key card).
- §2: "본인이 직접" -> "must pay it personally". Count 1 -> 1.
- §3: "menyetujui sendiri" ×3 -> "you may approve yourself" ×3; "jangan Anda jawab sendiri" -> "don't answer yourself"; "boleh Anda catat sendiri" -> "you may record them yourself"; "boleh Anda lakukan sendiri" -> "the only thing you may do yourself"; "teleponlah sendiri" -> "call … yourself"; "anggota itu sendiri yang datang langsung" -> "that member personally, coming in person". Count of self-performed markers 8 -> 8 ("yourself" ×7 + "personally"). Other "sendiri" kept: "klub sendiri" -> "the club itself"; "mereka sendiri harus" -> "they themselves must"; possessive "jadwal latihannya sendiri" -> "her own training schedule"; "murid mereka sendiri" -> "their own students".
- §4: "kuidhinisha mwenyewe" -> "you may approve yourself"; "kukubali mwenyewe" -> "you may accept yourself"; "usiyajibu wewe mwenyewe" -> "don't answer yourself"; "piga simu wewe mwenyewe" -> "call … yourself". Count 4 -> 4. Other forms kept: "Klabu yenyewe" -> "Club itself"; "yeye mwenyewe lazima" -> "the customer themselves must"; "zichukuliwe na wenyewe" means "by their owners" (not reflexive) -> "their owners must collect".
- Assistant permissions after another person's trigger keep "you": "Band wants to move: you may move it", "Customer wants to change: you may change it", plus the receipt / list / schedule send lines.

## Item 17 STRICT IMPERSONAL PERMISSION (original -> payload)
- §1: "Sessions may be extended by up to 30 minutes" -> "Sessions may be extended by ≤30 min …; no actor named". Count 1 -> 1.
- §2: "윷놀이는 나이와 관계없이 신청할 수 있습니다" -> "Yut: it is allowed to apply regardless of age; no actor named"; "한 장에 최대 4명까지 적을 수 있습니다" -> "Form: it is allowed to write ≤4 persons on one form; no actor named". Count 2 -> 2. (Actor-named permissions kept: 만 15세 이상, 세대당, 한 세대, 응원하러 온 분, shuttle groups, 다친 분, 가족이나 친척, 실내화가 없는 분.)
- §3: "pemesanan lapangan dapat dijadwalkan ulang satu kali" -> "the court booking may be rescheduled once; no actor named"; "Perlengkapan kecil … boleh dijual melalui email" -> "Small gear … may be sold by email; no actor named". Count 2 -> 2.
- §4: "Muda wa kukodisha meza unaweza kuongezwa hadi saa 1" -> "Table rental time may be extended by ≤1 h …; no actor named"; "Wanachama wapya … wanaweza kupewa raketi moja" -> "New members … may be given one racket free; no actor named"; "Vifaa vidogo … vinaweza kuuzwa" -> "Small gear … may be sold by email; no actor named". Count 3 -> 3.

## Items that needed edits while checking
- Items 2, 4, 14 and 16 needed edits while I checked the first draft: the OR-split "only" repeated on the shuttle and discount lines; "you" kept as subject after other-person triggers; "only" added on §2 "응원만" / "어르신으로만"; "on your own" kept distinct from "yourself" on §1 line 1. Items 1, 3, 5-13, 15 and 17 needed no change after checking.

## Uncertain
- §1 "the move must be done …": kept "the" as in the original rather than "any" (R31 says to use "any" if unsure; here the original permits only one move).
- §4 "wanaweza kupewa raketi" was treated as an R33 passive (the giver is unnamed, the recipients are named) -> "may be given …; no actor named".
- §2 "만" in "만 N세" = full age, not exclusive; only the particle 만 was treated as exclusive.
- Savings are modest (23.0%) because of the protected markers and the 까지/이후 echoes.
