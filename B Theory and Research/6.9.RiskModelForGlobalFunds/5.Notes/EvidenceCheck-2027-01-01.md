# Evidence check, 1 January 2027

Sources were checked through web search and abstract pages, by an automated reader, not by eye. No journal article below was read in full. Publisher and Crossref pages could not be opened. Sources carried over from note 3.5 (GEMs 2025, Cruces and Trebesch 2013, Na et al. 2018, World Bank 2024) keep the checks recorded there.

| Claim | Source | How checked |
|---|---|---|
| 39 countries, two viable sectors, median tariff 24 percent higher even with efficient operation | Trimble et al. 2016, WPS 7788 | Abstract (IDEAS) |
| Reputation alone cannot support repayment if a country can save abroad | Bulow and Rogoff 1989 | Abstract; AER 79(1):43–50 confirmed |
| Coherent risk measures | Artzner et al. 1999 | Reference confirmed; standard result |
| Gradient allocation is fair in the sense of cooperative games | Denault 2001 | Abstract confirms the claim; **volume and pages not confirmed** |
| One-factor portfolio loss | Vasicek 2002 | Existence and journal confirmed; **volume and pages not confirmed** |
| Capital in a one-factor model adds up across loans | Gordy 2003 | JFI 12(3):199–232 confirmed |
| t copula has joint extremes | Demarta and McNeil 2005 | ISR 73(1) confirmed; **pages not confirmed** |

## Assumptions, not evidence

Correlations between and within countries; 3 percent crisis rate; currency crash process; the value of standing for a new fund; the 2 percent first loss, 75 percent pledged receipts and $25 million national accounts; the limits in the political feasibility screen. They are marked STYLIZED in `2.Source/risk_engine.py` or listed in the note's parameter table.

## Checks on the code

Eight tests pass. They reproduce note 3.5 (expected loss $0.39 and $11.4 million; worst-year cash $183 million), paper 4.2 (buffers of 0.49 and 9.25 percent) and paper 6.5 (best tax $35), and check that losses are conserved and fees add up.
