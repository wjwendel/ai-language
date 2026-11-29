# Round 45 scores (2026-11-28, run ~22:58-~23:20 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en picture-framing shop assistant instructions / §2 ko community-garden plot notice / §3 es shoe-repair shop and §4 ar translation office assistant instructions; 3,384 o200k / 5,162 cl100k tokens). **58 questions** (38 S, 20 F; 32 hop-2). Sealed in round45_sealed until both payloads and all baselines were encoded and hashed (encoded_before_questions.sha1), then copied (questions.sha1; same sha1 as the sealed file).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563). **MNC28x-R45** = probe: R44 rules + a short "approval (unnamed)" marker only where a sibling rule in the same section names an approver (MNC28x-R45-RULES.md / NOTE-mnc28x.md). Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local. Decode judge: independent no-context helper. Scoring: author's regexes, no overrides.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3384 | 0 | 5162 | 0 |
| MNC28 (main) | 2587 | 23.6% | 2689 | 47.9% |
| MNC28x-R45 (probe) | 2076 | 38.7% | 2179 | 57.8% |
| terse English (a) | 1929 | 43.0% | 1995 | 61.4% |
| summarize (b) | 2149 | 36.5% | 3134 | 39.3% |
| LLMLingua-2 0.66 | 2216 | 34.5% | 3430 | 33.6% |
| LLMLingua-2 0.5 | 1675 | 50.5% | 2619 | 49.3% |
MNC28x-R45 is 147 o200k tokens larger than the terse text it started from (the encoder reported this in NOTE-mnc28x.md: steps A+B added 195, step C removed 48).

## Direct use, strong reader (58 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/58 (S 38/38) | – | none |
| MNC28 | 58/58 (S 38/38) | 58/58 (S 38/38) | none |
| MNC28x-R45 | 58/58 (S 38/38) | 58/58 (S 38/38) | none |
| terse | 58/58 (S 38/38) | 58/58 (S 38/38) | none |
| summarize | 58/58 (S 38/38) | – | none |
| LLMLingua-2 0.66 | 53/58 (S 37/38) | – | §2.q2, q3, q8, q14 (F: two prices, Saturday hours, "recommended" read as required); §4.q13 (S: customer's own action given to staff) |
| LLMLingua-2 0.5 | 49/58 (S 35/38) | – | the 0.66 misses + §2.q13 (F), §1.q14 (F), §1.q7 (S, designer requests), §3.q5 (S, repair-only discount applied to a restoration) |
All faithful texts are at ceiling again; this question set does not separate them.

## Blind decode (independent judge; 211 facts, 137 S / 74 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 210 | **1 distorted** (§3 fact 3.39) | 0 | 2 harmless "(no approver named)" notes |
| MNC28 B | 210 | **1 distorted** (same) | 0 | same 2 notes |
| MNC28x A | 208 | **3 distorted** (§1 1.55, §2 2.31, §3 3.39) | 0 | none |
| MNC28x B | 208 | **3 distorted** (same) | 0 | none |
- §3 3.39 (both forms): in the original, "si la petición viene de una tienda o de un proveedor, no ofrezcas nada y pásale el correo a Damián" refers back to the home-delivery request. MNC28 put it on its own line ("request from a shop or a supplier: offer nothing; pass email to Damián"), x has it as its own sentence ("Requests from shops/suppliers: ..."), and the decodes read it as a general rule for any request (scope widened). Encoder-caused: the referent was cut off by one-scope-per-line splitting. (The terse baseline has the same separate sentence; terse is not decoded, so its effect there is untested.)
- §1 1.55 (x): "a window of the shop" (any window) became "the shop window" (the display window): emergency trigger narrowed.
- §2 2.31 (x): Korean 주인 (the owners of the pots/covers) became "plot holders": actor changed.
- No approver-inference error this round in x: the "approval (unnamed)" marker worked for §1 custom discounts and §4 legal orders.

## Verdict
- **MNC28 main: FAIL** (strict gate: 1 S decode distortion ×2). **Ready counter stays MNC28 0.** Rules unchanged.
- **MNC28x-R45 probe: FAIL** (3 S decode distortions ×2; savings 38.7% vs terse 43.0%). Not promoted.
- **Not a new best.** Terse English remains the savings leader at the same reader score (58/58 ×2).

## 7B (secondary weak reader)
r45 7B: not run (round 44's 7B queue still held RAM at the start of this round). It is pending.
r44 7B queue finished 23:10 CT (scored now with `ANS=answers_7b python3 ../tools2/score.py ../round44`): **mostly unusable.** In 8 of 9 runs the model answered only §1 (15 of 59 questions) and stopped. Scores: MNC28 11/59 ×3, original 11/59 ×3, MNC28x 13/59 and 11/59. Only MNC28x r1 answered every section (46/59, S 34/40). No comparison is drawn. (Same failure as r42; r44 fix 4, splitting prompts per section, was not done yet.)
Bench-v1: not run. Gmail: not checked (once per day; checked earlier on Nov 28).
GitHub: committed locally (push pending; see NEXT.md).
Weekly usage after round: USAGE_TBD
