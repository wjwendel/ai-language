# Round 44 notes (2026-11-28)
## What happened
- MNC28 main failed the strict gate for the first time since r38: a two-group eligibility sentence kept in source order lost which qualifier goes with which group. The streak counter restarts at 0 (rules unchanged).
- MNC28x-R44: the step A one-item-qualifier checklist worked (x got the §2 scope right in reading and decoding). Dropping "approver not stated" notes (to save tokens) let decoders infer the owner for an unnamed approver next to a line that names her → 1 S decode distortion ×2. Savings tie terse (41.3% vs 41.5%).
- Approver-not-stated questions are now the main differentiator, and even readers of the original infer the owner, so they test reader habits as much as the text.
## Next-round fix list
1. **x:** keep steps A and C; restore a SHORT unnamed-approver marker only where an adjacent line names an approver for a sibling case (e.g. ">10: approval (unnamed)"), measured in tokens. Everything else as R44.
2. If x then passes clean with savings ≥ terse − 1 point and clearly beats MNC28 on scope, consider promoting x to main (that restarts the counter, already at 0 after r44 — so the cost of promotion is low now). Say so plainly.
3. Author: an "approver not stated" gold must not sit next to a sibling rule naming the owner unless the question is meant to test that; keep at most one such question per section.
4. 7B: split prompts per section (r43 runs completed; r42 did not).
5. Round 45 fully blind (rotate e.g. en / ko / es / ar).
6. Bench-v1 on main and x still pending.
