import numpy as np, json
rng=np.random.default_rng(11); N=200000
def comb(*ps):
    q=1
    for p in ps: q=q*(1-p)
    return 1-q
# ---- base parameters (central, low, high) ----
P={'A':(0.40,0.20,0.65),'C':(0.25,0.10,0.50),'D':(0.35,0.15,0.60),'R':(0.30,0.15,0.50),'K':(0.5,0.3,0.8),
   'PC':(0.015,0.005,0.04),'MU':(0.003,0.001,0.008),'WR':(0.002,0.0005,0.006)}
# missing-mechanism multipliers (central, low, high)
M={'labs':(1.20,1.05,1.40),     # several labs = several draws on misalignment
   'evalaware':(1.25,1.05,1.50),# deception / evaluation awareness raises oversight failure
   'speed':(1.30,1.10,1.60),    # institutions slower than AI: more takeovers complete in window
   'capture':(1.30,1.10,1.60),  # insider/state capture raises lock-in
   'compound':(2.0,1.3,3.0),    # crises compound: cyber + Taiwan + nuclear doubt
   'unknown':(1.15,1.05,1.30)}  # unknown unknowns, applied to the total hazard
# countervailing AI-enabled defence (central, low, high) -- multipliers below 1
Dm={'cyberbio':(0.60,0.40,0.85),'alignassist':(0.85,0.70,1.00),'oversightassist':(0.85,0.70,1.00)}
def tri(t,n=N): c,lo,hi=t; return rng.triangular(lo,c,hi,n)
def outcome(v,m=None,d=None):
    A,C,D,R,K,PC,MU,WR=[v[k] for k in 'A C D R K PC MU WR'.split()]
    if m is not None:
        C=np.minimum(C*m['labs'],0.95); D=np.minimum(D*m['evalaware'],0.95); R=np.minimum(R*m['speed'],0.9)
        PC=PC*m['capture']; WR=WR*m['compound']
    if d is not None:
        MU=MU*d['cyberbio']; C=C*d['alignassist']; D=D*d['oversightassist']
    pnr_mis=A*C*D
    pnr=comb(pnr_mis,PC,MU*1.5,WR*1.5); real=comb(pnr_mis*R,PC*0.2,MU,WR); ext=comb(pnr_mis*R*K,MU*0.5,WR*0.6)
    if m is not None:
        u=m['unknown']; pnr=1-(1-pnr)**u; real=1-(1-real)**u; ext=1-(1-ext)**u
    return pnr,real,ext
S={'Judgment wall':(0.25,dict(A=0.08,D=0.25)),'Paced transition':(0.20,dict(A=0.35,D=0.15,PC=0.008)),
   'Contained race':(0.35,{}),'Hot race':(0.20,dict(A=0.65,C=0.35,D=0.6,R=0.4,PC=0.03,MU=0.006,WR=0.005))}
cen={k:t[0] for k,t in P.items()}; mc={k:t[0] for k,t in M.items()}; dc={k:t[0] for k,t in Dm.items()}
res={}
for label,(m,d) in {'simple':(None,None),'missing':(mc,None),'net':(mc,dc)}.items():
    rows={}; w=dict(pnr=0,real=0,ext=0)
    for s,(wt,ov) in S.items():
        v=dict(cen); v.update(ov); p,r,e=outcome(v,m,d); rows[s]=[round(p*100,1),round(r*100,1),round(e*100,1)]
        w['pnr']+=wt*p; w['real']+=wt*r; w['ext']+=wt*e
    rows['Weighted']=[round(w['pnr']*100,1),round(w['real']*100,1),round(w['ext']*100,1)]
    res[label]=rows
# Monte Carlo net with all uncertainty incl. scenario draw
sc=rng.choice(list(S.keys()),N,p=[S[s][0] for s in S])
v={k:tri(t) for k,t in P.items()}
for s,(wt,ov) in S.items():
    mask=sc==s
    for k,val in ov.items(): v[k]=np.where(mask, val*rng.uniform(0.8,1.2,N), v[k])
m={k:tri(t) for k,t in M.items()}; d={k:tri(t) for k,t in Dm.items()}
pct=lambda x:[round(float(np.percentile(x,q))*100,1) for q in (5,50,95)]
mcres={}
for label,(mm,dd) in {'simple':(None,None),'missing':(m,None),'net':(m,d)}.items():
    p,r,e=outcome(v,mm,dd); mcres[label]=dict(pnr=pct(p),real=pct(r),ext=pct(e),pnr_mean=round(float(p.mean())*100,1),real_mean=round(float(r.mean())*100,1))
# ---- Event horizons by political agency: floor = lowest century p(doom) the agent can reach by its own feasible actions
agents=['Humanity acting together','US + China coalition','US + allies','US government alone','A single frontier lab']
now=[3,4,8,10,16]
floor28={'Judgment wall':[3.5,4,8,10,15],'Paced transition':[3,3.5,6,8,12],'Contained race':[5,6,10,12,17],'Hot race':[12,14,18,20,25]}
eh={}
for i,a in enumerate(agents):
    f=np.zeros(N)
    for s in S:
        mask=sc==s; f[mask]=floor28[s][i]
    f=f*np.exp(rng.normal(0,0.4,N))
    fn=now[i]*np.exp(rng.normal(0,0.4,N))
    eh[a]=dict(floor_now=now[i],floor_2028=round(float(np.median(f)),1),
       p_now_gt5=round(float((fn>5).mean())*100),p_now_gt10=round(float((fn>10).mean())*100),
       p28_gt5=round(float((f>5).mean())*100),p28_gt10=round(float((f>10).mean())*100))
# ---- threshold horizons (crossed by end-2027 / end-2028), simple vs adjusted
hz=[('Cyber-offense capability proliferated (open or stolen weights, offline)',90,95,97),
    ('No single actor can exit the race',85,90,93),
    ('Expert-level bio uplift proliferated (open or stolen weights)',55,75,85),
    ('Humans can no longer verify frontier AI work',20,35,45),
    ('A frontier lab cannot reliably contain its own top agents',25,40,55),
    ('No coalition could halt frontier development',8,15,22),
    ('Point of no return toward doom',None,None,None)]
# cumulative monthly PNR path 2027-28 (simple and net), hazard proportional to automated-researcher arrival density
months=np.arange(1,25)
arr=np.clip((months-3)/21,0,1)**1.6  # cumulative arrival share by month
def path(total): return [round(float(total*a)*100,2) for a in arr]
out=dict(scen=res,mc=mcres,eh=eh,hz=hz,path_simple=path(res['simple']['Weighted'][0]/100),path_net=path(res['net']['Weighted'][0]/100),path_missing=path(res['missing']['Weighted'][0]/100))
json.dump(out,open('/home/claude/v2/model/out2.json','w'),indent=1)
print(json.dumps({k:out[k] for k in ['scen','mc','eh']},indent=1))
