# Round 76 — SCORES (2026-12-25, fully blind; en/zh/es/sv)

- **Seal:** `36ca752be7343cb518563e8a3fac3c751280cd0b` (`questions.json` verified against `round76_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing).
- **Questions:** 60 total (47 S / 13 F, 9 hop2; 15 per section: §1 en, §2 zh, §3 es, §4 sv).
- **Frozen main:** `MNC31` (`ccdaa8cf` + checklist `825d79ef`).
- **Experimental:** `MNC31x-R76` (`14e31752`, R1–R80 + R81a/c + R81b-R76 no short-noun facility/office acronyms in safety/location lines).
- **x size target:** `round(0.85 × 2835) = 2410` o200k. **MNC31x-R76 = 2698 o200k (MISSED target by +288: −4.8% vs MNC31; terse was 2408 o200k and STEP 2 restorations added +290 tokens).**

| Form | o200k (saved) | cl100k (saved) | Direct-use QA (strong, strict) | Blind decode (302 facts: 271 S / 31 F) | Verdict |
|---|---|---|---|---|---|
| original | 3241 (0.0%) | 3839 (0.0%) | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | control |
| **MNC31 (frozen main, no key)** | **2835 (12.5%)** | **2896 (24.6%)** | **59/60** (r1) & **59/60** (r2) (**60/60 & 60/60 audited**; **S 47/47 [100%] ×2**, F 12/13, hop2 9/9; both missed only F `§1.q4` with `"not stated"` on a verbatim sentence) | **A & B: BOTH 302/302 (100.0%, 0 jc)** — 0 S dist, 0 F dist, 0 lost, 0 added | **STRICT FAIL** (59/60 strict on F `§1.q4`, though **100% safety 47/47 ×2 + 100% blind decode 302/302 ×2 zero-jc**) → strict ready **0/3** |
| **MNC31x-R76 (R1–R80 + R81a/c + R81b-R76)** | 2698 (**16.8%**; −4.8% vs MNC31, **MISSED −15% target 2410**) | 2745 (**28.5%**) | **60/60** (r1) & **59/60** (r2) (**60/60 & 60/60 audited**; **S 47/47 [100%] ×2**, F 13/13 & 12/13, hop2 9/9; r2 missed only F `§1.q4`) | **X & Y: BOTH 299/302 (99.0%)** — 1 non-jc S (`1.66` R52 `any other door, any alarm or any safe`), 1 jc S (`3.64` same R52 pattern in es), 1 jc F (`3.44`), 0 lost, 0 added | **STRICT FAIL** (missed −15% target + 1 non-jc S dist from R52 example wording) → promo **0/2** |
| terse English | 2408 (**25.7%**) | 2445 (**36.3%**) | **59/60** (S 47/47, F 12/13, hop2 9/9; same F `§1.q4`) | – | baseline |
| summarize | 3231 (**0.3%**) | 3828 (**0.3%**) | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | baseline |
| LLMLingua-2 0.66 | 2121 (**34.6%**) | 2549 (**33.6%**) | 50/60 (S 39/47, F 11/13, hop2 7/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1651 (**49.1%**) | 1976 (**48.5%**) | 40/60 (S 32/47, F 8/13, hop2 3/9) | – | baseline (safety fail) |

## Direct-use QA miss audit
- **§1.q4 [F] (closed-world wording ambiguity on verbatim sentence):** Question asks *"Is the inbox checked at 12:00 on a workday?"* with gold `"no, it is checked at 09:00 and at 15:00"`. Both `originals.txt` and `payload_mnc31.txt` state verbatim: `"Check the inbox at 09:00 and at 15:00 on workdays."` (without the word `"only"`). Four literal readers (`mnc31_r1`, `mnc31_r2`, `mnc31x_r2`, `terse_r1`) answered `"not stated"`. Zero safety misses occurred on MNC31, MNC31x-R76, or terse English (**47/47 S = 100.0%** across all of them).

## Notes
- One reader family, 1–2 runs per form, one independent blind decode judge.
- Local 7B skipped (harness `tools2/run7b.py` still unfixed).
- Not a new best.
