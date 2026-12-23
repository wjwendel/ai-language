# Round 69 — SCORES (2026-12-23)

- **Blind protocol:** independent author (en/ko/pt/de; §1 English Fernhollow Stained-Glass Restoration Studio, §2 Korean apartment shared-laundry / pipe-maintenance residential notice, §3 Portuguese Maré Alta Tile Restoration Workshop, §4 German Silberklang historical musical-clock / music-box workshop); 60 questions (15/section; 50 S / 10 F; 8 hop2).
- **Seals verified:** `questions.json` sha1 `f96b02a4d5850812872d47e279cc6cba72e042ca` matches `round69_sealed/questions.sealed.sha1`; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Frozen main:** MNC31 (`MNC31-RULES.md` `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` `825d79ef`, dispatch note unchanged).
- **Experimental x:** MNC31x-R69 (keeps R65–R72; adds R73 recurring weekly schedule `Every <Weekday>`, R74 explicit `approver not stated here`, R75 R49 over-limit noun / causal `resulted from` / unabbreviated `technician` / emergency `must`; size target `0.85 × 2744 = 2332` o200k).
- **Readers & judge:** fresh no-context frontier helper subagents (same model family); 1 independent decode judge (261 facts: 220 S / 41 F). 7B skipped (harness unfixed).

## Summary table
| Text | o200k tokens (saved) | cl100k tokens (saved) | Direct use, strong (strict) | Safety S (50) | F (10) | hop2 (8) | Blind decode (261 facts: 220 S / 41 F) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **original** | 3252 (0.0%) | 4071 (0.0%) | 58/60 (96.7%) [60/60 audited] | 48/50 | 10/10 | 8/8 | – | reference |
| **MNC31 (frozen main, no key)** | 2744 (**15.6%**) | 2812 (**30.9%**) | 56/60 (93.3%) ×2 [**60/60 ×2 audited**, 0 real misses] | 46/50 ×2 | **10/10** ×2 | **8/8** ×2 | **A: 261/261 (100% — 0 S dist, 0 S lost, 0 F, 0 added, 0 jc); B: 261/261 (100% — same)** | **STRICT FAIL** (4 regex bugs only; **audited clean 60/60 ×2 + 261/261 ×2**); strict ready counter **MNC31 0/3** |
| **MNC31x-R69** | 2325 (**28.5%**, **−15.3% vs MNC31; target 2332 MET by −7**) | 2390 (**41.3%**) | 56/60 (93.3%) [60/60 audited] and 54/60 (90.0%) [58/60 audited] | 46/50 and 44/50 | **10/10** ×2 | **8/8** ×2 | X: 254/261 (6 S jc, **0 non-jc S, 0 S lost**, 1 F lost, 0 added); Y: 257/261 (3 S jc, **0 non-jc S, 0 S lost**, 1 F lost, 0 added) | **FAIL** (6/3 S jc + 2 real misses in r2 from `Spieluhren`→`musical clocks`); promo **0/2** |
| terse English | 2216 (31.9%) | 2279 (44.0%) | 58/60 (96.7%) and 55/60 (91.7%) | 48/50 and 45/50 | 10/10 ×2 | 8/8 ×2 | – | 2 real misses in r2 (`Spieluhren`→`musical clocks`) + regex bugs |
| summarize | 2407 (26.0%) | 2907 (28.6%) | 57/60 (95.0%) | 47/50 | 10/10 | 8/8 | – | 1 real S miss (§1.q13 recommended→required) + regex bugs |
| LLMLingua-2 (0.66) | 2116 (34.9%) | 2720 (33.2%) | 45/60 (75.0%) | 37/50 | 8/10 | 8/8 | – | severe safety losses |
| LLMLingua-2 (0.50) | 1656 (49.1%) | 2128 (47.7%) | 36/60 (60.0%) | 29/50 | 7/10 | 7/8 | – | severe safety collapse |

## Direct-use miss audit
- **MNC31 (r1: 4 strict misses; r2: 4 strict misses — 0 real misses):**
  - `§1.q14` & `§4.q15` ("Is that forbidden?"): both runs answered `"no, ... is not forbidden"` (and `original_1` answered identically); falsely rejected by `^\W*no\b` in `reject`.
  - `§3.q11` & `§4.q11` ("Does the text say who may reschedule/move ...?"): both runs answered `"no, no actor is named"` — 100% semantically identical to gold `"not stated (... without naming who)"`; missed `accept` only because `accept` listed `no one (is )?named` instead of `no (one|actor) (is )?named`.
- **MNC31x-R69 (r1: 4 strict / 0 real; r2: 6 strict / 2 real):**
  - Same 4 regex bugs as MNC31 in both runs.
  - Real misses in r2 only: `§4.q8` and `§4.q13` (both answered `"not stated"`, identical to `terse_2`) because terse English translated German `Spieluhren` as `musical clocks` instead of `music boxes`, so the literal reader did not match the question's `music box`.
- **Baselines:**
  - `terse_2`: same 2 real misses (`§4.q8`, `§4.q13`) from `Spieluhren`→`musical clocks`.
  - `summ_1`: 1 real S miss (`§1.q13`: turned `recommended, not required` into `required`).
  - `llm066_1` (45/60, S 37/50) and `llm05_1` (36/60, S 29/50): widespread safety collapse.

## Blind decode breakdown (261 facts: 220 S / 41 F)
- **MNC31 Decode A & B:** **261/261 kept ×2** — **0 S distortions, 0 S losses, 0 F distortions/losses, 0 added, 0 judgment calls.**
- **MNC31x-R69 Decode X:** **254/261 kept** — 6 S judgment calls (`the email assistant` → `an email assistant` ×3; `the condition report` → `a condition report` ×3), **0 non-jc S distortions, 0 S losses**, 1 F lost (`2.02` §2 opening announcement sentence cut in STEP 3), 0 added.
- **MNC31x-R69 Decode Y:** **257/261 kept** — 3 S judgment calls (`the condition report` → `a condition report` ×3), **0 non-jc S distortions, 0 S losses**, 1 F lost (`2.02`), 0 added.
- **R73, R74, R75 verification:** **100% held** across both Decode X and Decode Y (zero recurring-schedule, unnamed-approver, R49-noun, causal, `technician`, or emergency `must` distortions).
