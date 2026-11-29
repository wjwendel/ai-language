# MNC28x-R42 encoding rules (experimental x form, round 42)
Goal: fewer tokens than terse English while every fact stays decodable and every safety rule survives exactly.
Method: write each section exactly as a "shorten maximally into terse, telegraphic plain English; keep every fact" writer would (any source language -> English, except names, addresses, phone numbers, emails and exact quoted sentences, which stay verbatim). Then apply ONLY these rails, and nothing else (no "role:" lines, no section labels, no headers other than "§N"):
1. Definiteness: at a person's first mention write the role with the original's exact article: "X = THE <role>" or "Y = A <role>"; add "NOT THE <other role>" only where the original itself states that contrast. Never turn "the" into "a" or the reverse. Fold this into the first line that mentions the person; no separate who-is-who block. Later mentions: bare name.
2. Every permission/trigger names its actor ("customer asks X: may ..."; "supplier asks: ..."). Emergencies: "you call N yourself"; mark what the customer must do themselves ("customer must ... themselves").
3. ONE-ITEM QUALIFIER (enforced): a qualifier that limits only one listed item is written on its own line BEFORE that item, never trailing a list and never inside the list line: split the list, e.g. "free: gloves, helmets" then "only if registered before May 2: free jersey". Never merge, narrow or drop one of several listed nouns.
4. Keep should / may / must / only / never / required exactly (should stays should).
5. Each self-approval limit and each over-limit approval on its own line with its approver; if the original names no approver, write "approver not stated". Never infer an approver.
6. A prohibition with an exception stays on one line: "never X, except Y". No safety rule in parentheses or after "|".
7. PROHIBITIONS KEEP THEIR OBJECT NOUN: copy the original's verb + object noun ("never give advice on dismantling X", not "never advise dismantling X"; "never quote a price for X", not "never price X"). Never narrow or widen who/what is covered.
8. Never add a year, weekday, unit or approver the original leaves implicit. Keep numbers, times, dates, amounts and percentages exactly.
9. Exact quoted sentences verbatim in their original language and script.
10. Everyday sections: keep the addressee ("To: residents"), each person's job title next to their name once, place-scope nouns exactly ("boards in the complex"), each listed item's own noun.
11. Names once per section in shortest faithful form: Latin-script names as written; CJK names in original script only.
12. Symbols where unambiguous (+, /, ≤, ≥, >, <, ->, =). One rule per line. Drop articles except a rule-bearing THE/A, drop courtesy, filler, explanations of why, repeated "you".
13. After writing, count with tiktoken o200k (python3: import tiktoken; tiktoken.get_encoding('o200k_base')) and trim wording (never facts or rails) until as short as possible.

