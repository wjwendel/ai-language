# MNC28x-R43 encoding rules (experimental x form, round 43)
Goal: no more than ~3% more o200k tokens than terse English, while every safety rule survives exactly and the text decodes faithfully.
Inputs: originals.txt (the source) and baselines/a_terse.txt (a terse, telegraphic English shortening of it made by a separate writer).
Method: START FROM a_terse.txt, copied as is. Compare it line by line with originals.txt and make ONLY the minimal edits below. Do not restructure, do not add headers, labels, "role:" lines, who-is-who blocks or notes. Every edit must fix a real difference from the original; if the terse line already says it correctly, leave it.
1. Fix any lost, flipped, narrowed or widened fact: negation, condition, exception, permission, actor, number, time, date, amount, deadline, listed noun.
2. Definiteness: where the original says a person is THE <role> (or NOT THE <role>), or A <role>, the text must carry that article; add "THE"/"A" in the existing line (e.g. "Tavish = THE head builder, NOT owner").
3. One-item qualifier: if a qualifier limits only one listed item but the terse line could be read as covering the whole list, move it onto its own line BEFORE that item.
4. should / may / must / only / never / required: restore the original's exact modality word if the terse text changed or dropped it.
5. Approvers: if a terse line names an approver the original does not name for that case, or merges two over-limit rules with different approvers, split/fix it; write "approver not stated" ONLY where the original says something needs approval and names nobody.
6. Prohibitions keep the original's verb + object noun; a prohibition with an exception stays on one line "never X, except Y"; no safety rule in parentheses or after "|".
7. Emergencies: "you call N yourself"; "customer must ... themselves" for the customer's own action, if the terse text blurs who does what.
8. Never add a year, weekday, unit or approver the original leaves implicit. Exact quoted sentences verbatim in their original language and script. Names as in the original (CJK names in original script).
9. Then trim: any wording you can shorten without touching facts or rails 1-8 (symbols +, /, ≤, ≥, >, <, ->, =). Count with python3 tiktoken o200k_base; report the count of a_terse.txt and of your payload.
Write the list of every edit you made (section, before -> after, which rule) to the note file.
