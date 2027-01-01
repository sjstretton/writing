"""Figures for note 3.7. Run swap_pool.py first."""
import csv
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
H=Path(__file__).resolve().parent; (H/"figures").mkdir(exist_ok=True)
R=list(csv.reader(open(H/"results.csv")))[1:]
INK,MUT,GRID,BLUE,ORANGE="#191919","#666666","#e1e0d9","#257de0","#f47230"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"text.color":INK,"axes.labelcolor":MUT,"xtick.color":MUT,"ytick.color":MUT,"axes.edgecolor":GRID})
fig,ax=plt.subplots(figsize=(7.4,4.5)); ax.set_xlim(-1,101); ax.set_ylim(0,62); ax.axis("off")
def box(x,y,w,h,t,s,hi=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.2",fc="#dcebfb" if hi else "#fff",ec=BLUE if hi else MUT,lw=1))
    ax.text(x+w/2,y+h/2+2,t,ha="center",va="center",weight="bold",fontsize=7.6); ax.text(x+w/2,y+h/2-2.4,s,ha="center",va="center",fontsize=7,color=MUT)
def arr(a,b,t="",dx=0,dy=1.2,ls="-",ha="center"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.1,ls=ls,shrinkA=0,shrinkB=0))
    if t: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,t,ha=ha,fontsize=7,color=MUT)
box(0,46,24,12,"Savers in Mumbai","or Shanghai"); box(38,46,24,12,"Development bank","AAA issuer",True); box(76,46,24,12,"Intermediary","and solar plants")
box(38,24,24,12,"Swap pool","TCX window, first loss",True); box(0,24,24,12,"Member states","paid-in first loss"); box(76,24,24,12,"State utility","pays local currency")
box(38,3,24,12,"Central bank line","cash for months"); box(76,3,24,12,"Partner's central bank","discloses, repays")
arr((24,52),(38,52),"rupees"); arr((62,52),(76,52),"local currency"); arr((88,36),(88,46),"tariff",dx=1.2,dy=-.5,ha="left")
arr((50,46),(50,36),"swaps the\ncurrency",dx=1.2,dy=-1.5,ha="left"); arr((24,30),(38,30),"capital")
arr((50,15),(50,24),"bridges a\nshortage",dx=1.2,dy=-1.5,ha="left",ls="--"); arr((76,9),(62,9),"draws")
fig.savefig(H/"figures/fig1-layers.png",dpi=200,bbox_inches="tight",facecolor="white"); plt.close()
fig,ax=plt.subplots(figsize=(6.3,3.2)); K=[1,2,3,4,6,8,12]
for b,c,l,up in(("USD",ORANGE,"Lent in dollars",1),("INR",BLUE,"Lent in rupees",0)):
    y=[float(next(r[4] for r in R if r[0]=="poolsize" and r[1]==b and r[2]==str(k))) for k in K]
    ax.plot(K,y,color=c,lw=2,marker="o",ms=7,mec="white",mew=1.5); ax.text(12.4,y[-1],l,va="center",fontsize=8.5)
    for k,v in zip(K,y):
        if k in(4,12) or(k==1 and up): ax.text(k,v+(1.9 if up else -3.9),f"{v:.0f}",ha="center",fontsize=8)
ax.set_xlim(.3,15.6); ax.set_ylim(0,50); ax.set_xticks(K); ax.grid(axis="y",color=GRID,lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xlabel("Partner currencies in the pool"); ax.set_ylabel("1-in-200 loss, % of payments swapped\n(simulated)",fontsize=8)
for s in("top","right","left"): ax.spines[s].set_visible(False)
fig.savefig(H/"figures/fig2-pooling.png",dpi=200,bbox_inches="tight",facecolor="white")
