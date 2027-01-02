"""Note 3.7, v0.3: what linking the power price to local inflation does to the swap and to the tariff.
Same draws as swap_pool.py, but the local payment rises with consumer prices each year, times a constant growth
rate g set so the swap breaks even on average. Runs of consecutive years ("block") keep inflation that arrives a
year or two after a fall. Output: index_results.csv. Run: python3 index_link.py (numpy only)."""
import csv, numpy as np
def load(f): R=list(csv.reader(open(f))); return R[0][1:],np.array([[float(v) for v in r[1:]] for r in R[1:]])
H,X=load("fx_annual.csv"); Hc,C=load("cpi_annual.csv"); d=np.diff(np.log(X),axis=0); p=np.log1p(C/100); P=Hc
e0=d[:,[H.index(c) for c in P]]; out=[]
def put(*a): out.append(a); print(*a)
def draws(block,N,T,seed,n,first=0):
    rng=np.random.default_rng(seed); k=-(-T//block); s=rng.integers(first,n-block+1,(N,k))
    return (s[:,:,None]+np.arange(block)).reshape(N,-1)[:,:T]
def sim(link,T=15,N=40000,r=.05,seed=37,block=1,first=0):
    """A dollar loan; link is the share of the local payment that follows inflation."""
    idx=draws(block,N,T,seed,len(e0),first); t=np.arange(1,T+1); df=(1+r)**-t.astype(float); Ls=[]
    for j in range(len(P)):
        S=np.exp(-np.cumsum(e0[idx,j],1)); I=np.exp(np.cumsum(p[idx,j]-p[first:,j].mean(),1)); W=((1-link)+link*I)*S*df; W0=W.mean(0); lo,hi=-.3,.6
        for _ in range(50):
            m=(lo+hi)/2
            if (np.exp(m*t)*W0).sum()<df.sum(): lo=m
            else: hi=m
        Ls.append(1-(W@np.exp(m*t))/df.sum())
    Ls=np.array(Ls); q=lambda x:100*float(np.quantile(x,.995)); return np.mean([q(x) for x in Ls]),q(Ls.mean(0))
for nm,kw in {"main":{},"seed2":dict(seed=5),"block3":dict(block=3),"since2010":dict(first=10)}.items():
    for link in((0,.25,.5,1) if nm=="main" else (0,1)):
        s,pl=sim(link,**kw); put(nm,"USD",f"link {link}","single",round(s,1)); put(nm,"USD",f"link {link}","pool",round(pl,1))
# the tariff itself: largest one-year and three-year rises if the whole price follows the dollar, or prices
tot=lambda A,k:np.array([A[i:i+k].sum(0) for i in range(len(A)-k+1)])
for nm,A in(("dollar link",e0),("inflation link",p)):
    for k in(1,3):
        M=100*(np.exp(tot(A,k).max(0))-1)
        for c,v in zip(P,M): put("tariff",nm,c,f"max_{k}y_rise_pct",round(v))
        put("tariff",nm,"avg12",f"max_{k}y_rise_pct",round(M.mean())); put("tariff",nm,"median12",f"max_{k}y_rise_pct",round(float(np.median(M))))
    put("tariff",nm,"avg12","mean_pct",round(100*A.mean(),1))
rl=e0-p; put("real","fall against dollar less inflation","avg12","mean_pct",round(100*rl.mean(),2)); put("real","","avg12","sd_pct",round(100*rl.std(0,ddof=1).mean(),1)); put("real","nominal","avg12","sd_pct",round(100*e0.std(0,ddof=1).mean(),1))
csv.writer(open("index_results.csv","w",newline="")).writerows([("run","base","item","measure","value")]+out)
