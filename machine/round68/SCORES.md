# Round 68 — SCORES (2026-12-23)

- **Blind protocol:** independent author (en/ja/es/pl; §1 English Lumenbend Neon Works custom neon-sign workshop, §2 Japanese Sakuragaoka Park cherry-tree pruning & green-waste pickup notice, §3 Spanish Toldos y Lonas Sierra Alta awning workshop, §4 Polish Pracownia Tapicerska Aksamit upholstery workshop); 60 questions (15/section; 48 S / 12 F; 24 hop2).
- **Seals verified:** `questions.json` sha1 `90a71e2a1435d87573174328baf05107cda9ba5d` matches `round68_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Frozen main:** MNC31 (`MNC31-RULES.md` `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` `825d79ef`, dispatch note unchanged).
- **Experimental x:** MNC31x-R68 (keeps R65–R70; adds R71 polite notice requests, R72 indefinite articles in condition clauses, and R68 size strategy; size target `0.85 × 2417 = 2054` o200k).
- **Readers & judge:** fresh no-context frontier helper subagents (same model family); 1 independent decode judge (145 facts: 125 S / 20 F). 7B skipped (harness unfixed).

## Summary table
| Text | o200k tokens (saved) | cl100k tokens (saved) | Direct use, strong (strict) | Safety S (48) | F (12) | hop2 (24) | Blind decode (145 facts: 125 S / 20 F) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **original** | 3458 (0.0%) | 4038 (0.0%) | 55/60 (91.7%) [60/60 audited] | 47/48 | 8/12 | 22/24 | – | reference |
| **MNC31 (frozen main, no key)** | 2417 (**30.1%**) | 2465 (**39.0%**) | **57/60** (95.0%) and **59/60** (98.3%) [**60/60 ×2 audited**] | **47/48** and **48/48** | 10/12 and 11/12 | 23/24 and **24/24** | A: 139/145 (3 S jc, 0 S non-jc, 0 S lost, 2 F dist, 1 F lost, 1 added); B: 139/145 (same) | **FAIL** (strict decode); ready counter **MNC31 0/3** |
| **MNC31x-R68** | 2050 (**40.7%**, **−15.2% vs MNC31; target 2054 MET by −4**) | 2095 (**48.1%**) | 55/60 (91.7%) and 51/60 (85.0%) [59/60 ×2 audited] | 45/48 and 44/48 | 10/12 and 7/12 | 22/24 and 19/24 | X: 130/145 (11 S jc, 0 S non-jc, 0 S lost, 3 F dist, 1 F lost, 1 added); Y: 121/145 (17 S dist incl. 3 non-jc, 3 S lost, 3 F dist, 1 F lost, 1 added) | **FAIL** (decode distortions & losses); promo **0/2** |
| terse English | 1923 (44.4%) | 1960 (51.5%) | 53/60 ×2 (88.3%) | 43/48 ×2 | 10/12 ×2 | 21/24 ×2 | – | regex artefacts + `tech` abbrev |
| summarize | 2536 (26.7%) | 2905 (28.1%) | 54/60 (90.0%) | 46/48 | 8/12 | 20/24 | – | regex artefacts |
| LLMLingua-2 (0.66) | 2255 (34.8%) | 2665 (34.0%) | 49/60 (81.7%) | 40/48 | 9/12 | 20/24 | – | real safety losses |
| LLMLingua-2 (0.50) | 1749 (49.4%) | 2066 (48.8%) | 33/60 (55.0%) | 26/48 | 7/12 | 17/24 | – | severe safety collapse |

## Direct-use miss audit
- **MNC31 (r1: 3 strict misses; r2: 1 strict miss — 0 real misses):**
  - `§2.q12` (both r1 & r2, F): readers answered `"not specifically mentioned"`; regex only checked `not\s+mentioned`.
  - `§3.q7` (r1, S): reader answered `"not required and not prohibited"`; reject `\bprohibited\b` lacked negative lookbehind for `not prohibited`.
  - `§3.q9` (r1, F): reader answered `"128 EUR (20% off 160 EUR)"`; reject `160` hit the shown math.
- **MNC31x-R68 (r1: 5 strict misses; r2: 9 strict misses):**
  - Same regex artefacts (`§2.q12`, `§3.q7`, `§3.q9`, plus r2 `§2.q4`, `§2.q10`, `§4.q5`, `§4.q8` `non-refundable`), PLUS two genuine compression nuances:
    - `§1.q15` (r1 & r2, S): payload abbreviated `technician` → `tech`; regex required `technician|electrician`.
    - `§4.q15` (r1 & r2, S): payload softened `must move` → `should move` in the emergency reply (real modality softening).
- **Timing-move hygiene fix (R68):** Worked 100% — zero timing-move ambiguity misses on `§1.q8` or `§4.q7` across all 10 strong-reader runs!

## Blind decode highlights (145 facts: 125 S / 20 F)
- **MNC31 (A & B identical: 139/145 kept, 0 non-jc S, 0 S lost):**
  - 3 S jc: omitted `"the exact sentence"` before verbatim quoted strings (`1.14`, `3.16`, `4.20`; colon + quotes retained).
  - 2 F jc (`1.0`, `3.0` shortened business header names) + 1 F lost (`4.0` `Pracownia Tapicerska Aksamit` dropped in header) + 1 added (`§4.31` added `"the representative or son"` as estimate recipient).
- **MNC31x-R68 (X 130/145, Y 121/145):**
  - **R71 & R72 held 100%:** zero polite-request → `must` distortions and zero indefinite-article (`una aseguradora`/`un vecino`) → `the` distortions across both X and Y.
  - **Size target met:** 2050 o200k vs 2054 target (−15.2% vs MNC31).
  - **Regressions from aggressive STEP 3 compaction + terse base:** Y turned 3 recurring weekly duties (`"Every Friday/Thursday/Wednesday"`) into singular `"on Friday/Thursday/Wednesday"` (3 non-jc S) and dropped `"approver not stated here"` on all 3 over-limit refunds (3 S lost). Both X & Y dropped over-limit limiting nouns (`1.13`, `3.14`, `4.16`), causal `"resulted from"` (`1.18`, `4.25`), and `"electrical"`/`"emergency line"` labels, and added `"yourself"` on `§3.13`.
