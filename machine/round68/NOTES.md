# Round 68 — NOTES (2026-12-23)

## What happened
- Fully blind round 68 completed on **en/ja/es/pl** (60 questions: 48 S / 12 F, 24 hop2; seal `90a71e2a…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **30.1% o200k / 39.0% cl100k** (2417 o200k), beat the original text (55/60) and every baseline on strict strong-reader QA (**57/60** and **59/60**; **60/60 ×2 audited** with zero real misses), and had **0 non-jc S distortions / 0 S losses** on blind decode (139/145 kept ×2; 3 S jc for omitting `"the exact sentence"` before quoted strings, 1 F lost business name in §4 header, 1 added recipient in §4.31). Strict verdict: **FAIL** → ready counter stays **MNC31 0/3**.
- **MNC31x-R68** **met its 15% size target** (**2050 o200k**, −15.2% vs MNC31, **40.7% o200k / 48.1% cl100k saved**), and both new rules **R71** (polite notice requests) and **R72** (indefinite articles in condition clauses) **held 100%** across both decodes. However, aggressive STEP 3 compaction + terse-base omissions caused 11 S jc in Decode X and 17 S dist (3 non-jc recurring-schedule losses) + 3 S losses (`"approver not stated"`) in Decode Y, plus `must move` → `should move` in §4.q15. Strict verdict: **FAIL** → promo counter **0/2**.
- **Round 68 timing-move author fix worked 100%:** zero ambiguity misses on `§1.q8` / `§4.q7`.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (ready counter **0/3**). Zero real direct-use misses, zero non-jc S decode distortions, zero S losses, strong 30.1% o200k savings. No main-form change warranted.
- **Next experimental candidate: MNC31x-R69** (promo counter **0/2**).

## Round 69 fix list
1. **Author regex hygiene (tiny additions to `AUTHOR-R69.md` / `check_author.py`):**
   - Allow optional adverb in `not (specifically )?mentioned`.
   - Use negative lookbehind on `prohibited` (`(?<!not\s)\bprohibited\b`) and `refundable` (`(?<!non[-\s])(?<!not\s)\brefund(ed|able)\b`).
   - On discount/percentage calculation questions, do NOT put the base price (`160`, `1000`, `3000`) in `reject`, because correct readers routinely show their math (`"128 EUR (20% off 160 EUR)"`).
2. **MNC31x-R69 (keep R65–R72, all held 100%):**
   - **R73 (recurring weekly schedule):** keep `"Every <Weekday>"` intact in STEP 2/3 (never compress to bare `"Fri 16:00"`, which Decode Y read as singular `"on Friday"`).
   - **R74 (explicit `"approver not stated here"`):** keep `"approver not stated here"` as an explicit clause after over-limit approval rules (never an abbreviated tag decoders drop).
   - **R75 (R49 over-limit noun, causal `"resulted from"`, and unabbreviated `"technician"` + `"must"`):** audit STEP 2 against R49 (keep the limiting noun on over-limit refunds), keep causal `"resulted from"` on late-delivery exceptions, never abbreviate `technician` → `tech`, and never soften emergency `must` → `should`.
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, counter 0/3).
4. **Languages:** rotate (§2 CJK slot → `ko` next; §3/§4 languages not used in r66–r68, e.g. `pt`/`de`/`tr`/`id`/`sw`/`nl`/`fr`).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
