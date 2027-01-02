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
| Float of $176bn (2025), $88bn (2015); over $370bn in cash and Treasuries | Berkshire Hathaway 2025 annual report | Extracts of the report. The cash figure is for the group, not the insurers alone |
| Leverage about 1.6; float 36 percent of liabilities; float cost over 3 points below Treasury bills | Frazzini, Kabiller and Pedersen 2018 | NBER working paper version; journal reference confirmed (IDEAS) |
| Gross exposure $9,221m; assets $1,057m; equity $883m | ATIDI annual report 2025 | Extracts. Liabilities of $174m are the difference, computed here |
| IBRD callable capital of $296bn; a call "extremely remote" | World Bank press release, 12 April 2024 | Page |
| No major bank has called capital; S&P counts only the highest-rated members | Humphrey et al. 2024 (ODI) | Extracts |
| Solar: mean overrun 1 percent, 2.44 percent of 41 projects above 50 percent | Flyvbjerg, Budzier and Christodoulou 2026, arXiv 2606.15757 | Extracts. A draft, not peer-reviewed; size of the tail not given |
| Solar among the best performers of 662 energy projects | Sovacool and Ryu 2025 | Boston University summary, not the article |
| Country must reimburse on demand; after 60 days' notice the Bank may suspend or cancel other loans | Indemnity Agreement G-2900, Angola 2021 | Checked in note 3.5. Could not be opened from here |
| Donors guarantee part of sovereign loans; bank stays lender of record and passes on recoveries | ADB, IF-CAP establishment paper, amended 2026 | Checked in note 3.5. Could not be opened from here |
| Shareholders' portfolio guarantee of $1.1bn at June 2025, not counted as capital but lowering risk weights | S&P on IBRD, 1 April 2026 | Checked in note 3.5. Could not be opened from here |
| Guaranteed loans more likely to miss payments, not to default | Cowan, Drexler and Yañez 2015 | Abstract (EconPapers). The earlier version, Central Bank of Chile WP 524, blames banks' incentives: abstract |
| Soft budget constraint | Kornai, Maskin and Roland 2003 | Reference confirmed; standard concept |
| $28.7bn of $41.4bn reinsured; limit 80%; $225.9m premium ceded in the year | MIGA financial statements, June 2026 | Extracts |
| Policy financing $17.9bn of $50.2bn of commitments, FY2026 | World Bank Group Finances, IBRD | Page extract |
| Catastrophe bond price 3.71 times expected loss in 2024, 2.4 in 2026 to date | Artemis | Page extract |
| Overruns: transmission 8% and 4% of projects above half, wind 12% and 7.1%, nuclear 54.6%, dams 37.3% | Flyvbjerg, Budzier and Christodoulou 2026 | Table, by automated reader |
| Battery $125/kWh all in; $65/MWh at 7%, 20 years, 90% efficiency, 80% use | Ember, December 2025 | Extracts |
| India pilot of 500 MW, SECI as counterparty; exchanges carry about 7% of generation | CEEW 2026 | Extracts |
| Cirebon-1 closure dropped, December 2025; $1.3bn and $3.8bn figures | Mongabay, January 2026 | Page; the figures are officials' claims |
| Ghana: $192m drawn April 2020, $489m by end 2024 | World Bank Independent Evaluation Group 2026, Chapter 4 | Page extract |
| Ghana: $597.15m repaid with interest by 31 December 2025, facility restored | Ghana Ministry of Finance | Page extract; the government's own statement |
| About $166bn of IDA and IBRD loans to nine of ten countries | IDA (December 2025) and IBRD (March 2026) statements | Added up in note 3.5; not checked again here. Leaves out South Africa and IBRD loans to Kenya, Nigeria and Pakistan |

## Parameters

From v0.6 the crisis and crash rates, crash depth, links between countries and the World Bank's loss record are estimates from `5.Notes/ParameterEstimates/`. That supplement lists its sources and how each was read. I checked its method and reran its results, and did not read its sources again. The solar return (8 percent) and the shut market (15 percent of years) are judgments.

## Assumptions, not evidence

The link between arrears and debt crises (0.50); the value of standing for a new fund; the 2 percent first loss, 75 percent pledged receipts and $25 million national accounts; the limits in the political feasibility screen. In Section 10, the Bank's $50 billion of loans to the ten countries (tested at $166 billion), how often a host pays late outside a crisis (25 percent) and the link from the saving to the relationship value. In Section 9, returns on bonds, world equity and solar, their spread, the cost of waiting while the refinancing market is shut, and the five years to recovery. They are marked STYLIZED in the code or listed in the note's parameter table.

## Checks on the code

Twenty tests pass. They reproduce note 3.5 (expected loss $0.39 and $11.4 million; worst-year cash $183 million), paper 4.2 (buffers of 0.49 and 9.25 percent) and paper 6.5 (best tax $35), and paper 4.2's rule for a half-invested buffer (1.25 times), and check that losses are conserved and fees add up.


**Added in v0.8 (Section 11.6).** The facts on Rwanda, Kenya and IDA rules come from note 3.6; what each source supports is in its `5.Notes/EvidenceCheck-2027-01-02.md`. They were read through a summarizing tool. Weakest: Kenya's account size and funding are inferred, and the rule that a quarter of an IDA guarantee counts against the allocation rests on one policy note.
