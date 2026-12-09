import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE='#0B4A97'; AMBER='#E59A2F'; INK='#1D2230'; SLATE='#5B6475'; HAIR='#D8DEE8'; GREY='#A9B1BE'; IND='#2B2F63'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5})
S=[('1. DNA-synthesis screening',1.5,'Bio'),('2. Biosurveillance network',2.5,'Bio'),('3. Countermeasure readiness',3,'Bio'),('4. Embedded federal evaluators',1.5,'Containment'),('5. Internal-deployment monitoring',1,'Containment'),('10. AI incident review board',2,'Containment'),('6. Chip attestation and compute registry',3,'Verification'),('7. US–China technical working group',4,'Verification'),('11. Interpretability for oversight',3.5,'Verification'),('8. AI defense for infrastructure',1.5,'Cyber'),('9. Manual modes and circuit breakers',2.5,'Cyber')]
col={'Bio':AMBER,'Containment':BLUE,'Verification':IND,'Cyber':GREY}
fig,ax=plt.subplots(figsize=(9,5)); fig.subplots_adjust(left=0.33,top=0.84,bottom=0.12,right=0.97)
for i,(n,l,g) in enumerate(S):
    y=len(S)-1-i; ax.barh(y,l,left=2027,color=col[g],height=0.55)
    ax.text(2027+l+0.05,y,f'ready ~{2027+l:.0f}' if l%1==0 else f'ready ~{2027+l:.1f}'.replace('.5',' H2'),va='center',fontsize=8.5,color=SLATE)
ax.axvline(2028,color=INK,lw=1,ls='--'); ax.set_ylim(-0.6,len(S)+0.6); ax.text(2028.05,len(S)-0.05,'End-2027: bio horizon ~55% · containment ~25% · coalition ~8%',fontsize=8.5,color=INK,va='center')
ax.set_yticks(range(len(S))); ax.set_yticklabels([s[0] for s in S][::-1])
ax.set_xlim(2027,2032.2); ax.set_xticks([2027,2028,2029,2030,2031,2032]); ax.xaxis.grid(True,color=HAIR); ax.set_axisbelow(True)
for s in ['top','right']: ax.spines[s].set_visible(False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c,label=g) for g,c in col.items()],frameon=False,fontsize=8.5,loc='center right',title='Horizon countered',title_fontsize=8.5)
fig.text(0.01,0.97,'Seeds started in 2027 reach scale in 2028–31; verification has the longest road',fontsize=12,weight='bold',color=INK,va='top')
fig.text(0.01,0.915,'Bars run from a small start in early 2027 to estimated full scale (lead time)',fontsize=9.5,color=SLATE,va='top')
fig.text(0.01,0.01,'Source: author’s estimates, Chapter 13',fontsize=8,color=SLATE)
fig.savefig('fig/fig6_seeds.png',dpi=200)
