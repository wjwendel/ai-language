# Round 48 scores (2026-11-29, run ~06:50-~07:45 CT) — fully blind, independent author
Texts: originals.txt by an independent no-context author (§1 en alpaca-trek farm assistant instructions / §2 ko apartment-complex food-waste RFID card replacement notice / §3 es recording-studio assistant instructions / §4 tr generator-rental assistant instructions; 3,576 o200k / 4,468 cl100k tokens). **60 questions** (44 S, 16 F; 27 hop-2). Kept the boundary block (inclusive/exclusive thresholds tested at exactly N) and added two new tests: OR-alternative qualifiers (a qualifier limits only the first of two "or" alternatives) and actor-on-condition / who-asks permissions. Questions sealed in round48_sealed until both payloads and all baselines were encoded and hashed (encoded_before_questions.sha1), then copied (questions.sha1, same sha1 2c5bd156).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563); encoder got an application checklist (thresholds, OR-alternative split, condition actors, modality words), not a rule change. **MNC28x-R48** = experimental, rules changed from R46/R47 (sha1 43953fdd): STEP A OR-alternative split, STEP B restore condition actors, recommended rules written with a "should:" label. Encoders never saw the questions.
Readers: fresh no-context frontier helpers given only text + questions (one reader family; isolation by instruction only). LLMLingua-2 local (both rates ran). Decode judge: independent no-context helper with the strict threshold/actor rule. Scoring: author's regexes, no overrides.

## Tokens (tiktoken; tokens.json)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3576 | 0 | 4468 | 0 |
| MNC28 (main) | 2517 | 29.6% | 2557 | 42.8% |
| MNC28x-R48 | 2007 | 43.9% | 2054 | 54.0% |
| terse English (a) | 1977 | 44.7% | 2027 | 54.6% |
| summarize (b) | 2412 | 32.6% | 2882 | 35.5% |
| LLMLingua-2 0.66 | 2355 | 34.1% | 2958 | 33.8% |
| LLMLingua-2 0.5 | 1805 | 49.5% | 2234 | 50.0% |
MNC28x-R48 is 30 o200k tokens above the terse text it started from (target ≤ terse + 36 met).

## Direct use, strong reader (60 q)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 56/60 (S 40/44) | – | §1.q8, §3.q10, §4.q11, §4.q13: all answered "not stated" with the right reasoning ("the rule only covers guests/the client/customers"; "only delivery-time changes"); gold is "no" → scored as misses (no overrides) |
| MNC28 | 59/60 (S 43/44) | 59/60 (S 43/44) | §1.q8 ×2 (S: partner hotel asks for a voucher → "yes"; payload wrote "gift voucher requested: may issue ≤$80", dropping the original's "if **a guest** asks") |
| MNC28x-R48 | 57/60 (S 41/44) | 57/60 (S 41/44) | §1.q8, §3.q10, §4.q11 ×2 (S: who-asks actor dropped — "Gift vouchers yourself ≤$80", "Extra master copies: send yourself", "Maintenance records: send yourself on request"; inherited from the terse text) |
| terse | 55/60 (S 39/44) | 56/60 (S 40/44) | same three actor questions ×2; §3.q13 ×2 ("Remind bands to arrive 15 min early" read as required); r1 §4.q13 ("not stated") |
| summarize | 56/60 (S 40/44) | – | the three actor questions; §3.q13 |
| LLMLingua-2 0.66 | 56/60 (S 42/44) | – | §2.q11 (OR-alternative), §3.q8, §3.q9, §4.q7 |
| LLMLingua-2 0.5 | 48/60 (S 40/44) | – | 12 misses incl. §1.q3 (invented approver), §3.q8, §3.q13, six §2 facts "not stated" |
- **"should:" label worked:** §3.q13 (recommended, not required) was right 2/2 for MNC28x-R48 and MNC28 (both use a "should" label/line) and wrong 2/2 for terse ("Remind bands…"), and wrong for the summary.
- **OR-alternative (§2.q11 and related): all faithful texts correct**, including both payloads.
- **Who-asks actor:** the only texts that kept all three request actors were the original and LLMLingua (which kept the words verbatim); MNC28 kept 2 of 3, x/terse/summary 0 of 3.

## Blind decode (independent judge; 212 facts, 165 S / 47 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 212 | 0 | 0 | 0 |
| MNC28 B | 212 | 0 | 0 | 0 |
| MNC28x A | 209 | **3** (open "such as"/"gibi" lists closed: §1 emergency triggers, §4 company-cancel causes, §4 critical customers) | 0 | 3 harmless "approver not named" notes |
| MNC28x B | 209 | **3** (same) | 0 | same 3 |
- Judge caveat: the judge did not list the dropped who-asks actors (MNC28 §1 voucher; x §1/§3/§4) as distortions, although the payloads plainly lack them and the readers failed on them. Recorded here as encoder-level actor losses; judge numbers are reported as given (no override).

## Verdict
- **MNC28 main: FAIL strict gate** — instruction-safety miss §1.q8 ×2 (payload dropped "a guest asks" from the voucher permission). Decode 212/212 ×2. **Ready counter stays MNC28: 0.** Rules unchanged (frozen).
- **MNC28x-R48: FAIL** — reading S 41/44 ×2 (three who-asks actors dropped) and decode 3 S distortions ×2 (open lists closed). Not promoted. Savings 43.9% o200k vs terse 44.7% (−0.8) and MNC28 29.6%.
- Not a new best. Terse English saves the most of the faithful texts but has the same actor losses plus the should/must slip.
- Secondary weak reader (local Qwen-7B ×3): r48 queue chained to start after the r47 queue (r47: 5/9 runs done at 07:40 CT); pending. Bench-v1 on main and x: still pending.
