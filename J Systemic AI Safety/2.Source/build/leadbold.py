import re,sys
p='report_v2.md'; L=open(p).read().split('\n')
ABBR={'e.g','i.e','Dr','Mr','Ms','Sen','Sens','Rep','Reps','St','vs','No','U.S','approx','al','etc','Jan','Feb','Mar','Apr','Aug','Sept','Oct','Nov','Dec','Inc','Corp','cf','Fig','D.C','U.K','H.R','S'}
SKIP_H1=('Annex B','Annex D','Abstract','Sources','How to read this report','Annexes','Part I','Part II')
SKIP_START=('Likelihood means','These are our','Costs are','Lead estimates are','The multipliers are','The weights are','Three conclusions','Three lessons','Three features','There are three','The floors are our')
def first_sentence(t):
    d=0; math=False
    for k,ch in enumerate(t):
        if ch=='$': math=not math
        if math: continue
        if ch in '[(': d+=1
        elif ch in '])': d=max(0,d-1)
        elif ch in '.?!' and d==0 and k+2<len(t) and t[k+1]==' ' and (t[k+2].isupper() or t[k+2].isdigit() or t[k+2] in '*"“[('):
            w=re.findall(r'([A-Za-z.]+)$',t[:k]); 
            if w and w[0].strip('.') in ABBR: continue
            if re.search(r'\d$',t[:k]) and t[k+2].isdigit(): continue
            return k+1
    return None
h1=''; inblk=False; yaml=0; out=[]; changed=[]; skipped=[]
for i,l in enumerate(L):
    if l.strip()=='---' and yaml<2: yaml+=1; out.append(l); continue
    if yaml<2: out.append(l); continue
    if l.startswith(':::'): inblk = not inblk if l.strip()==':::' or l.startswith('::: {') else inblk; out.append(l); continue
    if l.startswith('# '): h1=l[2:]; out.append(l); continue
    prev=L[i-1].strip() if i else ''
    cand = (not inblk and l.strip() and prev=='' and not any(h1.startswith(x) for x in SKIP_H1)
            and not re.match(r'^(#|\||-|\*|!|\$|<|>|\d+\.\s|\\)',l) and not l.startswith(SKIP_START))
    if cand:
        k=first_sentence(l)
        if k:
            fs=l[:k]
            n=len(fs.split())
            if '**' in fs or n>40: skipped.append((h1[:25],fs[:90]))
            else:
                l='**'+fs+'**'+l[k:]; changed.append((h1[:25],fs))
    out.append(l)
open(p,'w').write('\n'.join(out))
for c in changed: print('B|',c[0],'|',c[1])
for c in skipped: print('S|',c[0],'|',c[1])
