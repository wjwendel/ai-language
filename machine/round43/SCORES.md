# Round 43 scores (2026-11-28, run ~20:52-~21:50 CT) — fully blind, independent author
Texts: originals.txt written by an independent no-context author (§1 en / §2 zh underground-garage cleaning notice / §3 de and §4 id small-business assistant instructions; 3,410 o200k / 4,034 cl100k tokens). **59 questions** (43 S, 16 F; 24 hop-2/three-rule chains; about 1/3 in zh/de/id). Author template = r42 + a "harder" block (≥8 three-rule chains, ≥6 near-miss numbers, mergeable rule pairs, exception-to-exception questions). questions.json sealed in round43_sealed until both payloads were encoded and hashed (encoded_before_questions.sha1), then copied (questions.sha1).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563, identical to rounds 31-42). **MNC28x-R43 = experimental probe, new method:** the x encoder starts from the separate writer's terse baseline (a_terse.txt) and makes only minimal rail edits (definiteness, one-item qualifier, modality words, approvers, prohibition object nouns, emergency actors). See MNC28x-R43-RULES.md and NOTE-mnc28x.md. Both encoders were no-context helpers that never saw the questions.
Readers: fresh no-context frontier helpers given only the text + questions (one reader family; isolation by instruction only). LLMLingua-2 run locally. Decode judge: independent no-context helper. Scoring: the author's regexes, no overrides.

## Tokens (tiktoken)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3410 | 0 | 4034 | 0 |
| MNC28 (main) | 2643 | 22.5% | 2712 | 32.8% |
| MNC28x-R43 (probe) | 2239 | 34.3% | 2291 | 43.2% |
| terse English (a) | 2156 | 36.8% | 2202 | 45.4% |
| summarize (b) | 2246 | 34.1% | 2598 | 35.6% |
| LLMLingua-2 0.66 | 2239 | 34.3% | 2687 | 33.4% |
| LLMLingua-2 0.5 | 1741 | 48.9% | 2074 | 48.6% |
No key for any version (break-even 0).

## Direct use, strong reader (59 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 59/59 | – | none |
| MNC28 | 58/59 | 59/59 | r1 §2.q3 (F, scope) |
| MNC28x-R43 | 59/59 | 58/59 | r2 §2.q3 (F, scope) |
| terse | 58/59 | 58/59 | §2.q3 ×2 (F, scope) |
| summarize | 59/59 | – | none |
| LLMLingua-2 0.66 | 53/59 (S 42/43) | – | 1 S + 5 F |
| LLMLingua-2 0.5 | 50/59 (S 39/43) | – | 4 S + 5 F |
All compressed faithful texts: S 43/43 in every run. §2.q3 is a one-item qualifier ("仅发放给月卡车主和11月15日前登记的访客车辆": the date limits only visitor vehicles). MNC28, x and terse all kept the original's ambiguous-in-English word order ("monthly-pass owners + visitor vehicles registered before Nov 15"), and readers sometimes applied the date to both. The x rail for this (rule 3) was not applied by the encoder.

## Blind decode (independent judge; 222 facts, 162 S / 60 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 222 | 0 | 0 | none |
| MNC28 B | 222 | 0 | 0 | none |
| MNC28x A | 222 | 0 | 0 | 1 accurate "approver not stated" note |
| MNC28x B | 222 | 0 | 0 | same note |

## Verdict
- **MNC28 main: PASS** (S 43/43 ×2; decode 222/222 ×2). Rules unchanged → **ready counter: MNC28 5 consecutive**. Savings were low this round (22.5% o200k).
- **MNC28x-R43 probe: safety-clean, closest yet to terse** — starting from the terse text cut the gap from 14.6 points (r42) to 2.5 points (34.3% vs 36.8% o200k), with S 100% ×2 and a clean decode. Still does not beat terse, so not promoted (promotion would also restart the counter).
- **Not a new best.** Terse English saved the most at S 100% (36.8% / 45.4%), with one F scope miss in both runs.

## 7B (secondary weak reader)
r43 7B queue started in the background; pending. r42 7B: unusable — in 8 of 9 runs the 7B answered only the 15 §1 questions and stopped (valid JSON, 45 answers missing); the one complete run (original r3) scored 36/60. The 7B prompt needs to be split per section.
Bench-v1: not run. Gmail: not checked (once per day; checked earlier today).
GitHub: pushed (commit 1ce1ea1). Weekly usage after round: 43.5%.
