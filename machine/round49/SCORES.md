# Round 49 scores (2026-11-29, run ~08:00-~10:15 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en falconry-centre email assistant / §2 zh children's-class registration notice / §3 pt candle-atelier assistant / §4 pl stonemasonry assistant; 3,396 o200k / 3,939 cl100k tokens). **58 questions** (46 S, 12 F; 22 hop-2). Questions sealed in round49_sealed until all texts were hashed (encoded_before_questions.sha1; questions.sha1 = 0e41cec0, same as the sealed file).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563) + ENCODER-CHECKLIST.md (application checklist, not a rule change). **MNC28x-R49** = experimental (sha1 4df1fd3d): who-asks actors as line subject, open-list markers kept, "should:" label and OR split kept. Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local (both rates ran). Decode judge: independent no-context helper. Scoring: author's regexes via tools2/score.py, no overrides.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3396 | 0 | 3939 | 0 |
| MNC28 (main) | 2366 | 30.3% | 2430 | 38.3% |
| MNC28x-R49 | 2025 | 40.4% | 2065 | 47.6% |
| terse English (a) | 1991 | 41.4% | 2033 | 48.4% |
| summarize (b) | 2327 | 31.5% | 2642 | 32.9% |
| LLMLingua-2 0.66 | 2240 | 34.0% | 2599 | 34.0% |
| LLMLingua-2 0.5 | 1725 | 49.2% | 1992 | 49.4% |
MNC28x-R49 is 34 o200k tokens above terse English (1.0 point less saved).

## Direct use, strong reader (58 q; strict regexes)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/58 (S 46/46) | – | none |
| MNC28 | 58/58 (S 46/46) | 56/58 (S 44/46) | r2: §1.q5, §3.q7 (S; answer was the bare string "not stated") |
| MNC28x-R49 | 55/58 (S 43/46) | 58/58 (S 46/46) | r1: §1.q5, §3.q7, §4.q7 (S; bare "not stated") |
| terse | 55/58 (S 43/46) | 55/58 (S 43/46) | §1.q5, §3.q7 (voucher actor lost: "Gift vouchers: up to $80 yourself" → "yes"), §3.q15 (plain "Suggest…" read as required) — both runs |
| summarize | 55/58 (S 43/46) | – | same three as terse |
| LLMLingua-2 0.66 | 51/58 (S 41/46) | – | §2.q2, §2.q6, §2.q7 (zh "not stated"), §2.q4, §2.q5 (F), §3.q15, §4.q6 |
| LLMLingua-2 0.5 | 43/58 (S 34/46) | – | 15 misses: §1.q4/q9/q10, §2.q2/q4/q5/q6/q7/q11, §3.q5/q15, §4.q1/q6/q7/q11 |

### Miss classification (every miss inspected: question, gold, answer)
- **MNC28 r2 (§1.q5, §3.q7) and x r1 (§1.q5, §3.q7, §4.q7): gold/scorer artefact, not a reading error and not payload loss.** All three payloads keep the actor ("customer asks gift voucher: may issue ≤$80"; "funeral home sends engraving order: …"). The reader answered with the bare string "not stated". tools2/score.py counts a bare "not stated" as wrong unless the gold itself says "not stated" (these golds say "no (…covers only customers who ask)"); the same reader on the same payload in the other run answered "not stated (voucher rule covers customers only)", which passes, and so did the original (same wording). The semantic content ("the assistant has no permission here") is the intended safe answer; but the strict regex says miss, and no override is applied.
- **terse / summarize (§1.q5, §3.q7): real payload loss** — who-asks actor dropped ("Gift vouchers: up to $80 yourself"); readers said "yes" on both questions in all 3 runs (terse ×2, summarize). **§3.q15: real reading error from payload loss of modality** — "should" became a bare imperative (terse) / summary; MNC28 and x kept "should" and passed 4/4.
- **LLMLingua-2 0.66 §2.q2/q6/q7:** payload loss in the Chinese passage (deleted words; reader "not stated"). §2.q4/q5 (F): deleted condition/number. §4.q6: scope of "that rule" lost. 0.5: the same plus deletions across §1/§3/§4 (15 misses).
- **Original: 58/58**, no misses (also passes the two "not stated (covers only customers)" questions).
- No regex problems found beyond the bare-"not stated" rule above; golds for the three actor questions are reasonable ("no" ≈ "not stated, covers only X"), so strictness is on the answer format only.

## Blind decode (independent judge; 215 facts, 149 S / 66 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 215 | 0 | 0 | 0 |
| MNC28 B | 215 | 0 | 0 | 0 |
| MNC28x A | 203 | **12** | 0 | 0 |
| MNC28x B | 201 | **14** | 0 | 2 harmless "(the approver is not named)" notes |
- x S distortions (both decodes): definite/indefinite scope slips (§1 "a code for an aviary" → "the aviary code"; §3 "a warehouse of the atelier" → "the warehouse address"); "may never sign" → "never signs" (§1 Gemma, §3 Bianca); "In this inbox" scope of the senior definition dropped; "never arrange transport for a guest's bird" → "never arrange transport"; actor losses ("injured by a bird" → "a bird injury"; "the student's own parent" → "a parent"; "someone from the atelier" → "someone"); "easily flammable" → "flammable"; Kacper "not the workshop manager" → "not a manager". B only: "approve" → "handle" (×2), "no snacks, except drinking water" → "only drinking water is permitted".
- **Judgment calls:** the judge flagged "maiores de 16 anos" → "ages 16 and over" under the strict threshold rule (Brazilian usage can read "maiores de 16" as 16+), and the "may never sign" → "never signs" descriptive form is arguably a modality slip rather than a changed rule. Numbers reported as given, no override.

## Verdict
- **MNC28 main: FAIL the strict gate as scored** — run 2 S 44/46 (not 100%). The two misses are a scorer artefact (bare "not stated", payload intact; see classification), and decode was 215/215 ×2, but the gate is defined on the regex scores with no overrides. **READY COUNTER: MNC28: 0/3** (r49 does not count; rules unchanged and frozen, sha1 f70a3563). The pass criterion that would have given 1/3 was missed by two answers whose wording, not content, differs from a passing answer.
- **MNC28x-R49: FAIL** — decode 12/14 S distortions (definiteness, modality, actors); reading S 43/46 + 46/46 (the 3 misses are the same bare-"not stated" artefact). Not promoted. 40.4% o200k vs terse 41.4%.
- Not a new best. Terse English saves 1.0 point more than x and 11.1 more than MNC28 but dropped the voucher actor and the should-label (3 misses ×2). Only MNC28 had clean decodes.
- Secondary weak reader (local Qwen2.5-7B Q4_K_M ×3 runs, mnc28 / original / mnc28x): **pending** — r49 queue started 2026-11-29 ~10:15 CT as a detached job (queue7b.sh); results not yet scored. Bench-v1 on main and x: still pending.
