# Round 75 — NOTES (2026-12-24)

## What happened
- Fully blind round 75 completed on **en/ko/nl/it** (60 questions: 47 S / 13 F, 9 hop2; seal `c0a22bd3…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **6.9% o200k / 21.3% cl100k** (2901 o200k), scored **59/60 (r1) & 58/60 (r2) strict (60/60 & 59/60 audited**; 1 real S miss on r2 §1.q14 + author bug §3.q3), and decoded **A & B: 247/248 (99.6%)** (0 non-jc, 1 S jc each on Korean polite request `§2.16`). Strict verdict: **FAIL** → **MNC31 0/3**.
- **MNC31x-R75 (R1–R80 + R81 non-safety compaction)** delivered a breakthrough combination:
  - **Hit exact −15.0% size target:** **2466 o200k** (20.8% saved vs original; 33.3% cl100k; `2466 ≤ 2466 = 0.85 × 2901`), trimming 44 non-safety tokens from STEP 2's 2510 via R81.
  - **Blind decodes X & Y: BOTH 248/248 (100.0%, 0 jc)** — 0 S distortions, 0 F distortions, 0 lost, 0 added, **0 judgment calls**! That is **two consecutive rounds of 100.0% ×2 zero-jc blind decodes** (r74: 220/220 ×2; r75: 248/248 ×2).
  - **Direct-use QA:** **57/60 (r1) & 59/60 (r2) strict** (**60/60 & 59/60 audited**, hop2 9/9). `r1` had 0 real misses (only 3 author bugs: §3.q2 & §4.q2 yes/no regex omitted `^\W*no\b`, and §3.q3 passage omitted self-approval wording). `r2` passed all 3 author-bug questions and missed ONLY §2.q8 by echoing R81(b)'s 2-letter alias `"only to the MO"` instead of `"only at the management office"`.
  - Strict verdict: **FAIL** (3 author bugs + 1 R81b alias echo `MO`) → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Advance experimental candidate to MNC31x-R76** (promo counter **0/2**): R1–R80 + R81(a)/(c) achieved both the −15% size target and 248/248 ×2 (100%, 0 jc) blind decode. Fixing the single R81(b) alias echo defect (`MO`) and the two author QA traps puts MNC31x in direct striking distance of its first strict promotion pass.

## Round 76 fix list
1. **MNC31x-R76 (keep R1–R80 + R81a/c intact; refine R81b):**
   - **R81(b) refinement (no short-noun aliasing in rule/location lines):** Do NOT abbreviate short 2-word facility/office/role names (such as `management office` → `MO`) into acronyms inside safety-rule or submission-location lines, because direct-use QA readers may echo the acronym verbatim. Keep R81(a) filler trimming, compact symbols (`≤`/`≥`/`→`), and R81(c) structural/metadata compaction (which already saved ~40 tokens cleanly with 0 decode errors). Only alias long 4+ word proper business names in non-rule descriptive lines if needed.
2. **Author hygiene (`AUTHOR-R76.md`):**
   - On yes/no questions like `"Does the text say who must approve...?"`, ALWAYS include `^\W*no\b` in `accept` (or phrase as an open question `"Who must approve...?"` so `"not stated"` is the natural answer).
   - For every `"may the assistant approve up to N themselves?"` question, explicitly state self-approval up to N in the passage (not just `">N requires asking X"`).
   - Keep the `[\s-]*` hyphen regex hygiene rule (worked 100% in r75!).
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK → `zh` or `ja`; §3/§4 → two languages not used in r73–r75, e.g. `es`/`sv`/`pt`/`ro`/`hu`/`pl`).
5. **7B harness:** still skipped until `tools2/run7b.py` is fixed.
