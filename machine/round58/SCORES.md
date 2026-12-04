# Round 58 scores (2026-12-03, run ~21:56-22:50 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (second dispatch; the first attempt failed check_author with WARN fix-1, r58-7, r58-9b, r58-10c and was moved unread-by-orchestrator to round58_sealed/attempt1/; the retry passed with no WARN). §1 en Fletcher's Mark Archery Range email assistant / §2 zh (Simplified) 幸福里 residents' notice on appliance recycling (everyday text) / §3 es fitting studio email assistant / §4 hi "हरी छत" rooftop-garden service email assistant. 3,104 o200k / 5,416 cl100k tokens. **60 questions** (44 S, 16 F; 22 hop-2), sealed in round58_sealed until all texts were hashed (questions.sealed.sha1 and questions.sha1 = b0227b69, identical; encoded_before_questions.sha1 written before unsealing). Encoders never saw the questions.
Versions: **MNC29 main** frozen (MNC29-RULES.md 2d3da0e7 + ENCODER-CHECKLIST-MNC29.md 3568cc69, byte-identical to r57). **MNC29x-R58** experimental (f6b16fd2). AUTHOR-R58 64696ecc. Hashes: VERSIONS.sha1.
Readers: fresh no-context frontier helpers given only text + questions (one helper per call; isolation by instruction only), every job id logged in dispatch/jobs.log (author ×2, terse, summarize, MNC29 enc, x enc, 10 readers, 4 decodes, judge; none orphaned, none discarded). Terse ×2. LLMLingua-2 local 0.66/0.5 (chunks [2,1,2,2], max model tokens per chunk [489,436,498,499], all ≤512). Independent decode judge (R58 template). Scoring: author's regexes, `score.py . -m`, **strict, no overrides**.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3104 | 0 | 5416 | 0 |
| MNC29 (main) | 2405 | 22.5% | 2601 | 52.0% |
| MNC29x-R58 | 1997 | 35.7% | 2163 | 60.1% |
| terse English (a) | 1868 | 39.8% | 1960 | 63.8% |
| summarize (b) | 2184 | 29.6% | 3708 | 31.5% |
| LLMLingua-2 0.66 | 2050 | 34.0% | 3582 | 33.9% |
| LLMLingua-2 0.5 | 1589 | 48.8% | 2736 | 49.5% |
No key is sent with either MNC form (no-key decode): key tokens 0, break-even 0. **MNC29x-R58 missed its cost target**: target terse 1868 + 31 = 1899, actual 1997 (+98 over target, **+129 over terse**); the encoder stopped after STEP 5 as its rules require (STEP 2: 101 restorations, +150; budget changes R13 "(unnamed)" off −3, R31 "at all" off −5; STEP 3: 11 cuts, −21; R4 article trial not kept, +2/line). Per section x vs terse: §1 566/517, §2 340/336, §3 521/482, §4 570/533. **MNC29 is 537 o200k above terse** (r57: +523).

## Direct use, strong reader (60 q; strict regexes, no overrides)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | **60/60 (S 44/44)** | – | none |
| MNC29 | 59/60 (S 43/44) | 59/60 (S 43/44) | §4.q11 ×2 |
| MNC29x-R58 | **60/60 (S 44/44)** | 59/60 (S 43/44) | r2 §4.q11 |
| terse | 58/60 (S 42/44) | 57/60 (S 41/44) | §1.q6 ×2, §1.q14 ×2, r2 §4.q11 |
| summarize | 58/60 (S 42/44) | – | §1.q6, §4.q15 |
| LLMLingua-2 0.66 | 55/60 (S 42/44, F 13/16) | – | §1.q6, §2.q2, §2.q3, §2.q9, §2.q10 |
| LLMLingua-2 0.5 | 49/60 (S 38/44, F 11/16) | – | §1.q5, §1.q14, §1.q15, §2.q2, §2.q3, §2.q8, §2.q9, §2.q10, §2.q13, §3.q6, §4.q15 |

### Miss classification (each inspected; nothing overridden)
- **§4.q11 (S; gold/scorer artefact — synonym).** Q: who must close the rooftop main valve when the tank leaks? Gold "the customer (themselves)"; accept regex `customer|\bthey\b|themselves|ग्राहक`. MNC29 ×2, x r2 and terse r2 answered "the client" — correct in meaning (the payloads render ग्राहक as "client": "tell client … client must shut the rooftop main valve themselves"), but "client" is not in the accept regex. Original, x r1 and terse r1 answered "the customer". This single synonym artefact is the only miss for MNC29 and x.
- **§1.q6 (S; payload-side in terse/summ/LLMLingua 0.66).** Who may move a lane booking (gold: the assistant, once, free). Terse/summ wrote "Lane booking move: first free" with no actor; readers answered "not stated"/"the customer". MNC29 and x kept the actor ("Customer wants lane booking moved: may move it…") and passed ×4.
- **§1.q14 (S; should-question).** Gold "recommended, not required"; terse dropped "should" (imperative) → answered "required" ×2; LLMLingua 0.5 same. MNC29/x passed.
- **summ §4.q15 / LLMLingua 0.5 §4.q15 (S):** optional "may give" read as required (permission marker lost).
- **LLMLingua (token deletion):** §2 Chinese facts deleted (office location, required fields, the >60 kg fee rule, fridge discount sum, injured-resident pickup clause); 0.5 also lost the Level 2 card exception, the head-RO-only lane closure and the studio-only deposit refund.

## Blind decode (independent judge; 233 facts: 188 S / 45 F)
| Decode | kept | S distortions / losses | F errors | descriptive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC29 A | **233** | **0** / 0 | 0 | 0 | 0 | minor clarification only |
| MNC29 B | **233** | **0** / 0 | 0 | 0 | 0 | minor rewording only |
| MNC29x X | 232 | **1** / 0 | 0 | 0 | 1 of 1 | headings, "(RO)" |
| MNC29x Y | 232 | **1** / 0 | 0 | 0 | 1 of 1 | "(RO)", "Jobs" |
x f32 (both decodes, payload-side): the payload wrote "Juniors ≥12 or any with Level 2 safety card: may shoot without parent on line" — the noun "junior" was dropped from the second alternative (MNC29 checklist item 2 / x R3 qualifier noun), decoded as "anyone with a Level 2 card". MNC29 wrote the split form "Any junior holding a Level 2 safety card may shoot …" and kept it. **MNC29: two perfect decodes (233/233 ×2).**

## Verdict (strict gates, no overrides)
- **MNC29 (frozen main): strict FAIL** — decodes clean (0 S ×2) but strong-reader S 43/44 ×2 by regex; the only miss is the §4.q11 synonym artefact above. In substance MNC29 kept every instruction this round, but the gate is regex-strict, so the **ready counter stays MNC29: 0/3**.
- **MNC29x-R58: not promoted** — cost target missed (+129 over terse) and 1 S distortion in each decode (payload-side, judgment call).
- **Not a new best** (bench-v1 not re-run; no form beat terse on tokens with clean safety).
- 7B secondary: **not run** — queue7b.sh aborted at 22:23 CT because a llama-server not started by this routine (pid 864537, :8091) is running; not touched.
