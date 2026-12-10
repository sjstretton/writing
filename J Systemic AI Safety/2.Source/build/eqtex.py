import re,sys,subprocess,os,tempfile
src,dst,prefix=sys.argv[1],sys.argv[2],sys.argv[3]
md=open(src).read(); n=[0]
def rep(m):
    n[0]+=1; tex=m.group(1).strip(); base=f'fig/{prefix}_eq{n[0]}'
    d=tempfile.mkdtemp()
    open(f'{d}/e.tex','w').write(r'''\documentclass[border=2pt,12pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{lmodern}\usepackage[T1]{fontenc}
\begin{document}$\displaystyle '''+tex+r'''$\end{document}''')
    r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','e.tex'],cwd=d,capture_output=True,text=True)
    if r.returncode: print('FAIL',tex,r.stdout[-500:]); sys.exit(1)
    subprocess.run(['pdftoppm','-png','-r','600','-singlefile',f'{d}/e.pdf',base],check=True)
    info=subprocess.run(['pdfinfo',f'{d}/e.pdf'],capture_output=True,text=True).stdout
    w=float(re.search(r'Page size:\s+([\d.]+)',info).group(1))
    win=min(w/72*0.92,6.3)
    return f'\n\n::: {{custom-style="Equation"}}\n![]({base}.png){{width={win:.2f}in}}\n:::\n\n'
md=re.sub(r'\$\$(.*?)\$\$',rep,md,flags=re.S)
open(dst,'w').write(md); print(n[0],'equations')
