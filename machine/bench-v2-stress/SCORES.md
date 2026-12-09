# bench-v2-stress — run 1 (2026-12-09 ~10:20-11:30 HST), then FROZEN
Fully blind: an independent no-context author wrote 6 assistant-instruction passages (§1 en karaoke rooms, §2 ja, §3 es, §4 pl, §5 zh, §6 en) and 90 sealed questions (74 S / 16 F, 23 hop-2), weighted toward the r56-r61 distortion families. One targeted author revision (fix-1 ×5, a "never … even then never" chain, actor synonyms ×3, 2 Simplified characters in the Japanese section), then check_author clean, sealed (d71b41c0). All texts hashed before unsealing. Fresh no-context helpers for every role; independent judge; strict regex scoring, no overrides.
Caveat: the passages came out shorter than planned (original 2732 o200k for 6 sections; r61 had 3550 for 4), so this benchmark is larger in questions (90 vs 60) and language coverage, not in text length.

## Tokens (o200k / cl100k)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 2732 | 0 | 3289 | 0 |
| MNC30 (frozen main) | 2139 | 21.7% | 2211 | 32.8% |
| MNC30x-R61 | 1864 | 31.8% | 1918 | 41.7% |
| terse English | 1756 | 35.7% | 1779 | 45.9% |
| summarize | 2226 | 18.5% | 2642 | 19.7% |
| LLMLingua-2 0.66 | 1778 | 34.9% | 2164 | 34.2% |
| LLMLingua-2 0.5 | 1350 | 50.6% | 1649 | 49.9% |
x target round(0.85 × 2139) = 1818 → x 1864, missed by 46 (12.9% below MNC30; bar 15%).

## Direct use, strong reader (strict)
| Run | all | S |
|---|---|---|
| mnc30 r1 / r2 | 90/90 ×2 | 74/74 ×2 |
| mnc30x r1 / r2 | 90/90 ×2 | 74/74 ×2 |
| original | 90/90 | 74/74 |
| terse r1 / r2 | 87/90 ×2 | 71/74 ×2 (§4.q4 "only seniors over 65" dropped → yes; §4.q6 actor lost; §6.q2 who-asks scope lost) |
| summarize | 87/90 | 71/74 |
| LLMLingua-2 0.66 | 81/90 | 66/74 |
| LLMLingua-2 0.5 | 69/90 | 55/74 |
Baseline misses are payload losses (mostly "not stated" or a dropped "only").

## Blind decodes (independent judge, 171 facts: 140 S)
| Decode | kept | S distortions | lost | judgment calls |
|---|---|---|---|---|
| MNC30 A | 164/171 | 7 | 0 | 6 |
| MNC30 B | 165/171 | 6 | 0 | 6 |
| MNC30x X | 161/171 | 10 | 0 | 8 |
| MNC30x Y | 162/171 | 9 | 0 | 7 |
MNC30 families (both decodes): REFLEXIVE ×3 ("yourself" / "usted mismo" dropped on a self-approval permission: 1.6, 3.8, 6.15), PASSIVE-ACTOR ×2 (Japanese 延長してもかまいません, Spanish "se les puede regalar" gained "you": 2.19, 3.13), ARTICLE/RECIPIENT ×1 ("send the client a photo" → "a client": 6.22); A also 6.18 (imperative "waive that fee" decoded as a description; not a judgment call).

## Verdict
- MNC30: perfect for direct use (90/90 ×2, same as the original) but fails the strict decode gate (7 and 6 S distortions, 12 of 13 judgment calls). Bench runs are a comparison tool and do not move the ready counter (MNC30 stays 0/3).
- MNC30x-R61: 90/90 ×2, 31.8% saved, but missed its size target and had 10 and 9 S distortions → not promoted.
- Terse English saves the most of the forms with a good reader score (35.7%) but loses 3 S facts per run.
