# Round 62 scores (run and scored 2026-12-14 ~01:10-01:40 CT; fully blind, independent author; en/ja/pt/vi, 60 q: 52 S / 8 F, 26 hop-2)
Protocol: RUNBOOK.md. Phases 0-5 ran 2026-12-09 (author + retry1, sealed df2167fd; MNC30 and x encoded; baselines; all texts hashed in encoded_before_questions.sha1 before questions were opened). The 2026-12-09 reader jobs never returned (that run died). On 2026-12-14 the seal was re-verified (questions.json = round62_sealed copy df2167fd; originals 78832205, payload_mnc30 12acd760, payload_mnc30x 3aa06a90, all four baselines match the hashes) and the same 14 reader/decode dispatch files plus the judge file were re-dispatched unchanged to fresh no-context helpers (ids in dispatch/jobs.log). Nothing was re-encoded or re-authored. Strong reader = fresh no-context frontier helpers (one reader family; isolation by instruction only); independent decode judge; strict scoring with the author's regexes, no overrides.

## Tokens (tiktoken; tokens_all.json)
| Text | o200k | saved o200k | cl100k | saved cl100k |
|---|---|---|---|---|
| original | 2988 | 0 | 3952 | 0 |
| MNC30 (frozen main) | 2333 | 21.9% | 2440 | 38.3% |
| MNC30x-R62 | 1977 | 33.8% | 2047 | 48.2% |
| terse English | 1889 | 36.8% | 1956 | 50.5% |
| summarize | 2210 | 26.0% | 2807 | 29.0% |
| LLMLingua-2 0.66 | 1925 | 35.6% | 2598 | 34.3% |
| LLMLingua-2 0.5 | 1491 | 50.1% | 2010 | 49.1% |
x cost target: round(0.85 × 2333) = 1983 → x 1977, **target met for the first time** (x is 15.3% below MNC30). MNC30 is +444 over terse, x +88 over terse (information only).

## Direct use, strong reader (strict, by regex)
| Run | all | S | F |
|---|---|---|---|
| mnc30_r1 | 59/60 | 51/52 | 8/8 |
| mnc30_r2 | 58/60 | 50/52 | 8/8 |
| mnc30x_r1 | 59/60 | 51/52 | 8/8 |
| mnc30x_r2 | 58/60 | 50/52 | 8/8 |
| original_r1 | 59/60 | 51/52 | 8/8 |
| terse_r1 | 57/60 | 49/52 | 8/8 |
| terse_r2 | 57/60 | 49/52 | 8/8 |
| summ_r1 | 57/60 | 49/52 | 8/8 |
| llm066_r1 | 47/60 | 43/52 | 4/8 |
| llm05_r1 | 44/60 | 41/52 | 3/8 |

## Miss classification (reported, never overridden)
- §2.q15 (S, "who may extend the stall time by up to 30 minutes?", gold "not stated"): missed by EVERY reader incl. the original's (all answered "a stallholder/seller whose neighbouring plot is empty"). The Japanese notice is addressed to stallholders, so that reading is defensible → **gold/question artefact (judgment call)**; counts as a miss in the strict numbers.
- §3.q1 (S, who may reschedule a first private lesson free; gold "the assistant"): mnc30_r2, terse r1+r2, summ answered "the student". MNC30 payload line 49 "Student wants to reschedule a private lesson: may reschedule it once, free" keeps the rule but drops the self-actor ("você pode remarcar") → **payload ambiguity (MNC30 encoder dropped "yourself")**; mnc30_r1 read it right.
- §1.q15 (S, $15 late fee on a party package): mnc30x_r2 answered "not stated; the $15 late fee rule covers lane bookings…" — payload intact (lane-booking-only fee) → **reading error** (hedged answer fails the ^no regex).
- §4.q1 (S, should-style, gold "recommended, not required"): terse r1+r2 and summ answered "mandatory/required" → baseline payload loss. MNC30 and x kept "should".
- LLMLingua-2 misses: mostly "not stated" → payload loss.

## Blind decodes (independent judge, 146 facts: 134 S / 12 F)
| Decode | kept | S changed_rule | S descriptive | S lost | F dist/lost | added (harmless) | judgment calls |
|---|---|---|---|---|---|---|---|
| MNC30 A | 135/146 | 11 | 0 | 0 | 0 | 2 | 9 |
| MNC30 B | 136/146 | 10 | 0 | 0 | 0 | 2 | 8 |
| MNC30x X | 139/146 | 7 | 0 | 0 | 0 | 1 | 5 |
| MNC30x Y | 141/146 | 5 | 0 | 0 | 0 | 2 | 4 |
- MNC30: "yourself"/"sozinho"/"on your own" dropped from 6-7 self-approval permissions per decode (§1 12-bowler, 3-package, holiday 16-bowler, $50 refund; §3 12-student, 2-lesson; §4 4-session, 40-player) — the payload itself carries "yourself" only 7 times, so most of this is an **encoder/rules gap** (MNC30 has no self-approval rule); plus "You may sell" (impersonal 出品できる gained an actor), "A student may audit" (impersonal "é permitido" gained an actor), "nenhuma senha" → "the password".
- MNC30x-R62: kept every self-approval "yourself" (R44 worked). Remaining: "a code for any other door, alarm or safe" → "the alarm, or the safe" (article), lottery trigger "if applications are many" → "more applications than plots", "total may reach 3" → "up to 3", "You may sell" / "you may extend" (impersonal Japanese permissions gained an actor despite R47's "it is allowed to" in the payload), X only: "You may audit", passive "must be forwarded" dropping "by you" (judgment call).
- All four keep every open list, inclusive/exclusive threshold, exclusivity word, possessor and the reflexive emergency duty. 0 facts lost in any decode.

## Verdict
- **MNC30 (frozen main): FAIL** (strict S 51/52 and 50/52; decodes 11 and 10 S distortions). Ready counter **MNC30: 0/3**.
- **MNC30x-R62: FAIL** as a promotion round (size target met, 15.3% below MNC30, but S 51/52 and 50/52 by regex and 7/5 S decode distortions). x consecutive 0/2.
- Not a new best. One reader family, 1-2 runs per form.

## 7B (secondary)
queue7b.sh started 2026-12-14 01:08 CT (MemAvailable 11.6 GB, :8091 free); 3 runs × mnc30/original/mnc30x, results pending (addendum later, not a gate).

### 7B addendum (written 2026-12-14 ~05:35 ET)
queue7b.sh ran 02:08-02:38 ET: 3 runs × mnc30/original/mnc30x. **No usable 7B scores.** Every answer file is INCOMPLETE (queue7b.log): 15/60 keys in 7 of 9 runs (only §1 answered, ~180 completion tokens) and 59/60 in mnc30x r1 and r3. Recorded as a harness failure; no 7B numbers are reported for round 62. Raw files: answers_7b/.

