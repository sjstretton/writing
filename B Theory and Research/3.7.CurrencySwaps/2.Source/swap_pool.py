"""Note 3.7: what a swap pool can carry, in dollars, rupees and renminbi.
History: annual changes 2000-2023 in 12 partner currencies. Whole years are redrawn together, so crashes that
came together stay together. A swap provider receives local payments fixed at signing and pays one unit of base
currency a year for T years. The local payment grows at a rate g, set so the provider expects to break even.
Output: results.csv. Run: python3 build_fx.py && python3 swap_pool.py (a few seconds, numpy only)."""
import csv, numpy as np
R=list(csv.reader(open("fx_annual.csv"))); H=R[0][1:]; X=np.array([[float(v) for v in r[1:]] for r in R[1:]])
L=np.log(X); d=np.diff(L,axis=0); P=[c for c in H if c not in("IND","CHN")]; ip=[H.index(c) for c in P]
base={"USD":np.zeros(len(d)),"INR":d[:,H.index("IND")],"CNY":d[:,H.index("CHN")]}
out=[]
def put(*a): out.append(a); print(*a)
for b,bd in base.items():
    e=d[:,ip]-bd[:,None]
    for j,c in enumerate(P): put("history",b,c,"mean_dep_pct",round(100*e[:,j].mean(),2)); put("history",b,c,"sd_pct",round(100*e[:,j].std(ddof=1),2))
    put("history",b,"avg12","mean_dep_pct",round(100*e.mean(),2)); put("history",b,"avg12","sd_pct",round(100*e.std(axis=0,ddof=1).mean(),2))
    cc=np.corrcoef(e.T); put("history",b,"avg12","mean_corr",round((cc.sum()-len(P))/(len(P)*(len(P)-1)),2))
    put("history",b,"basket","sd_pct",round(100*e.mean(axis=1).std(ddof=1),2))
for k in("IND","CHN"): put("history","USD",k,"mean_dep_pct",round(100*d[:,H.index(k)].mean(),2)); put("history","USD",k,"sd_pct",round(100*d[:,H.index(k)].std(ddof=1),2))
def sim(T=15,N=40000,r=.05,seed=37,skew=1.0,years=None):
    rng=np.random.default_rng(seed); n=len(d); pool=np.arange(n) if years is None else np.array(years)
    idx=rng.choice(pool,(N,T)); t=np.arange(1,T+1); df=(1+r)**-t.astype(float); res={}
    for b,bd in base.items():
        e=(d[:,ip]-bd[:,None]); m=e.mean(0); e=m+(e-m)*skew
        losses=[];cash=[];g=[]
        for j in range(len(P)):
            S=np.exp(-np.cumsum(e[idx,j],axis=1))           # base value of one local unit, relative to signing
            lo,hi=-.1,.5
            ES=S.mean(0)
            for _ in range(50):
                mid=(lo+hi)/2
                if (df*np.exp(mid*t)*ES).sum()<df.sum(): lo=mid
                else: hi=mid
            g.append(mid); l=1-np.exp(mid*t)*S; losses.append(l@df/df.sum()); cash.append(l)
        losses=np.array(losses); cash=np.array(cash)
        q=lambda x:float(np.quantile(x,.995))
        pl=losses.mean(0); pc=cash.mean(0)
        res[b]=dict(single=np.mean([q(x) for x in losses]),pool=q(pl),pool95=float(np.quantile(pl,.95)),
            worstyear=q(pc.max(1)),first3=q(np.cumsum(pc,1)[:,2]),g=np.mean(g))
    return res
for name,kw in {"main":{},"T10":dict(T=10),"T20":dict(T=20),"vol+25%":dict(skew=1.25),"since2010":dict(years=range(10,24))}.items():
    for b,v in sim(**kw).items():
        for k,x in v.items(): put(name,b,"12 currencies",k,round(100*x,1))
# size of pool (USD, INR): average over random groups
def groups(b,k,T=15,N=20000,G=30,r=.05):
    rng=np.random.default_rng(5); t=np.arange(1,T+1); df=(1+r)**-t.astype(float); idx=rng.integers(0,len(d),(N,T)); e=d[:,ip]-base[b][:,None]; Ls=[]
    for j in range(len(P)):
        S=np.exp(-np.cumsum(e[idx,j],axis=1)); ES=S.mean(0); lo,hi=-.1,.5
        for _ in range(50):
            mid=(lo+hi)/2
            if (df*np.exp(mid*t)*ES).sum()<df.sum(): lo=mid
            else: hi=mid
        Ls.append((1-np.exp(mid*t)*S)@df/df.sum())
    Ls=np.array(Ls); return np.mean([np.quantile(Ls[rng.choice(len(P),k,False)].mean(0),.995) for _ in range(G)])
for b in base:
    for k in(1,2,3,4,6,8,12): put("poolsize",b,k,"q995",round(100*groups(b,k),1))
# cost of carrying the swap, points a year = capital share x return asked on it
M=sim()
for b in base:
    for w in("single","pool"):
        for c in(.08,.02): put("capital_charge",b,w,f"points_at_{int(c*100)}pct",round(100*M[b][w]*c,2))
# yields at end 2026 and break-even moves against the dollar
Y=dict(USD=5.05,INR=7.3,CNY=1.5)
for k in("INR","CNY"): put("breakeven","USD",k,"pct_a_year",round(100*((1+Y[k]/100)/(1+Y["USD"]/100)-1),2))
# 1 GW plant, note 3.5: $800m, $600m of debt; modules at Ember's price
mod=2400/23000; put("plant","","modules","usd_per_W",round(mod,3)); put("plant","","modules","share_of_cost_pct",round(100*mod*1000/800,1))
pay=57.8   # debt service on $600m, $m a year
for n,x in {"KEN_to_IND_FY26":296,"KEN_to_CHN_2025":226,"EGY_to_IND_FY26":2600,"EGY_to_CHN_2025":800}.items(): put("trade","",n,"debt_service_1GW_pct_of_exports",round(100*pay/x,1))
# hedge premium (2.2 points, Persaud) on 75% of cost; one point on whole cost = $3.70/MWh (note 3.5)
put("power","","market premium 2.2 points","usd_per_MWh",round(2.2*.75*3.7,1))
for b in("USD","INR"):
    for c in(.08,.02): put("power",b,f"pool capital at {int(c*100)}pct","usd_per_MWh",round(100*M[b]["pool"]*c*.75*3.7,1))
# sizes for 10 GW: $8bn of plants, $6bn of debt (note 3.5), repaid level over 15 years at 5 percent
D=6000; A=D*.05/(1-1.05**-15); put("size10GW","","debt service","usd_m_a_year",round(A))
for b in base:
    put("size10GW",b,"pool capital, 1-in-200","usd_m",round(D*M[b]["pool"])); put("size10GW",b,"worst single year","usd_m",round(A*M[b]["worstyear"])); put("size10GW",b,"first three years together","usd_m",round(A*M[b]["first3"]))
put("size1GW","USD","pool of 6, capital","usd_m",round(D/10*groups("USD",6)))
put("size10GW","USD","yearly cost to givers, 8 less 2 percent return","usd_m",round(.06*D*M["USD"]["pool"]))
put("compare","","TCX 2025 capital over gross outstanding","pct",round(100*2.05/9.57,1)); put("compare","","TCX 2025 capital over net exposure","pct",round(100*2.05/3.46,1))
put("compare","","RBI rupee window Rs 250bn at 91","usd_bn",round(250/91,2))
csv.writer(open("results.csv","w",newline="")).writerows([("run","base","item","measure","value")]+out)
