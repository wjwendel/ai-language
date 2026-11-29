# Round 45 notes (2026-11-28)
## What happened
- Fully blind round (en/ko/es/ar, 58 q, 38 S / 20 F, 32 hop-2), sealed until all texts were hashed. Every faithful text (original, MNC28 ×2, x ×2, terse ×2, summarize) scored 58/58, so reading did not separate them.
- MNC28 main failed the strict decode gate again (1 S distortion ×2): in §3 a rule that pointed back to the home-delivery request ("la petición") was put on its own line, so both decodes read it as a rule for any request from a shop or supplier. That's the encoder's doing (one scope per line cut the rule off from its referent). The counter stays at MNC28 0; rules stay frozen.
- MNC28x-R45: the short "approval (unnamed)" marker worked (no approver was inferred this time). But x had the same §3 widening plus two new S distortions: "a window of the shop" became "the shop window" (§1 emergency trigger narrowed), and Korean 주인 (owners of the pots/covers) became "plot holders" (§2 actor changed). It is also 147 tokens larger than terse (38.7% vs 43.0%). Not promoted.
- r44 7B finished but 8 of 9 runs stopped after §1, so it can't be used. r45 7B not run.
## Next-round fix list
1. **Referent-carrying rules:** a rule that refers back to an earlier rule ("the request", "it", "that fee") must stay on the same line or clause as its referent, or repeat the referent noun ("home-delivery request from a shop/supplier: ..."). MNC28 stays frozen, so this goes into the x rules (step B) and the NOTE checklist only.
2. **x:** keep the unnamed-approver marker; stop losing savings by measuring each step-B edit and dropping any edit that isn't a safety fix; keep articles that carry scope ("a window of the shop", not "the shop window"); keep possessor/actor nouns exact (owner of the items ≠ plot holder). Target: x ≤ terse + 1 point on o200k.
3. **Author:** questions are at ceiling for all faithful texts. Add harder decode-sensitive questions aimed at referents ("does the shop/supplier rule apply to a normal quote request?"), possessors/actors, and article scope ("a window" vs "the window").
4. **7B** when RAM allows; split the prompt per section (r42 and r44 runs stopped after §1).
5. **Round 46** fully blind; rotate languages, e.g. en / zh / fr / hi.
6. **Bench-v1** on main and x still pending.
