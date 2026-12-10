import sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
INDIGO=RGBColor(0x2B,0x2F,0x63); BLUE=RGBColor(0x0B,0x4A,0x97); INK=RGBColor(0x1D,0x22,0x30); SLATE=RGBColor(0x5B,0x64,0x75); TEAL=RGBColor(0x0A,0x5C,0x63)
src,dst,accent=sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else 'blue'
d=Document(src)
for s in d.sections:
    s.page_width=Inches(8.5); s.page_height=Inches(11)
    s.left_margin=s.right_margin=Inches(1); s.top_margin=s.bottom_margin=Inches(1)
def font(st,name,size,color=None,bold=None,italic=None):
    st.font.name=name; st.font.size=Pt(size)
    rpr=st.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ['w:ascii','w:hAnsi','w:cs','w:eastAsia']: rf.set(qn(a),name)
    for a in ['w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme']:
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    if color is not None: st.font.color.rgb=color
    if bold is not None: st.font.bold=bold
    if italic is not None: st.font.italic=italic
S0=d.styles
class _S:
    def __getitem__(self,n):
        for x in S0:
            if x.name==n: return x
        raise KeyError(n)
    def __iter__(self): return iter(S0)
    def add_style(self,*a): return S0.add_style(*a)
S=_S()
for n in ['Normal','Body Text','First Paragraph','Compact']:
    if n in [x.name for x in S]:
        font(S[n],'Georgia',10.5,INK)
        S[n].paragraph_format.space_after=Pt(5); S[n].paragraph_format.line_spacing=1.1
font(S['Compact'],'Arial',8.5,INK); S['Compact'].paragraph_format.space_after=Pt(2); S['Compact'].paragraph_format.line_spacing=1.0
for n,sz,c in [('Heading 1',20,INDIGO),('Heading 2',14,BLUE),('Heading 3',12,INDIGO)]:
    font(S[n],'Arial',sz,c,bold=True); pf=S[n].paragraph_format
    pf.space_before=Pt(18 if n!='Heading 1' else 0); pf.space_after=Pt(8); pf.keep_with_next=True
S['Heading 1'].paragraph_format.page_break_before=True
for n,sz,c,b in [('Title',28,INDIGO,True),('Subtitle',14,SLATE,False),('Author',12,INK,False),('Date',12,SLATE,False)]:
    if n in [x.name for x in S]: font(S[n],'Arial',sz,c,bold=b)
if 'TOC Heading' in [x.name for x in S]: font(S['TOC Heading'],'Arial',16,INDIGO,bold=True)
for n in ['Hyperlink']:
    if n in [x.name for x in S]: S[n].font.color.rgb=BLUE
font(S['Image Caption'],'Arial',8.5,SLATE,italic=True) if 'Image Caption' in [x.name for x in S] else None
def shade(st,fill,border=None):
    ppr=st.element.get_or_add_pPr()
    shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),fill); ppr.append(shd)
    if border:
        pb=OxmlElement('w:pBdr')
        for side in ['left']:
            e=OxmlElement(f'w:{side}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'24'); e.set(qn('w:space'),'6'); e.set(qn('w:color'),border); pb.append(e)
        ppr.append(pb)
for name,fill,border,fnt,sz,col,it in [('Signpost','E3F0FC','0B4A97','Arial',9.5,INK,True),('Box','FFF6E8','E59A2F','Georgia',10.5,INK,False),('Disclosure','F2F4F7','5B6475','Arial',9,SLATE,True)]:
    st=S.add_style(name,WD_STYLE_TYPE.PARAGRAPH); st.base_style=S['Normal']
    font(st,fnt,sz,col,italic=it); shade(st,fill,border)
    st.paragraph_format.left_indent=Cm(0.3); st.paragraph_format.right_indent=Cm(0.3); st.paragraph_format.space_after=Pt(4)
from docx.enum.text import WD_ALIGN_PARAGRAPH
eq=S.add_style('Equation',WD_STYLE_TYPE.PARAGRAPH); eq.base_style=S['Normal']; eq.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER; eq.paragraph_format.space_before=Pt(6); eq.paragraph_format.space_after=Pt(8); eq.paragraph_format.keep_together=True
pi=S.add_style('PartIntro',WD_STYLE_TYPE.PARAGRAPH); pi.base_style=S['Normal']; font(pi,'Georgia',12,SLATE,italic=True); pi.paragraph_format.space_after=Pt(18)
for n in ['Normal','Body Text','First Paragraph','Compact','Box','Signpost','Disclosure']:
    try:
        st=S[n]; st.paragraph_format.widow_control=True
    except KeyError: pass
for n in ['Figure','Captioned Figure']:
    try: S[n].paragraph_format.keep_with_next=True
    except KeyError: pass
for n in ['Signpost']:
    S[n].paragraph_format.keep_with_next=True
font(S['Title'],'Arial',24,INDIGO,bold=True); S['Title'].paragraph_format.space_before=Pt(0); S['Title'].paragraph_format.space_after=Pt(4)
font(S['Subtitle'],'Arial',12,SLATE); S['Subtitle'].paragraph_format.space_after=Pt(4)
font(S['Author'],'Arial',10.5,INK); font(S['Date'],'Arial',10.5,SLATE)
for n in ['Title','Subtitle','Author','Date']: S[n].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
d.save(dst)
