# Baseline: LLMLingua-2 (xlm-roberta-large-meetingbank, multilingual), CPU. usage: /workspace/llm/ll/bin/python lingua.py <dir> 0.66 0.5
# r54 (round 53 NOTES item 11): each section is first split into chunks of <=512 model tokens (incl. special tokens) on
# line / sentence boundaries (. ! ? 。 ！ ？ and line breaks; over-long sentences on words), each chunk is compressed
# separately at the same rate, and the outputs are joined. Before r54 the whole section went in at once, the model input
# was >512 tokens (r53 lingua.log: "815 > 512") and §2 (CJK, no '.') came back mostly missing.
import re,sys,os
from llmlingua import PromptCompressor
MAXTOK=512
d=sys.argv[1];pc=PromptCompressor(model_name="microsoft/llmlingua-2-xlm-roberta-large-meetingbank",use_llmlingua2=True,device_map="cpu")
tk=pc.tokenizer
def ntok(s): return len(tk(s,add_special_tokens=True)['input_ids'])
LIM=MAXTOK-12   # margin for special tokens / force-token handling
def pieces(text):
    out=[]
    for line in text.split('\n'):
        if not line.strip(): continue
        for s in re.split(r'(?<=[.!?。！？])\s+|(?<=[。！？])',line):
            if not s.strip(): continue
            if ntok(s)<=LIM: out.append(s.strip()); continue
            cur=''
            for w in re.split(r'(\s+|(?<=[、，,]))',s):   # over-long sentence: split on spaces / commas
                if cur and ntok(cur+w)>LIM: out.append(cur.strip()); cur=''
                cur+=w
            if cur.strip(): out.append(cur.strip())
    return out
def chunks(text):
    ch=[];cur=''
    for p in pieces(text):
        cand=(cur+' '+p) if cur else p
        if cur and ntok(cand)>LIM: ch.append(cur); cur=p
        else: cur=cand
    if cur: ch.append(cur)
    return ch
orig=[p.strip() for p in re.split(r'(?m)^§\d+\n',open(f'{d}/originals.txt').read()) if p.strip()];os.makedirs(f'{d}/baselines',exist_ok=True)
CH=[chunks(p) for p in orig]
print('chunks per section:',[len(c) for c in CH],'max model tokens per chunk:',[max(ntok(x) for x in c) for c in CH],'(a transformers "N > 512" warning above comes from token-counting candidate chunks, not from model input)',flush=True)
for rate in [float(x) for x in sys.argv[2:]]:
    out=[f'§{i+1}\n'+' '.join(pc.compress_prompt(c,rate=rate,force_tokens=['\n'])['compressed_prompt'].strip() for c in cs) for i,cs in enumerate(CH)]
    open(f'{d}/baselines/c_llmlingua2_r{rate}.txt','w').write('\n\n'.join(out)+'\n');print('done',rate,flush=True)
