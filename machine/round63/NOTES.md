# Round 63 — NOTES (2026-12-16)
What happened: the round was prepared and sealed on 2026-12-14; that run died after Phase 3 (usage stop line). This fire (new usage week) hashed, unsealed, ran 10 reader + 4 decode helpers and the judge, and scored. Seal intact.

MNC31 on its first fresh round: items 16-17 worked — no dropped "yourself" (r62's main family, 6+ per decode) and only one impersonal-actor addition (B). R30 EXCLUSIVITY and R31 STANDALONE-DUTY SCOPE held. Remaining: vague trigger "if many apply" → "too many" (both decodes, judgment call), imperative → description (B, 1). Ready counter MNC31 0/3 (strict fail: also one S reading error in run 2 on an explicit ">15,000" line).
x R63: met the cost target (2374 ≤ 2429, 16.9% below MNC31) with 60/60 ×2, but its compressed imperative lines were decoded as descriptions (R55 not enough: Y 12 descriptive), and a timing duty attached to the wrong noun ("move must be done ≥24h before" → request ≥24h before). R52/R54 not flagged; R53 vague trigger kept in x. Does not count (0/2).
Author: no §2 "who … not stated" artefact; every form incl. original answered the (ll)/(nn)/(oo)/(pp)/(qq)/(rr) questions correctly in the strong runs except the misses listed in SCORES.md.

## Round 64 fix list
1. Keep MNC31 frozen (byte-identical), counter 0/3. Encoder dispatch note (not a rule change): keep vague quantity words verbatim ("if many apply" → "if many apply", never "too many"); write each imperative as an imperative verb line.
2. x R64: every imperative line starts with the bare verb (no "should:"/label shorthand that reads as description); timing duties stay on the action noun ("each change must be made ≥2 days before …"); keep "on their behalf", "all", and indefinite articles on unique-but-unspecified objects; keep the cost target round(0.85 × MNC31).
3. Judge: keep r63 checks; add TIMING-DUTY OBJECT (which noun the deadline binds to).
4. Languages rotate (r63 en/ko/id/sw): CJK slot zh next, plus two not used in r55-r63.
5. 7B: fix the harness (per-section prompts) before running it again; only if :8091 is free and MemAvailable ≥ 6144 MB.
