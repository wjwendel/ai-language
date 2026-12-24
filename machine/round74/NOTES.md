# Round 74 — NOTES (2026-12-24)

## What happened
- Fully blind round 74 completed on **en/ja/fr/cs** (60 questions: 48 S / 12 F, 9 hop2; seal `9710c54a…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **21.9% o200k / 35.1% cl100k** (2974 o200k), scored **59/60 ×2 strict (60/60 ×2 audited**, S 48/48, hop2 9/9; the 1 strict miss was an author hyphen regex bug `2nd-floor` vs `\s*` on §2.q5 [F]), and decoded **B: 220/220 (100.0%, 0 jc)** and **A: 218/220 (99.1%)** (1 non-jc S on Czech exclusive self-permission `f177` + 1 S jc `f81`). Strict verdict: **FAIL** → **MNC31 0/3**.
- **MNC31x-R74** achieved the **cleanest blind decode in the entire MNC31x series**:
  - **Blind decodes X & Y: BOTH 220/220 (100.0%) — 0 S distortions, 0 F distortions, 0 lost, 0 added, 0 judgment calls!**
  - **R80 held 100%** (definite `the copy` / `the condition report`, singular `a progress photo`, verbless §2 contact label) alongside R1–R79.
  - **Direct-use QA:** **59/60 ×2 strict (60/60 ×2 audited**, S 48/48 [100%], hop2 9/9 [100%]; only the same §2.q5 hyphen regex bug), beating `terse` (56/60, 3 real S misses), `summarize` (57/60, 3 real S misses), and LLMLingua-2 0.66/0.5 (50/60, 44/60).
  - **Compression:** **28.8% o200k / 39.9% cl100k saved (2710 o200k)** — **−8.9% vs MNC31**, missing the ≤2528 (`0.85 × 2974`) size target by +182 tokens because MNC31 compressed unusually tightly on en/ja/fr/cs (21.9% vs 13.9% in r73), leaving only 150 tokens of headroom between terse (2378) and target (2528) while R1–R80 safety restorations cost +332 above terse.
  - Strict verdict: **FAIL** (missed −15% target by +182 + 1 author hyphen regex bug) → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Keep R1–R80 safety rules untouched and advance experimental candidate to MNC31x-R75** (promo counter **0/2**): R1–R80 just proved 100.0% (220/220 ×2, 0 jc) blind decode + 60/60 ×2 audited QA. The ONLY remaining gap is shaving ~150–200 non-safety tokens so MNC31x reliably hits ≤ 0.85 × MNC31 even on high-MNC31-compression language mixes.

## Round 75 fix list
1. **MNC31x-R75 (keep R1–R80 100% intact; add R81 safe non-safety compaction):**
   - **R81 (STEP 3 non-safety boilerplate & structural compaction):** when payload is above `0.85 × MNC31`, tighten non-safety prose without touching any R1–R80 rule: (a) merge redundant non-rule descriptive sentences and trim filler lead-ins ("When writing to...", "Please note that..."); (b) compact repeated business/facility names to a short defined alias after the opening role/issuer line (e.g. `Harrow & Quill (HQ)` → `HQ` in non-quoted body lines); (c) compact repeated non-safety metadata/headers and non-quoted unit phrasing where unambiguous — never cutting any safety rule, article protected by R45/R50/R79/R80, finite verb protected by R78, or actor/threshold marker.
2. **Author regex hygiene (`AUTHOR-R75.md`):**
   - Always use `[\s-]*` (never bare `\s*`) between ordinals/numbers and nouns in `accept` regexes (e.g. `2nd-floor`, `2-day`, `10-day`) so standard hyphenated English compounds never trigger false strict QA misses.
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK → `ko` or `zh`; §3/§4 → two languages not used in r72–r74, e.g. `nl`/`sv`/`pt`/`it`/`ro`/`hu`/`id`).
5. **7B harness:** still skipped until `tools2/run7b.py` is fixed.
