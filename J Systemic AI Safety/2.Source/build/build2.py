import re
orig=open('orig.md').read().split('\n')
# drop title + byline
body='\n'.join(orig[4:])
# latex blocks -> display math
body=re.sub(r'```latex\n(.*?)\n```', lambda m: '$$'+m.group(1)+'$$', body, flags=re.S)
body=body.replace("&#91;embedded content: Authors' subjective estimates, 8 December 2026, built from the evidence in this report\\]",
 "![Near-term event probabilities: central estimate and plausible range.](fig/fig1_nearterm.png){width=100%}")
body=body.replace("&#91;embedded content: Authors' model, 8 December 2026; takeover timing and lethality shares do not move this measure\\]",
 "![Sensitivity of the 2027–28 point-of-no-return estimate (simple model).](fig/fig2_tornado.png){width=100%}")
# split into ## sections
secs=re.split(r'\n(?=## )', '\n'+body)
d={}
order=[]
for s in secs:
    s=s.strip('\n')
    if not s: continue
    title=s.split('\n')[0][3:].strip()
    d[title]=s; order.append(title)
print(order)
def chap(title,num,sign=None,newtitle=None):
    s=d[title]; lines=s.split('\n')
    head='# '+(f'{num}. ' if num else '')+(newtitle or title)
    rest='\n'.join(lines[1:])
    rest=re.sub(r'^### ', '## ', rest, flags=re.M)
    sp=f'\n\n::: {{custom-style="Signpost"}}\n{sign}\n:::\n' if sign else ''
    return head+sp+'\n'+rest
P=lambda f: open('parts/'+f).read()
sig={
'Framing: from safe models to a safe system':'In this chapter: the five layers of AI risk, and why a narrowly safe superintelligence still leaves society exposed.',
'Current status, December 2026':'In this chapter: who leads and by how much, why labs hold back their best models, whether recursive self-improvement has begun, and the incident log for 2026.',
'Dynamics: exponential, super-exponential or hyperbolic?':'In this chapter: whether capability growth is exponential or faster, a simple growth model, the three phases of an intelligence explosion, and when other fields catch up with mathematics.',
'Projections versus scenarios: what the main authors say':'In this chapter: what the main authors predict, how 2026 scored them, and our scenario set to 2030.',
'Actor incentives and the security competition':'In this chapter: what each actor wants, why labs restrain themselves at all, and the shape of the US–China security competition.',
'Threat register':'In this chapter: fifteen threats rated by likelihood and severity, and how they combine.',
'Probability estimates':'In this chapter: near-term event probabilities and the derivation of century p(doom), as published in version 1. Chapter 11 revises the century figure to about 22%.',
'The next two years: p(doom) in 2027–28':'In this chapter: version 1’s first-pass 2027–28 estimates, revised in Chapters 10 and 11.',
"Options that reduce p(doom) and serve each actor's interests":'In this chapter: eight measures each actor has its own reason to back, and what will not work. Chapters 13 to 18 turn these into seeds to start in 2027, international, congressional and individual action, and four central recommendations.',
'Further issues and open questions':'In this chapter: issues outside the threat register that could shift the estimates, and open questions for collection and research.'}
out=[]
out.append(P('disclosure.md'))
ab=d['Abstract'].replace('## Abstract','# Abstract')
ab+="\n\n**Version 2 (9 December 2026)** adds the short-term view. We estimate about a 9% chance (90% range 4–26%) that a point of no return is crossed in 2027–28, and about 4% that doom is realized in those two years. Some event horizons have passed: even humanity acting together could not now push century p(doom) below about 3%. Correcting for mechanisms that simple models leave out, net of AI-enabled defense, raises the century estimate to about 22%. It also sets out what must start small in 2027 and four recommendations for Congress."
out.append(ab)
ex=d['Executive summary'].replace('## Executive summary','# Executive summary\n\n'+P('exec_update.md'))
out.append(ex)
out.append(P('howto.md'))
out.append(P('part1.md'))
seq1=[('Framing: from safe models to a safe system',1),('Current status, December 2026',2),('NEW','ch03_counterfactual.md'),
('Dynamics: exponential, super-exponential or hyperbolic?',4),('Projections versus scenarios: what the main authors say',5),('Actor incentives and the security competition',6),
('Threat register',7),('Probability estimates',8),('The next two years: p(doom) in 2027–28',9),('NEW','ch11_missing.md'),('NEW','ch10_horizons.md')]
seq2=[("Options that reduce p(doom) and serve each actor's interests",12),('NEW','ch13_seeds.md'),('NEW','ch13_international.md'),('NEW','ch14_chiefs.md'),('NEW','ch15_congress.md'),('NEW','ch16_individuals.md'),('NEW','ch18_recs.md')]
for t,f in seq1:
    out.append(P(f) if t=='NEW' else chap(t,f,sig[t]))
out.append(P('part2.md'))
for t,f in seq2:
    out.append(P(f) if t=='NEW' else chap(t,f,sig[t]))
out.append(P('annex.md'))
fi=chap('Further issues and open questions',None,sig['Further issues and open questions']).replace('# Further issues and open questions','# Annex A. Further issues and open questions')
out.append(fi)
out.append(P('appendix.md'))
out.append(P('annexC.md'))
out.append(P('annexD.md'))
src=d['Sources'].replace('## Sources','# Sources')
src+='\n\n'+P('sources_add.md')
out.append(src)
meta='---\ntitle: "Systemic AI Safety: A Threat Assessment"\nsubtitle: "Version 2 · Short-term event horizons, Congress and what to do now"\nauthor: "Stephen Stretton"\ndate: "9 December 2026"\n---\n\n'
md=meta+'\n\n'.join(out)
md=md.replace('fig/fig4_agency.png)','fig/fig4_agency.png){width=100%}').replace('fig/fig3_adjusted.png)','fig/fig3_adjusted.png){width=100%}').replace('fig/fig5_path.png)','fig/fig5_path.png){width=100%}')
open('report_v2.md','w').write(md)
print(len(md.split()),'words')
