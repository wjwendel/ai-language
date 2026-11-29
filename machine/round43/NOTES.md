# Round 43 notes (2026-11-28)
## What happened
- MNC28 main (frozen): clean blind pass (S 43/43 ×2, decode 222/222 ×2). Counter MNC28: 5 consecutive.
- MNC28x-R43 (new method: start from the terse baseline, add only rail edits): 34.3% o200k vs terse 36.8%, S 100% ×2, clean decode. The gap shrank from 14.6 to 2.5 points. Each rail edit costs tokens; the encoder logged ~83 tokens of edits over terse.
- The harder question set nearly worked: only the one-item-qualifier question separated texts (MNC28, x, terse all kept the ambiguous order; the original and the summarize prompt did not miss it).
## Next-round fix list
1. **x:** keep the start-from-terse method. Make rule 3 a checklist step: list every "A and B <qualifier>" / "A + B registered before X" phrase in the original and split it ("A; B only if registered before X"). Drop "approver not stated" notes where the terse line already says "needs approval" with no name (they cost tokens and the judge counts them as additions).
2. x savings: try to undercut terse by symbol substitution on the terse layer (dates as M/D, "≤N" for "up to N", drop "the/a" except rule-bearing ones), measured per edit.
3. Main: keep MNC28 frozen (counter 5).
4. 7B: split the 7B prompt per section (4 calls per text) so the model answers all questions; r42 runs stopped after §1.
5. Round 44 fully blind (rotate e.g. en / ja / it / vi), keep the harder author block.
6. Bench-v1 on main and x still pending.
7. Author: use 555-style reserved/fictional phone numbers only (r43 author used realistic-looking numbers; fictional, but avoid any chance of matching a real line).
