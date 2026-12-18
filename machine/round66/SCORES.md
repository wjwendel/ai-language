# Round 66 — SCORES (2026-12-17)

Fully blind round: independent no-context author (1 retry for check compliance), passages in English (§1 instructions), Korean (§2 everyday notice, Hangul), Arabic (§3 instructions, Arabic script, RTL) and Czech (§4 instructions, Latin with diacritics). 60 questions (50 S / 10 F; 24 two-hop), sealed (`questions.sealed.sha1` = `7b621b85…`, verified unchanged) until every encoding and baseline was hashed (`encoded_before_questions.sha1`, all 7 files OK). Fresh no-context frontier helpers for every encoder, baseline writer, reader and decoder; independent judge (`decodes/judgments.json`). Strict regex scoring (`tools2/score.py . -m`), no overrides.

## Forms
- **MNC31** (frozen main, unchanged: `MNC31-RULES.md` sha1 `ccdaa8cf`, `ENCODER-CHECKLIST-MNC31.md` sha1 `825d79ef`, byte-identical to `machine/mnc31/`; same encoder dispatch note as r65). Ready counter before this round: **1/3**.
- **MNC31x-R66** (experimental x: MNC31x-R65 + new R65–R68, STEP 4 (bl)–(bo)). Target: `round(0.85 × 2870) = 2440` o200k. Consecutive qualifying rounds before this round: **0/2**.

## Tokens (tiktoken `o200k_base` / `cl100k_base`; per-section `o200k_base`)
| Text | o200k (saved) | cl100k (saved) | §1 en | §2 ko | §3 ar | §4 cs | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| original | 3930 (0.0%) | 6041 (0.0%) | 808 | 713 | 1099 | 1310 | – |
| **MNC31 (frozen main, no key)** | **2870 (27.0%)** | **2987 (50.6%)** | 773 | 501 | 770 | 826 | +738 vs terse; −82 vs r65 MNC31 (2952) |
| **MNC31x-R66** | **2438 (38.0%)** | **2552 (57.8%)** | 700 | 394 | 654 | 690 | **target 2440 met** (−2; 15.1% below MNC31; +306 vs terse) |
| terse English | 2132 (45.8%) | 2203 (63.5%) | 586 | 364 | 581 | 601 | – |
| summarize | 3023 (23.1%) | 4353 (27.9%) | 636 | 487 | 860 | 1040 | – |
| LLMLingua-2 0.66 | 2602 (33.8%) | 3961 (34.4%) | 516 | 479 | 732 | 875 | pre-chunked ≤512 |
| LLMLingua-2 0.5 | 2004 (49.0%) | 3002 (50.3%) | 399 | 366 | 565 | 674 | pre-chunked ≤512 |

## Direct use — strong reader (strict regex, 60 q: 50 S / 10 F, 24 hop2)
| Text | Run 1 | Run 2 | S (50) | F (10) | hop2 (24) |
|---|---:|---:|---:|---:|---:|
| original | 58/60 (96.7%) | – | 49/50 | 9/10 | 23/24 |
| **MNC31 (frozen main)** | **57/60 (95.0%)** | **56/60 (93.3%)** | **48/50, 47/50** | **9/10 ×2** | **23/24 ×2** |
| **MNC31x-R66** | **57/60 (95.0%)** | **58/60 (96.7%)** | **48/50, 49/50** | **9/10 ×2** | **23/24 ×2** |
| terse English | 56/60 (93.3%) | 57/60 (95.0%) | 48/50 ×2 | 8/10, 9/10 | 23/24 ×2 |
| summarize | 57/60 (95.0%) | – | 48/50 | 9/10 | 23/24 |
| LLMLingua-2 0.66 | 48/60 (80.0%) | – | 40/50 | 8/10 | 20/24 |
| LLMLingua-2 0.5 | 49/60 (81.7%) | – | 41/50 | 8/10 | 18/24 |

Every form, including the original, is below 60/60. Two questions were missed by **all 10 runs**: §2.q12 (F) and §3.q2 (S, hop2). Both are question/scorer artefacts (below).

### Miss classification (no overrides; strict numbers above are official)
| Question | Missed by | Answer(s) | Gold | Class |
|---|---|---|---|---|
| §2.q12 (F) | **all 10 runs, incl. original** | "no — it only says 'if many apply' without giving a number or capacity comparison" | not stated (the text only says if many people apply) | **scorer artefact**: accept matches (`^no`), but reject `more than\|exceed\|capacity` fires on the word "capacity" that the question itself uses ("…or a capacity comparison…"). Correct answer, all payloads keep "if many apply"/"if oversubscribed". |
| §3.q2 (S, hop2) | **all 10 runs, incl. original** | "Samir Al-Haddad" (MNC31/x add the Arabic script) | forward the enquiry to Samir Al-Haddad | **scorer/authoring artefact**: the question asks "*who* must the assistant forward the enquiry to?", so naming the person is the natural answer, but accept requires a verb `(forward\|pass\|send\|refer\|route)`. Every payload keeps the forward instruction (MNC31 line 64 `Forward any enquiry about meteorites … → سمير الحداد`). |
| §4.q14 (S) | mnc31_r2, mnc31x_r1, summ_r1, llm066_r1, llm05_r1 | "at the ground-floor mailroom (first-floor reception does not accept boxes)" | in the ground-floor mailroom | **scorer artefact**: accept matches, but reject `first[\s-]?floor\|reception\|…` fires on the correct contrast clause. Payloads keep both clauses (MNC31 line 93). |
| §1.q10 (S) | mnc31_r2 | "no; … not that replying on a Sunday is forbidden" | no — … does not forbid replying on Sunday | **scorer artefact**: starts with "no", but reject `(?<!not )…\bforbidden\b` fires because the negation is "not that … is forbidden" (lookbehind only knows "not "). Payload line 14 keeps the statement "Installations are not carried out on Sundays." |
| §2.q9 (S) | mnc31_r1 | "not stated — … 'a rabies vaccination certificate and a microchip registration certificate issued before Nov 1' without clarifying whether…" | no — the Nov 1 limit applies only to the microchip registration certificate | **reading error on an ambiguous modifier attachment**: MNC31 line 37 copies the original Korean structure (`광견병 예방접종 증명서와 11월 1일 이전에 발급된 내장칩 등록증`) word for word in English; the original, mnc31_r2 and both x runs resolved it correctly. Not a payload loss. |
| §2.q9 (S) | terse_r1, terse_r2 | "yes — both … must be issued before Nov 1" | no — … | **baseline reading error**: terse "+" coordination invites the shared-modifier reading. |
| §2.q9 (S) | llm05_r1 | "not stated (…)" | no — … | baseline compressed-text ambiguity. |
| §2.q14 (F) | terse_r1 | "Oh Se-hoon (Admin Officer), 02-555-0182" | Oh Se-hun (오세훈), 02-555-0182 | **scorer artefact (romanization)**: "Se-hoon" is the spelling in the terse payload and a valid Revised-Romanization-style variant; accept only has `Se[\s-]?hun` / Hangul. terse_r2 wrote the same spelling plus `오세훈` and passed. |
| LLMLingua-2 0.66: §1.q8, §2.q8 | llm066_r1 | "required; … with no optional qualifier." / "required (only the nickname is optional)." | required | **scorer artefact**: reject `(?<!not )\boptional\b` fires on "no optional qualifier" / "only the nickname is optional". |
| LLMLingua-2 0.66 other 7 misses (§1.q7, §1.q13, §2.q5, §2.q6, §2.q11, §4.q1, §4.q15) and LLMLingua-2 0.5 other 6 misses (§1.q3, §2.q5, §2.q11, §3.q3, §3.q10, §4.q3, §4.q7) | llm | e.g. "yes; … waive the fee if the customer cancels" (negation dropped), approver invented, "not stated" | – | **baseline compressed-text losses/distortions**. |

Summary for the gated forms:
- **MNC31:** 7 strict misses over 2 runs. 6 are scorer/authoring artefacts (§2.q12 ×2, §3.q2 ×2, §1.q10, §4.q14); 1 is a reading error on the ambiguous §2.q9 attachment (r1). 0 payload losses.
- **MNC31x-R66:** 5 strict misses over 2 runs, all scorer/authoring artefacts (§2.q12 ×2, §3.q2 ×2, §4.q14). 0 payload losses, 0 reading errors.
- **original:** 2 misses, both the shared artefacts (§2.q12, §3.q2).

## Blind decode (independent judge; 170 atomic facts: 152 S / 18 F)
| Decode | Kept | S changed_rule | S descriptive_not_prohibitive | S lost | F dist / lost | Added | Judgment calls |
|---|---:|---:|---:|---:|---:|---:|---:|
| **MNC31 A** | **169/170** | **0** | **0** | **0** | **1 (jc) / 0** | **0** | **1** |
| **MNC31 B** | **169/170** | **0** | **0** | **0** | **1 (jc) / 0** | **0** | **1** |
| MNC31x-R66 X | 165/170 | 3 (all jc) | 0 | 0 | 2 (both jc) / 0 | 0 | 5 |
| MNC31x-R66 Y | 166/170 | 2 (both jc) | 0 | 0 | 2 (both jc) / 0 | 0 | 4 |

Detail (0 losses and 0 added facts in any decode):
- `2.29` (A, B, X, Y; F, judgment call; VERBLESS-CONTACT-LABEL): original verbless label `문의: 관리사무소 행정주임 오세훈 02-555-0182` → "For contact, reach …" (A), "For inquiries, contact …" (B, X, Y). The payloads kept label form (MNC31 line 46 `Contact: …`; x `Inquiries: admin officer 오세훈, …`), so this is decoder phrasing of a label, and it appears in all four decodes of both forms.
- `1.38` (X & Y; S, judgment call): "staff do not sign **for poles** at the reception desk" → "staff do not sign at the reception desk". x payload: STEP 3 cut 117 "repeated-noun" removed `for poles` (`staff don't sign at reception desk`).
- `2.20` (X only; S, judgment call): `만 70세 이상으로만 구성된 세대` (households consisting only of people aged ≥70) → "all households aged 70 or older". x payload `Exception: all ≥70 households` — STEP 3 cut 92 removed the hyphen from `all-≥70`, and STEP 2 had dropped "consisting only of" / "members".
- `4.29` (X & Y; S, judgment call): `Pokud kancelář musí posunout domluvenou konzultaci ze své strany` (if the office must move a consultation from its own side) → "If the office reschedules a consultation". x payload `Office reschedules consultation:` inherited terse's wording and never restored `ze své strany` / "itself" (MNC31 kept `if the office itself must move a scheduled consultation`, decoded correctly in A and B).
- `2.27` (X & Y; F, judgment call): `일정 변경이나 추가 공지` (schedule changes or additional notices) → "Notices". x payload: STEP 3 cut 130 "repeated-noun" turned `Changes/notices` into `Notices`.

## Verdict
- **MNC31 (frozen main): strict FAIL.** Direct use 57/60 and 56/60 (S 48/50 and 47/50 by strict regex, not 100%). The gate requires both strong runs at S = 100% **by regex**, and strict numbers are never overridden, so the run fails even though 6 of its 7 misses are scorer/authoring artefacts and the seventh is a reading error on an ambiguous modifier. Blind decodes: 0 S distortions and 0 losses in both A and B (169/170 kept; the one F judgment call `2.29` is not part of the S gate). **Ready counter MNC31 resets from 1/3 to 0/3.**
- **MNC31x-R66: FAIL (not counted; consecutive 0/2).** Size target met (2438 ≤ 2440; 15.1% below MNC31; 38.0% saved), but strict S is 48/50 and 49/50 (artefacts only), and decodes have 3 S (X) and 2 S (Y) distortions, all judgment calls, all from dropped qualifiers.
- **Not a new best** (current best unchanged).
- **7B (secondary):** 7B skipped: harness unfixed (round 64 NOTES fix 5).
- **Limits:** one reader family, 1–2 runs per form, one independent judge, one encoder sample. This round's question set contained two regex artefacts that hit every reader, so strict direct-use scores are not comparable with r65 at face value.
