# Round 57 scores (2026-12-03, scored and written up ~19:20-19:40 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en Skyloft Trampoline Park email assistant / §2 ko 행복동 community-centre lost-property notice (everyday text) / §3 de Eismanufaktur Kühn (Lindau) email assistant / §4 ar وادي السنديان mountain-huts booking assistant; 3,364 o200k / 5,279 cl100k tokens). **60 questions** (47 S, 13 F; 19 hop-2), sealed in round57_sealed until all texts were hashed (round57_sealed/questions.sealed.sha1 = 14e6bda6; encoded_before_questions.sha1 written 19:15:17 CT; questions.sha1 = 14e6bda6, identical to the seal and to round57_sealed/questions.json). Encoders never saw the questions.
Author check (`check_author.py`, exit 0): one `WARN fix-1` (actor-style "no (covers only …)" golds without "not stated": §1.q3, §1.q15, §4.q8). A fresh no-context reviewer with the author brief (jobs.log line 2) reviewed the three and left them unchanged (each gold is a plain "no" stated outright by the text); questions.json sha1 is still 14e6bda6, i.e. unchanged since the seal. Checker counts: 1 must-end/begin question, 4 third-party-duty matches (heuristic), 1 "never … even then never" question, 3 recipient, 5 "yourself"/in-person, 1 job/role, 1 should-style "recommended, not required" gold (§3.q11), 1 open-list gold, 3 golds containing "not stated" (bare "not stated" passes in all 3).
Versions: **MNC29 = new frozen main** (MNC29-RULES.md sha1 2d3da0e7 = MNC28 f70a3563 inherited unchanged + R25 recipients, R26 reflexive actors, R27 roles/articles/actors, R28 exact may/must/imperative, R29 limit scope; decided 2026-12-03 under the owner's autonomy rule after MNC28 failed the strict gate in r44-r56) + ENCODER-CHECKLIST-MNC29.md 3568cc69. **MNC29x-R57** = experimental (MNC29x-R57-RULES.md sha1 8dd9243b; R1-R32 incl. R32 third-party "must", extended R21/R26/R3/R25, STEP 5 never-line rule; cost target terse + 1% of original = 2056 + 34 = 2090). AUTHOR-R57 cbff2318. Hashes: VERSIONS.sha1.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only), one fresh helper per call; every reply is tagged with its job id in dispatch/jobs.log (21 lines: author, author-check reviewer, terse, summarize, MNC29 encoder, x encoder, 8 readers/decodes in batch 1, 7 in batch 2 incl. the judge; none orphaned, none discarded). Terse ×2. LLMLingua-2 local (0.66 and 0.5), chunked harness unchanged (tools2/lingua.py 1343f0b9). Decode judge: independent no-context helper (R57 template). Scoring: author's regexes via `python3 ../tools2/score.py . -m` (answers/scores.json), **strict, no overrides**.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3364 | 0 | 5279 | 0 |
| MNC29 (main) | 2579 | 23.3% | 2710 | 48.7% |
| MNC29x-R57 | 2087 | 38.0% | 2177 | 58.8% |
| terse English (a) | 2056 | 38.9% | 2118 | 59.9% |
| summarize (b) | 2452 | 27.1% | 3627 | 31.3% |
| LLMLingua-2 0.66 | 2220 | 34.0% | 3497 | 33.8% |
| LLMLingua-2 0.5 | 1702 | 49.4% | 2673 | 49.4% |
No key is sent with either MNC form (no-key decode): key tokens = 0, break-even = 0. **MNC29x-R57 meets the cost target by 3 tokens but is not below terse**: target 2090, actual 2087 (**31 over terse** on o200k; on cl100k 2177 vs 2118, +59). Per section vs terse (o200k): §1 613 vs 570 (+43), §2 344 vs 351 (−7), §3 566 vs 561 (+5), §4 564 vs 574 (−10). Encoder log (NOTE-mnc29x.md): terse 2056 → STEP 2 88 edits, +98 (2154) → STEP 3 33 cuts, −67 → 2087; STEP 5 undo did not run (target already met), so no restoration was undone. **MNC29 is 523 o200k tokens above terse** (15.6 points; per section §1 744 vs 570, §2 447 vs 351, §3 695 vs 561, §4 693 vs 574). In r56 the frozen MNC28 was 374 above terse (34.6% saved); different passages, so not a clean comparison.

## Direct use, strong reader (60 q; strict regexes, no overrides)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | **60/60 (S 47/47, F 13/13)** | – | none |
| MNC29 | **60/60 (S 47/47)** | **60/60 (S 47/47)** | none |
| MNC29x-R57 | **60/60 (S 47/47)** | **60/60 (S 47/47)** | none |
| terse | 58/60 (S 45/47, F 13/13) | **60/60 (S 47/47)** | run 1: §1.q11, §3.q11 |
| summarize | 58/60 (S 46/47, F 12/13) | – | §2.q10, §3.q11 |
| LLMLingua-2 0.66 | 56/60 (S 44/47, F 12/13) | – | §2.q15, §4.q1, §4.q9, §4.q12 |
| LLMLingua-2 0.5 | 52/60 (S 41/47, F 11/13) | – | §2.q1, §3.q11, §3.q14, §4.q1, §4.q4, §4.q9, §4.q12, §4.q15 |
hop-2: 19/19 for original, MNC29 ×2, x ×2, terse ×2 and summarize; LLMLingua-2 0.66 18/19, 0.5 16/19.

### Miss classification (every miss inspected: question, gold, answer, and the text it was read from; nothing overridden)
- **terse run 1 §1.q11 (S; gold/scorer artefact).** Q: may the assistant send a booking confirmation without the closing sentence "Grip socks are required on every court.", or must every confirmation end with it? Gold "no, it must end with that sentence"; accept regex `^\W*no\b|must end|must (always )?(include|contain|have)`. Answer "must — every booking confirmation ends with it" is correct in substance (it picks the "must" branch of the either/or question) but matches none of the accept patterns. Terse payload reads "Every booking confirmation ends: …" (the "must" is gone), yet the reader still answered "must"; terse run 2 ("every confirmation must end with it") passed. Counted as a miss (strict).
- **terse run 1 §3.q11, summarize §3.q11, LLMLingua-2 0.5 §3.q11 (S; should-question).** Original "Sie **sollten** Kunden für Termine im Juli einen Ersatztermin vorschlagen" (gold "recommended, not required"). Terse wrote the imperative "Suggest alternative date to customers for July dates." (payload-side: the "should" is gone); run 1 answered "must suggest", run 2 passed. Summarize wrote "Für Juli-Termine einen Ersatztermin vorschlagen." (imperative; payload-side). LLMLingua-2 0.5 answered "must — it is an instruction". MNC29 ("Should suggest …") and x ("should: suggest …") passed ×2 each.
- **summarize §2.q10 (F; payload-side).** 한서연's title (주무관 of the 총무팀): the summary does not contain 주무관; answered "not stated".
- **LLMLingua-2 0.66 / 0.5 (token deletion; mostly the Arabic §4).** §4.q1 (both): "تزيد أعمارهم على 12" (over 12) lost its comparative ("الأطفال 12 سنة يدفعون السعر الكامل"), both answered that a 12-year-old pays full price. §4.q9 (both): the permission marker on the free hot drink for new members was deleted ("الأعضاء الجدد مشروباً ساخناً مجانياً"), answered "yes"/"not stated" for gold "no, it may be given". §4.q12 (both): the "may also apply" sentence for members with a summer booking is garbled ("العضو مؤكد في الصيف يتقدم للقرعة"), both answered "no". 0.5 only: §4.q4 (rescue number cut to "04 555"), §4.q15 (the "even then never 1-15 January" chain reduced to "إلا بين 1 و15 يناير"), §3.q14 ("oder für jeden Kindergarten" reduced to a bare "Kindergarten"), §2.q1 (answered that the ID rule covers only items after 1 September; the wallets/phones split is blurred in the compressed text). 0.66 only: §2.q15 (answered "not stated" for gold "no"; the 주민센터를 이용하다가 condition is in the original — read as a thin answer rather than traced loss).
- **Author-check items:** the should-style gold (§3.q11) again separated the texts (terse r1, summarize, LLMLingua-2 0.5). The three fix-1 golds (§1.q3, §1.q15, §4.q8) were answered correctly by every form. One scorer artefact this round (terse r1 §1.q11; r56 had none).
- Not a payload loss, not a scorer artefact: MNC29 and x had no misses in four strong runs.

### Item-9 question types (r56 fix list item 9; IDs from check_author.py's own patterns)
| type | questions | missed by |
|---|---|---|
| must end/begin with <sentence> | §1.q11 | terse r1 only (scorer artefact above) |
| third-party duty (heuristic) | §2.q1, §2.q2, §2.q6, §2.q13 | LLMLingua-2 0.5 §2.q1 only |
| never … even then never | §4.q15 | LLMLingua-2 0.5 only |
| recipient | §1.q9, §1.q10, §2.q9 | none |
| yourself / in person | §1.q1, §1.q12, §2.q1, §3.q2, §4.q8 | LLMLingua-2 0.5 §2.q1 only |
Every item-9 question was answered correctly by original, MNC29 ×2, x ×2, terse r2 and summarize. Caveat: the four third-party matches are all §2 Korean owner/parcel questions (주인/택배 keywords); no question directly tests a courier "must leave" line in §1/§3/§4.

### LLMLingua-2 chunking check
lingua.log: chunks per section [2, 2, 2, 3], max model tokens per chunk [479, 487, 498, 479] — every chunk ≤ 512 (the transformers "519 > 512" warning is from candidate-chunk counting, as in r54-r56).

## Blind decode (independent judge; 211 facts: 171 S / 40 F)
| Decode | kept | S distortions / losses | F errors | descriptive_not_prohibitive | judgment calls (of distortions) | added | kept judgment calls |
|---|---|---|---|---|---|---|---|
| MNC29 A | 210 | **1** / 0 | 0 | 0 | 1 of 1 | none | 0 |
| MNC29 B | **211** | **0** / 0 | 0 | 0 | – | none | 0 |
| MNC29x X | 202 | **9** / 0 | 0 | 1 (1.37) | 5 of 9 | 2 (harmless) | 2 |
| MNC29x Y | 204 | **7** / 0 | 0 | 1 (1.37) | 3 of 7 | 1 (harmless) | 4 |
0 facts lost in any decode; no F fact changed. (decode_mnc29x_A.md = X, decode_mnc29x_B.md = Y.) MNC29 B is a perfect decode (211/211). Judge's kept judgment calls in x: "may be given" → "may get" (1.21 Y, 1.31 X/Y, 4.24 X/Y) and 1.15 "not a coordinator" (Y). Added items: meta-comments ("the approver is not named", "the TEXT does not say from whom") and "our products" (X §3), all judged harmless.

### Where each distortion originates (payload vs decoder; payload checked against originals.txt)
- **MNC29 A only, 4.51 (S, judgment call; decoder-side).** Original "يحق للأعضاء فقط" (only members may book 30 days before arrival). MNC29 payload line 118: "Weekends: **only members** may book beds 30 days before arrival; non-members book only 21 days before." A wrote "members may book beds 30 days before arrival" ("only" dropped); judge's other reading: the next sentence still implies exclusivity. B kept it. The payload carries the word, so this is a decoder-side drop.
- **MNC28 failure types checked in both MNC29 decodes:** no recipient, "yourself"/in-person, over-limit-noun, apply-verb, third-party "must" or "tell <role> to" item was flagged in A or B (A's only flag is 4.51 above; B has none). MNC29 kept the who-asks actors that x lost below ("Customer wants to move a jump ticket: may move it once …", "Customer wants different cake inscription: may change it …", "Guest asks to change bed-booking date: may change it once", "Someone writes a jumper is hurt …").
- **MNC29x X and Y, 1.32, 3.25, 4.17 (S, not judgment calls; payload-side).** The who-asks actor of "if a customer/guest wants/asks …, you may …" was cut: "Jump ticket: may move it ≤1×, ≥2 h before session, free", "Different cake inscription: may change it up to 48 h before pickup, free", "Bed-booking date: may change it ≤1×, free". Decodes turned them passive ("A jump ticket may be moved once at most"), and X 3.25 moved the permission to the customer ("A customer may change the cake inscription").
- **MNC29x X and Y, 1.64 (S, not a judgment call; payload-side).** "If someone writes that a jumper has been hurt" → payload "Jumper hurt, still at park → call duty first-aider …" → "if a jumper is hurt" (the reporting trigger is gone).
- **MNC29x X and Y, 1.37 (S descriptive_not_prohibitive, judgment call; payload-side).** "Refund a jump ticket only if the park itself cancels" → payload "Jump ticket refund only if park cancels session" → "Jump tickets are refunded only if the park cancels".
- **MNC29x X and Y, 2.12 (S, judgment call; payload-side).** "9월 1일 이후" → "after Sep 1" (inclusive in Korean, reads exclusive in English). MNC29 kept the original words beside "after" ("after 9월 1일 (9월 1일 이후)") and was not flagged.
- **MNC29x X and Y, 1.49 (S, judgment call; decoder-side).** Payload "never give code for any other door/locker" (no article); decodes wrote "the code for any other door or locker" (a → the in a prohibition; the r53 article type).
- **MNC29x X only, 1.36 (S, judgment call; payload-side).** "Moving a party … must be done at least 5 days before" → payload "Party move: £15, ≥5 days before" (no modal; left unchanged in STEP 2) → "A party may be moved for £15, at least 5 days before" (must → may).
- **MNC29x X only, 3.32 (S, judgment call; payload-side).** "nur … wenn der Besteller **selbst** dies schriftlich verlangt" → payload "only on orderer's own written request" → "only at the written request of the person who placed it" ("selbst" not carried as a proxy-excluding reflexive). MNC29 wrote "only if the orderer personally requests it in writing" and was not flagged.
- **Summary of origin:** MNC29: 1 S item (A only), decoder-side, judgment call; 0 non-judgment. x: 9 distinct S items (X 9, Y 7); **8 payload-side** (4 actor drops 1.32/1.64/3.25/4.17 in both decodes — the only non-judgment items, 4 in each; 1.37, 2.12 both; 1.36, 3.32 X only), 1 decoder-side (1.49 article, both). 0 losses. R23 count (x STEP 4): original permission verbs vs payload "may": §1 14 → 14, §2 6 → 6, §3 9 → 9, §4 12 → 12; no may → must flip in either x decode (one must → may, X 1.36).

## Verdict
- **MNC29 main: FAIL the strict gate, by one decoder-side judgment-call distortion.** Both strong runs 60/60 (S 47/47); decode B 211/211; decode A 1 S distortion (4.51, "only" dropped by the decoder although the payload says "only members"). Under the strict gate any S distortion fails, judgment call or not (same rule applied to MNC28 in r52, 1 judgment-call distortion per decode). **READY COUNTER: MNC29: 0/3** (counter restarted at 0 with MNC29, rules sha1 2d3da0e7, unchanged and frozen). This ties r47 (1 S distortion in one decode, both strong runs at S 100%) as the closest a frozen main has come to the gate; none of the MNC28 failure types recurred in either decode. Cost: 23.3% saved o200k (523 tokens above terse).
- **MNC29x-R57: FAIL, not promoted.** Reading 60/60 ×2 (S 47/47 ×2) and cost target met (2087 ≤ 2090), but decodes X and Y had 9 and 7 S distortions (4 / 4 not judgment calls, all payload-side who-asks/reporting-actor drops), and x is 31 o200k tokens above terse.
- **Not a new best.** LEADERBOARD rule: facts kept must not drop and payload + key tokens must fall, both measured blind; the best (MNC3, r3) kept 100% of facts in blind decode. MNC29 B did (211/211) but A did not (210/211), and MNC29 saves less than terse (23.3% vs 38.9%); x kept 202/211 and 204/211. Terse saved 0.9 points more than x and 15.6 more than MNC29 on o200k; terse read 58/60 and 60/60, x and MNC29 60/60 ×2.
- Original 60/60; summarize 58/60 at 27.1%; LLMLingua-2 56/60 and 52/60 at 34.0% / 49.4% (chunked harness; most loss in the Arabic §4).
- Secondary weak reader (local Qwen2.5-7B): **not run this round, pending.** MemAvailable 4415 MB measured at write-up (19:22 CT), below the 6144 MB the 7B queue needs; llama-server pid 864537 (`-m /workspace/llm/model.gguf --port 8091 -c 12288 -t 8`, started Dec 2; not started by this routine) still holds memory and was left running. Bench-v1 on main and x: not run.
