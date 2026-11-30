# Round 51 scores (2026-11-30, run ~01:00-~01:25 CT, written up ~01:30 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en hot-air-balloon company email assistant / §2 ko apartment-complex basement-storage allocation notice / §3 fr weaving-workshop email assistant / §4 ar on-site car-wash email assistant, right-to-left; 3,524 o200k / 5,360 cl100k tokens). **60 questions** (45 S, 15 F; 18 hop-2), written 2026-11-30 01:15 CT. Questions sealed in round51_sealed until all texts were hashed (encoded_before_questions.sha1, 01:21:32 CT; questions.sha1 = same hash as the sealed file, e4d45845; all 7 text hashes re-verified OK at write-up).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563) + ENCODER-CHECKLIST.md 1b129ebb (unchanged copies of r50). **MNC28x-R51** = experimental (sha1 d89bce09; R50 x rules + round-51 changes: a/the on uniquely identified action objects + post-encode a/the diff, application vs holding limit, noun repeated on threshold-exceeded clauses, schedules as imperatives). Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only), one fresh helper per call. LLMLingua-2 local (both rates ran; lingua.log "done 0.66", "done 0.5"). Decode judge: independent no-context helper (R51 template: separate `descriptive_not_prohibitive` kind, explicit `judgment_call` flags). Scoring: author's regexes via tools2/score.py -m, no overrides.
Answer format: three reader replies (original_r1, terse_r2, llm066_r1) are wrapped in a ```json fence; score.py parses from the first "{" to the last "}", and all 10 files parse with 60 keys each, so no answer was dropped.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3524 | 0 | 5360 | 0 |
| MNC28 (main) | 2439 | 30.8% | 2601 | 51.5% |
| MNC28x-R51 | 2192 | 37.8% | 2311 | 56.9% |
| terse English (a) | 2088 | 40.7% | 2167 | 59.6% |
| summarize (b) | 3203 | 9.1% | 4718 | 12.0% |
| LLMLingua-2 0.66 | 2298 | 34.8% | 3534 | 34.1% |
| LLMLingua-2 0.5 | 1753 | 50.3% | 2681 | 50.0% |
No key is sent with either MNC form (no-key decode), so key tokens = 0 and break-even = 0; payload savings = total savings. MNC28x-R51 is 104 o200k tokens above terse English (2.9 points less saved; cl100k +144, 2.7 points) and **misses the cost target**: terse 2088 + round(1% × 3524) = 35 → target 2123, actual 2192 (+69). The encoder's note (NOTE-mnc28x.md) puts the round 48-51 restorations at about +172 gross and its step-C cuts at about −68; per section x vs terse (o200k): §1 602 vs 565 (+37), §2 379 vs 389 (−10), §3 584 vs 543 (+41), §4 627 vs 591 (+36). MNC28 is 351 o200k tokens above terse (9.9 points).

## Direct use, strong reader (60 q; strict regexes)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 59/60 (S 44/45) | – | §1.q12 (S, intact "should" read as required) |
| MNC28 | 59/60 (S 44/45) | 59/60 (S 44/45) | §1.q12 (S) both runs |
| MNC28x-R51 | **60/60 (S 45/45)** | **60/60 (S 45/45)** | none |
| terse | 58/60 (S 44/45) | 58/60 (S 44/45) | §1.q12 (S, "should" dropped), §2.q13 (F, bicycle date scope) — both runs |
| summarize | 59/60 (S 44/45) | – | §1.q12 (S, "should" → "must") |
| LLMLingua-2 0.66 | 55/60 (S 41/45) | – | §1.q12, §1.q14, §2.q7, §3.q10 (S); §2.q13 (F) |
| LLMLingua-2 0.5 | 49/60 (S 38/45) | – | §1.q9, §1.q12, §2.q7, §3.q8, §3.q10, §4.q1, §4.q14 (S); §1.q15, §2.q10, §2.q11, §2.q13 (F) |
hop-2: 18/18 for every text except LLMLingua-2 0.5 (16/18).

### Miss classification (every miss inspected: question, gold, answer)
- **§1.q12 (S) "Must every cancellation message include a suggested backup date?" gold "no - it is recommended (should), not required": the gold is not an artefact (it follows the protocol's should = recommended convention), but the cause differs by text.**
  - **Reading error, payload intact — original and MNC28 (×2).** The original says "You should suggest a backup date in every cancellation message."; MNC28 kept "should suggest a backup date in every cancellation message." Both readers still answered "yes" ("yes (the TEXT says the assistant should suggest one)"). The original's own reader made the same slip, so this does not show that MNC28 lost anything; the item partly measures how a reader resolves "should" in an instruction.
  - **Payload loss — terse (×2), summary, LLMLingua-2 (both).** Terse "Every cancellation msg: suggest backup date." (bare imperative); summary "It must also suggest a backup date." (should turned into must); LLMLingua-2 deleted "You should", leaving "suggest backup date in (every) cancellation message".
  - **x passed 2/2** ("no, it is a 'should' (recommended), not a strict must"); its payload line is "should: suggest backup date in every cancellation msg." The "should:" label is the visible difference from MNC28 and matches r48 (x 2/2 vs terse 0/2) and r50 (MNC28 r2 slip, x 2/2), but this is one question with 2 runs: a hint, not proof.
- **terse §2.q13 (F): payload loss (qualifier scope).** Original 자전거, 그리고 11월 이후에 구입한 전자제품은 반드시 상자에 넣어 — bicycles always; electronics only if bought from November. Terse "Bicycles & electronics bought Nov onward must be boxed." let the date attach to both; both readers said an October bicycle need not be boxed. x split it ("Bicycles must be boxed; also electronics only if bought Nov onward"; NOTE-mnc28x.md step A item 6) and MNC28 kept a separate line ("bicycles must be stored in a box."); both passed 4/4. The summary kept the Korean wording and passed.
- **LLMLingua-2: payload loss (token deletion).** 0.66: §1.q14 "the pilot of their own flight" → "pilot flight"; §2.q7 "만 70세 이상인 사람만으로 이루어진 세대" (households made up only of people 70+) → "만 70세"; §2.q13 "이후에" (from … onward) deleted; §3.q10 "par exemple" deleted (open list closed); §1.q12 as above. 0.5 additionally: §1.q9 "by the owners themselves" deleted; §1.q15 "for passengers who booked" deleted, so the reader tied the photo to the 1 March date; §2.q10 the 15 December no-intake sentence cut to fragments; §2.q11 "결과"/"아니라" deleted; §3.q8 "particulier" (private) deleted; §4.q1 the 15:00 check deleted (only "07:00" left); §4.q14 the emergency number cut to "055 555".
- No bare-"not stated" artefacts this round, and no open-list gold problem (§3.q10 gold accepts "yes", "likely yes" and "not stated").

## Blind decode (independent judge; 196 facts, 153 S / 43 F)
| Decode | kept | S distortions / losses | F errors | descriptive_not_prohibitive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC28 A | 194 | **2** / 0 | 0 | 0 | 1 | 1 (causal link, §3) |
| MNC28 B | 194 | **2** / 0 | 0 | 0 | 1 | 1 (causal link, §3) |
| MNC28x A (X) | 193 | **3** / 0 | 0 | 1 (S) | 3 | 1 harmless "the TEXT does not say whose" note |
| MNC28x B (Y) | 193 | **3** / 0 | 0 | 1 (S) | 3 | 1 harmless "the TEXT does not say whose" note |
0 facts lost in any decode.
- **MNC28 (both decodes, same two items):**
  - 1.32 (S, changed_rule, **not** a judgment call): "Never share the address of **a** launch site" (any launch site) → "the launch-site address" (one definite site). Payload: "never share launch-site address with anyone who has not paid…" — article dropped in the payload.
  - 3.34 (S, changed_rule, judgment call): "chaque élève doit reprendre **lui-même** les siennes" (personally) → "Each student must take their own fibres back", no longer excluding someone else collecting. Payload: "each student must take own back at end of course" — "lui-même" dropped in the payload.
  - Added (both): "because the workshop does not store them" — a causal link the original does not state (it joins the two facts with "et").
- **MNC28x-R51 (both decodes, same three items, all judgment calls):**
  - 2.12 (S, **descriptive_not_prohibitive**): "신청서에는 … 적어야 하며" (must write) → "The form asks for …". Payload: "Form: household-head name, building/unit no., contact." — obligation verb dropped in the payload (MNC28 kept "form must include").
  - 3.27 (S, changed_rule): "si **son** employeur la demande à sa place" (the student's own employer) → "an employer … on a student's behalf". Payload: "Employer asks for student → forward to Hélène." — possessor dropped (MNC28 kept "student's employer"; terse has the same wording as x).
  - 3.42 (S, changed_rule): "toute demande **concernant** le métier de la vitrine" (any request about the window loom) → "any request for the shop-window loom" (narrowed to requests to use/book it). Payload: "Any request for the shop-window loom → Bastien." (MNC28 kept "any request about window (vitrine) loom").
  - Added (both): a note "the TEXT does not say whose" on the voucher-extension approval (accurate; no new rule).
- The two forms failed on **different** items. The R51 x rules fixed MNC28's two (x: "Never share the address of a launch site", "Each student must take own back themselves"), and every r50 x distortion type (outside-door article, per-household limit, ">limit" scope) is absent this round. x's three new items are a possessor, a topic preposition and an obligation verb on a form-content line.

## Verdict
- **MNC28 main: FAIL the strict gate** — S 44/45 in both runs (§1.q12, a reading error on an intact "should" line, made by the original's reader too) **and** 2 S distortions in each decode (1 clear a→the from article dropping, 1 judgment call from a dropped "lui-même"). **READY COUNTER: MNC28: 0/3** (stays 0; rules unchanged and frozen, sha1 f70a3563).
- **MNC28x-R51: FAIL, not promoted** — reading S 45/45 ×2 (60/60 ×2, the only text with no miss) met, but decodes had 3 S distortions each (2 changed_rule + 1 descriptive_not_prohibitive, all judgment calls; 0 S losses) **and** the cost target was missed (2192 > 2123). Under the strict gate any S distortion fails, judgment call or not.
- **Not a new best.** LEADERBOARD rule: "facts kept must not drop, and payload + key tokens must fall, both measured blind"; the current best (MNC3, r3) kept 100% of facts in blind decode, and neither MNC form kept 100% here (MNC28 194/196, x 193/196). Terse English also saved 2.9 points more than x (40.7% vs 37.8% o200k) and 9.9 more than MNC28, though it lost the bicycle date scope (58/60 ×2). x scored highest of all texts on the strong reader (60/60 ×2 vs original 59/60).
- Secondary weak reader (local Qwen2.5-7B Q4_K_M ×3 runs, mnc28 / original / mnc28x): **pending** — r51 queue started 2026-11-30 01:21 CT (queue7b.sh; at write-up only mnc28 run 1 had finished). The next run scores it with `ANS=answers_7b/keep python3 ../tools2/score.py .` after "queue done". Bench-v1 on main and x: still pending.
