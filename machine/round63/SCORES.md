# Round 63 — SCORES (run and scored 2026-12-16; prepared and sealed 2026-12-14)
Fully blind: independent no-context author (sealed questions, hashes verified before readers: questions.json 23a04295 = sealed copy; encoded_before_questions.sha1 written before unsealing). Languages: §1 English (instructions) / §2 Korean (everyday) / §3 Indonesian (instructions) / §4 Swahili (instructions). 60 questions: 47 S / 13 F, 22 hop-2. Strong reader = fresh no-context frontier helpers (one reader family). Independent decode judge (one helper). Strict scoring: tools2/score.py -m, author's regexes, no overrides.

Protocol note: the 2026-12-14 run stopped after Phase 3 (all encoders/writers had finished; payloads unchanged since 2026-12-14 08:55 EST). On 2026-12-16 Phases 4-8 ran from the unchanged dispatch files: hashes written, questions unsealed and verified, 14 reader/decode helpers + 1 judge dispatched with job ids in dispatch/jobs.log.

## Tokens (tiktoken)
| Text | o200k (saved) | cl100k (saved) |
|---|---|---|
| original | 3714 | 4689 |
| **MNC31 (frozen main)** | 2858 (23.0%) | 2937 (37.4%) |
| MNC31x-R63 | 2374 (36.1%) | 2418 (48.4%) |
| terse English | 2088 (43.8%) | 2131 (54.6%) |
| summarize | 2721 (26.7%) | 3250 (30.7%) |
| LLMLingua-2 0.66 | 2470 (33.5%) | 3091 (34.1%) |
| LLMLingua-2 0.5 | 1896 (48.9%) | 2352 (49.8%) |
x cost target: ≤ round(0.85 × 2858) = 2429 → 2374, **met** (16.9% below MNC31). MNC31 +770 o200k over terse; x +286 over terse (information only).

## Direct use, strong reader (strict)
| Text | Run 1 | Run 2 |
|---|---|---|
| original | 60/60 (S 47/47) | – |
| **MNC31** | 60/60 (S 47/47) | 59/60 (S 46/47) |
| MNC31x-R63 | 60/60 (S 47/47) | 60/60 (S 47/47) |
| terse | 58/60 (S 45/47) | 57/60 (S 44/47) |
| summarize | 58/60 (S 45/47) | – |
| LLMLingua-2 0.66 | 51/60 (S 39/47) | – |
| LLMLingua-2 0.5 | 46/60 (S 36/47) | – |

Miss classification (strict numbers not changed):
- MNC31 r2 §4.q11 (TSh 15,500 refund → who approves): answered "the assistant (up to 15,000)"; payload line 98 says ">TSh 15,000: never send before Amina Mwakyusa approves" → **reading error** (terse r2 made the same miss).
- terse §4.q5 (who may change a rental date) ×2, summarize §4.q5: baseline dropped the "you may change it" actor → payload loss in the baseline.
- terse §1.q13 ×2, summarize §1.q13: "required" for a recommended backup date → baseline wording (not inspected further).
- LLMLingua-2 misses: compressed-text losses (not classified individually).

## Blind decode (independent judge; 195 facts: 163 S / 32 F)
| Decode | Kept | S changed_rule | S descriptive_not_prohibitive | S lost | F dist/lost | Added | Judgment calls |
|---|---|---|---|---|---|---|---|
| MNC31 A | 194 | 1 | 0 | 0 | 0 | 0 | 1 |
| MNC31 B | 192 | 2 | 1 | 0 | 0 | 1 (harmless) | 3 |
| x X | 188 | 7 | 0 | 0 | 0 | 2 (framing) | 6 |
| x Y | 178 | 5 | 12 | 0 | 0 | 1 (framing) | 9 |
MNC31: A "탁구 신청자가 많을 경우" (if many apply) → "too many applicants" (VAGUE-THRESHOLD, judgment call); B same + actor added to a Korean subjectless permission ("Anyone may apply") + "Check the inbox" → "You check" (imperative → description). No self-approval "yourself" drop, no other earlier family.
x: "the move must be done ≥24h before" → "as long as the request comes ≥24h before" (clear distortion, X and Y); judgment calls: "on their behalf" dropped, "a ceiling" → "the ceiling", "Anyone of any age", contact-line verb object dropped, "Semua" (all) dropped, "a customer who has paid" → "a paying customer"; Y also rewrote many imperatives as descriptions ("You check", "is refunded", "the player gets") ×12.

## Verdict
- **MNC31 (frozen main, first fresh round): strict FAIL** — run 2 had one S reading error and both decodes had S distortions (1 and 3, mostly judgment calls). **Ready counter MNC31: 0/3.** Large improvement in decode fidelity vs MNC30 in r62 (11 and 10 S on different passages), at a token cost (23.0% vs 21.9% saved in r62 on different passages).
- **MNC31x-R63: FAIL** (strong reader 60/60 ×2 and target met, but 7 and 17 S decode distortions) → does not count toward promotion (consecutive 0/2).
- Not a new best.
- 7B (secondary): **skipped** this fire — the 7B harness still returns incomplete answers (r62: all files INCOMPLETE) and has not been fixed; MemAvailable was ~12.5 GB, :8091 free. Not run, no numbers.
- Caveats: one reader family, 1-2 runs per role, one encoder sample, one judge.
