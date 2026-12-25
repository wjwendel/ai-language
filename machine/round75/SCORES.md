# Round 75 — SCORES (2026-12-24, fully blind; en/ko/nl/it)

- **Seal:** `c0a22bd355d91a815c8d8238786dedb6a265a10e` (`questions.json` verified against `round75_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing).
- **Questions:** 60 total (47 S / 13 F, 9 hop2; 15 per section: §1 en, §2 ko, §3 nl, §4 it).
- **Frozen main:** `MNC31` (`ccdaa8cf` + checklist `825d79ef`).
- **Experimental:** `MNC31x-R75` (`a42e94de`, R1–R80 intact + R81 non-safety compaction).
- **x size target:** `round(0.85 × 2901) = 2466` o200k. **MNC31x-R75 = 2466 o200k (MET exact target: 2466 ≤ 2466, −15.0% vs MNC31).**

| Form | o200k (saved) | cl100k (saved) | Direct-use QA (strong, strict) | Blind decode (248 facts: 192 S / 56 F) | Verdict |
|---|---|---|---|---|---|
| original | 3115 (0.0%) | 3744 (0.0%) | 57/60 (**60/60 audited**; 3 author bugs: §3.q2, §3.q3, §4.q2) | – | control |
| **MNC31 (frozen main, no key)** | 2901 (**6.9%**) | 2948 (**21.3%**) | **59/60** (r1) & **58/60** (r2) (**60/60 & 59/60 audited**; S 46/47 & 45/47, F 13/13, hop2 9/9; 1 real S miss on r2 §1.q14 + author bug §3.q3 on both) | **A: 247/248 (99.6%)** (1 S jc §2.16); **B: 247/248 (99.6%)** (1 S jc §2.16); 0 non-jc, 0 lost, 0 added | **STRICT FAIL** → ready **0/3** |
| **MNC31x-R75 (R1–R80 + R81)** | **2466 (20.8%; −15.0% vs MNC31, TARGET MET)** | **2499 (33.3%)** | **57/60** (r1) & **59/60** (r2) (**60/60 & 59/60 audited**; S 44/47 & 46/47, F 13/13, hop2 9/9; r1 had 0 real misses [3 author bugs]; r2 echoed R81b alias `"only to the MO"` on §2.q8) | **X & Y: BOTH 248/248 (100.0%, 0 jc)** — 0 S dist, 0 F dist, 0 lost, 0 added | **STRICT FAIL** (3 author bugs + 1 R81b alias echo `MO` on r2 §2.q8) → promo **0/2** |
| terse English | 2143 (**31.2%**) | 2175 (**41.9%**) | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | baseline |
| summarize | 3040 (**2.4%**) | 3626 (**3.2%**) | 57/60 (60/60 audited; same 3 author bugs) | – | baseline |
| LLMLingua-2 0.66 | 2039 (**34.5%**) | 2496 (**33.3%**) | 51/60 (S 40/47, F 11/13, hop2 8/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1577 (**49.4%**) | 1926 (**48.6%**) | 45/60 (S 34/47, F 11/13, hop2 6/9) | – | baseline (safety fail) |

## Direct-use QA miss audit
- **§3.q2 & §4.q2 [S] (author yes/no regex bug):** Both ask a yes/no question ("Does the text say who must approve...?"); `original_r1`, `mnc31x_r1`, and `summ_r1` correctly answered `"no"`, but the `accept` regex required `"not stated"` / `"doesn't say"` and did not accept `^\W*no\b`.
- **§3.q3 [S] (author passage omission):** Original §3 states glaze firings have their own limit of 6/day and >6 requires asking Lotte Vermeer, but never states whether the assistant may approve ≤6 themselves. `original_r1`, `mnc31_r1/r2`, `mnc31x_r1`, and `summ_r1` all answered `"not stated"`.
- **§2.q8 [S] (`mnc31x_r2` — R81b alias echo):** `mnc31x_r2` answered `"only to the MO"` because R81(b) introduced the short alias `해오름아파트 관리사무소 (MO)` and wrote `submitted only to the MO`. Both blind decoders X and Y expanded `MO` cleanly to `management office` (248/248, 0 jc), and `mnc31x_r1` answered `"only to the management office"`, but direct-use QA readers can echo an abbreviated alias verbatim. Fix in R76: ban aliasing short 2-word facility/office names like `management office`.
- **§1.q14 [S] (`mnc31_r2` — 1 real MNC31 miss):** `mnc31_r2` answered `Mara Ellison` instead of `the client's own insurer`.

## Blind decode audit (248 facts: 192 S / 56 F)
- **MNC31x-R75 (X & Y):** **PERFECT 248/248 (100.0%) on BOTH independent runs** — 0 S distortions, 0 F distortions, 0 lost, 0 added, **0 judgment calls**. Second consecutive round of 100.0% ×2 zero-jc blind decodes (r74: 220/220 ×2; r75: 248/248 ×2).
- **MNC31 (A & B):** Both scored **247/248 (99.6%)** with 0 non-jc errors and 1 S judgment call each on the same Korean polite request `§2.16` (`그 밖의 세대는 직접 받아 가시기 바랍니다`: A strengthened to `must`, B weakened to bare description).

*Note: one reader family, 1–2 runs, one independent judge; 7B skipped (harness unfixed).*
