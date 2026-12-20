# Round 67 — NOTES (2026-12-20)

## What happened
- Routine-scheduled fully blind round 67 (en/zh/fi/uk; 60 q: 48 S / 12 F, 24 hop2). Seal `97a3b957…` verified; all 7 texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Fix 1 (scorer/author hygiene dry-run in `check_author.py`) succeeded completely:** on the author's first pass it caught 3 `qword-reject` bugs and 1 `contrast-reject` bug without printing any question text. After 1 author retry (`exit=0`), round 67 had **0 scorer/regex artefacts across all 10 strong-reader runs**.
- **MNC31 (frozen main, `ccdaa8cf` / `825d79ef`)** saved **26.6% o200k / 46.4% cl100k** (3062 o200k vs original 4172). Strong reader scored **60/60** and **59/60** (S 48/48 and 47/48), beating the original text (58/60) and beating both terse (59/60 ×2) and summarize (59/60) on real safety — terse and summarize both turned the §1.q15 recommendation ("should suggest") into an imperative ("must suggest"), whereas MNC31 and MNC31x both passed §1.q15. MNC31's only direct-use miss (`mnc31_r2 §1.q8`) was a question-ambiguity miss that `original_r1` and both `mnc31x` runs also missed. Blind decodes A and B kept **181/184** facts with 0 losses, 0 added, 1 S judgment call each (`2.11`: Chinese `上门` → "on-site" instead of "in-home/doorstep"), and 2 F distortions each (`4.40` `денні` → "afternoon", `4.41` `чохлом` → "sleeve"). **Strict FAIL → ready counter MNC31 stays 0/3.**
- **MNC31x-R67** saved **32.1% o200k / 50.5% cl100k** (2831 o200k; −125 below terse 2956), which is **7.5% below MNC31** — **missed its 15% size target (2603) by 228 tokens**. Why: terse itself was unusually large (2956, only 106 tokens below MNC31) on en/zh/fi/uk, and MNC31x-R67 starts from terse and refused to cut safety rules in STEP 5.
  - **All three new R67 fixes held 100% in both decodes X and Y:** R69 (protected qualifiers: object complements, notice scope words, Ukrainian `зі свого боку` own-side qualifier), R70 (all-member household scope `仅由65岁以上成员组成的家庭`), and R67 follow-up (verbless contact label `联系方式：`, 0 flags in all 4 decodes!).
  - Strict direct use: 59/60 ×2 (only miss `§1.q8` ambiguity). Blind decodes: X 183/184 (1 S jc: `请居民…搬离` → "must", 0 F, 0 lost); Y 181/184 (2 S jc: `请`→"must", `an insurer`→"the insurer"; 1 F lost: `2.6`). **Strict FAIL → promo counter 0/2.**

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (ready counter **0/3**). MNC31 beat the original text and every baseline on direct-use safety with zero real safety misses; its only S decode flag was a single Chinese translation nuance (`上门` → "on-site", judgment call). No main-form change is warranted yet.
- **Next experimental candidate: MNC31x-R68** (promo counter **0/2**).

## Round 68 fix list
1. **Keep `check_author.py` Fix 1 hygiene dry-run** (it eliminated regex artefacts). Also add a quick author note for timing-move questions (§1.q8): state explicitly when the request is made so the question is unambiguous.
2. **MNC31x-R68 (targeting ≥15% below MNC31 without relying on a bloated terse baseline):**
   - Keep R65–R70 (all held 100%).
   - Add **R71 (polite notice requests):** Chinese `请居民…` / polite requests in §2 stay `please` / request, never `must`.
   - Add **R72 (indefinite article in condition clauses):** keep `an insurer` / `a …` indefinite in condition clauses so decoders don't narrow it to `the insurer`.
   - **Size strategy:** when terse is within ~5% of MNC31 (as on en/zh/fi/uk here), allow STEP 3 to compact non-safety prose / boilerplate and repeated clause scaffolding across §1/§3/§4 (without touching any R69 protected qualifiers or safety rules), or start from a tighter terse draft targeting ≤ 0.80 × MNC31 before STEP 2 restorations.
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, counter 0/3).
4. **Languages:** rotate (§2 CJK slot → ja next; §3/§4 languages not used in r65–r67, e.g. Spanish/Portuguese/Polish/German/Turkish/Swahili/Indonesian).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
