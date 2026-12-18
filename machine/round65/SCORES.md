# Round 65 — SCORES (2026-12-17)

Fully blind round: independent no-context author (1 retry for profile/check compliance: `AUTHOR-R65-RETRY1.md`), passages in English (§1 instructions), Japanese (§2 everyday notice, kana + kanji), Hungarian (§3 instructions, Latin with ő/ű) and Hebrew (§4 instructions, unpointed RTL). 60 questions (49 S / 11 F; 21 two-hop), sealed (`questions.sealed.sha1` verified unchanged) until every encoding and baseline was hashed (`encoded_before_questions.sha1`). Fresh no-context frontier helpers for every encoder, baseline writer, reader and decoder; independent judge (`decodes/judgments.json`). Strict regex scoring (`tools2/score.py . -m`), no overrides.

## Forms
- **MNC31** (frozen main, unchanged: `MNC31-RULES.md` sha1 `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` sha1 `825d79ef`, byte-identical to `machine/mnc31/`). Ready counter before this round: **0/3**. Round 64 NOTES fix 1 applied as an encoder dispatch note in `dispatch/enc_mnc31.txt` (obligations as explicit `must` lines, actorless subjectless permissions, reflexives, indefinite articles).
- **MNC31x-R65** (experimental x: R1–R58 unchanged + new R59–R64, STEP 4 (bf)–(bk)). Target: `round(0.85 × 2952) = 2509` o200k. Consecutive qualifying rounds before this round: **0/2**.

## Tokens (tiktoken `o200k_base` / `cl100k_base`; per-section `o200k_base`)
| Text | o200k (saved) | cl100k (saved) | §1 en | §2 ja | §3 hu | §4 he | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| original | 3984 (0.0%) | 6337 (0.0%) | 797 | 551 | 1427 | 1209 | – |
| **MNC31 (frozen main, no key)** | **2952 (25.9%)** | **3087 (51.3%)** | 796 | 381 | 884 | 891 | +475 vs terse; +104 vs r64 MNC31 (2848) |
| **MNC31x-R65** | **2509 (37.0%)** | **2615 (58.7%)** | 714 | 304 | 749 | 742 | **target 2509 met** (15.0% below MNC31; +32 vs terse) |
| terse English | 2477 (37.8%) | 2544 (59.9%) | 678 | 323 | 745 | 731 | – |
| summarize | 2814 (29.4%) | 4277 (32.5%) | 575 | 362 | 1039 | 838 | – |
| LLMLingua-2 0.66 | 2616 (34.3%) | 4182 (34.0%) | 503 | 345 | 982 | 786 | pre-chunked ≤512 |
| LLMLingua-2 0.5 | 2010 (49.5%) | 3171 (50.0%) | 387 | 261 | 759 | 603 | pre-chunked ≤512 |

## Direct use — strong reader (strict regex, 60 q: 49 S / 11 F, 21 hop2)
| Text | Run 1 | Run 2 | S (49) | F (11) | hop2 (21) |
|---|---:|---:|---:|---:|---:|
| original | 60/60 (100.0%) | – | 49/49 | 11/11 | 21/21 |
| **MNC31 (frozen main)** | **60/60 (100.0%)** | **60/60 (100.0%)** | **49/49 ×2** | **11/11 ×2** | **21/21 ×2** |
| **MNC31x-R65** | **60/60 (100.0%)** | **60/60 (100.0%)** | **49/49 ×2** | **11/11 ×2** | **21/21 ×2** |
| terse English | 59/60 (98.3%) | 59/60 (98.3%) | 48/49 ×2 | 11/11 ×2 | 21/21 ×2 |
| summarize | 59/60 (98.3%) | – | 48/49 | 11/11 | 21/21 |
| LLMLingua-2 0.66 | 49/60 (81.7%) | – | 42/49 | 7/11 | 17/21 |
| LLMLingua-2 0.5 | 38/60 (63.3%) | – | 33/49 | 5/11 | 11/21 |

### Miss classification (no overrides)
- **MNC31:** 0 misses across both runs.
- **MNC31x-R65:** 0 misses across both runs.
- **original:** 0 misses.
- **terse §1.q15 ×2 (S)** ("A client asks to move a restock visit. Who may move it?"): gold = the assistant (you), once, free. Terse line 6 wrote `A client may move a restock visit once, free.` → **baseline payload loss (actor flip)**.
- **summarize §1.q15 (S):** summarize line 5 wrote `A restock visit can be moved once, free` (passive, actor dropped) → reader answered `not stated` → **baseline payload loss**.
- **LLMLingua-2 0.66 (11 misses: 7 S, 4 F) and 0.5 (22 misses: 16 S, 6 F):** compressed-text losses across all 4 sections (not classified individually).
- **Gold/scorer artefacts:** none found in this round.

## Blind decode (independent judge; 209 atomic facts: 176 S / 33 F)
| Decode | Kept | S changed_rule | S descriptive_not_prohibitive | S lost | F dist / lost | Added | Judgment calls |
|---|---:|---:|---:|---:|---:|---:|---:|
| **MNC31 A** | **209/209** | **0** | **0** | **0** | **0 / 0** | **0** | **0** |
| **MNC31 B** | **209/209** | **0** | **0** | **0** | **0 / 0** | **0** | **0** |
| MNC31x-R65 X | 204/209 | 4 (2 non-jc, 2 jc) | 0 | 0 | 1 (jc) / 0 | 0 | 3 |
| MNC31x-R65 Y | 206/209 | 2 (0 non-jc, 2 jc) | 0 | 0 | 1 (jc) / 0 | 0 | 3 |

Detail of MNC31x-R65 decode distortions (0 losses, 0 invented, 0 `descriptive_not_prohibitive`, 0 obligation-as-description, 0 statement-to-prohibition):
- `1.27` (X only, S, non-jc): original `you may place a restock order on that client's behalf` → X wrote `they may place...` (actor shifted to facilities manager). Caused by payload line 8 dropping `you` after a third-party condition clause (`A client's own facilities manager writes: may place a restock order on that client's behalf.`).
- `3.39` (X only, S, non-jc): original `Ön az ügyfél nevében is leadhat rendelést` (you may place an order) → X wrote `they may place...` (actor shifted to site manager). Same root cause on payload line 51 (`Customer's own site manager asks: may place an order on the customer's behalf.`).
- `3.26` (X & Y, S, judgment call): original Hungarian `lehet felszámítani` (may be charged) → `late fees are charged for ≤5 days` (permission became a bare statement; ≤5-day cap kept). Payload line 44 kept terse's `are charged` without restoring `may be charged`.
- `3.58` (X & Y, S, judgment call): original `a sofőr már úton van` (already on the way) → `the driver is on the way` (dropped `already`). Payload line 60 dropped `already`.
- `2.27` (X & Y, F, judgment call): original verbless contact label `お問い合わせ：管理事務室…` → `Send inquiries to management office…` (label turned into an imperative instruction). Payload line 36 wrote `Send inquiries to…`.

## Verdict
- **MNC31 (frozen main): PASS.** 60/60 ×2 direct use (S 49/49 ×2) AND 209/209 kept with 0 S distortions and 0 losses in both blind decodes (0 judgment calls). **Ready counter MNC31 advances to 1/3.**
- **MNC31x-R65: FAIL (strict decode gate; 0/2 consecutive).** Met size target (2509 o200k, 15.0% below MNC31, 37.0% saved) and scored 60/60 ×2 direct use (S 49/49 ×2), with 0 losses and 0 `descriptive_not_prohibitive`, but had 4 S (2 non-jc) and 2 S (0 non-jc) decode distortions.
- **Not a new best** (current best unchanged; MNC31 needs 3 consecutive blind passes to meet the ready bar).
- **7B (secondary):** 7B skipped: harness unfixed (round 64 NOTES fix 5).
- **Limits:** one reader family, 1–2 runs per form, one independent judge, one encoder sample.
