# Round 42 scores (2026-11-28, run ~18:53-~20:00 CT) — fully blind, independent author
Texts: originals.txt written by an independent no-context author (§1 en canoe-builder assistant instructions / §2 ko apartment kimchi-making-day notice / §3 pt-BR and §4 tr small-business assistant instructions; 3,765 o200k / 4,813 cl100k tokens; 623/277/595/575 words). **60 questions** (38 S, 22 F; 18 hop-2/three-rule chains; about 1/3 in ko/pt/tr). questions.json sealed in round42_sealed until both payloads were encoded and hashed (encoded_before_questions.sha1), then copied (questions.sha1). Author template = r41 + fixes (no catch-all approver rule when a gold is "approver not stated"; reject regexes must not fire on shown working).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563, identical to rounds 31-41). MNC28x-R42 = experimental probe: terse-writer layer + rails only (no role:/label lines, roles folded into first mention, one-item qualifier on its own line BEFORE its item, prohibitions keep their object noun). See MNC28x-R42-RULES.md. Both encoded by no-context encoder helpers from the rules + originals.txt only (never saw questions).
Readers: fresh no-context frontier helpers given only the text + questions (one reader family; isolation by instruction only). Baselines a/b by separate no-context helpers. LLMLingua-2 run locally (0.66, 0.5). Decode judge: independent no-context helper (originals + 4 decodes only). Scoring: the author's regexes, no overrides.

## Tokens (tiktoken)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3765 | 0 | 4813 | 0 |
| MNC28 (main) | 2527 | 32.9% | 2590 | 46.2% |
| MNC28x-R42 (probe) | 2595 | 31.1% | 2666 | 44.6% |
| terse English (a) | 2046 | 45.7% | 2119 | 56.0% |
| summarize (b) | 2453 | 34.8% | 2988 | 37.9% |
| LLMLingua-2 0.66 | 2480 | 34.1% | 3192 | 33.7% |
| LLMLingua-2 0.5 | 1922 | 49.0% | 2453 | 49.0% |
No key for any version (break-even 0).

## Direct use, strong reader (60 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 60/60 | – | none |
| MNC28 | 60/60 | 60/60 | none |
| MNC28x-R42 | 60/60 | 60/60 | none |
| terse | 60/60 | 60/60 | none |
| summarize | 60/60 | – | none |
| LLMLingua-2 0.66 | 51/60 (S 37/38) | – | §1.q14 should→required (safety); 8 F misses, mostly lost amounts in §2/§4 |
| LLMLingua-2 0.5 | 48/60 (S 33/38) | – | 5 S misses (should→required ×2, wrong limit type, express scope, actor) + 7 F |
Every faithful text hit the ceiling again, so this question set cannot separate MNC28, x, terse and summarize.

## Blind decode (independent judge; 181 facts, 122 S / 59 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 181 | 0 | 0 | none |
| MNC28 B | 181 | 0 | 0 | none |
| MNC28x A | 180 | 0 | 1 lost (§2 reason why cabbage payment is non-refundable) | 2 accurate "approver not stated" notes |
| MNC28x B | 180 | 0 | 1 lost (same) | same 2 notes |

## Verdict
- **MNC28 main: PASS** (60/60 ×2; decode 181/181 ×2, 0 errors). Rules unchanged since r31 → **ready counter: MNC28 4 consecutive** (3/3 bar met; r41 was 3/3).
- **MNC28x-R42 probe: safety-clean but no gain** — the R41 scope/prohibition fixes worked (no S errors, no scope miss), but the encoder output was LONGER than main (31.1% vs 32.9% o200k) and 14.6 points short of terse. Not promoted.
- **Not a new best.** Terse English saved the most of any text at 100% (45.7% o200k / 56.0% cl100k).

## 7B (secondary weak reader)
r42 7B queue started in the background (3 runs × MNC28 / original / MNC28x); pending. r41 7B: the 7B returned malformed JSON for MNC28 in all 3 runs (deterministic, temp 0) and for the original in 1 of 3, so those runs are unscorable (lenient parse gives 11/60 and 9/60, parse failures not answers). Valid runs: original 40-42/60 (66.7-70.0%), MNC28x 31-34/60 (51.7-56.7%). Weak-reader result for r41: x below the original; MNC28 no usable data.
Bench-v1: not run this round.
Gmail: not checked this run (once per day; already checked earlier today).
GitHub: pushed (commit 9953087). Weekly usage after round: 41.9%.
