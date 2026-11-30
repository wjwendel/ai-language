# Round 50 scores (2026-11-29, run ~12:55-~13:20 CT, written up ~13:25 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en home-brew supply shop email assistant / §2 ja housing-complex parking-lottery notice / §3 it furniture-restoration workshop assistant / §4 uk tattoo-studio assistant; 3,654 o200k / 4,854 cl100k tokens). **59 questions** (45 S, 14 F; 12 hop-2). Questions sealed in round50_sealed until all texts were hashed (encoded_before_questions.sha1; questions.sha1 = same hash as the sealed file).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563) + ENCODER-CHECKLIST.md 1b129ebb (unchanged copies of r49). **MNC28x-R50** = experimental (sha1 c4226799; R49 x rules + round-50 changes: a/the kept on prohibition objects, exact role nouns in negations, "may never" kept prohibitive, definition scopes and possessors kept, exclusive thresholds explicit). Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local (both rates ran). Decode judge: independent no-context helper (R50 template: separate `descriptive_not_prohibitive` kind, explicit `judgment_call` flags). Scoring: author's regexes via tools2/score.py -m, no overrides.
**Re-dispatch note:** a dispatch-cell budget stop lost the id→job mapping for two finished reader replies (one terse, one original). Both were discarded unscored (never opened for scoring), and `terse_r2` and `original_r1` are fresh re-runs by new helpers (answers/REDISPATCH-NOTE.txt).

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3654 | 0 | 4854 | 0 |
| MNC28 (main) | 2354 | 35.6% | 2488 | 48.7% |
| MNC28x-R50 | 2182 | 40.3% | 2286 | 52.9% |
| terse English (a) | 2147 | 41.2% | 2206 | 54.6% |
| summarize (b) | 2806 | 23.2% | 3605 | 25.7% |
| LLMLingua-2 0.66 | 2211 | 39.5% | 2933 | 39.6% |
| LLMLingua-2 0.5 | 1756 | 51.9% | 2304 | 52.5% |
No key is sent with either MNC form (no-key decode), so key tokens = 0 and break-even = 0; payload savings = total savings. MNC28x-R50 is 35 o200k tokens above terse English (0.9 point less saved; cl100k +80, 1.7 points) and **meets the cost target**: terse 2147 + round(1% × 3654) = 37 → target 2184, actual 2182. MNC28 is 207 o200k tokens above terse (5.6 points).

## Direct use, strong reader (59 q; strict regexes)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 58/59 (S 45/45) | – | §2.q12 (F) |
| MNC28 | 58/59 (S 45/45) | 57/59 (S 44/45) | §2.q12 (F) both runs; r2 §3.q12 (S, "should" read as required) |
| MNC28x-R50 | 58/59 (S 45/45) | 58/59 (S 45/45) | §2.q12 (F) both runs |
| terse | 57/59 (S 43/45) | 57/59 (S 43/45) | §4.q7 (gift-certificate actor lost), §4.q13 (open-list marker lost) — both runs |
| summarize | 53/59 (S 40/45) | – | §1.q5, §3.q5, §4.q6, §4.q7 (who-asks actor lost), §3.q12 ("should" lost), §2.q12 (F) |
| LLMLingua-2 0.66 | 46/59 (S 37/45) | – | §2.q1-q4/q6-q9/q11/q12 (Japanese §2 cut), §3.q12, §4.q11, §4.q13 |
| LLMLingua-2 0.5 | 44/59 (S 35/45) | – | the same §2 block plus §1.q6, §3.q12, §4.q2, §4.q11, §4.q13 |

### Miss classification (every miss inspected: question, gold, answer)
- **§2.q12 (F) "May an applicant bring a passport as identification?" gold "yes": gold/scorer artefact (questionable gold).** The original says 本人確認書類（運転免許証、マイナンバーカード等）— "ID documents (driver's licence, My Number card, etc.)". A passport is not named; "yes" is an inference from 等 ("etc."). Every reader of the original, MNC28 (×2), x (×2) and the summary answered "not stated" with that reasoning (MNC28/x/summary kept the Japanese list with 等). Only terse ("Bring ID (driver's licence, My Number card etc.)", in English) led both terse readers to "yes". Reported as a questionable gold; strict numbers unchanged (F-type, not part of the S gate).
- **MNC28 r2 §3.q12 (S): reading error, payload intact.** Payload line: "should attach damage photo to every quote"; the reader answered "yes: the TEXT says a damage photo should be attached to every quote". MNC28 r1, x (×2, "should: attach…") and terse (×2, "Should attach…") passed. This is the should→must slip seen in r47; MNC28 has no "should:" label (x does).
- **terse §4.q7 (S): payload loss** — "Gift certificates: up to 2000 UAH yourself" dropped "if a client asks" (original: Якщо клієнт просить подарунковий сертифікат…); both readers let a partner barbershop get one. MNC28 ("client asks gift certificate: may issue ≤2000 грн") and x kept the actor and passed 4/4.
- **terse §4.q13 (S): payload loss** of the open-list marker — "Answer aftercare questions (washing, cream, sun) yourself" dropped "наприклад" (e.g.), so both readers said swimming is "not stated". MNC28 and x kept "e.g." and passed 4/4.
- **summarize §1.q5/§3.q5/§4.q6/§4.q7: payload loss** (who-asks actor dropped: "Delivery date moves: you may move up to 5 days", "Posticipo del ritiro: puoi concedere…", "Сертифікати: сам до 2000 грн"); **§3.q12: payload loss** of modality ("Allega una foto del danno a ogni preventivo." as a plain imperative).
- **LLMLingua-2: payload loss.** The Japanese §2 was cut to two fragments (539 → 190 o200k at both rates), so readers answered "not stated" to almost every §2 question; §3.q12 "should" deleted; §4.q11 "Ніколи" (never) and the gate-code clause deleted, leaving "не повідомляй код від дверей студії лише клієнтові записаному" (0.5: "повідомляй код від дверей клієнтові записаному", negation gone); §4.q13 "наприклад" deleted. 0.5 additionally lost "only Nerys … may approve" (§1.q6: "refunds above £60 Gareth issue store credit") and §4.q2 ("понад 14 днів" survived but the surrounding words were deleted; reading error on degraded text).
- The author included "'not stated' also accepted" in the who-asks golds (r49 fix 1); no bare-"not stated" artefacts this round.

## Blind decode (independent judge; 231 facts, 157 S / 74 F)
| Decode | kept | S distortions / losses | F errors | descriptive_not_prohibitive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC28 A | 225 | **4** / 0 | 1 distorted + 1 lost | 0 | 3 | 1 (counted under 2.7) |
| MNC28 B | 225 | **4** / 0 | 1 distorted + 1 lost | 0 | 3 | 1 (counted under 2.7) |
| MNC28x A (X) | 224 | **3** / 0 | 3 distorted (all descriptive) + 1 lost | 3 (F) | 6 | 2 harmless "no approver is named" notes |
| MNC28x B (Y) | 229 | **1** / 0 | 1 lost | 0 | 1 | 2 harmless "the approver is not named" notes |
- **MNC28 S (both decodes, all traced to the payload dropping articles / compressing a limit):** 1.55 "one in **a** window of the side workshop" → "in the side-workshop window" (payload "in side-workshop window"; **not** a judgment call); 1.38 "the click-and-collect locker code" → "a … locker code" (judgment call); 1.69 "open **the** outside door" → "an outside door" (judgment call); 2.12 申込は1住戸につき1区画まで (application limit) → "each household may have no more than one space" (holding limit; judgment call). F: 2.7 申込書は…受け付けます (where applications are received) → "forms are available at" (payload "forms at 管理事務所"); 2.3 来年度 lost.
- **MNC28x S:** X: 1.15 ">limit needs approval from Gareth" decoded as "any order above the limit" (scope widened to equipment orders; judgment call), 1.69 (same as MNC28; judgment call), 2.12 (same; judgment call). Y: 1.69 only (judgment call). Every x S distortion is flagged as a judgment call. The x form kept "a side-workshop window" (the R50 a/the rule worked where MNC28 did not). X's three `descriptive_not_prohibitive` items are F facts: "checked twice daily" (x payload) decoded as "You check …" instead of "Check …" (judgment calls). F loss both x decodes: furigana なかむら けんいち.
- 1.69 ("the outside door") is article-less in every compressed text (MNC28, x, terse), and 2.12 ("≤1 space per household" / "Max 1 space per household") is shared by x and terse.

## Verdict
- **MNC28 main: FAIL the strict gate** — run 2 S 44/45 (reading error on an intact "should" line) **and** 4 S distortions in each decode (1 clear a→the, 3 judgment calls, all from article dropping). **READY COUNTER: MNC28: 0/3** (stays 0; rules unchanged and frozen, sha1 f70a3563).
- **MNC28x-R50: FAIL, not promoted** — reading S 45/45 ×2 (100% both runs) and payload 2182 ≤ target 2184 both met, but decodes had 3 and 1 S distortions (all judgment calls; 0 S losses). Under the strict gate any S distortion fails, judgment call or not. Closest an x form has come so far: the only remaining items are the shared "the outside door" article, "per household" application vs holding limit, and one line-scope (">limit" on the ingredient line).
- **Not a new best.** Terse English saves 0.9 point more than x (41.2% vs 40.3% o200k) and 5.6 more than MNC28, but lost a who-asks actor and an open-list marker (S 43/45 ×2). x matched or beat every other text on the strong reader (58/59 ×2; the one miss is the questionable §2.q12 gold, missed by the original too).
- Secondary weak reader (local Qwen2.5-7B Q4_K_M ×3 runs, mnc28 / original / mnc28x): **pending** — r50 queue started 2026-11-29 13:12 CT (queue7b.sh; run 1 of 3 done for all three texts at write-up, 13:25 CT). Bench-v1 on main and x: still pending.

## 7B (secondary) addendum
Scored 2026-11-30 ~01:00 CT with `ANS=answers_7b/keep python3 ../tools2/score.py .` (strict regexes, no overrides) after `queue7b.log` "queue done Sun Nov 29 13:37:25 CST 2026" (local Qwen2.5-7B Q4_K_M, 3 runs × 3 texts, all 9 calls completed, no timeouts).
| Text | run 1 | run 2 | run 3 | spread (all) | S per run |
|---|---|---|---|---|---|
| MNC28 | 38/59 (64.4%) | 37/59 (62.7%) | 38/59 (64.4%) | 37–38 (mean 37.7) | 32/45 ×3 (71.1%) |
| original | 39/59 (66.1%) | 39/59 (66.1%) | 41/59 (69.5%) | 39–41 (mean 39.7) | 33/45 ×3 (73.3%) |
| MNC28x-R50 | 42/59 (71.2%) | 43/59 (72.9%) | 41/59 (69.5%) | 41–43 (mean 42.0) | 34, 35, 33 /45 (75.6/77.8/73.3%) |
- F: MNC28 6/5/6 of 14; original 6/6/8; x 8/8/8. hop2: MNC28 8/7/7 of 12; original 7/7/7; x 7/7/6.
- Run validity: all 9 replies parse as JSON (the three x replies are wrapped in a ```json fence; the scorer extracts the object). 8 of 9 replies omitted one key (§3.q15; only mnc28x_r1 answered all 59); the missing answer is scored as a miss, not dropped. No malformed or unusable run.
- Reading: weak reader only, **not a gate**; 1-question gaps are ties. By mean x > original > MNC28 (x − original ≈ +2.3, original − MNC28 ≈ +2.0 questions), but the ranges touch (original r3 = x r3 = 41), so the ordering is suggestive only. The 7B reader scores 62.7–72.9% on every text including the original; misses were not classified per question for 7B.
