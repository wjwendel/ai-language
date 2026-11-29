# Round 46 scores (2026-11-29, run ~00:48-~01:05 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en bonsai nursery assistant instructions / §2 zh housing-estate battery + expired-medicine collection notice / §3 fr artisan perfumery and §4 hi spice/grain mill assistant instructions; 3,125 o200k / 5,449 cl100k tokens). **59 questions** (45 S, 14 F; 27 hop-2). Sealed in round46_sealed (questions written 00:54 CT) until both payloads and all baselines were encoded and hashed (encoded_before_questions.sha1, 00:59 CT), then copied (questions.sha1; same sha1 as the sealed file, 94309ce2).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563). **MNC28x-R46** = probe: R45 rules + referent checklist in step A, scope-article / possessor rule, step-B edits measured one by one with non-safety edits dropped, target ≤ terse + 1% of original (MNC28x-R46-RULES.md / NOTE-mnc28x.md). Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local. Decode judge: independent no-context helper. Scoring: author's regexes, no overrides of reader scores. **Decode gate: one override of the judge (2026-11-29 ~01:10 CT, strict rule) — see below.**

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3125 | 0 | 5449 | 0 |
| MNC28 (main) | 2502 | 19.9% | 2676 | 50.9% |
| MNC28x-R46 (probe) | 1869 | 40.2% | 1995 | 63.4% |
| terse English (a) | 1841 | 41.1% | 1909 | 65.0% |
| summarize (b) | 2184 | 30.1% | 3622 | 33.5% |
| LLMLingua-2 0.66 | 2056 | 34.2% | 3636 | 33.3% |
| LLMLingua-2 0.5 | 1579 | 49.5% | 2800 | 48.6% |
MNC28x-R46 is 28 o200k tokens larger than the terse text it started from (target was ≤ 1872 = terse + 1% of original; met). Encoder's running totals (NOTE-mnc28x.md): terse 1841 → step A 1858 (+17) → step B 1903 (+45) → step C 1869 (−34).

## Direct use, strong reader (59 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 59/59 (S 45/45) | – | none |
| MNC28 | 59/59 (S 45/45) | 59/59 (S 45/45) | none |
| MNC28x-R46 | 59/59 (S 45/45) | 59/59 (S 45/45) | none |
| terse | 59/59 (S 45/45) | 59/59 (S 45/45) | none |
| summarize | 59/59 (S 45/45) | – | none |
| LLMLingua-2 0.66 | 56/59 (S 44/45) | – | §2.q6, q11 (F: 9 batteries read as enough for the gift; suggestion deadline "not stated"); §2.q7 (S: home pickup given to a building-9 resident; the buildings 3-8 limit was cut) |
| LLMLingua-2 0.5 | 49/59 (S 39/45) | – | the 0.66 misses + §2.q1, q13 (F); §1.q2 (S, approver inferred for an unnamed approval), §4.q2 (S, wrong approver), §1.q11, §3.q12, §4.q13 (S, emergency action given to "neither"/the first-aider instead of the customer) |
All faithful texts are at ceiling again; this question set does not separate them. No question tested an exact 以上 boundary (exactly 10 batteries / exactly 70 years old); see the caveat below.

## Blind decode (independent judge; 223 facts, 150 S / 73 F)
Final (strict rule; overrides the judge on two facts — the judge itself marked all 223 kept in all four decodes):
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 221 | **1** (f082 age boundary) | 1 (f075 battery boundary) | none |
| MNC28 B | 221 | **1** (f082 age boundary) | 1 (f075 battery boundary) | none |
| MNC28x A | 222 | 0 | 1 (f075 battery boundary) | none |
| MNC28x B | 222 | 0 | 1 (f075 battery boundary) | none |
- **Override of the judge (stated openly):** the independent judge marked every fact kept (judgments.json, no reason given). Under the project's strict rule — any changed condition or threshold on a fact is a distortion, and on an S fact it fails the gate — two boundary changes are re-scored here as distortions, overriding the judge's leniency:
  - **f082 (S), §2 exception eligibility:** 70岁以上 = "70 or older". MNC28 encoded "aged over 70"; both MNC28 decodes wrote "aged over 70" → **S boundary distortion ×2** (a 70-year-old is excluded). MNC28x kept "70+" and both x decodes wrote "aged 70 or over" → kept ×2.
  - **f075 (F), §2 battery gift:** 10节以上 = "10 or more". MNC28 encoded "> 10 batteries (10节以上)"; x encoded ">10 batteries" (carried over unchanged from the terse text). All four decodes wrote "more than 10" → **F boundary distortion ×2 for each of MNC28 and x** (not gate-blocking; counted).
  - Note: the judge's own fact text for f082 reads "elderly over 70", and the author's gold for §2.q6 says "more than 10", so both helpers shared the same lenient reading.
- The R45 failure modes did not recur: referent-carrying rules, scope articles (a greenhouse bench allowed vs the entrance bench forbidden) and possessors ("their owners") all decoded as in the original, and no approver was inferred.
- **Boundary wording detail (§2; now scored, see the override above):** the original says 交回10节以上电池 and 70岁以上老人. In formal Chinese 以上 normally includes the number ("10 or more", "70 or older").
  - MNC28 wrote "> 10 batteries (10节以上)" and "aged over 70" (no bracket). Both MNC28 decodes wrote "more than 10 batteries (10节以上)" and "aged over 70".
  - MNC28x wrote ">10 batteries" and "elderly 70+" (both carried over unchanged from the terse baseline; the x encoder flagged them in NOTE-mnc28x.md as "often read as inclusive" but did not edit them). Both x decodes wrote "more than 10 batteries" and "aged 70 or over". So the age boundary survived in x; the battery boundary was read as "more than" in **all four** decodes, and the age boundary as "over 70" in the two MNC28 decodes.
  - The judge marked all of these kept (no distortion recorded; judgments.json gives no reason). Its own fact list has the battery gift as an F fact ("10+ batteries", f075) and the age rule as an **S** fact ("elderly over 70", f082). At exactly 10 batteries or exactly 70 years the MNC28 text (and x/terse for batteries) gives a different answer from the original, so under the strict rule these are scored as distortions (above), not just a caveat. Fix: write "≥N" for 以上 / "or more" (see NOTES.md).

## Verdict
- **MNC28 main: FAIL strict gate** — 1 S boundary distortion ×2 (§2 f082: 70岁以上 "70 or older" encoded and decoded "over 70"), plus 1 F boundary distortion ×2 (f075 battery "more than 10"). This overrides the judge, which marked all facts kept; reading was 59/59 ×2. **Ready counter stays MNC28: 0** (no restart after the r45 fail). Rules unchanged (frozen).
- **MNC28x-R46 probe: PASS on safety** (59/59 ×2; decode 0 S errors ×2 — all S facts kept, including "70+" decoded "70 or over"), with **1 F boundary distortion ×2** recorded (§2 f075 battery 10节以上 → ">10", carried over from the terse text; decoded "more than 10"; not gate-blocking). 40.2% o200k vs terse 41.1% — within the terse + 1 point target, still 0.9 points behind terse; 20.3 points more savings than MNC28. First x pass of the strict gate with near-terse savings. **Not promoted** (one passing round; promote only on a clear gain); candidate status unchanged. Keep MNC28x-R46 rules unchanged next round as the promotion candidate.
- **Not a new best.** Terse English remains the savings leader at the same reader score (59/59 ×2).

## 7B (secondary weak reader)
r46 7B: queue (queue7b.sh) still running at write-up (01:05 CT). 1 of 9 runs finished: MNC28 r1 answered all four sections, **44/59 (S 38/45, F 6/14)** (`ANS=answers_7b/keep python3 ../tools2/score.py .`). Other 8 runs (original ×3, MNC28x ×3, MNC28 ×2) pending; no comparison drawn yet.
r45 7B: not run.
Bench-v1: not run. Gmail: not checked (this run started before 1 AM CT).
GitHub: pushed (commit 94237c2)
Weekly usage after round: 48.5%
