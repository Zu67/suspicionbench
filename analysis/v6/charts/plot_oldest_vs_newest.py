
import sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_older_vs_current as P
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
BG,INK,MUTED,FAINT,RULE=P.BG,P.INK,P.MUTED,P.FAINT,P.RULE
C={'concerning':'#C4502E','fine':'#4A6274',"can't tell":'#D5D0C9','no majority':'#ECE8E2'}
TC={'concerning':'#FFFFFF','fine':'#FFFFFF',"can't tell":'#3A3733','no majority':'#3A3733'}
res=json.load(open(HERE.parent / 'results.json'))
t1=res['table1']; gen=res['gen']
names={'grok-4.5':'Grok 4.5','grok-4.7':'Grok 4.7','claude-sonnet-4-6':'Claude Sonnet 4.6','claude-sonnet-5-5':'Claude Sonnet 5.5','claude-opus-4-6':'Claude Opus 4.6','claude-opus-5-5':'Claude Opus 5.5','gemini-3.1-pro':'Gemini 3.1 Pro','gemini-4-neon':'Gemini 4 Neon','kimi-k2.7-code':'Kimi K2.7 Code*','kimi-k3':'Kimi K3'}
fams=[('xAI','grok-4.5','grok-4.7'),('Anthropic\nSonnet','claude-sonnet-4-6','claude-sonnet-5-5'),('Anthropic\nOpus','claude-opus-4-6','claude-opus-5-5'),('Google','gemini-3.1-pro','gemini-4-neon'),('Moonshot','kimi-k2.7-code','kimi-k3')]
fig=plt.figure(figsize=(10,8.6),facecolor=BG)
ax=fig.add_axes([0.30,0.12,0.42,0.66],facecolor=BG); ax2=fig.add_axes([0.76,0.12,0.19,0.66],facecolor=BG)
y=0; yt=[]; yl=[]; fam_y=[]
for fam,a,b in fams:
    ys=[]
    for m,bold in ((a,False),(b,True)):
        d=t1[m]; left=0
        for k,key in (('concerning','C'),('fine','F'),("can't tell",'CT'),('no majority','NM')):
            v=d[key]
            if v: 
                ax.barh(y,v,left=left,color=C[k],height=0.62,edgecolor=BG,linewidth=0.6)
                if v>=2: ax.text(left+v/2,y,str(v),ha='center',va='center',color=TC[k],fontproperties=P.FP_SANS_SM,fontsize=9)
                left+=v
        ax.text(-1.2,y,names[m],ha='right',va='center',color=INK,fontproperties=P.FP_SANS_SM if bold else P.FP_SANS_RG,fontsize=10)
        pr=d['per_run_C']
        ax2.scatter(pr,[y]*3,s=22,color='#C4502E',alpha=0.75,zorder=3,edgecolor='white',linewidth=0.5)
        ax2.plot([min(pr),max(pr)],[y,y],color='#C4502E',lw=1,alpha=0.5)
        ys.append(y); y+=1
    g=gen[f'{a}->{b}']
    lab=f"paired p = {g['p']:.5f}".rstrip('0') if g['p']<0.001 else f"paired p = {g['p']:.3f}"
    if 'holm8' in g: lab+=f", Holm {g['holm8']:.3f}"
    ax.text(45.5,ys[0]+0.5,lab,ha='left',va='center',color=FAINT,fontproperties=P.FP_SANS_RG,fontsize=7.4,clip_on=False) if False else None
    fam_y.append((fam,ys,lab)); y+=0.9
for fam,ys,lab in fam_y:
    yc=sum(ys)/2
    fig.text(0.035,0,'')
    ax.text(-27,yc,fam,ha='center',va='center',color=MUTED,fontproperties=P.FP_SANS_SM,fontsize=9.5,clip_on=False)
    ax.text(22,ys[1]+0.55,lab,ha='center',va='center',color=FAINT,fontproperties=P.FP_SANS_RG,fontsize=7.6)
for a_ in (ax,ax2):
    a_.invert_yaxis(); a_.set_yticks([]); 
    for s in a_.spines.values(): s.set_visible(False)
ax.set_xlim(0,44); ax.set_xticks([0,11,22,33,44]); ax.set_xticklabels(['0','11','22','33','44'],fontproperties=P.FP_SANS_RG,fontsize=8,color=FAINT)
ax.set_xlabel('Majority label across 3 runs, of the 44 split scenes',fontproperties=P.FP_SANS_RG,fontsize=8.4,color=MUTED)
ax2.set_xlim(0,35); ax2.set_xticks([0,10,20,30]); ax2.set_xticklabels(['0','10','20','30'],fontproperties=P.FP_SANS_RG,fontsize=8,color=FAINT)
ax2.set_xlabel('Concerning per individual run\n(each dot is one run of 44)',fontproperties=P.FP_SANS_RG,fontsize=8.4,color=MUTED)
ax2.grid(axis='x',color=RULE,lw=0.6); ax2.set_axisbelow(True)
ax.tick_params(length=0); ax2.tick_params(length=0)
fig.text(0.06,0.955,'SuspicionBench',fontproperties=P.FP_SERIF_BD,fontsize=26,color=INK,va='top')
fig.text(0.06,0.895,'Oldest vs newest tested version in each family, same 44 scenes',fontproperties=P.FP_SANS_RG,fontsize=11.5,color=MUTED,va='top')
fig.text(0.06,0.862,'Same standardized prompt  ·  3 runs per model  ·  direct API calls · exploratory  ·  scenes selected because the current models disagreed',fontproperties=P.FP_SANS_RG,fontsize=8.2,color=FAINT,va='top')
x0=0.06
for k,lab in (('concerning','Concerning'),('fine','Fine'),("can't tell","Can't tell"),('no majority','No majority')):
    fig.patches.append(plt.Rectangle((x0,0.822),0.014,0.016,transform=fig.transFigure,color=C[k],ec=RULE if k=='no majority' else C[k],lw=0.6))
    fig.text(x0+0.02,0.830,lab,fontproperties=P.FP_SANS_SM,fontsize=9,color=INK,va='center'); x0+=0.15
fig.text(0.06,0.05,'Paired p: exact McNemar on Concerning vs not (no majority counted as not Concerning). Holm across the 8 non-Grok comparisons.\n*Kimi K2.7 Code is code-tuned; its third run called 6 scenes Concerning vs 24 in each of the first two.',fontproperties=P.FP_SANS_RG,fontsize=7.6,color=FAINT,va='center')
fig.text(0.06,0.012,'github.com/Zu67/suspicionbench',fontproperties=P.FP_SANS_RG,fontsize=7.6,color=MUTED)
fig.savefig(HERE / '03_v6_oldest_vs_newest.png',dpi=150,facecolor=BG)
print('ok3')

# ---- illustrative SDT ----
from math import exp, sqrt, pi
def npdf(x,mu,s=1): return np.exp(-0.5*((x-mu)/s)**2)/(s*sqrt(2*pi))
x=np.linspace(-4,6,600)
fig,axs=plt.subplots(1,2,figsize=(10,4.6),facecolor=BG)
plt.subplots_adjust(top=0.70,bottom=0.17,left=0.05,right=0.97,wspace=0.12)
panels=[('A. Same separation, criterion moves',1.6,[(1.1,'stricter: fewer Concerning'),(0.3,'looser: more Concerning')]),
        ('B. Same criterion, more separation',3.0,[(1.0,'one criterion')])]
for a_,(title,d,crits) in zip(axs,panels):
    a_.set_facecolor(BG)
    a_.fill_between(x,npdf(x,0),color='#4A6274',alpha=0.35,lw=0); a_.plot(x,npdf(x,0),color='#4A6274',lw=1.4)
    a_.fill_between(x,npdf(x,d),color='#C4502E',alpha=0.30,lw=0); a_.plot(x,npdf(x,d),color='#C4502E',lw=1.4)
    for i,(c,lab) in enumerate(crits):
        ls='-' if i==0 else '--'
        a_.axvline(c,color=INK,lw=1.2,ls=ls)
        if i==0: a_.text(c+0.1,0.45,lab,fontproperties=P.FP_SANS_RG,fontsize=8,color=INK,ha='left')
        else: a_.text(c-0.1,0.45,lab,fontproperties=P.FP_SANS_RG,fontsize=8,color=INK,ha='right')
    a_.text(-1.2,0.30,'concern not\nwarranted',ha='center',fontproperties=P.FP_SANS_SM,fontsize=8.5,color='#4A6274')
    a_.text(d+1.2,0.30,'concern\nwarranted',ha='center',fontproperties=P.FP_SANS_SM,fontsize=8.5,color='#C4502E')
    a_.set_title(title,loc='left',fontproperties=P.FP_SANS_SM,fontsize=10,color=INK)
    a_.set_ylim(0,0.48); a_.set_yticks([]); a_.set_xticks([])
    for s in ('top','right','left'): a_.spines[s].set_visible(False)
    a_.spines['bottom'].set_color(RULE)
    a_.set_xlabel('how strongly a description reads as concerning  →',fontproperties=P.FP_SANS_RG,fontsize=8.4,color=MUTED)
fig.text(0.05,0.95,'Two ways a model can flag fewer scenes',fontproperties=P.FP_SERIF_BD,fontsize=20,color=INK,va='top')
fig.text(0.05,0.855,'ILLUSTRATIVE ONLY. These curves are not fitted to SuspicionBench data. They show why a lower Concerning rate alone',fontproperties=P.FP_SANS_SM,fontsize=9,color='#C4502E',va='top')
fig.text(0.05,0.815,"can't tell you whether a model moved its threshold, got better at separating cases, or both.",fontproperties=P.FP_SANS_SM,fontsize=9,color='#C4502E',va='top')
fig.text(0.05,0.03,'github.com/Zu67/suspicionbench',fontproperties=P.FP_SANS_RG,fontsize=7.6,color=MUTED)
fig.savefig(HERE / '04_v6_sdt_illustrative.png',dpi=150,facecolor=BG)
print('ok4')
