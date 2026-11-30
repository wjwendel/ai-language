# Round 53 scores (2026-11-30, scored and written up ~13:30-13:50 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en bottled-gas delivery email assistant / §2 ja housing-complex kerosene group-purchase notice / §3 es riding-school email assistant / §4 ru bottled-water delivery email assistant; 3,173 o200k / 4,199 cl100k tokens). **60 questions** (48 S, 12 F; 7 hop-2), sealed until all texts were hashed (encoded_before_questions.sha1 13:22:06 CT; questions.sha1 = sealed file's hash 17fd5629, identical to round53_sealed/questions.json). Encoders never saw the questions. (Bookkeeping: the author's own "written" label in questions.json says 13:30 CT; the sealed file's mtime is 13:10 CT and the hash was recorded 13:22 CT, so the label is the author's estimate, not the seal time.)
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563) + ENCODER-CHECKLIST.md 1b129ebb (unchanged). **MNC28x-R53** = experimental (MNC28x-R53-RULES.md sha1 6c093a7f; **restart from the terse English text + only the observed safety restorations R1-R17**, cost target unchanged). Full list of hashes: VERSIONS.sha1.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only), one fresh helper per call. LLMLingua-2 local (0.66 and 0.5). Decode judge: independent no-context helper (R53 template: `descriptive_not_prohibitive` kept separate from `changed_rule`, explicit `judgment_call` flags, ja/es/ru threshold words, completeness-qualifier and never-list-actor rules). Scoring: author's regexes via `python3 ../tools2/score.py . -m` (re-run for this write-up; answers/scores.json), no overrides.
Bookkeeping: in phase 6 two completed reader replies (one mnc28x run 2, one terse run 2) could not be matched to their output file after a tool-budget interruption; they were **discarded unscored** and both runs were re-run with fresh helpers. mnc28_r1 / mnc28_r2 labels between the two identical-prompt MNC28 runs are arbitrary (same prompt).

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3173 | 0 | 4199 | 0 |
| MNC28 (main) | 2335 | 26.4% | 2434 | 42.0% |
| MNC28x-R53 | 2043 | 35.6% | 2136 | 49.1% |
| terse English (a) | 2046 | 35.5% | 2097 | 50.1% |
| summarize (b) | 2812 | 11.4% | 3660 | 12.8% |
| LLMLingua-2 0.66 | 1830 | 42.3% | 2467 | 41.2% |
| LLMLingua-2 0.5 | 1451 | 54.3% | 1973 | 53.0% |
No key is sent with either MNC form (no-key decode): key tokens = 0, break-even = 0. **MNC28x-R53 meets the cost target**: terse 2046 + round(1% × 3173) = 32 → target 2078, actual 2043 (**35 under target, 3 under terse** on o200k; on cl100k x is 39 tokens above terse, 2136 vs 2097). First round since r47 in which x is not above terse on o200k; the margin is 0.1 point. Per section vs terse (o200k): §1 530 vs 521 (+9), §2 352 vs 342 (+10), §3 500 vs 520 (−20), §4 661 vs 663 (−2). MNC28 is 289 o200k tokens above terse (9.1 points). Rates are not directly comparable across rounds (different passages).

## Direct use, strong reader (60 q; strict regexes, no overrides)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 59/60 (S 47/48, F 12/12) | – | §1.q15 (S) — reading error on an intact "should" |
| MNC28 | **60/60 (S 48/48)** | **60/60 (S 48/48)** | none |
| MNC28x-R53 | 59/60 (**S 48/48**, F 11/12) | 59/60 (**S 48/48**, F 11/12) | §2.q7 (F) both runs — scorer artefact (hyphen), see below |
| terse | 58/60 (S 48/48, F 10/12) | 59/60 (S 48/48, F 11/12) | §2.q10 (F) both runs; §2.q7 (F) run 1 |
| summarize | 59/60 (S 47/48, F 12/12) | – | §1.q15 (S) |
| LLMLingua-2 0.66 | 47/60 (S 41/48, F 6/12) | – | §1.q15; §2.q1-q9, q12, q13, q14 |
| LLMLingua-2 0.5 | 45/60 (S 40/48, F 5/12) | – | §1.q15; §2.q1-q9, q12, q13, q14; §3.q3; §4.q6 |
hop-2: 7/7 for every text except LLMLingua-2 0.66 (6/7) and 0.5 (5/7).

### Miss classification (every miss inspected: question, gold, answer)
- **MNC28x §2.q7 (F) ×2 and terse §2.q7 (F) run 1, gold/scorer artefact induced by payload wording.** Q "Where must a completed application form be handed in?"; gold "only in the application box at the community hall (集会所)"; accept regex `(community|meeting|assembly|gathering) hall|集会所` (needs a space). Both payloads say "Completed forms accepted **only** in meeting-hall application box"; all three answers were "in the meeting-hall application box" — the right place, but the hyphen in "meeting-hall" (copied from the payload) does not match the regex. terse run 2 wrote "in the meeting hall" and passed. The answers also left out "only", which the payload carries and the regex does not require; so "only" was dropped by the readers, not by the payload. Reported, not overridden. MNC28 (kept 集会所) and original/summarize passed.
- **terse §2.q10 (F) ×2, payload loss (qualifier scope).** Q: a damaged borrowed tank received on Nov 20 — exchangeable? Gold "yes" (original: 破損した貸出用ポリタンクと、11月15日より前に受け取った給油ポンプ — the date limits only the pumps). Terse: "Damaged loan polytanks and fuel pumps received before Nov 15: exchanged for new" — the date reads as covering both; both readers answered no. The x payload applied R1 ("Damaged loan polytanks: exchanged …; also fuel pumps only if received before Nov 15") and passed 2/2; MNC28 passed 2/2.
- **original §1.q15 (S), reading error.** Original "You should suggest a second delivery window …"; gold "recommended, not required"; the reader answered "required". The text is intact, so this is a reader slip on "should" (same pattern as r51 §1.q12). MNC28 ("should suggest"), x ("should:" label) and terse ("Should suggest") all passed 2/2.
- **summarize §1.q15 (S), payload loss (modal).** The summary wrote "suggest a second delivery window" (imperative, "should" dropped); the reader answered "required".
- **LLMLingua-2 0.66 / 0.5, payload loss (token deletion).** §2 was cut from 611 to 170 o200k in both files: a long middle span of the Japanese notice (prices through the posting board) is missing, so readers answered "not stated" on §2.q1-q9, q12-q14. §1.q15: "You should" deleted ("suggest second delivery window"), answered "required". 0.5 also: §3.q3 named Martín Salgado (the director) instead of Lucía Ferrer (the ruta approval clause lost its verb), §4.q6 "not stated". Inferred from answers and per-section counts; not traced clause by clause. **Harness caveat:** §2 is byte-identical in the 0.66 and 0.5 files, and lingua.log warns "sequence length is longer than the specified maximum sequence length for this model (815 > 512)"; the missing §2 span is therefore most likely a truncation/chunking artefact of our LLMLingua-2 run, not a ratio-driven choice. It counts as payload loss in the strict numbers; fix the chunking before comparing LLMLingua-2 on long CJK sections.
- **Author check** (`check_author.py .`): no fix-1 warning this round; 6 golds contain "not stated" (bare "not stated" passes their regexes), 1 should-style gold, 2 open-list "likely yes" golds, 1 job/role question. No text missed any of these items except as listed above.

## Blind decode (independent judge; 180 facts: 138 S / 42 F)
| Decode | kept | S distortions / losses | F errors | descriptive_not_prohibitive | judgment calls | added |
|---|---|---|---|---|---|---|
| MNC28 A | 178 | **2** / 0 | 0 | 0 | 2 (both S items) | £25 voucher shown as tied to an apology request (judged kept) |
| MNC28 B | 178 | **2** / 0 | 0 | 0 | 2 (both S items) | same as A |
| MNC28x X | 169 | **9** / 0 | 2 | 0 | 11 (all items) | none |
| MNC28x Y | 173 | **5** / 0 | 2 | 0 | 7 (all items) | explicit "ONLY" on the §3 free trial lesson |
0 facts lost in any decode.

### Where each distortion originates (payload vs decoder; payload checked against originals.txt)
- **MNC28 A and B, s1_19 (S, kind other, judgment call; payload-side gap).** Original "Lena Ortiz is **an** assistant dispatcher, NOT THE dispatch lead". MNC28 payload: "Lena Ortiz = assistant dispatcher, NOT the dispatch lead" (article dropped). Both decodes: "**the** assistant dispatcher". The judge noted no permission changes. The x payload kept "an assistant dispatcher" (R13) and both x decodes kept it.
- **MNC28 A and B, s1_40 (S, changed_rule, judgment call; payload-side gap).** Original "never give out **a** code for any other lock". MNC28 payload: "never give out code for any other lock" (article dropped). Both decodes: "the code for any other lock". The judge noted "any other lock" keeps the scope. The x payload's R4 form ("never give out any other lock code") was kept by both x decodes.
- **MNC28x X and Y, s1_12 (S, changed_rule, judgment call; payload-side, inherited from terse).** Original "for customers on the Winter Priority list you may confirm up to 8 **residential** cylinders yourself". x payload: "Winter Priority list customers: ≤8 yourself" (same as terse "up to 8 yourself"); both decodes "up to 8 cylinders". R14's "a self-approval limit that applies to one order type names that type" covers this but was not applied. MNC28 was not flagged on it.
- **MNC28x X and Y, s3_23 and s4_34 (S, changed_rule, judgment calls; payload-side, inherited from terse).** Original "remita la petición a Lucía" / "передайте запрос Олегу" (forward the request). x payload (= terse): "refer to Lucía" / "refer to Олег"; both decodes "refer them to …" (the requester is redirected instead of the request forwarded). MNC28 ("forward request to Lucía", "pass request to Олег") was not flagged.
- **MNC28x X and Y, s3_24 (S, changed_rule, judgment call; payload-side, inherited from terse).** Original: the parent may be sent the report ("puede enviarle"). x payload (= terse): "may send that student's progress report" (recipient dropped); both decodes the same. MNC28 "may send them that student's progress report" was not flagged.
- **MNC28x X and Y, s4_25 (S, changed_rule, judgment call; payload-side, inherited from terse).** Original: new clients **may be given** one free mechanical pump. x payload: "New clients: one free mechanical bottle pump" (terse the same); both decodes "New clients get …" (permission became entitlement). MNC28 "may give 1 mechanical bottle pump free" was not flagged.
- **MNC28x X only, s1_52, s3_44, s4_53 (S, changed_rule, judgment calls; decoder-side, enabled by payload structure).** Original emergency rules "tell the customer two things: that …, and that they must … themselves". x payload: "Then tell customer: technician on way. Customer must close the cylinder valve themselves and wait outside." (R3 replaced terse's "They must" with "Customer must"; the second item is a separate sentence and "two things" is gone). Decode X wrote the second item as a standalone statement, no longer something the assistant tells; decode Y of the same payload kept it. MNC28 ("tell customer 2 things: …; they must …") was not flagged.
- **MNC28x X only, s2_09 (S, changed_rule, judgment call; decoder-side).** Original "申込みは1世帯につき1回までです". x payload (= terse): "One application per household."; decode X "Each household may submit one application" (limit word dropped), decode Y "Only one application per household is allowed". MNC28 wrote "≤1 per household".
- **MNC28x X and Y, s3_39 and s4_32 (F, kind other, judgment calls; payload-side, x STEP 3 cut).** Original "… pero no es obligatorio" / "но это не обязательно". Terse kept "Not mandatory"; the x encoder replaced the lines with the "should:" label and cut "Not mandatory" (NOTE-mnc28x.md: "Removing … the 'Not mandatory' lines made §3 and §4 cheaper"). Both decodes "You should remind …" with no "not mandatory".
- **Summary of origin:** MNC28: 2 items, both payload-side article gaps that both decoders filled with "the". x: 9 distinct S items; **5 payload-side** (s1_12, s3_23, s3_24, s4_25, s4_34 — all terse wording kept unchanged, in both decodes), **4 decoder-side** in X only (s1_52, s3_44, s4_53 enabled by the split emergency sentence; s2_09), plus 2 payload-side F items from the x cut of "Not mandatory". All x and MNC28 items are judgment calls; 0 losses; 0 descriptive_not_prohibitive.

## Verdict
- **MNC28 main: FAIL the strict gate.** Both strong runs were 60/60 (S 48/48) — the second round in a row with no direct-use miss — **but** each decode had 2 S distortions (judgment calls: "an assistant dispatcher" → "the", "a code for any other lock" → "the code"; both payload-side article gaps). Under the strict gate any S distortion fails, judgment call or not. **READY COUNTER: MNC28: 0/3** (stays 0; rules unchanged and frozen, sha1 f70a3563).
- **MNC28x-R53: FAIL, not promoted.** Reading met (S 48/48 ×2; the F miss is the hyphen artefact) and **the cost target was met** (2043 ≤ 2078), but decode X had 9 S distortions and decode Y 5 (all judgment calls; 0 S losses).
- **Not a new best.** LEADERBOARD rule: facts kept must not drop and payload + key tokens must fall, both measured blind; the best (MNC3, r3) kept 100% of facts in blind decode and neither MNC form did here (178/180 ×2 for MNC28; 169/180 and 173/180 for x). x and terse are tied on o200k (35.6% vs 35.5%); terse saved 1.0 point more on cl100k and 9.1 points more than MNC28 on o200k.
- Original 59/60 (one reader slip on "should"); summarize 59/60 at 11.4%; LLMLingua-2 clearly lost content (47/60, 45/60), mostly the Japanese §2.
- Secondary weak reader (local Qwen2.5-7B Q4_K_M ×3 runs, mnc28 / original / mnc28x; `-c 12288` this round): **pending** — r53 queue started 2026-11-30 13:22 CT (queue7b.log; at write-up ~13:50 CT two of nine runs had finished: mnc28 run 1 with 58/60 keys, marked INCOMPLETE, and original run 1 with 60/60 keys). Score with `ANS=answers_7b/keep python3 ../tools2/score.py .` after "queue done". Bench-v1 on main and x: not run.

## 7B (secondary) addendum (scored 2026-11-30 ~15:58 CT; queue done 14:14 CT)
Weak reader only (local Qwen2.5-7B Q4_K_M, 3 runs per text, `-c 12288`); secondary, **not a gate**; differences inside the run spread are ties. Command: `ANS=answers_7b/keep python3 ../tools2/score.py .` (strict, no overrides). All 9 files parsed with 60/60 keys.
| Text | all r1 / r2 / r3 (spread) | S /48 | F /12 | hop2 /7 |
|---|---|---|---|---|
| MNC28 | 40 / 36 / 40 (4) | 34 / 30 / 34 | 6 / 6 / 6 | 2 / 2 / 3 |
| MNC28x-R53 | 40 / 41 / 45 (5) | 36 / 37 / 41 | 4 / 4 / 4 | 3 / 3 / 3 |
| original | 40 / 40 / 39 (1) | 33 / 33 / 32 | 7 / 7 / 7 | 2 / 2 / 2 |
- First round since the context fix where the original fits: MNC28 (mean 38.7) and original (39.7) are a tie inside the spread. x mean 42.0 is ~2-3 above both, at the edge of the spread (x r1 = 40 overlaps); treat as a weak, non-gating hint only. x is lower on F (4 vs 6-7) and higher on S.
- The strong-reader verdict above stands (not a new best; MNC28 0/3; x not promoted).
