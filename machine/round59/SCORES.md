# Round 59 scores (2026-12-08, run ~13:04-13:26 HST = 17:04-17:26 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author. The author needed **2 retries** (3 author jobs in dispatch/jobs.log: author, author-retry, author-retry2). Per the orchestrator's check_author.py runs (the rejected attempts were not kept in round59_sealed): attempt 1 WARN — §2 4 Simplified-only hits, §2 no exclusive threshold word, fix-1 (§1.q5, §1.q9, §3.q8), r58-10c, r59-hh (§3.q11, §4.q13); attempt 2 WARN — r58-10c only; attempt 3 changed only §4.q7 and passed clean (re-run at write-up: 0 WARN). §1 en Northlight Skies stargazing email assistant / §2 ja みどり台コミュニティセンター tea-ceremony class notice (everyday text) / §3 fr Atelier Lumière Argentique camera-repair email assistant / §4 ru dog-sled kennel email assistant. 3,499 o200k / 4,614 cl100k tokens. **60 questions** (41 S, 19 F; 17 hop-2), sealed in round59_sealed until all texts were hashed (questions.json == sealed copy, sha1 ce2d295e; encoded_before_questions.sha1 written before unsealing). Encoders never saw the questions.
Versions: **MNC29 main** frozen (MNC29-RULES.md 2d3da0e7 + ENCODER-CHECKLIST-MNC29.md 3568cc69, byte-identical to r57/r58). **MNC29x-R59** experimental (3ae832cd; = R58 + R37 OR-alternative qualifier noun; new cost target 0.85 × MNC29). AUTHOR-R59 2b5942aa (adds item (hh) actor-synonym regexes). Hashes: VERSIONS.sha1 (all OK except dispatch/enc_mnc29x.txt, which changed by design when `make_prompts.sh xtarget` filled in "now: MNC29 2697 × 0.85 = 2292" after prep).
Readers: fresh no-context frontier helpers given only text + questions (one helper per call; isolation by instruction only); all 22 job ids logged in dispatch/jobs.log (author ×3, terse, summarize, MNC29 enc, x enc, 10 readers, 4 decodes, judge; none orphaned, none discarded). Terse ×2. LLMLingua-2 local 0.66/0.5 (chunks [2,2,2,3], max model tokens per chunk [478,481,497,496], all ≤512; lingua.log). Independent decode judge (R59 template). Scoring: author's regexes, `score.py . -m`, **strict, no overrides**.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3499 | 0 | 4614 | 0 |
| MNC29 (main) | 2697 | 22.9% | 2833 | 38.6% |
| MNC29x-R59 | 2205 | 37.0% | 2287 | 50.4% |
| terse English (a) | 2031 | 42.0% | 2088 | 54.7% |
| summarize (b) | 2677 | 23.5% | 3411 | 26.1% |
| LLMLingua-2 0.66 | 2253 | 35.6% | 3035 | 34.2% |
| LLMLingua-2 0.5 | 1740 | 50.3% | 2323 | 49.7% |
No key is sent with either MNC form (no-key decode): key tokens 0, break-even 0. **MNC29x-R59 met its new cost target**: round(0.85 × 2697) = 2292, actual 2205 (87 under); x is **492 o200k (18.2%) below MNC29** (546 / 19.3% on cl100k). For information: x is +174 o200k over terse (+8.6%); per section x vs terse §1 611/555, §2 348/344, §3 571/530, §4 675/602. **MNC29 is 666 o200k above terse** (r58: +537; r57: +523).

## Direct use, strong reader (60 q; strict regexes, no overrides)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | **60/60 (S 41/41)** | – | none |
| MNC29 | **60/60 (S 41/41)** | **60/60 (S 41/41)** | none |
| MNC29x-R59 | **60/60 (S 41/41)** | **60/60 (S 41/41)** | none |
| terse | 58/60 (S 39/41) | 58/60 (S 39/41) | §1.q12 ×2, §3.q15 ×2 |
| summarize | 57/60 (S 38/41) | – | §1.q12, §3.q15, §4.q14 |
| LLMLingua-2 0.66 | 54/60 (S 38/41, F 16/19) | – | §1.q12, §2.q2, §2.q6, §2.q13, §2.q14, §3.q15 |
| LLMLingua-2 0.5 | 50/60 (S 36/41, F 14/19) | – | §1.q6, §1.q12, §2.q2, §2.q4, §2.q6, §2.q7, §2.q13, §2.q14, §3.q7, §3.q15 |
hop-2: original, MNC29 ×2, x ×2, terse ×2, summ 17/17; LLMLingua 0.66 16/17, 0.5 14/17.

### Miss classification (each inspected against the text the reader saw; nothing overridden)
No gold/scorer artefact this round: every miss below is a wrong answer caused by the compressed text (payload loss). No reading error was found (the needed fact was absent or altered in each case).
- **§1.q12 (S; should-question) — payload loss in terse ×2, summ, LLMLingua 0.66 and 0.5.** Gold "recommended, not required". Terse "Winter tour confirmation: suggest backup night for cloud.", summ "suggest a backup night …", LLMLingua deleted "should"; every reader answered "required". MNC29 ("should suggest a backup night") and x ("should: suggest backup night …") kept the modal and passed ×4.
- **§3.q15 (S; who-may-move actor) — payload loss in terse ×2, summ, LLMLingua 0.66 and 0.5.** Gold "the assistant (you), once, free". Terse "Course place move: once free" and summ "un déplacement gratuit" have no actor → "not stated"; LLMLingua deleted "vous pouvez" ("client déplacer place de stage une fois gratuitement") → "the customer". Not a synonym case: the answers name no actor or the wrong one. MNC29/x kept "may move it" with the asker as subject and passed ×4.
- **summ §4.q14 (S; open list) — payload loss.** The original "например валенки, рукавицы и шапки" became the closed list "Прокат тёплых вещей: валенки, рукавицы, шапки" → "no; only … are rented".
- **LLMLingua (token deletion), payload loss:** §2.q2 (見るだけ / any-age observe clause deleted, both ratios), §2.q6 (帛紗 deleted, both), §2.q13 (任意 deleted, both), §2.q14 (全額/完了 deleted, both); 0.5 also §2.q4 (障害者手帳 half-fee group deleted), §2.q7 (代理 no-proxy payment deleted), §1.q6 ("more than" deleted from the >48 h refund rule → full refund), §3.q7 ("peut se voir offrir" deleted → free film read as automatic).

## Blind decode (independent judge; 189 facts: 146 S / 43 F; decodes/judgments.json)
| Decode | kept | S distortions / losses | F errors | descriptive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC29 A | 185 | **4** / 0 | 0 | 0 | 4 of 4 | none |
| MNC29 B | 186 | **3** / 0 | 0 | 0 | 3 of 3 | none |
| MNC29x X | 185 | **4** / 0 | 0 | 1 (3.17) | 4 of 4 | none |
| MNC29x Y | 185 | **4** / 0 | 0 | 0 | 2 of 4 | none |
Items (payload-side = the payload wording allows the misreading; decoder-side = the payload has the needed word):
- **1.23 (A, B, X, Y) — payload-side, both forms.** Original "a move must be made at least 3 days before the original tour date" (any move). MNC29 "may move it once, free; move must be made ≥3 days before …", x "may move it ≤1×, free; move must be ≥3 days before …": bare noun right after the free-move permission, no "any". A/B/X decoded "The move must be made …" (judgment call); **Y made it a condition of the free move only ("as long as the move is made …") — not a judgment call.**
- **3.31 (A, B, X, Y) — payload-side, both forms.** Original "La livraison gratuite … est réservée aux clients de plus de 75 ans qui vivent seuls, ou à tout client à mobilité réduite" (exclusive). MNC29 line 69 "Free delivery of repaired camera: clients >75 who live alone; or any client with reduced mobility." and x line 60 "… customers >75 living alone, or any reduced-mobility customer." carry no "only"; all four decodes dropped the exclusivity (judgment calls). Same failure family as r57's dropped "only".
- **3.45 (A, B) — payload-side, MNC29.** "chiffre d'affaires des stages" → "send Hélène workshop revenue", while MNC29 also uses "workshop" for the atelier; decodes "the workshop revenue" can read as total business revenue (judgment call). x wrote "course revenue" and was not flagged.
- **1.45 (A) — decoder-side, MNC29.** Payload "should suggest a backup night"; decode A wrote the bare imperative (judgment call). B kept "should".
- **3.35 (X, Y) — decoder-side, x.** Payload "Minor trainee's own parent asks: may send them …"; both decodes wrote "the parent of a minor trainee" ("own" dropped; judgment call). MNC29 ("may send that parent …") kept "own" in both decodes.
- **3.17 (X) — descriptive_not_prohibitive, decoder-side, x.** Payload "Course place cancellation must be ≥5 days before for full refund"; X turned the duty into a refund condition (judgment call). Y kept it.
- **2.28 (Y) — payload-side, x; not a judgment call.** Original request "1月6日までにお電話でご連絡ください" (please call by Jan 6). x "Cancel/change by phone by Jan 6;" (the terse wording, no verb or modal) → Y "Cancellations and changes can be made by phone until January 6" (imperative → permission). X wrote "phone by January 6". MNC29 "tell by phone by 1月6日" was not flagged.
R37 (OR-alternative qualifier noun) lines decoded correctly in both x decodes: §3 "any reduced-mobility customer" → "any customer with reduced mobility" (X, Y); §2 "disability certificate holders" → "holders of a disability certificate" (X, Y). The 3.31 failure on the same §3 line is the missing exclusivity, not the noun.

## Verdict (strict gates, no overrides; all results blind)
- **MNC29 (frozen main): strict FAIL** — strong reader S 41/41 ×2 (60/60 ×2) passes, but both decodes have S distortions (A 4, B 3; all judgment calls; 1.23, 3.31 and 3.45 payload-side). **Ready counter stays MNC29: 0/3.**
- **MNC29x-R59: does not count as round 1 of 2 toward promotion** — cost target met (2205 ≤ 2292), 18.2% below MNC29 (≥15% ✓), S 41/41 ×2 by regex ✓, but S distortions in both decodes (X 4, Y 4; Y's 1.23 and 2.28 not judgment calls). Consecutive-round count stays 0/2.
- **Not a new best** on the strict gate (no form kept 100% of facts in both blind decodes). For the record: MNC29x-R59's **37.0% o200k saving with 60/60 strong-reader direct use ×2** is this round's best direct-use saving among forms with no direct-use miss — labeled: it failed the decode gate (4 S distortions per decode). Terse saved more (42.0%) but missed 2 S questions per run.
- 7B secondary: **SKIPPED** — MemAvailable 5662 MB < 6144 MB required, and a llama-server not started by this routine (pid 864537, :8091) holds the port; it was not touched.
