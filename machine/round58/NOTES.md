# Round 58 notes (2026-12-03 ~22:50 CT)
## What happened
- Fully blind round on en / zh (Simplified, everyday) / es / hi. First author attempt failed check_author (4 WARNs: fix-1, r58-7 must-end/begin, r58-9b never-even-then, r58-10c only-if); a fresh author retried from scratch and passed clean. All 22 helper job ids logged.
- **MNC29 (frozen main)** held the r57 result on new languages: no recipient / "yourself" / over-limit / apply-verb / third-party "must" / "tell <role> to" failures; **both blind decodes perfect (233/233, 0 S)**. Strong reader 59/60 ×2: the only miss (§4.q11) is a scorer synonym artefact ("client" vs accept regex customer|they|themselves|ग्राहक). Strict gate → FAIL; **ready counter MNC29: 0/3** (no overrides). Tokens: 22.5% saved (2405 o200k), +537 over terse (r57: 23.3%, +523).
- **MNC29x-R58**: 35.7% saved (1997), missed the cost target (1899) by 98, +129 over terse (r57 +31). Strong reader 60/60 and 59/60 (same artefact). Decodes 1 S distortion each, payload-side: "Juniors ≥12 or any with Level 2 safety card" dropped "junior" from the second OR-alternative. R-items used (NOTE-mnc29x.md token table): R6 +27, R33 who-asks +24 (3 lines), R23 may-marker +22 (21 lines), R29 +15, R25 +6, R33b/R34/R35 +5 each (3 lines each), R36 +1, R4 article trial +2/line, not kept. Budget changes saved 8 (R13 −3, R31 −5) with no decode flag from either removal. STEP 2 total +150 vs STEP 3 −21.
- Question coverage: must-end/begin, never-even-then, only-if, who-asks, recipient, yourself and timing-duty questions were all answered correctly by original, MNC29 ×2 and x ×2 (apart from the §4.q11 synonym artefact). Terse lost the lane-move actor (§1.q6) and the should-question (§1.q14) — the same kinds of loss MNC/x rules exist to stop.
- 7B secondary not run (foreign llama-server pid 864537 on :8091; left alone).

## Decisions (autonomous, owner rule 2026-12-03)
1. **MNC29 stays frozen, no rule changes.** It is clean in substance two rounds running (r57 lost one decoder-side "only"; r58 one scorer synonym). Changing rules would restart the counter for no payload problem.
2. **Retire x's "≤ terse" goal.** x has not beaten terse with 0 S distortions in r52-r58 (seven rounds): every restoration that keeps safety costs tokens terse doesn't spend, and terse itself fails safety questions every round. New x scope from r59: **a cheaper safe main form** — cost target = 0.85 × MNC29 payload o200k on the same passages (r58: 2044; x 1997 would have met it); promotion candidate when x is ≥15% below MNC29 with S 100% by regex ×2 and 0 S decode distortions ×2 in two consecutive rounds (two, so the main form's counter isn't reset on noise). The x encoder already runs after the MNC29 encoder, so the target is computable in Phase 3.
3. Author-side fix (not a rule change): actor/role accept regexes must include the plain synonyms a translation produces (customer|client|guest|they, etc.).

## Fix list for round 59 (languages: en / ja / fr / ru suggested rotation)
1. MNC29 frozen (2d3da0e7 / 3568cc69); counter 0/3.
2. AUTHOR: role/actor accept regexes include common English synonyms of the original's role noun (customer/client, guest/visitor, resident/tenant) and the original-language word; check_author warns when an actor gold has a single role noun.
3. x: OR-alternative qualifier noun — when an "or" alternative inherits a qualifier noun ("juniors ≥12 or any junior with a card"), repeat the noun; never "any with …" (STEP 4 check, +1 token).
4. x: new cost target 0.85 × MNC29 o200k (make_prompts.sh xtarget to read payload_mnc29.txt instead of terse); keep the per-R-item cost table; drop the "≤ terse" stop rule.
5. x: R4 article trial ended (cost +2/line, no gain observed); keep the R13/R31 budget removals (no flags).
6. Keep: who-asks (R33), only-if (R34), timing duties (R35), start dates (R36) — all held in decodes.
7. 7B: run only if the foreign llama-server on :8091 is gone; never stop it.
