# Round 72 — SCORES (2026-12-23 CST)

Fully blind round: independent author (`en/ko/es/pl`, 60 questions: 48 S / 12 F, 9 hop2; seal `6fd40e01fc0e4872193228f4c76d3f0c0e012ef1` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing). Strong reader = fresh no-context frontier helpers; blind decode judge = independent no-context helper. Local 7B skipped (harness `tools2/run7b.py` still unfixed).

## Summary table
| Text | o200k tokens (% saved) | cl100k tokens (% saved) | Direct use, strong (strict) | Blind decode (296 facts: 244 S / 52 F) | Verdict |
|---|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 3055 (**20.5%**) | 3118 (**32.8%**) | 58/60 ×2 (**60/60 ×2 audited**, S 46/48 strict [48/48 audited], F 12/12, hop2 9/9) | **A & B: 296/296 (100.0%)** — 0 dist, 0 lost, 0 added, 0 jc | **STRICT FAIL** (2 author passage-contradiction q's; audited clean); strict ready counter **MNC31 0/3** |
| **MNC31x-R72** | 2644 (**31.2%**; −13.5% vs MNC31, target 2597 missed by +47) | 2697 (**41.9%**) | **60/60** (r1) & 58/60 (r2; **60/60 ×2 audited**, S 48/48 & 46/48, F 12/12, hop2 9/9) | X: **287/296** (3 non-jc S dist + 6 S jc, 0 lost, 0 F, 0 added); Y: **289/296** (3 non-jc S dist + 4 S jc, 0 lost, 0 F, 0 added); **R78 100%** | **FAIL** (missed −15% target by +47 + 3 non-jc S dist in X/Y); promo **0/2** |
| original | 3842 (0.0%) | 4642 (0.0%) | 58/60 (**60/60 audited**, S 46/48 strict, F 12/12, hop2 9/9) | – | baseline |
| terse English | 2492 (**35.1%**) | 2539 (**45.3%**) | 59/60 (S 47/48, F 12/12, hop2 9/9; 1 real S miss §3.q12) | – | baseline (safety fail) |
| summarize | 2893 (**24.7%**) | 3415 (**26.4%**) | 56/60 (S 44/48, F 12/12, hop2 9/9; 2 real S misses §1.q10, §3.q12) | – | baseline (safety fail) |
| LLMLingua-2 0.66 | 2502 (**34.9%**) | 3072 (**33.8%**) | 50/60 (S 38/48, F 12/12, hop2 9/9) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1925 (**49.9%**) | 2365 (**49.1%**) | 44/60 (S 33/48, F 11/12, hop2 7/9) | – | baseline (safety fail) |

## Direct-use QA audit
- **Author passage contradiction on `§1.q12` & `§3.q13` (2 strict misses):** In both §1 and §3, `originals.txt` contains an active rule naming the assistant (`"you may move it once"` / `"puede cambiarla una vez sin coste"`, explicitly tested and golded as `the assistant (you)` in `§3.q12`) AND a passive rescheduling sentence, while `§1.q12` and `§3.q13` ask "Does the text say who may move/change ... once to another date?" with gold `no, not stated`. Consequently `original_r1`, `mnc31_r1`, `mnc31_r2`, and `mnc31x_r2` all answered `yes, the assistant` (strict 58/60, **60/60 audited**, 0 real misses).
- **Real baseline safety misses:** `terse_r1` lost the assistant actor on `§3.q12` (answered `not stated`); `summ_r1` turned `recommended` into `required` on `§1.q10` and flipped the actor to `the client` on `§3.q12`.

## Blind decode breakdown (296 facts: 244 S / 52 F)
- **MNC31 Decode A & B: BOTH 296/296 (100.0%)** — 0 S distortions, 0 S losses, 0 F distortions/losses, 0 added, 0 judgment calls.
- **MNC31x-R72 Decode X (287/296) & Y (289/296) — 0 S losses, 0 F distortions/losses, 0 added, R78 100%:**
  - **3 non-jc S `changed_rule` distortions (both X & Y, §1/§3/§4):** `Private demonstrations: own limit 2/day` dropped `their` (`have their own limit of 2/day`), so both decoders expanded bare `own limit` to `your own limit` (assigning the limit to the assistant).
  - **3 S judgment calls (both X & Y, §1/§3/§4):** `tell customer technician on way` dropped indefinite `a`, expanded by both decoders to `the technician is on the way`.
  - **3 S judgment calls (X only, §1/§3/§4):** bare `contact number` in the booking/order form list expanded by X to `the contact number` instead of `a contact number`.
  - **1 S judgment call (Y only, §2):** `Rental not open to anyone; only those two cases.` dropped `just` from `not something just anyone may make`, reading as if nobody may apply before the semicolon.

Not a new best. One reader family, 1–2 runs, one judge.
