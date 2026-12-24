# Round 73 — NOTES (2026-12-23)

## What happened
- Fully blind round 73 completed on **en/zh/de/tr** (60 questions: 47 S / 13 F, 9 hop2; seal `df520b62…` verified; all 7 texts hashed before unsealing).
- **MNC31 (frozen main)** saved **13.9% o200k / 29.2% cl100k** (3079 o200k), scored **57/60 ×2 strict (60/60 ×2 audited**, 0 real misses; all 3 strict misses were pure author regex bugs: `parcel locker` vs `parcel box` on §3.q10 [same miss on `original_r1` 59/60] and `no, no actor is named` missing `actor` in `accept` on §1.q8 & §3.q6), and decoded **240/243 (98.8%) on both A and B** with **0 non-jc S, 0 lost, 0 F** (3 S jc on implied requester-recipient; B had 1 minor duplicate §2 title). Strict verdict: **FAIL** → **MNC31 0/3**.
- **MNC31x-R73** was a major step forward:
  - Saved **27.7% o200k / 40.2% cl100k** (2586 o200k) — **−16.0% vs MNC31**, **MEETING the ≤2617 target by −31 tokens**!
  - Direct-use QA: **59/60 (r1) & 57/60 (r2) strict (60/60 ×2 audited**, 0 real misses), beating `terse` (56/60, 2 real misses), `summarize` (58/60, 2 real S misses), and LLMLingua-2 0.66/0.5 (50/60, 43/60).
  - **R78 held 100% AND R79 held 100%** (zero distortions on passive deadlines, `their own limit`, `a technician is on the way`, `a contact number`, or `not just anyone`).
  - Blind decodes X (**239/243, 98.4%**) and Y (**237/243, 97.5%**) had **ZERO non-jc S distortions, ZERO non-jc F distortions, ZERO lost facts, and ZERO added content on BOTH runs** — only 3/4 S jc and 1/2 F jc!
  - Strict verdict stays **FAIL** under the strict gate (strict QA < 60/60 from the 3 author regex bugs + 3/4 S jc) → promo counter **0/2**.

## Decision (autonomous, technical)
- **Keep MNC31 frozen as main** (`ccdaa8cf` / `825d79ef`, strict ready counter **0/3**).
- **Advance experimental candidate to MNC31x-R74** (promo counter **0/2**): R79 eliminated 100% of r72's non-jc distortions AND hit the −15% size target (−16.0%). Adding tiny **R80** targets the 3 remaining decoder judgment calls (`the copy` / `the condition report`, singular `a progress photo`, verbless `Inquiry window:`) while fixing the 2 author regex bugs in `AUTHOR-R74.md`.

## Round 74 fix list
1. **MNC31x-R74 (keep R1–R79, all held 100%):**
   - **R80 (definite `the copy` / `the condition report`, singular `a progress photo`, verbless §2 contact label):**
     - On conditional insurer copy-forwarding rules, keep definite `the copy` and `the condition report` (never downgrade to `a copy` / `a condition report`).
     - Keep singular `a progress photo` when original is singular (do not pluralize).
     - Keep §2 verbless contact labels explicitly verbless (`Inquiry window: ...`) so decoders don't expand them into `Inquiries may be made at ...`.
2. **Author regex hygiene (`AUTHOR-R74.md`):**
   - On "Does the text say who may …?" questions, ALWAYS include `no (one|actor|person) (is )?named` in `accept`.
   - On translated concrete nouns in foreign-language QA (e.g. German `Paketfach`), accept common English synonyms (`parcel[\s-]?(box|locker|compartment)`).
   - Never put `^\W*(the )?(customer|client)\b` in `reject` when the right answer can start with `"the client's own insurer"` (use negative lookahead `(?!'s)`).
3. **MNC31 stays frozen** (`ccdaa8cf` / `825d79ef`, strict counter 0/3).
4. **Languages:** rotate (§2 CJK → `ja` or `ko`; §3/§4 → two languages not used in r71–r73, e.g. `fr`/`it`/`cs`/`ar`/`ro`/`hu`/`id`).
5. **7B harness:** still skipped until `tools2/run7b.py` is fixed.
