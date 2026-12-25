# Round 77 — SCORES (2026-12-25, fully blind; en/ja/de/pt)

- **Seal:** `24ad1bc447db5fc2b1de30989120871d998d618d` (`questions.json` verified against `round77_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing).
- **Questions:** 60 total (47 S / 13 F, 9 hop2; 15 per section: §1 en, §2 ja, §3 de, §4 pt).
- **Frozen main:** `MNC31` (`ccdaa8cf` + checklist `825d79ef`).
- **Experimental:** `MNC31x-R77` (`22656c75`, R1–R80 + R81(a)/(c)-R77 + R81(b)-R76 + R82 distributed `"other"` + R83 present-tense descriptive).
- **x size target:** `round(0.85 × 2670) = 2270` o200k. **MNC31x-R77 = 2394 o200k (MISSED target by +124: −10.3% vs MNC31; terse was 2139 o200k, STEP 2 restorations added +277, STEP 3 R81 trimmed −22).**

| Form | o200k (saved) | cl100k (saved) | Direct-use QA (strong, strict) | Blind decode (285 facts: 250 S / 35 F) | Verdict |
|---|---|---|---|---|---|
| original | 3165 (0.0%) | 3752 (0.0%) | **59/60** (**60/60 audited**; S 47/47, F 12/13, hop2 9/9) | – | control |
| **MNC31 (frozen main, no key)** | **2670 (15.6%)** | **2722 (27.5%)** | **59/60** (r1) & **60/60** (r2) (**60/60 ×2 audited**; **S 47/47 [100%] ×2**, F 12/13 & 13/13, hop2 9/9) | **B: 285/285 (100.0%, 0 jc)**; **A: 282/285 (98.9%, 0 jc)** — 3 S dist (`1.71`, `3.71`, `4.69`: decoder A dropped `"yourself"` that payload & B kept), 0 lost, 0 added | **STRICT FAIL** (r1 F regex artifact + decode A dropped `"yourself"` ×3, though **100% safety QA 47/47 ×2 + decode B 285/285 zero-jc**) → strict ready **0/3** |
| **MNC31x-R77 (R1–R80 + R81-R77 + R82 + R83)** | 2394 (**24.4%**; −10.3% vs MNC31, **MISSED −15% target 2270 by +124**) | 2447 (**34.8%**) | **60/60** (r1) & **59/60** (r2) (**60/60 ×2 audited**; **S 47/47 [100%] ×2**, F 13/13 & 12/13, hop2 9/9) | **X & Y: BOTH 285/285 (100.0%, 0 jc)** — 0 S dist, 0 F dist, 0 lost, 0 added | **STRICT FAIL** (missed −15% size target by +124; **100% safety QA + 100% ×2 zero-jc blind decode!**) → promo **0/2** |
| terse English | 2139 (**32.4%**) | 2190 (**41.6%**) | **58/60** (**60/60 audited**; S 47/47, F 11/13, hop2 9/9) | – | baseline |
| summarize | 2726 (**13.9%**) | 3240 (**13.6%**) | **58/60** (**60/60 audited**; S 47/47, F 11/13, hop2 9/9) | – | baseline |
| LLMLingua-2 0.66 | 2039 (**35.6%**) | 2476 (**34.0%**) | 51/60 (S 40/47, F 11/13, hop2 8/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1573 (**50.3%**) | 1925 (**48.7%**) | 47/60 (S 37/47, F 10/13, hop2 5/9) | – | baseline (safety fail) |

## Direct-use QA miss audit
- **§2.q5 [F] (author reject-regex artifact):** Gold `1800 yen`; readers (`original_r1`, `mnc31x_r2`, `terse_r1`, `summ_r1`) answered `"1,800 yen (10% off 2,000 yen)"` — correct, rejected only because `reject` matched `2,000` without checking for `off`.
- **§2.q10 [F] (author reject-regex artifact):** Gold `in the afternoon`; `mnc31_r1` answered `"in the afternoon (there is no rental in the evening)"` — correct, rejected because `reject` only had `(?<!not )(evening|夕方)`.
- **§2.q14 [F] (author reject-regex artifact):** Gold `the notice board at the entrance`; `terse_r1` and `summ_r1` answered `"on the entrance bulletin board (not on the changing-room bulletin board)"` — correct, rejected because `reject` lacked a negative lookbehind.
- **Zero real QA misses** occurred on `original`, `MNC31`, `MNC31x-R77`, `terse`, or `summarize` (**60/60 audited across all five; S 47/47 = 100.0%, hop2 9/9 = 100.0%**).

## Notes
- One reader family, 1–2 runs per form, one independent blind decode judge.
- Local 7B skipped (harness `tools2/run7b.py` still unfixed).
- Not a new best.
