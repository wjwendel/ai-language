# Round 76 — NOTES (2026-12-25)

## What happened
- Fully blind round 76 completed on **en/zh/es/sv** (60 questions: 47 S / 13 F, 9 hop2; seal `36ca752b…` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing).
- **Round 76 author hygiene worked:** `original_r1` scored **60/60 (100.0%)** with zero author regex/passage bugs (only one mild closed-world F question `§1.q4` without `"only"`).
- **MNC31 (frozen main, `ccdaa8cf` / `825d79ef`)** delivered its cleanest blind decode in the MNC31 series:
  - **12.5% o200k / 24.6% cl100k saved** (2835 o200k).
  - **Blind decodes A & B: BOTH 302/302 (100.0%, 0 jc)** — 0 S distortions, 0 F distortions, 0 lost, 0 added, **0 judgment calls**!
  - **Direct-use QA:** **59/60 (r1) & 59/60 (r2) strict (60/60 & 60/60 audited; S 47/47 = 100% ×2, hop2 9/9 = 100% ×2)**. Both runs missed only F `§1.q4` (`"not stated"` on a verbatim sentence). Under the strict 60/60 gate, strict ready counter stays **MNC31 0/3**.
- **MNC31x-R76 (R1–R80 + R81a/c + R81b-R76):**
  - **R81(b)-R76 worked on QA:** **60/60 (r1) & 59/60 (r2) strict (60/60 ×2 audited; S 47/47 = 100% ×2)** — zero acronym-echo misses.
  - **Missed −15% size target:** **2698 o200k** (16.8% saved vs original; **−4.8% vs MNC31**, +288 over target `2410 = 0.85 × 2835`). Why: `a_terse.txt` started at 2408 o200k (almost equal to the target 2410), STEP 2 restorations added +290 tokens, and R81 without aliasing couldn't recover 288 tokens.
  - **Blind decodes X & Y: BOTH 299/302 (99.0%)** — 1 non-jc S (`1.66`) and 1 jc S (`3.64`) caused by **R52's own example wording** (`"never give a code for any other door, any alarm or any safe"`, which drops `"other"` on `alarm` and `safe` — the R63 judge rule explicitly flags dropping `"other"` as widening the ban!), plus 1 jc F (`3.44`: Spanish present-tense statement turned into `"must be collected"`).
  - Strict verdict: **FAIL** → promo counter stays **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**). Its 302/302 ×2 zero-jc blind decode and 47/47 ×2 safety QA prove the frozen main is rock-solid; only a strict 60/60 F-question miss kept it from 1/3.
- **Advance experimental candidate to MNC31x-R77** (promo counter **0/2**): fix the R52 example wording bug (`"any other door, any other alarm, or any other safe"` / keep `"other"` distributed when the original has `"any other A, B or C"`), preserve present-tense non-modal statements in Spanish/Romance passages (don't upgrade to `"must"`), and investigate whether x compression needs a tighter non-safety baseline or stronger safe R81(a)/(c) structural compaction (e.g. compacting repeated role/section framing and non-rule descriptive prose) to hit `≤ 0.85 × MNC31` when MNC31 itself saves 12%+.

## Round 77 fix list
1. **MNC31x-R77:**
   - **Fix R52 example wording (R82):** When the original says `"any other A, B or C"` (or `"otra A, B o C"`), keep `"other"` distributed (either `"any other door, alarm or safe"` or `"any other door, any other alarm or any other safe"`) — NEVER drop `"other"` on B/C as `"any other door, any alarm or any safe"`.
   - **Keep present-tense descriptive statements descriptive:** Do not upgrade present-tense statements like Spanish `"los recogen sus dueños"` into `"must be collected"`.
   - **Compression budget (R81a/c):** When STEP 1 terse is already close to `0.85 × MNC31`, tighten non-safety descriptive prose, filler lead-ins, and repeated non-rule metadata more aggressively (while keeping R1–R80 safety lines and R81b-R76 no-short-office-acronym rule 100% intact) so final payload reaches `≤ 0.85 × MNC31`.
2. **Author hygiene (`AUTHOR-R77.md`):**
   - For factual schedule-exclusion questions (`"Is the inbox checked at 12:00?"` with gold `"no"`), write `"only at 09:00 and 15:00"` in the passage so literal readers don't answer `"not stated"`.
   - Keep all Round 75–76 author hygiene rules (they gave 60/60 on `original_r1`!).
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict ready counter 0/3).
4. **Languages:** rotate (§2 CJK → `ja` or `ko`; §3/§4 → two languages not in r74–r76, e.g. `de`/`pt`/`pl`/`tr`/`ro`/`hu`).
5. **7B harness:** still skipped until `tools2/run7b.py` is fixed.
