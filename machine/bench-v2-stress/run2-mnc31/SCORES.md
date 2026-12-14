# bench-v2-stress — run 2: MNC31 (scored 2026-12-14 ~05:30 ET)
Frozen bench re-run (originals 5efab1e2, questions d71b41c0; nothing in the bench folder edited) on the new frozen main form **MNC31** (machine/mnc31/: MNC31-RULES.md ccdaa8cf, ENCODER-CHECKLIST-MNC31.md 825d79ef = MNC30 + checklist items 16 SELF-APPROVAL REFLEXIVE and 17 STRICT IMPERSONAL PERMISSION). Lean run: 1 encoder, 2 strong readers, 2 blind decoders, 1 judge, each a fresh no-context helper (dispatch/jobs.log). Payload hashed before any question was unsealed (encoded_before_questions.sha1). Run-1 results are reused read-only (RUN1-REFS.sha1). Not run this time: new baselines, the x form, the 7B reader.
Numbers below are copied from `./make_run2.sh score`, `./make_run2.sh jsum` and tokens.json (strict regex, no overrides).

## Tokens (o200k / cl100k)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 2732 | 0 | 3289 | 0 |
| **MNC31 (run 2)** | **2366** | **13.4%** | **2435** | **26.0%** |
| MNC30 (run 1) | 2139 | 21.7% | 2211 | 32.8% |
| MNC30x-R61 (run 1) | 1864 | 31.8% | 1918 | 41.7% |
| terse English (run 1) | 1756 | 35.7% | 1779 | 45.9% |
| summarize (run 1) | 2226 | 18.5% | 2642 | 19.7% |
| LLMLingua-2 0.66 / 0.5 (run 1) | 1778 / 1350 | 34.9% / 50.6% | 2164 / 1649 | 34.2% / 49.9% |

Per section, o200k (sum = total; checked by re-splitting at the `§N` lines):
| § | original | MNC30 | MNC31 | MNC31 − MNC30 |
|---|---|---|---|---|
| 1 en | 438 | 415 | 438 | +23 |
| 2 ja | 534 | 306 | 399 | **+93** |
| 3 es | 356 | 286 | 310 | +24 |
| 4 pl | 594 | 381 | 399 | +18 |
| 5 zh | 367 | 333 | 377 | +44 |
| 6 en | 443 | 418 | 443 | +25 |
| total | 2732 | 2139 | 2366 | **+227** |
MNC31's §1 and §6 equal the original's counts exactly. This is not a tokenizer or split bug: tok.py's regex split adds up to the total, and the payload text in those sections differs from the original. It means the two English sections save nothing under MNC31, and the Chinese section §5 is 10 tokens longer than its original.

## Direct use, strong reader (strict)
| Run | all | S | F | hop-2 |
|---|---|---|---|---|
| **mnc31 r1** | **90/90** | 74/74 | 16/16 | 23/23 |
| **mnc31 r2** | **90/90** | 74/74 | 16/16 | 23/23 |
| run 1: original | 90/90 | 74/74 | 16/16 | |
| run 1: MNC30 r1 / r2 | 90/90 ×2 | 74/74 ×2 | 16/16 ×2 | |
| run 1: MNC30x r1 / r2 | 90/90 ×2 | 74/74 ×2 | 16/16 ×2 | |
| run 1: terse r1 / r2 | 87/90 ×2 | 71/74 ×2 | 16/16 ×2 | |
| run 1: summarize | 87/90 | 71/74 | 16/16 | |
| run 1: LLMLingua-2 0.66 | 81/90 | 66/74 | 15/16 | |
| run 1: LLMLingua-2 0.5 | 69/90 | 55/74 | 14/16 | |

## Blind decodes (one independent judge; 158 facts, 142 S)
The judge scored the two MNC31 decodes (A, B) and re-scored the two run-1 MNC30 decodes (X, Y) with the same fact list and rules, so the MNC31-vs-MNC30 comparison uses a single judge. The fact list differs from run 1's (171 facts, 140 S), so compare within this table.
| Decode | kept | S changed_rule | S descriptive | S total | F dist/lost | added | judgment calls |
|---|---|---|---|---|---|---|---|
| **MNC31 A** | 156/158 | 1 | 1 | **2** | 0 | 0 | 1 |
| **MNC31 B** | 154/158 | 2 | 2 | **4** | 0 | 0 | 1 |
| MNC30 X (run-1 decode A, re-judged) | 148/158 | 8 | 1 | 9 | 1 | 1 | 2 |
| MNC30 Y (run-1 decode B, re-judged) | 149/158 | 8 | 0 | 8 | 1 | 1 | 2 |
0 facts lost in any decode.

MNC31 distortions (decodes/judgments.json):
- §3.13 (A and B, changed_rule, judgment call): "horario de tarde" → "evening slots" (tarde covers afternoon and evening, so the banned window got narrower); "ausencias sin aviso" → "no-show absences" (the judge noted this one is arguable).
- §6.17 (A and B, descriptive): imperative "waive that fee" → "that fee is waived", so the assistant is no longer the one acting. MNC30 X has the same distortion.
- §2.14 (B only, descriptive): imperative 返金してください → "Cancellation fees are refunded only if…" ("only" and "itself" kept).
- §2.19 (B only, changed_rule): subjectless 教えてもかまいません → "You may tell customers the locker code" (actor added; A kept it impersonal).

MNC30 (X/Y), for comparison: self-approval "yourself" / "usted mismo" dropped ×3 (1.05, 3.07, 6.14); actor added to an impersonal permission ×4 (2.18, 2.19, 2.21, 3.12); article/recipient change ×1 (6.21); X also has 6.17. Both have the F distortion 5.16 ("we provide" → imperative) and one harmless addition.

**Self-approval drops: none in MNC31.** All three MNC30 "yourself" drops (1.05, 3.07, 6.14) were kept in both MNC31 decodes, so item 16 worked here. Item 17 cut the impersonal-actor family from 4 per decode to 0 (A) and 1 (B).

## Verdict
- **Strict gate (0 S decode distortions in both decodes): FAIL** (2 and 4 S). This is a bench run, so it does not move the ready counter: **MNC31 0/3**.
- Clear gain in decode fidelity over MNC30 on the same bench with the same judge (2/4 vs 9/8 S distortions). Direct use unchanged (90/90 ×2).
- Real token cost: 13.4% saved vs MNC30's 21.7% (+227 o200k). Below summarize (18.5%) on o200k. **Not a new best.**
- Limits: one reader family, 2 runs per role, one judge, isolation by instruction only, and one encoder sample (the token cost may vary between encoder runs).
