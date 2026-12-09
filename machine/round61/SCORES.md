# Round 61 scores (run and scored 2026-12-09 ~09:50-10:30 HST; fully blind, independent author; en/zh/it/pl, 60 q: 46 S / 14 F, 17 hop-2)
Protocol: RUNBOOK.md. Author pass 1-2 on Dec 8 (that run died at the weekly reset, question seal broke); targeted author retry3 on 2026-12-09 (fresh helper, AUTHOR-R61-RETRY3.md) fixed §1.q3 (fix-1) and the courier question §1.q6 (hh); originals.txt unchanged (660eb190); questions resealed 050b4be3 before any encoder ran. Remaining check_author WARN r59-hh on §1.q10 is a heuristic false positive (free-delivery eligibility question, no actor in the answer). All texts hashed (encoded_before_questions.sha1) before questions were opened. Strong reader = fresh no-context frontier helpers; independent decode judge; strict scoring with the author's regexes, no overrides.

## Tokens (tok.py)
| Text | o200k | saved o200k | cl100k | saved cl100k |
|---|---|---|---|---|
| original | 3550 | 0 | 4111 | 0 |
| MNC30 (frozen main) | 2643 | 25.5% | 2711 | 34.1% |
| MNC30x-R61 | 2308 | 35.0% | 2368 | 42.4% |
| terse English | 2271 | 36.0% | 2328 | 43.4% |
| summarize | 2677 | 24.6% | 3044 | 26.0% |
| LLMLingua-2 0.66 | 2345 | 33.9% | 2729 | 33.6% |
| LLMLingua-2 0.5 | 1806 | 49.1% | 2096 | 49.0% |
x cost target: round(0.85 × 2643) = 2247 → x 2308, **missed by 61**; x is 12.7% below MNC30 (promotion bar ≥15%). MNC30 is +372 over terse, x +37 over terse (information only).

## Direct use, strong reader (strict, by regex)
| Run | all | S | F |
|---|---|---|---|
| mnc30_r1 | 58/60 | 44/46 | 14/14 |
| mnc30_r2 | 59/60 | 45/46 | 14/14 |
| mnc30x_r1 | 59/60 | 45/46 | 14/14 |
| mnc30x_r2 | 60/60 | 46/46 | 14/14 |
| original_r1 | 59/60 | 45/46 | 14/14 |
| terse_r1 | 57/60 | 43/46 | 14/14 |
| terse_r2 | 57/60 | 43/46 | 14/14 |
| summ_r1 | 58/60 | 44/46 | 14/14 |
| llm066_r1 | 52/60 | 41/46 | 11/14 |
| llm05_r1 | 47/60 | 38/46 | 9/14 |

## Miss classification (reported, never overridden)
- §3.q4 (S; "obbligatorio o facoltativo?", gold "required"): answered "mandatory" by mnc30 r1+r2, mnc30x r1, original, terse r1+r2, summ. The accept regex (required|must|yes|always|obbligatori) lacks "mandatory" → **gold-scorer artefact** (the original's reader misses it too). Counts as a miss in the strict numbers.
- §1.q14 (S; should-style, gold "recommended, not required"): mnc30 r1 and terse r1+r2 answered "must". MNC30 payload line 26 keeps "you should suggest that group a backup date" → for MNC30 a **reading error** (payload intact; the original's reader got it right). For terse, see a_terse.txt.
- §3.q9 (S; who may move a course): terse r1+r2 and summ "not stated" → baseline payload loss.
- LLMLingua-2 misses: mostly "not stated" → payload loss.

## Blind decodes (independent judge, 197 facts: 175 S / 22 F)
| Decode | kept | S distortions | lost | judgment calls |
|---|---|---|---|---|
| MNC30 A | 195/197 | 2 | 0 | 1 |
| MNC30 B | 195/197 | 2 | 0 | 1 |
| MNC30x X | 192/197 | 5 | 0 | 5 |
| MNC30x Y | 191/197 | 6 | 0 | 6 |
MNC30 A: 3.42 (Italian impersonal "si può cambiare" → "You may change", judgment call), 4.32 (Polish impersonal "można dać" → "You may give", not a judgment call). MNC30 B: 4.30 (Polish "można zabrać" → "Visitors may take", judgment call), 4.32 (same as A, not a judgment call). All four are the PASSIVE-ACTOR family (r60 s4-33 family recurred).
MNC30x X/Y: passive-actor 2.2, 2.18, 4.30 (+2.14 in Y), qualifier-noun drop 2.26 (首次借伞的居民 → "first-time borrowers"), over-limit noun drop 3.12 ("nello stesso corso" dropped); all judgment calls. No descriptive_not_prohibitive items, 0 facts lost in any decode.

## Verdict
- **MNC30: strict FAIL** — strong reader S 44/46 and 45/46 by regex (one gold-scorer artefact ×2, one reading error), and both decodes have 2 S distortions (passive-actor). **Ready counter MNC30: 0/3.**
- **MNC30x-R61: FAIL / does not count** — cost target missed (12.7% below MNC30, needs ≥15%), decodes 5 and 6 S distortions (all judgment calls). x consecutive 0/2. Its strong-reader runs were the best of any form this round (59/60 and 60/60; the one miss is the §3.q4 artefact).
- Not a new best.

## 7B (secondary)
queue7b.sh started 2026-12-09 10:09 HST (MemAvailable 12335 MB, no foreign llama-server on :8091). Addendum pending until queue7b.log says "queue done".
