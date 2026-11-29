# Round 47 notes (2026-11-29)
## What happened
- Fully blind round (en/ja/de/ru, 58 q, 41 S / 17 F), sealed until all texts were hashed. New boundary block (inclusive vs exclusive thresholds tested at exactly N in every section): **all boundaries survived** in both payloads and all four decodes. The r46 fix (≥N for 以上/"or more") worked as an encoder checklist item.
- Decode judge got the strict threshold/actor rule in its prompt (r46 fix 4); no override was needed.
- MNC28 main: reading 58/58 + 57/58 (S 41/41 ×2), decode 256/256 + 255/256 with **1 S** (§2 pickup scope) → strict FAIL, counter **MNC28: 0**, rules frozen.
- MNC28x-R47 (R46 rules unchanged): **36.8% o200k, 18 tokens below the terse text it started from (36.2%)**, but reading S 40/41 ×2 (§3.q5 "Should …" read as required — verbatim modality, reader slip shared with terse r2 and summary) and decode X 2 S (§2 pickup scope, same as MNC28 B; §1 refund actor "guest" dropped, inherited from terse) → strict FAIL, not promoted.
- LLMLingua-2 cut the Japanese §2 to 92 tokens at both rates (all 13 §2 questions "not stated"): 43/58 at 41.7% and 54.1%.
## Next-round fix list
1. **Single-item qualifier with "only"/だけ (both forms):** "households of only people ≥75, or people unable to carry" let "only" scope over both groups. STEP A must also catch qualifiers that limit one of two OR-alternatives; write each alternative as its own clause ("households where all are ≥75; also any person unable to carry the tree due to injury/illness"). MNC28 frozen: encoder checklist item only.
2. **Actor on conditions (x):** STEP B must restore the actor of a condition the terse text turned passive ("only if cancelled" → "only if guest cancels"). Add to the x encoder checklist as a STEP B check: every passive condition in the terse text is compared with the original's subject.
3. **Sentence-initial "Should" (x/terse style):** MNC28's "should:" label read correctly 2/2, while a sentence starting "Should remind…" was misread as required 3 times. Try in x: write recommended rules as "recommended (not required): …" or MNC28's "should:" label, and measure the token cost. This is a rules change → x becomes MNC28x-R48; if it passes, promotion still restarts the counter.
4. **Keep the boundary checklist** (worked) and the strict judge prompt.
5. **7B:** r47 queue (×3, mnc28/original/mnc28x) is chained to start after the r46 queue; score both when done.
6. **Round 48** fully blind; rotate languages, e.g. en / ko / es / tr. Keep boundary block; add OR-alternative qualifier tests and passive-condition actor tests.
7. **Bench-v1** on main and x still pending.
