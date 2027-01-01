"""For a machine whose LibreOffice has no Math module: writes a copy of the note with display equations as pictures, used for the PDF only.
python3 pdf_equations.py ../PolicyCrediting.qmd <output.qmd> <picture folder>"""
import re, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
src, out, d = sys.argv[1:4]; n = [0]; plt.rcParams['mathtext.fontset'] = 'stix'
def pic(m):
    n[0] += 1; e = ' '.join(m.group(1).split()).replace('\\text{', '\\mathrm{').replace('\\;', '\\ '); f = plt.figure(figsize=(.1, .1)); f.text(0, 0, f'${e}$', fontsize=12)
    p = f'{d}/eq{n[0]}.png'; f.savefig(p, dpi=300, bbox_inches='tight', pad_inches=.03); plt.close(f); return f'![]({p})\\ '
t = re.sub(r'\$\$\n(.*?)\n\$\$', pic, open(src, encoding='utf-8').read(), flags=re.S); open(out, 'w', encoding='utf-8').write(t); print(n[0], 'equations')
