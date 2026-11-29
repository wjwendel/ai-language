# Round 44 scores (2026-11-28, run ~21:49-~22:50 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en racket-stringing shop assistant instructions / §2 ja winter programming-class notice / §3 it and §4 vi small-business assistant instructions; 3,125 o200k / 3,961 cl100k tokens). **59 questions** (40 S, 19 F; 12 hop-2). Sealed in round44_sealed until both payloads were encoded and hashed, then copied (questions.sha1).
Versions: **MNC28 = main, frozen** (sha1 f70a3563). **MNC28x-R44** = probe: starts from the separate writer's terse baseline; mandatory one-item-qualifier checklist (step A); safety edits only where terse differs (step B; no "approver not stated" notes); measured token cuts (step C). See MNC28x-R44-RULES.md / NOTE-mnc28x.md. Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local. Decode judge: independent no-context helper. Scoring: author's regexes, no overrides.

## Tokens (tiktoken)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3125 | 0 | 3961 | 0 |
| MNC28 (main) | 2101 | 32.8% | 2178 | 45.0% |
| MNC28x-R44 (probe) | 1835 | 41.3% | 1895 | 52.2% |
| terse English (a) | 1827 | 41.5% | 1886 | 52.4% |
| summarize (b) | 2187 | 30.0% | 2707 | 31.7% |
| LLMLingua-2 0.66 | 1985 | 36.5% | 2524 | 36.3% |
| LLMLingua-2 0.5 | 1536 | 50.8% | 1918 | 51.6% |

## Direct use, strong reader (59 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/59 (S 39/40) | – | §1.q2 |
| MNC28 | 56/59 (S 38/40) | 57/59 (S 39/40) | §2.q1 ×2 (F, one-item qualifier scope), §4.q4 ×2, r1 §1.q2 |
| MNC28x-R44 | 57/59 (S 38/40) | 57/59 (S 38/40) | §1.q2 ×2, §4.q4 ×2 |
| terse | 57/59 (S 38/40) | 57/59 (S 38/40) | §1.q2 ×2, §4.q4 ×2 |
| summarize | 58/59 (S 39/40) | – | §4.q4 |
| LLMLingua-2 0.66 | 50/59 (S 37/40) | – | |
| LLMLingua-2 0.5 | 45/59 (S 34/40) | – | |
§1.q2 and §4.q4 have gold "needs approval, approver not stated" (the original says only "needs approval" for grip orders over 10 / restoration quotes, while the owner approves neighbouring cases). Readers named the owner on almost every text, including the original (§1.q2) and the summary (§4.q4), so these are reader inferences the texts invite, not compression losses; raw scores keep them as misses. Apart from them: MNC28x and terse are perfect; MNC28 misses the §2 scope question in both runs.

## Blind decode (independent judge; 177 facts, 120 S / 57 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 175 | **2 distorted** (§2 eligibility: residency and the Dec 5 date misattached between the two student groups) | 0 | none |
| MNC28 B | 175 | **2 distorted** (same) | 0 | none |
| MNC28x A | 176 | **1 distorted** (§1 grip orders >10: decoder named Odile as approver; the payload says only "need approval", next to "≥7 need Odile's approval") | 0 | none |
| MNC28x B | 176 | **1 distorted** (same) | 0 | none |

## Verdict
- **MNC28 main: FAIL** (strict gate): it copied the source's "city-resident grade 4–6 + junior-high students who applied by 12月5日" order, which readers and both decodes misattached (F miss ×2, S decode distortion ×2). **Ready counter restarts: MNC28 0** (streak r39-r43 ended at 5).
- **MNC28x-R44 probe: FAIL** (strict gate) on one decoder-inferred approver ×2, though its step A qualifier checklist fixed exactly the scope error MNC28 made. Savings tie terse (41.3% vs 41.5%, 8 tokens more). Not promoted.
- **Not a new best.** Terse English remains the savings leader at the same direct-use score as x.

## 7B (secondary weak reader)
r44 7B queue started in the background; pending. r43 7B (3 runs each; one MNC28 run failed to produce output): MNC28 64.4-71.2%, MNC28x 64.4-67.8%, original 61.0-69.5% — overlapping spreads, ties.
Bench-v1: not run. Gmail: not checked (once per day; checked earlier today).
GitHub: pushed (commit 5cba7be). Weekly usage after round: 44.7%.
