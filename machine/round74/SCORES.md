# Round 74 — SCORES (2026-12-24 CST)

Fully blind round: independent author (`en/ja/fr/cs`, 60 questions: 48 S / 12 F, 9 hop2; seal `9710c54adea4aad4924dd041fa6f24ac59c770a1` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing). Strong reader = fresh no-context frontier helpers; blind decode judge = independent no-context helper. Local 7B skipped (harness `tools2/run7b.py` still unfixed).

## Summary table
| Text | o200k tokens (% saved) | cl100k tokens (% saved) | Direct use, strong (strict) | Blind decode (220 facts: 175 S / 45 F) | Verdict |
|---|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 2974 (**21.9%**) | 3029 (**35.1%**) | 59/60 ×2 (**60/60 ×2 audited**, S 48/48 [100%], F 11/12 strict [12/12 audited], hop2 9/9) | **A: 218/220 (99.1%)** — 1 non-jc S (f177, Czech exclusive self-permission), 1 S jc (f81), 0 lost, 0 F, 0 added; **B: 220/220 (100.0%, 0 jc)** | **STRICT FAIL** (1 author hyphen regex bug + 1 non-jc S in A); strict ready counter **MNC31 0/3** |
| **MNC31x-R74** | 2710 (**28.8%**; −8.9% vs MNC31, target 2528 missed by +182) | 2806 (**39.9%**) | 59/60 ×2 (**60/60 ×2 audited**, S 48/48 [100%], F 11/12 strict [12/12 audited], hop2 9/9) | **X: 220/220 (100.0%, 0 jc)** & **Y: 220/220 (100.0%, 0 jc)** — **0 S dist, 0 F dist, 0 lost, 0 added, 0 jc on BOTH**; **R80 100%** | **FAIL** (missed −15% size target by +182 + 1 author hyphen regex bug; **audited clean: 60/60 ×2 QA + 220/220 ×2 [100%, 0 jc] blind decode!**); promo **0/2** |
| original | 3806 (0.0%) | 4668 (0.0%) | **60/60** (S 48/48, F 12/12, hop2 9/9) | – | baseline |
| terse English | 2378 (**37.5%**) | 2426 (**48.0%**) | 56/60 (57/60 audited; **3 real S misses**: §1.q14, §3.q14, §4.q14 turned `recommended` into `required`/`mandatory`; + 1 hyphen regex bug §2.q5) | – | baseline (safety fail) |
| summarize | 3362 (**11.7%**) | 4054 (**13.2%**) | 57/60 (57/60 audited; **3 real S misses**: §1.q14, §3.q14, §4.q14 turned `recommended` into `required`) | – | baseline (safety fail) |
| LLMLingua-2 0.66 | 2448 (**35.7%**) | 3016 (**35.4%**) | 50/60 (S 41/48, F 9/12, hop2 8/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1881 (**50.6%**) | 2292 (**50.9%**) | 44/60 (S 36/48, F 8/12, hop2 6/9) | – | baseline (safety fail) |

## Direct-use QA miss audit (0 real misses on MNC31 and MNC31x-R74)
- **§2.q5 [F]** (missed by `mnc31_r1/r2`, `mnc31x_r1/r2`, `terse_r1`): all five answered `"at the 2nd-floor management office"` (or `"the 2nd-floor management office"`), which is completely accurate, but the author's `accept` regex used `\s*` instead of `[\s-]*` between `nd` and `floor`, so hyphenated `2nd-floor` failed to match.
- **Baselines (`terse_r1`, `summ_r1`):** both failed **3 real S questions** (§1.q14, §3.q14, §4.q14), turning the recommended loaner-item suggestion into a mandatory requirement in all three instruction sections. Both MNC31 and MNC31x-R74 passed all three (48/48 S, 100%).

## Blind decode audit (220 facts: 175 S / 45 F)
- **MNC31x-R74 (X & Y):** **PERFECT 220/220 (100.0%) on BOTH independent runs** — 0 S distortions, 0 F distortions, 0 lost, 0 added, **0 judgment calls**. Every rule in R1–R80 (including R80's definite `the copy` / `the condition report`, singular `a progress photo`, and verbless §2 inquiry label) held 100%.
- **MNC31 (A & B):** B scored **220/220 (100.0%, 0 jc)**; A scored **218/220 (99.1%)** with 1 non-jc S distortion (`f177`, Czech exclusive self-permission shifted `only` from the action to the delay condition) and 1 S jc (`f81`, §2 shuttle-bus colon + `anyone may use`).

*Note: one reader family, 1–2 runs, one independent judge; 7B skipped (harness unfixed).*
