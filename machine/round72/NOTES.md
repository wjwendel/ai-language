# Round 72 — NOTES (2026-12-23)

## What happened
- Fully blind round 72 completed on **en/ko/es/pl** (60 questions: 48 S / 12 F, 9 hop2; seal `6fd40e01…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **20.5% o200k / 32.8% cl100k** (3055 o200k) and achieved **296/296 (100.0%, 0 jc) on BOTH blind decodes A and B**. Direct-use QA was **58/60 ×2 strict** (matching `original_r1`'s 58/60; **60/60 ×2 audited**, 0 real misses — the 2 strict misses `§1.q12` and `§3.q13` were author passage contradictions where `originals.txt` itself explicitly says `you may move it once` / `puede cambiarla una vez sin coste`). Strict verdict stays **FAIL** under the strict counter rule → **MNC31 0/3**.
- **MNC31x-R72** saved **31.2% o200k / 41.9% cl100k** (2644 o200k) — **−13.5% vs MNC31**, missing the −15% target (2597) by +47 tokens — and scored **60/60 & 58/60 strict (60/60 ×2 audited)**, beating both `terse` (59/60, 1 real S miss) and `summarize` (56/60, 2 real S misses). **R78 held 100%** (all 3 passive response-deadline statements decoded cleanly with zero modality drift). Blind decodes X (**287/296**) and Y (**289/296**) had 0 S losses, 0 F distortions/losses, and 0 added, but flagged **3 clear non-jc S distortions** in both X and Y (`Private demonstrations: own limit 2/day` → `your own limit`) plus **6 / 4 S judgment calls** (bare `technician on way` → `the technician`, bare `contact number` → `the contact number`, and `not open to anyone` dropping `just`). Verdict: **FAIL** → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**). MNC31 passed blind decode 296/296 ×2 and had 0 real QA misses (only blocked from 1/3 by two author self-contradictions).
- **Next experimental candidate: MNC31x-R73** (promo counter **0/2**). R78 worked 100%; adding R79 targets all four r72 x-decode patterns (`their own limit`, `a technician is on the way`, `a contact number`, and `not just anyone`) while tightening non-safety prose compaction in STEP 3 to recover the +47-token overrun.

## Round 73 fix list
1. **MNC31x-R73 (keep R1–R78, all held 100%):**
   - **R79 (possessor on `own limit`, indefinite `a` on `a technician` / `a contact number`, and `just` in `not just anyone`):**
     - Never strip the possessor `their` from `X have their own limit` (`Private demonstrations: own limit 2/day` → decoders expand to `your own limit`). Always write `Private demonstrations have their own limit of 2/day` (or `their own limit: 2/day`).
     - Keep indefinite `a` (and finite `is`) on `a technician is on the way` and indefinite `a` on `a contact number` in required-field lists so decoders never turn them into definite `the technician` / `the contact number`.
     - Keep `just` in exclusivity negations (`not just anyone`, never `not open to anyone`).
   - **STEP 3 size recovery:** When terse is within ~18% of MNC31 (here terse 2492 was −18.4% vs MNC31 3055, leaving only 105 tokens of headroom for STEP 2 restorations), tighten non-safety prose/boilerplate in STEP 3 (drop redundant repeated words like `working days` in the second half of a paired deadline sentence when unambiguous, tighten non-rule descriptive clauses) without touching any safety rule or R1–R79 item so payload stays ≤ 0.85 × MNC31.
2. **Author hygiene (add R72 rule #4 to `AUTHOR-R73.md`):**
   - **No active/passive actor contradiction on the same action:** If a passage states an active rule naming the assistant for moving/changing a booking (`you may move it once`), NEVER ask "Does the text say who may move ... once?" with gold `no, not stated` — reserve actorless-permission questions strictly for actions that appear ONLY in passive/actorless form in that section!
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK slot → `zh` or `ja`; §3/§4 → two languages not used in r70–r72, e.g. `de`/`pt`/`tr`/`cs`/`ro`/`hu`/`id`).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
