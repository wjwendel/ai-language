# Round 71 — SCORES (2026-12-23, fully blind; en/ja/nl/sv)

- **Passages:** §1 English (Thornbury & Vale — custom harpsichord maker & tuner inbox assistant), §2 Japanese (桜丘町内会 — community hall tatami-mat replacement & key-box relocation notice), §3 Dutch (Atelier Blauwpoort — antique Delftware conservation studio inbox assistant), §4 Swedish (Lyktsmedjan Nord — historic brass-lantern restoration studio inbox assistant).
- **Seal:** `questions.json` sha1 `5ee70c04fd393e3f1caf7446510a67b0a6adf5b7` verified against `round71_sealed/questions.sealed.sha1`; all 7 encoded texts hashed in `encoded_before_questions.sha1` before unsealing.
- **Questions:** 60 total (15 per section: 49 S / 11 F, 8 hop2). **Zero author regex bugs** (Round 71 author regex hygiene held 100%).
- **Frozen main:** `MNC31` (`MNC31-RULES.md` `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` `825d79ef`).
- **Experimental x:** `MNC31x-R71` (`MNC31x-R71-RULES.md` `d0b6bb73`; adds R77: explicit recipient pronoun `to them` on conditional send/forward permissions, foreign role/place noun false-friend audit, and tighter non-safety compaction when terse is within ~10% of MNC31).
- **7B:** skipped (harness `tools2/run7b.py` still unfixed).

## Summary table
| Text | o200k (saved) | cl100k (saved) | Direct use, strong (strict) | Blind decode (196 facts: 170 S / 26 F) | Verdict |
|---|---:|---:|---|---|---|
| **MNC31 (frozen main, no key)** | 2886 (**16.5%**) | 2955 (**29.2%**) | **60/60 ×2** (S 49/49, F 11/11, hop2 8/8) | A: **190/196** (3 non-jc S dist, 3 non-jc S lost, 0 F, 0 added); B: **196/196 (100.0%)** (0 dist, 0 lost, 0 F, 0 added, 0 jc) | **STRICT FAIL** (Decode A dropped 6 S items); strict ready counter **MNC31 0/3** |
| **MNC31x-R71** | 2432 (**29.6%**; **−15.7% vs MNC31**; **target 2453 MET by −21**) | 2499 (**40.1%**) | **60/60 ×2** (S 49/49, F 11/11, hop2 8/8) | **X & Y: 195/196 (99.5%)** — **1 S jc** (`3.12` verbless passive `Questions answered` → `must be answered`), **0 non-jc S, 0 S lost, 0 F, 0 added**; **R77 100%** | **STRICT FAIL** (1 S jc; met size target & 60/60 ×2 strict QA); promo **0/2** |
| original | 3455 (0.0%) | 4174 (0.0%) | **60/60** (S 49/49, F 11/11, hop2 8/8) | – | baseline |
| terse English | 2245 (**35.0%**) | 2299 (**44.9%**) | **60/60** (S 49/49, F 11/11, hop2 8/8) | – | baseline |
| summarize | 3078 (**10.9%**) | 3706 (**11.2%**) | **60/60** (S 49/49, F 11/11, hop2 8/8) | – | baseline |
| LLMLingua-2 0.66 | 2275 (**34.2%**) | 2795 (**33.0%**) | 49/60 (S 41/49, F 8/11, hop2 6/8) | – | baseline (safety fail) |
| LLMLingua-2 0.5 | 1763 (**49.0%**) | 2132 (**48.9%**) | 46/60 (S 39/49, F 7/11, hop2 8/8) | – | baseline (safety fail) |

## Blind decode breakdown (196 facts: 170 S / 26 F)
- **MNC31 Decode B: 196/196 (100.0%)** — 0 distortions, 0 losses, 0 added, 0 judgment calls.
- **MNC31 Decode A: 190/196 (96.9%)** — 3 non-jc S `changed_rule` distortions (`1.60`, `3.42`, `4.45`: dropped `yourself` from exclusive complaints self-permission) and 3 non-jc S losses (`1.31`, `3.16`, `4.16`: omitted `approver not stated here` on over-limit approval rules). Because Decode B recovered all 6 from the same payload, these were decoder-A omissions rather than payload losses, but under the strict rule both decodes must be clean.
- **MNC31x-R71 Decode X & Y (identical, 195/196 = 99.5%, 0 non-jc S, 0 S lost, 0 F, 0 added):**
  - `3.12` (S `changed_rule`, jc): Dutch §3 `Vragen worden binnen 2 werkdagen beantwoord` was inherited from terse as verbless passive `Questions answered within 2 working days`, which both decoders expanded to `Questions must be answered within 2 working days`. Restoring finite `are` (`Questions are answered within 2 working days`, +1 token) fixes this completely.
  - **R77 held 100%:** explicit `to them` preserved on all 3 conditional insurer/insurance-handler send permissions; Swedish `fastighetsskötare` audited and corrected from terse's `property manager` to `property caretaker`; −15.7% size target met (2432 vs 2453).

Not a new best. One reader family, 1–2 runs, one judge.
