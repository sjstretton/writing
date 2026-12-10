# Annex B. Model details

::: {custom-style="Signpost"}
For readers who want to check or change the numbers. The model is a small Python script; every input below can be varied.
:::

## Core chain for 2027–28

$$P_{\text{PNR,mis}} = A \cdot C \cdot D$$

$$P_{\text{PNR}} = 1 - (1 - P_{\text{PNR,mis}})(1 - PC)(1 - 1.5\,MU)(1 - 1.5\,WR)$$

$$P_{\text{real}} = 1 - (1 - R\,P_{\text{PNR,mis}})(1 - 0.2\,PC)(1 - MU)(1 - WR)$$

$$P_{\text{ext}} = 1 - (1 - K R\,P_{\text{PNR,mis}})(1 - 0.5\,MU)(1 - 0.6\,WR)$$

| Symbol | Meaning | Central | Range |
| --- | --- | --- | --- |
| A | Automated AI researcher reached by end-2028 | 0.40 | 0.20–0.65 |
| C | Misaligned in a catastrophic way, given A | 0.25 | 0.10–0.50 |
| D | Oversight fails to catch and correct it in time | 0.35 | 0.15–0.60 |
| R | Takeover completes inside the window, given point of no return | 0.30 | 0.15–0.50 |
| K | Share of takeovers that kill most people | 0.50 | 0.30–0.80 |
| PC | Power-concentration lock-in passes point of no return | 0.015 | 0.005–0.04 |
| MU | Misuse causes unrecoverable collapse | 0.003 | 0.001–0.008 |
| WR | AI-linked great-power or nuclear war, unrecoverable | 0.002 | 0.0005–0.006 |

## Scenarios and their overrides

| Scenario | Weight | Overrides |
| --- | --- | --- |
| Judgment wall | 0.25 | A = 0.08, D = 0.25 |
| Paced transition | 0.20 | A = 0.35, D = 0.15, PC = 0.008 |
| Contained race | 0.35 | none (central values) |
| Hot race | 0.20 | A = 0.65, C = 0.35, D = 0.60, R = 0.40, PC = 0.03, MU = 0.006, WR = 0.005 |

## Adjustments

Missing mechanisms: C × 1.2 (several labs); D × 1.25 (evaluation awareness); R × 1.3 (institutional slowness); PC × 1.3 (capture); WR × 2 (compounding crises); and the total hazard raised to the power 1.15 (unknown unknowns). Defense: MU × 0.6; C × 0.85; D × 0.85. Caps: C and D at 0.95, R at 0.9.

## Event-horizon floors

The floor is the lowest century p(doom) an actor can reach through its own feasible policies. Floors are drawn as the central value times exp(N(0, 0.4²)).

| Actor | Now | Judgment wall 2028 | Paced 2028 | Contained 2028 | Hot race 2028 |
| --- | --- | --- | --- | --- | --- |
| Humanity acting together | 3 | 3.5 | 3 | 5 | 12 |
| US + China coalition | 4 | 4 | 3.5 | 6 | 14 |
| US + allies | 8 | 8 | 6 | 10 | 18 |
| US government alone | 10 | 10 | 8 | 12 | 20 |
| A single frontier lab | 16 | 15 | 12 | 17 | 25 |

## Monte Carlo

200,000 draws. Inputs and multipliers are triangular on their ranges. The scenario is drawn by weight, with its overrides varied uniformly by ±20%. Seeds are fixed so the results reproduce.

## Limitations

- The inputs are judgments, not measurements. The model's value is in making them explicit and showing which matter most.
- Independence between routes is assumed except where adjusted. Correlations beyond the adjustments would push risk up.
- The floors are the least grounded numbers in the report. They are meant to show the shape of the agency argument, not to be quoted to one decimal place.
