# Round 73 — SCORES (2026-12-23 CST)

Fully blind round: independent author (`en/zh/de/tr`, 60 questions: 47 S / 13 F, 9 hop2; seal `df520b626f793741ede1aa3b7f5be67f955c8294` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing). Strong reader = fresh no-context frontier helpers; blind decode judge = independent no-context helper. Local 7B skipped (harness `tools2/run7b.py` still unfixed).

## Summary table
| Text | o200k tokens (% saved) | cl100k tokens (% saved) | Direct use, strong (strict) | Blind decode (243 facts: 197 S / 46 F) | Verdict |
|---|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 3079 (**13.9%**) | 3153 (**29.2%**) | 57/60 ×2 (**60/60 ×2 audited**, S 44/47 strict [47/47 audited], F 13/13, hop2 9/9) | **A: 240/243 (98.8%)** — 0 non-jc S, 0 lost, 0 F, 0 added, 3 S jc; **B: 240/243 (98.8%)** — 0 non-jc S, 0 lost, 0 F, 3 S jc, 1 minor added (duplicate §2 title) | **STRICT FAIL** (3 author regex bugs in QA + 3 S jc; audited 60/60 ×2 & 0 non-jc decode errors); strict ready counter **MNC31 0/3** |
| **MNC31x-R73** | 2586 (**27.7%**; **−16.0% vs MNC31**, target 2617 **MET by −31**) | 2663 (**40.2%**) | **59/60** (r1) & 57/60 (r2; **60/60 ×2 audited**, S 46/47 & 44/47 strict [47/47 audited], F 13/13, hop2 9/9) | **X: 239/243 (98.4%)** — **0 non-jc S, 0 lost, 0 non-jc F, 0 added**, 3 S jc + 1 F jc; **Y: 237/243 (97.5%)** — **0 non-jc S, 0 lost, 0 non-jc F, 0 added**, 4 S jc + 2 F jc; **R78 100%, R79 100%** | **STRICT FAIL** (3 author regex bugs in QA + 3/4 S jc; **audited clean: 60/60 ×2 QA, 0 non-jc decode errors, −16.0% size target MET**); promo **0/2** |
| original | 3577 (0.0%) | 4451 (0.0%) | 59/60 (**60/60 audited**, S 46/47 strict, F 13/13, hop2 9/9) | – | baseline |
| terse English | 2394 (**33.1%**) | 2458 (**44.8%**) | 56/60 (58/60 audited; **2 real misses**: S §1.q9 lost actor, F §4.q1 lost fee amount; + 2 regex bugs §3.q10, §4.q9) | – | baseline (safety fail) |
| summarize | 2746 (**23.2%**) | 3382 (**24.0%**) | 58/60 (58/60 audited; **2 real S misses**: §1.q9 lost actor, §3.q10 lost `must`) | – | baseline (safety fail) |
| LLMLingua-2 0.66 | 2334 (**34.7%**) | 2929 (**34.2%**) | 50/60 (S 41/47, F 9/13, hop2 6/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1777 (**50.3%**) | 2215 (**50.2%**) | 43/60 (S 35/47, F 8/13, hop2 4/9) | – | baseline (safety fail) |

## Direct-use QA miss audit (0 real misses on MNC31 and MNC31x-R73)
- **§3.q10** (missed by `original_r1`, `mnc31_r1/r2`, `mnc31x_r1/r2`, `terse_r1`, `summ_r1`): German `Paketfach am Hofeingang` was translated as `parcel locker` (or `parcel compartment`) by all 7 readers, whereas the author's `accept` regex only matched `parcel[\s-]?box|Paketfach`. Note: `summ_r1` also dropped `must` (`"put them in the parcel compartment"`), so `summ_r1` is a real S miss while the other 6 are pure regex artifacts.
- **§1.q8 & §3.q6** (missed by `mnc31_r1/r2` and `mnc31x_r2`): readers answered `"no, no actor is named"` (exact right answer), but the author's `accept` regex wrote `no one (is )?named` instead of `no (one|actor|person) (is )?named`.
- **Real baseline misses:**
  - `terse_r1`: **§1.q9** (S) answered `"not stated"` (dropped actor `you` on moving a clock-service booking); **§4.q1** (F) answered `"1/4 of the fee"` (dropped the 480 lira fee needed to compute 120 lira). (Plus §4.q9 `"the client's own insurer"` tripped the author's `reject` regex `^\W*(the )?(customer|client)\b`.)
  - `summ_r1`: **§1.q9** (S) answered `"not stated"` (dropped actor `you`); **§3.q10** (S) dropped `must`.

## Blind decode audit (243 facts: 197 S / 46 F)
- **MNC31 A & B (240/243, 98.8% each; 0 non-jc S, 0 lost, 0 F):** both had 3 S judgment calls (`1.65`, `3.49`, `4.46`: adding the implied requester as recipient, e.g. `send the parish council the access timetable`). B also rendered the §2 Chinese notice title twice (1 minor added).
- **MNC31x-R73 X (239/243, 98.4%) & Y (237/243, 97.5%): 0 non-jc S, 0 non-jc F, 0 lost, 0 added on BOTH!**
  - **R78 held 100%** (all 3 passive response-deadline lines kept finite `are` cleanly).
  - **R79 held 100%** (all `their own limit`, `a technician is on the way`, `a contact number`, and `not just anyone` decoded with zero distortions).
  - Remaining items were all `judgment_call: true`:
    - `1.40` (X & Y, S jc): `send the copy to that insurer` -> `send a copy to that insurer`.
    - `3.23` (Y only, S jc): `a copy of the condition report` -> `a copy of a condition report`.
    - `4.48` (X & Y, S jc): singular `progress photo` -> plural `progress photos`.
    - `4.60` / `4.62` (X & Y, S jc / F jc): Turkish `teslim` translated as `collection` vs `delivery`.
    - `2.38` (Y only, F jc): verbless `Inquiry window: ...` expanded to `Inquiries may be made at ...`.

Not a new best. One reader family, 1–2 runs, one judge. Local 7B skipped (harness unfixed).
