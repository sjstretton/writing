import sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
f=sys.argv[1]; d=Document(f)
for st in d.styles:
    if st.name=='Compact':
        st.font.size=Pt(10); st.font.name='Georgia'
        rf=st.element.get_or_add_rPr().find(qn('w:rFonts'))
        for a in ['w:ascii','w:hAnsi','w:cs']: rf.set(qn(a),'Georgia')
        st.paragraph_format.space_after=Pt(2); st.paragraph_format.line_spacing=1.08
for t in d.tables:
    tblPr=t._tbl.tblPr
    for tag in ['w:tblW','w:tblLayout']:
        e=tblPr.find(qn(tag))
        if e is not None: tblPr.remove(e)
    w=OxmlElement('w:tblW'); w.set(qn('w:w'),'5000'); w.set(qn('w:type'),'pct'); tblPr.append(w)
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'autofit'); tblPr.append(lay)
    # remove fixed grid widths so autofit spreads
    grid=t._tbl.find(qn('w:tblGrid'))
    borders=OxmlElement('w:tblBorders')
    for side in ['top','bottom','insideH']:
        e=OxmlElement(f'w:{side}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:color'),'D8DEE8'); borders.append(e)
    old=tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(borders)
    for ri,row in enumerate(t.rows):
        for c in row.cells:
            tcPr=c._tc.get_or_add_tcPr()
            tw=tcPr.find(qn('w:tcW'))
            if tw is not None: tcPr.remove(tw)
            if ri==0:
                shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),'E3F0FC'); tcPr.append(shd)
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
                for r in p.runs:
                    r.font.size=Pt(8.5); r.font.name='Arial'
                    rpr=r._r.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
                    if rf is None: rf=OxmlElement('w:rFonts'); rpr.insert(0,rf)
                    for a in ['w:ascii','w:hAnsi','w:cs']: rf.set(qn(a),'Arial')
                    if ri==0: r.font.bold=True
    # repeat header row
    trPr=t.rows[0]._tr.get_or_add_trPr(); h=OxmlElement('w:tblHeader'); h.set(qn('w:val'),'true'); trPr.append(h)
# hyperlink runs inside tables are w:hyperlink children not in p.runs; fix sizes there too
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for hl in c._tc.iter(qn('w:hyperlink')):
                for r in hl.iter(qn('w:r')):
                    rpr=r.find(qn('w:rPr'))
                    if rpr is None: rpr=OxmlElement('w:rPr'); r.insert(0,rpr)
                    for tag in ['w:sz','w:szCs']:
                        e=rpr.find(qn(tag))
                        if e is None: e=OxmlElement(tag); rpr.append(e)
                        e.set(qn('w:val'),'17')
                    rf=rpr.find(qn('w:rFonts'))
                    if rf is None: rf=OxmlElement('w:rFonts'); rpr.insert(0,rf)
                    for a in ['w:ascii','w:hAnsi','w:cs']: rf.set(qn(a),'Arial')
d.save(f)
# --- page-break and keep rules ---
from docx.enum.text import WD_BREAK
d=Document(f)
paras=d.paragraphs
lastpart=-99
first_h1=True
for i,pp in enumerate(paras):
    nm=pp.style.name
    if nm=='Heading 1':
        t=pp.text.strip()
        if first_h1:
            pp.paragraph_format.page_break_before=False; first_h1=False
        if t.startswith('Annex A') and i-lastpart<=4: pp.paragraph_format.page_break_before=False
        if t=='Annexes': lastpart=i
    if nm in ('Heading 2','Heading 3'):
        pp.paragraph_format.keep_with_next=True
for t in d.tables:
    for row in t.rows:
        trPr=row._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); cs.set(qn('w:val'),'true'); trPr.append(cs)
    # keep the paragraph before a table with it
for el in d.element.body.iterchildren():
    pass
body=list(d.element.body.iterchildren())
for k,el in enumerate(body):
    if el.tag==qn('w:tbl') and k>0 and body[k-1].tag==qn('w:p'):
        ppr=body[k-1].find(qn('w:pPr'))
        if ppr is None: ppr=OxmlElement('w:pPr'); body[k-1].insert(0,ppr)
        txt=''.join(t.text or '' for t in body[k-1].iter(qn('w:t')))
        if len(txt)<220 and ppr.find(qn('w:keepNext')) is None: ppr.append(OxmlElement('w:keepNext'))
# lead-ins ending with a colon stay with what follows; short paragraphs never split
for pp in d.paragraphs:
    t=pp.text.strip()
    if pp.style.name in ('Body Text','First Paragraph','Normal','Compact'):
        if t.endswith(':') and len(t)<300: pp.paragraph_format.keep_with_next=True
        if 0<len(t)<450: pp.paragraph_format.keep_together=True
        runs=[r for r in pp.runs if r.text.strip()]
        if runs and len(t)<90 and all(r.bold for r in runs): pp.paragraph_format.keep_with_next=True
    # images: keep figure paragraph with caption
d.save(f)
# --- proportional column widths ---
import math
d=Document(f)
TOTAL=9360
for t in d.tables:
    ncol=max(len(r.cells) for r in t.rows)
    lens=[0]*ncol
    for r in t.rows:
        for j,c in enumerate(r.cells[:ncol]):
            L=len(c.text); lens[j]=max(lens[j], min(L,400)) if False else lens[j]+L
    score=[math.sqrt(max(l,8)) for l in lens]
    s=sum(score); w=[max(int(TOTAL*x/s),int(TOTAL*0.095)) for x in score]
    k=TOTAL/sum(w); w=[int(x*k) for x in w]
    grid=t._tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for j,gc in enumerate(grid.findall(qn('w:gridCol'))):
            if j<ncol: gc.set(qn('w:w'),str(w[j]))
    for r in t.rows:
        for j,c in enumerate(r.cells[:ncol]):
            tcPr=c._tc.get_or_add_tcPr(); tw=OxmlElement('w:tcW'); tw.set(qn('w:w'),str(w[j])); tw.set(qn('w:type'),'dxa'); tcPr.insert(0,tw)
    tblPr=t._tbl.tblPr
    for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
    tw=OxmlElement('w:tblW'); tw.set(qn('w:w'),str(TOTAL)); tw.set(qn('w:type'),'dxa'); tblPr.append(tw)
    for e in tblPr.findall(qn('w:tblLayout')): tblPr.remove(e)
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
d.save(f)
