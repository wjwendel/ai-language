# Round 61 notes (2026-12-09)
What happened: the Dec 8 run died at the weekly reset during author retry2, breaking the question seal. The 2026-12-09 push re-ran only a targeted author pass (fresh helper) to fix §1.q3 and the courier question, resealed the questions before any encoder ran, then ran Phases 2-8 as in rounds 56-60 (fresh no-context helpers for every role).

- MNC30 held its two own rules (no exclusivity or every-instance-duty distortion in either decode) but the r60 added-actor-on-passive family (s4-33) came back: Italian "si può …" and Polish "można …" impersonal permissions decoded with an actor ("You may …", "Visitors may …"); 4.32 was not a judgment call. No contact-line, recipient, "yourself", over-limit, third-party "must" or who-asks failure recurred in the MNC30 decodes. Tokens: 25.5% saved (r60: 24.9%), +372 over terse.
- Item (hh) synonyms: no actor/role miss was scored wrong only for a synonym this round. New artefact type instead: a "required" gold whose accept regex lacked "mandatory" (§3.q4; even the original's reader missed it).
- MNC30x-R61: 2308 o200k vs target 2247 (missed by 61, 12.7% below MNC30). R42-R46 did not remove the passive-actor family (X/Y 2.2, 2.18, 4.30, 2.14); R37-type qualifier-noun drop (2.26) and over-limit noun drop (3.12) appeared. Per-R-item costs: NOTE-mnc30x.md (STEP 2 total +148). Does not count toward promotion (0/2).

## Fix list for r62+
1. Keep MNC30 frozen (byte-identical); counter 0/3.
2. Next push item is the stress benchmark (machine/bench/bench-v2-stress/): weight it toward impersonal/passive permissions in several languages (Italian si può, Polish można, Chinese 可以 without subject), plus the other r56-r61 families.
3. Author/checker: "required/mandatory" golds must accept mandatory|obligatory|compulsory|required and the original-language words; check_author.py should flag a must-vs-optional question whose accept regex lacks "mandatory". r59-hh: ignore "who" in a relative clause ("a customer who …") to avoid the §1.q10 false positive.
4. x R62: an explicit "impersonal permission stays impersonal" line with an example per language ("one may / it is allowed to"), keep qualifier nouns on eligibility groups, keep the limiting noun on over-limit rules; recover the cost target.
