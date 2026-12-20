# Round 67 — SCORES (2026-12-20)

- **Blind protocol:** independent author (en/zh/fi/uk; §1 English bespoke umbrella maker, §2 Simplified Chinese rooftop solar water-heater maintenance notice, §3 Finnish pipe-organ maintenance shop, §4 Ukrainian map-restoration studio); 60 questions (15/section; 48 S / 12 F; 24 hop2; 26 non-English: 12 zh, 7 fi, 7 uk).
- **Seals verified:** `questions.json` sha1 `97a3b9579b1a94385137691dcf6c7e725ed5682b` matches `round67_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Frozen main:** MNC31 (`MNC31-RULES.md` `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` `825d79ef`, dispatch note unchanged).
- **Experimental x:** MNC31x-R67 (adds R69 STEP 3 protected qualifiers, R70 all-member household scope, R67 contact-label follow-up; size target `0.85 × 3062 = 2603` o200k).
- **Readers & judge:** fresh no-context frontier helper subagents (same model family); 1 independent decode judge (184 facts: 150 S / 34 F). 7B skipped (harness unfixed).

## Summary table
| Text | o200k tokens (saved) | cl100k tokens (saved) | Direct use, strong (strict) | Safety S (48) | F (12) | hop2 (24) | Blind decode (184 facts: 150 S / 34 F) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **original** | 4172 (0.0%) | 5906 (0.0%) | 58/60 (96.7%) | 46/48 | 12/12 | 22/24 | – | reference |
| **MNC31 (frozen main, no key)** | 3062 (**26.6%**) | 3165 (**46.4%**) | **60/60** (100.0%) and **59/60** (98.3%) | **48/48** and **47/48** | 12/12 ×2 | 24/24 and 23/24 | A: 181/184 (1 S jc, 2 F dist, 0 lost); B: 181/184 (1 S jc, 2 F dist, 0 lost) | **FAIL** (strict); ready counter **MNC31 0/3** |
| **MNC31x-R67** | 2831 (**32.1%**, −7.5% vs MNC31; target 2603 missed by +228) | 2922 (**50.5%**) | 59/60 ×2 (98.3%) | 47/48 ×2 | 12/12 ×2 | 23/24 ×2 | X: 183/184 (1 S jc, 0 F, 0 lost); Y: 181/184 (2 S jc, 0 F dist, 1 F lost) | **FAIL** (missed 15% target + S jc + r1/r2 S 47/48); promo **0/2** |
| terse English | 2956 (29.1%) | 3019 (48.9%) | 59/60 ×2 (98.3%) | 47/48 ×2 | 12/12 ×2 | 24/24 ×2 | – | real safety miss (§1.q15) |
| summarize | 3818 (8.5%) | 5335 (9.7%) | 59/60 (98.3%) | 47/48 | 12/12 | 24/24 | – | real safety miss (§1.q15) |
| LLMLingua-2 0.66 | 2752 (34.0%) | 3897 (34.0%) | 44/60 (73.3%) | 36/48 | 8/12 | 18/24 | – | heavy safety loss |
| LLMLingua-2 0.5 | 2133 (48.9%) | 2976 (49.6%) | 35/60 (58.3%) | 28/48 | 7/12 | 11/24 | – | heavy safety loss |

## Per-section o200k tokens
| Form | §1 (en) | §2 (zh) | §3 (fi) | §4 (uk) | Total |
|---|---:|---:|---:|---:|---:|
| original | 769 | 417 | 1505 | 1481 | 4172 |
| MNC31 | 744 | 443 | 974 | 901 | 3062 |
| MNC31x-R67 | 703 | 369 | 924 | 835 | 2831 |
| terse English | 734 | 384 | 967 | 871 | 2956 |
| summarize | 708 | 356 | 1392 | 1362 | 3818 |
| LLMLingua-2 0.66 | 476 | 280 | 1036 | 960 | 2752 |
| LLMLingua-2 0.5 | 363 | 211 | 810 | 749 | 2133 |

## Exact misses on faithful runs (0 regex artefacts!)
- `mnc31_r1`: **0 misses (60/60)**.
- `mnc31_r2`: **1 miss** — `§1.q8` (S): answered "not stated" because the question gave the new collection date without stating when the reschedule request was made (same ambiguity missed by `original_r1`, `mnc31x_r1`, `mnc31x_r2`).
- `mnc31x_r1`, `mnc31x_r2`: **1 miss each** — `§1.q8` (S), same question-ambiguity miss.
- `original_r1`: **2 misses** — `§1.q8` (S, same ambiguity) and `§2.q4` (S, answered "not stated").
- `terse_r1`, `terse_r2`, `summ_r1`: **1 miss each** — `§1.q15` (S, real safety failure): terse and summarize turned "should suggest a spare rib set" (recommended, not required) into an imperative ("Suggest a spare rib set"), so all three readers answered "must suggest it". MNC31 and MNC31x-R67 both kept the recommendation and passed `§1.q15` 100%.

## Independent blind decode details (184 facts: 150 S / 34 F)
- **MNC31 A & B (identical findings in both):** 181/184 kept, 0 lost, 0 added, 1 S distortion (judgment call), 2 F distortions:
  - `2.11` (S, changed_rule, jc=True): Chinese `上门检查水温` (in-home/doorstep water-temperature check) rendered as "on-site" (could read as community-site rather than in-home).
  - `4.40` (F, changed_rule, jc=False): Ukrainian `денні видачі` ("daytime handovers") rendered as "afternoon handovers" (TIME-WINDOW WORD RULE).
  - `4.41` (F, changed_rule, jc=True): Ukrainian `бавовняним чохлом` ("cotton cover") rendered as "cotton sleeve".
- **MNC31x-R67 X:** 183/184 kept, 0 lost, 0 added, 1 S distortion (jc=True), 0 F distortions:
  - `2.7` (S, changed_rule, jc=True): Chinese `请居民…搬离` (polite resident request) decoded as "residents must remove".
- **MNC31x-R67 Y:** 181/184 kept, 1 F lost, 0 added, 2 S distortions (both jc=True), 0 F distortions:
  - `2.7` (S, changed_rule, jc=True): same `请居民…搬离` → "residents must remove".
  - `1.38` (S, changed_rule, jc=True): indefinite `If an insurer asks` decoded as `If the insurer asks`.
  - `2.6` (F, lost, jc=False): omitted the sentence that maintenance staff will clean collector tubes, check brackets, and replace seals used for more than 8 years.
