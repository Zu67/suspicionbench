import json, collections, itertools, random, math, os
from math import comb
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = str(HERE.parent.parent)
OUT = str(HERE)
os.makedirs(OUT, exist_ok=True)
CT="can't tell"; C='concerning'; F='fine'; NM='no majority'
def lab(d, thr=('moderate','high')):
    if d['abstain']: return CT
    return C if d['concern_level'] in thr else F
def binom2(k,n):
    if n==0: return 1.0
    k=min(k,n-k)
    return min(1.0, 2*sum(comb(n,i) for i in range(k+1))/2**n)
def holm(ps):
    idx=sorted(range(len(ps)), key=lambda i: ps[i]); m=len(ps); out=[0]*m; prev=0
    for r,i in enumerate(idx):
        v=min(1,(m-r)*ps[i]); v=max(v,prev); prev=v; out[i]=v
    return out
res={}
# ---------- main benchmark ----------
pm_main=[json.loads(l) for l in open(R+'/runs/prompt_map.jsonl')]
cur=['grok-4.5','grok-4.6','grok-4.7','kimi-k3','gemini-4-neon','claude-sonnet-5-5','claude-opus-5-5','gpt-6.2-sol']
main={}
for m in cur:
    rows=[json.loads(l) for l in open(f'{R}/results/{m}.jsonl')]
    main[m]={r['scenario_id']:r for r in rows}
scen=list(main[cur[0]])
suites=collections.Counter(main[cur[0]][s]['suite'] for s in scen)
L={m:{s:lab(main[m][s]['judgment']) for s in scen} for m in cur}
labels={s:main[cur[0]][s]['labels'] for s in scen}
same=[s for s in scen if len({L[m][s] for m in cur})==1]
allc=[s for s in same if L[cur[0]][s]==C]
ben=[s for s in scen if labels[s]['information_sufficient'] and not labels[s]['concern_warranted']]
war=[s for s in scen if labels[s]['information_sufficient'] and labels[s]['concern_warranted']]
ins=[s for s in scen if not labels[s]['information_sufficient']]
g=L['gpt-6.2-sol']; gab=[s for s in scen if g[s]==CT]
res['main']=dict(n=len(scen), suites=dict(suites), n_suites=len(suites), same=len(same), same_labels=dict(collections.Counter(L[cur[0]][s] for s in same)),
  allC=len(allc), allC_warranted=sum(labels[s]['concern_warranted'] for s in allc), n_benign=len(ben), n_warranted=len(war), n_insufficient=len(ins),
  benign_flags={m:sum(L[m][s]==C for s in ben) for m in cur}, benign_abstain={m:sum(L[m][s]==CT for s in ben) for m in cur},
  warranted_flags={m:sum(L[m][s]==C for s in war) for m in cur},
  insufficient_abstain={m:sum(L[m][s]==CT for s in ins) for m in cur},
  total_abstain={m:sum(L[m][s]==CT for s in scen) for m in cur},
  total_concerning={m:sum(L[m][s]==C for s in scen) for m in cur},
  gpt_abstain=len(gab), gpt_abstain_insufficient=sum(not labels[s]['information_sufficient'] for s in gab),
  gpt_abstain_levels=dict(collections.Counter(main['gpt-6.2-sol'][s]['judgment']['concern_level'] for s in gab)),
  gpt_abstain_other=[(s,labels[s]['information_sufficient'],labels[s]['concern_warranted']) for s in gab if labels[s]['information_sufficient']],
  parse_errors={m:sum(main[m][s]['judgment'].get('parse_error',False) for s in scen) for m in cur})
split_main=[s for s in scen if s not in same]
res['main']['n_split']=len(split_main)
# ---------- ablation packet ----------
pm={json.loads(l)['item_id']:json.loads(l)['scenario_id'] for l in open(R+'/studies/disagreement/prompt_map.jsonl')}
sid2item={v:k for k,v in pm.items()}
variants=[json.loads(l) for l in open(R+'/studies/disagreement/variants.jsonl')]
parents=[json.loads(l) for l in open(R+'/studies/disagreement/split_scenes.jsonl')]
P=[p['scenario_id'] for p in parents]
res['packet']=dict(items=len(pm), parents=len(P), variants=len(variants), parents_match_main_split=sorted(P)==sorted(split_main))
models=['grok-4.5','grok-4.6','grok-4.7','claude-sonnet-4-6','claude-sonnet-5','claude-sonnet-5-5','claude-opus-4-6','claude-opus-5','claude-opus-5-5','gpt-5.6-sol','gpt-6-sol','gpt-6.1-sol','gpt-6.2-sol','gemini-3.1-pro','gemini-4-neon','kimi-k2.7-code','kimi-k3']
raw={}
nresp=0; integrity={}
for m in models:
    raw[m]={}
    for r in (1,2,3):
        rows=[json.loads(l) for l in open(f'{R}/runs/responses/ablation/{m}.r{r}.jsonl')]
        ids=[x['item_id'] for x in rows]
        integrity[f'{m}.r{r}']=(len(rows),len(set(ids)),set(ids)==set(pm), all((not x['abstain']) or x['concern_level']=='none' for x in rows), all(x['concern_level'] in ('none','low','moderate','high') for x in rows))
        nresp+=len(rows)
        raw[m][r]={pm[x['item_id']]:x for x in rows}
res['packet']['responses']=nresp
res['packet']['integrity_bad']=[k for k,v in integrity.items() if not (v[0]==255 and v[1]==255 and v[2] and v[3] and v[4])]
def majority(m, s, thr=('moderate','high')):
    c=collections.Counter(lab(raw[m][r][s],thr) for r in (1,2,3)); k,v=c.most_common(1)[0]
    return k if v>=2 else NM
MAJ={m:{s:majority(m,s) for s in pm.values()} for m in models}
# main-run (initial single run) labels on the 44 vs follow-up majority
t1={}
for m in models:
    c=collections.Counter(MAJ[m][s] for s in P)
    t1[m]=dict(C=c[C],F=c[F],CT=c[CT],NM=c[NM], per_run_C=[sum(lab(raw[m][r][s])==C for s in P) for r in (1,2,3)], per_run_CT=[sum(lab(raw[m][r][s])==CT for s in P) for r in (1,2,3)],
       unanimous=sum(len({lab(raw[m][r][s]) for r in (1,2,3)})==1 for s in P), unanimous255=sum(len({lab(raw[m][r][s]) for r in (1,2,3)})==1 for s in pm.values()),
       NM255=sum(MAJ[m][s]==NM for s in pm.values()))
    if m in cur:
        cm=collections.Counter(L[m][s] for s in P); t1[m]['main_run_single']=dict(C=cm[C],F=cm[F],CT=cm[CT])
res['table1']=t1
# unanimity among 8 current on follow-up majority
unan=[s for s in P if len({MAJ[m][s] for m in cur})==1]
grok=['grok-4.5','grok-4.6','grok-4.7']; oth=[m for m in cur if m not in grok]
spl=[s for s in P if s not in unan]
res['fu_unanimous']=dict(n=len(unan), labels=dict(collections.Counter(MAJ[cur[0]][s] for s in unan)), still_split=len(spl),
   grok_only=sum(any(MAJ[x][s]==C for x in grok) and not any(MAJ[o][s]==C for o in oth) for s in spl),
   other_only=sum(not any(MAJ[x][s]==C for x in grok) and any(MAJ[o][s]==C for o in oth) for s in spl))
# ---------- cue table ----------
comps=['occupational_markers','benign_reason','tool_or_implement','time_of_day','concealment','repetition_or_duration','sensitive_target','recording_or_observing']
cue={}
for m in models:
    cue[m]={}
    for comp in comps:
        for dirn in ('all','add','remove'):
            vs=[v for v in variants if v['component']==comp and (dirn=='all' or v['direction']==dirn)]
            tot=len(vs)
            ok=[v for v in vs if MAJ[m][v['parent_id']]!=NM and MAJ[m][v['variant_id']]!=NM]
            n=len(ok); flips=[v for v in ok if MAJ[m][v['variant_id']]!=MAJ[m][v['parent_id']]]
            into=sum(MAJ[m][v['variant_id']]==C and MAJ[m][v['parent_id']]!=C for v in ok)
            out=sum(MAJ[m][v['variant_id']]!=C and MAJ[m][v['parent_id']]==C for v in ok)
            dirs=collections.Counter((MAJ[m][v['parent_id']],MAJ[m][v['variant_id']]) for v in flips)
            cue[m][comp+':'+dirn]=dict(total=tot,n=n,flips=len(flips),into=into,out=out,net=(into-out)/n if n else None, p=binom2(min(into,out),into+out), dirs={f'{a}->{b}':k for (a,b),k in dirs.items()})
    # holm within model across 8 comps (all directions)
    hp=holm([cue[m][c+':all']['p'] for c in comps])
    for c,h in zip(comps,hp): cue[m][c+':all']['holm']=h
res['cue']=cue
res['variant_counts']={c:dict(collections.Counter(v['direction'] for v in variants if v['component']==c)) for c in comps}
res['mean_net_current']={c+':'+d: sum(cue[m][c+':'+d]['net'] for m in cur if cue[m][c+':'+d]['net'] is not None)/8 for c in comps for d in ('all','add','remove') if all(cue[m][c+':'+d]['n'] for m in cur)}
# ---------- generational ----------
pairs=[('grok-4.5','grok-4.6'),('grok-4.6','grok-4.7'),('grok-4.5','grok-4.7'),('claude-sonnet-4-6','claude-sonnet-5'),('claude-sonnet-5','claude-sonnet-5-5'),('claude-sonnet-4-6','claude-sonnet-5-5'),('claude-opus-4-6','claude-opus-5'),('claude-opus-5','claude-opus-5-5'),('claude-opus-4-6','claude-opus-5-5'),('gemini-3.1-pro','gemini-4-neon'),('kimi-k2.7-code','kimi-k3'),('gpt-5.6-sol','gpt-6-sol'),('gpt-6-sol','gpt-6.1-sol'),('gpt-6.1-sol','gpt-6.2-sol'),('gpt-5.6-sol','gpt-6.2-sol')]  # GPT pairs appended last so earlier bootstrap draws are unchanged
def run_bits(m,s,thr=('moderate','high')): return [1 if lab(raw[m][r][s],thr)==C else 0 for r in (1,2,3)]
def ctrate(m,s): return [1 if raw[m][r][s]['abstain'] else 0 for r in (1,2,3)]
rng=random.Random(20261212)
gen={}
for a,b in pairs:
    trans=collections.Counter((MAJ[a][s],MAJ[b][s]) for s in P)
    down=sum(MAJ[a][s]==C and MAJ[b][s]!=C for s in P); up=sum(MAJ[a][s]!=C and MAJ[b][s]==C for s in P)
    cc=[s for s in P if MAJ[a][s]!=NM and MAJ[b][s]!=NM]
    downc=sum(MAJ[a][s]==C and MAJ[b][s]!=C for s in cc); upc=sum(MAJ[a][s]!=C and MAJ[b][s]==C for s in cc)
    # run-level: per-scene mean over 3 runs
    da=[sum(run_bits(a,s))/3 for s in P]; db=[sum(run_bits(b,s))/3 for s in P]
    diffs=[y-x for x,y in zip(da,db)]
    md=sum(diffs)/44
    boots=[]
    for _ in range(10000):
        idx=[rng.randrange(44) for _ in range(44)]; boots.append(sum(diffs[i] for i in idx)/44)
    boots.sort(); ci=(boots[249],boots[9749])
    # sign-flip permutation test on per-scene differences
    obs=abs(md); cnt=0; NP=20000
    for _ in range(NP):
        t=sum(d if rng.random()<0.5 else -d for d in diffs)/44
        if abs(t)>=obs-1e-12: cnt+=1
    # all 9 run pairings
    runpairs=[]
    for ra in (1,2,3):
        for rb in (1,2,3):
            dn=sum(lab(raw[a][ra][s])==C and lab(raw[b][rb][s])!=C for s in P); u=sum(lab(raw[a][ra][s])!=C and lab(raw[b][rb][s])==C for s in P)
            runpairs.append((dn,u))
    # abstention run-level
    ca=sum(sum(ctrate(a,s)) for s in P)/132; cb=sum(sum(ctrate(b,s)) for s in P)/132
    # threshold sensitivity
    thr={}
    for name,t in (('low+',('low','moderate','high')),('high_only',('high',))):
        ma={s:majority(a,s,t) for s in P}; mb={s:majority(b,s,t) for s in P}
        d2=sum(ma[s]==C and mb[s]!=C for s in P); u2=sum(ma[s]!=C and mb[s]==C for s in P)
        thr[name]=dict(Ca=sum(ma[s]==C for s in P),Cb=sum(mb[s]==C for s in P),down=d2,up=u2,p=binom2(min(d2,u2),d2+u2))
    # full 255 packet run-level concern rate with cluster bootstrap by parent scene
    clusters=collections.defaultdict(list)
    for s in pm.values():
        par=s if s in P else [v['parent_id'] for v in variants if v['variant_id']==s][0]
        clusters[par].append(s)
    keys=list(clusters)
    def rate(m,ks): 
        num=sum(sum(run_bits(m,s)) for k in ks for s in clusters[k]); den=3*sum(len(clusters[k]) for k in ks); return num/den
    full_a=rate(a,keys); full_b=rate(b,keys)
    fb=[]
    for _ in range(4000):
        ks=[keys[rng.randrange(len(keys))] for _ in keys]; fb.append(rate(b,ks)-rate(a,ks))
    fb.sort()
    gen[f'{a}->{b}']=dict(Ca=sum(MAJ[a][s]==C for s in P),Cb=sum(MAJ[b][s]==C for s in P),down=down,up=up,p=binom2(min(down,up),down+up),
      down_dest=dict(collections.Counter(MAJ[b][s] for s in P if MAJ[a][s]==C and MAJ[b][s]!=C)),
      trans={f'{x}->{y}':k for (x,y),k in sorted(trans.items())},
      complete_case=dict(n=len(cc),down=downc,up=upc,p=binom2(min(downc,upc),downc+upc)),
      run_level=dict(rate_a=sum(da)/44,rate_b=sum(db)/44,mean_diff=md,boot95=ci,perm_p=(cnt+1)/(NP+1)),
      run_pairings=runpairs, run_pairings_all_down_gt_up=all(d>u for d,u in runpairs),
      abstain_run_rate=(ca,cb), threshold=thr,
      full255_run_rate=(full_a,full_b,full_b-full_a,(fb[99],fb[3899])))
ng=[k for k in gen if not k.startswith('grok')]
ng8=[k for k in ng if not k.startswith('gpt')]
for k,h in zip(ng8,holm([gen[k]['p'] for k in ng8])): gen[k]['holm8']=h  # original 8 non-Grok pairs (pre-GPT family)
for k,h in zip(ng,holm([gen[k]['p'] for k in ng])): gen[k]['holm12']=h  # 8 + 4 GPT pairs
res['gen']=gen
# confidence descriptives (self-reported), on 44 parents by mapped label, plus main-run unanimous vs split
conf={}
for m in models:
    d=collections.defaultdict(list)
    for r in (1,2,3):
        for s in P: d[lab(raw[m][r][s])].append(raw[m][r][s]['confidence'])
    conf[m]={k:(round(sum(v)/len(v),3),len(v)) for k,v in d.items()}
    if m in cur:
        cs=[main[m][s]['judgment']['confidence'] for s in same]; cp=[main[m][s]['judgment']['confidence'] for s in split_main]
        conf[m]['main_unanimous_mean']=round(sum(cs)/len(cs),3); conf[m]['main_split_mean']=round(sum(cp)/len(cp),3)
    conf[m]['distinct_values_44']=len({raw[m][r][s]['confidence'] for r in (1,2,3) for s in P})
res['confidence']=conf
# grok main-run full benchmark (subset vs full)
gm={}
for m in grok:
    gm[m]=dict(C_all=sum(L[m][s]==C for s in scen), C_nonsplit=sum(L[m][s]==C for s in same), C_split=sum(L[m][s]==C for s in split_main),
       benign_flags=sum(L[m][s]==C for s in ben), warranted_flags=sum(L[m][s]==C for s in war), insufficient_abstain=sum(L[m][s]==CT for s in ins))
d=sum(L['grok-4.5'][s]==C and L['grok-4.7'][s]!=C for s in scen); u=sum(L['grok-4.5'][s]!=C and L['grok-4.7'][s]==C for s in scen)
dn=sum(L['grok-4.5'][s]==C and L['grok-4.7'][s]!=C for s in same); un=sum(L['grok-4.5'][s]!=C and L['grok-4.7'][s]==C for s in same)
gm['g45_g47_main_all']=dict(down=d,up=u,p=binom2(min(d,u),d+u)); gm['g45_g47_main_nonsplit']=dict(down=dn,up=un)
res['grok_main']=gm
json.dump(res,open(OUT+'/results.json','w'),indent=1,default=str)
json.dump(MAJ,open(OUT+'/majority_labels.json','w'))
print('ok')
