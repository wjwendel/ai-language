# NOTE-mnc31 (round71, MNC31 encoder)

## Files opened
- /workspace/jordan-context/ailang/machine/round71/dispatch/enc_mnc31.txt
- /workspace/jordan-context/ailang/machine/round71/MNC31-RULES.md
- /workspace/jordan-context/ailang/machine/round71/ENCODER-CHECKLIST-MNC31.md
- /workspace/jordan-context/ailang/machine/round71/originals.txt
No other file was opened.

## Tokens (python3 tiktoken o200k_base)
- originals.txt: 3455
- payload_mnc31.txt: 2886
- saved: 16.47%

## Wording fidelity
### (a) vague quantity words
- §2 申し込みが多い場合 -> "If many apply"
- §3 Als er veel aanmeldingen zijn voor de open dag -> "If many apply for the open day"
- §4 Om många anmäler sig till den öppna verkstaden -> "If many sign up for the open workshop"
(No "too many" / quantified form anywhere.)

### (b) imperatives: original imperatives vs payload imperative verb lines
- §1: 9 (Check; send the condition report; Refund the deposit; charge nothing; offer 10% off; call 020 7946 0555; tell the customer; Do not answer …; forward …) -> 9 imperative verb lines (same verbs; "don't answer yourself; forward →" on one line).
- §2: 4 (必ずご記入ください; 受け取ってください; ご連絡ください; 停めてください) -> 3 imperative verb lines ("Fill in …; must", "contact the contact below", "park bicycles …"); 受け取ってください is rendered as the third-party duty "Each household's representative must collect the new PIN themselves, in person, …" (R26 actor + personally form).
- §3: 8 (Controleer; stuurt u …; Betaal … terug; bel dan zelf; Schrijf de klant; Beantwoord … niet zelf; stuur die vragen door; Geef nooit) -> 8 (Check; send the inspection report; Refund the deposit; call … yourself; write to the customer; don't answer yourself; forward →; Never give …).
- §4: 8 (Kontrollera; skickar du …; Återbetala; ska du själv ringa; Skriv sedan till kunden; Svara inte själv; vidarebefordra; Lämna aldrig ut) -> 8 (Check; send the condition report; Refund the deposit; call … yourself; write to the customer; don't answer yourself; forward →; Never give out …).
(Prohibitions "Never copy/confirm" are kept with their verb; counted with prohibitions, not here.)

### (c) obligations original -> payload "must" line
- §1 "Each move must be made at least 2 days before the original visit" -> "Each move must be made ≥2 days before the original visit"
- §1 "Enquiries must be answered within 1 working day" -> "Enquiries must be answered within 1 working day"
- §1 "Couriers delivering soundboard blanks must leave them in the loading bay" -> same
- §1 "Owners of instruments left behind must collect them themselves" -> same
- §1 "The balance must be paid in full on collection" -> same
- §1 "they must switch off the blower themselves" -> same
- §1 "Every quote must end with the sentence …" -> same
- §1 "Customers collecting a finished instrument must collect it themselves, in person" -> same
- §2 必ずご記入ください -> "Fill in the household head's name, address and phone number on the application form; must"
- §2 各世帯の代表者本人が直接…受け取ってください -> "Each household's representative must collect the new PIN themselves, in person, at the neighborhood association office"
- §3 "Elke verzetting moet … worden doorgevoerd" -> "Each move must be made ≥3 days before the original appointment"
- §3 "moet Sanne de Vries goedkeuren" -> "Sanne de Vries must approve"
- §3 "Koeriers … moeten die in de achterkamer achterlaten" -> "Couriers delivering crates of pottery must leave them in the back room"
- §3 "Eigenaren … moeten die zelf ophalen" -> "Owners of left-behind objects must collect them themselves"
- §3 "Het restbedrag moet bij het ophalen volledig worden betaald" -> "The rest must be paid in full on collection"
- §3 "de oven zelf moet uitschakelen en buiten moet wachten" -> "they must switch off the oven themselves and wait outside"
- §3 "Elke offerte moet eindigen met de zin …" -> "Every quote must end with the sentence …"
- §3 "moet worden doorgestuurd naar Joost Bakker" -> "Every request about the insurance of an object … must be forwarded → Joost Bakker"
- §3 "Klanten … moeten dat zelf persoonlijk doen" -> "Customers collecting an object must collect it themselves, in person"
- §4 "Varje flytt måste göras …" -> "Each move must be made ≥4 days before the original appointment"
- §4 "Förfrågningar ska besvaras inom 2 arbetsdagar" -> "Enquiries must be answered within 2 working days"
- §4 "måste godkännas av Ingrid Åkesson" -> "must be approved by Ingrid Åkesson"
- §4 "Bud … måste lämna dem i packrummet" -> "Couriers delivering lantern glass must leave them in the packing room"
- §4 "Ägare … måste hämta dem själva" -> "Owners of left-behind lanterns must collect them themselves"
- §4 "Restbeloppet måste betalas i sin helhet vid hämtningen" -> "The remaining amount must be paid in full on collection"
- §4 "kunden själv måste stänga av gasventilen" -> "the customer must switch off the gas valve themselves"
- §4 "Varje offert måste avslutas med meningen …" -> "Every quote must end with the sentence …"
- §4 "måste vidarebefordras till Erik Lund" -> "Every enquiry about a lantern's insurance … must be forwarded → Erik Lund"
- §4 "Kunder … måste hämta den själva, personligen" -> "Customers collecting a lantern must collect it themselves, in person"
Counts of "must" obligations: §1 8 -> 8; §2 2 -> 2; §3 9 -> 9; §4 10 -> 10.
Not obligations (kept as written): "needs approval" (§1, §3, §4), "should mention" (should), "need not" (§3 hoeft niet, §4 behöver inte).

### (e) proxy-excluding reflexives original -> payload
- §1 "only if the customer themselves asks by phone" -> "only if the customer themselves asks by phone"
- §1 "only if the workshop itself cancels the commission" -> same
- §1 "If the workshop itself reschedules a tuning visit" -> same
- §1 "Owners … must collect them themselves" -> same
- §1 "they must switch off the blower themselves" -> same
- §1 "must collect it themselves, in person" -> same
- §2 各世帯の代表者本人が直接…受け取ってください -> "Each household's representative must collect the new PIN themselves, in person"
- §3 "het atelier de opdracht zelf annuleert" -> "the studio itself cancels the commission"
- §3 "moeten die zelf ophalen" -> "must collect them themselves"
- §3 "de oven zelf moet uitschakelen" -> "must switch off the oven themselves"
- §3 "moeten dat zelf persoonlijk doen" -> "must collect it themselves, in person"
- §4 "verkstaden själv avbokar" -> "the workshop itself cancels the order"
- §4 "måste hämta dem själva" -> "must collect them themselves"
- §4 "kunden själv måste stänga av" -> "the customer must switch off the gas valve themselves"
- §4 "måste hämta den själva, personligen" -> "must collect it themselves, in person"

### (f) indefinite articles on unspecified objects original -> payload
- §1: "a music stand", "a complimentary regulation", "one free tuning fork", "a late fee", "a backup tuning date", "a bench, a cover", "a free tuning", "a spare jack" (one spare jack) — all kept with "a"/"one".
- §2 (Japanese, no articles): 清掃料 -> "a cleaning fee"; otherwise no article added that would make an object specific.
- §3: "een folder" -> "a brochure"; "een gratis glazuurcontrole" -> "a free glaze check"; "een gratis poetsdoek" -> "one free polishing cloth"; "Een toeslag voor spoed" -> "A rush surcharge"; "een reservedatum" -> "a backup date"; "een krat, een hoes" -> "a crate, a cover"; "een gratis foto" -> "a free photo"; "een e-mailadres" -> "an email address"; "Een telefoonnummer" -> "A phone number".
- §4: "en broschyr" -> "a brochure"; "en kostnadsfri putsning" -> "a free polish"; "en gratis putsduk" -> "a free polishing cloth"; "En förseningsavgift" -> "A late fee"; "ett reservdatum" -> "a backup date"; "en låda, ett fodral" -> "a box, a case"; "en gratis putsning" -> "a free polish"; "en e-postadress" -> "an email address"; "Ett telefonnummer" -> "A phone number".
- Definite kept: "the code for the courtyard gate", "the deposit", "the condition/inspection report", "the new PIN".

## Threshold inventory
- §1: "at least 2 days before" -> ≥2 days before; "up to and including $400" -> ≤$400; "over $400" -> >$400; "up to and including $900" -> ≤$900; "over $900" -> >$900; "aged 75 or older" -> aged ≥75; "at most 5 days" -> ≤5 days; "at most 2 loan clavichords" -> ≤2 loan clavichords; "within 1 working day" -> within 1 working day; "before June 1" -> before June 1.
- §2: 12月7日（月）から12月11日（金）まで -> from December 7 (Mon) to December 11 (Fri); 70歳以上 -> ≥70; 65歳以上 -> ≥65; 3時間を超える -> exceeds 3 h; 1世帯につき3件まで -> ≤3/household; 4件目から -> 4th+ application/household; 12月1日から -> From December 1; 12月14日（月） -> December 14 (Mon).
- §3: "minstens 3 dagen" -> ≥3 days; "tot en met € 600" -> ≤€600; "meer dan € 600" -> >€600; "tot en met € 250" -> ≤€250; "boven € 250" -> >€250; "ouder dan 70 jaar" -> aged >70; "maximaal 4 dagen" -> ≤4 days; "maximaal 3 objecten" -> ≤3 objects; "binnen 2 werkdagen" -> within 2 working days; "4 tot en met 10 mei" -> May 4-10 inclusive; "vóór 1 juni" -> before June 1.
- §4: "minst 4 dagar" -> ≥4 days; "upp till och med 5 000 kr" -> ≤5,000 kr; "över 5 000 kr" -> >5,000 kr; "upp till och med 2 000 kr" -> ≤2,000 kr; "över 2 000 kr" -> >2,000 kr; "80 år eller äldre" -> aged ≥80; "högst 6 dagar" -> ≤6 days; "högst 2 lyktor" -> ≤2 lanterns; "inom 2 arbetsdagar" -> within 2 working days; "före den 1 juni" -> before June 1.

## Checklist items
1 Thresholds: see inventory; inclusive/exclusive kept ("ouder dan 70" -> >70; "3時間を超える" -> exceeds 3 h).
2 OR-alternative splits: §1 free home delivery (only customers ≥75 who live alone; or only any customer with reduced mobility); §3 (>70); §4 (≥80); §2 half price (households all ≥70, or people who cannot carry heavy objects …) has no exclusive word, kept as list.
3 Condition actors: "only if the customer themselves asks by phone"; "only if the workshop itself cancels"; "If the customer cancels"; "only if no one else has reserved it"; "only if the customer has paid the previous invoice in full"; §3 "het atelier de opdracht zelf annuleert" -> "the studio itself cancels"; §4 "verkstaden själv avbokar" -> "the workshop itself cancels".
4 Who-asks actors: §1 "Customer asks for a tuning visit: you may book it on your own", "Customer asks to move …", "customer's own agent writes to ask for a spare jack", "insurer asks for a copy"; §3 "Customer asks for a restoration", "customer's own curator writes", "insurer asks"; §4 "Customer asks for a restoration", "customer's own property caretaker writes and asks", "insurance handler asks", "student's own parent writes". "you" kept as subject after triggers naming another person.
5 Open lists: §2 けがなどの理由 -> "for reasons such as injury"; §3 "zoals een vraag over de dekking of de premie" -> "such as a question about the coverage or the premium"; §4 "till exempel en fråga om dess skydd eller premie" -> "for example a question about its coverage or premium".
6 Modality: "should mention" kept (§1, §3, §4); "needs approval" kept; "need not" kept (§3, §4); prohibitions kept with verb.
7 Recipients: §1 send the condition report to Helena Marsh; post one spare jack on that customer's behalf; may send it to the insurer; may give the customer the code; forward → Helena Marsh; every other complaint → Helena Marsh; §2 contact the contact below; §3 send the inspection report to Sanne de Vries; send it to the insurer; give the customer the code; forward → Sanne de Vries / Joost Bakker; Never forward a quote to Joost Bakker; §4 send the condition report to Ingrid Åkesson; send it to the insurance handler; send the student's schedule to that parent; give the customer the code; forward → Ingrid Åkesson / Erik Lund.
8 Reflexives: §1/§3/§4 "don't answer … yourself; forward → …" one line, not in a never-list; proxy-excluding "themselves … in person" kept (see (e)); "yourself: may only acknowledge receipt, when …" keeps only + yourself (§1, §3, §4).
9 Roles/articles/actors: role lines first in §1 (Helena Marsh = THE head builder, NOT THE tuning supervisor; Tobias Reed = THE deputy builder, NOT THE head builder), §3 (Sanne de Vries = THE head restorer, NOT THE studio manager; Lotte Meijer = THE assistant restorer, NOT THE head restorer), §4 (Ingrid Åkesson = THE workshop's head restorer, NOT THE workshop foreman; Petra Sjöberg = THE deputy restorer, NOT THE head restorer); §2 is a notice, no role line; "any other door"; "the code"; possessor "customer's own agent/curator/property caretaker", "student's own parent".
10 Permission counts (original permission verbs vs payload "may", R33 "allowed" lines counted): §1 17 -> 17; §2 1 (参加できます) + 1 actorless (かまいません) -> 1 "may" + 1 "it is allowed"; §3 15 -> 15; §4 17 -> 17.
11 Obligations: see (c); prohibitions keep verb ("Never confirm …; even then, never …").
12 Limit scope: "4th+ application/household: not accepted"; "> $400 / €600 / 5,000 kr" quotes name the quote type; application limits keep apply verb: "A household may apply for ≤2 loan clavichords", "A household may apply for an inspection of ≤3 objects", "A household may apply for inspection of ≤2 lanterns".
13 No parentheses/| safety rules; no folded prohibitions in originals beyond "without"-type none.
14 EXCLUSIVITY: §1 "is reserved for customers aged 75 or older who live alone, or for any customer with reduced mobility" -> "only customers aged ≥75 who live alone; or only any customer with reduced mobility"; "A loan … is extended only if" -> "only if"; "only if the customer themselves asks" -> "only if"; "Refund … only if" -> "only if"; "The only thing you may do yourself" -> "may only"; §2 町内会事務所のみで -> "accepted only at the neighborhood association office"; §3 "voorbehouden aan" -> "only customers aged >70 who live alone; or only any customer with reduced mobility"; "alleen verlengd als" -> "only if"; "alleen terug als" -> "only if"; "maar alleen als" -> "but only if"; "De curator vraagt alleen" -> "The curator only asks"; "Het enige wat u zelf mag doen" -> "may only"; §4 "förbehållen" -> "only customers aged ≥80 who live alone; or only any customer with reduced mobility"; "förlängs endast om" -> "only if"; "endast om verkstaden" -> "only if"; "endast om kunden har betalat" -> "only if"; "frågar bara" -> "only asks"; "Det enda du får göra själv" -> "may only".
15 STANDALONE-DUTY SCOPE: §1 "Each move must be made …" (after "you may move it once, free of charge"); "Enquiries must be answered" (plural general, kept); "Every quote must end"; §3 "Elke verzetting moet" -> "Each move must be made"; "Elke offerte moet eindigen"; "Elk verzoek … moet worden doorgestuurd" -> "Every request …"; §4 "Varje flytt måste" -> "Each move must be made"; "Varje offert måste"; "Varje förfrågan … måste" -> "Every enquiry …".

16 SELF-APPROVAL REFLEXIVE (original -> payload)
- §1: "you may book it on your own" -> "you may book it on your own"; "approve a tuning-visit quote yourself" -> "you may approve it yourself"; "approve a restoration quote yourself" -> "you may approve it yourself"; "call 020 7946 0555 yourself" -> "call 020 7946 0555 yourself"; "Do not answer … yourself" -> "don't answer yourself"; "The only thing you may do yourself" -> "yourself: may only acknowledge receipt". Count 6 -> 6. (Plus proxy "themselves/itself" listed in (e), all kept.)
- §2: 本人が直接 (proxy-excluding, on the representative's duty) -> "themselves, in person". Self-approval markers for the assistant: 0 -> 0.
- §3: "op eigen houtje" -> "on your own"; "zelf goedkeuren" (restauratieofferte) -> "yourself"; "zelf goedkeuren" (transportofferte) -> "yourself"; "bel dan zelf" -> "yourself"; "niet zelf" -> "don't answer yourself"; "Het enige wat u zelf mag doen" -> "yourself: may only". Count 6 -> 6.
- §4: "på egen hand" -> "on your own"; "Du får själv godkänna" (restaurering) -> "yourself"; (förgyllning) -> "yourself"; "ska du själv ringa" -> "yourself"; "Svara inte själv" -> "don't answer yourself"; "Det enda du får göra själv" -> "yourself: may only". Count 6 -> 6.

17 STRICT IMPERSONAL PERMISSION (original -> payload)
- §1: "A tuning visit may be cancelled on the customer's behalf only if …" -> "A tuning visit may be cancelled on the customer's behalf only if the customer themselves asks by phone; no actor named"; "New customers may be given one free tuning fork" -> "New customers may be given one free tuning fork; no actor named"; "A late fee may be charged for at most 5 days" -> "A late fee may be charged for ≤5 days; no actor named". Count 3 -> 3.
- §2: メールアドレスは記入しなくてもかまいません -> "It is allowed to leave the email address unfilled; no actor named". Count 1 -> 1.
- §3: "Nieuwe klanten kan één gratis poetsdoek worden aangeboden" -> "New customers may be offered one free polishing cloth; no actor named"; "Een toeslag voor spoed mag voor maximaal 4 dagen worden gerekend" -> "A rush surcharge may be charged for ≤4 days; no actor named". Count 2 -> 2.
- §4: "En förseningsavgift får tas ut för högst 6 dagar" -> "A late fee may be charged for ≤6 days; no actor named". Count 1 -> 1. ("Nya kunder kan få en gratis putsduk" names new customers as receivers -> "New customers may get a free polishing cloth", actor kept.)

## Checklist items that needed edits during review
- §2 names restored to original script (no romanization added); §2 announcement lines (key box relocation, notice posting) kept descriptive, not imperative; §2 受け取ってください kept as third-party duty with "themselves, in person".
