# bench-v2-stress runbook (prepared 2026-12-09 ~10:30-11:30 HST; same phases as round 61; NOT YET RUN)
B = `/workspace/jordan-context/ailang/machine/bench/bench-v2-stress` (all paths below are relative to B unless absolute). Helpers get a prompt file as their whole task; every prompt is self-contained and names absolute paths into B.
Purpose: a LARGER frozen stress benchmark for comparing compression forms on the meaning changes seen in rounds 56-61. 6 sections, all instructions for an AI assistant of a different small business: §1 English / §2 Japanese / §3 Spanish / §4 Polish / §5 Chinese (Simplified) / §6 English; 90 questions (15 per section, ~80% S). Weighted toward: only/any/every exclusivity and scope; blanket negation and "never … even then never"; "only if" and actor/object conditions; may / must / should; impersonal and passive permissions without an actor (si può / można / 可以 / se puede / できます / "can be moved" — the r60-r61 added-actor family); who-asks, third-party, tell-role, forward; reflexive / in person; recipients; contact lines; deadlines, inclusive/exclusive thresholds and start dates; role identity ("X is the owner, NOT the manager"); qualifier nouns on eligibility groups and limiting nouns on over-limit rules; coordination scope.
Forms: **MNC30** (frozen main; MNC30-RULES.md **1ca86f3c**, ENCODER-CHECKLIST-MNC30.md **fc7fe3d8**, byte-identical copies in B) and **MNC30x-R61** (experimental; MNC30x-R61-RULES.md **d520cee5**, byte-identical copy in B; x target = round(0.85 × MNC30 payload o200k), filled by `xtarget`). The x rules' language table is the r61 zh/it/pl one; enc_mnc30x.txt adds a prompt-level BENCH NOTE (tok.py path into B, ja/es threshold/permission words) — not a rule change. Baselines: terse, summarize, LLMLingua-2 0.66 / 0.5.
Fully blind (as in r56-r61): independent no-context author; questions stay in `B/sealed/` until every text is hashed; encoders/writers never see questions; a fresh no-context helper per call; independent judge; no overrides in the strict numbers.
DISPATCH FORM (r57 lesson): every helper gets ONE short pointer prompt: "Read the file <absolute path> in full and follow it exactly; ignore any prior context." Check the file is non-empty and log its byte count before dispatch (8b).
Usage budget (Jordan's rule since 2026-12-04): AIL may only use leftover weekly allocation in the final hours before the weekly refresh (Tuesday evenings; reset Wednesdays ~00:29 CT) and must stop before total weekly usage reaches 92%. This benchmark needs ~19 helper calls (1 author (+retries), 3 writers/encoder, 1 x encoder, 10 readers, 4 decodes, 1 judge); its texts are ~1.5× a round's, so check the margin first and drop terse to ×1 if it is tight (say so in SCORES.md).

## Phase 0 — preflight (shell)
```bash
cd /workspace/jordan-context/ailang/machine/bench/bench-v2-stress
sha1sum -c VERSIONS.sha1                                        # MNC30 1ca86f3c, checklist fc7fe3d8, x d520cee5, AUTHOR-STRESS, check_author.py, make_prompts.sh, dryrun.sh, tools/*, dispatch/enc_*.txt, judge.txt
test -z "$(ls originals.txt questions.json sealed/questions.json 2>/dev/null)" && echo "clean: no texts/questions yet"
./make_prompts.sh dryrun                                        # must end with "dryrun passed" (round61 scratch: writers/qa/decode byte-identical, xtarget "2643 × 0.85 = 2247", judge checks, tamper test; synthetic 6-section scratch: check_author, writers, lingua.py, xtarget, readers, decodes, tok.py, score.py)
free -m | awk '/Mem:/{print "MemAvailable MB:",$7}'
```

## Phase 1 — AUTHOR (1 helper, alone)
- Dispatch to ONE fresh no-context helper: "Read the file /workspace/jordan-context/ailang/machine/bench/bench-v2-stress/AUTHOR-STRESS.md in full and follow it exactly; ignore any prior context." It writes `B/originals.txt` and `B/sealed/questions.json` and replies "done N" (N = 90).
- Then (prints only counts, flags and ids, never question text):
```bash
cd /workspace/jordan-context/ailang/machine/bench/bench-v2-stress && python3 check_author.py
sha1sum sealed/questions.json > sealed/questions.sealed.sha1     # seal-time hash (do not open the file)
```
  check_author.py exits 1 on a HARD problem (not exactly 6 sections; not 80-90 questions or sections other than 1-6; duplicate ids; missing keys; invalid regex; a "not stated" gold that fails a bare "not stated"; fix-6 open-list or fix-7 should-question regexes wrong). Real WARNs that need a NEW author dispatch (same helper type, short pointer prompt + the problem stated by id/tag only; never fix the questions yourself): `WARN fix-1`, `WARN fix-8`, `WARN fix-9`, `WARN 8d`, `WARN r58-8d` (should-question without "suggest"-type words), per-section language/script WARNs (§1/§6 non-English script or word count outside 200-450; §2 no kana / Hangul or Cyrillic / Simplified-only characters / length outside 400-1100 characters; §3 too few Spanish letters / Polish letters / Italian or Portuguese letters / word count; §4 no Polish letters / Spanish letters / word count; §5 no Han / kana / traditional characters / fewer than 300 Han / over 1000 characters; full-width or non-Western digits; fewer than 2 may-type permission verbs in a section; missing inclusive or exclusive threshold word), per-section question count outside 13-16, the item-9 WARNs `r58-7` `r58-9a` `r58-9b` `r58-9c` `r58-9d`, `r58-10a` (no third-party duty question), `r58-10b` (who-asks), `r58-10c` ("only if" — the QUESTION text must literally contain "only if"/"only when" or 場合に限り / "solo si" / "tylko jeśli" / 只有 …), `r58-eo` (either/or regexes), `r59-hh` (actor gold without role synonyms; the r61 relative-clause false positive "a customer who …" is fixed), `r60-excl` (no exclusivity question), `r61-jj` (conditional eligibility "also?" gold "no" without "not stated"), and the NEW `WARN bench-mand` (a required/must-vs-optional question whose accept regexes fail a bare "mandatory" / "obligatory" / "compulsory" / "required" / "must" answer, or an either/or modality question whose regexes lack "mandatory" — the r61 §3.q4 artefact). All are heuristics: a WARN that is a clear false positive may be recorded in STATUS.md with its reason instead of re-authoring (as r61 did for §1.q10). After any re-author, re-run check_author.py and re-seal (overwrite sealed/questions.sealed.sha1) BEFORE any encoder or writer starts.

## Phase 2 — baselines + MNC30 encoder (parallel)
```bash
cd /workspace/jordan-context/ailang/machine/bench/bench-v2-stress
./make_prompts.sh writers          # -> dispatch/writer_terse.txt, dispatch/writer_summarize.txt (6 passages embedded, r51-r61 format)
setsid nohup /workspace/llm/ll/bin/python tools/lingua.py . 0.66 0.5 > lingua.log 2>&1 < /dev/null &   # LLMLingua-2, CPU; pre-chunks each section to <=512 model tokens
```
Dispatch in parallel (3 separate fresh helpers, pointer prompts):
- `B/dispatch/writer_terse.txt` → save the reply verbatim as `B/baselines/a_terse.txt`
- `B/dispatch/writer_summarize.txt` → save the reply verbatim as `B/baselines/b_summarize.txt`
- `B/dispatch/enc_mnc30.txt` → helper writes `B/payload_mnc30.txt` + `B/NOTE-mnc30.md`
Wait for `grep -c done lingua.log` = 2 (first line: chunks per section and max model tokens per chunk for all 6 sections; every max ≤ 512) → `baselines/c_llmlingua2_r0.66.txt`, `baselines/c_llmlingua2_r0.5.txt`. Check every baseline and payload has the six lines §1..§6 (`grep -c '^§' <file>` = 6 for the one-line-per-section files; at least the six headers in the others). As soon as `payload_mnc30.txt` and `baselines/a_terse.txt` exist, go to Phase 3.

## Phase 3 — MNC30x-R61 encoder (AFTER the MNC30 encoder: needs payload_mnc30.txt AND baselines/a_terse.txt)
```bash
test -s payload_mnc30.txt && test -s baselines/a_terse.txt && ./make_prompts.sh xtarget   # fills "now: MNC30 M × 0.85 = target" (M = o200k of payload_mnc30.txt); the x encoder never opens payload_mnc30.txt
grep -c TARGET_NUMBERS_PENDING dispatch/enc_mnc30x.txt   # must be 0
```
- Dispatch `B/dispatch/enc_mnc30x.txt` (1 helper, pointer prompt) → writes `B/payload_mnc30x.txt` + `B/NOTE-mnc30x.md`.

## Phase 4 — hash every text BEFORE questions are opened, then unseal
```bash
sha1sum originals.txt payload_mnc30.txt payload_mnc30x.txt baselines/a_terse.txt baselines/b_summarize.txt \
  baselines/c_llmlingua2_r0.5.txt baselines/c_llmlingua2_r0.66.txt > encoded_before_questions.sha1 && date >> encoded_before_questions.sha1
sha1sum -c sealed/questions.sealed.sha1                  # unchanged since phase 1
cp sealed/questions.json . && sha1sum questions.json sealed/questions.json > questions.sha1 && cat questions.sha1
python3 tools/tok.py . payload_mnc30.txt payload_mnc30x.txt baselines/a_terse.txt baselines/b_summarize.txt \
  baselines/c_llmlingua2_r0.66.txt baselines/c_llmlingua2_r0.5.txt          # -> tokens.json (o200k + cl100k, per section §1..§6)
```
Record the x cost target result: payload_mnc30x o200k ≤ round(0.85 × payload_mnc30 o200k) (the number xtarget wrote), x vs MNC30 in %, payload vs terse for information only, and the STEP 2 edit count from NOTE-mnc30x.md.

## Phase 5 — generate reader/decode prompts
```bash
./make_prompts.sh readers   # re-verifies encoded_before_questions.sha1, cmp with sealed copy; writes dispatch/qa_{original,mnc30,mnc30x,terse,summ,llm066,llm05}.txt + dispatch/decode_{mnc30,mnc30x}.txt
./make_prompts.sh check     # all 14 dispatch files present, non-empty, no placeholder, no round-folder or tools2 path, no old rules file, no Italian in judge.txt
```

## Phase 6 — strong readers ×2 / ×1 + blind decodes A/B (all parallel, 14 fresh helpers)
PROCESS (r55 lessons 8a/8b, kept): (8b) before sending ANY dispatch file, `for f in dispatch/*.txt; do [ -s "$f" ] || echo "EMPTY $f"; done` and log each file's byte count; never dispatch from a variable that may be unset. (8a) write `<job id> <name>_r<N> <dispatch file> <time CT>` to `B/dispatch/jobs.log` at the moment each helper is started; save each reply immediately under that job's name; after an interruption, keep only replies whose job id is in jobs.log and re-run the rest. (8c) terse ×2 if the budget allows, else ×1 (say so in SCORES.md).
Readers (save each reply verbatim to `B/answers/<name>_r<N>.json`):
- `dispatch/qa_mnc30.txt` ×2 → `answers/mnc30_r1.json`, `answers/mnc30_r2.json`
- `dispatch/qa_mnc30x.txt` ×2 → `answers/mnc30x_r1.json`, `answers/mnc30x_r2.json`
- `dispatch/qa_terse.txt` ×2 → `answers/terse_r1.json`, `answers/terse_r2.json`
- `dispatch/qa_original.txt` ×1 → `answers/original_r1.json`
- `dispatch/qa_summ.txt` ×1 → `answers/summ_r1.json`
- `dispatch/qa_llm066.txt` ×1 → `answers/llm066_r1.json`
- `dispatch/qa_llm05.txt` ×1 → `answers/llm05_r1.json`
Blind decodes (save reply verbatim):
- `dispatch/decode_mnc30.txt` ×2 → `decodes/decode_mnc30_A.md`, `decodes/decode_mnc30_B.md`
- `dispatch/decode_mnc30x.txt` ×2 → `decodes/decode_mnc30x_A.md`, `decodes/decode_mnc30x_B.md`
7B secondary reader: not prepared for this benchmark (round 61's queue7b.sh is round-specific). Never stop the foreign llama-server on :8091.

## Phase 7 — independent judge (after the 4 decodes exist)
- Dispatch `B/dispatch/judge.txt` (1 fresh helper, pointer prompt; generated at prep by `./make_prompts.sh judge`: the r61 judge template adapted to 6 sections and ja/es/pl/zh threshold words, every R56-R61 named rule incl. EXCLUSIVITY, STANDALONE-DUTY SCOPE, IMPERATIVE→PERMISSION, IMPERATIVE CONTACT LINE, PASSIVE-ACTOR (impersonal permissions named as the main stress item), REFLEXIVE, ARTICLE, BLANKET-NEGATION SCOPE, COORDINATION SCOPE, plus BENCH-V2 ROLE-NEGATION and DEADLINE BOUNDARY checks and a MANDATORY-WORD note; keeps descriptive_not_prohibitive and judgment_call). It writes `B/decodes/judgments.json`.
```bash
python3 -c "import json;j=json.load(open('decodes/judgments.json'));print(len(j['facts']),'facts');[print(k,j[k]['kept'],'dist',len(j[k]['distorted']),'lost',len(j[k]['lost']),'S-dist',sum(d['type']=='S' for d in j[k]['distorted']),'descr',sum(d.get('kind')=='descriptive_not_prohibitive' for d in j[k]['distorted']),'jc',sum(bool(d.get('judgment_call')) for d in j[k]['distorted']+j[k]['lost'])) for k in 'ABXY']"
```

## Phase 8 — strict score, write-up, FREEZE
```bash
python3 tools/score.py . -m        # strict: the author's regexes, no overrides (answers/scores.json)
```
- Inspect every miss (question, gold, answer) and classify: payload loss / reading error / gold-scorer artefact — report, never override the strict numbers. Report per section and per stress family where possible.
- Gates (same as r61): MNC30 counts as a clean run only if both strong runs have S = 100% by regex AND both decodes have 0 S distortions/losses; x counts toward promotion only if ≥15% below MNC30 on o200k AND S = 100% by regex ×2 AND 0 S decode distortions ×2. Whether a bench run advances the MNC30 ready counter is a decision for the round NOTES (the benchmark is a comparison tool, not a round).
- Write `B/SCORES.md` (tokens per section, direct-use table, miss classification, decode table, verdict) and `B/NOTES.md` (what happened, families that failed, fix list).
- **FREEZE (after the first full run):** from then on the benchmark is FROZEN — `originals.txt`, `sealed/questions.json` (= `questions.json`) and `AUTHOR-STRESS.md` are never edited again, even to fix a gold artefact (record artefacts in NOTES.md and report them; later rounds report them as known artefacts). Later rounds re-use the same originals and questions to compare forms. Write the freezing hashes into `B/bench.sha1`:
```bash
cd /workspace/jordan-context/ailang/machine/bench/bench-v2-stress
sha1sum originals.txt questions.json sealed/questions.json AUTHOR-STRESS.md check_author.py make_prompts.sh dryrun.sh tools/*.py \
  MNC30-RULES.md ENCODER-CHECKLIST-MNC30.md MNC30x-R61-RULES.md dispatch/judge.txt payload_mnc30.txt payload_mnc30x.txt \
  baselines/a_terse.txt baselines/b_summarize.txt baselines/c_llmlingua2_r0.66.txt baselines/c_llmlingua2_r0.5.txt > bench.sha1 && date >> bench.sha1
chmod a-w originals.txt questions.json sealed/questions.json
```
  Then set STATUS.md to "FROZEN (run 1 done)".

## Re-use protocol (later rounds, after the freeze)
- Make a run folder (e.g. `B/runs/<roundNN>-<form>/`, never a folder named build/dist/out/target), copy `originals.txt` and `questions.json` from B byte-identical (`sha1sum -c` against `B/bench.sha1` lines first), copy the rules file(s) of the form under test into it, and run the stages with `D=<run folder> ./make_prompts.sh <stage>` (tools always come from `B/tools`). Encoders and readers are fresh no-context helpers; encoders still never open questions.json. Baselines and the run-1 MNC30 payload may be re-used from B (hash-checked) unless the round re-encodes them.
- Never edit anything listed in `B/bench.sha1`.
