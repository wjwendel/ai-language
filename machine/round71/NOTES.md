# Round 71 — NOTES (2026-12-23)

## What happened
- Fully blind round 71 completed on **en/ja/nl/sv** (60 questions: 49 S / 11 F, 8 hop2; seal `5ee70c04…` verified; all 7 texts hashed before unsealing). **Round 71 author regex hygiene eliminated all author regex bugs** — original, MNC31 ×2, MNC31x-R71 ×2, terse, and summarize all scored **60/60 (100.0%) strict**.
- **MNC31 (frozen main)** saved **16.5% o200k / 29.2% cl100k** (2886 o200k) and scored **60/60 ×2 strict**. Blind Decode B was **196/196 (100.0%, 0 jc)**, while Blind Decode A was **190/196** (dropped `yourself` on 3 complaints rules and omitted `approver not stated here` on 3 over-limit rules — decoder-A omissions since B recovered all 6). Strict verdict: **FAIL** → strict ready counter stays **MNC31 0/3**.
- **MNC31x-R71** hit **2432 o200k (29.6% saved vs original; 40.1% cl100k)** — **−15.7% vs MNC31**, beating the −15% target (2453) by 21 tokens — and scored **60/60 ×2 strict**. **R77 held 100%** (explicit `to them` on all 3 conditional send permissions; Swedish `fastighetsskötare` fixed from terse's `property manager` to `property caretaker`). Both blind decodes X and Y kept **195/196 (99.5%)** with **0 non-jc S distortions, 0 S losses, 0 F distortions/losses, 0 added**, and **only 1 identical S judgment call** (`3.12`: terse's verbless passive `Questions answered within 2 working days` was expanded to `Questions must be answered within 2 working days`). Strict verdict: **FAIL** (1 S jc) → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Next experimental candidate: MNC31x-R72** (promo counter **0/2**). MNC31x-R71 came within a single 1-token finite verb (`are`) of a 100% clean blind decode while hitting −15.7% below MNC31 and 60/60 ×2 strict direct-use QA. Adding R78 (keep finite `are`/`is` on passive service-statement deadlines) directly targets the sole remaining decode flag.

## Round 72 fix list
1. **MNC31x-R72 (keep R1–R77, all held 100%):**
   - **R78 (finite `are`/`is` on passive service-statement deadlines):** When the original has a passive statement about a response/processing deadline (e.g. Dutch `Vragen worden binnen 2 werkdagen beantwoord`, Swedish `Frågor besvaras inom 2 arbetsdagar`, German `Fragen werden innerhalb von 2 Werktagen beantwortet`), NEVER leave terse's verbless passive (`Questions answered within 2 working days`). Restore finite `are`/`is` (`Questions are answered within 2 working days`, +1 token) so blind decoders keep it as a statement instead of expanding the bare participle into `must be answered`.
2. **Author regex hygiene (keep R71 rules):** zero regex bugs in r71 — keep all 3 rules in `AUTHOR-R72.md`.
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK slot → `ko` or `zh`; §3/§4 → two languages not used in r69–r71, e.g. `es`/`pl`/`tr`/`cs`/`ar`/`id`/`ro`/`hu`).
5. **7B harness:** still unfixed; keep 7B skipped until `tools2/run7b.py` sends per-section prompts.
