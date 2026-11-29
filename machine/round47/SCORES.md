# Round 47 scores (2026-11-29, run ~03:52-~04:25 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en mushroom-farm assistant instructions / §2 ja neighbourhood Christmas-tree collection notice / §3 de firewood-supplier assistant instructions / §4 ru assistant instructions; 3,300 o200k / 4,344 cl100k tokens). **58 questions** (41 S, 17 F; 12 hop-2), with a new BOUNDARY block: every section has inclusive (以上/以下, "ab", "не менее", "up to and including") and exclusive (未満, "more than", "более") thresholds, tested at exactly N. Sealed in round47_sealed (questions written 03:59 CT) until both payloads and all baselines were encoded and hashed (encoded_before_questions.sha1, 04:04 CT), then copied (questions.sha1; same sha1 c2908b4a).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563). **MNC28x-R47** = promotion candidate, rules unchanged from R46 (sha1 65b0fcf7); both encoders got the inclusive/exclusive boundary checklist (≥N for "or more"/以上, >N only for "more than"/超) as an application note, not a rule change. Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local. Decode judge: independent no-context helper, given the strict threshold/actor rule in its prompt this time (no override needed or made). Scoring: author's regexes, no overrides of reader scores.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3300 | 0 | 4344 | 0 |
| MNC28 (main) | 2263 | 31.4% | 2320 | 46.6% |
| MNC28x-R47 (candidate) | 2086 | 36.8% | 2172 | 50.0% |
| terse English (a) | 2104 | 36.2% | 2171 | 50.0% |
| summarize (b) | 2662 | 19.3% | 3411 | 21.5% |
| LLMLingua-2 0.66 | 1924 | 41.7% | 2590 | 40.4% |
| LLMLingua-2 0.5 | 1515 | 54.1% | 2046 | 52.9% |
MNC28x-R47 is 18 o200k tokens **smaller** than the terse text it started from (equal on cl100k).

## Direct use, strong reader (58 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/58 (S 41/41) | – | none |
| MNC28 | 58/58 (S 41/41) | 57/58 (S 41/41) | r2 §3.q15 (F: kindling wrongly limited by the tarp's "5 Raummeter or more" qualifier) |
| MNC28x-R47 | 57/58 (S 40/41) | 57/58 (S 40/41) | §3.q5 ×2 (S: "should remind ... dry storage" answered as required) |
| terse | 58/58 (S 41/41) | 57/58 (S 40/41) | r2 §3.q5 (same) |
| summarize | 57/58 (S 40/41) | – | §3.q5 (same) |
| LLMLingua-2 0.66 | 43/58 (S 38/41) | – | all 13 §2 questions "not stated" (Japanese section cut to 92 tokens), §3.q5, §4.q9 (S: test-fleet prohibition lost) |
| LLMLingua-2 0.5 | 43/58 (S 38/41) | – | all 13 §2 questions, §1.q9 (S: refund boundary), §3.q5 |
Note on §3.q5: the x payload and the terse text both keep the original's modality verbatim ("Should remind customers about dry wood storage in every order confirmation."), yet the reader answered "yes, required" in 2/2 x runs, 1/2 terse runs and the summary run; MNC28 writes "should: remind ..." as a label and got it right 2/2, as did the original. Scored as failures (no overrides), but the text itself is faithful; this looks like a reader slip on a sentence-initial "Should", not a lost rule.

## Blind decode (independent judge; 256 facts, 196 S / 60 F; strict rule in the judge prompt)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 256 | 0 | 0 | 3 harmless ("approver not named" ×2; one prohibition recast) |
| MNC28 B | 255 | **1** (§2 front-door pickup narrowed) | 0 | same 3 |
| MNC28x A | 254 | **2** (§2 pickup narrowed; §1 refund actor "guest" dropped) | 0 | none |
| MNC28x B | 256 | 0 | 0 | none |
- **§2 pickup (S, both forms):** original 75歳以上の方だけの世帯、またはけがや病気でツリーを運べない方 = households of only people 75 or older, OR any person who cannot carry the tree. Both payloads wrote "households of only people (aged) ≥75, or people unable to carry tree…", which lets "only" also scope over the second group. One decode of each form read it narrowly. Payload-level ambiguity (a qualifier-scope case STEP A should have split), not a reader invention.
- **§1 refund actor (S, x only):** original "refunded in full only if **the guest** cancels more than 72 hours before". The terse text wrote "Full refund only if cancelled >72h before" and x kept it; decode X dropped the actor. MNC28 kept "guest cancels".
- **Boundaries (the new test): all kept.** Every inclusive/exclusive threshold (以上/以下/未満, "ab", "up to and including", "не менее", "более") survived in both payloads and all four decodes; the r46 "or more" → "more than" problem did not recur.

## Verdict
- **MNC28 main: FAIL strict gate** — 1 S distortion in decode B (§2 pickup scope). Reading S 41/41 ×2. **Ready counter stays MNC28: 0.** Rules unchanged (frozen).
- **MNC28x-R47 candidate: FAIL strict gate** — reading S 40/41 ×2 (§3.q5 should/must reader slip on verbatim wording) and decode X 2 S distortions (§2 scope, §1 actor). **Not promoted.** Savings 36.8% o200k vs terse 36.2% (+0.6) and MNC28 31.4%.
- Not a new best.
- Secondary weak reader (local Qwen-7B ×3): queued to start automatically after the r46 queue finishes; pending. Bench-v1 on main and x: still pending.
