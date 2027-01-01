"""Note 3.7, section on a multi-currency facility. Does a mix of lending currencies shrink the pool's loss?
Same draws and swap as swap_pool.py, except that the pool owes a basket, in equal amounts at signing.
Extra rates (euro: Germany; yen; Swiss franc): Penn World Table on FRED, read 1 January 2027. Writes mix_results.csv."""
import csv, numpy as np
X3={"EUR":"0.938283 1.08271 1.11653 1.05756 0.884048 0.803922 0.803800 0.796433 0.729672 0.679923 0.716958 0.754309 0.718414 0.778338 0.752945 0.752728 0.901296 0.903421 0.885206 0.846773 0.893276 0.875506 0.845494 0.949624 0.924840",
"JPY":"113.907 107.765 121.529 125.388 115.933 108.193 110.218 116.299 117.754 103.359 93.5701 87.7799 79.8070 79.7905 97.5957 105.945 121.044 108.793 112.166 110.423 109.010 106.775 109.754 131.498 140.491",
"CHF":"1.50216 1.68884 1.68762 1.55861 1.34665 1.24350 1.24518 1.25384 1.20037 1.08309 1.08814 1.04291 0.888042 0.937684 0.926904 0.916151 0.962381 0.985394 0.984692 0.977892 0.993709 0.938965 0.913846 0.954833 0.898490"}
R=list(csv.reader(open("fx_annual.csv"))); H=R[0][1:]; L=np.log(np.array([[float(v) for v in r[1:]] for r in R[1:]])); d=np.diff(L,axis=0)
P=[c for c in H if c not in("IND","CHN")]; ip=[H.index(c) for c in P]
F={"USD":np.zeros(24),"INR":d[:,H.index("IND")],"CNY":d[:,H.index("CHN")],**{k:np.diff(np.log(np.array(v.split(),float))) for k,v in X3.items()}}
assert all(len(v)==24 for v in F.values())
ALL=["USD","EUR","JPY","CHF","CNY","INR"]
mixes={**{c:[c] for c in ALL},"four reserve (USD EUR JPY CHF)":ALL[:4],"six equal":ALL,"five without rupee":ALL[:5],"CNY+INR":["CNY","INR"]}
def sim(T=15,N=40000,r=.05,seed=37,pick=None,years=range(24)):
    rng=np.random.default_rng(seed); idx=rng.choice(np.array(list(years)),(N,T)); t=np.arange(1,T+1); df=(1+r)**-t.astype(float); o={}
    for name,cs in mixes.items():
        B=np.mean([np.exp(-np.cumsum(F[c][idx],1)) for c in cs],0); Ls=[];C=[]
        for j in ip:
            S=np.exp(-np.cumsum(d[idx,j],1))/B; ES=S.mean(0); lo,hi=-.1,.5
            for _ in range(50):
                m=(lo+hi)/2
                if (df*np.exp(m*t)*ES).sum()<df.sum(): lo=m
                else: hi=m
            l=1-np.exp(m*t)*S; Ls.append(l@df/df.sum()); C.append(l[:,:3].sum(1))
        Ls=np.array(Ls); q=lambda x:100*float(np.quantile(x,.995)); o[name]=(np.mean([q(x) for x in Ls]),q(Ls.mean(0)),q(np.mean(C,0)))
    return o
out=[("run","lending currency","one partner 99.5%","pool of 12 99.5%","cash, first 3 years 99.5%")]
for n,k in {"main":{},"since2010":dict(years=range(10,24)),"seed2":dict(seed=99)}.items():
    for m,v in sim(**k).items(): out.append((n,m)+tuple(round(x,1) for x in v)); print(*out[-1],sep=" | ")
for c in ALL: out.append(("history vs USD",c,round(100*F[c].mean(),2),round(100*F[c].std(ddof=1),2),"mean fall, sd")); print(out[-1])
Y=dict(USD=5.05,EUR=3.29,JPY=2.79,CHF=.59,CNY=1.57,INR=7.33)
for c in ALL: out.append(("break-even fall vs USD",c,round(100*((1+Y[c]/100)/1.0505-1),2),round(100*(1.0505/(1+Y[c]/100)-1),2),"fall; rise")); print(out[-1])
out.append(("yield","six equal",round(np.mean(list(Y.values())),2),"","")); print(out[-1])
for b in(.1,.3): out.append(("swapped saving",f"{b} points",round(b*.75*3.7,2),round(b/100*6000),"$/MWh; $m a year on $6bn")); print(out[-1])
csv.writer(open("mix_results.csv","w",newline="")).writerows(out)
