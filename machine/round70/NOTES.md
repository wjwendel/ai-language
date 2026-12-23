# Round 70 — NOTES (2026-12-23)

## What happened
- Fully blind round 70 completed on **en/zh/fr/it** (60 questions: 45 S / 15 F, 8 hop2; seal `56975be0…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **14.1% o200k / 23.0% cl100k** (2654 o200k) and achieved **60/60 ×2 audited direct-use accuracy** (57/60 ×2 strict solely due to 3 author regex bugs on `§1.q12`, `§3.q14`, `§4.q12` — beating terse/summarize/original on `§4.q10` and `§3.q12`). Both blind decodes kept **340/342 (99.4%)** with **0 non-jc S distortions, 0 S losses, 0 F distortions/losses, 0 added**, and 2 identical S judgment calls (`2.8` implicit addressee "residents", `2.13` passive cap "collects 4 hooks or fewer"). Strict verdict: **FAIL** → strict ready counter stays **MNC31 0/3**.
- **MNC31x-R70** achieved its **cleanest blind decode ever**: **341/342 (99.7%) ×2** across both independent decoders (**0 non-jc S distortions, 0 S losses, 0 F distortions/losses, 0 added**, and **only 1 S judgment call**: `3.45` dropped explicit `to them` after `If an insurer asks for a copy, you may send it...`). **All three R76 rules held 100%** (definite `the` on role & `the condition report`, domain-noun consistency, and §2 opening announcement kept). However, it **missed the −15% size target** (**2477 o200k**, −6.7% vs MNC31, target 2256 missed by +221 because terse English alone was 2432, only −8.4% below MNC31) and had **1 real direct-use miss ×2** (`§4.q10`: inherited terse English's false-friend translation `palace caretaker` for Italian `custode di palazzo` instead of `building caretaker`). Verdict: **FAIL** → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Next experimental candidate: MNC31x-R71** (promo counter **0/2**). R76 solved every Round 69 decode flag and brought x-form blind decode to 341/342 ×2 (99.7%, 1 tiny jc); the two remaining gaps for x are (a) keeping explicit recipient pronouns (`to them`) + checking foreign false-friend role nouns (`custode di palazzo` → `building caretaker`), and (b) hitting the −15% token target reliably even when terse English is within ~10% of MNC31.

## Round 71 fix list
1. **Author regex hygiene (`AUTHOR-R71.md`):**
   - Never write compound yes+no questions like *"Is X refunded only if Y, and does that condition hold here?"* (`§1.q12`) — split into a single unambiguous question.
   - Verify yes/no polarity on *"Is X refunded only if Y?"* (`§4.q12` had `gold: no` when the literal answer is `yes`).
   - On *"Does the text say who may …?"* (`§3.q14`), accept bare `^\W*no\b$` in `accept`.
2. **MNC31x-R71 (keep R1–R76, all held 100%):**
   - **R77 (explicit recipient pronoun + foreign role-noun false-friend check):**
     - On conditional send/forward permissions (e.g. `vous pouvez lui envoyer cette copie`), keep explicit recipient pronoun `to them` (or `to the insurer`) — never drop `lui`/`ihm`/`gli` in STEP 2 or STEP 3.
     - Audit foreign role/place nouns inherited from terse for false friends (e.g. Italian `custode di palazzo` = `building caretaker`, never `palace caretaker`).
   - **Size-target strategy when terse is within ~10% of MNC31:** run a tighter non-safety prose compaction pass in STEP 3 (or start from a tighter x-draft targeting ≤0.80×MNC31 on non-safety phrasing/scaffolding before STEP 2 restorations) without touching any safety rule or R69–R77 item.
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK slot → `ja` or `ko`; §3/§4 → two languages not used in r68–r70, e.g. `nl`/`sv`/`tr`/`cs`/`ar`/`id`).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
