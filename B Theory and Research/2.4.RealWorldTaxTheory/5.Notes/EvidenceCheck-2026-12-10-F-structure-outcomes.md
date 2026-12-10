# Fact sheet F: why tax systems matter for outcomes, revenue structure, and the cash-flow (expensing) tax

For: *Real World Tax Theory* (working paper and slide deck), Stephen J. Stretton.
Checked: 10 December 2026. Companion BibTeX: `/tmp/claude-0/s/734835348036/scratchpad/research/F-structure-outcomes.bib`.

**Repo keys reused** (already verified elsewhere in `/home/user/writing`): `Johansson2008`, `Arnold2011`, `Gaspar2016TaxCapacity`, `BesleyPersson2014`, `Brown1948`, `Meade1978`, `BoadwayBruce1984`, `GarnautCluniesRoss1975`, `Mirrlees2011`, `OECD2025Revenue`, `OECD2025RSA`, `BondDevereux2003`, `DevereuxGriffith2003`, `BeerdeMooijLiu2020`, `Norway2025Petroleum`. New keys are in the .bib file.

**Access notes.** oecd.org, imf.org (PDFs), cepal.org, iadb.org, ato.gov.au and sciencedirect.com refused automated access (HTTP 403). I therefore took OECD numbers from the OECD's own SDMX API (sdmx.oecd.org, the data behind the publications), and IMF text from IMF's machine-readable `.pdf.md` renderings or from RePEc and Crossref abstracts. My web-search budget ran out partway through item 7. Everything after that point comes from direct fetches of primary sources, not from searches.

---

## 1. OECD Revenue Statistics: level and structure of revenue

**Claim to check.** The OECD average tax-to-GDP ratio and average tax structure, and recurrent property taxes as a share of GDP, using Revenue Statistics 2025 (covering 2024).

**Finding. TIMING CORRECTION: *Revenue Statistics 2026* came out today, 10 December 2026, and it revises the 2024 numbers.**

| | RS 2025 (9 Dec 2025) | RS 2026 (10 Dec 2026), latest |
|---|---|---|
| OECD average tax-to-GDP, latest year | **34.1% in 2024** (preliminary), +0.3 pp; range 18.3% (Mexico) to 45.2% (Denmark) | **34.2% in 2025** (preliminary), +0.3 pp, "highest level recorded"; range 19.0% (Mexico) to 44.2% (France) |
| 2024 OECD average | 34.1% (34.06 in SDMX vintage) | **revised to 33.9%** (33.89) |
| 2023 OECD average | 33.7% (33.73) | revised to 33.6% (33.59) |

The SDMX series for 2025 (34.17) and the country changes match the RS 2026 press release: Israel +2.3 pp, Türkiye +1.2 pp, Hungary and New Zealand both −0.7 pp. Australia and Japan have no 2025 data yet. The other 36 countries do.

**Average tax structure (unweighted OECD average, % of total tax revenue).** Countries report revenue by tax type with a lag, so these structure figures are one year behind the headline ratio.

| Category (OECD code) | 2023, RS 2025 vintage | **2024, RS 2026 vintage** | 2024, % of GDP |
|---|---|---|---|
| Personal income tax (1100) | 23.7 | **24.0** | 8.34 |
| Corporate income tax (1200) | 11.9 | **11.4** | 3.64 |
| Income tax not allocable to individuals or companies (1300) | ~0.8 | 0.9 | 0.31 |
| Social security contributions (2000) | 25.5 | **25.7** | 8.97 |
| Payroll taxes (3000) | 1.3 | **1.4** | 0.47 |
| Property taxes (4000) | 5.1 | **5.1** | 1.68 |
|  of which recurrent taxes on immovable property (4100) | 2.9 | **2.9** | **0.94** |
| VAT (5111) | 20.5 | **20.4** | 6.83 |
| Other taxes on goods and services (5000 minus 5111) | 10.8 | **10.6** | 3.50 |
|  of which excises (5121) | 5.8 | 5.8 | 1.91 |
| Other taxes (6000) | 0.5 | 0.6 | 0.16 |
| **Total** | 100 | 100 | **33.89** |

- PIT and CIT together (1000) were 36.4% of revenue in 2023 (RS 2025, as published) and 36.4% in 2024 (RS 2026 vintage).
- **Recurrent taxes on immovable property: 0.94% of GDP in 2024.** The 2023 value is 0.95% in the RS 2025 vintage (as in `OECDRevStats2025` / `OECD2025Revenue`) and 0.94% in the RS 2026 vintage. Total property taxes were 1.68% of GDP.
- *Consumption Tax Trends 2026*, released the same day: consumption taxes were 9.6% of GDP and 28.9% of revenue in 2024, against 9.9% and 29.6% in 2022. VAT was 6.8% of GDP. The average standard VAT rate is a record 19.5% in 2026. I took this from the press release mirror, and the SDMX data agree: general plus specific taxes on goods and services = 20.93 + 7.97 = 28.9%.

**Developing-region comparison (unweighted averages, 2024).** These are the latest regional editions. The figures are from the OECD Global Revenue Statistics SDMX data, which match the published headlines.

| | Tax/GDP 2024 | PIT share | CIT share | SSC share | Goods and services share (VAT) | Property share | Customs share |
|---|---|---|---|---|---|---|---|
| Africa (39 countries; *RS Africa 2026*, 24 Nov 2026) | **15.8%** | 16.6 | 21.9 | 7.2 | 51.2 (26.3) | 1.5 | 11.4 |
| Asia and Pacific (38 economies; *RS Asia-Pacific 2026*, 30 Jun 2026) | **19.7%** | 18.2 | 19.9 | 8.4 | 50.0 (26.7) | 2.8 | 7.0 |
| Latin America and Caribbean (*RS LAC 2026*, 5 May 2026; headline average covers 28 countries, excluding Venezuela) | **21.7%** | 9.6 | 17.4 | 15.9 | 49.2 (28.9) | 3.7 | 6.5 |
| OECD (RS 2026 vintage) | 33.9% | 24.0 | 11.4 | 25.7 | 31.0 (20.4) | 5.1 | 0.7 |

*RS Africa 2026* also gives a range of 3.1% (Somalia) and says the African average rose 0.1 pp in 2024. It compares this with Asia-Pacific (19.7%), LAC (21.7%) and the OECD (34.1%, the RS 2025 vintage). In LAC, 2024 ratios ran from 9.2% (Guyana) to 33.7% (Brazil); I took that range from search snippets of the LAC report.

**Sources.**
- OECD. 2026. *Revenue Statistics 2026: Convergence of Tax Revenues*. Paris: OECD Publishing. https://doi.org/10.1787/a8a96038-en (published 10 Dec 2026, per Crossref).
- OECD. 2025. *Revenue Statistics 2025: Disentangling Personal Income Tax Revenue in OECD Countries*. Paris: OECD Publishing. https://doi.org/10.1787/3a264267-en (9 Dec 2025).
- OECD. 2026. "Labour Taxes Push Tax Revenues in OECD Countries to New High in 2025." Press release, 10 December. https://www.oecd.org/en/about/news/press-releases/2026/12/labour-taxes-push-tax-revenues-in-oecd-countries-to-new-high-in-2025.html. Read via a verbatim mirror because oecd.org returned 403.
- OECD. 2026. "Revenue Statistics in OECD Member Countries: Comparative Tax Revenues" (DSD_REV_COMP_OECD@DF_RSOECD, v2.0) and "Global Revenue Statistics: Comparative Tax Revenues" (DSD_REV_COMP_GLOBAL@DF_RSGLOBAL, v2.1). OECD Data Explorer, SDMX API https://sdmx.oecd.org/public/rest/data/. Retrieved 10 December 2026.
- OECD, African Union Commission and African Tax Administration Forum. 2026. *Revenue Statistics in Africa 2026*. https://doi.org/10.1787/16257e2b-en
- OECD. 2026. *Revenue Statistics in Asia and the Pacific 2026: Taxing Informal and Hard-to-Tax Sectors*. https://doi.org/10.1787/065aa566-en
- OECD, ECLAC, CIAT and IDB. 2026. *Revenue Statistics in Latin America and the Caribbean 2026*. https://doi.org/10.1787/2f21f131-en

**Confidence.** High for the SDMX numbers, which are primary data I computed directly. High for the RS 2026 headline (34.2%, 19.0 to 44.2), which comes from the press release mirror and matches the SDMX data. Medium for the 2023 RS 2025 shares as published (regfollower summary), which match the old-vintage SDMX data to 0.1 pp.

**Notes.**
1. Write "34.2% in 2025 (Revenue Statistics 2026)" or "about 34% of GDP". If the text keeps "34.1% in 2024", say it is the RS 2025 figure, because the latest vintage puts 2024 at 33.9%.
2. All OECD averages are unweighted country means. Structure shares are means of the country shares.
3. The developing-region contrast fits the paper's argument. Low-tax regions get about half their revenue from goods and services taxes, 18–22% from corporate tax (nearly double the OECD's 11%), and very little from personal income tax (LAC 10%) or property tax (Africa 1.5%).

---

## 2. The OECD "tax and growth" ranking

**Claim to check.** Johansson et al. (2008) and Arnold et al. (2011) rank taxes by harm to growth: corporate income taxes most harmful, then personal income taxes, then consumption taxes, with recurrent taxes on immovable property least harmful.

**Finding. CONFIRMED.**
- Johansson et al. (2008), abstract, verbatim: "It suggests a 'tax and growth' ranking of taxes, confirming results from earlier literature but providing a more detailed disaggregation of taxes. Corporate taxes are found to be most harmful for growth, followed by personal income taxes, and then consumption taxes. Recurrent taxes on immovable property appear to have the least impact. A revenue neutral growth-oriented tax reform would, therefore, be to shift part of the revenue base from income taxes to less distortive taxes such as recurrent taxes on immovable property or consumption."
- Arnold et al. (2011). The EJ abstract does not state the ranking. The text does, and I read it in the free pre-print (Heady, Johansson, Arnold, Brys and Vartia 2009, Kent KDPE 0925; the EJ adds Schwellnus as an author):
  - pp. 7–8: "these results suggest a 'tax and growth ranking' with recurrent taxes on immovable property being the least harmful (or most beneficial) tax instrument in terms of its effect on long-run GDP per capita, followed by consumption taxes (and other property taxes), personal income taxes and corporate income taxes."
  - p. 8, on magnitude: shifting 1% of tax revenues from income taxes to consumption and property taxes "would increase GDP per capita by between a quarter of a percentage point and one percentage point in the long run depending on the empirical specification."
  - p. 14: "Corporate income taxes can be expected to be the most harmful for growth as they discourage the activities of firms that are most important for growth: investment in capital and in productivity improvements."

**Sources.**
- Johansson, Åsa, Christopher Heady, Jens Arnold, Bert Brys, and Laura Vartia. 2008. "Taxation and Economic Growth." OECD Economics Department Working Paper 620. Paris: OECD Publishing. https://doi.org/10.1787/241216205486 (abstract read on RePEc).
- Arnold, Jens Matthias, Bert Brys, Christopher Heady, Åsa Johansson, Cyrille Schwellnus, and Laura Vartia. 2011. "Tax Policy for Economic Recovery and Growth." *Economic Journal* 121 (550): F59–F80. https://doi.org/10.1111/j.1468-0297.2010.02415.x
- Heady, Christopher, Åsa Johansson, Jens Arnold, Bert Brys, and Laura Vartia. 2009. "Tax Policy for Economic Recovery and Growth." School of Economics Discussion Paper KDPE 0925, University of Kent. https://www.kent.ac.uk/economics/repec/0925.pdf (full text read).
- Xing, Jing. 2012. "Tax Structure and Growth: How Robust Is the Empirical Evidence?" *Economics Letters* 117 (1): 379–382. https://doi.org/10.1016/j.econlet.2012.05.054. Working paper: Oxford University Centre for Business Taxation WP 11/20 (2011), abstract read.

**Confidence.** High for the 2008 quote. High for the 2011 ranking, but quote the Kent pre-print. I have not read the EJ wording or pages, so treat EJ page numbers for these sentences as UNVERIFIED.

**Notes.** Add the robustness caveat. Xing (2011 WP abstract): "we do not find a robust ranking of different types of taxes in terms of their 'growth effects' ... The only robust result appears to be that shifts in tax revenue towards property taxes are associated with a higher level of income per capita in the long run." Also, "recurrent taxes on immovable property" in OECD data are not land value taxes. They mostly fall on buildings plus land.

---

## 3. Tax capacity and development

**Claim to check.** Gaspar, Jaramillo and Wingender (2016) find that a tax-to-GDP ratio of about 12.75–15% is associated with a jump in growth. Besley and Persson (2014) give the headline facts, and Kaldor (1963) is the classic reference.

**Finding.**
- **Gaspar, Jaramillo and Wingender (2016). CORRECTION: the estimate is "about 12¾ percent of GDP", not a 12.75–15% range.** Abstract, verbatim: "We use two separate databases: a novel contemporary database covering 139 countries from 1965 to 2011 and a historical database for 30 advanced economies from 1800 to 1980. ... Estimated tipping points are similar at about 12¾ percent of GDP. For the contemporary dataset we find that a country just above the threshold will have GDP per capita 7.5 percent larger, after 10 years."
  - The **15 percent** figure is a rule of thumb with a buffer added. IMF Departmental Paper 2025/007 (Baer et al.): "Achieving a tax-to-GDP ratio of at least 15 percent—endorsed by the UN's Compromiso de Sevilla—is critical ... 71 nations below the threshold." In the body the paper calls 15% "a widely cited benchmark" that is "not based on exact science". It says Gaspar et al. (2016) and Choudhary, Ruch and Skrok (2024) "locate the tax tipping point at about 13 percent of GDP."
  - **Newer estimate (lower).** Bellon and Warwick (2025, IMF WP 25/203), abstract: "cumulative growth over 10 years increases by 10 percentage points when a country's tax-to-GDP ratio increases above a 10 percent threshold." They also find that "only a sustained tax increase associated with other developmental progress is sufficient."
- **Besley and Persson (2014).**
  - p. 99 and abstract: "Low-income countries typically collect taxes of between 10 to 20 percent of GDP, while the average for high-income countries is more like 40 percent." This counts national taxes only, not state and local (p. 100).
  - p. 103: "In essence, the high-tax state is part and parcel of development."
  - pp. 100–101: Figure 1 shows the tax share and the income-tax share of revenue rising through the 20th century in 18 countries, with jumps in each world war. The share of countries withholding income tax from pay doubled in World War II.
  - pp. 104–105: high-income countries rely on income taxes; low-income countries rely on trade taxes (Figures 4–5).
- **Kaldor (1963).** *Foreign Affairs* 41 (2): 410–419. JSTOR/Crossref record and Piancastelli and Thirlwall (2019) give the page range. Quote, via a secondary source: "the importance of public revenue to the underdeveloped countries can hardly be exaggerated if they are to achieve their hopes of accelerated economic progress."

**Sources.**
- Gaspar, Vitor, Laura Jaramillo, and Philippe Wingender. 2016. "Tax Capacity and Growth: Is There a Tipping Point?" IMF Working Paper 16/234. Washington, DC: IMF. https://doi.org/10.5089/9781475558173.001
- Baer, Katherine, Matthieu Bellon, Matt Davies, Ruud de Mooij, Vitor Gaspar, Andrea Lemgruber, Mario Mansour, Fayçal Sawadogo, Misa Takebe, and Charles Vellutini. 2025. *Building Tax Capacity for Growth and Development: Evidence-Based Analysis for Mobilizing Domestic Revenue*. IMF Departmental Paper 2025/007. https://doi.org/10.5089/9798229027298.087
- Bellon, Matthieu, and Ross Warwick. 2025. "State Capacity, Institutions and Growth: Taxing for Takeoff—Revisiting the Tax Tipping Point." IMF Working Paper 2025/203. https://doi.org/10.5089/9798229028295.001
- Choudhary, Rishabh, Franz U. Ruch, and Emilia Skrok. 2024. "Taxing for Growth: Revisiting the 15 Percent Threshold." Policy Research Working Paper 10943. Washington, DC: World Bank. https://doi.org/10.1596/1813-9450-10943 (metadata only; findings UNVERIFIED).
- Besley, Timothy, and Torsten Persson. 2014. "Why Do Developing Countries Tax So Little?" *Journal of Economic Perspectives* 28 (4): 99–120. https://doi.org/10.1257/jep.28.4.99 (full text read, LSE eprint of the published version).
- Kaldor, Nicholas. 1963. "Will Underdeveloped Countries Learn to Tax?" *Foreign Affairs* 41 (2): 410–419. https://doi.org/10.2307/20029626

**Confidence.** High for Gaspar et al., Besley and Persson, Baer et al. and Bellon and Warwick. Kaldor: citation high; the quote is from a secondary source (a tax-policy blog), so verify it against JSTOR before printing. The Choudhary et al. finding is UNVERIFIED: secondary sources disagree on whether it is about 13% or about 15%.

**Notes.** Suggested wording: "Empirical work places a tax-capacity tipping point at about 13 percent of GDP (Gaspar et al. 2016); policy uses 15 percent as a safe benchmark (Baer et al. 2025). The latest estimate is lower, about 10 percent, and finds the gains only when the increase is durable (Bellon and Warwick 2025)."

---

## 4. The cash-flow tax (Brown, Meade, Boadway–Bruce, resource rent taxes)

**Claim to check.** Brown (1948) shows that immediate expensing makes a profits tax neutral to marginal investment, so it falls only on rent. Check the citation, the result, and related work.

**Finding. CITATION AND RESULT CONFIRMED FROM THE ORIGINAL TEXT** (Internet Archive scan of the 1948 volume). The repo's `Brown1948` note says "Not read directly"; it has now been read. **Correction: Brown's neutrality needs two conditions**, immediate expensing *and* full loss offset.
- **Pages: 300–316.** The table of contents lists Brown's chapter at p. 300 and the next chapter (Bishop) at p. 317. The editors are Lloyd A. Metzler, Evsey D. Domar, and others; the publisher is W. W. Norton, New York, 1948.
- p. 301, conclusion (1), verbatim: "The effect on investment incentives of a proportional tax levied only on business income can be neutralized (a) if the amount expended on durable producers' goods can be deducted from taxable income in the year when made, and (b) if the Government will pay for any 'losses' of the firm at the same rate as it taxes the firm's income. Neither adjustment taken alone is sufficient for this purpose."
- p. 309: "In the limiting case, the asset could be written off in one year. In such an event, the tax rebate from depreciation would be proportional to the tax. Investment incentives would be restored to their pretax level, since the tax would proportionately reduce both the prospective net receipts from investment and its cost."
- pp. 309–310, the **"partner"** passage: "By paying the entrepreneur the tax on the asset's cost, the Government would literally be a partner in the firm. It would make a capital contribution on new investment at the same rate at which it shared in the future net receipts of the enterprise."

**Meade Committee (1978).** Mirrlees et al. (2011, ch. 17.3.1, pp. 419–421) describe the Meade Report's bases. I could not read the Meade PDF itself: the IFS copy is a scan with no text layer.
- The **R-base** "would abolish deductions for both depreciation and interest payments, and replace them with a deduction for investment expenditure when it is incurred." It covers real transactions only, and neither interest nor dividends is deductible.
- The **R+F-base** treats new borrowing as a taxable inflow and repayments of interest and principal as deductible. It therefore taxes banks' interest margins.
- Mirrlees et al. (p. 419): "In effect, this cash-flow tax contributes 25% of the investment outlay in exchange for 25% of the proceeds." On p. 420 they add that it "has no effect on the cost of capital ... In effect, this approach taxes only economic rents and not the normal return on corporate investments."
- Meade also defines an S-base (net distributions to shareholders). Bond and Devereux (2003) prove neutrality under uncertainty.

**Boadway and Bruce (1984), abstract.** "The 'implicit rent deduction' and 'immediate write-off' methods are found to be special cases of our general tax design. The implication of our results is that a neutral 'pure profits' tax can be levied without the informational difficulties of the implicit rent deduction method or the cash flow disadvantages of the immediate write-off method." The idea is to deduct any depreciation schedule plus an allowance for the cost of finance on the written-down value. This is the basis of the ACE (allowance for corporate equity).

**Garnaut and Clunies Ross.** Their 1975 *Economic Journal* article proposes the resource rent tax: net cash flows are carried forward at a threshold rate of interest, and tax is paid only once cumulative returns exceed that threshold. Their 1983 book is *Taxation of Mineral Rents* (Oxford: Clarendon Press).

**Australia's Petroleum Resource Rent Tax.**
- The law is the *Petroleum Resource Rent Tax Assessment Act 1987* (Act No. 142, 1987): assent 18 December 1987, commenced 15 January 1988. Its "applicable commencement date" for projects is generally 1 July 1986 (Bass Strait 1 July 1990; North West Shelf 1 July 2012).
- Treasury: "The PRRT was introduced in 1988". It is levied "at a rate of 40 per cent of a project's taxable profit". "Cash flow taxation is the conceptual underpinning of the PRRT ... but [it] does not provide general cash rebates for annual tax losses ... Tax losses are instead carried forward with uplift."
- Uplift rates: long-term bond rate (LTBR) + 15 pp at the start in 1988; LTBR + 5 pp for general expenditure from 1990.
- PRRT is deductible for company income tax.
- The Callaghan review cites "Brown, 1948, p. 300-316" and calls a pure cash-flow tax "a Brown tax".

**Why a high statutory rate with full expensing taxes only rent (one paragraph for the paper).** Take a project that costs *I* today and yields receipts *R*ₜ later. Its pre-tax net present value is NPV = −*I* + Σ *R*ₜ/(1+*r*)ᵗ, where *r* is the investor's required return. Under a cash-flow (Brown) tax at rate τ, the firm deducts *I* in full at once and gets back τ*I* (as a refund or an equivalent offset). It then pays τ*R*ₜ on every later receipt. Post-tax NPV is therefore exactly (1−τ)·NPV. The government has become a silent partner. It puts up the share τ of every cost at the moment the cost is incurred, and takes the same share τ of every return, as Brown says on p. 310. Scaling NPV by (1−τ) never changes its sign. A marginal project (NPV = 0) stays marginal, the cost of capital is unchanged, and debt and equity are treated alike. The present value of revenue is τ times the project's rent. Because only rent is taxed, the statutory rate can be set very high without deterring marginal investment. Norway's petroleum regime is an example: a 78% marginal rate, with the 71.8% special tax on a cash-flow basis from 2022 (`Norway2025Petroleum`).

Four caveats belong next to this paragraph:
1. Neutrality needs symmetric loss treatment: refunds, or carry-forward with interest at the right rate (Brown's condition b). PRRT's carry-forward with uplift is an approximation.
2. Expensing *combined with* interest deductibility subsidises debt-financed marginal investment, giving a negative effective marginal tax rate. This is the US position after 2017 and 2025, subject to the §163(j) limit on interest deductions.
3. A high statutory rate still affects discrete location choices, which depend on the average effective rate (Devereux and Griffith 2003), and it raises the incentive for profit shifting (Beer, de Mooij and Liu 2020).
4. Revenue comes later in the project life, and the government shares project risk.

**Sources.**
- Brown, E. Cary. 1948. "Business-Income Taxation and Investment Incentives." In *Income, Employment and Public Policy: Essays in Honor of Alvin H. Hansen*, edited by Lloyd A. Metzler, Evsey D. Domar, et al., 300–316. New York: W. W. Norton. Scan: https://archive.org/details/in.ernet.dli.2015.263149
- Meade Committee. 1978. *The Structure and Reform of Direct Taxation*. London: George Allen and Unwin for the Institute for Fiscal Studies. https://ifs.org.uk/sites/default/files/output_url_files/meade.pdf
- Mirrlees, James, et al. 2011. *Tax by Design: The Mirrlees Review*. Oxford: Oxford University Press for the IFS, 419–421. https://ifs.org.uk/sites/default/files/output_url_files/taxbydesign.pdf
- Boadway, Robin, and Neil Bruce. 1984. "A General Proposition on the Design of a Neutral Business Tax." *Journal of Public Economics* 24 (2): 231–239. https://doi.org/10.1016/0047-2727(84)90026-4
- Garnaut, Ross, and Anthony Clunies Ross. 1975. "Uncertainty, Risk Aversion and the Taxing of Natural Resource Projects." *Economic Journal* 85 (338): 272–287. https://doi.org/10.2307/2230992
- Garnaut, Ross, and Anthony Clunies Ross. 1983. *Taxation of Mineral Rents*. Oxford: Clarendon Press. ISBN 0198284543.
- Australia. 1987. *Petroleum Resource Rent Tax Assessment Act 1987*, No. 142, 1987 (Compilation No. 48, 1 July 2024). https://www.legislation.gov.au/C2004A03551
- Callaghan, Michael. 2017. *Petroleum Resource Rent Tax Review: Final Report*. Canberra: Commonwealth of Australia (Treasury), 13 April. https://ministers.treasury.gov.au/sites/ministers.treasury.gov.au/files/2019-05/PRRT.pdf. Also the *Issues Note*, 20 December 2016: https://treasury.gov.au/sites/default/files/2019-03/R2016-001_PRRT_dn.pdf

**Confidence.** High for Brown (read in the original), Mirrlees et al. (read), Boadway and Bruce (abstract), the PRRT Act (read) and Callaghan (read). Medium for Meade: I did not read the report myself; the bases are as described in Mirrlees et al.

**Notes.** "1987" is the Act, but the tax took effect in 1988 (Treasury's wording), with projects covered from 1 July 1986. "PRRT (legislated 1987, in force 1988)" is safe.

---

## 5. Full expensing in US law (2017 and 2025)

**Claim to check.** The 2017 Tax Cuts and Jobs Act introduced 100% bonus depreciation, phased down from 2023. The July 2025 reconciliation act (One Big Beautiful Bill Act) restored permanent 100% bonus depreciation and domestic R&D expensing.

**Finding. CONFIRMED, with dates.** I read the statute texts on GovInfo.
- **2017.** Pub. L. 115-97, approved 22 December 2017, popularly the Tax Cuts and Jobs Act. **Sec. 13201** (131 Stat. 2105) set the bonus depreciation percentage:
  - 100% for property acquired and placed in service after 27 September 2017 and before 1 January 2023;
  - then 80% in 2023, 60% in 2024, 40% in 2025, 20% in 2026, and 0% from 2027;
  - one year later for long-production-period property.
- **Sec. 13206** (131 Stat. 2111) required R&E expenditure to be capitalised and amortised over 5 years (15 for foreign research). This applied to amounts paid or incurred in tax years beginning after 31 December 2021.
- **2025.** Pub. L. 119-21 (H.R. 1), approved **4 July 2025**. The enacted text has no "One Big Beautiful Bill Act" short title; the name is popular and used by the IRS.
  - **Sec. 70301** (139 Stat. 188), "Full Expensing for Certain Business Property": makes §168(k) permanent and replaces "the applicable percentage" with "100 percent" for **property acquired after 19 January 2025**. Taxpayers may elect 40% (60% for long-production property) for the first tax year ending after 19 January 2025.
  - **Sec. 70302** (139 Stat. 190): new **§174A**, under which "there shall be allowed as a deduction any domestic research or experimental expenditures". This applies to amounts paid or incurred in tax years beginning **after 31 December 2024**.
    - Foreign R&E stays at 15-year amortisation under §174.
    - Small businesses meeting the §448(c) gross-receipts test may elect retroactive application to tax years beginning after 31 December 2021. The election must be made within one year of enactment.
    - Any taxpayer may deduct the remaining unamortised 2022–2024 domestic R&E in the first year beginning after 31 December 2024, or spread it over two years.
  - **Sec. 70307** (139 Stat. 198), new §168(n): 100% allowance for "qualified production property". This is nonresidential real property used in manufacturing and similar activities, with construction beginning after 19 January 2025 and before 1 January 2029, placed in service before 1 January 2031.
- IRS guidance on bonus depreciation, IR-2026-06 (14 January 2026), calls it a "permanent 100% additional first year depreciation deduction for eligible depreciable property acquired after Jan. 19, 2025". The underlying notice is Notice 2026-11, per practitioner summaries.

**Sources.**
- United States. 2017. Public Law 115-97, 131 Stat. 2054. https://www.govinfo.gov/content/pkg/PLAW-115publ97/html/PLAW-115publ97.htm
- United States. 2025. Public Law 119-21, 139 Stat. 72. https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
- Internal Revenue Service. 2026. "Treasury, IRS Issue Guidance on the Additional First Year Depreciation Deduction Amended as Part of the One Big Beautiful Bill." IR-2026-06, 14 January. https://www.irs.gov/newsroom/treasury-irs-issue-guidance-on-the-additional-first-year-depreciation-deduction-amended-as-part-of-the-one-big-beautiful-bill

**Confidence.** High; read from the statute text.

**Notes.**
- Be precise: "restored and made permanent 100% bonus depreciation for property acquired after 19 January 2025", not "from July 2025".
- R&D: TCJA's amortisation ran for tax years 2022–2024, and §174A restores expensing from 2025.
- The ~$31 million small-business gross-receipts threshold for 2025 and Rev. Proc. 2025-28 (28 August 2025) come only from practitioner summaries. Treat both as UNVERIFIED.
- Expensing plus interest deductibility (§163(j), which Sec. 70303 loosened to an EBITDA basis) is not a pure cash-flow tax. See caveat 2 in item 4.

---

## 6. Evidence that tax design changes investment (and outcomes beyond growth)

**Claim to check.** Zwick and Mahon (2017) find bonus depreciation raised investment by about 10.4–16.9%; Ohrn (2018) covers the domestic production activities deduction and bonus depreciation; Chodorow-Reich, Zidar and Zwick (2024) estimate TCJA investment effects.

**Finding.**
- **Zwick and Mahon (2017), abstract.** "bonus depreciation raised investment in eligible capital relative to ineligible capital by 10.4 percent between 2001 and 2004 and 16.9 percent between 2008 and 2010. Second, small firms respond 95 percent more than big firms. Third, firms respond strongly when the policy generates immediate cash flows, but not when cash flows only come in the future." The sample is over 120,000 firms.
  - CONFIRMED. These are *relative* effects (eligible against ineligible capital), not aggregate effects.
- **Ohrn (2018). CORRECTION: the paper covers the DPAD only, not bonus depreciation.** Abstract: "A 1 percentage point reduction in tax rates increases investment by 4.7 percent of installed capital, increases payouts by 0.3 percent of sales, and decreases debt by 5.3 percent of total assets. These estimates suggest that lower corporate tax rates and faster accelerated depreciation each stimulate a similar increase in investment, per dollar in lost revenue."
  - Ohrn's bonus-depreciation paper is Ohrn (2019, *J. Public Econ.* 180: 104084), on state adoption of federal accelerated depreciation. I could not read its abstract, so its numbers are UNVERIFIED.
  - Garrett, Ohrn and Suárez Serrato (2020) cover labour-market outcomes: "Places that experience larger decreases in investment costs see an increase in employment and earnings. In contrast, the policy does not have positive effects on earnings-per-worker."
- **Chodorow-Reich, Zidar and Zwick (2024, *JEP* 38 (3): 61–88), abstract.**
  - "corporate tax revenue fell by 40 percent due to the lower rate and more generous expensing";
  - "a loose consensus from the literature that total tangible corporate investment increased by 11 percent";
  - "long-run GDP higher by less than 1 percent and labor income by less than $1,000 per employee";
  - "some of the expired and expiring provisions, such as accelerated depreciation, generate more investment per dollar of tax revenue than others."
- **Chodorow-Reich, Smith, Zidar and Zwick (2024, NBER WP 32180), abstract.** "Domestic investment of firms with the mean tax change increases 20% versus a no-change baseline ... the long-run effect on domestic capital in general equilibrium is 7% and the tax revenue feedback from growth offsets only 2p.p. of the direct cost of 41% of pre-TCJA corporate revenue." I found no journal version as of December 2026.

**Sources.**
- Zwick, Eric, and James Mahon. 2017. "Tax Policy and Heterogeneous Investment Behavior." *American Economic Review* 107 (1): 217–248. https://doi.org/10.1257/aer.20140855
- Ohrn, Eric. 2018. "The Effect of Corporate Taxation on Investment and Financial Policy: Evidence from the DPAD." *American Economic Journal: Economic Policy* 10 (2): 272–301. https://doi.org/10.1257/pol.20150378
- Ohrn, Eric. 2019. "The Effect of Tax Incentives on U.S. Manufacturing: Evidence from State Accelerated Depreciation Policies." *Journal of Public Economics* 180: 104084. https://doi.org/10.1016/j.jpubeco.2019.104084
- Garrett, Daniel G., Eric Ohrn, and Juan Carlos Suárez Serrato. 2020. "Tax Policy and Local Labor Market Behavior." *American Economic Review: Insights* 2 (1): 83–100. https://doi.org/10.1257/aeri.20190041
- Chodorow-Reich, Gabriel, Owen Zidar, and Eric Zwick. 2024. "Lessons from the Biggest Business Tax Cut in US History." *Journal of Economic Perspectives* 38 (3): 61–88. https://doi.org/10.1257/jep.38.3.61
- Chodorow-Reich, Gabriel, Matthew Smith, Owen Zidar, and Eric Zwick. 2024. "Tax Policy and Investment in a Global Economy." NBER Working Paper 32180. https://doi.org/10.3386/w32180

**Confidence.** High for every abstract quoted, all read on RePEc. The magnitudes of Ohrn (2019) are UNVERIFIED.

**Notes.** For the paper's argument, the clearest single sentence is Zwick and Mahon's finding that firms respond "when the policy generates immediate cash flows". That is the cash-flow-tax mechanism, observed in data.

---

## 7. Inequality: how much taxes and transfers reduce the Gini

**Claim to check.** IMF Fiscal Monitor October 2017 says tax-and-transfer progressivity reduces the Gini by about a third in advanced economies.

**Finding. CONFIRMED, but most of the reduction comes from transfers, not taxes.**
- **IMF (2017), Chapter 1**, read from IMF's text rendering of the chapter PDF:
  - "Direct taxes and transfers reduce income inequality, on average, by about one-third in advanced economies."
  - "Approximately three-quarters of fiscal redistribution was achieved on the transfer side of the budget, with public pension benefits accounting for about half of this."
  - "Income taxes and transfers reduced the Gini coefficient by 0.17 in the sample of advanced economies, but by only 0.03 in the sample of Latin American economies."
  - "The OECD average top statutory personal income tax rate fell from 62 percent in 1981 to 35 percent in 2015."
- **OECD Income Distribution Database**, my computation. This covers 37 OECD countries (no Colombia), each at its latest year with both measures, mostly 2023.
  - Total population: market-income Gini 0.466, disposable-income Gini 0.316. That is a **32% average reduction (15 Gini points)**.
  - Working-age population (18–65): 0.406 to 0.312, a **23% reduction (9 points)**.
  - Range (total population): Mexico 4% (2022) and Chile 9% at the bottom; Belgium and the Slovak Republic 48% (2023) at the top.
  - United States 2023: 0.506 to 0.394 (22%). United Kingdom 2023: 0.522 to 0.367 (30%).

**Sources.**
- International Monetary Fund. 2017. *Fiscal Monitor: Tackling Inequality*. Washington, DC: IMF, October (published 11 October 2017). Chapter 1: https://www.imf.org/-/media/files/publications/fiscal-monitor/2017/october/pdf/fmc1.pdf
- OECD. 2026. "Income Distribution Database" (OECD.WISE.INE, DSD_WISE_IDD@DF_IDD, v1.0; measures INC_MRKT_GINI and INC_DISP_GINI; METH2012, current definition). OECD Data Explorer, SDMX API. Retrieved 10 December 2026.

**Confidence.** High for the IMF sentences: the text tool returned them as exact quotes, but without page numbers. Page numbers are UNVERIFIED, so check them in the PDF (Chapter 1). High for the OECD IDD numbers, which are primary data and my own computation.

**Notes.**
1. Do not attribute the one-third to tax *progressivity*. The IMF says three-quarters comes from transfers, about half of that from pensions.
2. Total-population figures overstate "redistribution", because retirees have near-zero market income and pensions count as transfers. The working-age figure (23%) is the cleaner one.
3. The developing-country contrast (0.17 against 0.03 Gini points) matches item 1. Low-tax countries have little revenue to redistribute.
