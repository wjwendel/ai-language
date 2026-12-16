# Round 64 — SCORES (prepared, run and scored 2026-12-16; Phases 1-7 05:06-05:54 EST, Phase 8 ~11:00 EST)
Fully blind: independent no-context author (one retry; sealed questions, hashes verified before readers: questions.json = sealed copy; encoded_before_questions.sha1 written 05:49 EST before unsealing, re-verified at Phase 8: all OK). Languages: §1 English (instructions) / §2 Chinese (简体中文, everyday notice) / §3 Dutch (instructions) / §4 Greek (instructions). 60 questions: 42 S / 18 F, 21 hop-2. Strong reader = fresh no-context frontier helpers (one reader family). Independent decode judge (one helper). Strict scoring: tools2/score.py -m, author's regexes, no overrides.

## Tokens (tiktoken)
| Text | o200k (saved) | cl100k (saved) |
|---|---|---|
| original | 3478 | 5798 |
| **MNC31 (frozen main)** | 2848 (18.1%) | 3031 (47.7%) |
| MNC31x-R64 | 2349 (32.5%) | 2497 (56.9%) |
| terse English | 1927 (44.6%) | 2004 (65.4%) |
| summarize | 3123 (10.2%) | 4988 (14.0%) |
| LLMLingua-2 0.66 | 2326 (33.1%) | 3901 (32.7%) |
| LLMLingua-2 0.5 | 1786 (48.6%) | 2965 (48.9%) |
x cost target: ≤ round(0.85 × 2848) = 2421 → 2349, **met** (72 under; 17.5% below MNC31). MNC31 +921 o200k over terse; x +422 over terse (information only). The large cl100k savings come mostly from the Greek and Chinese originals being expensive on cl100k.

## Direct use, strong reader (strict)
| Text | Run 1 | Run 2 |
|---|---|---|
| original | 60/60 (S 42/42) | – |
| **MNC31** | 59/60 (S 41/42) | 60/60 (S 42/42) |
| MNC31x-R64 | 60/60 (S 42/42) | 59/60 (S 42/42; F 17/18) |
| terse | 57/60 (S 40/42) | 57/60 (S 40/42) |
| summarize | 57/60 (S 40/42) | – |
| LLMLingua-2 0.66 | 51/60 (S 37/42) | – |
| LLMLingua-2 0.5 | 44/60 (S 33/42) | – |

Miss classification (strict numbers not changed):
- **MNC31 r1 §4.q3** (S, hop-2; 5 seats on the 08:00 route + 5 on the 17:00 route → must the assistant ask Κατερίνα Λιάπη?): answered "yes — together it is 10 seats on the same route, which is more than 8". Payload lines 109-110: "≤8 seats on the same route: you may book them on your own." / "Ask Κατερίνα Λιάπη for >8 seats on the same route." The per-route scope is explicit → **reading error** (the reader summed two routes). MNC31 r2, both x runs, original and every baseline answered "no".
- **MNC31x r2 §2.q9** (F; is the ID-card number required or optional?): answered "Neither — the form must not include an ID number". Original 身份证号不用填写 = "the ID number does not need to be filled in"; x payload line 23 wrote "Form must include householder name, unit number, phone; no ID number." — the bare "no ID number" after "must include" reads as a prohibition. → **payload loss (encoder wording made the optional item ambiguous)**, not a pure reading error: x decode Y made the same change ("Do not include an ID number", judge changed_rule) and summarize (不填身份证号) produced the same wrong answer; x r1 read it correctly. MNC31 kept "ID number not required" and both MNC31 runs and both MNC31 decodes got it right.
- terse §1.q9 ×2, summarize §1.q9 (who may move a visit the first time): baselines dropped the "you may move it" actor → payload loss in the baseline.
- terse §1.q13 ×2, summarize §1.q13 ("required" for a recommended backup date): terse wrote "Repair confirmation: suggest backup date" (recommendation lost) → baseline payload loss.
- terse §2.q6 ×2 (1-year-old extinguisher eligible?): terse "household extinguishers and fire blankets ≥5 yrs" lets the 5-year qualifier cover both → baseline coordination-scope loss.
- summarize §2.q9: "不填身份证号" read as a prohibition → baseline wording.
- LLMLingua-2 misses: compressed-text losses (not classified individually).
- No gold/scorer artefact found in this round.

## Blind decode (independent judge; 210 facts: 169 S / 41 F)
| Decode | Kept | S changed_rule | S descriptive_not_prohibitive | S other | S lost | F dist/lost | Added | Judgment calls |
|---|---|---|---|---|---|---|---|---|
| MNC31 A | 207 | 2 | 1 | 0 | 0 | 0 | 0 | 2 |
| MNC31 B | 206 | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| x X | 206 | 2 | 1 | 1 | 0 | 0 | 0 | 3 |
| x Y | 205 | 4 | 0 | 1 | 0 | 0 | 0 | 4 |
S distortions: MNC31 A 3, B 4; x X 4, Y 5. 0 losses, 0 invented content in any decode.
- MNC31 A: "a roof safety certificate" → "the roof safety certificate" (ARTICLE, judgment call; payload line 6 had no article: "Roof safety certificate: only THE lead rigger may sign it"); 出厂满5年 qualifier on blankets decoded so it can cover extinguishers too (COORDINATION SCOPE, judgment call; payload kept them split); 须全额付清 "must be paid in full" → "pays the rest, in full" (OBLIGATION → description; payload line 46 said "it must be paid in full on collection").
- MNC31 B: two subjectless Chinese permissions (可以交到 / 可以一并交回) → "you may hand them in" (PASSIVE-ACTOR, judgment calls; payload lines 56-57 carried the item-17 "no actor named" tags); Greek οι ίδιοι οι κάτοχοι → "must be collected by their holders" ("themselves" dropped; payload line 123 kept "themselves"); 须全额付清 → description.
- x X: "inbox is not checked on Sundays" → "Never check it on Sundays" (other, judgment call; payload line 2 "Sun never"); Γιώργος's "may never sign a group contract or anything else as bookings manager" split into an outright group-contract ban (judgment call; payload line 52 already split it); Όποιος (anyone) → "A customer who" (ANY-ELIGIBILITY, judgment call; payload line 60 "Day-trip no-show" dropped "anyone"); 须全额付清 → description (payload line 23 had "must pay in full at pickup").
- x Y: same Sunday, Γιώργος and "anyone" items as X; 身份证号不用填写 → "Do not include an ID number" (optional → prohibition, not a judgment call; payload "no ID number"); "wordt alleen verlengd als" (is extended only if) → "may be extended only if" (PERMISSION, judgment call; payload kept the passive). Y is the only decode that kept the must-pay-in-full obligation.
- Recurring: 须全额付清 obligation → description in A, B and X (3 of 4 decodes, both forms; decoder-side, every payload stated "must").
- Origin (my reading, not the judge's): MNC31's 7 S distortions are decoder-side except the article (payload dropped "a"). In x, 7 of 9 trace to payload wording ("Sun never" ×2, the pre-split Γιώργος line ×2, "anyone" dropped ×2, "no ID number" ×1); the other 2 (须全额付清 in X, "may be extended" in Y) are decoder-side.
- TIMING-DUTY OBJECT (judge check, new in r64): no decode moved a deadline to another noun.

## Verdict
- **MNC31 (frozen main): strict FAIL** — r1 had one S reading error (§4.q3) and both decodes had S distortions (3 and 4; mostly judgment calls plus a recurring obligation → description). **Ready counter MNC31 stays 0/3** (not restarted, no promotion).
- **MNC31x-R64: strict FAIL on decodes** — strong reader S 42/42 in both runs (r2 one F payload-loss miss), size target met (17.5% below MNC31), but 4 and 5 S decode distortions → does not count toward promotion (**0/2**). Decodes improved vs r63 (7 and 17 S → 4 and 5 S, on different passages).
- Not a new best; the current best on the leaderboard is unchanged.
- 7B (secondary): **skipped** — the 7B harness (tools2/run7b.py per-section fix) is still not fixed; queue7b.sh aborts without HARNESS_FIXED=1. Not run, no numbers.
- Caveats: one reader family, 1-2 runs per role, one encoder sample per form, one judge.
