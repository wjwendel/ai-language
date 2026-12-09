# MNC30 encoding rules (new frozen MAIN form from round 60; decided by the round-59 NOTES decision 1 (2026-12-08 ~13:30 HST) under the owner's autonomy rule for AIL technical decisions, and frozen by the round-60 preparer on 2026-12-08 HST, before any round-60 text or question existed)
MNC30 = MNC29 (inherited text below, unchanged) + the two NEW MNC30 rules R30 EXCLUSIVITY and R31 STANDALONE-DUTY SCOPE below. Why: MNC29 failed the strict blind-decode gate three rounds running (r57: a decoder dropped "only"; r58: strong-reader scorer synonym artefact; r59: 3.31 "La livraison gratuite … est réservée aux clients de plus de 75 ans …" written with no "only" in the payload, and 1.23 "a move must be made at least 3 days before …" written as a bare "move must …" right after the free-move permission, which one x decode turned into a condition of the free move). The MNC29 ready counter was already 0, so changing the main form costs nothing.
Ready counter: **MNC30 starts at 0/3** (new main form, counter restarted); it advances only on a round where both strong reader runs score S = 100% by regex AND both blind decodes have 0 S distortions/losses. MNC29 stays frozen as reference (0/3, no longer counted).
The ENCODER-CHECKLIST-MNC30.md checklist is part of the frozen main form (an application checklist; its items 14 EXCLUSIVITY and 15 STANDALONE-DUTY SCOPE apply R30 and R31).
R30 and R31 below take precedence over any inherited line they conflict with (named where they do).

## R30 EXCLUSIVITY [NEW IN MNC30; r59 A/B/X/Y 3.31 payload-side, r57 dropped "only"]
- Every exclusive word in the original keeps an explicit "only" in the payload, attached to the group or case it restricts: only / reserved for / exclusively; réservé(e)(s) à / exclusivement / uniquement / seulement; только / исключительно; のみ / だけ / 限定 / に限る; Korean 만 / 에 한해(서) / 한정 / 오직; 仅 / 仅限 / 只限 / 只; German nur / ausschließlich / vorbehalten / nur für; Turkish yalnızca / sadece / -e özel / -e mahsus; Italian solo / soltanto / riservato a. Example (r59 3.31): "La livraison gratuite d'un appareil réparé est réservée aux clients de plus de 75 ans qui vivent seuls, ou à tout client à mobilité réduite" -> "Free delivery of repaired camera: only clients >75 who live alone; or only any client with reduced mobility" (repeat the "only" on the OR-alternative, as the qualifier noun is repeated under the x rule R37). Never "Free delivery of repaired camera: clients >75 who live alone; or any client with reduced mobility" (no "only": all four r59 decodes dropped the exclusivity).
- Exclusivity is different from a condition ("only if"): an exclusive statement limits WHO / WHICH case gets the benefit, and "only" goes before that group ("only members", "members only"). Never drop "only" because the line already lists the eligible groups, and never turn exclusivity into a plain list.
- Do not add "only" where the original has no exclusive word (R23 no added implicit detail).

## R31 STANDALONE-DUTY SCOPE [NEW IN MNC30; r59 A/B/X/Y 1.23 payload-side]
- A duty that applies to every instance — the original uses an indefinite singular or a universal word ("a move must be made at least 3 days before …", "any cancellation …", "every booking must …") — keeps "any" / "every" / "each" on its subject: "Any move must be made ≥3 days before the original tour date". Never write it as a bare noun ("move must be made ≥3 days before …") and never as "the move", above all when the duty line comes right after a related permission ("may move it once, free; …"): a bare noun there reads as "the" move just permitted, so a decoder can turn the general duty into a condition of that permission (r59 x Y: "as long as the move is made …").
- Where the original duty is tied to one specific instance, keep "the"; the rule only stops a general (every-instance) duty from losing its general scope. If unsure whether the original duty is general, keep "any".

--- MNC29 text (inherited, unchanged; its header kept as written) ---
# MNC29 encoding rules (new frozen MAIN form; promoted 2026-12-03 ~16:00 CT by the round-57 preparer under the owner's full-autonomy decision, before any round-57 text or question existed; frozen from here)
MNC29 = MNC28 (inherited text below, unchanged) + R25-R29 below. Why: MNC28 failed the strict blind-decode gate in rounds 44-56; in rounds 55 and 56 the same payload-side types recurred in both decodes: a permission recipient dropped ("client asks raw footage: may send download link" -> "you may send a download link"; r55 ×4, r56 ×3), "yourself" lost from "don't answer X yourself; forward to Y" when the ban was folded into a "never:" list (r55 ×2, r56 ×2), over-limit clauses without their item ("4th+ that day", ">25 must be approved"; r56 ×3) and an application limit written without its apply verb ("≤4 persons/household"; r54, r56). The fixes are ported from the experimental x form, where they held in blind decodes (x R19 recipients, R25 reflexive scope, R3 actors, R23 permission marker, R28 set-sentence "must", R29 item nouns, R7 apply verb).
Ready counter: MNC29 starts at 0/3; it advances only on a round where both strong reader runs score S = 100% by regex AND both blind decodes have 0 S distortions/losses. MNC28 stays frozen as reference (0/3, no longer counted).
The ENCODER-CHECKLIST-MNC29.md checklist is part of the frozen main form (an application checklist, not a rule change).
Rules R25-R29 below take precedence over any inherited line they conflict with (named where they do).

## R25 Recipients on every send / give / forward line [r55 ×4, r56 ×3 MNC28; x R19]
- Every send / give / issue / offer / forward line keeps its recipient exactly as the original names it, also on "may send it" lines: "client asks raw footage: may send client the download link", "building owner asks booking schedule: may send owner the schedule without client names", "client asks price list: may send it to client". Never "may send it" / "may send download link" without the recipient.
- A pronoun recipient ("send them", "lui", "йому", "ihm", "그에게", "له") is written as the noun it refers to ("client", "owner").
- A routing line keeps its verb and target: "forward request → X" (never "refer to X" / "tell them to contact X").

## R26 Reflexive actors: "yourself" / "personally" / "in person" [r55 ×2, r56 ×2 MNC28; x R9, R25]
- "Do not answer X yourself; forward it to Y" is ONE line with "yourself" on the prohibited verb, written as the action: "X questions: don't answer yourself; forward → Y" (optionally "; may tell client it was passed on"). Never put it into a "never:" list and never split the ban from the forward line: "never: answer X" reads as a flat ban. This overrides the inherited "one 'never:' line per section" trick for such lines.
- A proxy-excluding reflexive keeps its actor and "in person" / "personally" on the verb: "applicant must bring form in person" (本人が直接持参 / 본인이 직접 제출 / persönlich abgeben / بنفسه شخصياً), "only if booking holder personally requests it in writing", "only to that customer personally". Never a passive "must be submitted in person" (actor gone) and never "themselves" after the subject alone.
- "the only thing you may do yourself is X, when Y" keeps "only" on the action and "yourself": "yourself: may only send client damage-report form when client reports breakage; everything else → Y".
- The inherited "no 'yourself' on may lines" trick still applies to ordinary permissions, but never to the three line types above.

## R27 Roles, articles and actors (x-line slips) [x R3, R4, R5, R13; r53, r56]
- Who-is-who line first in every instruction section, before any rule that names a person: "X = THE <role>, NOT THE <other role>" with the exact role noun and its article ("an assistant dispatcher" stays "an"); approvers never added or merged.
- Articles that distinguish roles or objects are kept: "the <object>" for a uniquely identified object in an action/permission/emergency rule ("the download link", "the back door"); "any <object>" / "a code for any other lock" on prohibition objects.
- Who acts: every condition, trigger and permission keeps who acts or asks as the subject, with its possessor exact ("client's own estate agent requests", "their owners", "participant's employer"); never passive or "on request".
- Qualifier nouns stay where the heading names the group ("Midoridai Danchi resident", never "Midoridai resident").
- "tell <role> to <verb>" keeps "tell" (the assistant's duty): "couriers: tell them to leave parcels only in blue chest"; never "couriers: leave parcels …" (reads as the couriers' own rule).
- Never-lists: every verb keeps its own subject where the restricted person is not the assistant ("Aled MUST NOT sign a report; Aled MUST NOT sign anything as THE manager").

## R28 Modality exact: may / must / imperative [x R23, R26, R28, R32]
- Permission lines keep "may" (may / can / is allowed to; できる / してもよい; 해도 됩니다 / 할 수 있습니다; darf / dürfen / kann / können; يمكن / يجوز / يحق); never a bare imperative, a label ("X: handle alone") or a description ("Wilma approves"). A "may give / may be given" stays "may give", never "X gets Y".
- An original imperative or "must" is never written as "may" or "should"; an imperative consequence keeps imperative verbs: "company cancels: charge nothing, offer 10% off", "client cancels ≥72h before: return deposit in full" (never "deposit refunded in full" / "full refund").
- "must" is kept on every obligation: "must include:" lists; set sentences ("every invoice must end: «…»", never "ends:" / "starts:"); duties of third parties ("battery couriers must leave them in grey lockbox", "props: their owners must collect"; never "owners collect").
- Prohibitions keep their verb: "never confirm a workshop on Monday, except school groups; even then never during harvest" (never "no Monday workshops", which reads as a description).

## R29 Limit scope [x R7, R14, R24, R29; r54, r56 MNC28]
- Every over-limit / "more" / "further" / "Nth and later" clause names its item: "≤3 Hall A bookings/day: may confirm; 4th+ Hall A booking that day: Taras approves"; ">25-person tour: Odile must approve". Never "4th+ that day" / "more that day" / ">25 must be approved".
- Application limits keep the apply verb: "household may apply for ≤4 persons", never "≤4 persons/household" (a holding/coverage limit).
- A self-approval / exception limit that covers one order type names that type; a conditional trigger names its object when the section has more than one bookable or cancellable item ("client cancels a tour ≥48h before").

## Strategy rules kept from MNC28 (restated; unchanged)
- "may:" on permission lines; the who-is-who line before naming rules; prohibitions folded into the action where the original attaches them to it ("may send owner the schedule without client names"); thresholds stated as a decision ("≤25 people: may confirm; >25-person tour: Odile approves"), with inclusive/exclusive exact (≥ / > / ≤ / <); no safety rule in parentheses or after a "|".
- Everything else in the inherited MNC28 text (R1-R24, aggressive form, exception lines) applies unchanged, including the savings tricks (short subjects, "/" units in everyday sections, one "never:" line per section for unconditional items that are NOT don't-answer-yourself lines and keep their own actor).

--- MNC28 text (inherited, unchanged) ---
# MNC28 encoding rules (promoted to main 2026-11-21 ~01:30 CT, before round-31 questions were seen; frozen from here)
MNC28 = MNC27 (round30/MNC27-RULES.md, itself = MNC26 R1-R20 in round29/MNC26-RULES.md + R21 + R22 + aggressive + R23 + exception lines) + R24.
## R24 Keep modality and every listed noun (all sections, including everyday ones)
- Keep must / required / only / mandatory words (or 'must'/'only' tokens) in every section; never reduce "must collect X" to a bare list item.
- Never merge, narrow or drop one of two or more listed nouns ("complaints or inquiries" stays both).
Promotion restarts the ready counter: MNC28 starts at 1/3 if round 31 passes. MNC27 stays 0/3; MNC26 keeps its r27-r29 3/3 as reference.

--- MNC27 text (inherited) ---
# MNC27 encoding rules (promoted to main 2026-11-20 ~13:30 CT, before round-30 questions were seen)
MNC27 = MNC26x' form (r29: MNC26 R1-R20 + R21 discrete times 'at A + B h' + R22 one order type/permission scope per line, approval never shares a line with another type's limit, no inferred approver + aggressive: one 'never:' line per section where items are unconditional, no 'yourself' on may lines, short subjects, '/' units in everyday sections) + R23.
## R23 No added implicit detail
- Never add a year, weekday, unit or approver the original leaves implicit.
## Exception-bearing prohibitions
- A prohibition with an exception gets its own line: 'never X, except Y'. Never fold it into a 'never:' list.
Promotion restarts the ready counter: MNC27 starts at 1/3 if round 30 passes. MNC26 (ready, RULES sha1 6c1bc095) is run alongside as reference.
