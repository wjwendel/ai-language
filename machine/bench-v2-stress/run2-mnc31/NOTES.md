# bench-v2-stress run 2 notes: MNC31 (2026-12-14 ~05:30 ET)
## What happened
- Lean run on the frozen bench: 1 MNC31 encoder, 2 strong readers, 2 blind decoders, 1 judge (fresh no-context helpers; dispatch/jobs.log). The judge also re-scored the run-1 MNC30 decodes (X/Y), so MNC31 and MNC30 were scored by the same judge.
- Direct use: MNC31 90/90 ×2 (S 74/74 ×2), the same as the original, MNC30 and x in run 1.
- Decodes: MNC31 2 and 4 S distortions vs MNC30 9 and 8 (re-judged). Strict gate FAIL; MNC31 0/3 (bench runs don't move the counter).
- Tokens: 2366 o200k = 13.4% saved (MNC30 run 1: 2139 = 21.7%). +227 o200k.

## Where the +227 tokens went (payload_mnc31.txt vs payload_mnc30.txt, o200k)
- By section: §2 ja +93, §5 zh +44, §6 en +25, §3 es +24, §1 en +23, §4 pl +18. The per-section split in tools/tok.py is correct (the regex split sums to the total, 2366). MNC31's §1 (438) and §6 (443) equal the original's counts by coincidence; the text differs. So the English sections save 0 and §5 is 10 tokens longer than its original.
- Item 17 (the bigger rule cost): 10 "…; no actor named" tags and 9 "it is allowed to" (≈4 o200k each, ≈75 tokens before subtracting the "may" they replace). Item 16: "yourself" appears 6 times vs 3 in MNC30 (a few tokens).
- Encoder choices that items 16-17 do not ask for: in §2, furigana readings for the three names (27 tokens) and original-script echoes of dates/deadlines such as "(6月1日から)", "(前日の18:00まで)", "(前日までに)" (21 tokens; 4 such echoes in the payload vs 1 in MNC30). "You = …" role lines in all 6 sections, and fuller English phrasing ("Customer wants to add 30 min on the night: you may extend the booking once…", "needs approval from X, THE …") where MNC30 was terser.
- Roughly: about a third of the increase comes from the new items and the rest from encoder verbosity. That is one encoder sample; a second encode could cost a different amount.

## Did the new items work?
- Item 16 (self-approval "yourself"): yes on this bench. None of MNC30's three drops (1.05, 3.07, 6.14) recurred in either MNC31 decode.
- Item 17 (impersonal permission): the actor-added family fell from 4 per decode (MNC30) to 0 (A) and 1 (B: §2.19 "You may tell customers the locker code" for subjectless 教えてもかまいません; A kept it impersonal).
- Remaining: §3.13 "horario de tarde" → "evening slots" (A+B; judgment call; also "sin aviso" → "no-show"); §6.17 "waive that fee" → "is waived" (A+B; also in MNC30 X); B §2.14 imperative 返金してください → a description.

## Fix list for round 63 (MNC31 stays frozen; these go to x R63 / the encoder checklist commentary / the judge, never into MNC31's files)
1. Get the cost back without touching items 16-17. Keep CJK sections cheap: no furigana or original-script echoes unless the original quotes them as a required sentence. No "You = …" boilerplate beyond what the rules require. Use MNC30's terse line shapes. Target ≤ MNC30's 2139 on this bench plus the item-17 tags only.
2. Keep imperatives as imperatives ("waive that fee", "refund them only if…"); never passive-for-imperative ("is waived", "are refunded").
3. Translate time-window words exactly: tarde = afternoon (or "afternoon/evening (tarde)"), never just "evening". Keep qualifiers like "sin aviso" as "without notice".
4. Japanese subjectless permissions: the "it is allowed to …; no actor named" line held in A but not in B. Test a form whose object comes first ("Locker code: customers may be told it; no actor named") against §2.19.
5. Still pending from round62/NOTES.md fix list items 2-6: x R63 (impersonal form, "any" on each coordinated object, vague thresholds stay vague, "may reach N" ≠ "up to N", cost target 0.85 × main); judge r63 checks (LIST-ARTICLE DISTRIBUTION, VAGUE-THRESHOLD, MAY-REACH); AUTHOR item (no "who may" + "not stated" on rules addressed to a notice's reader); languages: ko in the CJK slot plus two rotated languages; 7B rules (only if :8091 is free and MemAvailable ≥ 6144 MB; never stop a foreign server). The r62 7B queue produced no usable scores (every answer file INCOMPLETE; see round62/SCORES.md addendum), so fix the 7B harness's answer length or prompt before relying on it.
6. Not run in this lean run: x form, 7B, new baselines.
