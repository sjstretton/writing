import subprocess,sys,re
f=sys.argv[1]
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
for p in range(1,n+1):
    t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),f,'-'],capture_output=True,text=True).stdout
    lines=[l for l in t.split('\n') if l.strip()]
    imgs=subprocess.run(['pdfimages','-list','-f',str(p),'-l',str(p),f],capture_output=True,text=True).stdout.count('\n')-2
    if len(lines)<=8: print(p,len(lines),'imgs',imgs,'|',' / '.join(l.strip()[:50] for l in lines[:4]))
