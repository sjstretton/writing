# A1. Optimal tax theory and behavioural elasticities: fact sheet

Prepared for "Real World Tax Theory" (S. J. Stretton). Checked 10 December 2026.

**Method.** I read the primary text where I could get a full copy: JSTOR scans, author-hosted published PDFs, the IFS PDF of *Tax by Design*, and the nobelprize.org press release. I confirmed bibliographic details with Crossref, IDEAS/EconPapers or publisher pages. Page numbers are journal pages unless stated otherwise. Where I could not read the primary text, the entry says so. BibTeX keys are in `A1-optimal-tax.bib`.

**Repo keys reused** (the same source already appears in the repo's .bib files):
- `Ramsey1927` and `DiamondMirrlees1971` (Part I): `A1 Specialisms and Research Profile/ClimateFiscalStatecraft-Syllabus.bib`.
- `Mirrlees2011` (*Tax by Design*): the same file and `C .../2.1.RentTax/RentTax.bib`.
- `Diamond1971` (Diamond–Mirrlees Part II), `Slemrod2002` (Slemrod and Kopczuk), `Atkinson1976` and `Mankiw2009`: `C .../2.3.Plucked/Plucked.bib`.

**Repo key warnings:**
- `Slemrod1990` in Plucked.bib is Slemrod's JEP paper "Optimal Taxation and Optimal Tax Systems". It is **not** the source of the "hierarchy". I use the new key `Slemrod1990EconomicImpact` for that.
- `Diamond1972` in Plucked.bib (AER 62(1/2): 238) is not Part I of Diamond–Mirrlees. Part I is AER 61(1): 8–27, March 1971.

---

## 1. Ramsey (1927) and the Ramsey rule

**Claim to check.**
- (a) The general rule: an equal proportional reduction in compensated demands.
- (b) The inverse-elasticity rule, t_i/(1+t_i) = λ/ε_i.
- (c) The equity problem, and Diamond (1975).
- Whether Pigou suggested the problem to Ramsey.

**Finding.**
- **Pigou: confirmed.** "This problem was suggested to me by Professor Pigou, to whom I am also indebted for help and encouragement in its solution" (Ramsey 1927, 47).
- **Ramsey's setting** (p. 47). He neglects distribution ("I propose to neglect altogether questions of distribution"). He assumes a purely competitive economy with no foreign trade. He takes the marginal utility of money as constant, so there are no income effects, and compensated and ordinary demands coincide in his model.
- **(a) The general rule.** For an infinitesimal revenue raised by proportionate taxes, "the taxes should be such as to diminish in the same proportion the production of each commodity taxed" (p. 47). Part II extends this to any feasible revenue when utility is quadratic, that is, when supply and demand curves are linear (pp. 47–48).
  - The modern wording, "equal proportional reduction in *compensated* demands", is the later generalisation. Diamond (1975, 335) says: "it has become standard to use the Ramsey (1927) formulation that the optimal taxes induce (approximately) equal percentage reductions in (compensated) demands for all commodities."
- **(b) The inverse-elasticity rule.** Ramsey's own formula uses *both* the demand and the supply elasticity (Part III, §15, p. 56). Take independent commodities, an ad valorem tax μ_r on the producer price, demand elasticity ρ_r and supply elasticity ε_r. Then:
  - eq. (11): μ_r = θ(1/ε_r + (1+μ_r)/ρ_r);
  - eq. (12), for infinitesimal taxes: "the tax *ad valorem* on each commodity should be proportional to the sum of the reciprocals of its supply and demand elasticities".
  - With perfectly elastic supply (1/ε_r = 0, i.e. fixed producer prices), eq. (11) reduces exactly to the textbook form **μ_r/(1+μ_r) = θ/ρ_r**.
  - The constant θ is **not** the raw Lagrange multiplier λ. In modern notation it is the "Ramsey index", often written (λ−α)/λ or (λ−1)/λ.
  - Ramsey also gives the case where all goods use one kind of labour at constant returns (§17, eqs. 13–14, p. 57). Then the good with the lowest demand elasticity is taxed most, but "if the supply of labour is absolutely inelastic all the commodities should be taxed equally" (p. 58).
  - Stiglitz (2015, 236) summarises Ramsey as t/p ∝ 1/elasticity of demand + 1/elasticity of supply. He notes that Diamond–Mirrlees's demand-only version reflects their no-rent (infinitely elastic supply) technology (p. 238).
  - *Tax by Design* states the textbook rule and says it is valid "when there are no substitutability or complementarity relationships between commodities" (Mirrlees et al. 2011, 155 n. 10).
- **(c) Equity.**
  - Stiglitz (2015, 241): "There was something distinctly unpleasant about Ramsey's recommendations: it suggested taxing the necessities of life, which tend to have low price elasticities (especially for the poor) at a high rate. If such a policy were pursued, it would imply that taxation should be regressive."
  - *Tax by Design* (p. 156): the rule "would suggest a case for higher tax rates on goods such as basic foodstuffs, which are 'necessities' and for which price elasticities tend to be relatively low".
- **Diamond (1975).** "A Many-Person Ramsey Tax Rule", *J. Public Econ.* 4(4): 335–342.
  - With many consumers, excise taxes and a poll tax, "the change in aggregate compensated quantity demanded is proportional to the covariance between individual quantities demanded and social marginal utilities of income" (abstract, p. 335).
  - So goods consumed disproportionately by people with high social marginal utility of income (the poor) should be discouraged less: in Diamond's words, the change is "positive (negative) for goods demanded on average by individuals with above (below) average social marginal utilities of income" (p. 336).
  - The social marginal utility of income is defined to include the marginal propensity to pay taxes out of income (p. 335).

**Sources.**
- Ramsey, F. P. 1927. "A Contribution to the Theory of Taxation." *Economic Journal* 37 (145): 47–61. https://doi.org/10.2307/2222721. Read: JSTOR scan.
- Diamond, P. A. 1975. "A Many-Person Ramsey Tax Rule." *Journal of Public Economics* 4 (4): 335–42. https://doi.org/10.1016/0047-2727(75)90009-2. Read: full text.
- Stiglitz, Joseph E. 2015. "In Praise of Frank Ramsey's Contribution to the Theory of Taxation." *Economic Journal* 125 (583): 235–68. https://doi.org/10.1111/ecoj.12187. Read: full text.
- Mirrlees et al. 2011, ch. 6 (see item 10).

**Confidence.** High.

**Notes.** Common misstatements:
- "Ramsey said tax inversely to the demand elasticity." He said: in proportion to the sum of the reciprocals of the demand *and supply* elasticities.
- Writing λ for the constant.
- Attributing the compensated-demand wording to Ramsey himself. His model has constant marginal utility of money; the general statement comes from Samuelson (1951, published 1986) and Diamond–Mirrlees (1971). The Samuelson credit is not checked here.

---

## 2. Corlett and Hague (1953)

**Claim to check.** Goods complementary with leisure should be taxed more heavily.

**Finding.**
- Citation confirmed (Crossref): W. J. Corlett and D. C. Hague, "Complementarity and the Excess Burden of Taxation", *Review of Economic Studies* 21 (1): 21–30.
- I could not read the original text. The result as stated is the standard reading:
  - Kaplow (2010, abstract): "Ever since Corlett and Hague (1953), it has been understood that it tends to be optimal on second-best grounds to (relatively) tax complements to leisure and subsidize substitutes because doing so helps to offset the distorting effect of taxation on labor supply."
  - *Tax by Design* states the same principle without naming them: "goods that are more complementary with leisure time will bear higher taxes" (p. 155 n. 12). It also cites childcare as the practical exception (p. 484).

**Sources.**
- Corlett, W. J., and D. C. Hague. 1953. "Complementarity and the Excess Burden of Taxation." *Review of Economic Studies* 21 (1): 21–30. https://doi.org/10.2307/2296257.
- Kaplow, Louis. 2010. "Taxing Leisure Complements." *Economic Inquiry* 48 (4): 1065–71. https://doi.org/10.1111/j.1465-7295.2009.00230.x. Read: author manuscript (Harvard DASH).

**Confidence.** High for the citation and the standard result. Medium for exact wording, since the original was not read.

**Notes.**
- The result is about *relative* rates, in a Ramsey setting with no income tax. It concerns small departures from uniform taxation.
- Atkinson and Stiglitz (1976, 68) appear to say the opposite: goods "complementary (in the Edgeworth, not the more usual Hicksian, sense) with leisure ... will face lower tax rates". Kaplow (2010) shows this reflects a different definition of complementarity, and that relatively taxing leisure complements remains correct.
- This is worth a footnote if the deck states the Corlett–Hague rule.

---

## 3. Diamond and Mirrlees (1971): production efficiency

**Claim to check.** The production efficiency theorem implies that intermediate goods, and trade between firms, should not be taxed.

**Finding.**
- Citations confirmed (IDEAS):
  - Part I, "Production Efficiency": *AER* 61 (1): 8–27, March 1971.
  - Part II, "Tax Rules": *AER* 61 (3): 261–78, June 1971.
- I could not read the primary text (AEA and MIT copies were blocked). The content is from two authoritative secondary sources:
  - *Tax by Design* (p. 150): "Diamond and Mirrlees show that the tax system should be designed to ensure production efficiency is attained. This implies that produced inputs should not be taxed, so that all taxes should fall on final consumption goods." Footnote 2 adds that the argument is demonstrated "for an economy with no market failures". The text adds that the requirement is "a key reason for the use of VAT in preference to taxes that burden intermediate transactions".
  - Stiglitz (2015, 238): Diamond–Mirrlees assumed "a standard constant returns to scale neoclassical production function and that linear taxes could be levied on every commodity", and showed that "one did not want to impose any taxes that would interfere with production efficiency."

**Sources.**
- Diamond, Peter A., and James A. Mirrlees. 1971a. "Optimal Taxation and Public Production I: Production Efficiency." *American Economic Review* 61 (1): 8–27. https://ideas.repec.org/a/aea/aecrev/v61y1971i1p8-27.html. No DOI; JSTOR access only.
- Diamond, Peter A., and James A. Mirrlees. 1971b. "Optimal Taxation and Public Production II: Tax Rules." *American Economic Review* 61 (3): 261–78. https://ideas.repec.org/a/aea/aecrev/v61y1971i3p261-78.html. The repo's Plucked.bib gives JSTOR stable 1813425, which I have not checked.
- Mirrlees et al. 2011, 150.
- Stiglitz 2015, 238–40.

**Confidence.** High for the citation and headline result. Medium-high for the conditions, which come from secondary sources.

**Notes.** The result needs:
- constant returns, or pure profits taxed at 100%;
- a complete set of commodity taxes;
- no externalities.

Stiglitz (2015, 239) reports that Dasgupta and Stiglitz (1972) showed that when rents cannot be fully taxed, "third (or fourth) best taxation may require taxation that interferes with production efficiency" (e.g. petrol as a proxy for untaxable transport output). *Tax by Design* keeps the case for taxing environmentally damaging inputs (p. 150). Tariffs and taxes on intermediate transactions (business rates, stamp duties, turnover taxes) are the standard policy targets.

---

## 4. Mirrlees (1971), zero top rate, and the 1996 Nobel

**Claim to check.**
- The equity–incentive trade-off with an unobserved skill distribution.
- His numerical results: roughly linear schedules, marginal rates of about 20–30%?
- The zero top marginal rate with bounded skills (Sadka 1976, Seade 1977).
- The 1996 Nobel to Mirrlees and Vickrey.

**Finding.**
- **Framing** (p. 175). Because government observes income, not "income-earning potential", "complete equality of social marginal utilities of income ceases to be desirable, for the tax system that would bring about that result would completely discourage unpleasant work".
- **Numerical results** (Tables I–XII, pp. 202–204).
  - Cases 1–5 assume a lognormal skill distribution (σ = 0.39).
  - Optimal **marginal rates range from 15% to 39%**:
    - Case 1: 16–26%
    - Case 2: 15–21%
    - Case 3: 19–28%
    - Case 4: 20–34%
    - Case 5: 21–39%
  - Rates are highest at low incomes and fall with income: "the maximum marginal tax rate occurs at a rather low income level, and falls steadily thereafter" (p. 207).
  - Case 6 has much greater skill dispersion (σ = 1). There marginal rates are **49–60%** (Table XII, p. 204), and "Tax rates are high" (p. 207).
  - "It is also somewhat surprising that tax rates are so low" (p. 206).
  - "Perhaps the most striking feature of the results is the closeness to linearity of the tax schedules" (p. 206).
- **Conclusions** (pp. 207–208).
  - "I must confess that I had expected the rigorous analysis of income-taxation in the utilitarian manner to provide an argument for high tax rates. It has not done so" (p. 207).
  - "(1) An approximately linear income-tax schedule ... is desirable ...; (2) The income-tax is a much less effective tool for reducing inequalities than has often been thought" (p. 208).
  - He adds that he "would also hesitate to apply the conclusions regarding individuals of high skill" (p. 207).
- **Zero top rate.** It is **not** in Mirrlees (1971). Saez (2001, 206): "the marginal tax rate should be zero at the income level of the top income level when the income distribution is bounded (Sadka (1976) and Seade (1977)). Numerical simulations have shown, however, that this result is very local". He continues: "Mirrlees (1971) did not derive this simple result because he considered unbounded distributions of skills." Seade (1977) also gives the zero *bottom* rate when everyone works (Saez 2001, 206).
- **Nobel.** Announced 8 October 1996. Awarded jointly to James A. Mirrlees (Cambridge) and William Vickrey (Columbia; "deceased October 10, 1996") "for their fundamental contributions to the economic theory of incentives under asymmetric information". The press release credits Mirrlees with solving Vickrey's income-tax problem about 25 years later, identifying the "single crossing" condition, and containing "the germ of" the revelation principle.

**Sources.**
- Mirrlees, J. A. 1971. "An Exploration in the Theory of Optimum Income Taxation." *Review of Economic Studies* 38 (2): 175–208. https://doi.org/10.2307/2296779. Read: JSTOR scan.
- Sadka, Efraim. 1976. "On Income Distribution, Incentive Effects and Optimal Income Taxation." *Review of Economic Studies* 43 (2): 261–67. https://doi.org/10.2307/2297322. Read: citation only.
- Seade, J. K. 1977. "On the Shape of Optimal Tax Schedules." *Journal of Public Economics* 7 (2): 203–35. https://doi.org/10.1016/0047-2727(77)90046-9. Read: citation only.
- Saez 2001 (item 5).
- Royal Swedish Academy of Sciences. 1996. "Press Release: The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel 1996." 8 October 1996. https://www.nobelprize.org/prizes/economic-sciences/1996/press-release/.

**Confidence.** High.

**Notes.**
- "About 20–30%" is a fair summary of the central cases, but the full range is 15–39%, declining with income.
- Mirrlees himself stressed that the result depends on the skill distribution and preferences (p. 207).
- Some sources give Vickrey's death as 11 October 1996; nobelprize.org says 10 October.

---

## 5. Diamond (1998), Saez (2001) and Diamond and Saez (2011)

**Claim to check.**
- The top-rate formula τ = 1/(1 + a·e).
- Diamond–Saez's 73% top rate with a = 1.5 and e = 0.25.
- Their other recommendations, including that capital income should be taxed.

**Finding.**
- **Saez (2001), eq. (9), p. 212.** τ̄ = (1 − ḡ)/(1 − ḡ + ζᵘ + ζᶜ(a − 1)).
  - ḡ is the social marginal welfare weight at the top; a is the Pareto parameter of the income distribution; ζᵘ and ζᶜ are the uncompensated and compensated elasticities.
  - With no income effects (ζᵘ = ζᶜ = e) and ḡ = 0, this gives **τ = 1/(1 + a·e)**, the revenue-maximising top rate.
- **Diamond (1998).** *AER* 88 (1): 83–95, March 1998. He obtained the formula with quasi-linear utility (no income effects), but expressed it in terms of the Pareto parameter of the *skill* distribution, not the income distribution (Saez 2001, 222).
- **Diamond and Saez (2011).** *JEP* 25 (4): 165–90.
  - "With the Pareto parameter a=1.5, if e=.25, a mid-range estimate from the empirical literature, then τ*=1/(1+1.5 x .25)=73 percent, substantially higher than the current 42.5 percent top US marginal tax rate (combining all taxes)". The current rate "would be optimal only if the elasticity e were extremely high, equal to 0.9".
  - Using Gruber–Saez estimates: e = 0.57 on the current taxable-income base gives 54%; e = 0.17 on a broad base with no deductions gives 80%. They add that "the tax avoidance or evasion component of the elasticity e is not an immutable parameter and can be reduced through base broadening and tax enforcement (Slemrod and Kopczuk, 2002; Kopczuk, 2005)".
  - **Three recommendations** (abstract):
    1. "very high earners should be subject to high and rising marginal tax rates on earnings";
    2. "low income families should be encouraged to work with earnings subsidies, which should then be phased-out with high implicit marginal tax rates";
    3. "capital income should be taxed".
  - They argue that the zero-top-rate result and the zero capital-tax results of Chamley–Judd and Atkinson–Stiglitz "are not policy relevant".

**Sources.**
- Diamond, Peter A. 1998. "Optimal Income Taxation: An Example with a U-Shaped Pattern of Optimal Marginal Tax Rates." *American Economic Review* 88 (1): 83–95. https://ideas.repec.org/a/aea/aecrev/v88y1998i1p83-95.html. Read: record only.
- Saez, Emmanuel. 2001. "Using Elasticities to Derive Optimal Income Tax Rates." *Review of Economic Studies* 68 (1): 205–29. https://doi.org/10.1111/1467-937X.00166. Read: full text.
- Diamond, Peter, and Emmanuel Saez. 2011. "The Case for a Progressive Tax: From Basic Research to Policy Recommendations." *Journal of Economic Perspectives* 25 (4): 165–90. https://doi.org/10.1257/jep.25.4.165.

**Confidence.** High.

**Notes.**
- The 73% quotes come from the CESifo WP 3548 text (Aug. 2011, pp. 7–8 there), which matches the JEP abstract. The **JEP page number for the 73% passage is UNVERIFIED**; it is in the section "The Tax Elasticity of Top Incomes".
- The 73% is the combined top marginal rate (federal, state, payroll and sales taxes), not the federal income tax rate alone.
- a = 1.5 is for the US top percentile.

---

## 6. Piketty, Saez and Stantcheva (2014): three elasticities

**Claim to check.**
- The three elasticities.
- An optimal top rate of 83%.
- No faster growth after top-rate cuts.
- The distinction between economic and avoidance elasticities.

**Finding.**
- **Citation.** *AEJ: Economic Policy* 6 (1): 230–71, February 2014.
- **The three channels** (p. 231): (1) labour supply, e₁; (2) tax avoidance, e₂; (3) compensation bargaining, e₃.
  - "The first elasticity e₁ (supply side) is the sole real factor limiting optimal top tax rates. A large tax-avoidance elasticity e₂ is a symptom of a poorly designed tax system."
  - The tax system "should be designed to minimize tax-avoidance opportunities through a combination of tax enforcement, base broadening, and tax neutrality across income forms. In that case, the second elasticity (avoidance) becomes irrelevant" (pp. 231–32).
- **Formula** (eq. 8, p. 244): τ* = (1 + t·a·e₂ + a·e₃)/(1 + a·e), where t is the tax rate on sheltered income.
  - If avoidance is eliminated, τ* = (1 + a·e₃)/(1 + a·e) (p. 245).
  - With welfare weight g: τ* = (1 − g + t·a·e₂ + a·e₃)/(1 − g + a·e).
- **83%** (p. 233). "in our preferred estimates, we find an overall elasticity e = 0.5, which can be decomposed into e₁ = 0.2 (at most), e₂ = 0 and e₃ = 0.3 (at least). This corresponds to a socially optimal top tax rate τ* = 83 percent—as compared to τ* = 57 percent in the standard supply-side case with e = e₁ = 0.5". Here a = 1.5, so (1 + 1.5×0.3)/(1 + 1.5×0.5) = 1.45/1.75 ≈ 0.83.
  - With a = 2.0 (typical of Europe), the pure supply-side revenue-maximising rate would be 50% (p. 267).
- **Growth** (pp. 232, 255). "we find no evidence of a correlation between growth in real GDP per capita and the drop in the top marginal tax rate in the period 1960 to the present". The sample is 18 OECD countries, 1960–2010. In contrast, there is "a very clear correlation between the drop in top marginal tax rates and the surge in top income shares", implying a total elasticity of top incomes of about 0.5 (p. 232).
- **Micro evidence** (abstract). US CEO "pay for luck" is larger when top rates are low. International CEO pay is negatively correlated with top rates, controlling for firm performance (2006 data, 14 OECD countries).

**Sources.** Piketty, Thomas, Emmanuel Saez, and Stefanie Stantcheva. 2014. "Optimal Taxation of Top Labor Incomes: A Tale of Three Elasticities." *American Economic Journal: Economic Policy* 6 (1): 230–71. https://doi.org/10.1257/pol.6.1.230. Read: published PDF.

**Confidence.** High.

**Notes.**
- 83% is conditional on the decomposition; the authors write e₁ "at most" 0.2 and e₃ "at least" 0.3. With e₂ > 0 and no base broadening, the optimum is lower.
- The growth finding is a cross-country correlation, not a causal estimate.

---

## 7. Slemrod's hierarchy; Slemrod and Kopczuk (2002)

**Claim to check.**
- The hierarchy: timing > financial and accounting > real responses. What is the original citation?
- The elasticity of taxable income (ETI) is partly a policy choice.

**Finding.**
- **Original citation.** Saez, Slemrod and Giertz (2012, 42), co-authored by Slemrod, attribute it to "the Slemrod (1990, 1995) hierarchy". At the top of the income distribution, responses "fall in the first two tiers ... timing and avoidance. In contrast, there is no compelling evidence to date of real economic responses to tax rates (the bottom tier in Slemrod's hierarchy)".
  - Slemrod 1990 is the chapter "The Economic Impact of the Tax Reform Act of 1986" in *Do Taxes Matter? The Impact of the Tax Reform Act of 1986*, ed. Joel Slemrod (Cambridge, MA: MIT Press, 1990).
  - Slemrod 1995 is "Income Creation or Income Shifting? Behavioral Responses to the Tax Reform Act of 1986", *AER* 85 (2): 175–80.
  - Slemrod (1992), "Do Taxes Matter? Lessons from the 1980s", *AER* 82 (2): 250–56 (NBER WP 4008), restates the argument. Per the IDEAS abstract, the tax system "does much more than alter the relative prices of real variables".
- **Slemrod and Kopczuk (2002).** *J. Public Econ.* 84 (1): 91–112. Abstract: "The strength of the behavioral response to a tax rate change depends on the environment individuals operate in". The response can be affected by government instruments. They derive the social benefit of changing the elasticity, with an application to the choice of income tax base.
- **Empirical support: Kopczuk (2005).** *J. Public Econ.* 89 (11–12): 2093–2119. "the elasticity of income reported on personal income tax returns depends on the tax base and therefore it is not a structural parameter". TRA86 reduced the marginal cost of funds by about 2 cents per dollar, roughly half from base broadening (abstract of WP version).
- **SSG (2012, 42) policy conclusion.** "if behavioral responses to taxation are large in the current tax system, the best policy response would not be to lower tax rates, but instead to broaden the tax base and eliminate avoidance opportunities to lower the size of behavioral responses."

**Sources.**
- Slemrod, Joel. 1990. "The Economic Impact of the Tax Reform Act of 1986." In *Do Taxes Matter? The Impact of the Tax Reform Act of 1986*, edited by Joel Slemrod. Cambridge, MA: MIT Press. Chapter **pages UNVERIFIED**; the book is x + 349 pp.
- Slemrod, Joel. 1992. "Do Taxes Matter? Lessons from the 1980s." *American Economic Review* 82 (2): 250–56. https://ideas.repec.org/r/aea/aecrev/v82y1992i2p250-56.html.
- Slemrod, Joel. 1995. "Income Creation or Income Shifting? Behavioral Responses to the Tax Reform Act of 1986." *American Economic Review* 85 (2): 175–80. Citation as given in the SSG 2012 reference list.
- Slemrod, Joel, and Wojciech Kopczuk. 2002. "The Optimal Elasticity of Taxable Income." *Journal of Public Economics* 84 (1): 91–112. https://doi.org/10.1016/S0047-2727(01)00095-0.
- Kopczuk, Wojciech. 2005. "Tax Bases, Tax Rates and the Elasticity of Reported Income." *Journal of Public Economics* 89 (11–12): 2093–2119. https://doi.org/10.1016/j.jpubeco.2004.12.005.
- SSG 2012 (item 8).

**Confidence.**
- High that the hierarchy is Slemrod's, dating from the 1990 chapter and restated in 1992 and 1995.
- Medium on the exact three-tier wording. I did not read the 1990 or 1992 text; SSG names the tiers "timing and avoidance" and "real".
- A secondary search snippet attributes this wording to Slemrod (2001, *International Tax and Public Finance*): "At the top of the hierarchy ... is the timing of transactions. In the middle of the hierarchy are financial and accounting responses". **UNVERIFIED**: I could not open that paper.

**Notes.** For the deck: "Slemrod (1990, 1992)" is safe. The "avoidance elasticity can be designed away" argument rests on Slemrod and Kopczuk (2002), Kopczuk (2005), PSS (2014) and Diamond–Saez (2011).

---

## 8. Elasticity of taxable income: Feldstein (1995, 1999) and Saez, Slemrod and Giertz (2012)

**Claim to check.**
- Feldstein's ETI estimates.
- SSG's best range, 0.12–0.40?

**Finding.**
- **Feldstein (1995).** *JPE* 103 (3): 551–72. Uses a Treasury panel of "more than 4,000 taxpayers" around TRA86. "The evidence shows an elasticity of taxable income with respect to the marginal net-of-tax rate that is at least one and that could be substantially higher" (abstract). SSG (2012, 37) note that "Feldstein's top group included only fifty-seven tax returns".
- **Feldstein (1999).** *REStat* 81 (4): 674–80.
  - "Traditional analyses of the income tax greatly underestimate deadweight losses" by ignoring "its effect on forms of compensation and patterns of consumption".
  - The deadweight loss is "as much as 30% of revenue", "more than ten times Harberger's classic 1964 estimate".
  - The marginal deadweight loss of raising existing rates "may exceed $2 per $1 of revenue" (abstract).
- **SSG (2012, 42). Confirmed.** "While there are no truly convincing estimates of the long-run elasticity, the best available estimates range from 0.12 to 0.40."
  - At the midpoint (ETI = 0.25), the marginal excess burden is $0.195 per dollar for an across-the-board proportional increase and $0.339 for an increase focused on the top 1%.
  - "Even at the top of this range the U.S. marginal top rate is far from the top of the Laffer curve."
  - Gruber and Saez (2002) estimate 0.12 for broad income against 0.57 for taxable income, so much of the response comes through deductions (p. 39).

**Sources.**
- Feldstein, Martin. 1995. "The Effect of Marginal Tax Rates on Taxable Income: A Panel Study of the 1986 Tax Reform Act." *Journal of Political Economy* 103 (3): 551–72. https://doi.org/10.1086/261994.
- Feldstein, Martin. 1999. "Tax Avoidance and the Deadweight Loss of the Income Tax." *Review of Economics and Statistics* 81 (4): 674–80. https://doi.org/10.1162/003465399558391.
- Saez, Emmanuel, Joel Slemrod, and Seth H. Giertz. 2012. "The Elasticity of Taxable Income with Respect to Marginal Tax Rates: A Critical Review." *Journal of Economic Literature* 50 (1): 3–50. https://doi.org/10.1257/jel.50.1.3. Read: published PDF.

**Confidence.** High.

**Notes.**
- Feldstein's estimates are now regarded as too high. SSG cite small samples, mean reversion and secular trends in inequality.
- SSG stress that the ETI is not a sufficient statistic when income shifts between tax bases or when the base can be changed.

---

## 9. Atkinson–Stiglitz (1976); Chamley (1986) and Judd (1985); Straub–Werning (2020)

**Claim to check.**
- Uniform commodity taxation under weak separability with an optimal nonlinear income tax, and its use against capital taxation.
- The zero long-run capital tax result.
- What Straub–Werning overturn.

**Finding.**
- **Atkinson and Stiglitz (1976, 68).** "If the utility function is weakly separable between labor and all consumption goods (taken together), then no commodity taxation need be employed (tᵢ = 0)." This holds with a general nonlinear income tax.
  - **Application to saving** (p. 69): "if the goods are interpreted as consumption at different dates, then the analysis shows that the conventional presumption in favor of consumption rather than income taxation may be interpreted as assuming separability between leisure and consumption."
  - With other preferences, "whether there should be an interest income tax or subsidy depends on the complementarity or substitutability ... between the first-period consumption and labor" (p. 69).
- **Chamley (1986).** *Econometrica* 54 (3): 607–22. "I find that the optimal tax rate is zero in the long run" (abstract). The key property is "the equality between the social and the private discount rates in the long run".
- **Judd (1985).** *J. Public Econ.* 28 (1): 59–83. "under any convergent redistributive tax policy which maximizes a Paretian social objective, the capital income tax will converge to zero, independent of the factor supply elasticities" (abstract, p. 59).
- **Straub and Werning (2020).** *AER* 110 (1): 86–119.
  - "According to the Chamley-Judd result, capital should not be taxed in the long run. In this paper, we overturn this conclusion, showing that it does not follow from the very models used to derive it."
  - **Judd model:** "the long-run tax on capital is positive and significant, whenever the intertemporal elasticity of substitution is below one". For higher elasticities, "the tax converges to zero but may do so at a slow rate, after centuries of high tax rates."
  - **Chamley model:** it "imposes an upper bound on capital taxes"; they "provide conditions under which these constraints bind forever, implying positive long-run taxes."
  - With recursive preferences, a zero limit requires zero private wealth or zero labour taxes (abstract).

**Sources.**
- Atkinson, A. B., and J. E. Stiglitz. 1976. "The Design of Tax Structure: Direct versus Indirect Taxation." *Journal of Public Economics* 6 (1–2): 55–75. https://doi.org/10.1016/0047-2727(76)90041-4. Read: full text.
- Chamley, Christophe. 1986. "Optimal Taxation of Capital Income in General Equilibrium with Infinite Lives." *Econometrica* 54 (3): 607–22. https://doi.org/10.2307/1911310.
- Judd, Kenneth L. 1985. "Redistributive Taxation in a Simple Perfect Foresight Model." *Journal of Public Economics* 28 (1): 59–83. https://doi.org/10.1016/0047-2727(85)90020-9. Read: full text.
- Straub, Ludwig, and Iván Werning. 2020. "Positive Long-Run Capital Taxation: Chamley-Judd Revisited." *American Economic Review* 110 (1): 86–119. https://doi.org/10.1257/aer.20150210.

**Confidence.** High.

**Notes.**
- Atkinson–Stiglitz also assumes the same preferences across individuals (differences only in earning ability). Diamond and Saez (2011) list reasons it fails, including the correlation between earning ability and saving propensity.
- Mankiw et al. (2009, lesson 7) state "Capital income ought to be untaxed, at least in expectation." That is the view Diamond–Saez and Straub–Werning challenge.

---

## 10. The Mirrlees Review: *Tax by Design* (2011)

**Claim to check.** The main recommendations:
- exempt the normal return via an RRA or ACE;
- a single VAT rate on a broad base;
- a land value tax replacing business rates and council tax;
- carbon pricing;
- progressivity judged across the system as a whole.

**Finding.** All references are to ch. 20, "Conclusions and Recommendations for Reform", pp. 470–500, unless stated.
- **The whole system** (p. 472). "not all taxes need be progressive as long as the overall system is. In general, the right tools for achieving distributional objectives are direct personal taxes and benefits." The core proposal is "a progressive, neutral tax system" (p. 471).
- **Normal return exempt.**
  - Definitions (p. 475): "the rate-of-return allowance (RRA) treatment of saving and the allowance for corporate equity (ACE) treatment of business investment".
  - Savings (p. 488): interest on ordinary bank and building society accounts would be tax-free, and an "RRA" would apply "for substantial holdings of risky assets such as equities". ISA-style exemption would be kept for smaller holdings; pensions keep their additional incentive.
  - Business (p. 492): "the introduction of an allowance for corporate equity (ACE) within the corporate income tax", so that projects earning only the normal return are "effectively exempt".
  - Table 20.1 (pp. 478–79): "No tax on the normal return to savings"; "Single rate of corporation tax with no tax on the normal return on investment".
- **VAT** (p. 484). "VAT should therefore be extended to virtually all goods and services at the full rate, but this should be done in combination with an appropriate package of reforms to the personal tax and benefit system".
  - Table 20.1 wording: "A largely uniform VAT – with a small number of targeted exceptions on economic efficiency grounds – and with equivalent taxes on financial services and housing".
  - Broadening at 17.5% would raise about £24 billion before compensation (p. 485).
- **Land and property.**
  - **Business rates → land value tax** (p. 491): "abolish the current system of business rates and replace it with a system of land value taxation".
  - Table 20.1: "land value tax at least for business and agricultural land".
  - **Council tax and stamp duty land tax → a "housing services tax"** (HST): a tax proportional to up-to-date property values, "essentially as a substitute for VAT" (p. 485; ch. 16, pp. 404–5).
  - Ch. 16 (p. 371): "The economic case for taxing land itself is very strong".
- **Environment** (pp. 486–87). "two overwhelming priorities": greenhouse gas emissions and road congestion. "We urgently need to impose a consistent price on carbon emissions, encompassing both a reformed ETS and a simpler, more coherent system for taxing emissions not covered by the ETS". National road pricing is "a priority".
- **Other recommendations** (Table 20.1, pp. 478–79):
  - a lifetime wealth-transfer tax;
  - no transactions taxes (abolish stamp duties);
  - one rate schedule on income from all sources after an allowance for the normal return;
  - aligning employment, self-employment and small-company taxation;
  - a single integrated benefit.

**Sources.**
- Mirrlees, James, Stuart Adam, Tim Besley, Richard Blundell, Stephen Bond, Robert Chote, Malcolm Gammie, Paul Johnson, Gareth Myles, and James Poterba. 2011. *Tax by Design: The Mirrlees Review*. Oxford: Oxford University Press for the Institute for Fiscal Studies. https://ifs.org.uk/sites/default/files/output_url_files/taxbydesign.pdf. Read: full PDF.

**Confidence.** High.

**Notes. Two corrections:**
1. The Review does **not** propose a land value tax in place of council tax. LVT replaces business rates (and covers agricultural land). Council tax and SDLT would be replaced by a *housing services tax* on up-to-date property values. The Review calls a full residential LVT desirable in principle, but its central proposal for housing is the HST (ch. 16).
2. On VAT it proposes "virtually all goods and services at the full rate", described as "largely uniform", not a literal single rate. There are a few efficiency exceptions (e.g. childcare is mentioned) and VAT-equivalent taxes on financial services and housing.

---

## 11. Migration elasticities

**Claim to check.** The headline elasticities, and whether they apply to residents or only to foreigners.

**Finding.**
- **Kleven, Landais and Saez (2013)**, football players, 14 European countries since 1985.
  - "an elasticity of the number of foreign (domestic) players to the net-of-tax rate around one (around 0.15)" (abstract, p. 1892).
  - They argue football "likely provides an upper bound" on mobility for the labour market as a whole.
- **Kleven, Landais, Saez and Schultz (2014)**, Danish scheme from 1991: a preferential flat rate for three years for new high-earning immigrants.
  - The scheme "doubled the number of highly paid foreigners in Denmark", giving "a very large elasticity of migration with respect to 1 minus the average tax rate on foreigners, between 1.5 and 2" (abstract, p. 333).
  - The implied revenue-maximising rate for such a scheme is about 35% (p. 336).
  - **Natives:** the elasticity for returning Danish expatriates "is close to 0. This implies that the migration effect of changing the top tax rate for all Danish residents would be small" (p. 367).
  - They warn that a small country with a small base of foreigners will have larger elasticities (p. 337).
- **Akcigit, Baslandze and Stantcheva (2016)**, "superstar" (top 1% by citations) inventors since 1977.
  - "the elasticity to the net-of-tax rate of the number of domestic superstar inventors is around 0.03, while that of foreign superstar inventors is around 1" (abstract, p. 2930).
  - The elasticities are larger for inventors in multinationals.

**Sources.**
- Kleven, Henrik Jacobsen, Camille Landais, and Emmanuel Saez. 2013. "Taxation and International Migration of Superstars: Evidence from the European Football Market." *American Economic Review* 103 (5): 1892–1924. https://doi.org/10.1257/aer.103.5.1892.
- Kleven, Henrik Jacobsen, Camille Landais, Emmanuel Saez, and Esben Schultz. 2014. "Migration and Wage Effects of Taxing Top Earners: Evidence from the Foreigners' Tax Scheme in Denmark." *Quarterly Journal of Economics* 129 (1): 333–78. https://doi.org/10.1093/qje/qjt033.
- Akcigit, Ufuk, Salomé Baslandze, and Stefanie Stantcheva. 2016. "Taxation and the International Mobility of Inventors." *American Economic Review* 106 (10): 2930–81. https://doi.org/10.1257/aer.20150237.

**Confidence.** High. All three published PDFs were read.

**Notes.**
- The large elasticities (about 1, and 1.5–2) are for **foreigners**, the stock of people who could come.
- The elasticities for **domestic residents** are small: 0.15 for footballers, about 0.03 for superstar inventors, and close to 0 for returning Danish expatriates.
- So the evidence supports targeted schemes as a small-country beggar-thy-neighbour tool. It does not show that raising the top rate on all residents would trigger mass exit.

---

## 12. Corporate tax incidence: Harberger (1962), open economies, and the debate

**Claim to check.**
- Capital bears the corporate tax in a closed economy.
- In an open economy, labour bears much of a source-based corporate tax (Gordon 1986; Gravelle 2013 survey).

**Finding.**
- **Harberger (1962).** *JPE* 70 (3): 215–40. I could not read it directly. Auerbach (2006) summarises: "under reasonable assumptions ... Harberger showed that the corporate income tax was borne fully by owners of capital, economy-wide". He adds that "it is all capital, not just corporate capital, that bears the tax" (pp. 7–8 of the NBER conference draft). He calls this "probably ... the most commonly held view".
- **Gordon (1986).** *AER* 76 (5): 1086–1102. Derives optimal tax rates for a small country in a world with mobile capital (abstract). It is standardly cited for the result that a small open economy should not levy source-based capital taxes, because their burden shifts to immobile factors. The citation is verified; the content is from the abstract and secondary literature.
- **CRS report R49358** (22 September 2026), the small-country benchmark:
  - with perfectly mobile capital and perfectly substitutable products, "The full burden of the tax falls on labor";
  - in a large economy, labour's share is smaller;
  - with assumptions most favourable to a labour burden "about 70% can fall on wages", but with central elasticity estimates "the share of the burden borne by labor falls to around 20%";
  - CBO and JCT assign 25% to labour; Treasury 18%.
  - It notes Harberger's own 2008 open-economy illustration with labour bearing about 130%.
- **Gravelle (2013).** *National Tax Journal* 66 (1): 185–214. The author is **Jennifer C. Gravelle** (CBO), **not** Jane G. Gravelle (CRS). She compares four open-economy general-equilibrium studies.
  - "adjusting the estimates to reflect central empirical estimates of those elasticities suggests capital bears the majority of the corporate income tax burden".
  - Separating global effects from nation-specific excise effects, "capital could bear virtually the entire tax burden" (abstract).
- **Empirical counterpoint: Fuest, Peichl and Siegloch (2018).** *AER* 108 (2): 393–418. German local business taxes: "workers bear about one-half of the total tax burden" (abstract).

**Sources.**
- Harberger, Arnold C. 1962. "The Incidence of the Corporation Income Tax." *Journal of Political Economy* 70 (3): 215–40. https://doi.org/10.1086/258636.
- Gordon, Roger H. 1986. "Taxation of Investment and Savings in a World Economy." *American Economic Review* 76 (5): 1086–1102. https://econpapers.repec.org/RePEc:aea:aecrev:v:76:y:1986:i:5:p:1086-1102.
- Gravelle, Jennifer. 2013. "Corporate Tax Incidence: Review of General Equilibrium Estimates and Analysis." *National Tax Journal* 66 (1): 185–214. https://doi.org/10.17310/ntj.2013.1.07.
- Auerbach, Alan J. 2006. "Who Bears the Corporate Tax? A Review of What We Know." *Tax Policy and the Economy* 20: 1–40. https://doi.org/10.1086/tpe.20.20061903. Read: conference draft.
- Fuest, Clemens, Andreas Peichl, and Sebastian Siegloch. 2018. "Do Higher Corporate Taxes Reduce Wages? Micro Evidence from Germany." *American Economic Review* 108 (2): 393–418. https://doi.org/10.1257/aer.20130570.
- Congressional Research Service. 2026. *Analyzing the Incidence of the Corporate Income Tax: Models and Statistical Estimates*. CRS Report R49358, 22 September. https://www.everycrsreport.com/reports/R49358.html. The author is not shown on that page.

**Confidence.** High for the citations and quoted summaries. Medium for Gordon (1986) content, which is from the abstract and secondary sources.

**Notes.**
- The debate is unresolved. Theory gives anything from about 0% (closed economy) to 100% or more (small open economy, perfect mobility) borne by labour. Calibrated central estimates are about 20–25% (CRS, CBO, JCT), and some empirical studies find about 50%.
- The incidence of the *rent* component (and of an ACE- or cash-flow-type tax) differs from that of the tax on the normal return. This links to the Mirrlees Review ACE proposal.
- Harberger's later work (2008) moved toward labour bearing much of the tax in open economies (per CRS; not read directly).

---

## 13. Mankiw, Weinzierl and Yagan (2009): eight lessons

**Claim to check.** The eight lessons.

**Finding.** Confirmed verbatim from the paper's introduction:
1. "Optimal marginal tax rate schedules depend on the distribution of ability";
2. "The optimal marginal tax schedule could decline at high incomes";
3. "A flat tax, with a universal lump-sum transfer, could be close to optimal";
4. "The optimal extent of redistribution rises with wage inequality";
5. "Taxes should depend on personal characteristics as well as income";
6. "Only final goods ought to be taxed, and typically they ought to be taxed uniformly";
7. "Capital income ought to be untaxed, at least in expectation";
8. "In stochastic, dynamic economies, optimal tax policy requires increased sophistication."

The abstract adds that OECD practice has followed theory on top rates, flattening, redistribution and commodity taxes. However, "capital income tax rates remain well above the zero level recommended by theory".

**Sources.** Mankiw, N. Gregory, Matthew Weinzierl, and Danny Yagan. 2009. "Optimal Taxation in Theory and Practice." *Journal of Economic Perspectives* 23 (4): 147–74. https://doi.org/10.1257/jep.23.4.147. Read: Harvard DASH author version.

**Confidence.** High.

**Notes.** This is useful as a "textbook view" slide. Lessons 2, 3 and 7 are the ones Diamond–Saez (2011) and PSS (2014) contest, so pair them on the slide.
