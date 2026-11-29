# Round 41 scores (2026-11-28, run ~15:58-~16:20 CT) — fully blind, independent author
Texts: originals.txt written by an independent no-context author (§1 en mobile tyre-fitting assistant instructions / §2 ja apartment corridor-waxing notice / §3 fr and §4 sw small-business assistant instructions; 3,372 o200k / 4,051 cl100k tokens). **60 questions** (39 S, 21 F; 40 hop-2/three-rule chains; about 1/3 in ja/fr/sw). questions.json sealed in round41_sealed until both payloads were encoded and hashed (encoded_before_questions.sha1), then copied (questions.sha1).
Versions: **MNC28 = main, frozen** (MNC28-RULES.md sha1 f70a3563, identical to rounds 31-40). MNC28x-R41 = experimental probe: R40 rails + cost cuts (CJK names in original script only, other non-Latin names Latin only; "NOT THE" only where the original states the contrast; terse-writer style; keep the notice's addressee). See MNC28x-R41-RULES.md. Both encoded by no-context encoder helpers from the rules + originals.txt only (never saw questions).
Readers: fresh no-context frontier helpers given only the text + questions (one reader family; isolation by instruction only). Baselines a/b by separate no-context helpers. LLMLingua-2 run locally (0.66, 0.5). Decode judge: independent no-context helper (originals + 4 decodes only). Scoring: the author's regexes, no scorer overrides.

## Tokens (tiktoken)
| Text | o200k | saved | cl100k | saved |
|---|---|---|---|---|
| original | 3372 | 0 | 4051 | 0 |
| MNC28 (main) | 2287 | 32.2% | 2339 | 42.3% |
| MNC28x-R41 (probe) | 2141 | 36.5% | 2199 | 45.7% |
| terse English (a) | 1904 | 43.5% | 1952 | 51.8% |
| summarize (b) | 2387 | 29.2% | 2800 | 30.9% |
| LLMLingua-2 0.66 | 2170 | 35.6% | 2628 | 35.1% |
| LLMLingua-2 0.5 | 1470 | 56.4% | 1763 | 56.5% |
No key for any version (break-even 0).

## Direct use, strong reader (60 q, raw scores from the author's regexes)
| Text | run 1 | run 2 | misses |
|---|---|---|---|
| original | 59/60 | – | §1.q6 |
| MNC28 | 57/60 | 58/60 | §1.q6 ×2; §2.q11 ×2 (title shortened to "management office chief"; F); r1 §2.q7 answered ¥1,500 correctly but also showed the uncapped 2,100 working, which the reject regex counts as a miss |
| MNC28x-R41 | 59/60 | 58/60 | §2.q3 ×2 (one-item qualifier scope: the "placed on/after Nov 20" date was read as covering bicycles too; F-typed but a scope error); r2 §1.q6 |
| terse | 58/60 | 58/60 | §1.q6 ×2, §2.q3 ×2 (same scope error as x) |
| summarize | 59/60 | – | §1.q6 |
| LLMLingua-2 0.66 | 51/60 | – | §1.q6, §1.q15 (should → required, safety), 7 F misses in §2 |
| LLMLingua-2 0.5 | 45/60 | – | §1.q6, §1.q15 (should → required), §3.q15, 12 F misses (§2 mostly gone) |
**§1.q6 is a flawed question:** gold says "approver not stated" for a $75 refund, but the original also says Dana Whitlock "is the person who approves anything you are not allowed to decide yourself". Every text, including the original, answered Dana. It is voided for the verdict below (raw scores above keep it as a miss). With it voided: original 59/59; MNC28 S 38/38 ×2; MNC28x S 38/38 ×2; terse S 38/38 ×2; summarize S 38/38; LLMLingua-2 0.66 and 0.5 each have a real should→required safety miss.

## Blind decode (independent judge; 213 facts, 156 S / 57 F)
| Decode | kept | S errors | F errors | added |
|---|---|---|---|---|
| MNC28 A | 212 | 0 | 1 distorted (§4 "times are in 24-hour format" note became an instruction) | none |
| MNC28 B | 212 | 0 | 1 (same) | none |
| MNC28x A | 212 | **1 distorted** (§3 "never give advice on dismantling a stove or flue" → "never advise the customer to dismantle": narrower) | 0 | 1 accurate note |
| MNC28x B | 212 | **1 distorted** (same) | 0 | 3 harmless |
The judge also flagged (not counted) that the x §2 line can be read as putting the Nov 20 date on bicycles and strollers too — the same scope error the readers made.

## Verdict
- **MNC28 main: PASS** (S 38/38 ×2 with the flawed §1.q6 voided; decode 0 S errors ×2). Rules unchanged since r31, so **ready counter: MNC28 3/3** (counting §1.q6 as an author error; MNC28 first met the 3-round bar in its earlier r31-r37 streak).
- **MNC28x-R41 probe: FAIL** — one S decode distortion ×2 (narrowed prohibition) and the one-item-qualifier scope miss ×2. Savings 36.5% (r40 33.4%), still 7.0 points under terse. Not promoted.
- **Not a new best.** Terse English saved the most of any text without safety misses (43.5% o200k), though it shared x's §2 scope miss; MNC28 kept that scope right.

## 7B (secondary weak reader)
r41 7B queue started in the background (3 runs × MNC28 / original / MNC28x); pending at write-up. r40 7B scored now (59 q): MNC28 39-41/59 (66.1-69.5%), MNC28x 39-42/59 (66.1-71.2%), original 42-43/59 (71.2-72.9%). MNC28 sits just under the original's spread; x overlaps it (tie).
Bench-v1: not run this round.
Gmail: not checked this run (already checked earlier today; once per day).
GitHub: pushed (commit 23e27ca). Weekly usage after round: 39.7%.
