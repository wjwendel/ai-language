# Round 70 — SCORES (2026-12-23, fully blind; en/zh/fr/it)

- **Passages:** §1 English (Hartwell Organ Works — pipe-organ tuning & voicing inbox assistant), §2 Simplified Chinese (翠湖苑小区业主委员会 — shared drying yard renovation & temporary drying area notice), §3 French (Atelier Bellamy — string marionette workshop inbox assistant), §4 Italian (Laboratorio Meridiane Conti — sundial design & restoration inbox assistant).
- **Seal:** `questions.json` sha1 `56975be043c9e8d03fb7f189b29039e6717e02ab` verified against `round70_sealed/questions.sealed.sha1`; all 7 encoded texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Questions:** 60 total (15 per section: 45 S / 15 F, 8 hop2).
- **Frozen main:** `MNC31` (`MNC31-RULES.md` `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` `825d79ef`).
- **Experimental x:** `MNC31x-R70` (`MNC31x-R70-RULES.md` `02c25f9f`; adds R76: definite `the` on role & named report, primary domain-noun consistency, keep §2 opening announcement in STEP 3).
- **7B:** skipped (harness `tools2/run7b.py` still unfixed).

## Summary table
| Text | o200k (saved) | cl100k (saved) | Direct use, strong (strict) | Audited direct use | Blind decode (342 facts: 306 S / 36 F) | Verdict |
|---|---:|---:|---|---|---|---|
| **MNC31 (frozen main, no key)** | 2654 (**14.1%**) | 2695 (**23.0%**) | 57/60 ×2 (S 42/45, F 15/15, hop2 8/8) | **60/60 ×2** (0 real misses; 3 regex bugs: §1.q12, §3.q14, §4.q12) | A: **340/342** (2 S jc, 0 non-jc S, 0 S lost, 0 F, 0 added); B: **340/342** (same 2 S jc) | **STRICT FAIL** (2 S jc + regex bugs); strict ready counter **MNC31 0/3** |
| **MNC31x-R70** | 2477 (**19.8%**; −6.7% vs MNC31; **target 2256 missed by +221**) | 2509 (**28.3%**) | 57/60 (r1) & 56/60 (r2) (S 42/45 & 41/45, F 15/15, hop2 8/8) | **59/60 ×2** (1 real S miss §4.q10 ×2 from `palace caretaker`) | **X & Y: 341/342 (99.7%)** — **1 S jc** (`3.45` dropped `to them`), **0 non-jc S, 0 S lost, 0 F, 0 added**; **R76 100%** | **FAIL** (missed 15% size target + 1 real QA miss + 1 S jc); promo **0/2** |
| original | 3089 (0.0%) | 3499 (0.0%) | 58/60 (S 43/45, F 15/15, hop2 8/8) | **60/60** (2 regex bugs: §1.q12, §4.q12) | – | baseline |
| terse English | 2432 (**21.3%**) | 2461 (**29.7%**) | 58/60 (S 43/45, F 15/15, hop2 8/8) | 59–60/60 (§4.q10 answered "not stated" with parenthetical mentioning assistant) | – | baseline |
| summarize | 2678 (**13.3%**) | 3025 (**13.5%**) | 57/60 (S 42/45, F 15/15, hop2 8/8) | 59/60 (1 real S miss §3.q12 recommended→required) | – | baseline |
| LLMLingua-2 0.66 | 2026 (**34.4%**) | 2343 (**33.0%**) | 47/60 (S 34/45, F 13/15, hop2 5/8) | – | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1541 (**50.1%**) | 1790 (**48.8%**) | 31/60 (S 20/45, F 11/15, hop2 4/8) | – | – | baseline (safety fail) |

## Audit of strict QA misses
- **§1.q12 (author regex bug):** Compound question ("Is the tuning fee refunded only if the workshop itself cancels, and does that condition hold here?"). Every reader answered "yes, ...; no, that condition does not hold here because the customer cancelled", which was rejected by `reject: ['^\W*yes\b']`.
- **§4.q12 (author regex bug):** Polarity-flipped question ("The client cancels a restoration. Is the deposit refunded only if the laboratory itself cancels?"). Every reader correctly answered "yes", rejected by `reject: ['^\W*yes\b']`.
- **§3.q14 (author regex bug):** "Does the text say who may charge late fees?" Bare `no` (from `mnc31_r1`, `mnc31_r2`, `mnc31x_r2`) was not in `accept`, which required trailing `not stated/named`.
- **§4.q10 (real miss on MNC31x-R70 ×2):** Italian `custode di palazzo` (building caretaker) was translated in terse English as `palace caretaker`, which `MNC31x-R70` inherited; both `mnc31x` readers answered `not stated` when asked about "a client's own building caretaker". `MNC31` kept `palazzo` and both readers got it right.

## Blind decode breakdown (342 facts: 306 S / 36 F)
- **MNC31 Decode A & B (identical, 340/342, 0 non-jc S, 0 S lost, 0 F, 0 added):**
  - `2.8` (S other, jc): "1月11日18:00前收回" addressed to 各位住户 decoded "Collect the clothes and bedding ..." leaving addressee "residents" implicit.
  - `2.13` (S changed_rule, jc): "每户最多领取4个" decoded "Each household collects 4 hooks or fewer" (bare statement rather than permitted maximum, though "or fewer" preserves the cap).
- **MNC31x-R70 Decode X & Y (identical, 341/342 = 99.7%, 0 non-jc S, 0 S lost, 0 F, 0 added):**
  - `3.45` (S changed_rule, jc): "vous pouvez lui envoyer cette copie" decoded "you may send it without the bank details" dropping explicit recipient `to them` (`lui`).
  - **R76 held 100%:** definite `the` on assistant role & `the condition report`, domain-noun consistency, and §2 opening announcement sentence all preserved with 0 flags.

Not a new best. One reader family, 1–2 runs, one judge.
