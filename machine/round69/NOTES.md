# Round 69 — NOTES (2026-12-23)

## What happened
- Fully blind round 69 completed on **en/ko/pt/de** (60 questions: 50 S / 10 F, 8 hop2; seal `f96b02a4…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** achieved a **perfect 261/261 ×2 (100.0%) blind decode** across both independent decoders (**0 S distortions, 0 S losses, 0 F distortions/losses, 0 added, 0 judgment calls** — second-ever 100% blind decode on MNC31, after Round 65's 209/209 ×2) and **60/60 ×2 audited direct-use accuracy** (0 real misses; 56/60 ×2 strict solely due to 4 author regex bugs on `§1.q14`, `§4.q15`, `§3.q11`, `§4.q11`), at **15.6% o200k / 30.9% cl100k saved** (2744 o200k). Because we keep the ready-counter gate strictly mechanical (requiring 60/60 strict as well as 0 decode distortions), the strict ready counter stays **MNC31 0/3** (noted honestly as audited-clean).
- **MNC31x-R69** **met its 15% size target** (**2325 o200k**, −15.3% vs MNC31, **28.5% o200k / 41.3% cl100k saved**) and made a **major jump in decode fidelity**: **0 non-jc S distortions, 0 S losses, 0 added, 0 descriptive_not_prohibitive** across both Decode X (254/261; 6 S jc) and Decode Y (257/261; 3 S jc). All three new rules **R73, R74, and R75 held 100%**. The only remaining decode flags were `the`→`a` on `the email assistant` (×3 in X) and `the condition report` (×3 in X/Y), plus 1 F lost (`2.02` §2 opening announcement cut in STEP 3). In direct use, r1 was 60/60 audited (56/60 strict), while r2 had 2 real misses (`§4.q8`, `§4.q13`) inherited from terse English translating German `Spieluhren` as `musical clocks` instead of `music boxes`. Verdict: **FAIL** → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (strict ready counter **0/3**, audited-clean 261/261 ×2 blind decode + 60/60 ×2 audited QA). No main-form change warranted.
- **Next experimental candidate: MNC31x-R70** (promo counter **0/2**). MNC31x-R69 is now within 3–6 tiny article judgment calls and 1 translation-consistency fix of a clean pass at −15.3% tokens below MNC31.

## Round 70 fix list
1. **Author regex hygiene (`AUTHOR-R70.md`):**
   - On *"Is that forbidden?"* questions (`§1.q14` / `§4.q15` pattern), do NOT put `^\W*no\b` in `reject` (since `"no, it is not forbidden"` is the natural, exact English answer!). Reject only affirmative-ban answers (`^\W*yes\b`, `(?<!not )forbidden`, etc.).
   - On *"Does the text say who may …?"* questions (`§3.q11` / `§4.q11` pattern), include `no (one|actor|person) (is )?named` (and `^\W*no\b.*(not|no) (stated|named|specified)`) in `accept`.
   - Ensure `originals.txt` uses bare `§1`, `§2`, `§3`, `§4` headers (no language label on the `§N` line) so `writerprompt.py` splits all 4 passages cleanly on the first try.
2. **MNC31x-R70 (keep R65–R75, all held 100%):**
   - **R76 (definite `the` on role & condition report, domain-noun consistency, keep §2 opening announcement):**
     - Keep definite `the` on `You are the email assistant` and `the condition report` (do not let terse strip `the` to bare/indefinite `a`/`an`).
     - Keep the primary domain noun consistent with the opening scope sentence (e.g., German `Spieluhren` → `music boxes`, never drifting to `musical clocks` in later lines).
     - In STEP 3, do not cut the §2 opening announcement sentence that states who is issuing the schedule/notice (keep greeting cuts to pure salutations like `Hello residents`).
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK slot → `zh` next; §3/§4 languages not used in r67–r69, e.g. `fr`/`it`/`nl`/`tr`/`sv`/`id`).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
