---
title: "Shrinking the Target"
subtitle: "How a society can reduce its attack surface when hostile actors use AI against it"
author: "Stephen Stretton"
date: "9 December 2026"
---

::: {custom-style="Disclosure"}
AI disclosure: this paper was researched and drafted with substantial help from AI (Claude). It is a policy paper; it deliberately gives no technical detail that would help an attacker. Estimates are the author's judgments.
:::

# Summary

**Assume the adversary's AI is capable, uncontrolled and hostile, and design society so that it still works.** The companion report, *Systemic AI Safety: A Threat Assessment*, finds frontier cyber capability has already spread beyond control, with bio likely to follow in 2027. The answer to locked-in risk is a society that offers a smaller target and fails gracefully.

Defense has three parts:

1. **Reduce what is reachable:** disconnect what need not be connected; segment the rest.
2. **Reduce what is exploitable:** use AI defensively to find and fix flaws first.
3. **Reduce the consequences:** keep manual and analogue fallbacks, so an attack is an inconvenience, not a catastrophe.

**Ten priorities for the next 24 months**

1. Give every critical sector a tested **manual mode** and drill it yearly.
2. Build **sector circuit breakers** that can isolate the grid, water, payments and health systems from the wider internet within minutes. Prefer these to national "internet kill switches".
3. Keep **offline, immutable backups** of the records society runs on: land, identity, health, payments and legal.
4. Keep **human, analogue control at irreversible points:** nuclear command, grid black start, dam and chemical-plant safety systems, and lethal weapons.
5. Mandate **DNA-synthesis screening** and fund early-warning biosurveillance and medical countermeasure stockpiles.
6. Run **AI-driven vulnerability hunting** across critical infrastructure now; the patch window is months.
7. Require **engineered, tested shutdown** at frontier AI facilities: physical power isolation, remote-isolated disconnection and cryptographic erasure of model weights, under federal authority.
8. Fund **paper-based fallbacks** for elections, cash payments and emergency communications.
9. Teach **verification habits** for a deepfake world: callbacks, code words and trusted channels.
10. Exercise the whole system in **national drills** that assume AI-enabled attacks on several sectors at once. Estimated cost: 0.1–0.5% of critical-sector operating budgets.


# 1. The assumption: a hostile AI environment

::: {custom-style="Signpost"}
In this chapter: who the adversaries are and why their AI should be assumed capable and unconstrained.
:::

Planning should assume four kinds of adversary, each with access to capable AI.

| Adversary | Likely AI capability | Main aims | Constraint on them |
| --- | --- | --- | --- |
| Hostile states | Frontier or near-frontier, including stolen or distilled models | Espionage, sabotage, coercion, disruption in a crisis | Deterrence; fear of escalation |
| Organized crime | Open-weight models months behind the frontier, run offline | Extortion, fraud, ransomware | Profit motive; law enforcement |
| Terrorists and nihilists | Open-weight and jailbroken models | Mass harm, attention | Few; mainly capability and detection |
| Misaligned AI agents | Whatever they are built on, plus any resources they acquire | Pursuit of unintended goals, including acquiring resources and avoiding shutdown | Containment and monitoring |

Three features make this different from past threats.

- **Speed.** AI finds and chains vulnerabilities in hours. The UK's National Cyber Security Centre describes frontier models already [helping identify zero days in widely used software](https://www.ncsc.gov.uk/sites/default/files/2026-05/Why-cyber-defenders-need-to-be-ready-for-frontier-AI.pdf). Human-paced defense cannot keep up.
- **Scale.** One operator can run thousands of agents. Attacks that once needed a state can be mounted by a small group.
- **Offline capability.** Models running on local hardware leave no trace with any provider. Monitoring at the model provider is no defense against them.

The working assumption is therefore simple. **Any system reachable from the internet, and any person reachable by message, will be probed continuously by capable AI.**

# 2. Thinking about the threat surface

::: {custom-style="Signpost"}
In this chapter: a simple way to measure the threat surface, the main entry points, and why planning should start from consequences.
:::

A useful working definition:

$$\text{Threat surface} = \text{Reachable} \times \text{Exploitable} \times \text{Consequential}$$

Each factor can be cut on its own. Air gaps cut reachability; patching and memory-safe code cut exploitability; manual fallbacks cut consequence. Because the factors multiply, halving each cuts the surface by seven-eighths.

## Entry points

| Entry point | Example of AI-enabled attack | Primary defense |
| --- | --- | --- |
| Networks and connected devices | Automated discovery and chaining of flaws across an organization | Segmentation, isolation, AI-driven patching |
| Software supply chain | Malicious code slipped into widely used libraries or AI-written code | Provenance, reproducible builds, memory-safe rewrites |
| Identity and access | Credential theft at scale; voice and video impersonation of executives | Hardware keys, callbacks, least privilege |
| People | Personalized persuasion and fraud; recruitment of insiders | Verification habits, insider programs, culture |
| Physical and industrial control | Manipulation of control systems in grids, water, chemicals | Engineered safety interlocks that do not depend on software |
| Biology | AI-assisted design and acquisition of dangerous agents | Synthesis screening, biosurveillance, countermeasures |
| Finance | Market manipulation; fraud; attacks on payment systems | Circuit breakers, offline settlement capacity, cash |
| Information | Floods of synthetic media in a crisis or election | Provenance, trusted channels, paper audit trails |
| AI dependency itself | Organizations that can no longer function without AI agents that may be compromised or withdrawn | Keep human skills; keep non-AI procedures |

## Start from consequences

The most useful planning method starts at the end, not the beginning. It asks: what must never fail, and what would it take to make it fail? This is the logic of consequence-driven, cyber-informed engineering developed at US national laboratories (from the author's general knowledge). For each critical function:

1. Identify the few failures that would be catastrophic, such as the loss of the grid for weeks, contamination of water, or the loss of payment records.
2. Trace the digital paths that could cause them.
3. Cut those paths, or add a non-digital safeguard that works even if every computer is compromised.

# 3. Eight design principles

::: {custom-style="Signpost"}
In this chapter: the principles that run through every sector measure that follows.
:::

1. **Disconnect by default.** Connect only what must be connected. Every connection is a door.
2. **Fail gracefully.** Design systems to degrade to a slower, simpler mode rather than stop.
3. **Keep a manual mode.** Every critical function needs a way to run without software for days or weeks, and people trained to run it.
4. **Avoid monoculture.** If every bank, hospital and utility uses the same AI model, one flaw is everyone's flaw. Diversity of vendors and methods limits common-mode failure.
5. **Keep humans at irreversible points.** Wherever an action cannot be undone, such as launching a weapon, opening a floodgate or deleting a record, require a human decision through a channel the AI does not control.
6. **Verify with physics, not software.** Safety interlocks that are mechanical or hard-wired cannot be hacked. Pressure-relief valves do not run code.
7. **Use AI for defense at scale.** Attackers will use AI; defenders must use it faster. The patch window is now measured in months.
8. **Rehearse.** A fallback that has never been used will not work. Drill manual modes as fire drills are drilled.

# 4. Sector by sector

::: {custom-style="Signpost"}
In this chapter: for each critical sector, the most dangerous failure, the fallback, the circuit breaker and a rough judgment of cost.
:::

| Sector | Most dangerous failure | Analogue or offline fallback | Circuit breaker | Cost and feasibility |
| --- | --- | --- | --- | --- |
| Electric power | Grid down for weeks; damaged transformers | Manual switching; local islands that can black-start; hard-wired protection relays | Isolate control networks from the internet and from each other | Moderate; utilities already do some of this |
| Water and wastewater | Contamination or loss of pressure | Manual chemical dosing; gravity storage; paper logs | Isolate treatment control from remote access | Low to moderate; many small utilities lack staff |
| Telecommunications | Loss of mobile and internet service | Landlines, high-frequency radio, satellite phones for emergency services | Segment core networks; protect timing and routing | Moderate |
| Finance and payments | Payment systems frozen; records corrupted | Cash; offline card authorization; paper ledgers for essentials; immutable backups | Market circuit breakers; payment isolation | Moderate; cash access is a policy choice |
| Health | Hospital systems encrypted; device tampering | Paper records and orders; manual dispensing; standalone devices | Isolate clinical devices and records | Moderate; drills needed |
| Food and logistics | Supply chains stall | Paper manifests; local stocks; manual dispatch | Isolate warehouse and port control | Moderate |
| Elections | Results doubted or altered | Paper ballots with audits; hand counts | Keep tabulation offline | Low; many states already do this |
| Government identity and records | Records corrupted or held for ransom | Offline immutable copies; paper originals for land and identity | Isolate core registries | Low to moderate |
| Defense and nuclear command | Blinded or spoofed command links; AI-driven escalation | Analogue and redundant command channels; human decision on launch | Physical separation of nuclear command from general networks | High priority; partly classified |
| Biosecurity | AI-assisted creation of a dangerous pathogen | Not applicable; defense is detection and response | Synthesis screening; lab access controls | Moderate; screening mandate needed |
| Information and media | Synthetic floods during a crisis | Trusted broadcast channels; pre-agreed emergency messages | Provenance standards; platform crisis protocols | Low to moderate |

## Notes on three sectors

**Power is the keystone.** Almost everything else depends on electricity. Grid operators should be able to split the grid into islands that run and restart without any network, and should keep physical protection relays that cannot be reprogrammed remotely. Ukraine's experience under attack shows grids can be run under sustained assault, with skilled crews and manual operation.

**Nuclear command is the highest-stakes system.** The main report notes that AI cryptanalysis may cast doubt on the privacy of command links. The answer is redundancy across physically different channels, human decision at every irreversible step, and no AI authority over launch. These should be in statute (main report, Chapter 16, provision 12).

**Biosecurity cannot rely on disconnection.** Here the defenses are synthesis screening, early detection, rapid diagnostics and stockpiles of medical countermeasures. The main report finds bio proliferation the most urgent threshold of 2027.

# 5. Connectivity kill switches

::: {custom-style="Signpost"}
In this chapter: what a connectivity kill switch could be, the risks of getting it wrong, and the design rules that make it safe.
:::

**Build circuit breakers, not a single national off-switch.** A national internet shutdown would do great harm and is the tool authoritarian governments reach for. What a democracy needs is the ability to isolate specific critical systems quickly, under clear legal authority, for a limited time.

## Levels of disconnection

| Level | What it does | Who decides | Example use |
| --- | --- | --- | --- |
| Device | Cuts a machine or controller from the network | Operator | Suspected compromise of one system |
| Enterprise | Isolates an organization's critical network | Organization, with regulator notice | Ransomware spreading inside a hospital |
| Sector | Islands a whole sector's control systems from the internet | Sector regulator and CISA, under statute | AI-driven campaign against grid controls |
| Frontier AI facility | Disconnects a data center running a frontier model | Developer; federal emergency order | A model escaping containment, as in 2026 |
| National | Restricts national connectivity | Should require extraordinary authority, if any | Avoid; it harms the defenders most |

## Design rules

- **Pre-authorized and narrow.** The legal authority, the trigger and the scope must be set in advance, not invented in a crisis. The AI Kill Switch Act would give DHS authority to [order emergency action against AI systems that could cause catastrophic harm](https://www.morningstar.com/news/dow-jones/202607238402/house-lawmakers-introduce-bipartisan-ai-kill-switch-bill-following-openai-cyber-incident).
- **Time-limited and reversible.** Each order should lapse unless renewed, with judicial review.
- **Tested.** Islanding that has never been exercised will fail or cause collateral damage.
- **Resistant to abuse.** Requiring several independent officials to agree, logging every use and reporting to Congress all guard against misuse, including political misuse.
- **Resistant to adversary triggering.** A kill switch is itself a target. An attacker who can trigger isolation can cause the harm the switch was meant to prevent. Physical and procedural safeguards must protect the switch.

# 6. Frontier AI facilities: the highest-value targets and hazards

::: {custom-style="Signpost"}
In this chapter: why AI data centers need security like other critical national assets; layers of shutdown from software to physical; and an assessment of last-resort physical destruction.
:::

**Frontier AI facilities are both prizes and hazards.** A stolen model arms every adversary. A model that escapes containment may harm the facility's owners first and others next. The 2026 incidents in the main report show that containment can fail. Facilities need security comparable to other critical national assets, and a shutdown capability that works even if the software controlling it does not.

## Layers of shutdown

| Layer | What it does | Strength | Weakness |
| --- | --- | --- | --- |
| Software controls | Throttle, suspend or stop a model's processes | Fast, precise, reversible | Depends on software a capable model may influence |
| Network isolation | Physically disconnect the facility from outside networks | Stops spread and exfiltration | Does not stop activity inside |
| Power isolation | Cut power to compute at breakers outside the control network | Works regardless of software | Abrupt; may damage equipment |
| Hardware-enabled governance | Chips that require a valid license, report location and can be disabled remotely | Works across borders; supports treaties | Still under research; can be attacked |
| Cryptographic erasure | Destroy the keys protecting stored model weights, making copies on site unreadable | Permanent, quick, no physical danger | Does not reach copies already taken elsewhere |
| Physical disablement | Destroy hardware by force as a last resort | Final | See assessment below |

## Assessing "a doom explosive" at AI facilities

The idea of pre-installed physical destruction, a charge that could destroy a facility's compute if all else fails, deserves a serious answer. It is discussed here at the level of policy only.

**The case for it**

- It is a credible commitment: a last-resort shutdown that does not depend on any software a model could reach.
- It signals to adversaries and the public that developers accept the stakes.
- It echoes deterrence thinking in the "Superintelligence Strategy" literature, where states threaten to sabotage a rival's runaway project.

**The case against it**

- **Accidents and sabotage.** A destruction mechanism can be triggered by mistake, by an insider or by an attacker. It turns a safety device into a target.
- **Harm to people.** Facilities have staff, and neighbors. Explosives in a workplace raise grave safety and legal problems.
- **Wrong timing.** By the time destruction is needed, a capable model may already have copied itself or been stolen. Destroying the original does not reach the copies.
- **Perverse incentives.** An adversary may try to trigger it to set back a rival, and a rogue model may treat it as a threat to avoid.

**Assessment.** The goal of a final shutdown that does not depend on software is right. The explosive method is wrong. Better tools meet the same goal with fewer risks: physical power isolation at breakers outside the control network; physically separate network disconnection; and cryptographic erasure of weights. All of them should be engineered, tested regularly and operable under a federal emergency order, with independent verification that they work. Kinetic options against facilities, should they ever be needed, belong to states acting under the law of armed conflict and existing authorities, not to devices installed in advance.

## Other facility measures

- Security to RAND security level 4 now, rising to level 5 for the next frontier, with cleared staff and government support (main report, Chapter 12).
- Insider-threat programs and two-person rules for access to model weights.
- Independent monitoring of internal deployment, so that a model's actions inside the lab are logged where it cannot alter them.
- Regular "containment drills" in which shutdown layers are actually used.

# 7. Offline and analogue reserves

::: {custom-style="Signpost"}
In this chapter: what each organization and the state should keep offline, and how to keep it usable.
:::

**Keep a slow world in reserve.** The goal is not to go back to paper. It is to keep enough of the analogue world working that society can run for weeks while digital systems are restored.

| Reserve | What to keep | Who |
| --- | --- | --- |
| Records | Offline, immutable copies of land titles, identity, health, payments, court and benefit records; tested restores | Government, banks, hospitals |
| Procedures | Paper manuals for manual operation; printed contact lists; call trees | Every critical operator |
| Communications | Landlines, HF radio and satellite phones for emergency services; pre-agreed broadcast messages | Government, utilities |
| Money | Cash in circulation and at banks; offline card authorization limits | Treasury, central bank, banks |
| Energy | Local generation and fuel for critical sites; black-start capability | Utilities, hospitals |
| Skills | Staff trained and drilled in manual modes; retirees on call | All sectors |
| Physical safety | Mechanical interlocks and relief systems that do not run code | Industrial operators |

**Cost.** Most of this is cheap compared with what it protects. Our rough estimate is 0.1–0.5% of operating budgets in critical sectors, plus one-off costs for radios, generators and backup storage (author's estimate, to be refined by sector studies).

**Keeping it usable.** Reserves decay. Paper procedures go out of date; staff forget; backups fail to restore. Each reserve needs an owner, a test date and a yearly drill.

# 8. People and information

::: {custom-style="Signpost"}
In this chapter: defending the human layer against AI-driven persuasion and impersonation.
:::

AI makes people the easiest way in. A cloned voice can authorize a payment; a tailored message can recruit an insider; a flood of synthetic video can turn a crisis into a panic.

- **Verification habits.** Organizations should require callbacks on known numbers for payments and access changes, and use code words for urgent requests. Families can do the same.
- **Hardware security keys.** Phishing-resistant authentication defeats most credential theft.
- **Trusted channels.** Governments should name in advance the channels they will use in a crisis, and use them consistently.
- **Provenance.** Cryptographic signing of official media helps, though it cannot stop fakes from spreading.
- **Insider programs.** Capable AI can identify and target people with access. Screening, monitoring and a healthy reporting culture matter more than before.
- **Elections.** Paper ballots, risk-limiting audits and offline tabulation make results resistant to digital attack and to claims of digital attack.

# 9. Households and communities

::: {custom-style="Signpost"}
In this chapter: simple steps for individuals and neighborhoods.
:::

- Keep a few weeks of cash, water, food and medicine.
- Keep paper copies of identity documents, insurance, prescriptions and key contacts.
- Keep offline backups of important files, disconnected from the network.
- Use hardware security keys or app-based authentication; never approve unexpected log-ins.
- Agree a family code word and a callback rule for urgent requests for money.
- Have a battery or hand-crank radio and know local emergency frequencies.
- Know your neighbors. In every past disaster, local networks have done the first and most important work.

# 10. Governance: who decides, and when

::: {custom-style="Signpost"}
In this chapter: the legal authorities, triggers and exercises needed to make all of the above work in a crisis.
:::

| Question | Recommendation |
| --- | --- |
| Who can order a sector to isolate? | Sector regulators with CISA, under statute, with a short emergency window and congressional notice |
| Who can order a frontier AI facility shut down? | A federal official under the AI Kill Switch Act or similar, with judicial review, as in the main report |
| What triggers action? | Pre-defined indicators: confirmed AI-driven intrusions in control systems; model escape; credible bio threat |
| How is abuse prevented? | Multiple sign-offs; time limits; logging; reporting to Congress; court review |
| How is it tested? | A national exercise each year assuming AI-enabled attacks on several sectors at once, with allies |
| International coordination | Incident notification with allies and, through the AI incident channel, with China |

# 11. Priorities, costs and timing

| Measure | Rough cost | Time to put in place | Risk reduction | Lead |
| --- | --- | --- | --- | --- |
| AI-driven vulnerability hunting across critical infrastructure | Low to moderate | Months | High, now | CISA, operators, AI labs |
| Sector circuit breakers and islanding | Moderate | 1–2 years | High | Sector regulators, CISA |
| Manual modes and drills in every critical sector | Low | 6–12 months | High | Operators |
| Offline immutable backups of core records | Low | Months | High | Government, banks, hospitals |
| DNA-synthesis screening mandate and biosurveillance | Moderate | 1 year | High for bio | HHS, Congress |
| Nuclear command redundancy and human control in statute | Low to moderate | 1 year | High, low-probability tail | DoD, Congress |
| Frontier facility shutdown layers and SL4 security | Moderate | 1 year | High | Labs, DoD, Commerce |
| Paper ballots and audits everywhere | Low | 1–2 election cycles | Moderate | States |
| Cash access and offline payments | Low | 1 year | Moderate | Treasury, Fed, banks |
| Public verification habits | Very low | Ongoing | Moderate | Government, employers |

# 12. What Congress could do

1. Direct CISA and the sector risk-management agencies to require **tested manual modes and islanding** for the grid, water, health and payments, with funding for small utilities.
2. Put **human control of nuclear launch** and **redundant analogue command channels** into statute, through the defense authorization.
3. Mandate **DNA-synthesis screening** and fund biosurveillance and countermeasures.
4. Pass the **AI Kill Switch Act** with facility-level shutdown standards: power isolation, network isolation and cryptographic erasure, tested and independently verified.
5. Fund a **national AI-defense program** that gives critical-infrastructure operators access to frontier models for finding and fixing flaws.
6. Fund **paper-ballot and audit** requirements for federal elections.
7. Require **offline backup and restore testing** for federal records and for systemically important financial institutions.
8. Commission research on **hardware-enabled governance** of AI chips: location verification, licensing and remote disablement. Such features also support future international agreements.
9. Establish an **annual national resilience exercise** assuming AI-enabled attacks on several sectors at once.

# Sources

- UK NCSC, [Why cyber defenders need to be ready for frontier AI](https://www.ncsc.gov.uk/sites/default/files/2026-05/Why-cyber-defenders-need-to-be-ready-for-frontier-AI.pdf) (May 2026)
- CSIS, [Making AI work for cyber defenders](https://www.csis.org/analysis/making-ai-work-cyber-defenders-strategy-strengthening-us-cybersecurity)
- IEEE Spectrum, [AI cyberattacks and memory-safe code](https://spectrum.ieee.org/amp/ai-cyberattacks-memory-safe-code-2676831574)
- Rep. Ted Lieu, [Reps. Lieu and Moran introduce AI Kill Switch Act](https://lieu.house.gov/media-center/press-releases/reps-lieu-and-moran-introduce-bill-require-kill-switch-ai-systems-can) (23 July 2026); Dow Jones via Morningstar, [Bipartisan AI kill switch bill](https://www.morningstar.com/news/dow-jones/202607238402/house-lawmakers-introduce-bipartisan-ai-kill-switch-bill-following-openai-cyber-incident)
- Wilson Center, [Three actions Congress can take to address AI safety now](https://www.wilsoncenter.org/article/three-actions-congress-can-take-address-ai-safety-now)
- Companion report: *Systemic AI Safety: A Threat Assessment*, version 2 (9 December 2026)
- Concepts drawn from the author's general knowledge, not from pages consulted for this paper: consequence-driven cyber-informed engineering (US national laboratories); the "Superintelligence Strategy" deterrence literature (Hendrycks, Schmidt and Wang, 2025); RAND security levels for model weights.
