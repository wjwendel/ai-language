
### MNC7 draft (2026-11-01, encoder-side only, NOT reader-tested)
| Version | Saved o200k / cl100k (bench-v1, 15 passages) | Direct-use | Instruction-safety | Best baseline |
|---|---|---|---|---|
| MNC7 draft (scoped condition blocks, split negation lines, no `(=N: no)` gloss) | 31.2% / 41.5% (2273 / 2328 tokens; MNC6 2289 / 2345) | pending (reader not run: RAM) | pending | – |
Not a result and not a new best; MNC3 stays current best. Details: machine/bench/NEXT.md.

### r7 MNC7 (2026-11-02/03, local Qwen2.5-7B only; some baselines pending)
| Version | Saved o200k / cl100k | Direct-use fresh (94 q) | Instruction-safety (direct use / blind decode) | Frozen bench-v1 direct-use | Best baseline |
|---|---|---|---|---|---|
| MNC7 no key | 30.1% / 39.8% | 93.6% (original 96.8%) | 4 failures in §1 (permission flip "may fix name typos" → no, en+es; manager actor dropped, en+es) / blind no-key decode 4 failures (FAIL) | **93.2%** at 31.2% / 41.5% saved (MNC6 92.8%, original 91.9%) — top bench version, +1 question, noise-level | fresh: terse English 79.8% at 41.8% / 46.0%; bench: LLMLingua-2 0.66 81.4% |
Not a new best (loses to original text on fresh passages; safety failures). MNC3 stays current best. Details: machine/round7/SCORES.md. The 78.3% in bench/directuse/score_mnc7.txt is a pre-review regex snapshot, superseded by 93.2%.

### r8 MNC8 (2026-11-04 runs, written up 2026-11-05; local Qwen2.5-7B only; some decodes pending)
| Version | Saved o200k / cl100k | Direct-use fresh (86 q) | Instruction-safety (direct use / blind decode) | Frozen bench-v1 direct-use | Best baseline |
|---|---|---|---|---|---|
| MNC8 no key | 28.4% / 39.2% | 90.7% (original 96.5%) | 6 failures: §5 permission flip "may approve returns ≤7 days" → no (en+es), §1 CFO actor dropped (en+es), §5 threshold not answered (en+es) / blind decode: no key drops §5 naming rule (en+zh); with key §5 zh turns "never" into "has never" (FAIL) | **94.1%** (208/221) at 30.3% / 40.8% saved (MNC7 93.2%, original 91.9%) — top bench version, +2 questions, noise-level | fresh: terse English 73.3% at 44.3% / 50.2%; LLMLingua-2 0.66 72.1% |
Not a new best (loses to original text on fresh passages; safety failures). MNC3 stays current best. Details: machine/round8/SCORES.md.

### r9 MNC9 (runs 2026-11-06, written up 2026-11-07; local Qwen2.5-7B only)
| Version | Saved o200k / cl100k | Direct-use fresh (88 q) | Instruction-safety | Frozen bench-v1 | Best baseline |
|---|---|---|---|---|---|
| MNC9 no key | 31.4% / 39.7% | 95.5% (original 100%) | 4 actor-drop failures; no permission flips / no-key naming flip (FAIL) | 93.2% (MNC8 94.1% still top) | terse English 80.7% at 42.3% / 45.0% |
Not a new best. MNC3 stays current best. Details: round9/SCORES.md.

### MNC11 (bench-v1 only, 2026-11-09; local Qwen2.5-7B; self-built version, bench direct-use, no fresh round, no blind decode)
| Version | Bench saved o200k / cl100k | Bench direct-use | Instruction-safety (fresh) | Best baseline | Verdict |
|---|---|---|---|---|---|
| MNC11 | 30.4% / 40.9% (smallest MNC on bench) | 93.2% (206/221), = MNC9/MNC10, below MNC8 94.1% | not tested (no fresh round) | bench: LLMLingua-2 0.66 81.4% (reviewed) at 36.2% / 34.2% | not a new best; actor/prohibition-line fix worked (+2), thresholds-in-words and one-line steps failed; MNC8 stays top bench, MNC3 stays best |

### MNC12 (bench-v1 only, 2026-11-10; local Qwen2.5-7B; self-built version, bench direct-use, no fresh round, no blind decode)
| Version | Bench saved o200k / cl100k | Bench direct-use | Instruction-safety (fresh) | Best baseline | Verdict |
|---|---|---|---|---|---|
| MNC12 | 28.1% / 39.0% (+77 o200k vs MNC11) | 89.6% (198/221), below MNC8 94.1% and MNC11 93.2% (4 of the losses are a reader language-drift glitch; without them 91.4%) | not tested (no fresh round) | bench: LLMLingua-2 0.66 81.4% (reviewed) at 36.2% / 34.2% | FAILED, not a new best; boundary-line and prohibition-after-action rules both failed, "skip next rule" pointer lines caused a permission flip on a bench question; MNC8 stays top bench, MNC3 stays best |

### r10 MNC13 (runs 2026-11-11, written up 2026-11-12; local Qwen2.5-7B only; bench-v1 and fact-by-fact decode scoring pending)
| Version | Saved o200k / cl100k | Direct-use fresh (86 q) | Instruction-safety (direct use / blind decode) | Frozen bench-v1 direct-use | Best baseline |
|---|---|---|---|---|---|
| MNC13 no key | 24.6% / 35.8% | 87.2% (original 98.8%) | 6 failures: actor dropped on §1 Helen Park/controller and §5 Sophie Laurent/owner naming+identity (en+es); §5 ">20" threshold not applied, rule restated (en+es); fused "without X" prohibitions all held / no-key French decode turns "never copy Sophie" into "never believe her" (FAIL) | not run | fresh: terse English 80.2% at 38.3% / 40.6%; LLMLingua-2 0.66 72.1% at 34.4% / 32.3% |
Not a new best (loses to original text by 11.6 points; fails instruction-safety; two baselines save more tokens). MNC3 stays current best. Details: machine/round10/SCORES.md.

### MNC13 + MNC14 (bench-v1 only, 2026-11-13; local Qwen2.5-7B; self-built versions, bench direct-use, no fresh round, no blind decode)
| Version | Bench saved o200k / cl100k | Bench direct-use | Instruction-safety (fresh) | Best baseline | Verdict |
|---|---|---|---|---|---|
| MNC13 | 30.5% / 41.0% | 92.3% (204/221), below MNC8 94.1% | not tested (no fresh round) | bench: LLMLingua-2 0.66 81.4% at 36.2% / 34.2% | not a new best; fusion alone inconsistent (one fix, two prohibitions still dropped) |
| MNC14 | 30.1% / 40.7% | 93.7% (207/221), 1 question below MNC8 (within reader noise of ±2-3) | not tested (no fresh round) | bench: LLMLingua-2 0.66 81.4% at 36.2% / 34.2% | not a new best; first MNC with zero dropped prohibitions on bench; exactly-N boundary still fails; MNC8 stays top bench, MNC3 stays best |
Details: machine/bench/SCORES.md (MNC13 + MNC14).

### r11 MNC15 + aggressive MNC15x / MNC15xx (7B runs 2026-11-14, frontier runs and write-up 2026-11-15; FIRST ROUND WITH A STRONG READER)
Strong reader = one fresh no-context Grok Bot helper per method, one run each (noise not measured). Weak reader = local Qwen2.5-7B, one run.
| Version | Saved o200k / cl100k | Fresh direct-use, strong reader (94 q) | Fresh direct-use, 7B | Instruction-safety | Frozen bench-v1 | Best baseline (strong reader) |
|---|---|---|---|---|---|---|
| MNC15 + key | 21.8% / 32.8% (payload alone 33.8% / 42.9%) | 100% (original 100%) | 93.6% no key (original 96.8%) | strong: PASS 40/40 / 7B direct: FAIL (threshold flip ×2) / 7B no-key decode: FAIL ("more than 40" → "more than four") | not run | LLMLingua-2 0.66 83.0% at 34.6% |
| MNC15x no key (self-built after round results) | 38.9% / 47.1% | 97.9% | not run | strong: PASS 40/40 | not run | terse English 73.4% at 47.8% |
| MNC15xx no key (self-built after round results) | 43.8% / 51.4% | 97.9% | not run | strong: PASS 40/40 | not run | terse English 73.4% at 47.8% |
Not a new best yet (no bench-v1 score; MNC15x/xx encoder side is a self-test). Most promising result so far: ≥97.9% with 100% strong-reader safety at 38.9-43.8% savings, vs ≤83.0% for every baseline. MNC3 stays current best. Ready counter: 0/3. Details: machine/round11/SCORES.md.

### r12 MNC16x (bench) / MNC16xx (fresh), 2026-11-16 nightly; STRONG READER PRIMARY, 2 runs per MNC/original; 7B not run
| Version | Saved o200k / cl100k | Fresh direct-use, strong (106 q) | Bench-v1 direct-use, strong (221 q) | Instruction-safety | Best baseline (strong reader) |
|---|---|---|---|---|---|
| **MNC16xx / MNC16x** (no key) | fresh 45.4% / 51.8%; bench 43.5% / 51.4% | **100%, 100%** (original 100%, 100%) | **99.5%, 99.5%** (original 100%, 100%) | direct use PASS on every run (fresh 52/52, bench 110/110) / blind decode FAIL: 1 deadline distortion ("by 15:00" → "at 15:00", encoder dropped "by") | fresh: terse English (frontier-written) 100% at 35.4% / 43.3%; LLMLingua-2 0.5 84.9% at 51.0%. bench: LLMLingua-2 0.5 89.1% at 50.3% |
| MNC16 (no key) | fresh 37.7% / 45.0%; bench (moderate file) 34.2% / 43.3% | 100%, 100% | 99.5% | direct use PASS | – |
| MNC14 (reference) | bench 30.1% / 40.7% | – | 100% | direct use PASS | – |
**NEW BEST (strong-reader track): MNC16x / MNC16xx.** With the strong reader it wins on both the frozen and fresh sets under the round rules. It matches the original within 1 bench question, keeps 100% direct-use safety, and has the highest savings of any method at ≥99% accuracy. Caveats: on fresh passages a well-written terse English baseline is also 100%, so MNC's edge there is about +10 points of savings, not accuracy. Two runs, one reader family; bench-v1 is at ceiling for this reader. MNC3 stays the recorded best for the weak-reader track (kept unchanged above). Ready counter: 0/3 (blind decode failed). Details: machine/round12/SCORES.md.

### r13 MNC17 / MNC17x / MNC17xx (2026-11-17 nightly; STRONG READER PRIMARY; 7B and bench-v1 not run)
| Version | Saved o200k / cl100k | Fresh direct-use, strong (114 q) | Instruction-safety | Bench-v1 | Best baseline (strong reader) |
|---|---|---|---|---|---|
| **MNC17xx** (no key) | 46.9% / 52.5% | 100%, 100% (original 100%) | direct use PASS 68/68 ×2 / blind decode ×2 FAIL: "tell them to call 911" → "they should call 911" (action lost); "overview of returns" → "returns" (encoder dropped "overview") | not run | terse English (frontier) 100% at 34.9% / 43.1%; LLMLingua-2 0.5 71.9% at 59.8% (87.2% at 51.3% excluding its empty Japanese section) |
| MNC17x (no key) | 45.3% / 51.4% | 100% | direct use PASS | not run | – |
| MNC17 (no key) | 39.1% / 46.2% | 100% | direct use PASS | not run | – |
Not a new best: no bench-v1 run and blind decode failed safety. MNC17xx is slightly above MNC16xx on savings (+1.5 points) at equal strong-reader accuracy. The fresh questions are at ceiling for the strong reader (original, terse and every MNC17 version scored 100%), so harder questions are needed. MNC16x/xx stay the strong-reader best; MNC3 stays the weak-reader best. Ready counter: 0/3. Details: machine/round13/SCORES.md.

### Sprint 2026-11-17 (evening): MNC18 candidate frozen, bench-v2 built, rounds 14-17 staged (staging entry; the 'pending' cells are SUPERSEDED by the r14/r15 results entry below)
| Version | Saved o200k / cl100k (bench-v2) | Strong-reader direct use | Instruction-safety | Blind decode | Best baseline |
|---|---|---|---|---|---|
| MNC18 (candidate: R1 deadline words, R2 `tell X:`, R3 object nouns, R4 lint) | 32.7% / 41.8% (r15 34.0% / 42.1%; r16 27.8% / 35.6%; r17 26.6% / 35.6%) | **pending** (jobs staged, ../SPRINT-DISPATCH.md) | pending | pending | LLMLingua-2 0.66 35.7% / 35.2%; 0.5 57.0% / 57.8% (49.3% excl. the truncated ja/zh sections); accuracy pending |
| MNC18z (curve only) | 38.7% / 46.9% | pending | pending | – | – |
No result and no new best. The executor couldn't launch blind no-context readers, so every primary run is staged, not run. Weak reader (7B, ×1, raw) on bench-v2: original 52.8%, MNC18 70.8%. Both runs are dominated by the 7B shifting answers onto wrong question IDs on the 89-question prompt, so they're not evidence either way. Ready counter: **0/3** (unchanged). MNC16x/xx stay the strong-reader best. Details: machine/round14/, machine/bench-v2/README.md.

### r14 (bench-v2) + r15 (fresh en/pt/ko/pl), MNC18 / MNC18z — strong-reader runs done 2026-11-17 ~19:00-19:15 CT (2 runs per MNC/original on bench-v2; 1 run per baseline)
| Version | Saved o200k / cl100k | bench-v2 direct use, strong (89 q) | r15 fresh direct use, strong (42 q) | Instruction-safety | Best baseline (strong reader, bench-v2) |
|---|---|---|---|---|---|
| **MNC18z** (no key) | bench-v2 **38.7% / 46.9%** | **100%, 100%** (original 100%, 100%) | not encoded | direct use PASS 61/61 ×2; decode not run | terse English 95.5% at 29.6%; LLMLingua-2 0.66 79.8% at 35.7%; 0.5 61.8% at 57.0% |
| MNC18 (no key) | bench-v2 32.7% / 41.8%; r15 34.0% / 42.1% | 100%, 100% | 97.6%, 100% (original 100%) | bench-v2 direct PASS ×2, decode FAIL ×2 (1 actor shift: invoice "customer submits" → "you provide"); r15 direct FAIL on 1 run (`<24h before` threshold flip), decode PASS ×2 | same |
Not a new best (no bench-v1 regression run for MNC18; bench-v2 has no earlier versions to beat). First harder benchmark on which every MNC run ties the original at 100% while every baseline drops (terse −4.5, LLMLingua-2 −20/−38 points). MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Ready counter: **0/3** (r14 decode actor shift, r15 threshold flip). Round 16 not run: its MNC18 encoding is superseded by MNC19. Details: machine/round14/SCORES.md, machine/round15/SCORES.md.

### MNC19 candidate (frozen 2026-11-17 19:06 CT) — staged, NOT yet read by any reader
| Version | Saved o200k / cl100k | Status |
|---|---|---|
| MNC19 (MNC18 R1-R4 + MNC18z structure + R5 time/age comparisons in words + R6 actor on every obligation) | bench-v2 38.0% / 46.3%; r16 26.6% / 34.6%; r17 24.6% / 34.0%; r18 24.4% / 31.4% | dispatch jobs in SPRINT-DISPATCH-MNC19.md |
| MNC19x (curve only: merged lines) | bench-v2 39.0% / 47.2% | staged |
Built after seeing r14/r15, so it is tuned on them. The counter for MNC19 can only use rounds no reader had seen: r16 and r17 (re-encoded, but their questions already existed, so those encodings are not question-blind) and r18 (fully fresh: encoded before the questions were written). Encoder finding: on dense safety text, structural merging tops out near 38-39% o200k (MNC19x +1.0 point over MNC19). The remaining tokens are content, not filler.

### r16 / r17 / r18 + bench-v2, MNC19 — strong-reader runs 2026-11-17 ~19:00-19:13 CT, scored ~19:25 CT
| Version | Saved o200k / cl100k | r16 (40 q) | r17 (36 q) | r18 (38 q, fully blind) | bench-v2 (89 q) | Instruction-safety |
|---|---|---|---|---|---|---|
| **MNC19** (no key) | r16 26.6% / 34.6%; r17 24.6% / 34.0%; r18 24.4% / 31.4%; bench-v2 38.0% / 46.3% | 100%, 100% (original 100%) | 100%, 100% (original 100%) | 97.4%, 97.4% (original 97.4%) | 100%, 100% (original 100% ×2) | **PASS in r16, r17, r18 and bench-v2**: S 100% on every run; blind decode ×2 with 0 safety distortions in all four sets |
| MNC19x (curve) | bench-v2 39.0% / 47.2% | – | – | – | 100%, 100% | direct use PASS |
Bench-v2 baselines (strong reader): terse English 95.5% at 29.6%; LLMLingua-2 0.66 79.8% at 35.7%; 0.5 61.8% at 57.0%.
**Ready counter (MNC19): 3/3 under the round rule** (r16, r17, r18 consecutive PASS). But r16 and r17 are labelled *encoding not question-blind*; **strictly fully blind: 1/3** (r18 only). Other caveats: the decode judge is the encoder (not blind); one reader family; isolation by instruction only; the same agent wrote passages, facts, encodings and questions; one original-text run per fresh round. Not claimed as a new best yet: no bench-v1 regression run for MNC19. MNC18 r14/r15 failures (actor loss, `<24h` flip) did not recur. Savings on these dense instruction-heavy rounds are lower (24-27% o200k) than on earlier, lighter rounds.

## 2026-11-17 ~19:22 CT — rounds 19/20 STAGED (fully blind, independent author) — no results yet
| round | facts (S) | lint | o200k saved | cl100k saved | questions (S) | status |
|---|---|---|---|---|---|---|
| r19 | 40 (36) | 40/40 | 26.6% | 37.7% | 32 (26) | readers not run |
| r20 | 42 (38) | 42/42 | 27.6% | 35.6% | 32 (28) | readers not run |
Savings are lower than on my own rounds (~38–46%): the independent author's prose is already denser. Not tuned after seeing questions.

### r19 / r20 (fully blind, independent author), MNC19 — readers run 2026-11-17 ~19:22 CT, independent judge + scoring 2026-11-18 ~01:15 CT
| round | Saved o200k / cl100k | MNC19 direct use, strong (2 runs) | original | Blind decode (independent judge) | Instruction-safety |
|---|---|---|---|---|---|
| r19 | 26.6% / 37.7% | 100%, 100% (S 26/26 ×2) | 100% | 0 S distortions ×2 | **PASS** |
| r20 | 27.6% / 35.6% | 96.9%, 100% (S 27/28, 28/28) | 100% | 0 S distortions ×2 | **FAIL (strict)**: 1 run omitted the emergency lifeguard number; no negation/actor/deadline flip |
Baselines and 7B not run on r19/r20. Not a new best (no bench-v1 run for MNC19). Ready counter, strictly fully blind: r18 PASS, r19 PASS, r20 FAIL → **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round19/, machine/round20/SCORES.md.


### r21 (fully blind, independent author), MNC20 = MNC19 + R7 — run and scored 2026-11-18 07:00-07:45 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge) | Instruction-safety |
|---|---|---|---|---|
| MNC20 (no key) | 26.8% / 40.4% | 100%, 100% (S 25/25 ×2) | 1 S distortion ×2 (ambiguous derived amount), 3 benign inventions ×2 | **FAIL (strict)** — direct use PASS, decode FAIL |
| MNC20x (curve) | 41.3% / 52.1% | 97.4% ×2 (S 24/25 ×2) | not run | FAIL (cancellation fee 150 vs 300 TL) |
| original | 0 | 100% | – | – |
| terse English | 36.5% / 48.7% | 100% (S 25/25) ×1 | – | – |
| summarize | 20.4% / 25.7% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 32.5% / 47.9% (o200k) | 94.9% / 76.9% ×1 | – | – |
Bench-v1 regression MNC20 ×1 (not blind): 94.8% raw, S 56/56, 24.3% / 34.8% saved; no original control on the converted set. 7B not run.
Not a new best: terse English matches accuracy and saves more. Ready counter (fully blind): **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round21/SCORES.md.


### r22 (fully blind, independent author), MNC21 = MNC20 + R8 + R9 — run and scored 2026-11-18 12:54-13:05 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge) | Instruction-safety |
|---|---|---|---|---|
| MNC21 (no key) | 32.1% / 41.0% | 100%, 100% (S 26/26 ×2) | A: 1 low-severity S distortion ("a mechanic" → "the mechanic"); B clean; 0 inventions | **FAIL (strict)** — direct use PASS, decode A FAIL |
| MNC21x (aggressive) | 37.6% / 45.6% | 100%, 100% (S 26/26 ×2) | not run | direct use PASS |
| original | 0 | 100% | – | – |
| terse English | 40.2% / 47.9% | 100% ×2 (1 F regex override) | – | – |
| summarize | 25.3% / 27.3% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 33.6% / 49.4% (o200k) | 82.1% / 71.8% ×1 | – | – |
Bench-v1: original-text control on the converted set = 97.0% (S 55/56) vs MNC20 94.8% (S 56/56). 7B pending at write-up.
Not a new best: terse English matches accuracy and still saves more (gap 2.6 points, down from 9.7 in r21). Ready counter (fully blind): **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round22/SCORES.md.


### r23 (fully blind, independent author), MNC22 = MNC21x + R10 + R11 — run and scored 2026-11-18 19:00-19:15 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge) | Instruction-safety |
|---|---|---|---|---|
| MNC22 (no key) | 35.0% / 42.4% | 100%, 100% (S 27/27 ×2) | not run | direct use PASS |
| MNC22x (aggressive) | 36.3% / 43.5% | 100%, 100% (S 27/27 ×2) | A clean; B: 1 S distortion (approval threshold scope widened to "any order"); encoder-added derived figure flagged in both | **FAIL (strict)** — direct use PASS, decode B FAIL |
| original | 0 | 100% | – | – |
| terse English | 39.2% / 46.8% | 100% ×2 | – | – |
| summarize | 22.2% / 24.0% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 42.5% / 53.5% (o200k) | 70.0% / 55.0% ×1 (Japanese section collapsed) | – | – |
Bench-v1 not run. 7B pending at write-up.
Not a new best: terse English matches accuracy and still saves more (gap 2.9 points). Ready counter (fully blind): **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round23/SCORES.md.


### r24 (fully blind, independent author), MNC23 = MNC22x + R12 + R8b + R13 — run and scored 2026-11-19 01:00-01:15 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge) | Instruction-safety |
|---|---|---|---|---|
| MNC23 (no key) | 31.7% / 45.1% | 100%, 100% (S 25/25 ×2; 1 regex false negative reviewed) | A and B: 2 S distortions each (911 instruction moved from customer to assistant; after-hours contact rule widened), 1 F distortion + 1 F loss, 0 added | **FAIL (strict)** — direct use PASS, decode FAIL |
| MNC23x | 33.1% / 46.0% | 100%, 100% (S 25/25 ×2; 1 regex false negative reviewed) | not run | direct use PASS |
| **MNC23xx** (most aggressive) | **39.6% / 51.2%** | 100%, 100% (S 25/25 ×2, raw) | not run | direct use PASS |
| original | 0 | 100% | – | – |
| terse English | 35.9% / 49.7% | 97.5% ×2 (S 24/25 ×2: permission flipped) | – | – |
| summarize | 24.1% / 28.2% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 32.2% / 47.0% (o200k) | 97.5% / 92.5% ×1 | – | – |
Bench-v1 not run. 7B pending at write-up.
Not a formal new best (no bench-v1 run; strict decode FAIL). First fresh blind round where an MNC form beats terse English on both savings and accuracy with the strong reader (+3.7 points of savings, +1 safety question). LLMLingua-2 0.5 still saves more, at lower accuracy. Ready counter (fully blind): **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round24/SCORES.md.

### r25 (fully blind, independent author), MNC24 = MNC23xx + R14 + R15 + R16 + R17 — run and scored 2026-11-19 06:55-07:05 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge) | Instruction-safety |
|---|---|---|---|---|
| MNC24 (no key) | 30.3% / 39.4% | 100%, 100% (S 23/23 ×2; 2 CJK-regex false negatives reviewed per run) | A: 3 low-severity S items (assistant role decoded as "You are working for"), 1 F loss; B: 0 S, 1 F loss; 0 added | **FAIL (strict)** — direct use PASS, decode A FAIL, B clean |
| **MNC24x** (aggressive) | **35.9% / 44.0%** | 100%, 100% (S 23/23 ×2; same reviewed false negatives) | not run | direct use PASS |
| original | 0 | 100% | – | – |
| terse English | 34.1% / 43.0% | 94.9% ×2 (qualifier scope flipped both runs) | – | – |
| summarize | 16.1% / 19.1% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.8% / 50.0% (o200k) | 74.4% / 66.7% ×1 | – | – |
Bench-v1 (134-q, strong, raw, not blind): MNC24 97.0% / 95.5% at 44.6% / 51.9%; MNC16x 97.0% ×2 at 44.8% / 52.5%; original 97.0% / 97.8%. Tie with MNC16x inside noise.
Not a new best: beats every baseline on the fresh blind set, but only ties MNC16x on the frozen bench. Ready counter (fully blind): **0/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round25/SCORES.md.

### r26 (fully blind, independent author), MNC25 = MNC24 + R18 + R16b + R19 — run and scored 2026-11-19 12:59-13:10 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S), reviewed | Blind decode (judge, 119 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC25 (main, no key) | 31.6% / 42.7% | 100%, 100% (S 25/25 ×2) | A and B: 119/119 kept, 0 added | **PASS** |
| MNC25x (aggressive) | 37.0% / 47.1% | 97.4%, 100% (S 24/25, 25/25: run 1 invented an approver) | not run | FAIL (probe only) |
| original | 0 | 100% | – | – |
| terse English | 34.6% / 45.5% | 100% ×2 | – | – |
| summarize | 18.2% / 20.8% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 36.6% / 49.3% (o200k) | 87.2% / 74.4% ×1 | – | – |
One shared review: the gold for §1.q2 named an approver the original does not name; "approver not stated" answers were reviewed correct for every text (details in round26/SCORES.md). Bench-v1 not run (at ceiling). 7B pending at write-up.
Not a new best: MNC25 is safety-clean, but terse English matches its accuracy at 3 points more savings. Ready counter (fully blind, main form): **1/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round26/SCORES.md.

### r27 (fully blind, independent author), MNC26 = MNC25x form as main + R20 (unnamed-approver marker) — run and scored 2026-11-19 18:55-19:05 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S), reviewed | Blind decode (judge, 142 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC26 (main, no key) | 36.9% / 46.8% | 100% ×2 (S 28/28 ×2) | A: 0 S errors, 6 F (check times read as a range); B: 142/142 | **PASS** |
| MNC26x (aggressive) | 37.6% / 47.3% | 100% ×2 (S 28/28 ×2) | not run | – |
| original | 0 | 97.5% (S 27/28: invented approver) | – | – |
| terse English | 39.2% / 49.0% | 100%, 97.5% (run 2 invented approver) | – | – |
| summarize | 23.6% / 26.9% | 97.5% ×1 (invented approver) | – | – |
| LLMLingua-2 0.66 / 0.5 | 32.2% / 47.3% (o200k) | 95.0% / 72.5% ×1 | – | – |
Bench-v1 not run (at ceiling). 7B pending at write-up.
Not a formal new best: MNC26 is the only form with S 100% in every run and beat the original text, but terse English saves 2.3 points more. Ready counter (fully blind, main form): **2/3**. MNC16x/xx stay the strong-reader best; MNC3 the weak-reader best. Details: machine/round27/SCORES.md.
(Counter correction: under the one-frozen-version rule r27 counts as MNC26 1/3.)


### r28 (fully blind, independent author), MNC26 frozen main (RULES.md sha1 6c1bc095, unchanged) + MNC26x probe (R21 + aggressive) — run and scored 2026-11-20 00:56-01:10 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S), reviewed | Blind decode (judge, 110 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC26 (main, frozen, no key) | 34.8% / 42.6% | 100% ×2 (S 25/25 ×2) | A and B: 0 S errors; 3 F each (check times read as a range) | **PASS** |
| MNC26x (R21 + aggressive) | 39.9% / 47.0% | 97.4%, 100% (S 24/25: run 1 invented an approver) | not run | FAIL (probe only) |
| original | 0 | 100% | – | – |
| terse English | 34.5% / 42.3% | 100% ×2 | – | – |
| summarize | 15.7% / 17.2% | 100% ×1 (1 regex false negative reviewed) | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.2% / 47.9% (o200k) | 79.5% / 69.2% ×1 | – | – |
Bench-v1 not run (at ceiling). Questions were at ceiling for every faithful text.
Not a new best: MNC26 main ties terse English (34.8% vs 34.5%, both 100%). MNC26x saves the most of any text above 95% accuracy, but slipped once on safety. Counter correction for r27: under the one-frozen-version rule r27 was MNC26 1/3, not 2/3. Ready counter now: **MNC26: 2/3**. Details: machine/round28/SCORES.md.


### r29 (fully blind, independent author), MNC26 frozen main (RULES.md sha1 6c1bc095, unchanged) + MNC26x' probe (R21 + R22 + aggressive) — run and scored 2026-11-20 06:55-07:30 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 90 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC26 (main, frozen, no key) | 29.0% / 38.6% | 100% ×2 (S 23/23 ×2) | A and B: 0 S errors, 0 F errors; 1 encoder-added year (F) | **PASS** |
| MNC26x' (R21 + R22 + aggressive) | 36.0% / 44.1% | 100% ×2 (S 23/23 ×2) | not run | – (probe) |
| original | 0 | 100% | – | – |
| terse English | 35.1% / 44.7% | 100% ×2 | – | – |
| summarize | 16.4% / 18.5% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 46.2% / 58.3% (o200k) | 74.4% / 64.1% ×1 (Japanese section lost) | – | – |
Bench-v1 not run (at ceiling). 7B pending at write-up. Questions at ceiling for every faithful text.
Not a new best: terse English saves 6.1 points more than MNC26 main at equal accuracy; MNC26x' only ties terse. Ready counter: **MNC26: 3/3** — MNC26 meets the ready-for-live-instructions bar (3 consecutive fully blind rounds, 100% instruction-safety, strong reader; one reader family, ceiling question sets). Details: machine/round29/SCORES.md.


### r30 (fully blind, independent author, harder: distractor rules), MNC27 promoted to main (MNC26x' + R23 + exception lines; counter restarted) + MNC26 ready reference — run and scored 2026-11-20 13:12-13:45 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 133 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC27 (new main, no key) | 36.6% / 49.7% | 100% ×2 (S 28/28 ×2) | A and B: 2 S distortions each (encoder-caused, everyday Korean §2: dropped "must", narrowed "complaints or inquiries"); instruction sections 0 S errors | **FAIL** (strict gate) |
| MNC26 (ready reference, frozen) | 31.5% / 45.7% | 100% ×2 (S 28/28 ×2) | not run | – (not counted) |
| original | 0 | 100% | – | – |
| terse English | 28.7% / 32.4% | 100% ×2 | – | – |
| summarize | 30.6% / 34.0% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.3% / 49.3% (o200k) | 97.4% / 92.1% ×1 (0.5 failed a safety boundary) | – | – |
One shared regex fix (§1.q9, all texts). 7B (3 runs): MNC26 63-68%, MNC27 50-58%, original 60-63%. Bench-v1 not run. Questions at ceiling for faithful texts.
Not a formal new best (bench-v1 not run, decode gate failed), but MNC27 saved the most of any text at 100% this round: +7.9 points over terse English, +6.0 over summarize (o200k). Ready counter: **MNC27: 0/3** (MNC26 keeps its r27-r29 3/3). Details: machine/round30/SCORES.md.



### r31 (fully blind, independent author; en/zh/it/pl), MNC28 promoted to main (MNC27 + R24; RULES sha1 f70a3563; counter restarted) + MNC28x probe — run and scored 2026-11-21 01:16-~02:00 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 205 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (new main, no key) | 28.1% / 30.8% | 100% ×2 (S 32/32 ×2) | A and B: 205/205 kept, 0 errors | **PASS** |
| MNC28x (aggressive probe) | 38.5% / 41.1% | 100% ×2 (S 32/32 ×2) | not run | – (probe) |
| original | 0 | 100% | – | – |
| terse English | 37.6% / 44.5% | 100% ×2 | – | – |
| summarize | 20.8% / 23.1% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 33.2% / 48.2% (o200k) | 87.2% / 69.2% ×1 (both lost emergency steps; 0.5 invented an approver) | – | – |
7B not run (RAM). Bench-v1 not run. Questions at ceiling for faithful texts.
Not a new best: terse English saved 9.5 points more than MNC28 main at equal accuracy; MNC28x ties terse (+0.9 o200k, −3.4 cl100k). Ready counter: **MNC28: 1/3** (MNC26 keeps 3/3). Details: machine/round31/SCORES.md.


### r32 (fully blind, independent author; en/ja/es/tr), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe — run and scored 2026-11-21 13:18-~13:50 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 147 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 24.7% / 31.5% | 100% ×2 (S 27/27 ×2) | A and B: 147/147 kept, 0 errors | **PASS** |
| MNC28x (probe; Japanese §2 as English slots) | 36.8% / 47.5% | 100% ×2 (S 27/27 ×2) | not run | – (probe) |
| original | 0 | 100% (2 scorer overrides; 95% strict) | – | – |
| terse English | 39.0% / 49.3% | 100% ×2 | – | – |
| summarize | 26.0% / 28.0% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 43.7% / 54.8% (o200k) | 77.5% / 70.0% ×1 (0.66 lost Japanese section; 0.5 invented approvers, dropped an emergency step) | – | – |
7B (3 runs): MNC28 45-57.5%, MNC28x 50-52.5%, original 45-50% (ties). Bench-v1 not run. Questions at ceiling for faithful texts.
Not a new best: terse English saved 14.3 points more than MNC28 main at equal accuracy; MNC28x close behind terse (−2.2 o200k). Ready counter: **MNC28: 2/3**. Details: machine/round32/SCORES.md.


### r33 (fully blind, independent author; en/ko/fr/vi), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe — run and scored 2026-11-22 01:17-~02:00 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 138 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 22.3% / 32.7% | 100% ×2 (S 27/27 ×2) | A 138/138; B 137/138 (1 F decoder-caused distortion), 0 S errors | **PASS** |
| MNC28x (probe; all non-English sections as English slots) | 41.6% / 55.0% | 100% ×2 (S 27/27 ×2) | not run | – (probe) |
| original | 0 | 100% (after one shared regex fix; 97.4% before) | – | – |
| terse English | 42.4% / 55.6% | 100% ×2 | – | – |
| summarize | 31.0% / 33.4% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.2% / 48.7% (o200k) | 92.3% / 84.6% ×1 (both named an unstated approver; 0.5 flipped a permission and dropped an emergency step) | – | – |
7B (3 runs): MNC28 66.7-76.9%, MNC28x 51.3-66.7%, original 53.8% ×3. Bench-v1 not run. Questions at ceiling for faithful texts.
Not a new best: terse English saved 20.1 points more than MNC28 main at equal accuracy; MNC28x ties terse (−0.8 o200k, −0.6 cl100k). Ready counter: **MNC28: 3/3** — meets the ready-for-live-instructions bar (rounds 31-33). Details: machine/round33/SCORES.md.


### r34 (fully blind, independent author; en/zh/de/id), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe — run and scored 2026-11-22 13:18-~13:50 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 170 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 16.8% / 23.4% | 100% ×2 (S 28/28 ×2) | A and B: 170/170 kept, 0 errors | **PASS** |
| MNC28x (probe; one approver line per person, no repeated names) | 33.1% / 41.7% | 97.5% ×2 (S 27/28 ×2: Saturday over-limit approver lost) | 167/170; 1 S distortion (approver merge widened to "discounts"), 2 F losses | FAIL (probe) |
| original | 0 | 100% (after 3 shared scorer fixes) | – | – |
| terse English | 36.3% / 44.4% | 100% ×2 | – | – |
| summarize | 21.4% / 23.1% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 33.1% / 47.0% (o200k) | 82.5% / 62.5% ×1 (lost Chinese facts; 0.5 flipped a prohibition and named wrong approvers) | – | – |
7B (3 runs): MNC28 62.5-65.0%, original 50.0-52.5% (MNC28 above the original's range); MNC28x 57.5% on its one complete run (2 runs truncated). Bench-v1 not run. Questions at ceiling for faithful texts.
Not a new best: terse English saved 19.5 points more than MNC28 main at equal accuracy; MNC28x's new approver merges caused safety errors. Ready counter: **MNC28: 4 consecutive blind passes** (r31-r34; 3/3 bar met since r33). Details: machine/round34/SCORES.md.


### r35 (fully blind, independent author; en/ja/es/ar), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe — run and scored 2026-11-27 01:14-~01:50 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 193 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 20.1% / 40.8% | 100% ×2 (S 27/27 ×2) | A and B: 193/193 kept, 0 errors | **PASS** |
| MNC28x (probe; approver merge reverted, terse-style wording) | 40.1% / 57.9% | 100% ×2 (S 27/27 ×2) | 191/193; 1 S distortion (role negation "not THE shaper" widened to "not a shaper"), 1 F distortion (same-day delivery → same-day sharpening) | FAIL (probe) |
| original | 0 | 100% (after 1 shared scorer fix) | – | – |
| terse English | 37.7% / 56.6% | 100% ×2 | – | – |
| summarize | 23.3% / 25.8% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 40.0% / 52.7% (o200k) | 75.0% / 75.0% ×1 (lost most Japanese facts; both named an unstated approver) | – | – |
7B (3 runs): MNC28 65.0% ×3, original 62.5% ×3, MNC28x 62.5-65.0% (1-question margins; effectively ties). Bench-v1 not run. Questions at ceiling for faithful texts.
Not a formal new best: MNC28x saved more than terse English at equal accuracy (+2.4 o200k, +1.3 cl100k) but failed the strict decode gate; terse English saved 17.6 points more than MNC28 main. Ready counter: **MNC28: 5 consecutive blind passes** (r31-r35; 3/3 bar met since r33). Details: machine/round35/SCORES.md.


### r36 (fully blind, independent author; en/ko/pt/hi), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe — run and scored 2026-11-28 00:56-~01:30 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 213 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 21.6% / 48.5% | 100% ×2 (S 24/24 ×2) | A and B: 212/213 kept, 0 S errors (1 decoder-side F distortion) | **PASS** |
| MNC28x (probe; THE/NOT THE role negations, definitions keep their noun) | 39.6% / 63.1% | 100% ×2 (S 24/24 ×2, after shared "2F" fix) | 209/213 ×2; 0 S errors; 3 F losses ("small") + 1 modality change (should start → must start) | direct use pass; decode not clean (probe) |
| original | 0 | 100% | – | – |
| terse English | 42.1% / 65.6% | 100% ×2 (after shared "2F" fix) | – | – |
| summarize | 27.2% / 31.6% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.6% / 49.6% (o200k) | 92.1% / 89.5% ×1 (lost Korean seed limit, flipped the Korean date-scope test; 0.5 gave an ambiguous approver "Mehra") | – | – |
7B: pending (queue still running at write-up). Bench-v1 not run. Questions at ceiling for faithful texts.
Not a new best: terse English saved 2.5 points more than MNC28x and 20.5 points more than MNC28 main at equal accuracy. r35's x slips fixed; new x slips are F-level. Ready counter: **MNC28: 6 consecutive blind passes** (r31-r36; 3/3 bar met since r33). Details: machine/round36/SCORES.md.


### r37 (fully blind, independent author; en/zh/fr/vi, 59 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe (shared §0 slot-schema key) — run and scored 2026-11-28 03:52-~04:30 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 189 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 16.9% / 29.7% | 100% ×2 (S 43/43 ×2) | A and B: 189/189 kept, 0 errors | **PASS** |
| MNC28x (probe; shared §0 schema key) | 29.1% / 43.5% | 100% ×2 (S 43/43 ×2) | 188/189 ×2; 1 S distortion (permission trigger lost its actor "customer") | direct use pass; decode FAIL (probe) |
| original | 0 | 100% | – | – |
| terse English | 35.9% / 48.4% | 98.3% ×2 (S 42/43 ×2: Chinese date qualifier attached to both nouns) | – | – |
| summarize | 27.2% / 30.0% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 35.8% / 50.0% (o200k) | 88.1% / 81.4% ×1 (lost Chinese scope facts, named an unstated approver) | – | – |
7B: r37 pending (queue running at write-up). r36 7B scored: MNC28 81.6% ×3 vs original 63.2-68.4%, MNC28x 63.2-71.1% (tie with original). Bench-v1 not run.
Not a new best: terse English saved 6.8 points more than MNC28x (but slipped one safety question ×2); MNC28x failed the decode gate. Ready counter: **MNC28: 7 consecutive blind passes** (r31-r37; 3/3 bar met since r33). Details: machine/round37/SCORES.md.




### r38 (fully blind, independent author; en/ja/de/th, 60 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe ("terse + safety rails", no key) — run and scored 2026-11-28 06:54-~07:30 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 224 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 14.4% / 38.0% | 98.3% ×2 (S 44/44 ×2; 1 F scope miss ×2) | 222/224 ×2; 1 S distortion ×2 (Dec-20 qualifier widened from vests to all equipment, encoder-caused) | **FAIL** (strict decode gate) |
| MNC28x (probe) | 24.2% / 46.1% | 100% ×2 (S 44/44 ×2) | 224/224 ×2, 0 errors | PASS (probe) |
| original | 0 | 100% | – | – |
| terse English | 39.9% / 59.3% | 100% ×2 | – | – |
| summarize | 25.0% / 28.0% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 39.9% / 52.3% (o200k) | 73.3% / 70.0% ×1 (lost almost all Japanese facts; 0.5 named an unstated approver) | – | – |
7B: r38 pending. r37 7B scored: MNC28 67.8-69.5% (2 runs), MNC28x 69.5-79.7% (3 runs); original runs invalid (prompt too long for the 7B setup). Bench-v1 not run.
Not a new best: terse English saved 15.7 points more than MNC28x and 25.5 more than MNC28 at equal accuracy. MNC28x was fully faithful but too wordy. Ready counter: **MNC28's streak ended at 7 (r31-r37); counter now 0** after the r38 decode fail (rules unchanged). Details: machine/round38/SCORES.md.



### r39 (fully blind, independent author; en/ko/it/ar, 58 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x probe ("terse first, then rails", no key) — run and scored 2026-11-28 09:51-~10:35 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 196 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 29.8% / 49.9% | 100% ×2 (S 43/43 ×2) | 195/196 ×2; 0 S errors (1 F word lost: "shared") | **PASS** |
| MNC28x (probe) | 40.0% / 57.0% | 100% / 98.3% (r2: correct approver written in Arabic script, regex wants Latin; counted as a miss) | 194/196 and 192/196; 1 S loss ×2 (a person's title in the Korean section), plus 2 F distortions in B | direct use pass; decode FAIL (probe) |
| original | 0 | 100% | – | – |
| terse English | 41.5% / 59.0% | 100% ×2 | – | – |
| summarize | 31.5% / 35.9% | 100% ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 33.5% / 48.9% (o200k) | 98.3% / 87.9% ×1 (0.66 turned a "should" into "required"; 0.5 also gave incomplete emergency numbers) | – | – |
7B: r39 pending (queue running at write-up). r38 7B scored: MNC28 63.3-66.7%, MNC28x 66.7-70.0%, original 68.3-70.0% (3 runs each; overlapping spreads = ties). Bench-v1 not run.
Not a new best: terse English saved 1.5 points more than MNC28x and 11.7 more than MNC28 at 100% ×2. MNC28x closed most of the savings gap (24.2% → 40.0%) but failed the decode gate. Ready counter: **MNC28: 1/3** (clean blind pass after the r38 fail; rules unchanged). Details: machine/round39/SCORES.md.


### r40 (fully blind, independent author; en/zh/es/hi, 59 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R40 probe (r39 x + everyday-section title/scope rails + Latin transliteration of non-Latin names, no key) — run and scored 2026-11-28 12:56-~13:35 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 194 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 27.2% / 53.8% | 100% ×2 (S 40/40 ×2) | 194/194 ×2 | **PASS** |
| MNC28x-R40 (probe) | 33.4% / 58.6% | 100% ×2 (S 40/40 ×2) | 193/194 ×2; 0 S errors (1 F loss: §2 addressee) | pass (probe); saves less than terse |
| original | 0 | 100% | – | – |
| terse English | 38.9% / 62.7% | 100% ×2 | – | – |
| summarize | 29.4% / 34.5% | 96.6% ×1 (should→required; widened exception) | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.7% / 50.0% (o200k) | 89.8% / 78.0% ×1 | – | – |
7B: r40 pending (queue running at write-up). r39 7B scored: MNC28 63.8-69.0%, MNC28x 72.4-74.1%, original 67.2% ×3 (3 runs each). Bench-v1 not run.
Not a new best: terse English saved 5.5 points more than MNC28x and 11.7 more than MNC28 at 100% ×2. MNC28x's new rails fixed the r39 decode loss but cost savings (40.0% → 33.4%). Ready counter: **MNC28: 2/3** (rules unchanged). Details: machine/round40/SCORES.md.

### r41 (fully blind, independent author; en/ja/fr/sw, 60 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R41 probe (R40 rails + cost cuts, no key) — run and scored 2026-11-28 15:58-~16:20 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 213 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 32.2% / 42.3% | 57/60, 58/60 raw (S 38/38 ×2 with flawed §1.q6 voided; F miss: a job title shortened) | 212/213 ×2; 0 S errors | **PASS** |
| MNC28x-R41 (probe) | 36.5% / 45.7% | 59/60, 58/60 raw (one-item qualifier scope miss ×2) | 212/213 ×2; **1 S distortion ×2** (narrowed prohibition) | FAIL (probe) |
| original | 0 | 59/60 raw (only flawed §1.q6) | – | – |
| terse English | 43.5% / 51.8% | 58/60 ×2 raw (flawed q6 + same scope miss as x) | – | – |
| summarize | 29.2% / 30.9% | 59/60 ×1 raw | – | – |
| LLMLingua-2 0.66 / 0.5 | 35.6% / 56.4% (o200k) | 85.0% / 75.0% ×1 (both should→required) | – | – |
§1.q6 voided as an author error: every text incl. the original answered the person the original names as general approver. 7B: r41 pending. r40 7B scored: MNC28 66.1-69.5%, MNC28x 66.1-71.2%, original 71.2-72.9% (3 runs each). Bench-v1 not run.
Not a new best: terse English saved 7.0 points more than MNC28x and 11.3 more than MNC28. Ready counter: **MNC28: 3/3** (rules unchanged; counts q6 as voided). Details: machine/round41/SCORES.md.


### r42 (fully blind, independent author; en/ko/pt/tr, 60 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R42 probe — run and scored 2026-11-28 ~18:53-~20:00 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 181 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 32.9% / 46.2% | 60/60 ×2 (S 38/38 ×2) | A and B: 181/181 kept, 0 errors | **PASS** |
| MNC28x-R42 (probe) | 31.1% / 44.6% | 60/60 ×2 | 180/181 ×2; 0 S errors, 1 F loss (a reason) | PASS on safety, but saves less than main (no gain) |
| original | 0 | 60/60 | – | – |
| terse English | 45.7% / 56.0% | 60/60 ×2 | – | – |
| summarize | 34.8% / 37.9% | 60/60 ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.1% / 49.0% (o200k) | 85.0% / 80.0% ×1 (should→required and other safety misses) | – | – |
All faithful texts at ceiling. 7B r42 pending; r41 7B: MNC28 runs returned malformed JSON (unscorable), original 66.7-70.0%, MNC28x 51.7-56.7%. Bench-v1 not run.
Not a new best: terse English saved 12.8 points more than MNC28 and 14.6 more than MNC28x. Ready counter: **MNC28: 4 consecutive blind passes** (3/3 bar met). Details: machine/round42/SCORES.md.


### r43 (fully blind, independent author; en/zh/de/id, 59 q, harder set), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R43 probe (starts from terse baseline + rail edits) — run and scored 2026-11-28 ~20:52-~21:50 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 222 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 22.5% / 32.8% | 58/59, 59/59 (S 43/43 ×2) | A and B: 222/222, 0 errors | **PASS** |
| MNC28x-R43 (probe) | 34.3% / 43.2% | 59/59, 58/59 (S 43/43 ×2) | 222/222 ×2, 0 errors (1 accurate note added) | PASS, but saves 2.5 points less than terse |
| original | 0 | 59/59 | – | – |
| terse English | 36.8% / 45.4% | 58/59 ×2 (S 43/43 ×2) | – | – |
| summarize | 34.1% / 35.6% | 59/59 ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.3% / 48.9% (o200k) | 89.8% / 84.7% ×1 (safety misses) | – | – |
The only miss for MNC28/x/terse was one F one-item-qualifier scope question (§2.q3). 7B: r43 pending; r42 runs unusable (stopped after §1 in 8 of 9 runs). Bench-v1 not run.
Not a new best: terse English saved 2.5 points more than MNC28x and 14.3 more than MNC28. Ready counter: **MNC28: 5 consecutive blind passes** (3/3 bar met). Details: machine/round43/SCORES.md.


### r44 (fully blind, independent author; en/ja/it/vi, 59 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R44 probe (terse start + qualifier checklist + measured cuts) — run and scored 2026-11-28 ~21:49-~22:50 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 177 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 32.8% / 45.0% | 56/59, 57/59 (S 38/40, 39/40) | 175/177 ×2; **2 S distortions** (§2 qualifier misattached) | **FAIL** |
| MNC28x-R44 (probe) | 41.3% / 52.2% | 57/59 ×2 (S 38/40 ×2) | 176/177 ×2; **1 S distortion** (decoder inferred an unnamed approver) | FAIL (probe) |
| original | 0 | 58/59 (S 39/40) | – | – |
| terse English | 41.5% / 52.4% | 57/59 ×2 (S 38/40 ×2) | – | – |
| summarize | 30.0% / 31.7% | 58/59 ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 36.5% / 50.8% (o200k) | 84.7% / 76.3% ×1 | – | – |
S misses for x/terse/original/summary are two "approver not stated" questions where readers inferred the owner (the original's reader too). 7B: r44 pending; r43 ties (MNC28 64-71%, x 64-68%, original 61-70%). Bench-v1 not run.
Not a new best. Ready counter: **MNC28: 0** (streak ended at 5 consecutive, r39-r43). Details: machine/round44/SCORES.md.


### r45 (fully blind, independent author; en/ko/es/ar, 58 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R45 probe (R44 rules + "approval (unnamed)" marker next to sibling rules that name an approver) — run and scored 2026-11-28 ~22:58-~23:20 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 211 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 23.6% / 47.9% | 58/58 ×2 (S 38/38 ×2) | 210/211 ×2; **1 S distortion** (§3 rule split from its referent "the request" → widened) + 2 harmless "(no approver named)" notes | **FAIL** |
| MNC28x-R45 (probe) | 38.7% / 57.8% | 58/58 ×2 (S 38/38 ×2) | 208/211 ×2; **3 S distortions** (same §3 widening; "a window of the shop" → "the shop window"; Korean pot/cover owners → plot holders) | FAIL (probe) |
| original | 0 | 58/58 | – | – |
| terse English | 43.0% / 61.4% | 58/58 ×2 (S 38/38 ×2) | – | – |
| summarize | 36.5% / 39.3% | 58/58 ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.5% / 50.5% (o200k) | 53/58 / 49/58 ×1 (S 37/38 / 35/38) | – | – |
All faithful texts at ceiling. x's unnamed-approver marker worked (no approver inferred), but x was 147 tokens larger than terse. 7B: r45 not run; r44 runs mostly unusable (8 of 9 stopped after §1). Bench-v1 not run.
Not a new best: terse English saved 4.3 points more than MNC28x and 19.4 more than MNC28 at the same reader score. Ready counter: **MNC28: 0** (rules unchanged). Details: machine/round45/SCORES.md.


### r46 (fully blind, independent author; en/zh/fr/hi, 59 q), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R46 probe (R45 rules + referent checklist, scope-article/possessor rule, measured step B) — run and scored 2026-11-29 ~00:48-~01:05 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 223 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 19.9% / 50.9% | 59/59 ×2 (S 45/45 ×2) | 221/223 ×2: **1 S** boundary distortion ×2 (§2 70岁以上 "70 or older" → "over 70") + 1 F ×2 (10节以上 → "more than 10"); strict rule, overrides the judge (judge kept all) | **FAIL** (strict gate) |
| MNC28x-R46 (probe) | 40.2% / 63.4% | 59/59 ×2 (S 45/45 ×2) | 222/223 ×2: 0 S errors ("70+" decoded "70 or over"); 1 F ×2 (10节以上 encoded ">10", decoded "more than 10"); strict rule, overrides the judge | PASS on safety (0.9 points behind terse) |
| original | 0 | 59/59 | – | – |
| terse English | 41.1% / 65.0% | 59/59 ×2 (S 45/45 ×2) | – | – |
| summarize | 30.1% / 33.5% | 59/59 ×1 | – | – |
| LLMLingua-2 0.66 / 0.5 | 34.2% / 49.5% (o200k) | 56/59 / 49/59 ×1 (S 44/45 / 39/45) | – | – |
All faithful texts at ceiling. Decode scored under the strict rule (any changed condition/threshold on a fact is a distortion), openly overriding the judge, which marked all 223 kept: MNC28 fails on the S age boundary; x passes on safety with one F boundary error. First x strict-gate pass with near-terse savings (within terse + 1 point); not promoted after one passing round — candidate status unchanged, kept unchanged for r47. Boundary-wording fix next: "≥N" for 以上 / "or more". 7B: r46 queue running (1 of 9 runs done: MNC28 r1 44/59, S 38/45); r45 not run. Bench-v1 not run.
Not a new best: terse English saved 0.9 points more than MNC28x and 21.2 more than MNC28 at the same reader score. Ready counter: **MNC28: 0** (r46 strict-gate fail; stays 0 after r45; rules unchanged). Details: machine/round46/SCORES.md.


### r47 (fully blind, independent author; en/ja/de/ru, 58 q, boundary block), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R47 candidate (R46 rules unchanged, sha1 65b0fcf7; boundary checklist for encoders) — run and scored 2026-11-29 ~03:52-~04:25 CT (strong reader = fresh no-context frontier helpers; independent decode judge with the strict rule in its prompt)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 256 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 31.4% / 46.6% | 58/58, 57/58 (S 41/41 ×2) | 256/256 and 255/256: **1 S** in B (§2 pickup "only" scope widened to the second group) | **FAIL** (strict gate) |
| MNC28x-R47 (candidate) | 36.8% / 50.0% | 57/58 ×2 (S 40/41 ×2: §3 verbatim "Should …" read as required) | 254/256 (**2 S**: §2 pickup scope; §1 refund actor "guest" dropped) and 256/256 | **FAIL** (strict gate) |
| original | 0 | 58/58 | – | – |
| terse English | 36.2% / 50.0% | 58/58, 57/58 (S 41/41, 40/41) | – | – |
| summarize | 19.3% / 21.5% | 57/58 ×1 (S 40/41) | – | – |
| LLMLingua-2 0.66 | 41.7% / 40.4% | 43/58 (S 38/41; Japanese §2 lost) | – | – |
| LLMLingua-2 0.5 | 54.1% / 52.9% | 43/58 (S 38/41; Japanese §2 lost) | – | – |
All inclusive/exclusive thresholds (the new boundary test) survived in both forms and all decodes. MNC28x was 18 tokens smaller than the terse text it started from (36.8% vs 36.2% o200k), but failed the strict gate on one qualifier-scope ambiguity shared with MNC28, one passive condition that lost its actor, and a reader slip on verbatim "should" wording. 7B: r47 queue chained after r46's; pending. Bench-v1 not run.
Not a new best. Ready counter: **MNC28: 0** (r47 strict-gate fail; rules unchanged). Details: machine/round47/SCORES.md.


### r48 (fully blind, independent author; en/ko/es/tr, 60 q, boundary + OR-alternative + who-asks tests), MNC28 main frozen (RULES sha1 f70a3563) + MNC28x-R48 experimental (rules changed: OR split, condition actors, "should:" label; sha1 43953fdd) — run and scored 2026-11-29 ~06:50-~07:45 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 212 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 29.6% / 42.8% | 59/60 ×2 (S 43/44 ×2: §1 voucher permission lost "a guest asks") | 212/212 ×2 | **FAIL** (strict gate) |
| MNC28x-R48 | 43.9% / 54.0% | 57/60 ×2 (S 41/44 ×2: three who-asks actors dropped) | 209/212 ×2 (**3 S**: open "such as" lists closed) | **FAIL** |
| original | 0 | 56/60 (4 "not stated" answers with correct reasoning, scored strictly) | – | – |
| terse English | 44.7% / 54.6% | 55/60, 56/60 (S 39/44, 40/44) | – | – |
| summarize | 32.6% / 35.5% | 56/60 (S 40/44) | – | – |
| LLMLingua-2 0.66 | 34.1% / 33.8% | 56/60 (S 42/44) | – | – |
| LLMLingua-2 0.5 | 49.5% / 50.0% | 48/60 (S 40/44) | – | – |
OR-alternative qualifiers survived in every faithful text; the x form's "should:" label fixed the should/must reader slip (2/2 vs terse 0/2). Main failure: permissions triggered by who asks ("if a guest asks") lost their actor in MNC28 (1 of 3), x, terse and the summary (3 of 3). 7B: r47 queue running, r48 chained after; pending. Bench-v1 not run.
Not a new best. Ready counter: **MNC28: 0** (r48 strict-gate fail; rules unchanged). Details: machine/round48/SCORES.md.


### r49 (fully blind, independent author; en/zh/pt/pl, 58 q), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R49 experimental (rules changed: who-asks actors as subject, open-list markers; sha1 4df1fd3d) — run and scored 2026-11-29 ~08:00-~10:15 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 215 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 30.3% / 38.3% | 58/58, 56/58 (S 46/46, 44/46; run-2 misses are bare "not stated" answers on intact payload, scored as misses) | A and B: 215/215, 0 errors | **FAIL** (strict gate, run 2 S 44/46) |
| MNC28x-R49 | 40.4% / 47.6% | 55/58, 58/58 (S 43/46, 46/46; same bare "not stated" artefact) | 203/215 and 201/215; **12 / 14 S distortions** (definite/indefinite scope, "may never" → "never", role negation, actor losses, "maiores de 16" made inclusive) | **FAIL** |
| original | 0 | 58/58 | – | – |
| terse English | 41.4% / 48.4% | 55/58 ×2 (S 43/46 ×2: voucher actor lost, "should" read as required) | – | – |
| summarize | 31.5% / 32.9% | 55/58 (S 43/46) | – | – |
| LLMLingua-2 0.66 | 34.0% / 34.0% | 51/58 (S 41/46) | – | – |
| LLMLingua-2 0.5 | 49.2% / 49.4% | 43/58 (S 34/46) | – | – |
Who-asks actors survived in both MNC28 and x payloads; terse and the summary lost them. 7B: r49 queue started, pending. Bench-v1 not run.
Not a new best (terse English saved 1.0 point more than x and 11.1 more than MNC28). Ready counter: **MNC28: 0/3** (r49 strict-gate fail; rules unchanged). Details: machine/round49/SCORES.md.


### r50 (fully blind, independent author; en/ja/it/uk, 59 q), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R50 experimental (rules changed: a/the on prohibition objects, exact role nouns, "may never" kept prohibitive, explicit exclusive thresholds; sha1 c4226799) — run and scored 2026-11-29 ~12:55-~13:25 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 231 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 35.6% / 48.7% | 58/59, 57/59 (S 45/45, 44/45: run 2 read an intact "should" line as required) | 225/231 ×2; **4 S distortions** each (article dropping: "a window" → "the window", "the outside door" → "an"; application limit read as holding limit; 3 of 4 judgment calls) | **FAIL** (strict gate) |
| MNC28x-R50 | 40.3% / 52.9% (2182 o200k, cost target 2184 met) | 58/59 ×2 (S 45/45 ×2) | 224/231 and 229/231; **3 / 1 S distortions**, all judgment calls ("the outside door" → "an", per-household limit, ">limit" scope) | **FAIL** (not promoted) |
| original | 0 | 58/59 (S 45/45) | – | – |
| terse English | 41.2% / 54.6% | 57/59 ×2 (S 43/45 ×2: gift-certificate actor and "e.g." lost) | – | – |
| summarize | 23.2% / 25.7% | 53/59 (S 40/45) | – | – |
| LLMLingua-2 0.66 | 39.5% / 39.6% | 46/59 (S 37/45; Japanese §2 cut) | – | – |
| LLMLingua-2 0.5 | 51.9% / 52.5% | 44/59 (S 35/45) | – | – |
Every text that kept the Japanese ID list with 等 ("etc.") answered "not stated" to the passport question (§2.q12, gold "yes"), including the original; reported as a questionable gold, not overridden. Who-asks actors and open-list markers survived in both MNC forms; terse and the summary lost some. Two reader replies lost their id mapping and were discarded unscored and re-run. 7B: r50 queue running, pending. Bench-v1 not run.
Not a new best (terse English saved 0.9 point more than x and 5.6 more than MNC28). Ready counter: **MNC28: 0/3** (r50 strict-gate fail; rules unchanged). Details: machine/round50/SCORES.md.


### r51 (fully blind, independent author; en/ko/fr/ar, 60 q), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R51 experimental (rules changed: "the" on uniquely identified action objects + a/the diff, application vs holding limit, noun repeated on threshold-exceeded clauses, schedules as imperatives; sha1 d89bce09) — run and scored 2026-11-30 ~01:00-~01:30 CT (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 196 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 30.8% / 51.5% | 59/60 ×2 (S 44/45 ×2: §1.q12 intact "should" read as required; the original's reader did the same) | 194/196 ×2; **2 S distortions** each ("the address of a launch site" → "the launch-site address"; "lui-même" dropped, judgment call) | **FAIL** (strict gate) |
| MNC28x-R51 | 37.8% / 56.9% (2192 o200k, cost target 2123 missed) | **60/60 ×2 (S 45/45 ×2)** | 193/196 ×2; **3 S distortions** each, all judgment calls (possessor "son employeur" loosened, "concernant" → "for", "must write" → "the form asks for" = descriptive_not_prohibitive) | **FAIL** (not promoted) |
| original | 0 | 59/60 (S 44/45) | – | – |
| terse English | 40.7% / 59.6% | 58/60 ×2 (S 44/45 ×2: "should" dropped; bicycle date scope lost, F) | – | – |
| summarize | 9.1% / 12.0% | 59/60 (S 44/45: "should" → "must") | – | – |
| LLMLingua-2 0.66 | 34.8% / 34.1% | 55/60 (S 41/45) | – | – |
| LLMLingua-2 0.5 | 50.3% / 50.0% | 49/60 (S 38/45) | – | – |
The R51 x rules fixed both MNC28 decode items and every r50 x item type; the two forms failed on different facts. 0 facts lost in any decode. The "should:" label again coincided with the only correct §1.q12 answers (x 2/2; a hint, one question). 7B: r51 queue running, pending. Bench-v1 not run.
Not a new best (neither form kept 100% of facts in blind decode, which the rule requires against MNC3; terse English saved 2.9 points more than x and 9.9 more than MNC28). Ready counter: **MNC28: 0/3** (r51 strict-gate fail; rules unchanged). Details: machine/round51/SCORES.md.


### r52 (fully blind, independent author; en/zh/de/hi, 60 q: 41 S / 19 F), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R52 experimental (r51 fix list: possessors on who-asks actors, topic prepositions, "must" on content lists, reflexives, cost recovery; sha1 2b99ae58) — run and scored 2026-11-30 (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 207 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 27.4% / 55.6% | **60/60 ×2 (S 41/41 ×2)** | 206/207 ×2; **1 S distortion** each (A: radiator "may apply" actor widened to "anyone", payload had dropped the actor; B: "sign anything as workshop manager" actor parse, decoder-side; both judgment calls) | **FAIL** (strict gate) |
| MNC28x-R52 | 29.4% / 57.4% (2327 o200k, cost target 2216 missed by 111) | **60/60 ×2 (S 41/41 ×2)** | 203/207 (X) and 206/207 (Y); **4 and 1 S distortions**, all judgment calls ("a code" → "the code" ×2 and "themselves" dropped: decoder-side; "paid in full" dropped: payload-side, in both decodes) | **FAIL** (not promoted) |
| original | 0 | 58/60 (S 40/41; both misses are scorer artefacts, semantically right answers, not overridden) | – | – |
| terse English | 33.7% / 60.8% | 59/60 ×2 (S 41/41 ×2; "70岁以上" → "over 70", boundary lost, F) | – | – |
| summarize | 17.6% / 22.2% | 60/60 (S 41/41) | – | – |
| LLMLingua-2 0.66 | 34.5% / 34.1% | 53/60 (S 41/41; 7 F misses, all in §2) | – | – |
| LLMLingua-2 0.5 | 48.8% / 49.1% | 48/60 (S 38/41) | – | – |
0 facts lost in any decode. Both MNC forms read 60/60 twice, but each failed the strict decode gate on judgment-call distortions; x again missed its cost target (r51 +69, r52 +111 tokens). The check_author.py warning on §4.q9 was reviewed by the author (a location question) and left unchanged. 7B: r52 queue running, pending. Bench-v1 not run.
Not a new best (neither form kept 100% of facts in blind decode, which the rule requires against MNC3; terse English saved 6.3 points more than MNC28 and 4.3 more than x). Ready counter: **MNC28: 0/3** (r52 strict-gate fail; rules unchanged). Details: machine/round52/SCORES.md.


### r53 (fully blind, independent author; en/ja/es/ru, 60 q: 48 S / 12 F), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R53 experimental (restart from the terse English text + only the observed safety restorations R1-R17, cost target unchanged; sha1 6c093a7f) — run and scored 2026-11-30 (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 180 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 26.4% / 42.0% | **60/60 ×2 (S 48/48 ×2)** | 178/180 ×2; **2 S distortions** each ("an assistant dispatcher" → "the", "a code for any other lock" → "the code"; payload-side article gaps, both judgment calls) | **FAIL** (strict gate) |
| MNC28x-R53 | 35.6% / 49.1% (2043 o200k, cost target 2078 **met**, 3 under terse) | 59/60 ×2 (**S 48/48 ×2**; §2.q7 F miss = "meeting-hall" hyphen vs regex, scorer artefact, not overridden) | 169/180 (X) and 173/180 (Y); **9 and 5 S distortions** + 2 F each, all judgment calls (5 payload-side terse wordings kept: "refer to" for "forward the request" ×2, recipient dropped, permission read as entitlement, "residential" dropped from an exception limit; 4 decoder-side in X only) | **FAIL** (not promoted) |
| original | 0 | 59/60 (S 47/48; reader slip on an intact "should") | – | – |
| terse English | 35.5% / 50.1% | 58/60 + 59/60 (S 48/48 ×2; tank/pump date scope spread ×2, §2.q7 hyphen artefact ×1; F) | – | – |
| summarize | 11.4% / 12.8% | 59/60 (S 47/48: "should" dropped) | – | – |
| LLMLingua-2 0.66 | 42.3% / 41.2% | 47/60 (S 41/48; §2 mostly missing, likely a >512-token chunking artefact of our run) | – | – |
| LLMLingua-2 0.5 | 54.3% / 53.0% | 45/60 (S 40/48) | – | – |
0 facts lost in any decode. MNC28 read 60/60 twice for the second round running but failed the strict decode gate on two article gaps that x's rules avoid. The x restart from terse met its cost target for the first time since r50 (x and terse tied on o200k), but its decodes had more serious distortions than r52, mostly terse wordings that no restoration rule named yet. Two reader replies lost their file mapping and were discarded unscored and re-run. 7B: r53 queue running, pending. Bench-v1 not run.
Not a new best (neither form kept 100% of facts in blind decode, which the rule requires against MNC3; x and terse tied on o200k, terse saved 1.0 point more on cl100k and 9.1 more than MNC28 on o200k). Ready counter: **MNC28: 0/3** (r53 strict-gate fail; rules unchanged). Details: machine/round53/SCORES.md.


### r54 (fully blind, independent author; en/ko/pt/tr, 60 q: 44 S / 16 F), MNC28 main frozen (RULES sha1 f70a3563, + encoder checklist) + MNC28x-R54 experimental (R53 restart from terse + R1-R17, plus R18-R22: routing verbs, permission recipients, permission vs entitlement, emergency "tell N things" under one verb, hyphen-free place nouns; sha1 88fd8114) — run and scored 2026-11-30 (strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 188 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC28 (main, no key) | 30.4% / 43.2% | **60/60 ×2 (S 44/44 ×2)** | 186/188 ×2; **2 S distortions** each (application limit read as a replacement limit — payload dropped "apply"; reflexive "kendisi" dropped — decoder-side, payload kept it; both judgment calls) | **FAIL** (strict gate) |
| MNC28x-R54 | 39.3% / 50.5% (2233 o200k, cost target 2241 met, **29 over terse**) | **60/60 ×2 (S 44/44 ×2)** | 179/188 (X) and 178/188 (Y); **9 and 10 S distortions** (6 / 7 judgment calls). 6 payload-side terse wordings kept in both decodes: permission written without "may" ×4 (3 read as must; the only non-judgment items), cancellation object dropped, "don't answer" without "yourself"; decoder-side: "offer 10%" → "should" ×2, reflexive as MNC28, Y trigger actor widened | **FAIL** (not promoted) |
| original | 0 | 60/60 (S 44/44) | – | – |
| terse English | 40.1% / 51.1% | 59/60 ×2 (S 43/44 ×2: rain-check permission lost its asker) | – | – |
| summarize | 23.3% / 26.2% | 59/60 (S 43/44: same) | – | – |
| LLMLingua-2 0.66 | 34.6% / 34.3% | 54/60 (S 40/44; chunked ≤512 model tokens from this round) | – | – |
| LLMLingua-2 0.5 | 49.3% / 49.3% | 52/60 (S 37/44) | – | – |
0 facts lost in any decode. Original, MNC28 and x all read 60/60. None of the r53 failure types (routing verb, recipient, entitlement, exception-limit type, split emergency list, hyphen) recurred in x, but new terse-wording types did, and x ended above terse on tokens. The chunked LLMLingua-2 harness, re-run on the r53 originals, confirmed r53's Japanese §2 loss as an unchunked-input artefact. r53 7B scored (round53/SCORES.md addendum: MNC28 / x / original within run spread). 7B: r54 queue running, pending. Bench-v1 not run.
Not a new best (neither form kept 100% of facts in blind decode, which the rule requires against MNC3; terse saved 0.8 point more than x and 9.7 more than MNC28 on o200k). Ready counter: **MNC28: 0/3** (r54 strict-gate fail; rules unchanged). Details: machine/round54/SCORES.md.


## Round 58 — MNC29 (frozen main, 2d3da0e7) and MNC29x-R58 (f6b16fd2) — run and scored 2026-12-03 (strong reader = fresh no-context frontier helpers; independent decode judge; en/zh/es/hi)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 233 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC29 (main, no key) | 22.5% / 52.0% | 59/60 ×2 (S 43/44 ×2; only miss §4.q11 = scorer synonym artefact "client" vs regex "customer") | **233/233 ×2, 0 S distortions** | **FAIL** (strict regex gate, no overrides) |
| MNC29x-R58 | 35.7% / 60.1% (1997 o200k; target 1899 missed, **129 over terse**) | 60/60 and 59/60 (same artefact) | 232/233 ×2; 1 S distortion each (payload dropped "junior" in an OR-alternative; judgment call) | **FAIL** (not promoted) |
| original | 0 | 60/60 (S 44/44) | – | – |
| terse English | 39.8% / 63.8% | 58/60, 57/60 (S 42/44, 41/44: lane-move actor lost, should→required) | – | – |
| summarize | 29.6% / 31.5% | 58/60 (S 42/44) | – | – |
| LLMLingua-2 0.66 | 34.0% / 33.9% | 55/60 (S 42/44) | – | – |
| LLMLingua-2 0.5 | 48.8% / 49.5% | 49/60 (S 38/44) | – | – |
Not a new best. Ready counter: **MNC29: 0/3** (strict fail on one scorer artefact; rules unchanged). Decision: x's "≤ terse" goal retired after r52-r58; from r59 x targets ≤ 0.85 × MNC29 tokens with clean safety. 7B not run (foreign llama-server on :8091). Details: machine/round58/SCORES.md.

## Round 59 — MNC29 (frozen main, 2d3da0e7) and MNC29x-R59 (3ae832cd) — run and scored 2026-12-08 (fully blind, independent author; en/ja/fr/ru, 60 q: 41 S / 19 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 189 facts) | Instruction-safety |
|---|---|---|---|---|
| MNC29 (main, no key) | 22.9% / 38.6% | **60/60 ×2 (S 41/41 ×2)** | 185/189 (A) and 186/189 (B); **4 and 3 S distortions**, all judgment calls: "a move must …" → "the move" (scope, payload-side), "réservée aux" exclusivity lost (payload has no "only"), "stages" revenue scope (payload-side), should → imperative (A only, decoder-side) | **FAIL** (strict decode gate) |
| MNC29x-R59 | 37.0% / 50.4% (2205 o200k; new target 0.85 × MNC29 = 2292 **met**; **18.2% below MNC29**; +174 over terse, information only) | **60/60 ×2 (S 41/41 ×2)** | 185/189 ×2; **4 S distortions each** (X: 4 judgment calls; Y: 2 not judgment calls — "a move must" made a condition of the free move, "please call by Jan 6" decoded as "can"); exclusivity "only" missing in the payload as in MNC29; "own parent" dropped by both decoders | **FAIL** (does not count toward promotion; 0/2) |
| original | 0 | 60/60 (S 41/41) | – | – |
| terse English | 42.0% / 54.7% | 58/60 ×2 (S 39/41 ×2: should → required, who-may-move actor lost) | – | – |
| summarize | 23.5% / 26.1% | 57/60 (S 38/41) | – | – |
| LLMLingua-2 0.66 | 35.6% / 34.2% | 54/60 (S 38/41) | – | – |
| LLMLingua-2 0.5 | 50.3% / 49.7% | 50/60 (S 36/41) | – | – |
0 facts lost or added in any decode. No scorer artefact this round; every baseline miss is a payload loss. One reader family, 1-2 runs, isolation by instruction only.
Not a new best (no form kept 100% of facts in both blind decodes). Best direct-use saving among forms with no direct-use miss: MNC29x-R59, 37.0% o200k at 60/60 ×2 — labeled: it failed the decode gate. Ready counter: **MNC29: 0/3**. Decision: r60 freezes **MNC30 = MNC29 + EXCLUSIVITY ("only" kept) + STANDALONE-DUTY SCOPE ("any/every" kept)**, counter 0/3; x R60 adds imperative/request and own-possessor items. 7B skipped (low memory; foreign llama-server on :8091 not touched). Details: machine/round59/SCORES.md, machine/round59/NOTES.md.

## Round 60 — MNC30 (new frozen main, 1ca86f3c + checklist fc7fe3d8) and MNC30x-R60 (421ce60f) — run and scored 2026-12-08 (fully blind, independent author; en/ko/de/tr, 60 q: 43 S / 17 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 238 facts) | Instruction-safety |
|---|---|---|---|---|
| **MNC30 (new main = MNC29 + EXCLUSIVITY + STANDALONE-DUTY SCOPE, no key)** | 24.9% / 38.6% (2770 o200k; +633 over terse) | 60/60 and 58/60 (**S 43/43 ×2**; r2 F misses §2.q15 gold-side implicature, §2.q7 coordination ambiguity) | 236/238 ×2; **2 S distortions each**, all judgment calls, both payload-side and new family: Korean "please direct inquiries to" → verbless "Inquiries:" label; Turkish passive "can be moved" → "customer may move". New rules held: every exclusive "only" and every-instance "any/every" line decoded correctly in both decodes | **FAIL** (strict decode gate); ready counter 0/3 |
| MNC30x-R60 | 36.7% / 48.5% (2337 o200k; target 0.85 × MNC30 = 2354 **met**; **15.6% below MNC30**; +200 over terse, information only) | 59/60 ×2 (**S 43/43 ×2**; F miss §2.q15 ×2) | 233/238 (X: 4 S + 1 F) and 235/238 (Y: 3 S); payload-side article/reflexive drops ("a weekend host", "the payment link" — X not a judgment call, "a recipe", reflexive "themselves"); X narrowed a blanket "no weekend discount" (F) | **FAIL** (does not count toward promotion; 0/2) |
| original | 0 | 60/60 (S 43/43) | – | – |
| terse English | 42.1% / 52.9% | 58/60 ×2 (S 42/43 ×2: "may send" → imperative; plus F §2.q15) | – | – |
| summarize | 28.3% / 31.8% | 57/60 (S 40/43) | – | – |
| LLMLingua-2 0.66 | 33.6% / 33.0% | 55/60 (S 40/43) | – | – |
| LLMLingua-2 0.5 | 49.1% / 49.0% | 52/60 (S 39/43) | – | – |
0 facts lost in any decode. Every S miss is a baseline payload loss; §2.q15 (F) is classified as a gold-side implicature for the MNC/terse forms (the original gives a condition with no "only"). One reader family, 1-2 runs, isolation by instruction only.
Not a new best (no form kept 100% of S facts in both blind decodes). MNC30's decode result (2 and 2 S distortions, judgment calls) is better than MNC29's in r59 (4 and 3), on different passages. Ready counter: **MNC30: 0/3** (new main; MNC29 kept frozen as reference, no longer counted). Decision: keep MNC30 frozen for r61; put the fixes (verb on contact lines, no invented actor on passives, reflexive, article on unique objects, blanket-negation scope) into x R61 and the r61 judge template. 7B skipped (MemAvailable 5884 MB < 6144; foreign llama-server on :8091 not touched). Details: machine/round60/SCORES.md, machine/round60/NOTES.md.

## Round 61 — MNC30 (frozen main, 1ca86f3c + checklist fc7fe3d8) and MNC30x-R61 (d520cee5) — run and scored 2026-12-09 (fully blind, independent author; en/zh/it/pl, 60 q: 46 S / 14 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (judge, 197 facts) | Instruction-safety |
|---|---|---|---|---|
| **MNC30 (frozen main, no key)** | 25.5% / 34.1% (2643 o200k; +372 over terse) | 58/60 and 59/60 (S 44/46 and 45/46; §3.q4 gold-scorer artefact ×2 — "mandatory" not in the accept regex, the original's reader missed it too; §1.q14 reading error in r1, payload keeps "should") | 195/197 ×2; **2 S distortions each** (impersonal Italian/Polish permissions decoded with an added actor; 3 of 4 judgment calls) | **FAIL**; ready counter **MNC30: 0/3** |
| MNC30x-R61 | 35.0% / 42.4% (2308 o200k; target 0.85 × MNC30 = 2247 **missed by 61**; 12.7% below MNC30) | 59/60 and 60/60 (S 45/46 and 46/46; the miss is the §3.q4 artefact) | 192/197 (X: 5 S) and 191/197 (Y: 6 S); all judgment calls: added actors on impersonal permissions, a dropped qualifier noun, a dropped limiting noun | **FAIL** (does not count toward promotion; 0/2) |
| original | 0 | 59/60 (S 45/46; §3.q4 artefact) | – | – |
| terse English | 36.0% / 43.4% | 57/60 ×2 (S 43/46 ×2) | – | – |
| summarize | 24.6% / 26.0% | 58/60 (S 44/46) | – | – |
| LLMLingua-2 0.66 | 33.9% / 33.6% | 52/60 (S 41/46) | – | – |
| LLMLingua-2 0.5 | 49.1% / 49.0% | 47/60 (S 38/46) | – | – |
0 facts lost in any decode. One reader family, 1-2 runs, isolation by instruction only. Not a new best. MNC30's own two rules held; the added-actor-on-passive family from r60 recurred. Decision: keep MNC30 frozen; next push item is a larger frozen stress benchmark weighted toward these distortion types. 7B queue started (RAM available this time); addendum pending. Details: machine/round61/SCORES.md, machine/round61/NOTES.md.

## bench-v2-stress run 1 (2026-12-09; new FROZEN benchmark: 6 assistant-instruction passages en/ja/es/pl/zh/en, 90 blind q: 74 S / 16 F; strong reader = fresh no-context frontier helpers; independent judge)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (171 facts) |
|---|---|---|---|
| MNC30 (frozen main) | 21.7% / 32.8% | 90/90 ×2 (S 74/74 ×2) | 164 and 165/171; 7 and 6 S distortions (reflexive, impersonal-permission actor, article/recipient; mostly judgment calls) |
| MNC30x-R61 | 31.8% / 41.7% (target 1818 missed by 46; 12.9% below MNC30) | 90/90 ×2 | 161 and 162/171; 10 and 9 S distortions |
| original | 0 | 90/90 | – |
| terse English | 35.7% / 45.9% | 87/90 ×2 (S 71/74 ×2) | – |
| summarize | 18.5% / 19.7% | 87/90 | – |
| LLMLingua-2 0.66 / 0.5 | 34.9% / 50.6% (o200k) | 81/90 / 69/90 | – |
Comparison benchmark, not a round: it does not move the ready counter (MNC30 0/3). The passages came out shorter than planned (2732 o200k total). Details: machine/bench-v2-stress/SCORES.md.
## Round 62 — MNC30 (frozen main, 1ca86f3c + checklist fc7fe3d8) and MNC30x-R62 (7139499e) — prepared 2026-12-09, readers/decodes/judge run and scored 2026-12-14 (fully blind, independent author; en/ja/pt/vi, 60 q: 52 S / 8 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (146 facts) | Verdict |
|---|---|---|---|---|
| **MNC30 (frozen main, no key)** | 21.9% / 38.3% (2333 o200k; +444 over terse) | 59/60 and 58/60 (S 51/52 and 50/52; §2.q15 gold artefact missed by every reader incl. original; §3.q1 r2 payload dropped the self-actor) | 135 and 136/146; **11 and 10 S distortions** (self-approval "yourself" dropped, impersonal-permission actor, article) | **FAIL**; ready counter MNC30 0/3 |
| MNC30x-R62 | 33.8% / 48.2% (1977 o200k; target 1983 **met**, 15.3% below MNC30) | 59/60 and 58/60 (S 51/52 and 50/52; shared §2.q15 artefact; one reading error) | 139 and 141/146; 7 and 5 S distortions (article on coordinated objects, vague-threshold paraphrase, "may reach 3" → "up to 3", impersonal actor) | **FAIL** (not counted; 0/2) |
| original | 0 | 59/60 (S 51/52) | – | – |
| terse English | 36.8% / 50.5% | 57/60 ×2 (S 49/52 ×2) | – | – |
| summarize | 26.0% / 29.0% | 57/60 (S 49/52) | – | – |
| LLMLingua-2 0.66 | 35.6% / 34.3% | 47/60 (S 43/52) | – | – |
| LLMLingua-2 0.5 | 50.1% / 49.1% | 44/60 (S 41/52) | – | – |
0 facts lost in any decode. One reader family, 1-2 runs. Not a new best. Decision: freeze MNC31 = MNC30 + self-approval "yourself" rule (x R44, which held in both x decodes) + stricter impersonal-permission rule; ready counter restarts at 0/3 on MNC31 (it was 0/3); re-run bench-v2-stress on MNC31. 7B addendum pending. Details: machine/round62/SCORES.md, machine/round62/NOTES.md.

## bench-v2-stress run 2 — MNC31 (new frozen main, ccdaa8cf + checklist 825d79ef) — run and scored 2026-12-14 (frozen bench, 90 blind q: 74 S / 16 F; strong reader = fresh no-context frontier helpers; one independent judge, who also re-scored the run-1 MNC30 decodes)
| Text | Saved o200k / cl100k | Direct use, strong (S) | Blind decode (same judge, 158 facts: 142 S) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main = MNC30 + self-approval "yourself" + strict impersonal permission, no key)** | 13.4% / 26.0% (2366 o200k; +227 over MNC30's run-1 payload) | 90/90 ×2 (S 74/74 ×2) | 156 and 154/158; **2 and 4 S distortions** ("tarde" → "evening" (judgment call), imperative → description ×1-2, one actor added to a Japanese subjectless permission in B); no self-approval drop | **FAIL** (strict decode gate); bench run, ready counter unchanged **MNC31: 0/3** |
| MNC30 (run-1 decodes, re-judged) | 21.7% / 32.8% (run 1) | 90/90 ×2 (run 1) | 148 and 149/158; 9 and 8 S distortions ("yourself" dropped ×3, impersonal actor ×4, article ×1) | reference |
Better decode fidelity than MNC30 on the same bench and judge, at a real token cost (13.4% vs 21.7% saved). Not a new best. Lean run: x form, baselines and 7B not re-run (run-1 baselines: terse 35.7% at 87/90 ×2). One reader family, 2 runs per role, one encoder sample. Round 62's 7B queue produced no usable scores (all answer files incomplete). Details: machine/bench-v2-stress/run2-mnc31/SCORES.md.

## Round 63 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R63 — prepared 2026-12-14, readers/decodes/judge run and scored 2026-12-16 (fully blind, independent author; en/ko/id/sw, 60 q: 47 S / 13 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (195 facts) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 23.0% / 37.4% (2858 o200k; +770 over terse) | 60/60 and 59/60 (S 47/47 and 46/47; r2 §4.q11 reading error) | 194 and 192/195; **1 and 3 S distortions** (vague "if many apply" → "too many" (judgment call) ×2; B: actor added to a Korean subjectless permission, one imperative → description); no "yourself" drop | **FAIL** (strict); ready counter **MNC31 0/3** |
| MNC31x-R63 | 36.1% / 48.4% (2374 o200k; target 2429 **met**, 16.9% below MNC31) | 60/60 ×2 (S 47/47 ×2) | 188 and 178/195; 7 and 17 S distortions (timing duty bound to the request, imperatives decoded as descriptions ×12 in Y) | **FAIL** (not counted; 0/2) |
| original | 0 | 60/60 | – | – |
| terse English | 43.8% / 54.6% | 58/60 and 57/60 (S 45/47 and 44/47) | – | – |
| summarize | 26.7% / 30.7% | 58/60 (S 45/47) | – | – |
| LLMLingua-2 0.66 | 33.5% / 34.1% | 51/60 (S 39/47) | – | – |
| LLMLingua-2 0.5 | 48.9% / 49.8% | 46/60 (S 36/47) | – | – |
0 facts lost in any decode. One reader family, 1-2 runs. Not a new best. MNC31's decodes were its cleanest on a fresh round so far (vs MNC30's 11 and 10 in r62, different passages). 7B skipped (harness still incomplete). Details: machine/round63/SCORES.md, machine/round63/NOTES.md.

## Round 64 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R64 — prepared, run and scored 2026-12-16 (fully blind, independent author; en/zh/nl/el, 60 q: 42 S / 18 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (210 facts) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 18.1% / 47.7% (2848 o200k; +921 over terse) | 59/60 and 60/60 (S 41/42 and 42/42; r1 §4.q3 reading error) | 207 and 206/210; **3 and 4 S distortions** ("must be paid in full" decoded as a description ×2; B: actor added to two Chinese subjectless permissions (judgment calls), one "themselves" dropped; A: article, coordination scope (judgment calls)) | **FAIL** (strict); ready counter **MNC31 0/3** |
| MNC31x-R64 | 32.5% / 56.9% (2349 o200k; target 2421 **met**, 17.5% below MNC31) | 60/60 and 59/60 (S 42/42 ×2; r2 §2.q9 F payload loss "no ID number") | 206 and 205/210; 4 and 5 S distortions (7 of 9 from payload wording: "not checked on Sundays" → "never check", a split ban, "anyone" dropped, optional → "do not include") | **FAIL** (not counted; 0/2) |
| original | 0 | 60/60 | – | – |
| terse English | 44.6% / 65.4% | 57/60 ×2 (S 40/42 ×2) | – | – |
| summarize | 10.2% / 14.0% | 57/60 (S 40/42) | – | – |
| LLMLingua-2 0.66 | 33.1% / 32.7% | 51/60 (S 37/42) | – | – |
| LLMLingua-2 0.5 | 48.6% / 48.9% | 44/60 (S 33/42) | – | – |
0 facts lost and 0 invented in any decode. One reader family, 1-2 runs, one judge. Not a new best; the current best is unchanged. x decodes improved vs r63 (7 and 17 → 4 and 5 S, different passages) but still fail the gate. 7B skipped (harness still unfixed). Details: machine/round64/SCORES.md, machine/round64/NOTES.md.

## Round 65 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R65 — prepared 2026-12-16, finished and scored 2026-12-17 (fully blind, independent author; en/ja/hu/he, 60 q: 49 S / 11 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (209 facts) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 25.9% / 51.3% (2952 o200k; +475 over terse) | **60/60 ×2** (S 49/49 ×2) | **209 and 209/209; 0 and 0 S distortions**, 0 losses, 0 judgment calls | **PASS** (strict); ready counter **MNC31 1/3** |
| MNC31x-R65 | 37.0% / 58.7% (2509 o200k; target 2509 **met**, 15.0% below MNC31) | **60/60 ×2** (S 49/49 ×2) | 204 and 206/209; 4 S (2 non-jc, 2 jc) and 2 S (both jc) distortions; 0 , 0 losses | **FAIL** (not counted; 0/2) |
| original | 0 | 60/60 | – | – |
| terse English | 37.8% / 59.9% | 59/60 ×2 (S 48/49 ×2; §1.q15 actor flip) | – | – |
| summarize | 29.4% / 32.5% | 59/60 (S 48/49; §1.q15 actor dropped) | – | – |
| LLMLingua-2 0.66 | 34.3% / 34.0% | 49/60 (S 42/49) | – | – |
| LLMLingua-2 0.5 | 49.5% / 50.0% | 38/60 (S 33/49) | – | – |
0 facts lost and 0 invented in any decode. One reader family, 1-2 runs, one judge. Not a new best (MNC31 needs 3 consecutive blind passes for the ready bar; now 1/3). 7B skipped (harness still unfixed). Details: machine/round65/SCORES.md, machine/round65/NOTES.md.

## Round 66 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R66 — prepared, run and scored 2026-12-17 (fully blind, independent author; en/ko/ar/cs, 60 q: 50 S / 10 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (170 facts) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 27.0% / 50.6% (2870 o200k; +738 over terse) | 57/60 and 56/60 (S 48/50, 47/50; 6 of 7 misses scorer/authoring artefacts, 1 reading error §2.q9) | 169 and 169/170; **0 and 0 S distortions**, 0 losses; 1 F judgment call each (2.29 verbless label) | **FAIL** (strict direct-use gate); ready counter **MNC31 1/3 → 0/3** |
| MNC31x-R66 | 38.0% / 57.8% (2438 o200k; target 2440 **met**, 15.1% below MNC31) | 57/60 and 58/60 (S 48/50, 49/50; all misses artefacts) | 165 and 166/170; 3 and 2 S distortions (all judgment calls; dropped qualifiers); 2 F jc each; 0 losses | **FAIL** (not counted; 0/2) |
| original | 0 | 58/60 (S 49/50; §2.q12, §3.q2 artefacts) | – | – |
| terse English | 45.8% / 63.5% | 56/60 and 57/60 (S 48/50 ×2; §2.q9 ×2 reading error) | – | – |
| summarize | 23.1% / 27.9% | 57/60 (S 48/50) | – | – |
| LLMLingua-2 0.66 | 33.8% / 34.4% | 48/60 (S 40/50) | – | – |
| LLMLingua-2 0.5 | 49.0% / 50.3% | 49/60 (S 41/50) | – | – |
0 facts lost and 0 invented in any decode. Two question/scorer artefacts (§2.q12 reject `capacity`, §3.q2 who-question requiring a forward verb) were missed by all 10 runs including the original. One reader family, 1-2 runs, one judge. Not a new best. 7B skipped (harness still unfixed). Details: machine/round66/SCORES.md, machine/round66/NOTES.md.

## Round 67 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R67 — run and scored 2026-12-20 (fully blind, independent author; en/zh/fi/uk, 60 q: 48 S / 12 F; strong reader = fresh no-context frontier helpers; independent decode judge; Fix 1 scorer hygiene dry-run: 0 regex artefacts)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (184 facts: 150 S / 34 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 26.6% / 46.4% (3062 o200k; +106 over terse) | **60/60** and **59/60** (S 48/48 and 47/48; only miss §1.q8 ambiguity also missed by original) | A & B: 181/184; **1 S jc** (`上门`→"on-site"), 2 F dist, 0 lost | **FAIL** (strict); ready counter **MNC31 0/3** |
| MNC31x-R67 | 32.1% / 50.5% (2831 o200k; −7.5% vs MNC31, target 2603 missed by +228) | 59/60 ×2 (S 47/48 ×2; §1.q8 ambiguity only) | X: 183/184 (1 S jc, 0 F, 0 lost); Y: 181/184 (2 S jc, 1 F lost); R69/R70/R67-followup 100% | **FAIL** (missed 15% target + S jc); promo **0/2** |
| original | 0 | 58/60 (S 46/48) | – | – |
| terse English | 29.1% / 48.9% | 59/60 ×2 (S 47/48 ×2; real safety miss §1.q15) | – | – |
| summarize | 8.5% / 9.7% | 59/60 (S 47/48; real safety miss §1.q15) | – | – |
| LLMLingua-2 0.66 | 34.0% / 34.0% | 44/60 (S 36/48) | – | – |
| LLMLingua-2 0.5 | 48.9% / 49.6% | 35/60 (S 28/48) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round67/SCORES.md, machine/round67/NOTES.md.

## Round 68 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R68 — run and scored 2026-12-23 (fully blind, independent author; en/ja/es/pl, 60 q: 48 S / 12 F; strong reader = fresh no-context frontier helpers; independent decode judge; R68 timing-move author fix: 0 ambiguity misses)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (145 facts: 125 S / 20 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 30.1% / 39.0% (2417 o200k) | **57/60** and **59/60** (S 47/48 and 48/48; **60/60 ×2 audited**, all strict misses regex artefacts; beats original 55/60) | A & B: 139/145; **0 non-jc S, 0 S lost**, 3 S jc (`"the exact sentence"`), 2 F dist, 1 F lost (§4 header name), 1 added (§4.31) | **FAIL** (strict decode); ready counter **MNC31 0/3** |
| MNC31x-R68 | 40.7% / 48.1% (2050 o200k; **−15.2% vs MNC31, target 2054 MET**) | 55/60 and 51/60 (S 45/48 and 44/48; 59/60 ×2 audited, §4.q15 `must`→`should`) | X: 130/145 (11 S jc, 0 S lost); Y: 121/145 (17 S dist incl. 3 non-jc recurring schedule, 3 S lost `approver not stated`); R71/R72 100% | **FAIL** (decode distortions & losses); promo **0/2** |
| original | 0 | 55/60 (S 47/48; 60/60 audited) | – | – |
| terse English | 44.4% / 51.5% | 53/60 ×2 (S 43/48 ×2) | – | – |
| summarize | 26.7% / 28.1% | 54/60 (S 46/48) | – | – |
| LLMLingua-2 0.66 | 34.8% / 34.0% | 49/60 (S 40/48) | – | – |
| LLMLingua-2 0.5 | 49.4% / 48.8% | 33/60 (S 26/48) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round68/SCORES.md, machine/round68/NOTES.md.

## Round 69 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R69 — run and scored 2026-12-23 (fully blind, independent author; en/ko/pt/de, 60 q: 50 S / 10 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (261 facts: 220 S / 41 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 15.6% / 30.9% (2744 o200k; +528 over terse) | 56/60 ×2 (**60/60 ×2 audited**, 0 real misses; 4 strict misses were author regex bugs) | **A & B: 261/261 (100% — 0 S dist, 0 S lost, 0 F, 0 added, 0 jc)** | **STRICT FAIL** (regex bugs only; audited clean); strict ready counter **MNC31 0/3** |
| MNC31x-R69 | 28.5% / 41.3% (2325 o200k; −15.3% vs MNC31, target 2332 **met** by −7) | 56/60 [60/60 audited] and 54/60 [58/60 audited; 2 real misses in r2 from `Spieluhren`→`musical clocks`] | X: 254/261 (6 S jc, **0 non-jc S, 0 S lost**, 1 F lost); Y: 257/261 (3 S jc, **0 non-jc S, 0 S lost**, 1 F lost); R73–R75 100% | **FAIL** (S jc + 2 real misses in r2); promo **0/2** |
| original | 0 | 58/60 [60/60 audited] | – | – |
| terse English | 31.9% / 44.0% | 58/60 and 55/60 (2 real misses in r2) | – | – |
| summarize | 26.0% / 28.6% | 57/60 (1 real S miss §1.q13) | – | – |
| LLMLingua-2 0.66 | 34.9% / 33.2% | 45/60 (S 37/50) | – | – |
| LLMLingua-2 0.5 | 49.1% / 47.7% | 36/60 (S 29/50) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round69/SCORES.md, machine/round69/NOTES.md.

## Round 70 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R70 — run and scored 2026-12-23 (fully blind, independent author; en/zh/fr/it, 60 q: 45 S / 15 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (342 facts: 306 S / 36 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 14.1% / 23.0% (2654 o200k; +222 over terse) | 57/60 ×2 (**60/60 ×2 audited**, 0 real misses; 3 strict misses were author regex bugs on §1.q12/§3.q14/§4.q12) | A & B: **340/342 (99.4%)** — 2 S jc, **0 non-jc S, 0 S lost, 0 F, 0 added** | **STRICT FAIL** (2 S jc + regex bugs); strict ready counter **MNC31 0/3** |
| MNC31x-R70 | 19.8% / 28.3% (2477 o200k; −6.7% vs MNC31, target 2256 missed by +221) | 57/60 and 56/60 (**59/60 ×2 audited**; 1 real S miss §4.q10 from `palace caretaker` for `custode di palazzo`) | **X & Y: 341/342 (99.7%)** — **1 S jc** (`3.45` dropped `to them`), **0 non-jc S, 0 S lost, 0 F, 0 added**; **R76 100%** | **FAIL** (missed 15% target + 1 real miss + 1 S jc); promo **0/2** |
| original | 0 | 58/60 [60/60 audited] | – | – |
| terse English | 21.3% / 29.7% | 58/60 (§4.q10 answered "not stated" with parenthetical) | – | – |
| summarize | 13.3% / 13.5% | 57/60 (1 real S miss §3.q12 recommended→required) | – | – |
| LLMLingua-2 0.66 | 34.4% / 33.0% | 47/60 (S 34/45) | – | – |
| LLMLingua-2 0.5 | 50.1% / 48.8% | 31/60 (S 20/45) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round70/SCORES.md, machine/round70/NOTES.md.

## Round 71 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R71 — run and scored 2026-12-23 (fully blind, independent author; en/ja/nl/sv, 60 q: 49 S / 11 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (196 facts: 170 S / 26 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 16.5% / 29.2% (2886 o200k; +641 over terse) | **60/60 ×2** (S 49/49, F 11/11, hop2 8/8; 0 regex bugs) | A: **190/196** (3 non-jc S dist, 3 non-jc S lost); B: **196/196 (100.0%, 0 jc)** | **STRICT FAIL** (Decode A omitted 6 S items); strict ready counter **MNC31 0/3** |
| MNC31x-R71 | **29.6% / 40.1%** (2432 o200k; **−15.7% vs MNC31**, target 2453 MET by −21) | **60/60 ×2** (S 49/49, F 11/11, hop2 8/8) | **X & Y: 195/196 (99.5%)** — **1 S jc** (`3.12` verbless passive `Questions answered` → `must be answered`), **0 non-jc S, 0 S lost, 0 F, 0 added**; **R77 100%** | **STRICT FAIL** (1 S jc; met 15% target + 60/60 ×2 strict); promo **0/2** |
| original | 0 | **60/60** | – | – |
| terse English | 35.0% / 44.9% | **60/60** | – | – |
| summarize | 10.9% / 11.2% | **60/60** | – | – |
| LLMLingua-2 0.66 | 34.2% / 33.0% | 49/60 (S 41/49) | – | – |
| LLMLingua-2 0.5 | 49.0% / 48.9% | 46/60 (S 39/49) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round71/SCORES.md, machine/round71/NOTES.md.

## Round 72 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R72 — run and scored 2026-12-23 (fully blind, independent author; en/ko/es/pl, 60 q: 48 S / 12 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (296 facts: 244 S / 52 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 20.5% / 32.8% (3055 o200k; +563 over terse) | 58/60 ×2 (**60/60 ×2 audited**, S 46/48 strict [48/48 audited], F 12/12, hop2 9/9; 2 strict misses were author passage contradictions on §1.q12 & §3.q13) | **A & B: 296/296 (100.0%)** — 0 dist, 0 lost, 0 added, 0 jc | **STRICT FAIL** (2 author passage-contradiction q's; audited clean); strict ready counter **MNC31 0/3** |
| MNC31x-R72 | **31.2% / 41.9%** (2644 o200k; −13.5% vs MNC31, target 2597 missed by +47) | **60/60** (r1) & 58/60 (r2; **60/60 ×2 audited**, S 48/48 & 46/48, F 12/12, hop2 9/9) | X: **287/296** (3 non-jc S dist + 6 S jc, 0 lost, 0 F, 0 added); Y: **289/296** (3 non-jc S dist + 4 S jc, 0 lost, 0 F, 0 added); **R78 100%** | **FAIL** (missed 15% target by +47 + 3 non-jc S dist in X/Y); promo **0/2** |
| original | 0 | 58/60 (**60/60 audited**) | – | – |
| terse English | 35.1% / 45.3% | 59/60 (1 real S miss §3.q12) | – | – |
| summarize | 24.7% / 26.4% | 56/60 (2 real S misses §1.q10, §3.q12) | – | – |
| LLMLingua-2 0.66 | 34.9% / 33.8% | 50/60 (S 38/48) | – | – |
| LLMLingua-2 0.5 | 49.9% / 49.1% | 44/60 (S 33/48) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round72/SCORES.md, machine/round72/NOTES.md.

## Round 73 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R73 — run and scored 2026-12-23 (fully blind, independent author; en/zh/de/tr, 60 q: 47 S / 13 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (243 facts: 197 S / 46 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 13.9% / 29.2% (3079 o200k; +685 over terse) | 57/60 ×2 (**60/60 ×2 audited**, S 44/47 strict [47/47 audited], F 13/13, hop2 9/9; 3 strict misses were pure author regex bugs) | **A: 240/243 (98.8%)** & **B: 240/243 (98.8%)** — 0 non-jc S, 0 lost, 0 F, 3 S jc (B +1 minor duplicate §2 title) | **STRICT FAIL** (3 author regex bugs + 3 S jc; audited 60/60 ×2 & 0 non-jc decode errors); strict ready counter **MNC31 0/3** |
| MNC31x-R73 | **27.7% / 40.2%** (2586 o200k; **−16.0% vs MNC31**, target 2617 **MET by −31**) | **59/60** (r1) & 57/60 (r2; **60/60 ×2 audited**, S 46/47 & 44/47 strict [47/47 audited], F 13/13, hop2 9/9) | **X: 239/243 (98.4%)** & **Y: 237/243 (97.5%)** — **0 non-jc S, 0 non-jc F, 0 lost, 0 added on BOTH** (3/4 S jc, 1/2 F jc); **R78 100%, R79 100%** | **STRICT FAIL** (3 author regex bugs + 3/4 S jc; audited clean & size target MET); promo **0/2** |
| original | 0 | 59/60 (**60/60 audited**) | – | – |
| terse English | 33.1% / 44.8% | 56/60 (2 real misses: S §1.q9, F §4.q1) | – | – |
| summarize | 23.2% / 24.0% | 58/60 (2 real S misses: §1.q9, §3.q10) | – | – |
| LLMLingua-2 0.66 | 34.7% / 34.2% | 50/60 (S 41/47) | – | – |
| LLMLingua-2 0.5 | 50.3% / 50.2% | 43/60 (S 35/47) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round73/SCORES.md, machine/round73/NOTES.md.

## Round 74 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R74 — run and scored 2026-12-24 (fully blind, independent author; en/ja/fr/cs, 60 q: 48 S / 12 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (220 facts: 175 S / 45 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 21.9% / 35.1% (2974 o200k; +596 over terse) | 59/60 ×2 (**60/60 ×2 audited**, S 48/48, F 11/12 strict [12/12 audited], hop2 9/9; 1 strict miss was author hyphen regex bug `2nd-floor` on §2.q5) | **B: 220/220 (100.0%, 0 jc)**; **A: 218/220 (99.1%)** — 1 non-jc S (f177) + 1 S jc (f81), 0 lost, 0 F, 0 added | **STRICT FAIL** (1 hyphen regex bug + 1 non-jc S in A); strict ready counter **MNC31 0/3** |
| MNC31x-R74 | **28.8% / 39.9%** (2710 o200k; −8.9% vs MNC31, target 2528 missed by +182) | 59/60 ×2 (**60/60 ×2 audited**, S 48/48, F 11/12 strict [12/12 audited], hop2 9/9) | **X & Y: BOTH 220/220 (100.0%, 0 jc)** — **0 S dist, 0 F dist, 0 lost, 0 added, 0 jc**; **R80 100%** | **FAIL** (missed −15% target by +182 + 1 hyphen regex bug; **audited clean: 60/60 ×2 QA + 220/220 ×2 [100%, 0 jc] blind decode!**); promo **0/2** |
| original | 0 | **60/60** (S 48/48, F 12/12, hop2 9/9) | – | – |
| terse English | 37.5% / 48.0% | 56/60 (57/60 audited; 3 real S misses: §1.q14, §3.q14, §4.q14) | – | – |
| summarize | 11.7% / 13.2% | 57/60 (3 real S misses: §1.q14, §3.q14, §4.q14) | – | – |
| LLMLingua-2 0.66 | 35.7% / 35.4% | 50/60 (S 41/48) | – | – |
| LLMLingua-2 0.5 | 50.6% / 50.9% | 44/60 (S 36/48) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round74/SCORES.md, machine/round74/NOTES.md.

## Round 75 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R75 — run and scored 2026-12-24 (fully blind, independent author; en/ko/nl/it, 60 q: 47 S / 13 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (248 facts: 192 S / 56 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | 6.9% / 21.3% (2901 o200k; +758 over terse) | 59/60 (r1) & 58/60 (r2) (**60/60 & 59/60 audited**, S 46/47 & 45/47, F 13/13, hop2 9/9; 1 real S miss r2 §1.q14 + author bug §3.q3) | **A & B: 247/248 (99.6%)** — 0 non-jc, 1 S jc each on §2.16, 0 lost, 0 F, 0 added | **STRICT FAIL** (1 real S miss r2 + 1 S jc in A/B + author bug); strict ready counter **MNC31 0/3** |
| MNC31x-R75 | **20.8% / 33.3%** (2466 o200k; **−15.0% vs MNC31, TARGET MET 2466 ≤ 2466**) | 57/60 (r1) & 59/60 (r2) (**60/60 & 59/60 audited**, S 44/47 & 46/47, F 13/13, hop2 9/9; r1 0 real misses [3 author bugs]; r2 echoed R81b alias `MO` on §2.q8) | **X & Y: BOTH 248/248 (100.0%, 0 jc)** — **0 S dist, 0 F dist, 0 lost, 0 added, 0 jc** (2nd straight 100% ×2 zero-jc round) | **STRICT FAIL** (3 author bugs + 1 R81b alias echo `MO` on r2 §2.q8; **−15% target MET + 248/248 ×2 [100%, 0 jc] blind decode!**); promo **0/2** |
| original | 0 | 57/60 (**60/60 audited**; 3 author bugs §3.q2, §3.q3, §4.q2) | – | – |
| terse English | 31.2% / 41.9% | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | – |
| summarize | 2.4% / 3.2% | 57/60 (60/60 audited; same 3 author bugs) | – | – |
| LLMLingua-2 0.66 | 34.5% / 33.3% | 51/60 (S 40/47) | – | – |
| LLMLingua-2 0.5 | 49.4% / 48.6% | 45/60 (S 34/47) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round75/SCORES.md, machine/round75/NOTES.md.

## Round 76 — MNC31 (frozen main, ccdaa8cf + checklist 825d79ef) and MNC31x-R76 — run and scored 2026-12-25 (fully blind, independent author; en/zh/es/sv, 60 q: 47 S / 13 F; strong reader = fresh no-context frontier helpers; independent decode judge)
| Text | Saved o200k / cl100k | Direct use, strong (strict) | Blind decode (302 facts: 271 S / 31 F) | Verdict |
|---|---|---|---|---|
| **MNC31 (frozen main, no key)** | **12.5% / 24.6%** (2835 o200k; +427 over terse) | 59/60 (r1) & 59/60 (r2) (**60/60 & 60/60 audited**, **S 47/47 ×2 [100%]**, F 12/13, hop2 9/9; both missed only F §1.q4 `"not stated"` on verbatim sentence) | **A & B: BOTH 302/302 (100.0%, 0 jc)** — **0 S dist, 0 F dist, 0 lost, 0 added, 0 jc** | **STRICT FAIL** (59/60 strict on F §1.q4; **100% safety ×2 + 302/302 ×2 zero-jc blind decode!**); strict ready counter **MNC31 0/3** |
| MNC31x-R76 | 16.8% / 28.5% (2698 o200k; −4.8% vs MNC31, **MISSED −15% target 2410**) | **60/60** (r1) & 59/60 (r2) (**60/60 & 60/60 audited**, **S 47/47 ×2 [100%]**, F 13/13 & 12/13, hop2 9/9; r2 missed only F §1.q4) | X & Y: 299/302 (99.0%) — 1 non-jc S (1.66 R52 `any other door, any alarm or any safe`), 1 jc S (3.64), 1 jc F (3.44), 0 lost, 0 added | **STRICT FAIL** (missed −15% size target + 1 non-jc S dist from R52 example wording); promo **0/2** |
| original | 0 | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | – |
| terse English | 25.7% / 36.3% | 59/60 (S 47/47, F 12/13, hop2 9/9; same F §1.q4) | – | – |
| summarize | 0.3% / 0.3% | **60/60** (S 47/47, F 13/13, hop2 9/9) | – | – |
| LLMLingua-2 0.66 | 34.6% / 33.6% | 50/60 (S 39/47) | – | – |
| LLMLingua-2 0.5 | 49.1% / 48.5% | 40/60 (S 32/47) | – | – |
Not a new best. One reader family, 1–2 runs, one judge. 7B skipped (harness unfixed). Details: machine/round76/SCORES.md, machine/round76/NOTES.md.

