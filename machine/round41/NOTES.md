# Round 41 notes (2026-11-28)
## What happened
- MNC28 main (frozen): clean blind pass once the flawed §1.q6 (every text incl. the original missed it; gold ignored a general "Dana approves anything you can't decide" rule) is voided. Decode 0 S errors ×2. Counter MNC28 3/3.
- MNC28x-R41: cost cuts worked a bit (33.4% → 36.5%) but terse still saved 43.5%. Two failures: (1) "never give advice on dismantling" encoded so the decode narrowed it to "never advise the customer to dismantle"; (2) the one-item qualifier "plant pots placed on/after Nov 20" was placed after a three-item list, so readers applied it to all three (terse made the same error; MNC28 did not).
## Next-round fix list
1. **x:** rule 3 must be enforced: a one-item qualifier goes BEFORE its item on its own line, never trailing a list. Prohibitions keep their object noun ("never give advice on X", not "never advise X").
2. **x savings:** the gap to terse is mostly MNC28-style headers ("Who:" line, section labels). Try writing x as the terse writer's output verbatim-style plus only rails 1-8, and measure each rail's token cost separately.
3. Main: keep MNC28 frozen (counter 3/3). 
4. Author template: forbid a general "X approves anything you can't decide" rule when a question's gold is "approver not stated" (r41 §1.q6 flaw); reject regexes must not fire on shown working (r41 §2.q7).
5. Round 42 fully blind (rotate e.g. en / ko / pt / tr), 55-60 q.
6. Score r41 7B (answers_7b/keep) when the queue finishes; bench-v1 on main and x still pending.
