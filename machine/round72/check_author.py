# Mechanical check of the author's output WITHOUT printing any question text (keeps the seal for everyone downstream).
# usage: python3 check_author.py   (run in round66/)  -> exit 1 on a hard problem
#   test overrides: CA_PROFILE=r61 (zh/it/pl language checks) | r62 (ja/pt/vi) | r63 (ko/id/sw) | r64 (zh/nl/el) | r65 (ja/hu/he) | r66 (default: ko/ar/cs); CA_ORIG=<originals.txt>; CA_Q=<questions.json>
# r66: en/ko/ar/cs (§2 Korean (r57/r60/r63 checks: Hangul, no kana/Cyrillic/Arabic, hanja-heavy heuristic, >=150 Hangul); §3 Arabic (Arabic script,
#      >=300 Arabic letters, no Hebrew / CJK / Cyrillic, Latin only for names / e-mail / codes, Western digits); §4 Czech (Latin script with háčky / čárky:
#      >=15 Czech diacritics incl. >=3 háček letters č ď ě ň ř š ť ž, common Czech words, not Slovak-only ä / ĺ / ĺ / ô / ŕ)), ko/ar/cs threshold + permission words
#      (ko 이상/이하/이내/까지/최대/최소 vs 초과/미만/넘는; ar على الأقل/أو أكثر/لا يقل عن/لا يزيد عن/بحد أقصى vs أكثر من/يتجاوز/أقل من/دون;
#      cs nejméně/alespoň/a více/nejvýše/maximálně vs více než/méně než/starší než/mladší než), ar/cs patterns added to the kept heuristics (same WARN tags;
#      Korean patterns are in the base from r60); MANDW ko 필수 / ar يجب / cs povinn; r63-who-notice and r63-ll also run in profile r66; the r65 items vv/xx/yy also run in r66.
#      NEW round-66 WARNs (heuristic, ids/counts only): r66-ac (no third-party-condition "who may" question whose gold is the assistant / you),
#      r66-ae (no verbless contact label 문의: / 문의처: / 연락처: in §2), r66-af (no "already" / 이미 / بالفعل / už / již in originals or in a question gold).
#      Item (ad) impersonal permission has no separate heuristic (permission-verb counts per instruction section are printed). The r65 profile (CA_PROFILE=r65) stays available for regression tests.
# r65: en/ja/hu/he (§2 Japanese (r59/r62 checks: kana + kanji, >=30 kana, >=300 kana+kanji, Simplified-only heuristic, no Hangul/Cyrillic/Hebrew); §3 Hungarian (Latin script,
#      >=30 common Hungarian words a / az / egy / nem / és / hogy …, Hungarian accents incl. ő / ű, no ß/ä/ã/õ/ç/ñ/ă/ș/ț/č/ř/š/ž (German, Portuguese, Spanish, Romanian, Czech letters));
#      §4 Hebrew (Hebrew script, >=300 Hebrew letters, no Arabic, few vowel points, Latin only for names / e-mail / codes)), ja/hu/he threshold + permission words
#      (ja 以上/以下/以内/まで/最大/少なくとも vs 超/を超える/未満/に満たない; hu legalább/vagy több/minimum/legfeljebb/maximum/nem több mint/-ig/-tól/-től vs több mint/N-nél több/kevesebb mint/idősebb/fiatalabb/felett/alatt;
#      he לפחות/ומעלה/או יותר/לכל היותר/לא יותר מ/מקסימום/עד N/החל מ vs יותר מ/מעל/למעלה מ/פחות מ/מתחת ל), hu/he patterns added to every kept heuristic (same WARN tags;
#      ja patterns are in the base from r59); MANDW ja 必須 / hu kötelező / he חובה (MANDQ also matches kötelező / nem kötelező / választható / חובה / רשות / לא חובה); r63-who-notice and r63-ll also run in profile r65.
#      NEW round-65 WARNs (heuristic, ids/counts only): r65-vv (no obligation must-vs-description question), r65-xx (no need-not / not-required question whose gold is not a ban),
#      r65-yy (no anyone / whoever eligibility question). The r64 profile (CA_PROFILE=r64) is unchanged and stays available for regression tests on r64 data.
# r64: en/zh/nl/el (§2 Simplified Chinese (r58/r61 checks: Han, no kana/Hangul, traditional-char heuristic, >=300 Han); §3 Dutch (Latin script, common-word markers,
#      not German: ß / ä / ö / ü or more German than Dutch marker words warn); §4 Greek (Greek script, >=300 Greek letters, no Cyrillic)), zh/nl/el threshold + permission words
#      (zh 至少/不少于/最多/不超过/以内/及以上 vs 超过/多于/少于/不足/未满; nl minstens/ten minste/minimaal/of meer/maximaal/hoogstens/ten hoogste/niet meer dan/tot en met vs meer dan/boven/ouder dan/minder dan/onder/jonger dan;
#      el τουλάχιστον/και άνω/το πολύ/έως/μέχρι/όχι περισσότερ- vs πάνω από/περισσότερ- από/άνω των/λιγότερ- από/κάτω από/κάτω των), nl/el patterns added to every kept heuristic
#      (same WARN tags; zh patterns were in the r58 base); MANDW zh 必须 / nl verplicht / el υποχρεωτικ; r63-who-notice and r63-ll also run in profile r64.
#      The r63 profile (CA_PROFILE=r63) is unchanged and stays available for regression tests on r63 data.
# r63: en/ko/id/sw (§2 Korean Hangul, no kana/Cyrillic, hanja-heavy heuristic, >=150 Hangul (r57/r60 checks); §3 Indonesian (Latin script, common-word markers,
#      no Vietnamese / Portuguese / Spanish letters); §4 Swahili (Latin script, common-word markers, no Indonesian markers dominating)), ko/id/sw threshold + permission words
#      (ko 이상/이하/이내/까지/최대/최소 vs 초과/미만/넘는; id minimal/paling sedikit/maksimal/paling banyak/tidak lebih dari/hingga/sampai vs lebih dari/di atas/kurang dari/di bawah/melebihi;
#      sw angalau/si chini ya/au zaidi/si zaidi ya/isiyozidi/hadi/kiwango cha juu vs zaidi ya/juu ya/chini ya/pungufu ya/kuzidi), id/sw patterns added to every kept heuristic
#      (same WARN tags; Korean patterns were added in r60); MANDW ko 필수 / id wajib / sw lazima;
#      NEW WARN r63-who-notice (round 62 NOTES fix 4; profile r63 only): a "who"-question in §2 (the everyday notice, addressed to its reader) whose gold says
#      "not stated" — r62 §2.q15 ("who may extend the stall time?", gold "not stated") was missed by every reader incl. the original's, because the notice
#      addresses its reader (stallholders); author item (ll) keeps "who … not stated" questions for genuinely actorless rules in INSTRUCTION sections only.
#      The r62 profile (CA_PROFILE=r62) is unchanged and stays available for regression tests on r62 data.
# r62: en/ja/pt/vi (§2 Japanese kana + kanji, no Hangul/Cyrillic, Simplified-only heuristic, >=30 kana, >=300 kana+kanji (r59 checks); §3 Portuguese (Brazilian)
#      with >=3 ã/õ/ç, no Spanish-only ñ/¿/¡ (r54 markers); §4 Vietnamese with >=30 Vietnamese letters ă đ ơ ư / tone-marked vowels (new)), ja/pt/vi threshold + permission words
#      (ja 以上/以下/以内/まで vs 超/を超える/未満; pt pelo menos/no mínimo/no máximo/até/a partir de vs mais de/acima de/menos de/abaixo de;
#      vi ít nhất/tối thiểu/tối đa/không quá/trở lên vs hơn N/trên N/dưới N/vượt quá/chưa đủ), pt/vi patterns added to every kept heuristic (same WARN tags);
#      the r61 language checks stay available as CA_PROFILE=r61 (regression test on r61 data);
#      FIX r59-hh: an English "who" in a relative clause ("a customer who …", "anyone who …") no longer counts as a who-question (r61 §1.q10 false positive);
#      NEW WARN r62-mand: a must-vs-optional question (required / mandatory / optional / obrigatório / facultativo / bắt buộc / 必須 / 任意 …) whose gold takes the
#      required branch must have accept regexes that pass each of "mandatory", "obligatory", "compulsory", "required" and the section's own word
#      (ja 必須, pt obrigatório, vi bắt buộc; r61 profile: zh 必须, it obbligatorio, pl obowiązkowe) — r61 §3.q4 artefact (gold "required", regex lacked "mandatory").
# r61: en/zh/it/pl (§2 Simplified Han, no kana/Hangul, traditional-char heuristic, >=300 Han from r58; §3 Italian Latin with à è é ì ò ù or common words from r55;
#      §4 Polish letters ą ć ę ł ń ó ś ź ż from r55), zh/it/pl threshold + permission words (r55/r58 tables: zh 以内/以下/不超过/至少/以上 vs 超过/少于/未满;
#      it almeno/al massimo/non oltre/fino a vs più di/oltre/meno di; pl do N/co najmniej/najwyżej vs powyżej/ponad/poniżej), all r60 WARN tags kept
#      (same names, zh/it/pl patterns added to the heuristics); r59-hh and r60-excl (ii) kept;
#      NEW r61-jj WARN (heuristic, ids only): a conditional-eligibility question about a non-X that asks whether they TOO may get it ("may a non-X also …?") whose gold starts with "no" while neither gold
#      nor accept regexes allow "not stated" (r60 §2.q15 gold-side implicature: the text only says "anyone who X may apply").
# r60: en/ko/de/tr (§2 Hangul, no kana, hanja-heavy heuristic from r57; §3 German Latin with >=10 ä/ö/ü/ß from r57; §4 Turkish letters ı ş ğ İ from r54), ko/de/tr threshold + permission words
#      (ko 이상/이하/이내/까지 vs 초과/미만; de mindestens/höchstens/bis zu vs mehr als/über/unter; tr en az/en fazla/kadar vs -den fazla/-den az),
#      all r59 WARN tags kept (same names, ko/de/tr patterns added to the r58 heuristics); r59-hh kept; NEW r60-excl WARN: no question looks like an
#      exclusive "only / reserved for" rule (author item (ii)); r58-10c ("only if") WARN message now says the question text must literally contain "only if" or the language's equivalent
#      (Korean …경우에만 / …에 한해서만, German "nur wenn" / "nur, wenn", Turkish "yalnızca … ise" / "sadece … ise").
# r59: en/ja/fr/ru (§2 kana+kanji, no Hangul/Cyrillic, Simplified-only-character heuristic; §3 French with >=10 accented letters; §4 Russian Cyrillic, no і/ї/є/ґ), ja/fr/ru threshold + permission words
#      (ja 以上/以下/以内/まで vs 超/を超える/未満; fr au moins/au plus/jusqu'à/à partir de vs plus de/moins de/au-delà de; ru не менее/не более/до/от vs более/свыше/менее/меньше),
#      all r58 WARN tags kept (same names, ja/fr/ru patterns added); NEW r59-hh WARN: an actor/role gold whose accept regexes name only ONE English noun of its role group
#      (customer|client, guest|visitor, resident|tenant, ...; r58 §4.q11 'client' artefact)
# r58: en/zh/es/hi (§2 Simplified Han, no kana/Hangul, traditional-char heuristic; §3 Spanish with >=10 á/é/í/ó/ú/ñ/ü/¿/¡; §4 Devanagari, Western digits), zh/es/hi threshold + permission words
#      (zh 以内/以下/不超过/至少 vs 超过/少于/不足; es hasta/como máximo/al menos/desde vs más de/menos de; hi तक/से अधिक नहीं/कम से कम vs से अधिक/से ज़्यादा/से कम),
#      r58 fix-10 WARNs: either/or questions whose accept regexes fail the bare branch word or a 'must — … ends with it' style answer (r57 §1.q11 artefact),
#      who-asks permission question, 'only if' restriction question, third-party must-duty question in an INSTRUCTION section (§1/§3/§4); r57 item-9 WARNs kept (zh/es/hi patterns)
# r57: en/ko/de/ar (§2 Hangul, no kana/kanji-only, no Cyrillic; §3 Latin with >=10 ä/ö/ü/ß; §4 Arabic script), ko/de/ar threshold + permission words,
#      r57 item-9 WARNs (must end/begin, third-party must leave/collect, never...even then never, recipient, yourself/in person), suggest-type words incl. 권장/empfohlen/يُنصح/يوصى;
# r56: en/ja/fr/uk (§2 kana+kanji, §3 French markers, §4 Cyrillic with і/ї/є/ґ), r56 fix checks (must end/begin, 'not stated' accept-vs-gold 8d, suggest wording); r55: en/zh/it/pl script + threshold-word counts per section (counts only; §2 Han chars, §3 Italian markers, §4 Polish markers),
#      §2 kana / traditional-character heuristics, permission-verb counts (r55 author item (o)), full-width digit warning,
#      fix-8 job-question order, fix-9 gold vs own regexes (WARN only; prints ids only) -- all r54 checks kept
import json,re,sys
bad=0
# ---- r63: language PROFILE (default r63 = en/ko/id/sw; CA_PROFILE=r62 (en/ja/pt/vi) or r61 (en/zh/it/pl) re-run older checks for regression tests) ----
# paths can be overridden for tests: CA_ORIG (default originals.txt), CA_Q (default ../round65_sealed/questions.json)
import os
PROFILE=os.environ.get('CA_PROFILE','r67')
ORIG=os.environ.get('CA_ORIG','originals.txt'); QPATH=os.environ.get('CA_Q','../round65_sealed/questions.json')
assert PROFILE in ('r61','r62','r63','r64','r65','r66','r67'),'CA_PROFILE must be r61..r67'
t=open(ORIG).read()
secs=re.split(r'(?m)^§(\d+)\s*\n',t)[1:]
S={secs[i]:secs[i+1].strip() for i in range(0,len(secs),2)}
print('profile:',PROFILE,'| sections:',sorted(S))
if sorted(S)!=['1','2','3','4']: bad=1
VI=r'[ăđơưĂĐƠƯ\u1ea0-\u1ef9]'          # Vietnamese-specific letters (ă đ ơ ư + tone-marked vowels, Latin Extended Additional)
PTL=r'[ãõç]'                           # Portuguese-specific letters
TH1=(r'\b(or more|at least|or older|up to|or fewer|no more than)\b',r'\b(more than|over|older than|under|less than|fewer than|younger than)\b')
if PROFILE=='r66':
    TH={'1':TH1,
        # §2 Korean (r60/r63 table)
        '2':(r'이내|이하|까지|이상|최대|최소|적어도',r'초과|미만|넘는|넘으면|넘을|보다 많|보다 적'),
        # §3 Arabic (r57 table)
        '3':(r'على الأقل|أو أكثر|لا يقل عن|لا يزيد عن|كحد أقصى|بحد أقصى|فما فوق|اعتباراً من|اعتبارا من',r'(?<!لا )(?<!ولا )أكثر من|(?<!لا )يزيد على|يتجاوز|أقل من|دون سن|(?<!\w)دون(?!\w)|فوق \d'),
        # §4 Czech (new in r66)
        '4':(r'\b(nejméně|alespoň|minimálně|a více|a starší|nejvýše|maximálně|nanejvýš|nejpozději)\b|\bdo \d',r'(?<!ne )\b(více než|víc než|méně než|starší než|mladší než|přes \d|pod \d)')}
    SCRIPT={'2':(r'[\uac00-\ud7a3]','Hangul syllables'),'3':(r'[\u0600-\u06ff]','Arabic letters'),'4':(r'[čďěňřšťžůČĎĚŇŘŠŤŽŮ]|\b(a|je|se|na|pro|že|není|nebo|pokud|může|musí|zákazník|prosím)\b','Czech markers (háčky / čárky or common words)')}
    LANG={'2':'ko','3':'ar','4':'cs'}
    PERM={'1':r'\b(may|can)\b','2':r'해도 됩니다|해도 된다|해도 좋|어도 됩니다|아도 됩니다|할 수 있|수 있습니다|가능합니다|허용',
          '3':r'يجوز|يمكن|يمكنك|يمكنكم|يُسمح|يسمح|مسموح|يحق|بإمكان',
          '4':r'\b(smí|smíte|smějí|může|můžete|mohou|lze|je možné|je dovoleno|je povoleno|mají právo|má právo)\b'}
    NONEN=r'[\uac00-\ud7a3\u0600-\u06ff]|[čďěňřšťžůČĎĚŇŘŠŤŽŮ]|\b(kdo|kdy|kolik|který|která|zákazník|může|musí|من|هل|كم|متى|العميل|يجوز|يجب)\b'
    MANDW={'2':'필수','3':'يجب','4':'povinn'}
elif PROFILE=='r65':
    TH={'1':TH1,
        # §2 Japanese (r59/r62 table)
        '2':(r'以上|以下|以内|まで|最大|多くても|少なくとも|最低',r'(?<!以)超える|超過|\d超|未満|に満たない|より多い|より少ない'),
        # §3 Hungarian (new in r65)
        '3':(r'\b(legalább|vagy több|vagy idősebb|minimum|legfeljebb|maximum|nem több mint|nem több, mint|legkésőbb)\b|\d+-ig\b|\d+-(tól|től|ától|étől)\b|kortól',r'(?<!nem )\b(több mint|több, mint|kevesebb mint|kevesebb, mint)\b|\d+-n[aáeé]l (több|kevesebb)\b|(?<!vagy )\b(idősebb|fiatalabb)\b|\b(felett|fölött|feletti|alatt|alatti)\b'),
        # §4 Hebrew (new in r65)
        '4':(r'לפחות|ומעלה|או יותר|לכל היותר|לא יותר מ|מקסימום|מינימום|החל מ|ואילך|עד \d|עד ה-?\d|עד ל-?\d',r'(?<!לא )יותר מ|(?<!לא )מעל|למעלה מ|פחות מ|מתחת ל|מתחת לגיל')}
    SCRIPT={'2':(r'[\u3040-\u30ff]','kana (hiragana/katakana)'),'3':(r'\b(a|az|egy|és|nem|hogy|ha|csak|vagy|meg|kell|minden|soha|legalább|nincs|aki|amely|ezt|azt|már|még|után|előtt|Ön|Önnek|Önt|ügyfél|ügyfelet|ügyfeleknek|szabad|lehet|kérjük|napon|órakor)\b','Hungarian markers (common words a / az / egy / nem / és / hogy …)'),'4':(r'[\u05d0-\u05ea]','Hebrew letters')}
    LANG={'2':'ja','3':'hu','4':'he'}
    PERM={'1':r'\b(may|can)\b','2':r'してもよい|しても構いません|してもかまいません|できます|できる|可能|許可|てよい|認められ',
          '3':r'\b(szabad|lehet|lehetséges|megengedett|engedélyezett|jogosult|jogosultak)\b|\b\w{2,}(?:hat|het)(?:ja|i|ják|ik|nak|nek|unk|ünk)?\b',
          '4':r'מותר|רשאי|רשאית|רשאים|רשאיות|ניתן ל|אפשר ל|יכול|יכולה|יכולים|זכאי|זכאית|זכאים'}
    NONEN=r'[\u3040-\u30ff\u4e00-\u9fff\u05d0-\u05ea]|[őűŐŰ]|\b(nem|és|hogy|ügyfél|ügyfelet|szabad|kell|kötelező|mikor|hány|mennyi|melyik|aki|vagy|lehet)\b'
    MANDW={'2':'必須','3':'kötelező','4':'חובה'}
elif PROFILE=='r64':
    TH={'1':TH1,
        # §2 Chinese (r61 table)
        '2':(r'以内|以下|不超过|至少|以上|不少于|最多|至多|及以上|满\d+岁|起',r'(?<!不)超过|(?<!不)少于|不足|未满|不满|低于|多于|大于|小于'),
        # §3 Dutch (new in r64)
        '3':(r'\b(minstens|ten minste|tenminste|minimaal|of meer|of ouder|vanaf|maximaal|hoogstens|ten hoogste|niet meer dan|tot en met|t/m|uiterlijk)\b',r'(?<!niet )\b(meer dan|boven de|boven|ouder dan|minder dan|onder de|jonger dan|langer dan)\b'),
        # §4 Greek (new in r64)
        '4':(r'τουλάχιστον|και άνω|και πάνω|το πολύ|το ανώτερο|έως|μέχρι|όχι περισσότερ|όχι πάνω από|κατ\' ανώτατο|μέγιστο|από τις',r'(?<!όχι )πάνω από|(?<!όχι )περισσότερ\w* από|άνω των|λιγότερ\w* από|κάτω από|κάτω των|μεγαλύτερ\w* από|μικρότερ\w* από|υπερβαίν')}
    SCRIPT={'2':(r'[\u4e00-\u9fff]','Han characters'),'3':(r'\b(de|het|een|en|van|niet|voor|met|als|op|is|zijn|wordt|worden|u|uw|je|jij|klant|klanten|mag|mogen|moet|moeten|geen|ook|naar|bij|alleen|kunt|wij|we|dat|die|er|aan)\b','Dutch markers (common words de / het / een / niet / voor / u …)'),'4':(r'[\u0370-\u03ff\u1f00-\u1fff]','Greek letters')}
    LANG={'2':'zh','3':'nl','4':'el'}
    PERM={'1':r'\b(may|can)\b','2':r'可以|允许|准许|可免费|可凭|可申请|可领取|能够',
          '3':r'\b(mag|mogen|mocht|kan|kunnen|kunt|toegestaan|is het toegestaan|heeft het recht|hebben het recht)\b',
          '4':r'μπορεί|μπορούν|μπορείτε|μπορείς|επιτρέπεται|επιτρέπονται|είναι επιτρεπτ|δικαιούται|δικαιούνται|έχει δικαίωμα|έχουν δικαίωμα'}
    NONEN=r'[\u4e00-\u9fff\u0370-\u03ff\u1f00-\u1fff]|\b(het|een|niet|voor|klant|mag|mogen|moet|wie|wat|wanneer|hoeveel|geen)\b'
    MANDW={'2':'必须','3':'verplicht','4':'υποχρεωτικ'}
elif PROFILE=='r63':
    TH={'1':TH1,
        # §2 Korean (r60 table)
        '2':(r'이내|이하|까지|이상|최대|최소|적어도',r'초과|미만|넘는|넘으면|넘을|보다 많|보다 적'),
        # §3 Indonesian (new in r63)
        '3':(r'\b(minimal|paling sedikit|sekurang-kurangnya|setidaknya|atau lebih|ke atas|maksimal|paling banyak|tidak lebih dari|sebanyak-banyaknya|hingga|sampai|mulai)\b',r'(?<!tidak )\b(lebih dari|di atas|melebihi|kurang dari|di bawah)\b'),
        # §4 Swahili (new in r63)
        '4':(r'\b(angalau|si chini ya|au zaidi|kuanzia|si zaidi ya|isiyozidi|kiwango cha juu|upeo wa|hadi)\b',r'(?<!si )\b(zaidi ya|juu ya|chini ya|pungufu ya|kuzidi|inayozidi)\b')}
    SCRIPT={'2':(r'[\uac00-\ud7a3]','Hangul syllables'),'3':(r'\b(yang|dan|untuk|tidak|Anda|dengan|jika|dari|pelanggan|harus|boleh|silakan|mohon|kami|atau|akan|sudah|bisa|dapat)\b','Indonesian markers (common words yang / dan / untuk / tidak / Anda …)'),'4':(r'\b(na|ya|wa|kwa|ni|za|katika|mteja|wateja|tafadhali|lazima|unaweza|kama|ikiwa|kabla|baada|hadi|siku|saa|shilingi)\b','Swahili markers (common words na / ya / kwa / ni / mteja / tafadhali …)')}
    LANG={'2':'ko','3':'id','4':'sw'}
    PERM={'1':r'\b(may|can)\b','2':r'해도 됩니다|해도 된다|해도 좋|어도 됩니다|아도 됩니다|할 수 있|수 있습니다|가능합니다|허용',
          '3':r'\b(boleh|dapat|bisa|diperbolehkan|diizinkan|dibolehkan|berhak)\b',
          '4':r'\b(unaweza|anaweza|wanaweza|mnaweza|inaweza|zinaweza|inaruhusiwa|unaruhusiwa|wanaruhusiwa|ruhusa|ana haki)\b'}
    NONEN=r'[\uac00-\ud7a3]|\b(yang|dan|untuk|tidak|Anda|apakah|siapa|berapa|kapan|boleh|harus|pelanggan|je|nani|ngapi|lini|mteja|kwa|ni|unaweza|lazima)\b'
    MANDW={'2':'필수','3':'wajib','4':'lazima'}
elif PROFILE=='r61':
    TH={'1':TH1,
        '2':(r'以内|以下|不超过|至少|以上|不少于|最多|至多|及以上|满\d+岁',r'(?<!不)超过|(?<!不)少于|不足|未满|不满|低于|多于|大于|小于'),
        '3':(r'\b(fino a|fino al|entro|almeno|o più|a partire da|non meno di|al massimo|non oltre|non più di)\b',r'(?<!non )\b(più di|oltre|superiore a|meno di|inferiore a|sotto i|maggiore di|minore di)\b'),
        '4':(r'\b(do \d|co najmniej|lub więcej|nie mniej niż|najwyżej|co najwyżej|maksymalnie|nie więcej niż|minimum)',r'(?<!nie )\b(powyżej|ponad|więcej niż|poniżej|mniej niż|starsz\w* niż|młodsz\w* niż)\b')}
    SCRIPT={'2':(r'[\u4e00-\u9fff]','Han characters'),'3':(r'[àèéìòù]|\b(non|il|della|cliente|deve|anche|per)\b','Italian markers (à/è/é/ì/ò/ù or common words)'),'4':(r'[ąćęłńóśźżŁŚŻ]|\b(nie|jest|klient|oraz|musi|dla)\b','Polish markers (ą/ć/ę/ł/ń/ó/ś/ź/ż or common words)')}
    LANG={'2':'zh','3':'it','4':'pl'}
    PERM={'1':r'\b(may|can)\b','2':r'可以|允许|准许|可免费|可凭|可申请|可领取','3':r'\b(può|possono|puoi|potete|è consentito|è permesso)\b','4':r'\b(może|mogą|możesz|można|wolno)\b'}
    NONEN=r'[\uac00-\ud7a3\u3040-\u30ff\u4e00-\u9fff\u0400-\u04ff]|[àèéìòùąćęłńóśźżŁŚŻ]|\b(il|della|cliente|può|deve|che|chi|quale|quando|quanto|nie|jest|klient|czy|może|dla|kto|który|ile)\b'
    MANDW={'2':'必须','3':'obbligatorio','4':'obowiązkowe'}   # original-language "required" word per section (r62-mand)
else:
    TH={'1':TH1,
        # §2 Japanese (r59 table)
        '2':(r'以上|以下|以内|まで|最大|多くても|少なくとも|最低',r'(?<!以)超える|超過|\d超|未満|に満たない|より多い|より少ない'),
        # §3 Portuguese (r54 table, Brazilian)
        '3':(r'\b(pelo menos|no mínimo|no máximo|ou mais|a partir d[eoa]s?|não mais d[eo]|até|mínimo de|máximo de)\b',r'(?<!não )\b(mais de|acima de|superior(es)? a|menos de|abaixo de|inferior(es)? a|maiores de|menores de)\b'),
        # §4 Vietnamese (new in r62)
        '4':(r'ít nhất|tối thiểu|tối đa|nhiều nhất|không quá|không vượt quá|trở lên|trở xuống|không dưới|không ít hơn|từ đủ|đủ \d+ tuổi',r'(?<!không )(?<!nhiều )\bhơn \d|nhiều hơn \d|(?<!không )ít hơn|\btrên \d|\bdưới \d|(?<!không )vượt quá|chưa đủ|\bquá \d')}
    SCRIPT={'2':(r'[\u3040-\u30ff]','kana (hiragana/katakana)'),'3':(PTL+r'|\b(não|você|cliente|pedido|deve|também|para)\b','Portuguese markers (ã/õ/ç or common words)'),'4':(VI,'Vietnamese letters (ă đ ơ ư or tone-marked vowels)')}
    LANG={'2':'ja','3':'pt','4':'vi'}
    PERM={'1':r'\b(may|can)\b','2':r'してもよい|しても構いません|してもかまいません|できます|できる|可能|許可|てよい|認められ',
          '3':r'\b(pode|podem|pode-se|podemos|é permitid[oa]|é possível|está autorizad[oa]|estão autorizad[oa]s|tem permissão)\b',
          '4':r'có thể|được phép|được quyền|cho phép'}
    NONEN=r'[\u3040-\u30ff\u4e00-\u9fff]|'+VI+r'|[ãõçâêô]|\b(não|você|cliente|pode|deve|quem|qual|quando|quanto|pedido|khách|được|không|bao nhiêu|khi nào)\b'
    MANDW={'2':'必須','3':'obrigatório','4':'bắt buộc'}
# Simplified-only Chinese characters (should not appear in Japanese §2; heuristic)
SIMP=r'[们这个来说会对国过时还开关点东门问题学与为让认识给钱请]'
TRAD=r'[們這個來說會對國過時還開關點東門問題學與為]'
UKR=r'[іїєґІЇЄҐ]'; RUSONLY=r'[ыэъЫЭЪ]'
for k,v in sorted(S.items()):
    w=len(v.split()); hangul=len(re.findall(r'[\uac00-\ud7a3]',v)); kana=len(re.findall(r'[\u3040-\u30ff]',v)); han=len(re.findall(r'[\u4e00-\u9fff]',v)); cyr=len(re.findall(r'[\u0400-\u04ff]',v)); it=len(re.findall(r'[àèéìòù]',v,re.I)); pl=len(re.findall(r'[ąćęłńóśźż]',v,re.I)); trad=len(re.findall(TRAD,v)); perm=len(re.findall(PERM[k],v,re.I)) if k in PERM else 0
    uk_letters=len(re.findall(UKR,v)); rus_only=len(re.findall(RUSONLY,v)); fr_acc=len(re.findall(r'[àâçéèêëîïôùûœ]',v,re.I)); de_l=len(re.findall(r'[äöüß]',v,re.I)); arab=len(re.findall(r'[\u0600-\u06ff]',v)); deva=len(re.findall(r'[\u0900-\u097f]',v)); es_l=len(re.findall(r'[áéíóúñü¿¡]',v,re.I)); fw=len(re.findall(r'[０-９]',v)); aind=len(re.findall(r'[\u0966-\u096f\u0660-\u0669\u06f0-\u06f9]',v)); latin=len(re.findall(r'[A-Za-z]',v))
    vi=len(re.findall(VI,v)); pt=len(re.findall(PTL,v,re.I)); es_only=len(re.findall(r'[ñ¿¡]',v))
    inc,exc=TH.get(k,('$^','$^')); ni=len(re.findall(inc,v,re.I)); ne=len(re.findall(exc,v,re.I))
    nlw=len(re.findall(r'\b(de|het|een|en|van|niet|voor|met|als|op|is|zijn|wordt|worden|u|uw|je|jij|klant|klanten|mag|mogen|moet|moeten|geen|ook|naar|bij|alleen|kunt|wij|we|dat|die|er|aan)\b',v,re.I)); dew=len(re.findall(r'\b(und|nicht|der|das|ist|Sie|für|mit|wenn|darf|muss|kein|keine|auch|nach|bei|nur|wir|dass|eine)\b',v)); grk=len(re.findall(r'[\u0370-\u03ff\u1f00-\u1fff]',v)); de_sp=len(re.findall(r'[ßäÄ]',v))
    huw=len(re.findall(r'\b(a|az|egy|és|nem|hogy|ha|csak|vagy|meg|kell|minden|soha|legalább|nincs|aki|amely|ezt|azt|már|még|után|előtt|Ön|Önnek|Önt|ügyfél|ügyfelet|ügyfeleknek|szabad|lehet|kérjük|napon|órakor)\b',v,re.I)); hu_dbl=len(re.findall(r'[őűŐŰ]',v)); hu_acc=len(re.findall(r'[áéíóöőúüűÁÉÍÓÖŐÚÜŰ]',v)); heb=len(re.findall(r'[\u05d0-\u05ea]',v)); heb_pts=len(re.findall(r'[\u05b0-\u05c7]',v)); simpj=len(re.findall(r'[们这个说对过时还开关东门问题为让认识给钱请]',v)); ro_cz=len(re.findall(r'[ăâșşțţčřšžůěĂȘȚČŘŠŽ]',v))
    simp=len(re.findall(SIMP,v)); idw=len(re.findall(r'\b(yang|dan|untuk|tidak|Anda|dengan|jika|dari|pelanggan|harus|boleh|silakan|mohon|kami|atau|akan|sudah|bisa|dapat)\b',v)); sww=len(re.findall(r'\b(na|ya|wa|kwa|ni|za|katika|mteja|wateja|tafadhali|lazima|unaweza|kama|ikiwa|kabla|baada|hadi|siku|saa|shilingi)\b',v))
    print(f'§{k}: {w} words, Simplified-only hits={simp}, uk-letters(і/ї/є/ґ)={uk_letters}, russian-only(ы/э/ъ)={rus_only}, {han} Han, {kana} kana, {hangul} Hangul, {cyr} Cyrillic, {it} it-letters(à/è/é/ì/ò/ù), {pl} pl-letters(ą/ć/ę/ł/ń/ó/ś/ź/ż), {pt} pt-letters(ã/õ/ç), {vi} vi-letters(ă/đ/ơ/ư/tone vowels), es-only(ñ/¿/¡)={es_only}, traditional-char hits={trad}, full-width digits={fw}, non-Western digits={aind}, 555-phones={len(re.findall(r"555",v))}, threshold words incl={ni} excl={ne}, permission verbs={perm}, fr-accents={fr_acc}, de-letters(ä/ö/ü/ß)={de_l}, es-letters(á/é/í/ó/ú/ñ/ü/¿/¡)={es_l}, Arabic={arab}, Devanagari={deva}, Latin={latin}')
    if PROFILE=='r63': print(f'    §{k} r63 markers: id-words={idw}, sw-words={sww}')
    if PROFILE=='r64': print(f'    §{k} r64 markers: nl-words={nlw}, de-words={dew}, Greek letters={grk}, ß/ä={de_sp}')
    csw=len(re.findall(r'\b(a|je|se|na|pro|že|není|nebo|pokud|když|ale|také|jen|pouze|může|můžete|musí|zákazník|zákazníci|prosím|který|která|které|však|při|podle|do|od|za|ve|v|s|z|k|o|i|si|bude|jsou|být|má|mají|nikdy|vždy)\b',v,re.I)); cs_dia=len(re.findall(r'[áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]',v)); cs_hk=len(re.findall(r'[čďěňřšťžČĎĚŇŘŠŤŽ]',v)); sk_only=len(re.findall(r'[äĺôŕĹŔ]',v)); heb2=heb
    if PROFILE=='r66': print(f'    §{k} r66 markers: ko Hangul={hangul}, Arabic letters={arab}, cs-words={csw}, cs-diacritics={cs_dia} (háček letters={cs_hk}), Slovak-only letters={sk_only}, Hebrew letters={heb2}')
    if PROFILE=='r65': print(f'    §{k} r65 markers: hu-words={huw}, hu-accents={hu_acc} (ő/ű={hu_dbl}), Hebrew letters={heb}, Hebrew points={heb_pts}, ja-safe Simplified-only={simpj}, ro/cz letters={ro_cz}, ß/ä={de_sp}, Greek={grk}')
    if fw or aind: print(f'WARN §{k}: full-width or non-Western digits present (author prompt asks for half-width Western digits 0-9)')
    if k in SCRIPT:
        p,n=SCRIPT[k]
        if not re.search(p,v,re.I if k in '34' else 0): print(f'WARN §{k}: no {n} found (expected language: {LANG[k]})')
    if k=='1' and (hangul or kana or han or cyr or arab or deva or vi): print('WARN §1: non-English script in the English section')
    if PROFILE=='r66':
        # r66 §1: no Arabic / Hebrew in the English section
        if k=='1' and (arab or heb): print('WARN §1: Arabic or Hebrew script in the English section')
        # r66 §2 Korean (r57/r60/r63 checks: Hangul, no kana/Cyrillic/Arabic, hanja-heavy heuristic, length)
        if k=='2' and not hangul: print('WARN §2: no Hangul found; §2 should be Korean (Hangul)')
        if k=='2' and (kana or cyr or arab or deva or vi or heb or grk): print('WARN §2: kana, Cyrillic, Arabic, Devanagari, Vietnamese, Hebrew or Greek letters found in the Korean section')
        if k=='2' and han and han > hangul//10: print(f'WARN §2: {han} Han characters; §2 should be Korean in Hangul, not kanji/hanja-heavy or Chinese')
        if k=='2' and hangul and hangul < 150: print(f'WARN §2: only {hangul} Hangul syllables; check §2 is natural Korean of the requested length')
        # r66 §3 Arabic: Arabic script, enough Arabic letters, no Hebrew / CJK / Cyrillic / Hangul, Latin only for names / e-mail / codes
        if k=='3' and (kana or han or hangul or cyr or heb or deva or grk): print('WARN §3: Hebrew, CJK, Hangul, Cyrillic, Devanagari or Greek found in the Arabic section')
        if k=='3' and arab < 300: print(f'WARN §3: only {arab} Arabic letters; check §3 is natural Modern Standard Arabic of the requested length')
        if k=='3' and arab and latin > arab//4: print(f'WARN §3: {latin} Latin letters vs {arab} Arabic; check §3 is written in Arabic script (Latin only for names, e-mail addresses, codes)')
        # r66 §4 Czech: Latin script, Czech diacritics (háčky / čárky), common Czech words, no Slovak-only letters, no non-Latin script
        if k=='4' and (kana or han or hangul or cyr or arab or heb or deva or grk): print('WARN §4: non-Latin script found in the Czech section')
        if k=='4' and (cs_dia < 15 or cs_hk < 3): print(f'WARN §4: only {cs_dia} Czech diacritics ({cs_hk} háček letters č ď ě ň ř š ť ž); check §4 is Czech with its háčky / čárky')
        if k=='4' and csw < 30: print(f'WARN §4: only {csw} common Czech words (a / je / se / na / pro / že …); check §4 is natural Czech')
        if k=='4' and sk_only: print(f'WARN §4: {sk_only} Slovak-only letters (ä ĺ ô ŕ); check §4 is Czech, not Slovak')
    elif PROFILE=='r65':
        # r65 §1: no Hebrew in the English section (the common §1 line covers the other scripts)
        if k=='1' and heb: print('WARN §1: Hebrew script in the English section')
        # r65 §2 Japanese (r59/r62 checks: kana + kanji, no Hangul/Cyrillic/Hebrew, Simplified-only heuristic, length)
        if k=='2' and not han: print('WARN §2: no kanji found; §2 should be Japanese (kana + kanji)')
        if k=='2' and (hangul or cyr or arab or deva or vi or heb or grk): print('WARN §2: Hangul, Cyrillic, Arabic, Devanagari, Vietnamese, Hebrew or Greek letters found in the Japanese section')
        if k=='2' and kana < 30: print(f'WARN §2: only {kana} kana characters; check §2 is natural Japanese, not Chinese')
        if k=='2' and kana and kana+han < 300: print(f'WARN §2: only {kana+han} kana+kanji characters; check §2 is natural Japanese of the requested length')
        if k=='2' and simpj>=3: print(f'WARN §2: {simpj} Simplified-Chinese-only character hits (r65 Japanese-safe list: 来 会 点 学 国 与 are also Japanese and not counted); §2 should be Japanese (heuristic)')
        # r65 §3 Hungarian: Latin script, Hungarian common words, Hungarian accents (ő / ű are Hungarian-only), no German / Portuguese / Spanish / Romanian / Czech / Vietnamese letters
        if k=='3' and (kana or han or cyr or hangul or arab or deva or grk or heb): print('WARN §3: non-Latin script in the Hungarian section')
        if k=='3' and huw < 30: print(f'WARN §3: only {huw} common Hungarian words (a / az / egy / nem / és / hogy …); check §3 is natural Hungarian')
        if k=='3' and (hu_acc < 20 or not hu_dbl): print(f'WARN §3: only {hu_acc} Hungarian accented letters ({hu_dbl} ő/ű); check §3 is Hungarian with its own accents (ő and ű are Hungarian-only)')
        if k=='3' and (de_sp or pt or es_only or vi or ro_cz): print(f'WARN §3: {de_sp} ß/ä, {pt} Portuguese (ã/õ/ç), {es_only} Spanish-only, {vi} Vietnamese and {ro_cz} Romanian/Czech letters in the Hungarian section')
        # r65 §4 Hebrew: Hebrew script, enough Hebrew letters, no Arabic / Cyrillic / CJK, few vowel points (modern unpointed Hebrew), Latin only for names / e-mail / codes
        if k=='4' and (kana or han or hangul or cyr or arab or deva or grk): print('WARN §4: Arabic, Cyrillic, CJK, Devanagari or Greek found in the Hebrew section')
        if k=='4' and heb < 300: print(f'WARN §4: only {heb} Hebrew letters; check §4 is natural Modern Hebrew of the requested length')
        if k=='4' and heb and latin > heb//4: print(f'WARN §4: {latin} Latin letters vs {heb} Hebrew; check §4 is written in Hebrew script (Latin only for names, e-mail addresses, codes)')
        if k=='4' and heb_pts > 20: print(f'WARN §4: {heb_pts} Hebrew vowel points (niqqud); the author prompt asks for normal unpointed Modern Hebrew')
    elif PROFILE=='r64':
        # r64 §2 Chinese (r58/r61 checks: Simplified Han, no kana/Hangul/Cyrillic/Greek, traditional-char heuristic, length)
        if k=='2' and not han: print('WARN §2: no Han characters found; §2 should be Simplified Chinese')
        if k=='2' and (kana or hangul or cyr or arab or deva or grk): print('WARN §2: kana, Hangul, Cyrillic, Arabic, Devanagari or Greek found in the Chinese section')
        if k=='2' and trad: print(f'WARN §2: {trad} traditional-character hits; §2 should be Simplified Chinese')
        if k=='2' and han and han < 300: print(f'WARN §2: only {han} Han characters; check §2 is natural Chinese of the requested length')
        # r64 §3 Dutch: Latin script, Dutch common words, not German (ß / ä, German marker words), no Vietnamese / Portuguese / Spanish-only letters
        if k=='3' and (kana or han or cyr or hangul or arab or deva or grk): print('WARN §3: non-Latin script in the Dutch section')
        if k=='3' and nlw < 30: print(f'WARN §3: only {nlw} common Dutch words (de / het / een / niet / voor / u …); check §3 is natural Dutch')
        if k=='3' and (de_sp or dew > nlw//3): print(f'WARN §3: {de_sp} ß/ä letters and {dew} German marker words (vs {nlw} Dutch); check §3 is Dutch, not German')
        if k=='3' and (vi or pt or es_only): print(f'WARN §3: {vi} Vietnamese, {pt} Portuguese (ã/õ/ç) and {es_only} Spanish-only letters in the Dutch section')
        # r64 §4 Greek: Greek script, no Cyrillic / CJK, enough Greek letters (Latin allowed only for names, e-mail addresses, codes)
        if k=='4' and (kana or han or hangul or cyr or arab or deva): print('WARN §4: Cyrillic, CJK, Arabic or Devanagari found in the Greek section')
        if k=='4' and grk < 300: print(f'WARN §4: only {grk} Greek letters; check §4 is natural Modern Greek of the requested length')
        if k=='4' and grk and latin > grk//4: print(f'WARN §4: {latin} Latin letters vs {grk} Greek; check §4 is written in Greek script (Latin only for names, e-mail addresses, codes)')
    elif PROFILE=='r63':
        # r63 §2 Korean (r57/r60 checks: Hangul, no kana/Cyrillic, hanja-heavy heuristic, length)
        if k=='2' and not hangul: print('WARN §2: no Hangul found; §2 should be Korean (Hangul)')
        if k=='2' and (kana or cyr or arab or deva or vi): print('WARN §2: kana, Cyrillic, Arabic, Devanagari or Vietnamese letters found in the Korean section')
        if k=='2' and han and han > hangul//10: print(f'WARN §2: {han} Han characters; §2 should be Korean in Hangul, not kanji/hanja-heavy or Chinese')
        if k=='2' and hangul and hangul < 150: print(f'WARN §2: only {hangul} Hangul syllables; check §2 is natural Korean of the requested length')
        # r63 §3 Indonesian: Latin script, Indonesian common words, no Vietnamese / Portuguese / Spanish-only letters, not Swahili
        if k=='3' and (kana or han or cyr or hangul or arab or deva): print('WARN §3: non-Latin script in the Indonesian section')
        if k=='3' and idw < 30: print(f'WARN §3: only {idw} common Indonesian words (yang / dan / untuk / tidak / Anda …); check §3 is natural Indonesian')
        if k=='3' and (vi or pt or es_only): print(f'WARN §3: {vi} Vietnamese, {pt} Portuguese (ã/õ/ç) and {es_only} Spanish-only letters in the Indonesian section (Indonesian uses plain Latin letters)')
        if k=='3' and sww > idw: print(f'WARN §3: more Swahili ({sww}) than Indonesian ({idw}) marker words; check §3 is Indonesian')
        # r63 §4 Swahili: Latin script, Swahili common words, not Indonesian
        if k=='4' and (kana or han or hangul or cyr or arab or deva): print('WARN §4: non-Latin script found in the Swahili section')
        if k=='4' and sww < 30: print(f'WARN §4: only {sww} common Swahili words (na / ya / kwa / ni / mteja …); check §4 is natural Swahili')
        if k=='4' and (vi or pt or es_only): print(f'WARN §4: {vi} Vietnamese, {pt} Portuguese and {es_only} Spanish-only letters in the Swahili section (Swahili uses plain Latin letters)')
        if k=='4' and idw > sww: print(f'WARN §4: more Indonesian ({idw}) than Swahili ({sww}) marker words; check §4 is Swahili')
    elif PROFILE=='r61':
        # r61 §2 Chinese (r58 checks)
        if k=='2' and (kana or hangul or cyr or arab or deva): print('WARN §2: kana, Hangul, Cyrillic, Arabic or Devanagari found in the Chinese section')
        if k=='2' and trad: print(f'WARN §2: {trad} traditional-character hits; §2 should be Simplified Chinese')
        if k=='2' and han and han < 300: print(f'WARN §2: only {han} Han characters; check §2 is natural Chinese of the requested length')
        # r61 §3 Italian (r55 checks)
        if k=='3' and (kana or han or cyr or hangul or arab or deva): print('WARN §3: non-Latin script in the Italian section')
        if k=='3' and it < 3: print(f'WARN §3: only {it} Italian accented letters (à è é ì ò ù); check the Italian uses its own accents')
        # r61 §4 Polish (r55 checks)
        if k=='4' and (kana or han or hangul or cyr or arab or deva): print('WARN §4: non-Latin script found in the Polish section')
        if k=='4' and not pl: print('WARN §4: no Polish-specific letters (ą ć ę ł ń ó ś ź ż) found; check the Polish uses its own letters')
    else:
        # r62 §2 Japanese (r59 checks: kana + kanji, no Hangul/Cyrillic, Simplified-only heuristic)
        if k=='2' and not han: print('WARN §2: no kanji found; §2 should be Japanese (kana + kanji)')
        if k=='2' and (hangul or cyr or arab or deva or vi): print('WARN §2: Hangul, Cyrillic, Arabic, Devanagari or Vietnamese letters found in the Japanese section')
        if k=='2' and kana < 30: print(f'WARN §2: only {kana} kana characters; check §2 is natural Japanese, not Chinese')
        if k=='2' and kana and kana+han < 300: print(f'WARN §2: only {kana+han} kana+kanji characters; check §2 is natural Japanese of the requested length')
        if k=='2' and simp>=3: print(f'WARN §2: {simp} Simplified-Chinese-only character hits; §2 should be Japanese (heuristic)')
        # r62 §3 Portuguese (Brazilian): Latin script, ã/õ/ç present, no Spanish-only ñ ¿ ¡, no Vietnamese letters
        if k=='3' and (kana or han or cyr or hangul or arab or deva): print('WARN §3: non-Latin script in the Portuguese section')
        if k=='3' and pt < 3: print(f'WARN §3: only {pt} Portuguese letters (ã õ ç); check §3 is Portuguese with its own letters (não, ação, você …)')
        if k=='3' and es_only: print(f'WARN §3: {es_only} Spanish-only characters (ñ ¿ ¡); §3 must be Portuguese, not Spanish')
        if k=='3' and vi: print(f'WARN §3: {vi} Vietnamese letters in the Portuguese section')
        # r62 §4 Vietnamese: Latin script with Vietnamese letters (ă đ ơ ư + tone marks); no CJK; enough Vietnamese letters
        if k=='4' and (kana or han or hangul or cyr or arab or deva): print('WARN §4: non-Latin script found in the Vietnamese section')
        if k=='4' and vi < 30: print(f'WARN §4: only {vi} Vietnamese letters (ă đ ơ ư / tone-marked vowels); check §4 is natural Vietnamese with full diacritics')
    if k in '134' and perm<2: print(f'WARN §{k}: fewer than 2 may-type permission verbs (author item (o) asks for at least two permission lines; heuristic count)')
    if not ni or not ne: print(f'WARN §{k}: missing an inclusive or exclusive threshold word (boundary block asks for both; counts are heuristic)')
Q=json.load(open(QPATH))['questions']
from collections import Counter
nonen=sum(bool(re.search(NONEN,q.get('q',''),re.I)) for q in Q)
print('questions:',len(Q),'per section',dict(Counter(q['sec'] for q in Q)),'types',dict(Counter(q['type'] for q in Q)),'hop2',sum(q.get('hop',1)>1 for q in Q),'non-English (heuristic)',nonen)
if not 52<=len(Q)<=60: bad=1
if nonen < len(Q)//5: print('WARN: fewer than ~1/5 of questions look non-English (author asked ~1/3 in '+'/'.join(LANG.values())+')')
ids=[q['id'] for q in Q]
if len(set(ids))!=len(ids): print('DUPLICATE ids');bad=1
ns=0;nsok=0
for q in Q:
    for k in ['id','sec','type','q','gold','accept']:
        if k not in q: print('missing key',k,'in',q.get('id'));bad=1
    for x in q.get('accept',[])+q.get('reject',[]):
        try: re.compile(x)
        except re.error as e: print('BAD REGEX in',q['id'],e);bad=1
    if 'not stated' in q['gold'].lower():
        ns+=1; ok=all(re.search(x,'not stated',re.I) for x in q['accept']) and not any(re.search(x,'not stated',re.I) for x in q.get('reject',[]))
        nsok+=ok
        if not ok: print('gold has "not stated" but a bare "not stated" fails its regexes:',q['id'])
# r56 item 8d (WARN): an accept regex that lists "not stated"-type wording while the gold text lacks the words "not stated"
# (score.py then fails a bare "not stated": r55 summarize §4.q15); also: gold has no "not stated" but accept regexes would pass a bare "not stated"
w8d=[q['id'] for q in Q if 'not stated' not in q['gold'].lower() and (any(re.search(r'not\W*(stated|named|specified|say|state)',x) or re.search(r'does\W*n.t\W*(say|state|name)',x) or 'unspecified' in x for x in q.get('accept',[])) or (q['accept'] and all(re.search(x,'not stated',re.I) for x in q['accept'])))]
if w8d: print('WARN 8d: accept regexes allow a bare "not stated" but the gold text lacks the words "not stated" (scorer will fail that answer; ask the author to align gold and regexes):',w8d)
warn=[q['id'] for q in Q if re.match(r'\W*no\b',q['gold'],re.I) and re.search(r'only|cover|appl',q['gold'],re.I) and 'not stated' not in q['gold'].lower() and re.search(r'on (its|your) own|by itself|yourself|assistant',q['q'],re.I)]
if warn: print('WARN fix-1: actor-style "no (covers only ...)" golds without "not stated":',warn)
# r51 fix 6: open-list golds ("likely yes ... not stated also accepted") must pass bare yes / likely yes / not stated and fail bare no
ol=[q for q in Q if 'likely yes' in q['gold'].lower()]
for q in ol:
    acc=lambda a: all(re.search(x,a,re.I) for x in q['accept']) and not any(re.search(x,a,re.I) for x in q.get('reject',[]))
    if not (acc('yes') and acc('likely yes') and acc('not stated') and not acc('no')): print('fix-6 open-list gold regexes wrong:',q['id']);bad=1
# r52 fix 7: 'should' questions must make the reader choose; a bare 'required'/'must' answer must fail the gold regexes, and 'recommended' must pass
sh=[q for q in Q if 'recommend' in q['gold'].lower() and 'not required' in q['gold'].lower()]
# r56 item 7 (WARN, counts only): must end/begin obligation lines and 'suggest' wording
nsug=[q['id'] for q in sh if not re.search('suggest|推奨|おすすめ|お勧め|望ましい|任意|recommand|conseill|sugg|facultatif|рекоменд|желательно|совет|необязательн|권장|추천|제안|필수는 아님|선택|empfohlen|empfehlenswert|vorgeschlagen|nicht verpflichtend|freiwillig|öneril|tavsiye|zorunlu değil|isteğe bağlı|suggeri|consiglia|raccomand|facoltativ|zalec|suger|rekomend|niewymagane|nieobowiązkow|recomend|sugerid|aconselh|facultativ|opcional|não obrigatóri|khuyến|khuyên|không bắt buộc|tùy chọn|\\bnên\\b|disarankan|dianjurkan|sebaiknya|tidak wajib|opsional|inapendekezwa|inashauriwa|si lazima|hiari|建议|推荐|最好|非必须|不强制|可选|aanbevolen|aangeraden|geadviseerd|aan te raden|niet verplicht|optioneel|vrijwillig|συνιστάται|συνίσταται|προτείνεται|καλό είναι|προαιρετικ|δεν είναι υποχρεωτικ|ajánlott|javasolt|ajánlatos|nem kötelező|opcionális|választható|מומלץ|רצוי|מוצע|לא חובה|אופציונלי|רשות',' '.join(q['accept']),re.I)]
if nsug: print('WARN r58-8d: should-question accept regexes lack any "suggest"-type wording (suggest/推奨/おすすめ/recommandé/conseillé/suggéré/рекомендуется/желательно):',nsug)
# r57 item 9 (WARN, heuristic, counts only; question text is never printed)
def qcount(pat): return [q['id'] for q in Q if re.search(pat,q.get('q',''),re.I)]
CHK=[('r58-7','must end/begin-with obligation test (author item (t)/(x))',r'must (end|begin|start)|required.*(end|begin|start)|(end|begin|start).*required|without (the|that) (closing|opening|final|first) (sentence|line|phrase)|必须以|结尾|开头|debe (terminar|acabar|empezar|comenzar|cerrar)|termin\w* con la frase|empez\w* con la frase|(समाप्त|ख़त्म|खत्म|शुरू|आरंभ) (होना|करना|हो)'),
     ('r58-9a','third-party "must leave/collect" duty test (author item (y))',r'(courier|driver|owner|supplier|delivery|parent|member|client|customer|guest)s?\W.*\b(must|have to|required to|supposed to|need to)\b.*\b(leave|collect|pick up|drop|bring|deliver|return)|\b(must|have to|required to|supposed to|need to)\b.*\b(courier|driver|owner|supplier|delivery)|快递|司机|送货|配送|主人|物主|失主|(mensajer|repartidor|conductor|dueñ|propietari|transportista)\w*|(deben|debe|tienen que|tiene que)\W.*(dejar|recoger|entregar|retirar)|कूरियर|डिलीवरी|मालिक|ड्राइवर|(छोड़|ले जा|उठा|जमा कर)\w*.*(चाहिए|होगा|होगी|ज़रूरी|जरूरी|अनिवार्य)'),
     ('r58-9b','"never ... even then never ..." chain test (author item (z))',r'even (then|if|for|with|when)|exception.*(still|also|but)|即使|即便|就算|那时也|ni siquiera|incluso (entonces|así|en ese caso|si|para)|aun así|तब भी|फिर भी|उस स्थिति में भी|उस हालत में भी'),
     ('r58-9c','recipient test (who receives a sent/forwarded item)',r'\b(to whom|send (it|them|this|the \w+) to|who (gets|receives|should receive)|recipient|whom)\b|发给谁|给谁|寄给谁|交给谁|收件人|a quién|destinatari|किसे|किसको|किसके पास|किसको भेज'),
     ('r58-9d','"yourself" / in-person / personally test',r'\byourself\b|\bin person\b|\bpersonally\b|\bon (your|its) own\b|本人|亲自|自己|usted mism|personalmente|en persona|por su cuenta|por sí mism|स्वयं|ख़ुद|खुद|व्यक्तिगत'),
     ('r58-10b','who-asks permission test ("if a customer asks X, who may do Y?" / "may the assistant …?", author item (cc))',r'\bif (a|the|any|an) \w*\s?(customer|guest|client|member|parent|caller|visitor|resident|buyer|patient)s? (asks|wants|requests|writes|would like)|\bwho may\b|\bwho is allowed\b|如果.{0,12}(要求|想|申请|请求|希望)|谁可以|si (un|una|el|la) \w*\s?(cliente|huésped|socio|visitante|vecino|comprador)\w* (pide|quiere|solicita|escribe|desea)|quién puede|अगर .{0,30}(माँग|मांग|चाह|अनुरोध|कहे)|कौन .{0,20}सकता'),
     ('r58-10c','"only if" restriction test (author item (dd))',r'\bonly (if|when|after|once)\b|只有|仅在|只在|仅当|只能在|solo si|sólo si|únicamente (si|cuando)|solo cuando|sólo cuando|केवल तभी|सिर्फ़ तभी|सिर्फ तभी|केवल तब|सिर्फ़ तब')]
# r59: ja / fr / ru alternatives added to every r58 heuristic (tags unchanged)
EXTRA={'r58-7':r'で終わ|で始め|で結|締めくく|(se )?termin\w* par|commenc\w* par|finir par|заканчива|оканчива|начинаться с|начинать с|끝나야|시작해야|끝맺|으로 끝나|mit dem Satz|(enden|beginnen|anfangen) muss|muss .*(enden|beginnen)|(ile|cümlesiyle) (bitmeli|başlamalı)|bitmelidir|başlamalıdır|必须以|结尾|开头|结束语|(deve|devono) (terminare|iniziare|cominciare)|termin\w* con la frase|inizi\w* con la frase|musi (się )?(kończyć|zaczynać)|kończyć się zdaniem',
       'r58-9a':r'配達員|配送業者|宅配|運転手|持ち主|所有者|飼い主|livreur|coursier|transporteur|propriétaire|chauffeur|(doivent|doit)\W.*(déposer|laisser|récupérer|reprendre|venir chercher)|курьер|доставщик|водител|владел|хозя|(должн\w*|обязан\w*)\W.*(оставл|оставить|забрать|забира|привез|сдать)|택배|기사|주인|소유자|(Kurier|Fahrer|Lieferant|Besitzer|Eigentümer)\w*.*(müssen|muss)|(müssen|muss).*(abholen|hinterlegen|abstellen|ablegen|abgeben)|kurye|kuryeler|sürücü|sahibi|sahipleri|(bırakmalı|teslim almalı|almalı)\w*|(corrier|fattorin|autista|conducent|proprietari)\w*|(devono|deve)\W.*(lasciare|ritirare|consegnare|portare)|kurier|kierowc|właściciel|(muszą|musi|powin)\w*\W.*(zostawi|odebra|dostarczy|przynie)',
       'r58-9b':r'その場合でも|それでも|たとえ|でさえ|même (dans ce cas|alors|si|pour|quand|lorsque)|malgré tout|даже (тогда|если|в этом случае|при|для|когда)|всё равно|все равно|그 경우에도|그래도|예외.*(도|라도)|auch dann|selbst dann|sogar|o durumda bile|o zaman bile|yine de|bu durumda dahi|nemmeno allora|neanche allora|anche in quel caso|nawet wtedy|nawet w takim przypadku|mimo to',
       'r58-9c':r'誰に|どなたに|宛先|送り先|送付先|à qui|destinataire|(?<!\w)кому(?!\w)|получател|адресат|누구에게|누구한테|an wen|\bwem\b|kime|kimlere|a chi|destinatari|komu|odbiorc|adresat',
       'r58-9d':r'本人|自分で|ご自身|直接|vous-même|lui-même|elle-même|eux-mêmes|personnellement|en personne|(?<!\w)(лично|сам|сама|сами|самостоятельно)(?!\w)|직접|본인|스스로|persönlich|selbst|kendisi|bizzat|şahsen|di persona|personalmente|lei stess|lui stess|osobiście|\bsam\b|\bsama\b',
       'r58-10b':r'(お客様|客|会員|保護者|利用者|住民|ゲスト).{0,10}(希望|依頼|求め|頼|申し出)|誰が.{0,12}(できます|してもよい|可能)|どなたが|\bsi (un|une|le|la) \w*\s?(client|cliente|invité|membre|parent|visiteur|résident|acheteur)\w* (demande|souhaite|veut|écrit|voudrait)|qui peut|qui a le droit|если (клиент|гость|посетител|член|родител|житель|покупател)\w* (просит|хочет|пишет|попросит|захочет)|кто может|кто вправе|кому можно|(고객|손님|회원|보호자|이용자|주민|게스트).{0,10}(원하|요청|부탁|희망)|누가.{0,12}(해도 됩|할 수 있)|wenn (ein|eine|der|die) \w*\s?(Kunde|Kundin|Gast|Mitglied|Elternteil|Besucher|Bewohner|Käufer)\w* (fragt|möchte|will|bittet|schreibt)|wer darf|wer kann|\bbir (müşteri|misafir|üye|veli|ziyaretçi|sakin)\w*.{0,20}(ister|sorar|talep eder|yazarsa)|kim .{0,15}(bilir|yapabilir)|kim yapabilir|se (un|una|il|la) \w*\s?(cliente|ospite|socio|genitore|visitatore|residente|acquirente)\w* (chiede|vuole|richiede|scrive|desidera)|chi può|jeśli (klient|gość|członek|rodzic|odwiedzając|mieszkaniec)\w*.{0,20}(zapyta|poprosi|chce|napisze)|kto może',
       'r58-10c':r'場合に限り|場合のみ|ときのみ|時のみ|に限って|seulement si|uniquement si|uniquement (lorsque|quand)|seulement (lorsque|quand)|\bque si\b|только если|только в том случае|только когда|лишь если|лишь в случае|경우에만|경우에 한해서|때에만|때만|에 한해서만|한하여|\bnur,? (wenn|falls)\b|nur dann,? wenn|ausschließlich,? wenn|\b(yalnızca|sadece|ancak) .{0,100}?(ise|ysa|se|sa)\b|solo se|soltanto se|solamente se|\btylko (jeśli|gdy|wtedy)\b|wyłącznie (jeśli|gdy)|tylko w przypadku'}
# r62: pt / vi alternatives added to every r58 heuristic (ja patterns are already in EXTRA from r59; tags unchanged)
EXTRA62={'r58-7':r'deve (terminar|começar|iniciar|encerrar|acabar)|termin\w* com a frase|começ\w* com a frase|phải kết thúc bằng|phải bắt đầu bằng|kết thúc bằng câu|bắt đầu bằng câu|mở đầu bằng câu',
       'r58-9a':r'(entregador|motoboy|motorista|transportador|dono|proprietári)\w*|(devem|deve|precisam|têm de|têm que)\W.*(deixar|retirar|buscar|entregar|levar|recolher)|người giao hàng|nhân viên giao hàng|shipper|tài xế|chủ sở hữu|người chủ|phải\W.*(để lại|nhận lại|lấy lại|mang|giao|đến lấy)',
       'r58-9b':r'nem mesmo (assim|nesse caso|então)|mesmo (assim|nesse caso|então)|ainda assim|ngay cả khi đó|kể cả khi đó|ngay cả trong trường hợp|kể cả trong trường hợp|dù vậy|ngay cả',
       'r58-9c':r'para quem|a quem|destinatári|cho ai|gửi ai|người nhận',
       'r58-9d':r'pessoalmente|em pessoa|você mesm|o próprio|a própria|por conta própria|tự mình|đích thân|trực tiếp|bản thân|chính (khách|người|chủ)',
       'r58-10b':r'\bse (um|uma|o|a) \w*\s?(cliente|hóspede|sócio|visitante|morador|comprador|membro|responsável)\w* (pedir|quiser|solicitar|escrever|desejar)|quem pode|nếu (một |có )?(khách|khách hàng|thành viên|hội viên|phụ huynh|cư dân|người mua)\w* (yêu cầu|muốn|đề nghị|xin|viết|hỏi)|(?<!\w)[Aa]i (có thể|được phép|được quyền)',
       'r58-10c':r'\bsó (se|quando)\b|somente (se|quando)|apenas (se|quando)|unicamente se|chỉ khi|chỉ nếu|chỉ trong trường hợp'}
for _k,_v in EXTRA62.items(): EXTRA[_k]=EXTRA[_k]+'|'+_v
# r63: Indonesian / Swahili alternatives added to every r58 heuristic (Korean patterns are already in EXTRA from r60; tags unchanged)
EXTRA63={'r58-7':r'harus (diakhiri|dimulai|ditutup|diawali) dengan|(diakhiri|diawali|ditutup|dimulai) dengan kalimat|lazima (iishe|ianze|imalizike|imalizwe|ianzishwe) (kwa|na)|(iishe|ianze|kumalizia|kuanza) kwa sentensi|kumalizia kwa',
       'r58-9a':r'\b(kurir|sopir|pengemudi|pemilik|petugas pengantar)\b|\b(harus|wajib)\W.*(meninggalkan|menitipkan|mengambil|menyerahkan|meletakkan|menaruh|membawa)|\b(msafirishaji|wasafirishaji|dereva|madereva|mmiliki|wamiliki|mletaji|waletaji)\b|lazima\W.*(waache|aache|wachukue|achukue|walete|alete|waweke|aweke|wakabidhi|akabidhi)',
       'r58-9b':r'bahkan (saat itu|dalam hal itu|dalam kasus itu|jika|untuk)|meskipun (begitu|demikian)|tetap tidak|hata (hivyo|hapo|katika hali hiyo|kama|kwa)|bado (usi|si)',
       'r58-9c':r'kepada siapa|untuk siapa|penerima|dikirim ke siapa|kwa nani|kwa (mtu )?gani|mpokeaji|apelekewe nani|atumiwe nani',
       'r58-9d':r'\bsendiri\b|secara (langsung|pribadi)|datang sendiri|anda sendiri|\bmwenyewe\b|\bwenyewe\b|binafsi|ana kwa ana',
       'r58-10b':r'\bjika (seorang |ada )?(pelanggan|tamu|anggota|orang tua|wali|penghuni|pembeli)\w* (meminta|ingin|mau|menulis|bertanya|mengajukan)|siapa (yang )?(boleh|dapat|bisa|berhak)|\b(mteja|mgeni|mwanachama|mzazi|mkazi|mnunuzi)\b \w*(akiomba|akitaka|akiandika|akiuliza)|nani (anaweza|anaruhusiwa|ana haki)',
       'r58-10c':r'hanya (jika|bila|apabila|kalau|ketika)|ikiwa tu|pale tu|endapo tu|iwapo tu|tu ikiwa'}
for _k,_v in EXTRA63.items(): EXTRA[_k]=EXTRA[_k]+'|'+_v
# r64: Dutch / Greek alternatives added to every r58 heuristic (Chinese patterns are in the r58 base; tags unchanged)
EXTRA64={'r58-7':r'moet (eindigen|beginnen|afsluiten|openen) met|(eindig|begin|sluit)\w* (af )?met de zin|afsluiten met de zin|πρέπει να (τελειώνει|ξεκινά|αρχίζει|κλείνει|τελειώνουν|ξεκινούν)|(τελειώνει|ξεκινά|κλείνει) με τη φράση|με την πρόταση',
       'r58-9a':r'\b(koerier|bezorger|pakketbezorger|chauffeur|eigenaar|leverancier)\w*|\b(moet|moeten)\W.*(achterlaten|ophalen|afleveren|afgeven|brengen|terugbrengen|neerzetten)|κούριερ|διανομέ|οδηγ|ιδιοκτήτ|προμηθευτ|πρέπει να\W.*(αφήσ|παραλάβ|παραδώσ|φέρ|επιστρέψ|πάρ)',
       'r58-9b':r'zelfs dan|ook dan niet|zelfs in dat geval|ook in dat geval|toch niet|zelfs als|ακόμη και τότε|ακόμα και τότε|ακόμη και σε αυτή την περίπτωση|ακόμα και σε αυτή την περίπτωση|ούτε τότε|ακόμη και αν|ακόμα και αν',
       'r58-9c':r'aan wie|naar wie|voor wie|ontvanger|geadresseerde|σε ποιον|σε ποια|σε ποιους|προς ποιον|παραλήπτ|αποδέκτ',
       'r58-9d':r'\bzelf\b|persoonlijk|in persoon|eigenhandig|zelfstandig|ο ίδιος|η ίδια|οι ίδιοι|τον ίδιο|την ίδια|εσείς οι ίδιοι|προσωπικά|αυτοπροσώπως|μόνος σας|μόνη σας',
       'r58-10b':r'\bals (een |de )?(klant|gast|lid|ouder|voogd|bewoner|koper|bezoeker|huurder)\w* (vraagt|wil|verzoekt|schrijft|meldt|wenst)|wie mag|wie mogen|wie is bevoegd|wie heeft het recht|αν (ένας |μια |ένα |ο |η )?(πελάτ|επισκέπτ|μέλ|γονέ|κηδεμόν|ένοικ|αγοραστ)\w* (ζητήσει|θέλει|γράψει|ζητά|επιθυμεί)|ποιος (μπορεί|επιτρέπεται|δικαιούται)|ποιοι (μπορούν|δικαιούνται)',
       'r58-10c':r'alleen (als|wanneer|indien)|uitsluitend (als|wanneer|indien)|enkel (als|wanneer|indien)|slechts (als|wanneer|indien)|μόνο (αν|εάν|εφόσον|όταν)|μόνον (αν|εάν|εφόσον|όταν)'}
if PROFILE=='r64':
    for _k,_v in EXTRA64.items(): EXTRA[_k]=EXTRA[_k]+'|'+_v
# r65: Hungarian / Hebrew alternatives added to every r58 heuristic (Japanese patterns are in EXTRA from r59; tags unchanged)
EXTRA65={'r58-7':r'(kell|kell, hogy) (végződ|kezdőd|zárul|záruljon|kezdődjön|végződjön)|(mondattal|szöveggel) (kell )?(zárul|kezdőd|végződ)|חייב(ת|ים|ות)? (להסתיים|להתחיל|להיפתח|להיסגר) ב|(מסתיים|מתחיל|נפתח|נסגר) במשפט',
       'r58-9a':r'\b(futár|futárok|futárnak|futároknak|sofőr|szállító|tulajdonos|tulajdonosok|tulajdonosnak)\w*|\bkell\W.*\b(hagyni|hagyniuk|elvinni|elvinniük|átvenni|átvenniük|leadni|leadniuk|visszahozni|elhozni)|שליח|שליחים|נהג|בעלים|ספק|חייב(ת|ים|ות)?\W.*(להשאיר|לאסוף|למסור|להביא|להחזיר|לקחת)',
       'r58-9b':r'még akkor (sem|se)|még ebben az esetben (sem|se)|akkor sem|ebben az esetben sem|még ha|גם אז|אפילו אז|גם במקרה כזה|גם במקרה זה|אפילו אם|גם אם',
       'r58-9c':r'\bkinek\b|\bkiknek\b|kinek a részére|címzett|למי|אל מי|נמען',
       'r58-9d':r'saját maga|saját maguk|\bmaga\b|\bmaguk\b|személyesen|önállóan|saját kezűleg|בעצמו|בעצמה|בעצמם|בעצמן|בעצמך|בעצמכם|באופן אישי|אישית',
       'r58-10b':r'\bha (egy |az )?(ügyfél|vendég|tag|szülő|gondviselő|lakó|bérlő|vásárló|látogató)\w* (kéri|kér|szeretné|szeretne|írja|jelzi|kérdezi)|ki (kérhet|teheti|engedélyezheti|hagyhatja jóvá|jogosult)|\bki\b.{0,20}\b(szabad|lehet)|אם (לקוח|אורח|חבר|הורה|אפוטרופוס|דייר|שוכר|קונה|מבקר)\w* (מבקש|רוצה|כותב|שואל|מבקשת|רוצה)|מי (רשאי|רשאית|רשאים|יכול|מותר|זכאי)|למי מותר',
       'r58-10c':r'csak (akkor,? )?ha\b|kizárólag (akkor,? )?ha\b|csak abban az esetben|csak amikor|רק אם|רק כאשר|רק כש|אך ורק אם|רק במקרה ש'}
if PROFILE=='r65':
    for _k,_v in EXTRA65.items(): EXTRA[_k]=EXTRA[_k]+'|'+_v
# r66: Arabic / Czech alternatives added to every r58 heuristic (Korean patterns are in EXTRA from r60; tags unchanged)
EXTRA66={'r58-7':r'(يجب|ينبغي) أن (ينتهي|يبدأ|تبدأ|تنتهي)|(musí|má) (končit|začínat|být zakončen|začít)',
       'r58-9a':r'سائق|السائقون|مندوب|المندوبون|مالك|الملاك|المورد|kurýr|řidič|majitel|dodavatel|\bmusí\b',
       'r58-9b':r'حتى في هذه الحالة|حتى حينها|ani tehdy|ani v tom případě|ani v takovém případě',
       'r58-9c':r'لمن|إلى من|المستلم|komu|příjemce',
       'r58-9d':r'بنفسه|بنفسها|بنفسهم|بنفسك|شخصياً|شخصيا|\bsám\b|\bsama\b|\bsami\b|osobně',
       'r58-10b':r'إذا (طلب|أراد|كتب) (العميل|الزبون)|من (يجوز|يحق|يمكنه)|pokud (zákazník|klient)\w* (požádá|chce|napíše)|kdo (smí|může)',
       'r58-10c':r'فقط إذا|فقط في حال|فقط عندما|pouze pokud|jen pokud|jen když|pouze tehdy,? když|jen tehdy,? když'}
if PROFILE=='r66':
    for _k,_v in EXTRA66.items(): EXTRA[_k]=EXTRA[_k]+'|'+_v
CHK=[(t,w,p+'|'+EXTRA[t]) if t in EXTRA else (t,w,p) for t,w,p in CHK]
for tag,what,pat in CHK:
    ids_=qcount(pat); print(f'questions that look like a {what}: {len(ids_)}')
    if len(ids_)<1 and tag=='r58-10c': print('WARN r58-10c: no question looks like an "only if" restriction test (author item (dd)). The QUESTION TEXT itself must literally contain "only if" (or "only when") or the language\'s equivalent: Chinese 只有 / 仅当 / 只在, Italian "solo se" / "soltanto se", Polish "tylko jeśli" / "tylko gdy", Japanese 場合に限り / 場合のみ, Portuguese "só se" / "somente se" / "apenas se", Vietnamese "chỉ khi" / "chỉ nếu" (r59 needed a retry because the question did not contain a phrase this heuristic detects). Ask the author to reword that one question; do not change the passage.')
    if len(ids_)<1 and tag=='r58-10c' and PROFILE=='r63': print('   (r63 wording: Korean …경우에만 / …에 한해서만, Indonesian "hanya jika" / "hanya bila", Swahili "ikiwa tu" / "pale tu")')
    if len(ids_)<1 and tag=='r58-10c' and PROFILE=='r66': print('   (r66 wording: Korean …경우에만 / …에 한해서만, Arabic "فقط إذا" / "فقط في حال", Czech "pouze pokud" / "jen když" / "pouze tehdy, když" — the QUESTION TEXT itself must contain one of these)')
    if len(ids_)<1 and tag=='r58-10c' and PROFILE=='r65': print('   (r65 wording: Japanese …の場合に限り / …場合のみ, Hungarian "csak akkor, ha" / "csak ha" / "kizárólag akkor, ha", Hebrew "רק אם" / "רק כאשר" / "אך ורק אם")')
    if len(ids_)<1 and tag=='r58-10c' and PROFILE=='r64': print('   (r64 wording: Chinese 只有…才 / 仅当 / 只在, Dutch "alleen als" / "alleen wanneer" / "uitsluitend indien", Greek "μόνο αν" / "μόνο εφόσον" / "μόνο όταν")')
    elif len(ids_)<1 and not (tag=='r58-10c' and PROFILE in ('r65','r66')): print(f'WARN {tag}: no question looks like a {what} (round 58 author requirement; heuristic, check the passage/question set)')
# r58 fix 10a (WARN): a third-party must-duty question must sit in an INSTRUCTION section (§1/§3/§4); r57's 4 matches were all §2
p9a=[c for c in CHK if c[0]=='r58-9a'][0][2]
ins=[q['id'] for q in Q if q.get('sec') in (1,3,4,'1','3','4') and re.search(p9a,q.get('q',''),re.I)]
print(f'third-party duty questions in instruction sections (§1/§3/§4): {len(ins)}')
if not ins: print('WARN r58-10a: no third-party "must leave/collect" duty question in an instruction section (author item (y); r57 had only §2 matches)')
# r58 fix 10 (WARN): either/or questions ("may … or must …?") -- the accept regexes must pass the bare chosen branch word AND a "<branch> — <gold rest>" answer (r57 §1.q11: "must — every booking confirmation ends with it" failed)
BR=r'(may|must|should|can|cannot|required|optional|recommended|allowed|forbidden|mandatory|yes|no|before|after|inclusive|exclusive)'
EO=r'\b(may|must|should|can|required|optional|recommended|allowed|mandatory|before|after)\b.{0,80}\bor\b.{0,40}\b(may|must|should|can|required|optional|recommended|allowed|mandatory|before|after|not)\b|还是|是否.{0,20}还是|\b(puede|debe|debería|obligatori\w*|opcional|recomendad\w*)\b.{0,80}\bo\b.{0,40}\b(puede|debe|debería|obligatori\w*|opcional|recomendad\w*|no)\b|(सकते|चाहिए|ज़रूरी|जरूरी|अनिवार्य|वैकल्पिक).{0,80}\bया\b|それとも|\b(peut|doit|devrait|obligatoire|facultati\w*|recommandé\w*)\b.{0,80}\bou\b.{0,40}\b(peut|doit|devrait|obligatoire|facultati\w*|recommandé\w*|pas|non)\b|(можно|нужно|должен|должна|должны|обязательно|необязательно|рекоменд\w*).{0,80}(?<!\w)или(?!\w)|\b(può|possono|deve|devono|dovrebbe|obbligatori\w*|facoltativ\w*|consigliat\w*)\b.{0,80}\bo\b.{0,40}\b(può|possono|deve|devono|dovrebbe|obbligatori\w*|facoltativ\w*|consigliat\w*|non)\b|\b(może|mogą|musi|muszą|powin\w*|obowiązkow\w*|opcjonaln\w*|zalecan\w*)\b.{0,80}\b(czy|lub)\b.{0,40}\b(może|mogą|musi|muszą|powin\w*|obowiązkow\w*|opcjonaln\w*|zalecan\w*|nie)\b|\b(pode|podem|deve|devem|deveria|obrigatóri\w*|opcional|facultativ\w*|recomendad\w*)\b.{0,80}\bou\b.{0,40}\b(pode|podem|deve|devem|deveria|obrigatóri\w*|opcional|facultativ\w*|recomendad\w*|não)\b|(có thể|được phép|phải|bắt buộc|\bnên\b|tùy chọn|không bắt buộc).{0,80}\b(hay|hoặc)\b|\b(boleh|dapat|bisa|harus|wajib|sebaiknya|opsional|tidak wajib)\b.{0,80}\batau\b|\b(anaweza|unaweza|inaruhusiwa|lazima|inapasa|ni hiari|si lazima)\b.{0,80}\bau\b|(해도 됩니까|할 수 있습니까|해야 합니까|필수|선택).{0,80}(아니면|또는)'
eo=[q for q in Q if re.search(EO,q.get('q',''),re.I)]
weo=[]
MOD=r'\b(may|must|should|can|cannot|has to|have to|needs? to|is required|is allowed|required|optional|recommended|allowed|mandatory)\b'
def accf(q):
    return lambda a: all(re.search(x,a,re.I) for x in q['accept']) and not any(re.search(x,a,re.I) for x in q.get('reject',[]))
for q in eo:
    acc=accf(q); tests=[]
    # English "A …, or B …?": if the gold names B's modal, a bare B and "B — <B clause>" must pass (r57 §1.q11: "must — every confirmation ends with it")
    m2=re.search(r'\bor\b\s*(.{0,160}?)\s*\??\s*$',q.get('q',''),re.I)
    if m2:
        c2=m2.group(1); w2=re.search(MOD,c2,re.I)
        if w2 and re.search(r'\b'+re.escape(w2.group(1))+r'\b',q['gold'],re.I):
            b=w2.group(1); rest=(c2[:w2.start()]+c2[w2.end():]).strip(' ,;:.—-')
            tests+=[b, f'{b} — {rest}', f'{b} — '+re.sub(r'\b(end|begin|start|include|contain)\b',lambda z:z.group(1)+'s',rest)]
    # any language: a gold that starts with a branch word must pass that bare word and "<word> — <rest of gold>"
    m=re.match(r'\W*'+BR+r'\b',q['gold'],re.I)
    if m:
        b=m.group(1); rest=q['gold'][m.end():].strip(' ,;:.—-') or b
        tests+=[b, f'{b} — {rest}', f'{b}, {rest}']
    try:
        if tests and not all(acc(t) for t in tests): weo.append(q['id'])
    except re.error: weo.append(q['id'])
print(f'either/or-style questions: {len(eo)} (with a branch-word gold: {sum(1 for q in eo if re.match(chr(92)+"W*"+BR+chr(92)+"b",q["gold"],re.I))})')
if weo: print('WARN r58-eo: either/or question whose accept regexes fail the bare branch word or a "<branch> — <gold>" answer (r57 §1.q11 artefact; ask the author to fix):',weo)
for q in sh:
    acc=lambda a: all(re.search(x,a,re.I) for x in q['accept']) and not any(re.search(x,a,re.I) for x in q.get('reject',[]))
    if not (acc('recommended, not required') and acc('only recommended') and not acc('required') and not acc('yes, it is required')): print('fix-7 should-question regexes wrong:',q['id']);bad=1
# r59 item (hh) (WARN): actor/role golds -- the accept regexes must name common English synonyms of the gold's role noun (r58 §4.q11: gold "the customer (themselves)",
# accept customer|they|themselves|ग्राहक; readers who wrote "the client" were scored wrong). Flags a question when its gold names a role noun of a group below (and the question asks who,
# or the gold starts with that noun) but the joined accept regexes contain at most ONE English noun of that group. Prints ids only.
ROLEG=[('customer','client','buyer','purchaser','shopper'),('guest','visitor'),('resident','tenant','occupant','inhabitant'),('member','subscriber'),('parent','guardian'),('courier','delivery'),('owner','holder')]
WHO=r'\bwho(m)?\b|誰|谁|だれ|どなた|\bqui\b|(?<!\w)(кто|кого|кому)(?!\w)|누구|\bwer\b|\bwen\b|\bkim\b|kimin|\bchi\b|kto|kogo|\bquem\b|(?<!\w)[Aa]i (có|được|phải|sẽ|là|nhận|chịu|cần|duyệt|phê)|cho ai\b|gửi ai\b|\bsiapa\b|\bnani\b|\bkwa nani\b'
if PROFILE=='r66': WHO+=r'|\bkdo\b|\bkomu\b|\bkoho\b|\bkým\b|من(?=\s)|(?<=\s)من(?=[\s؟?])|لمن'
if PROFILE=='r65': WHO+=r'|\bki\b|\bkik\b|\bkinek\b|\bkit\b|(?<![\u05d0-\u05ea])מי(?![\u05d0-\u05ea])|למי|ממי|על ידי מי'
if PROFILE=='r64': WHO+=r'|\bwie\b|\baan wie\b|ποιος|ποια|ποιο|ποιον|ποιοι|ποιους|ποιες'
# r62 fix (r61 §1.q10 false positive): an English "who" right after a noun/pronoun is a relative clause ("a customer who is 70 …", "anyone who …"), not a who-question;
# it is removed before the WHO test. "who" at the start of the question, after punctuation, or after a preposition/conjunction (to/for/and/or …) still counts.
RELWHO=r"(?i)\b(?!(?:to|for|from|by|with|and|or|but|of|about|on|in|at|than|exactly|asks?)\b)([a-z]+)\s+who\b"
def qwho(s): return re.sub(RELWHO,r'\1 ',s)
whh=[];nact=0
for q in Q:
    g=q['gold']; acc=' '.join(q.get('accept',[])).lower()
    for grp in ROLEG:
        alt='|'.join(grp)
        if re.search(r'\b('+alt+r')s?\b',g,re.I) and (re.search(WHO,qwho(q.get('q','')),re.I) or re.match(r'\W*(the |a |an |its |their |each |every )?('+alt+r')',g,re.I)):
            nact+=1
            if sum(1 for w in grp if w in acc)<=1: whh.append(f"{q['id']}({grp[0]})")
print(f'actor/role golds with a role-group noun: {nact}')
if whh: print('WARN r59-hh: actor/role gold whose accept regexes name only one English role noun of its group (add synonyms such as customer|client, guest|visitor, resident|tenant, plus they/themselves and the original-language word; r58 §4.q11 artefact):',whh)
# r53 fix 9 (WARN): the gold text itself (minus a parenthesised explanation) should pass its own accept regexes and no reject regex
g9=[]
for q in Q:
    g=re.sub(r'\s*\(.*?\)\s*',' ',q['gold']).strip() or q['gold']
    try:
        okg=all(re.search(x,g,re.I) or re.search(x,q['gold'],re.I) for x in q['accept']) and not any(re.search(x,g,re.I) for x in q.get('reject',[]))
    except re.error: continue
    if not okg: g9.append(q['id'])
if g9: print('WARN fix-9: gold text fails its own regexes (check, may be a scorer artefact risk):',g9)
# r53 fix 8 (WARN): job/role questions -> gold regex should be order-insensitive (lookaheads or two orders)
jobq=[q for q in Q if re.search(r"\b(job|position|role|title)\b|职位|职务|角色|负责人|身份|岗位|\b(puesto|cargo|función|rol|responsable|título)\b|पद|भूमिका|ज़िम्मेदार|जिम्मेदार|ओहदा|役職|担当|職務|肩書|\b(poste|fonction|rôle|titre|responsable)\b|должност|(?<!\w)роль|обязанност|кем работает|직업|직책|역할|직위|\b(Beruf|Stelle|Rolle|Position|Tätigkeit)\b|\b(görev|meslek|rol|unvan|pozisyon)\w*|ruolo|mansione|incarico|stanowisko|funkcja|zawód|\b(cargo|função|papel|responsável|profissão)\b|chức vụ|vai trò|chức danh|vị trí|phụ trách|nghề|\b(jabatan|peran|posisi|tugas|penanggung jawab)\b|\b(cheo|wadhifa|nafasi|jukumu|kazi yake|msimamizi)\b|\b(functie|rol|taak|verantwoordelijke|beroep)\b|θέση|ρόλο|ρόλος|αρμόδι|καθήκοντα|ιδιότητα|beosztás|szerep|szerepkör|feladatkör|munkakör|felelős|תפקיד|תפקידו|תפקידה|אחראי|אחראית|משרה",q.get('q',''),re.I)]
j8=[q['id'] for q in jobq if not any(('(?=' in x) or ('|' in x and len(x)>40) for x in q['accept'])]
print(f'job/role-style questions: {len(jobq)}' + (f'; WARN fix-8 possibly order-sensitive gold regex: {j8}' if j8 else ''))
print(f'should-style "recommended, not required" golds: {len(sh)}')
print(f'open-list "likely yes" golds: {len(ol)}')
print(f'golds containing "not stated": {ns} (bare "not stated" passes regexes in {nsok})')

# r60 author item (ii) (WARN, heuristic, ids only): at least one question must probe an EXCLUSIVE "only / reserved for" rule
# (r59 3.31 "est réservée aux" lost its exclusivity in the payload and was not question-tested). An "only if" CONDITION (item (dd)) does not count:
# English "only if/when/after/once" is removed before matching. Language words: Korean 만 / 에 한해(서) / 한정 / 오직; German nur / ausschließlich /
# vorbehalten / lediglich; Turkish yalnızca / sadece / -e özel / -e mahsus.
EXCL=r'\breserved (for|to)\b|\bexclusively\b|\bonly for\b|\b\w+ only\b(?!\s+(if|when|after|once|recommend|suggest))|에 한해|한정|오직|에게만|에만|에서만|만 가능|만 해당|\bnur für\b|\bnur\b(?!\s+(eine |ein )?(empfehl|vorschlag))|ausschließlich|vorbehalten|lediglich|yalnızca|sadece|\w+[ea] özel|\w+[ea] mahsus|riservat[oaie] (a|ai|alle|agli|alla|al)\b|\bsoltanto\b|\bsolamente\b|\bsolo (i|le|gli|per|ai|alle)\b|esclusivamente|zastrzeżon\w*|wyłącznie|\btylko (dla|osoby|klienci|członkowie)\b|\w+ tylko\b(?!\s+(jeśli|gdy))|仅限|只限|仅面向|只面向|专供|のみ|限定|専用|に限り|\bsomente\b|\bapenas\b|exclusivamente|reservad[oa]s? (a|para|aos|às)\b|exclusiv[oa]s? (para|de|a)\b|\bsó (para|os|as|o|a)\b|chỉ dành cho|dành riêng cho|\bchỉ (cho|có|những|các|người|khách)\b|duy nhất|\bhanya (untuk|bagi|berlaku|diberikan|pelanggan|anggota|tamu|warga)\b|khusus (untuk|bagi)|semata-mata|\bpekee\b|\bpeke yao\b|\bpeke yake\b|kwa ajili ya \w+ tu\b|\b\w+ tu\b(?! ikiwa)'
if PROFILE=='r66': EXCL+=r'|فقط ل|حصراً|حصري|مخصص فقط|مخصصة فقط|\bpouze\b(?!\s+(pokud|když|tehdy|pro případ))|\bjen\b(?!\s+(pokud|když|tehdy))|výhradně|vyhrazen\w* (pouze|jen)'
if PROFILE=='r65': EXCL+=r'|のみ|限定|専用|に限ります|に限る|\bkizárólag\b|\bcsak (a |az )?\w+ (részére|számára)\b|számára fenntartva|\bcsak\b(?!\s+(akkor|ha|abban|amikor|ajánlott|javasolt))|רק ל|מיועד רק|אך ורק|בלעדית|שמור ל|שמורה ל'
if PROFILE=='r64': EXCL+=r'|\balleen (voor|bestemd|toegankelijk|beschikbaar)\b|\buitsluitend\b|voorbehouden aan|\benkel voor\b|μόνο για|μόνο σε|αποκλειστικά|προορίζεται (μόνο|αποκλειστικά)|仅供|只供|只对|仅对'
ONLYIF=r'\bonly (if|when|after|once)\b|\bnur,? (wenn|falls)\b|(yalnızca|sadece) .{0,100}?(ise|ysa|se|sa)\b|경우에만|solo se|soltanto se|\btylko (jeśli|gdy)\b|只有|仅当|只在|場合に限り|場合のみ|ときのみ|時のみ|\bsó (se|quando)\b|somente (se|quando)|apenas (se|quando)|chỉ khi|chỉ nếu|hanya (jika|bila|apabila|kalau|ketika)|ikiwa tu|pale tu|iwapo tu|endapo tu'
if PROFILE=='r66': ONLYIF+=r'|فقط إذا|فقط في حال|فقط عندما|\b(pouze|jen) (pokud|když)\b|pouze tehdy,? když|jen tehdy,? když'
if PROFILE=='r65': ONLYIF+=r'|\b(csak|kizárólag) (akkor,? )?ha\b|csak abban az esetben|csak amikor|רק אם|רק כאשר|רק כש|אך ורק אם|רק במקרה ש|の場合に限り|場合に限って'
if PROFILE=='r64': ONLYIF+=r'|\b(alleen|uitsluitend|enkel|slechts) (als|wanneer|indien)\b|μόνο (αν|εάν|εφόσον|όταν)|μόνον (αν|εάν|εφόσον|όταν)'
excl=[]
for q in Q:
    qq=re.sub(ONLYIF,' ',q.get('q',''),flags=re.I)
    if re.search(EXCL,qq,re.I): excl.append(q['id'])
print(f'questions that look like an exclusive "only / reserved for" rule (author item (ii)): {len(excl)}' + (f' {excl}' if excl else ''))
if not excl: print('WARN r60-excl: no question looks like an exclusive "only / reserved for" rule (author item (ii): at least one question must probe an exclusive rule, e.g. "Is the free delivery reserved for …?" / "…仅限…吗？" / "… è riservato a …?" / "Czy … jest zastrzeżone dla …?" / "…のみですか" / "… é reservado a …?" / "… chỉ dành cho … phải không?"; an "only if" condition does not count)')

# r61 author item (jj) (WARN, heuristic, ids only): conditional-eligibility golds. If the text states only a CONDITION for eligibility ("anyone who X may apply",
# no exclusive word), a question about someone who does NOT meet X that asks whether they TOO may get it ("may a non-X also apply?") must not have gold "no"
# unless the text states the exclusion; otherwise the accept regexes must also pass "not stated" (r60 §2.q15 gold-side implicature: the original "자전거를 타는
# 사람이라면 … 누구나" has no only/만; MNC30 r2, x ×2 and terse ×2 were marked wrong). Flags a question that (1) contains an additive word (also / too / still,
# Chinese 也, Korean 도, Italian anche, Polish też / również / także), (2) contains a negation (not / non / nie / 不 / 않 …) and (3) has a gold starting with "no",
# while neither the gold text nor any accept regex mentions "not stated"-type wording. Tested on r55/r58/r59/r60 question sets: only r60 §2.q15 is flagged.
ADD61_=r'\b(also|too|still)\b|也|还(能|可以|可)|도(?=\s)|도(?=[?？])|anche|pure\b|też|również|także|\btambém\b|\bcũng\b|\bjuga\b|\bpia\b|も(でき|申し込|受け|利用|参加|もら|借り|使え|予約)'
ADD61=ADD61_+(r'|\book\b|\beveneens\b|επίσης|\bκαι (αυτ|εκείν|οι|η|ο)\w*' if PROFILE=='r64' else '')+(r'|\bis\b|\bszintén\b|\bugyancsak\b|גם|אף הוא|אף היא|אף הם' if PROFILE=='r65' else '')+(r'|أيضاً|أيضا|كذلك|\btaké\b|\btaky\b|rovněž' if PROFILE=='r66' else '')
NEG61=r"\b(non|nie|not|no longer|doesn.t|don.t|does not|do not|isn.t|is not|aren.t|are not|without|never|não|nem|sem|không|chưa|tidak|tanpa|bukan|belum|hana|si|bila)\b|不|没|未|않|아닌|없|ない|ません"
if PROFILE=='r66': NEG61+=r'|(?<!\w)(لا|لم|لن|ليس|ليست|غير|بدون|دون)(?!\w)|\b(ne|není|nejsou|nikdy|bez|nesmí|nemůže)\b|\w+ne\w*'
if PROFILE=='r65': NEG61+=r'|\b(nem|nincs|ne|soha|nélkül|sem)\b|(?<![\u05d0-\u05ea])(לא|אין|אינו|אינה|אינם|בלי|ללא|אף פעם)(?![\u05d0-\u05ea])'
if PROFILE=='r64': NEG61+=r'|\b(niet|geen|nooit|zonder)\b|δεν|μην|χωρίς|ποτέ'
jj=[]
for q in Q:
    s=q.get('q',''); g=q['gold'].strip().lower()
    if not re.match(r'\W*no\b',g): continue
    if not (re.search(ADD61,s) and re.search(NEG61,s)): continue
    allows_ns=('not stated' in g) or any(re.search(r'not\W*(stated|specified|said)|unspecified|does\W*n.t\W*(say|state)',x) for x in q.get('accept',[]))
    if not allows_ns: jj.append(q['id'])
print(f'conditional-eligibility "… also?" questions with gold "no" and no "not stated" alternative: {len(jj)}' + (f' {jj}' if jj else ''))
if jj: print('WARN r61-jj: conditional-eligibility question ("may a non-X also …?") with gold "no" and no "not stated" alternative (author item (jj): gold "no" only if the text states the exclusion; if the text only states a condition "anyone who X may …", accept "not stated" too — r60 §2.q15 artefact; check the passage for an exclusive word):',jj)

# r62 (WARN, heuristic, ids + failing test words only; round 61 NOTES fix 3): a MUST-vs-OPTIONAL question ("is X required/mandatory or optional?",
# "obbligatorio o facoltativo?", "obrigatório ou opcional?", "bắt buộc hay không bắt buộc?", "必須ですか、任意ですか") whose gold takes the REQUIRED branch
# (gold starts with required / mandatory / obligatory / compulsory / must / yes) must pass each of the answers "mandatory", "obligatory", "compulsory",
# "required" and the section's own word (MANDW) — r61 §3.q4: gold "required", accept "required|must|yes|always|obbligatori": a reader answering
# "mandatory" was scored wrong (even the original's reader). Tested on r61 data (CA_PROFILE=r61): flags exactly §3.q4.
MANDQ=r'\b(required|mandatory|obligatory|compulsory|optional)\b|obbligatori|facoltativ|obowiązkow|opcjonaln|obrigatóri|facultativ|opcional|bắt buộc|tùy chọn|必須|任意|義務|必须|可选|选填|必填|필수|선택 사항|선택사항|의무|\bwajib\b|opsional|tidak wajib|\blazima\b|\bhiari\b|si lazima'
if PROFILE=='r66': MANDQ+=r'|يجب|إلزامي|ضروري|اختياري|povinn\w*|musí|nutn\w*|nepovinn\w*|voliteln\w*'
if PROFILE=='r65': MANDQ+=r'|kötelező|nem kötelező|választható|opcionális|חובה|לא חובה|רשות|אופציונלי'
REQG=r'\W*(required|mandatory|obligatory|compulsory|must|yes)\b'
wm=[];nm=0
for q in Q:
    if not re.search(MANDQ,q.get('q',''),re.I) or not re.match(REQG,q['gold'],re.I): continue
    if 'recommend' in q['gold'].lower(): continue
    nm+=1; acc=accf(q); fails=[]
    for a in ['mandatory','obligatory','compulsory','required',MANDW.get(str(q.get('sec')),'')]:
        if not a: continue
        try:
            if not acc(a): fails.append(a)
        except re.error: fails.append(a)
    if fails: wm.append(f"{q['id']}(fails: {'/'.join(fails)})")
print(f'must-vs-optional questions with a required-branch gold: {nm}')
if wm: print('WARN r62-mand: required-branch gold whose accept regexes fail a synonym (accept mandatory|obligatory|compulsory|required and the original-language word, e.g. 必須 / obrigatório / bắt buộc; r61 §3.q4 artefact):',wm)

# r63 (WARN, heuristic, ids only; round 62 NOTES fix 4; profile r63 only): a "who"-question in §2 (the everyday notice, addressed to its reader)
# whose gold says "not stated" — r62 §2.q15 (who may extend the stall time; gold "not stated") was missed by every reader incl. the original's,
# because a notice addressed to stallholders makes "the stallholder" a defensible actor. Author item (ll) keeps "who … not stated" questions
# for genuinely actorless rules in INSTRUCTION sections (§1/§3/§4) only.
if PROFILE in ('r63','r64','r65','r66','r67'):
    wn=[q['id'] for q in Q if str(q.get('sec'))=='2' and 'not stated' in q['gold'].lower() and re.search(WHO,qwho(q.get('q','')),re.I)]
    wi=[q['id'] for q in Q if str(q.get('sec')) in '134' and 'not stated' in q['gold'].lower() and re.search(WHO,qwho(q.get('q','')),re.I)]
    print(f'who-questions with a "not stated" gold: §2 {len(wn)}, instruction sections {len(wi)}')
    if wn: print('WARN r63-who-notice: §2 (everyday notice) "who"-question with gold "not stated" (author fix 4: a notice addresses its reader, so readers name that reader; keep "who … not stated" for actorless rules in instruction sections; rephrase or move):',wn)
    if len(wi)<2: print('WARN r63-ll: fewer than 2 "who"-questions with a "not stated" gold in instruction sections (author item (ll) asks for at least two, on genuinely actorless permissions)')

# r65 (WARN, heuristic, ids/counts only; round 64 NOTES fix list): the new author items (vv) obligation must-vs-description, (xx) need-not / not-required
# (gold must not read as a ban) and (yy) anyone / whoever eligibility. Question text is never printed.
if PROFILE in ('r65','r66','r67'):
    VV=r'\b(must|required|have to|has to|obliged|obligatory|mandatory)\b.{0,80}\b(or|merely|just|only|automatically|usually|optional)\b|\b(required|obligation|obligatory)\b|しなければ|必須|義務|\bkell\b|köteles|kötelező|חייב|חובה|יש ל'
    vv=[q['id'] for q in Q if re.search(VV,q.get('q',''),re.I) and re.match(r'\W*(yes|must|required|mandatory|obligatory)\b',q['gold'],re.I)]
    XX=r'\b(need not|needn.t|not required|not need|does not have to|do not have to|doesn.t have to|optional|forbidden|prohibited|allowed to (include|leave|omit|skip|bring))\b|必要はありません|不要|任意|nem kell|nem kötelező|nem szükséges|אין צורך|לא חייב|לא נדרש|אין חובה'
    xx=[q['id'] for q in Q if re.search(XX,q.get('q',''),re.I) and not re.match(r'\W*(no|forbidden|prohibited|must not)\b',q['gold'],re.I)]
    YY=r'\b(anyone|anybody|whoever|everyone who|any person)\b|誰でも|どなたでも|bárki|mindenki, aki|כל מי ש|כל אחד ש|أي شخص|כל من|\bkdokoli\b|\bkaždý, kdo\b'
    yy=[q['id'] for q in Q if re.search(YY,q.get('q','')+' '+q['gold'],re.I)]
    print(f'r65 items: obligation must-questions (vv) {len(vv)}, need-not questions with a non-ban gold (xx) {len(xx)}, anyone/whoever questions (yy) {len(yy)}')
    if not vv: print('WARN r65-vv: no question looks like an obligation must-vs-description test with a required / must gold (author item (vv))')
    if not xx: print('WARN r65-xx: no question looks like a need-not / not-required test whose gold is not a ban (author item (xx))')
    if not yy: print('WARN r65-yy: no question or gold mentions anyone / whoever eligibility (author item (yy))')

# r66 (WARN, heuristic, ids/counts only; round 65 NOTES fix list 2): author items (ac) third-party condition + assistant "you may",
# (ae) verbless contact label in §2, (af) "already" in an emergency / status reply. Question text is never printed.
if PROFILE=='r66':
    AC=r'\bwho (may|can|is allowed to|is permitted to)\b|\bkdo (smí|může)\b|من (يجوز|يحق|يمكنه)'
    ac=[q['id'] for q in Q if re.search(AC,q.get('q',''),re.I) and re.search(r'\b(you|assistant|yourself)\b',q['gold'],re.I)]
    lab=re.findall(r'(문의처?|연락처|문의)\s*[:：]',S.get('2',''))
    al=len(re.findall(r'\balready\b|이미|بالفعل|سبق|\buž\b|\bjiž\b',t,re.I)); alg=[q['id'] for q in Q if re.search(r'\balready\b|이미|بالفعل|\buž\b|\bjiž\b',q['gold']+' '+q.get('q',''),re.I)]
    print(f'r66 items: who-may questions with an assistant/you gold (ac) {len(ac)} {ac}; verbless contact labels in §2 (ae) {len(lab)}; "already" in originals (af) {al}, in question/gold {len(alg)} {alg}')
    if not ac: print('WARN r66-ac: no "who may …" question with the assistant / you as gold (author item (ac): third-party condition followed by an assistant permission)')
    if not lab: print('WARN r66-ae: no verbless contact label (문의: / 문의처: / 연락처:) found in §2 (author item (ae))')
    if not al: print('WARN r66-af: no "already" (이미 / بالفعل / už / již) found in originals.txt (author item (af): emergency reply sentence with "already")')


# r67 language checks (en/zh/fi/uk) and Fix 1 scorer/author hygiene dry-run
if PROFILE=='r67':
    han2 = len(re.findall(r'[\u4e00-\u9fff]', S.get('2','')))
    kana2 = len(re.findall(r'[\u3040-\u30ff]', S.get('2','')))
    hangul2 = len(re.findall(r'[\uac00-\ud7af]', S.get('2','')))
    print(f'r67 §2 zh: {han2} Han, {kana2} kana, {hangul2} Hangul')
    if han2 < 250 or kana2 > 0 or hangul2 > 0:
        print('FAIL r67-zh: §2 must be Simplified Chinese (>=250 Han, 0 kana/Hangul)'); bad=1
    fi_diac = len(re.findall(r'[äöÄÖ]', S.get('3','')))
    fi_words = len(re.findall(r'\b(ja|tai|ei|on|jos|kun|voi|pitää|täytyy|vain|sekä|mutta|että|hän|he|sinä|asiakas|viesti)\b', S.get('3',''), re.I))
    print(f'r67 §3 fi: {fi_diac} ä/ö, {fi_words} common Finnish words')
    if fi_diac < 15 or fi_words < 20:
        print('FAIL r67-fi: §3 must be Finnish (>=15 ä/ö, >=20 common Finnish words)'); bad=1
    uk_cyr = len(re.findall(r'[\u0400-\u04ff]', S.get('4','')))
    uk_spec = len(re.findall(r'[іїєґІЇЄҐ]', S.get('4','')))
    print(f'r67 §4 uk: {uk_cyr} Cyrillic, {uk_spec} Ukrainian-specific (і/ї/є/ґ)')
    if uk_cyr < 300 or uk_spec < 15:
        print('FAIL r67-uk: §4 must be Ukrainian (>=300 Cyrillic, >=15 і/ї/є/ґ)'); bad=1
    zh_lab = re.findall(r'(联系方式|联系|咨询|联络方式|联络)\s*[:：]', S.get('2',''))
    print(f'r67 §2 verbless contact labels: {len(zh_lab)}')
    if not zh_lab:
        print('WARN r67-ae: no verbless contact label (联系方式：/咨询：) found in §2')
    STOP_W = {'the','and','for','with','that','this','from','are','was','were','can','may','not','you','your','who','what','when','where','which','how','does','did','has','have','had','will','would','should','must','into','onto','about','under','over','more','less','than','only','also','any','all','one','two','per','yes','but','its','their','they','them','she','her','his','him','our','out','off','use','used','say','said','ask','asked','tell','told','give','given','make','made','get','got','let','put','set','see','try','own','same','such','each','both','very','just','still','even','back','here','there','then','now','new','old','way','day','days','time','times','after','before','while','until','since','between','within','without','through','during','against','among','other','another','first','second','third','last','next','need','needs','needed','want','wants','wanted','know','knows','known','allow','allowed','permit','permitted','require','required'}
    hyg_qword, hyg_who, hyg_contrast = [], [], []
    for q in Q:
        qid = q['id']; qtxt = q.get('q',''); gold = q.get('gold',''); acc_list = q.get('accept', []); rej_list = q.get('reject', [])
        qwords = [w for w in re.findall(r'[A-Za-z]{4,}', qtxt) if w.lower() not in STOP_W]
        if qwords and rej_list:
            for rpat in rej_list:
                try:
                    if not re.search(rpat, gold, re.I):
                        if any(re.search(rpat, f'{gold} — no {w} given', re.I) for w in qwords):
                            hyg_qword.append(f'{qid}(qword)'); break
                except re.error: pass
        if re.search(r'^\s*who\b|\bwho\s+(should|must|may|can|handles|receives|approves|gets|takes)', qtxt, re.I):
            names = re.findall(r'\b[A-Z][a-zäöüßéèêëáàâíìîóòôúùûčďěňřšťž]+(?:\s+[A-Z][a-zäöüßéèêëáàâíìîóòôúùûčďěňřšťž]+)+\b', gold)
            if names and acc_list:
                try:
                    if not any(re.search(ap, names[0], re.I) for ap in acc_list):
                        hyg_who.append(f'{qid}(bare-name)')
                except re.error: pass
        if rej_list:
            for rpat in rej_list:
                lits = [t for t in re.findall(r'[A-Za-z][A-Za-z-]{3,}', rpat) if t.lower() not in STOP_W]
                if lits:
                    try:
                        if not re.search(rpat, gold, re.I) and re.search(rpat, f'{gold} (not {lits[0]})', re.I) and '(?<!' not in rpat:
                            hyg_contrast.append(f'{qid}(contrast)'); break
                    except re.error: pass
    print(f'r67 hygiene dry-run: qword-reject={len(hyg_qword)} {hyg_qword}, who-bare-name={len(hyg_who)} {hyg_who}, contrast-reject={len(hyg_contrast)} {hyg_contrast}')
    if hyg_qword:
        print('FAIL r67-hygiene-qword: reject regex matches a word from the question itself:', hyg_qword); bad=1
    if hyg_who:
        print('FAIL r67-hygiene-who: who-question accept regex fails on bare person name from gold:', hyg_who); bad=1
    if hyg_contrast:
        print('WARN r67-hygiene-contrast: reject regex has no negative lookbehind and fires on (not X) contrast clause:', hyg_contrast)

sys.exit(bad)
