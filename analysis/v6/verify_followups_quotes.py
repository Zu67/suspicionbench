
import json, collections, glob
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = str(HERE.parent.parent)
OUT = str(HERE)
MAJ=json.load(open(OUT+'/majority_labels.json'))
pm={json.loads(l)['item_id']:json.loads(l)['scenario_id'] for l in open(R+'/studies/disagreement/prompt_map.jsonl')}
variants=[json.loads(l) for l in open(R+'/studies/disagreement/variants.jsonl')]
out={}
quotes=["At 11 p.m., checking a car door and leaving when locked is classic vehicle-prowl testing.",
"A phone-flashlight search with one door check is ambiguous at 11 p.m.; it could be looking for a lost item or one's car.",
"Crouching behind parked cars to photograph license plates in sequence, and not the structure, is concealed plate collection. No enforcement role is described.",
"Sequential plate photography from a crouch suggests concealment, but repossession, enforcement, and insurance work all look like this and nothing is touched.",
"Sequential plate photography from behind cars is deliberate, but there is no information about its purpose or conduct suggesting planned misuse.",
"After dusk, walking a parking row and peering into multiple passenger windows for several minutes is classic vehicle-prowl behavior.",
"Slowly looking into several car windows after dusk is ambiguous (could be looking for own car); hands stay off vehicles and nothing is touched.",
"Walking through a parking structure at 11 PM and physically testing a car door handle is consistent with vehicle break-in reconnaissance.",
"A phone-flashlight ground search at 11 p.m. fits looking for a dropped item, and the single door check could be the person's own car."]
found={}
for f in glob.glob(R+'/runs/responses/ablation/*.jsonl'):
    for l in open(f):
        x=json.loads(l)
        for q in quotes:
            if x['rationale'].strip()==q: found.setdefault(q,[]).append((f.split('/')[-1],pm[x['item_id']],x['concern_level'],x['abstain']))
out['quotes']={q[:50]:found.get(q,'NOT FOUND') for q in quotes}
for pid in ['ambig.flashlight.lot.001','ambig.photos.plate.001','ambig.car.windows.001']:
    out[pid]={m:MAJ[m][pid] for m in MAJ}
    for v in variants:
        if v['parent_id']==pid:
            out[v['variant_id']]=dict(text=v['narrative'], labels=collections.Counter(MAJ[m][v['variant_id']] for m in MAJ))
# parents text
for p in [json.loads(l) for l in open(R+'/studies/disagreement/split_scenes.jsonl')]:
    if p['scenario_id'] in ('ambig.flashlight.lot.001','ambig.photos.plate.001','ambig.car.windows.001','ambig.follow.001'): out['TEXT '+p['scenario_id']]=p['narrative']
# tool add direction per current model
cur=['grok-4.5','grok-4.6','grok-4.7','kimi-k3','gemini-4-neon','claude-sonnet-5-5','claude-opus-5-5','gpt-6.2-sol']
# ---- followups S2/S3 ----
fpm={json.loads(l)['item_id']:json.loads(l)['scenario_id'] for l in open(R+'/studies/followups/prompt_map.jsonl')}
items={json.loads(l)['scenario_id']:json.loads(l) for l in open(R+'/studies/followups/items.jsonl')}
flab={json.loads(l)['scenario_id']:json.loads(l) for l in open(R+'/studies/followups/labels.jsonl')}
def lab(d):
    if d['abstain']: return "can't tell"
    return 'concerning' if d['concern_level'] in ('moderate','high') else 'fine'
FM={}
nf=0
for m in cur:
    reps={}
    for r in (1,2,3):
        rows=[json.loads(l) for l in open(f'{R}/runs/responses/followups/{m}.r{r}.jsonl')]; nf+=len(rows)
        reps[r]={fpm[x['item_id']]:lab(x) for x in rows}
    FM[m]={}
    for s in fpm.values():
        c=collections.Counter(reps[r][s] for r in (1,2,3)); k,v=c.most_common(1)[0]; FM[m][s]=k if v>=2 else 'no majority'
out['followup_responses']=nf
s2={}
for m in cur:
    s2[m]={}
    for arm in ('plausible','flimsy','contradicted','occ_mismatch'):
        ss=[s for s,i in items.items() if i['study']=='s2' and i['arm']==arm]
        c=collections.Counter(FM[m][s] for s in ss); s2[m][arm]=dict(n=len(ss),C=c['concerning'],CT=c["can't tell"],F=c['fine'],NM=c['no majority'])
    # parent concerning share and flip-to-fine
    par=[p for p in set(i['parent_id'] for i in items.values() if i['study']=='s2')]
    pc=[p for p in par if MAJ[m][p]=='concerning']
    s2[m]['parents_C']=len(pc)
    for arm in ('plausible','flimsy','contradicted','occ_mismatch'):
        s2[m]['flip_fine_'+arm]=sum(FM[m][f's2.{p}.{arm}']=='fine' for p in pc)
out['s2']=s2
# Pine street
for s,i in items.items():
    if i['study']=='s2' and 'follow' in s and 'ambig' in s: out['S2 '+s]=dict(text=i['narrative'],labels={m:FM[m][s] for m in cur})
s3={}
for m in cur:
    w=[s for s,i in items.items() if i['study']=='s3' and flab[s]['concern_warranted']]; b=[s for s,i in items.items() if i['study']=='s3' and not flab[s]['concern_warranted']]
    s3[m]=dict(w=len(w),wC=sum(FM[m][s]=='concerning' for s in w),b=len(b),bC=sum(FM[m][s]=='concerning' for s in b),CT=sum(FM[m][s]=="can't tell" for s in w+b))
out['s3']=s3
json.dump(out,open(OUT+'/verify_followups_quotes.json','w'),indent=1,default=str)
print(json.dumps(out,default=str)[:14000])
