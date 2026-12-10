import subprocess,sys,re
f,md=sys.argv[1],sys.argv[2]
h1=[l[2:].strip()[:25] for l in open(md) if l.startswith('# ')]
x=subprocess.run(['pdftotext','-bbox',f,'-'],capture_output=True,text=True).stdout
pages=re.split(r'<page ',x)[1:]
res=[]
for k,pg in enumerate(pages,1):
    h=float(re.search(r'height="([\d.]+)"',pg).group(1))
    W=re.findall(r'yMax="([\d.]+)">([^<]*)</word>',pg)
    ys=[float(a) for a,t in W]
    txt=' '.join(t for a,t in W[:12])
    starts=any(txt.replace(' ','').startswith(t.replace(' ','')[:18]) for t in h1)
    res.append((k,max(ys)/h if ys else 0,len(set(round(y) for y in ys)),starts,txt))
for i,(k,fill,lines,st,txt) in enumerate(res[:-1]):
    if res[i+1][3]:
        flag = 'SPILL' if lines<=10 else ('FULL' if fill>0.88 else 'ok')
        if flag: print(f'p{k}: {flag} fill {fill:.2f} lines {lines} -> {res[i+1][4][:40]}')
