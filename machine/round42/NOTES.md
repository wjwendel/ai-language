# Round 42 notes (2026-11-28)
## What happened
- MNC28 main (frozen): clean blind pass (60/60 ×2, decode 181/181 ×2). Counter MNC28: 4 consecutive.
- MNC28x-R42: the R41 failure fixes held (one-item qualifier on its own line, prohibitions keep their object noun: 0 S errors, no scope miss), but the x encoder produced 2,595 o200k tokens vs main 2,527 and terse 2,046. "Write like the terse writer, then add rails" did not translate into terse-like length: the encoder still added splits, "approver not stated" notes and per-rule lines (§1 +43 tokens vs main, +164 vs terse; §4 +164 vs terse).
- Question set at ceiling again for every faithful text (original, MNC28, x, terse, summarize all 100%).
## Next-round fix list
1. **x, new method:** have the x encoder START from the terse baseline text (a_terse.txt produced by the separate writer) plus originals.txt, and apply only the minimal rail edits needed (definiteness, one-item qualifier, should/must, approver-not-stated only where a limit has no approver). Measure each edit's token cost. Target: ≤ terse + 3%.
2. Questions are at ceiling: author must make the set harder (more three-rule chains, distractors that terse writers tend to merge) or the round cannot separate forms; consider scoring on a weaker reader tier too.
3. Main: keep MNC28 frozen (counter 4).
4. Round 43 fully blind (rotate e.g. en / zh / de / id), 55-60 q.
5. Score r42 7B (answers_7b/keep) next run; make the 7B scorer tolerate malformed JSON and count parse failures separately (r41 MNC28 runs were all malformed).
6. Bench-v1 on main and x still pending.
