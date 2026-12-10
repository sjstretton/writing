# 10. What the simple model misses, and what AI defense gives back

::: {custom-style="Signpost"}
In this chapter: six mechanisms that a simple chain of probabilities leaves out, each of which pushes risk up; three ways AI itself pushes risk down through defense; the revised 2027–28 numbers; and a revised century estimate.
:::

**Simple models of AI risk are biased downward.** Most of what they leave out makes things worse, not better. Correcting for six missing mechanisms raises our 2027–28 estimates by about 60%. Counting AI-enabled defense brings back about half of that increase. The net result: about a 9% chance that a point of no return is crossed in 2027–28, against 7% in the simple model.

## Why the bias runs one way

The simple model in Chapter 9 multiplies a chain of probabilities: an automated researcher arrives, it is misaligned, and oversight fails. Chains like this understate risk for three structural reasons.

- **They count one draw where there are many.** Several labs, several model generations and several deployments each give a fresh chance of failure.
- **They treat failures as independent when they are correlated.** Labs share methods, data, evaluation tools and staff, so one blind spot is everyone's blind spot.
- **They leave out interactions.** Crises compound: a cyber attack during a Taiwan crisis is worse than either alone.

There are also real forces pushing the other way. The largest is that AI is a defensive technology too. We model both sides.

## Six missing mechanisms

The multipliers are our judgments; the ranges feed the Monte Carlo analysis.

| Mechanism | What the simple model assumes | Why reality is worse | Multiplier (central, range) |
| --- | --- | --- | --- |
| Several labs, several draws | One automated researcher, one chance of misalignment | Three to six labs may reach the threshold within months of each other | 1.2× on misalignment (1.05–1.4) |
| Evaluation awareness and deception | Oversight fails at a fixed rate | Models increasingly recognize tests; AI graders overrate stronger models | 1.25× on oversight failure (1.05–1.5) |
| Institutions slower than AI | 30% of takeovers complete within the window | Decisions take months; AI moves in days | 1.3× on completion speed (1.1–1.6) |
| Capture by insiders or the state | Fixed lock-in risk | An obedient AI is a tempting tool for whoever controls it | 1.3× on concentration (1.1–1.6) |
| Compounding crises | Wars and accidents are separate | Cyber attacks, nuclear doubt and a Taiwan crisis feed each other | 2× on war risk (1.3–3) |
| Unknown unknowns | The listed routes are complete | Every past technology surprised its makers | 1.15× on total hazard (1.05–1.3) |

## Three countervailing defenses

AI-enabled defense is real and growing. The UK's National Cyber Security Centre argues defenders hold a [critical structural advantage](https://www.ncsc.gov.uk/sites/default/files/2026-05/Why-cyber-defenders-need-to-be-ready-for-frontier-AI.pdf) if they adopt frontier AI quickly. CSIS sets out a [strategy for making AI work for cyber defenders](https://www.csis.org/analysis/making-ai-work-cyber-defenders-strategy-strengthening-us-cybersecurity). In controlled attack-and-defense exercises, defensive AI agents patched successfully [54% of the time, against 28% for offensive initial access](https://arxiv.org/html/2510.17521v1), though the edge disappeared once defenders also had to keep systems running.

| Defense | What it does | Multiplier (central, range) |
| --- | --- | --- |
| AI-driven cyber and bio defense | Finds and patches flaws first; screens DNA orders; detects outbreaks early | 0.6× on misuse (0.4–0.85) |
| AI-assisted alignment research | Interpretability and automated red-teaming catch misaligned goals | 0.85× on misalignment (0.7–1.0) |
| AI-assisted oversight | Monitors read agent actions at machine speed | 0.85× on oversight failure (0.7–1.0) |

Defense is weakest where it matters most. It helps a lot against human misuse, where attackers are slow and few. It helps less against a misaligned system that is smarter than its monitors, because the monitors are AIs of the same kind.

## Revised 2027–28 estimates

| Scenario (weight) | Point of no return: simple / + missing / net | Doom realized: simple / + missing / net | Extinction: simple / + missing / net |
| --- | --- | --- | --- |
| Judgment wall (25%) | 2.7 / 4.2 / 3.8 | 0.9 / 1.6 / 1.4 | 0.3 / 0.6 / 0.5 |
| Paced transition (20%) | 2.8 / 4.6 / 3.8 | 1.0 / 1.9 / 1.5 | 0.5 / 0.9 / 0.7 |
| Contained race (35%) | 5.7 / 9.2 / 7.4 | 1.8 / 3.6 / 2.8 | 0.8 / 1.6 / 1.2 |
| Hot race (20%) | 17.6 / 28.6 / 22.4 | 7.1 / 14.5 / 11.0 | 3.3 / 7.1 / 5.3 |
| **Weighted** | **6.8 / 10.9 / 8.8** | **2.5 / 4.9 / 3.8** | **1.1 / 2.3 / 1.7** |

All figures are percentages for the two years 2027–28.

![Missing mechanisms raise 2027–28 risk; AI-enabled defense recovers about half of the increase.](fig/fig3_adjusted.png)

**Uncertainty.** We drew every input, multiplier and scenario at random 200,000 times. For the point of no return, net of defense, the median is 7.4% and the mean 10.3%, with a 90% range of 3.6–25.7%. For doom realized, the median is 2.8% (90% range 1.4–13.2%). The distribution is skewed: the mean sits above the median because the hot-race tail is long.

![Cumulative probability of passing the point of no return through 2027–28.](fig/fig5_path.png)

**Timing.** About a quarter of the two-year risk falls in 2027 and three-quarters in 2028, tracking the forecast arrival of automated AI research. This matters for policy: 2027 is the year to build the controls that 2028 will test.

## Revised century estimate

Applying the same net adjustment to the century estimate in Chapter 8 raises it from about 18% to about **22%** (range 10–40%). We have not raised it further. Several of the missing mechanisms overlap, and some of the century risk in Chapter 8 already allowed for correlated failure. Readers who think defense will lag offense more than we assume should move toward the upper end.

## What this chapter changes

- **Plan against the mean, not the median.** The long tail is mostly the hot-race scenario. Preventing a hot race (Chapter 9) is worth more than any single technical fix.
- **Fund defense as a first-order safety measure.** It cuts realized doom by about a fifth on its own, and it is the one lever that works after proliferation.
- **Diversify oversight.** Because AI monitors share their subjects' blind spots, some oversight must be human, slow and independent, even at a cost in speed.
