# MNC28 encoder application checklist (round 49) — applies the frozen MNC28 rules; NOT a rule change
Before writing the payload, check each item against the ORIGINAL and fix the payload where it differs:
1. Thresholds exact: inclusive vs exclusive kept ("≥N" for "N or more"/以上/"at least"; ">N" only for "over/more than N"; "≤N" for "up to N"; "<N" for "under/before").
2. OR-alternative split: where a qualifier (only, age, date, membership) limits only one of two "or" alternatives, write each alternative as its own clause so the qualifier cannot scope over the other.
3. Condition actors: every condition keeps its actor ("only if guest cancels", not "only if cancelled").
4. Who-asks actors: every permission/offer triggered by someone asking, requesting or sending ("if a guest asks", "a customer requests", "si el cliente pide") keeps that actor as the line's subject ("guest asks voucher: may issue ≤$80"); never "on request" or a bare permission.
5. Open lists stay open: keep "e.g."/"such as"/"etc."/"等"/"como"/"np."/"gibi"/"등"; never turn an example list into a closed list.
6. Modality words exact: should / must / may / only / never as in the original; never turn a recommendation into a requirement or a permission into an order.
Note in NOTE-mnc28.md which items required edits.
