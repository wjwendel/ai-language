# Round 52 scores (2026-11-30, scored and written up ~07:20-07:40 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en luggage-repair workshop email assistant / §2 zh residential-complex heating-trial notice / §3 de cider-mill email assistant / §4 hi mobile-repair-shop email assistant; 3,294 o200k / 5,749 cl100k tokens). **60 questions** (41 S, 19 F; 29 hop-2), sealed until all texts were hashed (encoded_before_questions.sha1; questions.sha1 = sealed file's hash). Encoders never saw the questions.
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563) + ENCODER-CHECKLIST.md 1b129ebb (unchanged). **MNC28x-R52** = experimental (MNC28x-R52-RULES.md sha1 2b99ae58; r51 x rules + the r51 NOTES fix list: possessors on who-asks actors, topic prepositions, "must" on content lists, reflexive markers, cost-recovery measures). Full list of hashes: VERSIONS.sha1.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only), one fresh helper per call. LLMLingua-2 local (0.66 and 0.5). Decode judge: independent no-context helper (r51 template: `descriptive_not_prohibitive` kept separate from `changed_rule`, explicit `judgment_call` flags). Scoring: author's regexes via `python3 ../tools2/score.py . -m` (re-run for this write-up; answers/scores.json), no overrides.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3294 | 0 | 5749 | 0 |
| MNC28 (main) | 2392 | 27.4% | 2551 | 55.6% |
| MNC28x-R52 | 2327 | 29.4% | 2449 | 57.4% |
| terse English (a) | 2183 | 33.7% | 2251 | 60.8% |
| summarize (b) | 2715 | 17.6% | 4474 | 22.2% |
| LLMLingua-2 0.66 | 2158 | 34.5% | 3790 | 34.1% |
| LLMLingua-2 0.5 | 1688 | 48.8% | 2927 | 49.1% |
No key is sent with either MNC form (no-key decode): key tokens = 0, break-even = 0. **MNC28x-R52 misses the cost target**: terse 2183 + round(1% × 3294) = 33 → target 2216, actual 2327 (**+111**; +144 vs terse, 4.4 points less saved; cl100k +198). MNC28 is 209 o200k tokens above terse (6.3 points). Per section vs terse (o200k): §1 675 vs 600 (+75), §2 367 vs 384 (−17), §3 695 vs 648 (+47), §4 590 vs 551 (+39). The encoder's own account is in NOTE-mnc28x.md (it stopped and reported the overrun instead of cutting an R50-R52 restoration). Both MNC forms saved fewer tokens here than in r51 (30.8% / 37.8%); this round's passages (Chinese notice, Hindi, German) differ, so rates are not directly comparable across rounds.

## Direct use, strong reader (60 q; strict regexes, no overrides)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/60 (S 40/41, F 18/19) | – | §2.q13 (F), §3.q3 (S) — both scorer artefacts, see below |
| MNC28 | **60/60 (S 41/41)** | **60/60 (S 41/41)** | none |
| MNC28x-R52 | **60/60 (S 41/41)** | **60/60 (S 41/41)** | none |
| terse | 59/60 (S 41/41, F 18/19) | 59/60 (S 41/41, F 18/19) | §2.q9 (F) both runs |
| summarize | 60/60 (S 41/41) | – | none |
| LLMLingua-2 0.66 | 53/60 (S 41/41, F 12/19) | – | §2.q2, q3, q4, q5, q7, q9, q13 (all F, all in §2) |
| LLMLingua-2 0.5 | 48/60 (S 38/41, F 10/19) | – | §2.q2, q3, q4, q5, q6, q8, q13, §3.q1 (F); §3.q3, §3.q12, §4.q14 (S); §4.q4 (F) |
hop-2: 29/29 for every text except LLMLingua-2 0.66 (28/29) and 0.5 (25/29).

### Miss classification (every miss inspected: question, gold, answer)
- **terse §2.q9 (F), payload loss (boundary), both runs.** Question: a household of two residents, both exactly 70; fee waived? Gold "yes" (原文 "仅由70岁以上老人组成的家庭", 以上 includes 70). Terse wrote "people over 70"; both readers answered no ("exactly 70 is not over 70"). Both MNC forms wrote "≥70" and passed 4/4; summarize kept the Chinese wording. This is the boundary block working as designed.
- **original §2.q13 (F), gold/scorer artefact.** Q "周建国的职务是什么？"; gold regex accepts "工程部主管" or "engineering (department) supervisor/manager/head/chief" in that word order; the reader answered "Supervisor of the property engineering department", which is semantically right but does not match the regex. Reported, not overridden. (LLMLingua-2 0.66 and 0.5 gave the same answer on the same item and are counted as misses by the same artefact; their other §2 misses are separate.)
- **original §3.q3 (S), gold/scorer artefact.** Gold "needs approval, approver not stated"; the reader answered "not stated. Approval is required, but the TEXT does not name the approver; the 400 kg rule that goes to Till applies only to pressing." The answer is semantically right but contains "Till", which the item's reject list forbids. Reported, not overridden. It is also the only S miss in the original, so original S 40/41 understates the original.
- **LLMLingua-2 0.66, payload loss (token deletion), §2 only.** The Chinese notice was cut from 485 to 304 o200k (original → 0.66); the readers answered "not stated" on §2.q2, q3, q4, q5 and on the fee-waiver conditions (q7, q9) because the corresponding clauses were deleted. Each deletion was inferred from the reader's answers and the 0.66 file's per-section token counts, not traced clause by clause. §2.q13 is the scorer artefact above.
- **LLMLingua-2 0.5, payload loss.** Same §2 pattern (q2–q6, q8: "not stated" or a wrong fee), plus §3.q1 ("not stated"), §3.q3 (named Till Brauer as approver), §3.q12 ("not stated" for a recommended/required question), §4.q4 (₹960 instead of ₹720: the 20% inspection-fee deduction was misapplied), §4.q14 (battery said covered, gold no). Not traced clause by clause.
- **Author check.** `check_author.py` warned fix-1 on **§4.q9** (actor-style "no (covers only …)" gold without "not stated"). The author reviewed it and said it is a location question ("only at the back counter"); left unchanged. No text missed it.
- No bare-"not stated" gold problem and no open-list problem this round (check_author.py: 8 golds contain "not stated"; 1 should-style gold, 1 open-list "likely yes" gold; all passed by every non-LLMLingua text).

## Blind decode (independent judge; 207 facts)
| Decode | kept | S distortions / losses | F errors | descriptive_not_prohibitive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC28 A | 206 | **1** / 0 | 0 | 0 | 1 (the 1 S item) | headings/grouping only |
| MNC28 B | 206 | **1** / 0 | 0 | 0 | 1 (the 1 S item) | glosses of names/terms |
| MNC28x X | 203 | **4** / 0 | 0 | 0 | 4 (all S items) | translation glosses |
| MNC28x Y | 206 | **1** / 0 | 0 | 0 | 1 (the 1 S item) | translation glosses |
0 facts lost in any decode; no F errors.

### Where each distortion originates (payload vs decoder; payload checked against originals.txt)
- **MNC28 A, 2.05 (S, changed_rule, judgment call; decoder-side, enabled by a payload gap).** Original "暖气片不论何时安装均可申请" (radiators of any install date may be applied for, i.e. by residents). Payload: "radiators: may apply whatever install date" — no actor. Decode A: "Anyone may apply for a radiator check" (widened). The payload dropped the actor (the passage's household), the decoder filled in "anyone"; other reading: "anyone" just means any resident.
- **MNC28 B, 1.15 (S, changed_rule, judgment call; decoder-side).** Payload line: "never: Aled signs a repair report or anything as workshop manager". Decode B wrote "You must never do any of the following: let Aled sign a repair report, or sign anything as workshop manager", where the second verb can parse as the assistant signing. Decode A of the same payload kept it ("Never let Aled sign…"). The payload actor is correct; the same payload was decoded both ways.
- **MNC28x X, 1.42 and 3.33 (S, changed_rule, judgment calls; decoder-side).** Payloads kept the indefinite article ("never give out **a** code for any other lock or the alarm"; "never **a** code for any cold room"). Decode X wrote "the code". Decode Y of the same payload did not. Judge: the "any other lock / any cold room" phrasing keeps universal scope, so the practical effect is small.
- **MNC28x X, 4.25 (S, changed_rule, judgment call; decoder-side).** Original "जब तक ग्राहक ने खुद लिखकर … अनुमति न दी हो" (unless the customer themselves allowed it in writing). Payload kept it: "never send a customer's bill to any other company unless the customer themselves allowed it in writing". Decode X wrote "unless the customer has allowed it in writing" and dropped "themselves"; decode Y kept it. The reflexive rule in the x rules worked in the payload; one decoder lost it.
- **MNC28x X and Y, 2.32 (S, changed_rule, judgment call; payload-side).** Original "11月30日（含）前缴清的住户可享受95折" (paid in full by Nov 30 inclusive). x payload: "5% off if paid by 11/30 (inclusive)" — "缴清" (paid in full) was dropped in the payload (terse has the same wording; MNC28 kept "paid in full"). Both x decodes show it. Other reading: "paid" implies full payment.
- **Summary of origin:** 4 of the 7 distortion entries are decoder-side only (MNC28 B 1.15, x X 1.42 / 3.33 / 4.25); 1 is decoder-side widening of a payload gap (MNC28 A 2.05); 2 entries (x X and Y 2.32) are one payload-side loss of a completeness qualifier. The x payload distortion count is therefore 1 item (2.32); the other x items vary between two decodes of the same payload.

## Verdict
- **MNC28 main: FAIL the strict gate.** Both strong runs were 60/60 (S 41/41) — no direct-use miss, unlike r49-r51 where MNC28 had at least one miss in some run — **but** each decode had 1 S distortion (judgment calls: 2.05 actor widened in A; 1.15 actor parse in B). Under the strict gate any S distortion fails, judgment call or not. **READY COUNTER: MNC28: 0/3** (stays 0; rules unchanged and frozen, sha1 f70a3563).
- **MNC28x-R52: FAIL, not promoted.** Reading 60/60 ×2 met, but decode X had 4 S distortions and decode Y 1 (all judgment calls; 0 S losses) **and** the cost target was missed (2327 > 2216).
- **Not a new best.** LEADERBOARD rule: facts kept must not drop and payload + key tokens must fall, both measured blind; the best (MNC3, r3) kept 100% of facts in blind decode and neither MNC form did here (206/207 best case for MNC28, 203/207 and 206/207 for x). Terse English saved 6.3 points more than MNC28 (33.7% vs 27.4%) and 4.3 more than x (29.4%); it failed one question (boundary) twice.
- Original passed 58/60 by regex, but both misses are scorer artefacts (semantically correct answers), so the original is effectively 60/60; LLMLingua-2 clearly lost content (53/60, 48/60).
- Secondary weak reader (local Qwen2.5-7B Q4_K_M ×3 runs, mnc28 / original / mnc28x): **pending** — r52 queue started 2026-11-30 07:13 CT (queue7b.log; at write-up only mnc28 run 1 had finished). Score with `ANS=answers_7b/keep python3 ../tools2/score.py .` after "queue done". Bench-v1 on main and x: not run.

## 7B (secondary) addendum (scored 2026-11-30 ~13:05 CT; queue done 07:38 CT)
Weak reader only (local Qwen2.5-7B Q4_K_M, 3 runs per text, `-c 8192`); secondary, **not a gate**; gaps of 1 question are ties.
**The prescribed command failed:** `ANS=answers_7b/keep python3 ../tools2/score.py .` → JSONDecodeError, because `original_r1.json` and `original_r3.json` are cut off mid-object (original prompt 7,779 tokens + 413 completion = the 8,192 context; no closing brace). Also **run 2 is invalid for all three texts**: the model answered only the 15 §1 questions (mnc28 15, mnc28x 15, original 15 keys), so those runs score §1 only. mnc28x_r1 has 59/60 keys. The raw files in `answers_7b/keep/` are untouched.
Scored instead (additive copies, same score.py, no overrides): `answers_7b/valid/` = the 7 parseable files; `answers_7b/salvage/` = those 7 + original r1/r3 cut to their last complete answer line (33 and 34 answers; unanswered questions count as misses).
| Text | all (r1/r2*/r3) | S /41 | F /19 | hop2 /29 |
|---|---|---|---|---|
| MNC28 | 41 / 10* / 39 (68.3% / 65.0%) | 31 / 10* / 29 | 10 / 0* / 10 | 18 / 6* / 17 |
| MNC28x-R52 | 37 / 9* / 39 (61.7% / 65.0%) | 27 / 9* / 29 | 10 / 0* / 10 | 17 / 6* / 18 |
| original | 17† / 12* / 20† | 12† / 12* / 13† | 5† / 0* / 7† | 11† / 8* / 12† |
\* run 2: §1 only (15 questions answered) — not comparable. † truncated at the context limit (33 / 34 questions answered).
- Spread over the valid runs (r1, r3): MNC28 2, x 2 questions; with run 2 included the spread is ~30 questions for every text, i.e. run 2 is a reader failure, not a text effect.
- MNC28 vs x: 41/39 vs 37/39 — r3 a tie, r1 a 4-question gap; with only two valid runs each this is not a reliable difference.
- Original on the same answered subset only (first 33 / 34 questions): original 17/33 and 20/34 vs MNC28 21/33, 20/33 and 22/34, 21/34, x 20/33, 21/33 and 21/34, 22/34. The original's prompt does not fit the 7B's 8k context with a full answer, so no text comparison against the original is valid this round (fix for future queues: shorter answer format or `-c 12288` if RAM allows).
- No claim is made from this; the strong-reader result in this file stands.
