import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
o=json.load(open('model/out2.json'))
BLUE='#0B4A97'; CYAN='#22A6D8'; AMBER='#E59A2F'; INK='#1D2230'; SLATE='#5B6475'; HAIR='#D8DEE8'; GREY='#A9B1BE'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.edgecolor':HAIR,'axes.labelcolor':SLATE,'xtick.color':SLATE,'ytick.color':INK})
def finish(fig,ax,title,sub,src,name):
    fig.text(0.01,0.97,title,fontsize=12,color=INK,weight='bold',va='top')
    fig.text(0.01,0.915,sub,fontsize=9.5,color=SLATE,va='top')
    fig.text(0.01,0.01,src,fontsize=8,color=SLATE)
    for s in ['top','right']: ax.spines[s].set_visible(False)
    fig.savefig(f'fig/{name}.png',dpi=200); plt.close(fig)
# 1 near-term probabilities
ev=[('AI materially speeds AI R&D at a frontier lab (now)',95,90,99,0),('Another lab containment breach disclosed (2027)',70,50,85,0),('Agent time horizon reaches one work-month (2027)',65,40,80,0),('AI leads most R&D tasks at a frontier lab (2027)',55,35,75,0),('US federal frontier-AI law enacted (2027)',45,25,60,0),('AI trains its successor, little human input (2028)',45,25,65,0),('AI-enabled cyber event over $10B (2027)',30,15,45,0),('Credible state theft of frontier weights (2027)',25,10,45,0),('AI trains its successor, little human input (2027)',20,8,35,1),('Chinese lab tops a major index for a month (2027)',15,5,30,0),('Software intelligence explosion begins (2027)',10,3,20,1),('Binding US–China verification deal (2028)',7,2,15,0)]
fig,ax=plt.subplots(figsize=(9,5.6)); fig.subplots_adjust(left=0.43,top=0.84,bottom=0.1,right=0.96)
for i,(l,p,lo,hi,h) in enumerate(ev):
    y=len(ev)-1-i; c=BLUE if h else GREY
    ax.plot([lo,hi],[y,y],color=c,lw=3,alpha=0.5,solid_capstyle='round'); ax.plot(p,y,'o',color=c,ms=7)
    ax.text(hi+2,y,f'{p}%',va='center',fontsize=9,color=INK)
ax.set_yticks(range(len(ev))); ax.set_yticklabels([e[0] for e in ev][::-1],fontsize=9)
ax.set_xlim(0,105); ax.xaxis.grid(True,color=HAIR); ax.set_axisbelow(True); ax.set_xlabel('Probability (%)')
finish(fig,ax,'Weak RSI is here; an AI training its own successor by end-2027 is about 1 in 5','Central estimate (dot) and plausible range (line); year = by end of that year. Blue = RSI within about a year.','Source: authors’ subjective estimates, December 2026','fig1_nearterm')
# 2 tornado
tor=[('Misaligned, given an automated researcher (10–50%)',3.61,9.08,1),('Oversight fails to catch it in time (15–60%)',3.7,8.1,1),('Automated researcher by end-2028 (20–65%)',3.95,7.8,0),('Power lock-in passes no return (0.5–4%)',4.7,8.05,0),('Unrecoverable bio or cyber misuse (0.1–0.8%)',5.37,6.37,0),('Unrecoverable AI-linked war (0.05–0.6%)',5.45,6.23,0)]
fig,ax=plt.subplots(figsize=(9,4.4)); fig.subplots_adjust(left=0.43,top=0.8,bottom=0.13,right=0.96); base=5.66
for i,(l,lo,hi,h) in enumerate(tor):
    y=len(tor)-1-i; c=BLUE if h else GREY
    ax.barh(y,base-lo,left=lo,color=c,alpha=0.45,height=0.55); ax.barh(y,hi-base,left=base,color=c,height=0.55)
    ax.text(lo-0.15,y,f'{lo}',ha='right',va='center',fontsize=8.5,color=SLATE); ax.text(hi+0.15,y,f'{hi}',va='center',fontsize=8.5,color=INK)
ax.axvline(base,color=INK,lw=1.2); ax.text(base,len(tor)-0.35,f'central {base}%',ha='center',fontsize=8.5,color=INK)
ax.set_yticks(range(len(tor))); ax.set_yticklabels([t[0] for t in tor][::-1],fontsize=9); ax.set_xlim(0,10.5); ax.xaxis.grid(True,color=HAIR); ax.set_axisbelow(True); ax.set_xlabel('P(point of no return crossed by end-2028), simple model, %')
finish(fig,ax,'The 2027–28 point of no return turns mostly on alignment and oversight','Each input moved from low to high, others at central values','Source: authors’ model (simple version), December 2026','fig2_tornado')
# 3 simple -> missing -> net
labs=['Point of no return crossed','Doom realized','Extinction or mass death']
vals={k:o['scen'][k]['Weighted'] for k in ['simple','missing','net']}
fig,ax=plt.subplots(figsize=(9,4.4)); fig.subplots_adjust(left=0.08,top=0.8,bottom=0.16,right=0.98)
import numpy as np
x=np.arange(3); w=0.26
for j,(k,c,lab) in enumerate([('simple',GREY,'Simple model'),('missing',AMBER,'+ missing mechanisms'),('net',BLUE,'Net of AI-enabled defense')]):
    b=ax.bar(x+(j-1)*w,vals[k],w,color=c,label=lab)
    for xi,v in zip(x+(j-1)*w,vals[k]): ax.text(xi,v+0.25,f'{v}%',ha='center',fontsize=9,color=INK)
ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_ylabel('Probability in 2027–28 (%)'); ax.legend(frameon=False,fontsize=9,loc='upper right'); ax.yaxis.grid(True,color=HAIR); ax.set_axisbelow(True)
finish(fig,ax,'Missing mechanisms raise 2027–28 risk about 60%; AI defense recovers about half of that','Scenario-weighted central estimates','Source: authors’ model, 9 December 2026','fig3_adjusted')
# 4 agency horizons
eh=o['eh']; ag=list(eh.keys())
fig,ax=plt.subplots(figsize=(9,4.2)); fig.subplots_adjust(left=0.27,top=0.78,bottom=0.15,right=0.95)
for i,a in enumerate(ag):
    y=len(ag)-1-i; n=eh[a]['p_now_gt10']; t=eh[a]['p28_gt10']
    ax.plot([n,t],[y,y],color=HAIR,lw=4); ax.plot(n,y,'o',color=GREY,ms=8); ax.plot(t,y,'o',color=BLUE,ms=8)
    ax.text(max(n,t)+3,y,f'{n}% → {t}%',va='center',fontsize=9,color=INK)
ax.set_yticks(range(len(ag))); ax.set_yticklabels(ag[::-1]); ax.set_xlim(0,112); ax.xaxis.grid(True,color=HAIR); ax.set_axisbelow(True)
ax.set_xlabel('P(event horizon passed): best feasible policy can no longer hold century p(doom) under 10%')
ax.plot([],[],'o',color=GREY,label='Now (Dec 2026)'); ax.plot([],[],'o',color=BLUE,label='End-2028'); ax.legend(frameon=False,fontsize=9,loc='upper right')
finish(fig,ax,'Short of a US–China coalition, the 10% horizon is likely behind us or close','Probability that the actor’s own best feasible policy can no longer keep century p(doom) below 10%','Source: authors’ model, 9 December 2026','fig4_agency')
# 5 cumulative path
m=np.arange(1,25); ps=o['path_simple']; pn=o['path_net']; pm=o['path_missing']
fig,ax=plt.subplots(figsize=(9,4)); fig.subplots_adjust(left=0.08,top=0.8,bottom=0.15,right=0.86)
ax.plot(m,ps,color=GREY,lw=2); ax.plot(m,pm,color=AMBER,lw=2); ax.plot(m,pn,color=BLUE,lw=2.5)
for s,c,l in [(ps,GREY,'Simple'),(pm,AMBER,'+ missing'),(pn,BLUE,'Net')]: ax.text(24.4,s[-1],f'{l} {s[-1]:.1f}%',va='center',fontsize=9,color=c)
ax.set_xticks([1,6,12,18,24]); ax.set_xticklabels(['Jan 2027','Jun 2027','Dec 2027','Jun 2028','Dec 2028']); ax.set_ylabel('Cumulative P(point of no return), %'); ax.yaxis.grid(True,color=HAIR); ax.set_axisbelow(True); ax.set_xlim(1,24)
finish(fig,ax,'Most of the two-year risk lands in 2028, after an automated researcher is likely','Cumulative probability, scenario-weighted; timing follows the forecast arrival of automated AI research','Source: authors’ model, 9 December 2026','fig5_path')
print('ok')
