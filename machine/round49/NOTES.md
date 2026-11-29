# Round 49 notes (2026-11-29)
## What happened
- Fully blind round (en/zh/pt/pl, 58 q, 46 S / 12 F), sealed until all texts were hashed. MNC28 main frozen (f70a3563) with an encoder application checklist; MNC28x-R49 added who-asks actors as line subject and kept open-list markers.
- Strong reader: original 58/58; MNC28 58/58 and 56/58; x 55/58 and 58/58; terse 55/58 ×2; summarize 55/58; LLMLingua-2 0.66 51/58, 0.5 43/58. Savings (o200k): MNC28 30.3%, x 40.4%, terse 41.4%, summarize 31.5%, LL 34.0% / 49.2%.
- Who-asks actors (the r48 failure) now survived in both MNC28 and x payloads (of the 12 answers to the three actor questions across the four MNC28/x runs, 7 gave the right answer with reasoning and 5 were a bare "not stated" scored as misses); terse and summarize still lose them ("yes" on both voucher questions in all three runs).
- The scored misses of MNC28 r2 and x r1 are a **scorer-format artefact**: a bare "not stated" fails unless the gold says "not stated". Payload was intact; strict result stays a FAIL (no overrides). MNC28 decodes were perfect twice (215/215).
- x decodes were not faithful: 12 and 14 S distortions — definite/indefinite scope ("a code for an aviary" → "the aviary code"), "may never sign" → "never signs", role negation "not the workshop manager" → "not a manager", actor losses, and "maiores de 16" made inclusive (judge flagged two as judgment calls).
- **Ready counter: MNC28: 0/3** (r49 strict fail; r48 also failed).
## Next-round fix list
1. **Scorer/gold (author side, applied only to future rounds, not retroactively):** accept a bare "not stated" when the gold is a "may the assistant do X on its own?" → "no (covers only <actor>)" question; or require authors to put "not stated" in gold alternatives. Re-score r49 only as an addendum, never replace the strict numbers.
2. **x definiteness/role identity (rules change → MNC28x-R50):** keep "a/the" distinctions for objects of prohibitions ("a code for an aviary" ≠ "the aviary code"; "a warehouse of the atelier"); keep role negations with the exact role noun ("NOT the workshop manager", not "not a manager"); keep "may never" as a prohibition ("MUST NOT"/"never" imperative, not descriptive); keep "In this inbox"-type definition scopes; keep possessor/actor ("the student's own parent", "someone from the atelier", "a person injured by a bird"); keep "approve" vs "handle"; keep "easily".
3. **Thresholds ("maiores de N", "older than N" in pt/es/it):** encode as an explicit ">16" (exclusive) or "≥16"; the decoder must not rewrite exclusive wording as "N and over". Add a test question at exactly N.
4. **Judge prompt:** have the judge classify "descriptive instead of prohibitive" separately from changed rules, and mark judgment calls explicitly.
5. **Keep** the should: label, OR split, who-asks subject, open-list markers (all worked this round).
6. **Round 50:** fully blind, rotate languages en / ja / it / uk; keep boundary, OR-alternative, who-asks and bare-"not stated" blocks.
7. **7B:** r49 queue running; score it with `ANS=answers_7b/keep python3 ../tools2/score.py .` after it finishes (also r48 already scored). Bench-v1 on main and x still pending.
