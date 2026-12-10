import sys
p='report_v2.md'; s=open(p).read()
R=[
# 1 exec box: central vs median, hot race, bio range
("about **9%** chance that a point of no return is crossed (90% range 4–26%).",
 "about **9%** chance that a point of no return is crossed (90% range 4–26%; Monte Carlo median 7%, mean 10%). About **22%** in a hot race."),
("Expert-level bio uplift in open or stolen weights is about 55% likely by end-2027 and 75% by end-2028.",
 "Expert-level bio uplift in open or stolen weights is about 55% likely by end-2027 and 75–85% by end-2028."),
# 2 label v1 headline estimates
("**Headline estimates** (subjective, decomposed in the probability section)",
 "**Headline estimates from version 1** (subjective, decomposed in Chapters 8 and 9; the box above gives the revised figures)"),
# 3 ambiguous decision 5
("bio-misuse cooperation. Keep export controls off the table.",
 "bio-misuse cooperation. Keep export controls out of these talks."),
# 4 abstract v1 paragraph labelled; package scaled
("Our central p(doom) is about 18% (plausible range 8–35%). We define it",
 "In version 1, our central p(doom) was about 18% (plausible range 8–35%). We define it"),
("Together they could cut p(doom) to about 11%.",
 "Together they could cut p(doom) to about 11%."),
("Correcting for mechanisms that simple models leave out, net of AI-enabled defense, raises the century estimate to about 22%. It also sets out what must start small in 2027 and four recommendations for Congress.",
 "Correcting for mechanisms simple models miss, net of AI defense, raises the century estimate to about 22%. It sets out what must start small in 2027 and four laws for Congress."),
("Roughly half comes from misalignment. The other half comes from systemic causes that a narrowly safe, obedient superintelligence would not remove: power concentration, war, misuse and gradual disempowerment. We set out a package of measures that each actor has its own reason to back.",
 "Roughly half comes from misalignment; the rest from systemic causes an obedient superintelligence would not remove: power concentration, war, misuse and gradual disempowerment. Each actor has its own reason to back the measures we propose."),
# 5 ch12 package vs revised baseline
("The package total of about 7 points is our discounted sum.",
 "The package total of about 7 points is our discounted sum. These cuts were sized against version 1's 18%. Scaled to the revised 22% (Chapter 11), the package is worth about 8–9 points and leaves p(doom) near 13%."),
# 6 Congress facts
("- **Majorities:** Democrats take both chambers in January.",
 "- **Majorities:** Democrats take both chambers in January, with a 56–44 Senate. Chuck Schumer won the vote to return as majority leader on 1 December. An override of a veto would still need about eleven Republican senators."),
("- **Republican openings:** Senate Majority Leader John Thune has",
 "- **Republican openings:** outgoing Senate Majority Leader John Thune has"),
# 7 rec 2 open weights; rec 3 timing
("and require labs to report the share of R&D their AI leads. Fund CAISI.",
 "and require labs to report the share of R&D their AI leads. Before open weights above a set capability threshold are released, require bio and cyber evaluation by the licensed evaluators. Fund CAISI."),
("Require RAND security level 4 for frontier weights and agents now, rising to level 5.",
 "Require RAND security level 4 for frontier weights and agents within 12 months, rising to level 5 for the next frontier."),
# 8 annex C self-references
("The main report finds frontier cyber capability","Chapter 10 finds frontier cyber capability"),
("(main report, Chapter 16, provision 12)","(Chapter 16, provision 12)"),
("(main report, Chapter 12)","(Chapter 12)"),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:60]); s=s.replace(a,b)
open(p,'w').write(s)
print('applied',len(R))
s=open(p).read()
i=s.index('# Annex C.'); j=s.index('# Sources',i)
c=s[i:j].replace('The main report','This report').replace('the main report','this report').replace('Security to RAND security level 4 now','Security to RAND security level 4 within 12 months')
s=s[:i]+c+s[j:]
s=s.replace("\n# Sources\n","\n# Sources\n",1)
open(p,'w').write(s)
