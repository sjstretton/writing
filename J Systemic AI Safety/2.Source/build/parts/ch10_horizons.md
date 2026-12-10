# 11. Event horizons and political agency

::: {custom-style="Signpost"}
In this chapter: what an "event horizon" means here and whether it is the right term; a formal definition that depends on who is acting; estimates of which horizons have passed and which may pass in 2027–28; why a world where every criminal group holds frontier capability has a floor of risk no policy can remove; and a soft horizon, where AI becomes a utility too vital to switch off.
:::

**The central finding is that doom can become inevitable long before it happens.** For most single actors, including the US government acting alone, the power to hold century p(doom) below 10% is probably already gone or nearly gone. Only a coalition that includes both the US and China still clearly holds it, and the chance it loses that power by end-2028 is about 20%.

## Is "event horizon" the right word?

Yes, as a metaphor, with one refinement.

- In physics, an event horizon is a boundary that can be crossed without anything dramatic happening locally. Escape is impossible only afterwards. That fits well: the crossing will probably not be noticed at the time.
- Policy writing uses neighboring terms: a **point of no return** (an outcome can no longer be avoided), a **tipping point** (a system moves to a new state by itself) and **lock-in** (a choice becomes self-sustaining).
- We use **event horizon** for the family of thresholds and **point of no return** for the one that matters most: when a path to permanent loss of human control has been set in motion.

The refinement: an event horizon in AI is **relative to an actor.** A horizon passed for one lab may be far off for a coalition of states. "Has the genie left the bottle?" has a different answer depending on whose hands are on the bottle.

## A formal definition

Let a be an actor, such as a lab, a government or a coalition. Let Π(a) be the policies that actor could feasibly carry out. Let τ be a tolerance, the most risk we are willing to accept, for example 10% century p(doom). Then actor a has passed its event horizon at time t if even its best feasible policy cannot keep risk below τ:

$$H(a,\tau,t):\quad \min_{\pi \in \Pi(a)} P(\text{doom} \mid \text{state}_t, \pi) > \tau$$

The minimum on the left is that actor's **floor**: the lowest p(doom) it can reach on its own. Floors fall as actors widen, because larger coalitions can do more. Floors rise over time as capability spreads and options close.

## Floors and horizons by actor

The floors are our judgments, combining the locked-in risk of Chapter 3 with what each actor cannot control. Probabilities come from 200,000 Monte Carlo draws (Annex B).

| Actor | Floor now, % | Median floor end-2028, % | P(floor > 10%) now → end-2028 | P(floor > 5%) now → end-2028 |
| --- | --- | --- | --- | --- |
| Humanity acting together | 3 | 4.6 | 0% → 15% | 10% → 44% |
| US + China coalition | 4 | 5.4 | 1% → 20% | 29% → 54% |
| US + allies | 8 | 9.4 | 29% → 45% | 88% → 89% |
| US government alone | 10 | 11.5 | 50% → 61% | 96% → 96% |
| A single frontier lab | 16 | 16.5 | 88% → 86% | 100% → 100% |

![Event horizons by political agency: probability that each actor's best feasible policy can no longer hold century p(doom) under 10%.](fig/fig4_agency.png)

Three conclusions follow.

1. **No lab can make the world safe alone.** A lab controls only its own models, which is why the lab chiefs' calls for regulation (Chapter 15) are more than public relations.
2. **US unilateralism has probably reached its limit.** The US can still cut risk a lot: by securing weights, defending infrastructure and pacing its own labs. On its own, it probably cannot get below 10%. Getting below that needs China.
3. **The horizon to protect is the coalition's.** As long as a US–China coalition could, in principle, verify and halt frontier development, a disaster can still be turned into a stop. Everything that keeps that option open is high value: chip tracking, verification research, incident channels and trusted technical contacts.

## Threshold horizons in 2027–28

Some horizons are defined by capability rather than by actor. They are thresholds past which a type of risk becomes permanent. The columns give our estimates of the chance each is passed, including the adjustment for missing mechanisms set out in Chapter 11.

| Threshold horizon | Crossed by end-2027 | By end-2028 (simple) | By end-2028 (adjusted) |
| --- | --- | --- | --- |
| Cyber-offense capability proliferated (open or stolen weights, offline) | 90% | 95% | 97% |
| No single actor can exit the race | 85% | 90% | 93% |
| Expert-level bio uplift proliferated (open or stolen weights) | 55% | 75% | 85% |
| A frontier lab cannot reliably contain its own top agents | 25% | 40% | 55% |
| Humans can no longer verify frontier AI work | 20% | 35% | 45% |
| No coalition could halt frontier development | 8% | 15% | 22% |
| Point of no return toward doom | 2–3% | 7% | 9% (net of AI defense) |

## When every criminal group has it

Once a dangerous capability is available offline to anyone, a part of the risk no longer depends on governance. It depends on how many actors want to cause mass harm, and on how hard defense makes it for them. A simple model makes the point:

$$P(\text{catastrophe within } T \text{ years}) = 1 - (1 - q)^{N T}$$

Here N is the number of groups with both intent and capability, and q is each group's yearly chance of an unrecoverable success.

**An illustration, not an estimate.** Suppose 50 groups worldwide each have a 0.02% chance a year of an unrecoverable success. The yearly risk is then about 1%, and over 20 years about 18%. Halve q through defense and the 20-year risk falls to about 10%. Halve N through denial and the result is the same.

Three lessons follow from this.

- **After proliferation, defense is the main lever:** biosurveillance, synthesis screening, hardening and AI-driven patching all cut q.
- **Before proliferation, denial is cheapest:** keeping the next capability tier out of open weights for a year buys time for defenses.
- **"Madman" risk is real:** nihilistic groups exist; proliferation closes the gap between their intent and capability.

## The soft event horizon: when the off switch stops being usable

A reviewer of this report made a point the hard horizons miss. Past the event horizon may look prosaic. Advanced AI behaves well and becomes a utility, like electricity or the internet. Then switching it off would kill millions. A button that would black out the grid is not a real option. Neither is an AI off switch that would stop food, water and medicine moving.

This is a soft event horizon. Nothing escapes and nothing breaks. Control is lost because using it has become too costly. An off switch is usable only while the harm of pressing it, S, is smaller than the harm it would stop, H:

$$\text{off switch usable} \iff S(t) < H(t)$$

As dependence grows, S rises. A system that misbehaves only a little, even one that quietly removes a few people, never produces an H that large.

Three features make this horizon dangerous.

- **It is benign on the way in.** Each step of dependence is rational and welcome. No one decides to cross it.
- **It is invisible until tested.** We learn where it lies only when someone needs to switch off and cannot.
- **It rewards whoever becomes indispensable.** A misaligned system that wants to survive has a reason to make itself essential. So does a firm or state that wants to be unremovable.

| Level | What switching off frontier AI would cost | Crossed now | By end-2027 | By end-2028 |
| --- | --- | --- | --- | --- |
| Economic | A recession-scale shock (over 1% of world GDP) | \~50% | 70% | 85% |
| Lethal | Thousands of deaths: hospitals, logistics, grid operations | under 5% | 10% | 20% |
| Civilizational | Millions of deaths or more: food, water and power run by AI | \~0% | under 1% | 2% |

These are our judgments; they are outside the Monte Carlo. Most of the civilizational level lies in the 2030s. But the habits that lead there form in 2027–28: AI-only operation of grids, logistics, finance and public services, with manual skills allowed to lapse.

**How it fits the numbers.** The soft horizon is the main route to gradual disempowerment, which is already in the century estimate (Chapter 8), so we do not add it again. It does change what the floors mean. Our floors assume that shutdown is affordable. An actor that holds a switch it cannot afford to press has passed its horizon, so past the soft horizon the floors understate the risk.

## What this chapter changes in the recommendations

- **Protect the coalition horizon.** Invest now in the verification tools a US–China halt would need: chip attestation, compute accounting, model registries and inspection protocols.
- **Treat bio proliferation as the most urgent 2027 horizon.** It is more likely than not to pass by end-2027; the window to harden defenses is about a year (Chapter 13). Even perfect policy leaves a floor of several percent.
- **Keep shutdown affordable, not just possible.** Critical sectors should keep tested non-AI fallbacks, prefer sector-level and model-level switches to global ones, avoid one model or provider running a whole sector, and report how long manual operation would take to restore (Annex C).
