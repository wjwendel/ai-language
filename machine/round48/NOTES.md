# Round 48 notes (2026-11-29)
## What happened
- Fully blind round (en/ko/es/tr, 60 q, 44 S / 16 F), sealed until all texts were hashed. New tests: OR-alternative qualifiers (all faithful texts passed) and who-acts / who-asks conditions (the main failure source this round).
- MNC28 main: reading 59/60 ×2 (S 43/44 ×2: §1.q8 voucher permission lost its "a guest asks" actor in the payload); decode 212/212 ×2 → strict FAIL, counter **MNC28: 0**, rules frozen.
- MNC28x-R48 (rules change: OR split, condition actors, "should:" label): 43.9% o200k vs terse 44.7%; "should:" label fixed the should/must slip (2/2), but three who-asks actors dropped (inherited from terse: STEP B only checked "if"-conditions, not "X asks → you may" triggers) and three open "such as" lists became closed in decode → FAIL.
- Original reader answered "not stated" (with correct reasoning) on all four who-asks / scope questions; gold "no". Scored strictly as misses. These questions test something real, but future golds should accept "not stated / only covers X" for "may the assistant…" when the text grants no permission.
## Next-round fix list
1. **Who-asks triggers (both forms):** every permission whose trigger names who asks ("if a guest asks", "a customer requests", "si el cliente pide") must keep that actor as the line's subject ("guest asks voucher: may issue ≤$80"). MNC28: encoder checklist item; x: add to STEP B (rules change → MNC28x-R49).
2. **Open lists (x):** keep "e.g."/"such as"/"gibi"/"등" markers; never turn an example list into a closed list. Add to x STEP B and measure cost (~1 token each).
3. **Keep the "should:" label** (worked) and the OR-alternative split (worked).
4. **Author/gold fix:** for "may the assistant do X on its own" questions where no rule grants the permission, accept "no" or "not stated … only covers <actor>"; i.e. accept regex "^\W*no\b|only (covers|applies)|not (allowed|permitted)".
5. **Judge prompt:** add "a permission or condition that loses who asks/acts (e.g. 'if a guest asks' → 'on request') is an S distortion".
6. **7B:** r47 queue running (5/9), r48 queue chained after it; score both next run.
7. **Round 49** fully blind; rotate languages, e.g. en / zh / pt / pl. Keep boundary, OR-alternative and who-asks blocks.
8. **Bench-v1** on main and x still pending.
