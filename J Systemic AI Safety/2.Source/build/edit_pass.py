import re
p='report_v2.md'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:70]); s=s.replace(a,b)

# ---------- 1. Executive summary, proposals up front ----------
i=s.index('# Executive summary'); j=s.index('# How to read this report')
old=s[i:j]
def grab(start,end):
    a=old.index(start); b=old.index(end,a); return old[a:b].strip()
where=grab('**Where we are**','**What it means**')
means=grab('**What it means**','**Headline estimates')
dec=grab('**Decisions for the next few weeks**','\n\n\n') if '\n\n\n' in old[old.index('**Decisions'):] else old[old.index('**Decisions'):].strip()
dec=dec.replace('**Decisions for the next few weeks**','**Executive decisions for the next few weeks**')
box_items=grab('- **p(doom) in 2027–28, central:**','The chapters that support')
box_items=box_items.replace('- **Century p(doom):** about **22%** (range 10–40%).',
 '- **Century p(doom):** about **22%** (range 10–40%). Roughly half is misalignment; a quarter is power concentration and disempowerment; the rest is misuse and AI-triggered war.')
box_items+='\n- **Near-term events:** AI already materially speeds up AI R&D at a frontier lab (about 95%). An AI trains a better successor with little human input: about 20% by end-2027, 45% by end-2028. A state credibly steals frontier weights by end-2027: about 25%.'
new=f'''# Executive summary

**Bottom line: the intelligence explosion has entered its early, measurable phase, and the next 12–24 months decide whether it is governed.** A safe model does not mean a safe society. Most of the systemic risk sits in who controls these systems, how fast they spread, and whether anyone can still stop them.

::: {{custom-style="Box"}}
**Key numbers**

{box_items}

The chapters that support these numbers are 3 and 8 to 11.
:::

**What we propose**

**Congress should pass four laws in 2027 (Chapter 18).** Each serves the interests of the actors who must carry it out.

1. **Make it possible to say stop.** An AI Emergency Response Act: incident reporting within 24–72 hours, shutdown capability under federal emergency authority, and tested non-AI fallbacks so that shutdown stays affordable. January–March 2027.
2. **Put independent eyes inside the frontier.** A Frontier Oversight Act: licensed and embedded evaluators, notice before internal deployment, a 60–90-day wait before a new model improves the next, testing before open-weight release, and a funded CAISI. By mid-2027.
3. **Secure the crown jewels and the bio front.** In the FY2028 defense authorization: RAND security level 4 within 12 months, chip location verification, DNA-synthesis screening, and human control of nuclear launch in statute.
4. **Fund the seeds that must grow.** About $1–3 billion a year at full size for biosurveillance, infrastructure defense, verification and a US–China technical channel, plus a US mandate for the Geneva summit in June 2027.

{dec}

{where}

{means}

'''
s=s[:i]+new+s[j:]

# ---------- 2. Chapter 3 lead ----------
rep(" The short answer: a great deal has already happened, and much of it cannot be undone.","")
rep("The best way to see what has already happened is to imagine that every frontier lab stopped training new models on 8 December 2026 and never started again. That never-happens world tells us how much risk and change is already baked in.",
    "**A great deal has already happened, and much of it cannot be undone.** To see how much, imagine that every frontier lab stopped training new models on 8 December 2026 and never started again. That world shows how much risk and change is already baked in.")

# ---------- 3. Chapter 9: drop horizon table duplicated in Chapter 11 ----------
a=s.index('## Loss of control has several event horizons'); b=s.index('## How we built the numbers')
s=s[:a]+s[b:]
rep("In a hot race the point-of-no-return figure rises to about 18%.",
    "In a hot race the point-of-no-return figure rises to about 18%. Loss of control is a series of thresholds, not one moment; Chapter 10 sets them out.")  # becomes Chapter 11 after swap

# ---------- 4. Chapter 17: self-standing, no author-specific material ----------
rep("a six-week plan for a Washington-based economist","a six-week plan for a Washington-based professional")
rep("## A six-week plan for a Washington-based economist","## A six-week plan for a Washington-based professional")
rep("This section is written for the author, an economist at an international financial institution based in Washington. It generalizes to others in similar roles.",
    "**The plan is written for a policy professional in Washington, such as an economist at an international organization.** It adapts to other roles.")
rep("**First, a caveat.** World Bank staff are bound by staff rules on outside activities, public statements and political activity. Anything below should be done in a personal capacity, after checking with the Ethics and Business Conduct office, and never on Bank time or letterhead.",
    "**Check your institution's rules first.** Staff of international organizations and federal employees face rules on outside activities, public statements and political activity. Act in a personal capacity, after checking with your ethics office, and never on your employer's time or letterhead.")
rep("Raising it inside the Bank through proper channels","Raising it inside one's own institution through proper channels")
rep("Draw on Chapters 2, 9 and 10.","Draw on Chapters 2 and 9 to 11.")

# ---------- 5. Swap Chapter 10 <-> 11 references (outside How-to and Part I pages) ----------
h1=s.index('# How to read this report'); h2=s.index('# 1. Framing')
mid=s[h1:h2]; rest=s[:h1]+'@@MID@@'+s[h2:]
rest=rest.replace('Chapter 10','@@C10@@').replace('Chapter 11','Chapter 10').replace('@@C10@@','Chapter 11')
s=rest.replace('@@MID@@',mid)
rep("Chapters 10 and 11","Chapters 10 and 11",cnt=s.count("Chapters 10 and 11"))
rep("Chapter 10 sets them out.","Chapter 11 sets them out.") if "Chapter 10 sets them out." in s else None

open(p,'w').write(s)
print('edit pass ok')
# ---------- 6. Key numbers: core first ----------
s=open(p).read()
m=re.search(r'^- \*\*Century p\(doom\):\*\*.*\n',s,re.M); cen=m.group(0); s=s.replace(cen,'',1)
k=s.index('- **Locked in already:**'); s=s[:k]+cen+s[k:]
open(p,'w').write(s)
# ---------- 7. Key-message leads (WB style) ----------
s=open(p).read()
R=[
("We use five layers. Each can fail on its own, and failures cascade upward.",
 "**We assess AI risk in five layers; each can fail on its own, and failures cascade upward.**"),
("Narrow safety work mostly targets layer 1 and part of layer 3. This report weights all five.",
 "**Narrow safety work mostly targets layer 1 and part of layer 3; this report weights all five.**"),
("Estimates of the US–China gap differ by method.",
 "**China trails by three to eight months, and part of its catch-up is borrowed.** Estimates of the gap differ by method."),
("The implications are serious. Public benchmarks now trail the true frontier by an unknown margin. Our estimate is 3–9 months.",
 "**Governments that track only public releases are watching a lagging indicator.** Public benchmarks now trail the true frontier by an unknown margin; our estimate is 3–9 months."),
(" Governments that track only public releases are watching a lagging indicator. Rival intelligence services know this.",
 " Rival intelligence services know this."),
("Suppose all frontier progress stopped today, permanently. We estimate century p(doom) would still be about **2–4%**. Three sources would remain:",
 "**Even if all frontier progress stopped today, century p(doom) would still be about 2–4%.** Three sources would remain:"),
("Had progress stopped at the end of 2024, we would put the figure at about 1%. So roughly **two points of unavoidable risk were added in 2025–26 alone.**",
 "**Roughly two points of unavoidable risk were added in 2025–26 alone.** Had progress stopped at the end of 2024, we would put the figure at about 1%."),
("METR's 50% time horizon is the length of task, in skilled-human hours, that an agent completes half the time. Its doubling time has fallen in steps.",
 "**The doubling time of agent capability has fallen in steps.** METR's 50% time horizon is the length of task, in skilled-human hours, that an agent completes half the time."),
("Public frontier models now reach horizons of up to about 27 hours on verifiable tasks. METR also finds no clear acceleration on its broader capability index across all public models. It flags lab-specific slope changes as sensitive to method. So the signal is real but noisy, and strongest where feedback is fast.",
 "**The signal is real but noisy, and strongest where feedback is fast.** Public frontier models now reach horizons of up to about 27 hours on verifiable tasks. METR finds no clear acceleration on its broader capability index across all public models, and flags lab-specific slope changes as sensitive to method."),
("Let S be effective research capability",
 "**When AIs do the research, progress feeds on itself.** Let S be effective research capability"),
("METR gives a useful exchange rate.",
 "**Fields with costly feedback lag mathematics by months to years.** METR gives a useful exchange rate."),
("Altruism is not needed to explain it, and should not be assumed. Four interests do the work.",
 "**Four interests, not altruism, explain why labs restrain themselves.**"),
("Whether \"RSI within a year\" happens depends on the definition.",
 "**Weak RSI is already here; a full intelligence explosion starting by end-2027 is about 10% likely.** Whether \"RSI within a year\" happens depends on the definition."),
("The chance that doom actually happens in 2027–28 is about 2.5%. The chance that the world crosses a point of no return in those two years is about 7%, even if the harm lands later. That is more than a third of the simple model's 18% century risk, packed into 24 months.",
 "**The simple model puts the chance of crossing a point of no return in 2027–28 at about 7%, even if the harm lands later.** That is more than a third of its 18% century risk, packed into 24 months. The chance that doom actually happens in those two years is about 2.5%."),
("We add power-concentration lock-in (about 1.5%), and misuse and war set in motion (about 0.8%). Combined, that gives a central point-of-no-return estimate of 5.7%.",
 "**Adding lock-in, misuse and war gives a central point-of-no-return estimate of 5.7%.** Power-concentration lock-in adds about 1.5%, and misuse and war set in motion about 0.8%."),
("The simple model in Chapter 9 multiplies a chain of probabilities: an automated researcher arrives, it is misaligned, and oversight fails. Chains like this understate risk for three structural reasons.",
 "**Chains of probabilities like the simple model in Chapter 9 understate risk for three structural reasons.** The model multiplies a chain: an automated researcher arrives, it is misaligned, and oversight fails."),
("There are also real forces pushing the other way. The largest is that AI is a defensive technology too. We model both sides.",
 "**Real forces push the other way, above all AI's use in defense.** We model both sides."),
("Applying the same net adjustment to the century estimate in Chapter 8 raises it from about 18% to about **22%** (range 10–40%).",
 "**Applying the same net adjustment to the century estimate in Chapter 8 raises it from about 18% to about 22% (range 10–40%).**"),
("The refinement: an event horizon in AI is **relative to an actor.**",
 "**The refinement: an event horizon in AI is relative to an actor.**"),
("Let a be an actor, such as a lab, a government or a coalition.",
 "**An actor has passed its event horizon when even its best feasible policy cannot hold risk below a tolerance.** Let a be an actor, such as a lab, a government or a coalition."),
("The minimum on the left is that actor's **floor**: the lowest p(doom) it can reach on its own.",
 "**The minimum on the left is that actor's floor: the lowest p(doom) it can reach on its own.**"),
("A reviewer of this report made a point the hard horizons miss. Past the event horizon may look prosaic.",
 "**The event horizon may look prosaic: a well-behaved AI that has become too vital to switch off.** A reviewer of this report made this point, which the hard horizons miss."),
("The pattern is clear. **The likeliest","**The likeliest"),
("The list below synthesizes the bills, the lab chiefs' proposals and NGO recommendations, together with this report's analysis.",
 "**Sixteen provisions recur across the bills, the lab chiefs' proposals and the NGOs' recommendations.** The list adds this report's analysis."),
("The 45% chance of a federal frontier-AI law in 2027 shown in Chapter 8 counts any of these routes, including defense-bill provisions. The figures roughly double in a world where a major AI incident occurs. That is not a reason to wait for one, but it is a reason to have the text ready.",
 "**A major AI incident would roughly double these odds.** The 45% chance of a federal frontier-AI law in 2027 shown in Chapter 8 counts any of these routes, including defense-bill provisions. That is not a reason to wait for an incident, but it is a reason to have the text ready."),
("The working assumption is therefore simple. **Any system","**Any system"),
("Taken together, the measures below could cut the simple model's p(doom) from about 18% to about 11%, or the adjusted 22% to about 13%.","Taken together, the measures below could cut p(doom) from about 22% to about 13%."),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:80]); s=s.replace(a,b)
open(p,'w').write(s)
print('leads ok')
R2=[
("even humanity acting together could not now push century p(doom) below about 3%. That floor comes from capability that has already spread. By end-2028 the median floor rises to about 4.6%, and there is a 44% chance it exceeds 5%.",
 "even humanity acting together could not now push century p(doom) below about 3%, because capability has already spread. By end-2028 the median floor rises to about 4.6%."),
("there is about a 50% chance the US acting alone has already lost the ability to hold century p(doom) under 10%. For a single lab acting alone the figure is about 88%. Only a US–China coalition, or wider, still holds that power with high probability, falling to about 80% by end-2028.",
 "there is about a 50% chance the US acting alone has already lost the power to hold century p(doom) under 10%; for a single lab, about 88%. Only a US–China coalition clearly keeps that power."),
("3. Use the January 2027 Anthropic restart checkpoint and the new Congress to put conditional pacing into law: if-then capability thresholds, embedded evaluators, and notice before internal deployment.",
 "3. Use the January 2027 Anthropic restart and the new Congress to put conditional pacing into law."),
("Anthropic pushed its next pretraining run to January 2027 at the earliest. OpenAI paused its top training in September and resumed on 1 October. The White House frames AI as a race to win. The US and China opened an AI incident channel but nothing binding.",
 "Anthropic delayed its next pretraining run to January 2027; OpenAI paused for about a week. The White House frames AI as a race to win, and the US–China incident channel binds no one."),
("Agents beat skilled humans at well-specified work but lack research taste. Whether that gap closes in 2027 or holds for years decides between a fast and a slow takeoff. Our central estimate is that it closes for machine-learning research in late 2027 to 2028.",
 "Agents beat skilled humans at well-specified work but lack research taste. We expect that gap to close for machine-learning research in late 2027 to 2028; if it holds, takeoff is slow."),
("Leading labs are reported at or just below RAND security level 3. That is short of protection against a determined state. A stolen frontier model erases the US lead overnight and feeds every misuse channel.",
 "Leading labs sit at or just below RAND security level 3, short of protection against a determined state. A stolen frontier model erases the US lead overnight."),
(" In December, unreleased models found mathematical weaknesses in deployed cryptography.\n",
 "\n"),
("**Congress should pass four laws in 2027 (Chapter 18).** Each serves the interests of the actors who must carry it out.",
 "**Congress should pass four laws in 2027 (Chapter 18).**"),
]
for a,b in R2:
    n=s.count(a); assert n==1,(n,a[:80]); s=s.replace(a,b)
open(p,'w').write(s)

