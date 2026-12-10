import re
p='report_v2.md'; s=open(p).read()
R=[
('subtitle: "Version 2 · Short-term event horizons, Congress and what to do now"','subtitle: "Short-term event horizons, Congress and what to do now"'),
("Version 2, 9 December 2026. AI disclosure:","AI disclosure:"),
('author: "Stephen Stretton"','author: "Stephen J. Stretton (writing in a personal capacity)"'),
('::: {custom-style="Disclosure"}\nAI disclosure:','::: {custom-style="Disclosure"}\nThe views expressed are the author\'s own and do not represent those of any institution with which he is or has been affiliated. AI disclosure:'),
("This report assesses it as of 8 December 2026.","This report assesses it as of December 2026."),
("In version 1, our central p(doom) was about 18% (plausible range 8–35%). We define it as humanity permanently losing control of its long-run future, by any route, this century. For 2027–28 alone, the chance that doom is realized is about 2.5%. The chance that a point of no return is crossed is about 7% (90% range 4–11%), rising to about 18% in a hot race. Roughly half comes from misalignment; the rest from systemic causes an obedient superintelligence would not remove: power concentration, war, misuse and gradual disempowerment. Each actor has its own reason to back the measures we propose. Together they could cut p(doom) to about 11%.",
 "Our central p(doom) is about 22% (range 10–40%). We define it as humanity permanently losing control of its long-run future, by any route, this century. Roughly half comes from misalignment; the rest from systemic causes an obedient superintelligence would not remove: power concentration, war, misuse and gradual disempowerment. Simple models understate this; we correct for mechanisms they miss, net of AI-enabled defense."),
("**Version 2 (9 December 2026)** adds the short-term view. We estimate about a 9% chance (90% range 4–26%) that a point of no return is crossed in 2027–28, and about 4% that doom is realized in those two years. Some event horizons have passed: even humanity acting together could not now push century p(doom) below about 3%. Correcting for mechanisms simple models miss, net of AI defense, raises the century estimate to about 22%. It sets out what must start small in 2027 and four laws for Congress.",
 "The next two years matter most. We put the chance that a point of no return is crossed in 2027–28 at about 9% (90% range 4–26%), rising to about 22% in a hot race, and the chance that doom is realized in those years at about 4%. Some event horizons have passed: even humanity acting together could not now push century p(doom) below about 3%. Each actor has its own reason to back the measures we propose; together they could cut p(doom) to about 13%. We set out what must start small in 2027 and four laws for Congress."),
("**Short-term metrics (added 9 December 2026)**","**Key numbers**"),
("- **A narrowly safe superintelligence is not enough.**","- **An off switch must stay affordable.** Past a soft event horizon, AI is a well-behaved utility that no one can switch off without mass harm, so the switch no longer bites (Chapter 10).\n- **A narrowly safe superintelligence is not enough.**"),
("- **Century p(doom), revised:** about **22%** (range 10–40%), up from 18%.","- **Century p(doom):** about **22%** (range 10–40%)."),
("The chapters that support these numbers are 3, 10 and 11. Version 1's figures are kept in Chapters 8 and 9 for comparison. **The four","The chapters that support these numbers are 3 and 8 to 11. **The four"),
("**Headline estimates from version 1** (subjective, decomposed in Chapters 8 and 9; the box above gives the revised figures)","**Headline estimates** (subjective, decomposed in Chapters 8 to 11)"),
(r"- **p(doom) in 2027–28 alone:** realized \~2.5%; point of no return crossed \~7% (4–11%); \~18% in a hot race. That is more than a third of the century's risk in 24 months.",
 r"- **p(doom) in 2027–28 alone:** point of no return crossed \~9% (4–26%); realized \~4%; \~22% in a hot race. That is about two-fifths of the century's risk in 24 months."),
(r"- p(doom), this century, all routes: \~18% (8–35%). Misalignment \~10%. Power concentration and disempowerment \~5%. Misuse \~2.5%. AI-triggered great-power war \~1%.",
 r"- p(doom), this century, all routes: \~22% (10–40%). Misalignment is roughly half; power concentration and disempowerment about a quarter; misuse and AI-triggered great-power war the rest."),
("derivation of century p(doom), as published in version 1. Chapter 11 revises the century figure to about 22%.","simple-model derivation of century p(doom), about 18%. Chapter 11 adjusts it to about 22%."),
("is about 10%. Our central p(doom) is about 18%.","is about 10%. The simple model's p(doom) is about 18%."),
("In this chapter: version 1’s first-pass 2027–28 estimates, revised in Chapters 10 and 11.","In this chapter: simple-model estimates for 2027–28, adjusted in Chapters 10 and 11."),
("That is more than a third of our 18% century-long risk, packed into 24 months.","That is more than a third of the simple model's 18% century risk, packed into 24 months."),
("could cut our central p(doom) from about 18% to about 11%.","could cut the simple model's p(doom) from about 18% to about 11%, or the adjusted 22% to about 13%."),
("These cuts were sized against version 1's 18%. Scaled to the revised 22% (Chapter 11),","These cuts were sized against the simple model's 18%. Scaled to the adjusted 22% (Chapter 11),"),
("- Companion report: *Systemic AI Safety: A Threat Assessment*, version 2 (9 December 2026)\n",""),
("Pages consulted between 7 and 8 December 2026.","Pages consulted between 7 and 9 December 2026."),
("**Added in version 2** (pages consulted 9 December 2026)\n",""),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:70]); s=s.replace(a,b)
import re as _r
s=_r.sub(r'- \*\*What changed from version 1:\*\*[^\n]*\n','',s)
s=s.replace('the revised 2027–28 numbers; and a revised century estimate','the adjusted 2027–28 numbers; and an adjusted century estimate')
s=s.replace('## Revised 2027–28 estimates','## Adjusted 2027–28 estimates').replace('## Revised century estimate','## Adjusted century estimate')
left=[m.start() for m in re.finditer(r'[Vv]ersion [12]|\bv[12]\b|revised',s)]
for i in left: print('LEFT:',s[max(0,i-80):i+60].replace('\n',' '))
open(p,'w').write(s)
