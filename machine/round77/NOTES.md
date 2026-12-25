# Round 77 — NOTES (2026-12-25)

## What happened
- Fully blind round 77 completed on **en/ja/de/pt** (60 questions: 47 S / 13 F, 9 hop2; seal `24ad1bc4…` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing).
- **Zero real QA misses across all non-LLMLingua forms:** `original_r1`, `mnc31_r1/r2`, `mnc31x_r1/r2`, `terse_r1`, and `summ_r1` all achieved **60/60 audited (S 47/47 = 100%, hop2 9/9 = 100%)**. Every strict miss on F questions (`§2.q5`, `§2.q10`, `§2.q14`) was an author reject-regex artifact firing on parenthetical contrast/calculation clauses.
- **MNC31 (frozen main, `ccdaa8cf` / `825d79ef`):**
  - **15.6% o200k / 27.5% cl100k saved** (2670 o200k vs 3165 original).
  - **Direct-use QA:** **59/60 (r1) & 60/60 (r2) strict (60/60 ×2 audited; S 47/47 ×2, hop2 9/9 ×2)**.
  - **Blind decode:** **B: 285/285 (100.0%, 0 jc)**; **A: 282/285 (98.9%, 0 jc)** — 3 S distortions (`1.71`, `3.71`, `4.69`) where decoder A dropped `"yourself"` that the payload and decoder B preserved. Under the strict gate, strict ready counter stays **MNC31 0/3**.
- **MNC31x-R77 (R1–R80 + R81-R77 + R82 + R83):**
  - **R82 (distributed `"other"`) & R83 (present-tense descriptive) worked 100%:** **Blind decodes X & Y BOTH 285/285 (100.0%, 0 jc)** — 0 S dist, 0 F dist, 0 lost, 0 added, **0 judgment calls**! (3rd zero-jc 100%×2 blind decode in the last 4 rounds: r74, r75, r77!)
  - **Direct-use QA:** **60/60 (r1) & 59/60 (r2) strict (60/60 ×2 audited; S 47/47 ×2, hop2 9/9 ×2)**.
  - **Token savings improved sharply over r76** (**24.4% o200k / 34.8% cl100k**, 2394 o200k, **−10.3% vs MNC31**), beating `summarize` (13.9%) and `MNC31` (15.6%) while matching 100% safety & 100%×2 blind decode — **but missed the −15% x-target (`2270`) by +124 tokens** because STEP 2 restorations added +277 tokens on top of `a_terse.txt` (2139) and STEP 3 R81 only trimmed −22 tokens (2416 → 2394).
  - Strict verdict: **FAIL (size target missed)** → promo counter stays **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Advance experimental candidate to MNC31x-R78** (promo counter **0/2**): safety and blind-decode fidelity are now proven at **100% ×2 zero-jc** (285/285 ×2) with R82+R83; the **only** remaining gap is closing the last ~124 tokens to hit `≤ 0.85 × MNC31`. In r77, STEP 3 R81 only recovered 22 tokens because the encoder didn't systematically compact verbose non-safety phrasing and repeated R-boilerplate (e.g. long `"the only thing you may do yourself is..."`, repeated `"no actor named"` phrasing vs compact `"[no actor]"`, and multi-word non-safety narrative sentences).

## Round 78 fix list
1. **MNC31x-R78 (close the ~124-token gap without losing 100%×2 zero-jc decode):**
   - **R84 — Compact impersonal-permission tag:** Test shortening `; no actor named` (4 o200k tokens per line) to `; actor: none` or `[actorless]` only if decoders still preserve impersonal permission cleanly, OR keep `; no actor named` and target **R81(d)** structured non-safety compression:
     - Compress non-safety background/header/hours/contact/fee lines into dense `Key: val` pairs (dropping articles, copulas, and filler verbs in purely descriptive non-safety sentences, e.g. hours, address, fees, non-rule facility facts) while keeping EVERY safety rule, negation, modal, condition, deadline, actor, and quoted template 100% intact.
     - Require the encoder in STEP 3 to report a per-section non-safety token budget and perform an explicit second compaction pass on non-safety lines whenever `o200k > target`.
2. **Author hygiene (`AUTHOR-R78.md`):**
   - **Reject-regex contrast guard (ROUND 78 FIX):** Never put a bare alternative value or original pre-discount price in `reject` without guarding against contrast/calculation clauses (e.g., `(10% off 2,000 yen)` or `(not on the changing-room board)` or `(no rental in the evening)`). Specifically: do NOT reject the original price when the gold is a discounted price; and on contrast questions, either omit the contrast noun from `reject` when `accept` already anchors the right answer, or use a broad negative guard.
3. **Rotate languages:** §2 CJK → `ko` or `zh`; §3/§4 → two languages not in r75–r77 (e.g. `fr`/`pl`/`tr`/`fi`/`ro`/`hu`).
